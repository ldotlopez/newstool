"""Imports the articles linked from a public Telegram channel, read from its
web preview (https://t.me/s/<channel>), one item per linked article."""

import dataclasses
import hashlib
import logging
import re
from collections.abc import Iterator
from datetime import datetime
from urllib.parse import urljoin, urlparse

import bs4
from foundation.scrapelib import (
    find_canonical_url,
    head_meta_get_value_by_property,
    soupify,
)
from pydantic import PositiveInt

from ..errors import PluginFailure
from ..models import SourceData, SourceItemData
from ..providers import BaseProvider, ProviderType
from . import PluginOptions, PluginTypes

LOGGER = logging.getLogger(__name__)

TELEGRAM_HOSTS = {"t.me", "telegram.me", "telegram.org"}
# The preview shows a post's photo as the CSS background of its wrapper.
BACKGROUND_IMAGE_RE = re.compile(r"background-image:url\('(.+?)'\)")


class Options(PluginOptions):
    pages: PositiveInt = 1  # preview pages to read, 20 posts each, newest first


@dataclasses.dataclass(slots=True)
class Post:
    id: str  # "<channel>/<message number>"
    published_at: datetime
    text: str
    links: list[str]
    image: str | None = None


def preview_url(source: SourceData) -> str:
    """The web preview of the source's channel, from https://t.me/<channel> or
    https://t.me/s/<channel>."""
    channel = (source.url.path or "").rstrip("/").rsplit("/", 1)[-1]
    if not channel:
        raise PluginFailure(f"no channel name in '{source.url}'")
    return f"https://t.me/s/{channel}"


def parse_preview(content: bytes, page_url: str) -> tuple[list[Post], str | None]:
    """Return the posts of a preview page and the URL of the older page, if any."""
    soup = soupify(content.decode("utf-8"))
    posts = []
    for message in soup.select(".tgme_widget_message[data-post]"):
        if (time_tag := message.select_one(".tgme_widget_message_date time")) is None:
            continue
        text_tag = message.select_one(".tgme_widget_message_text")
        anchors = message.select(
            ".tgme_widget_message_text a[href], a.tgme_widget_message_link_preview"
        )
        links = [
            href
            for href in dict.fromkeys(str(a["href"]) for a in anchors)
            if urlparse(href).scheme in ("http", "https")
            and urlparse(href).hostname not in TELEGRAM_HOSTS
        ]
        photo = message.select_one(".tgme_widget_message_photo_wrap[style]")
        image = BACKGROUND_IMAGE_RE.search(str(photo["style"])) if photo else None
        posts.append(
            Post(
                id=str(message["data-post"]),
                published_at=datetime.fromisoformat(str(time_tag["datetime"])),
                text=text_tag.get_text("\n", strip=True) if text_tag else "",
                links=links,
                image=image.group(1) if image else None,
            )
        )

    older = soup.select_one('link[rel="prev"][href]')
    return posts, urljoin(page_url, str(older["href"])) if older else None


def page_title(soup: bs4.BeautifulSoup) -> str:
    try:
        return head_meta_get_value_by_property(soup, "og:title")
    except ValueError:
        pass
    if soup.title is not None and (title := soup.title.get_text(strip=True)):
        return title
    raise PluginFailure("no title")


def is_home_page(url: str) -> bool:
    """Whether the URL is a site's front page. Only the path counts, so tracking
    query parameters (utm_*, mrfcid) don't hide it."""
    return urlparse(url).path in ("", "/")


def parse_article(content: bytes, post: Post | None = None) -> SourceItemData:
    """Build one item from a linked page. Raises ValueError for pages that
    aren't HTML articles (binary files, error pages)."""
    # shortcut: sniffs the bytes because HTTPClient drops the content type; skips PDFs and other non-HTML links.
    if b"<html" not in content[:4096].lower():
        raise PluginFailure("not an HTML page")
    soup = soupify(content.decode("utf-8"))
    # The fetched URL can't be the fallback: it's the short link, not the article.
    if (url := find_canonical_url(soup)) is None:
        raise PluginFailure("no canonical URL: not an article page")
    return SourceItemData(
        uid=hashlib.sha256(url.encode()).hexdigest(),
        title=page_title(soup),
        uri=url,
        content=content,
        mimetype="text/html",
        published_at=post.published_at if post else None,
        data={"telegram_post": post.id, "message": post.text, "image": post.image}
        if post
        else {},
    )


class TelegramChannelProvider(BaseProvider):
    options_model = Options
    options: Options

    def iter_posts(self, source: SourceData, pages: int) -> Iterator[Post]:
        page_url: str | None = preview_url(source)
        for _ in range(pages):
            if page_url is None:
                return
            # New posts must show up on every run, not after the cache expires.
            content = self.fetcher.get(page_url, use_cache=False).content
            posts, page_url = parse_preview(content, page_url)
            if not posts:
                raise PluginFailure(
                    f"no posts in '{source.url}': not a public channel?"
                )
            yield from posts

    def retrieve_items(self, source: SourceData) -> Iterator[SourceItemData]:
        for post in self.iter_posts(source, self.options.pages):
            for url in post.links:
                try:
                    item = parse_article(self.fetcher.get(url).content, post)
                except ValueError as e:
                    LOGGER.error(f"error '{e}' while parsing '{url}' ({post.id})")
                    continue
                # Links are shortened, so the front page shows only once resolved.
                if not is_home_page(item.uri):
                    yield item


def __newstool_plugin__() -> PluginTypes:
    return [("telegram_channel", ProviderType, TelegramChannelProvider)]
