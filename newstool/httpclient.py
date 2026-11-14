import json
import logging
from dataclasses import dataclass
from typing import Any
from urllib.parse import urlsplit

import requests
from foundation import cache

from .errors import PluginFailure

LOGGER = logging.getLogger(__name__)

DEFAULT_HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:142.0) Gecko/20100101 Firefox/142.0",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "ca,en-US;q=0.7,en;q=0.3",
    # Only what requests decodes without extra packages: br/zstd came back raw.
    "Accept-Encoding": "gzip, deflate",
    "Connection": "keep-alive",
    "Upgrade-Insecure-Requests": "1",
    "Sec-Fetch-Dest": "document",
    "Sec-Fetch-Mode": "navigate",
    "Sec-Fetch-Site": "same-origin",
    "Sec-Fetch-User": "?1",
    "Priority": "u=0, i",
    "Pragma": "no-cache",
    "Cache-Control": "no-cache",
}

# Seconds a request may take unless its caller says otherwise.
DEFAULT_TIMEOUT = 30


class HTTPStatusError(PluginFailure):
    """A 4xx or 5xx answer to a GET. A `PluginFailure`, so a provider that
    skips bad entries skips this one too. Its message names the host and the
    status, never the URL, which may carry a token."""

    def __init__(self, url: str, status: int) -> None:
        super().__init__(f"{urlsplit(url).hostname} answered {status}")
        self.status = status


@dataclass(frozen=True, slots=True)
class HTTPResponse:
    """An answer, live or from the cache; header names are lowercase."""

    status: int
    headers: dict[str, str]
    content: bytes

    @property
    def ok(self) -> bool:
        return self.status < 400

    @property
    def content_type(self) -> str | None:
        return self.headers.get("content-type")

    def json(self) -> Any:
        return json.loads(self.content)


def encode_entry(response: HTTPResponse) -> bytes:
    """A cache entry: the status and headers as one JSON line, then the body."""
    head = json.dumps({"status": response.status, "headers": response.headers})
    return head.encode() + b"\n" + response.content


def decode_entry(entry: bytes) -> HTTPResponse:
    head, _, content = entry.partition(b"\n")
    fields = json.loads(head)
    return HTTPResponse(fields["status"], fields["headers"], content)


class HTTPClient:
    """Requests with a browser's headers and a timeout. Only GET answers
    below 400 are cached, with their status and headers."""

    def __init__(self, cache: cache.Cache) -> None:
        self.cache = cache
        self.session = requests.Session()
        self.session.headers.update(DEFAULT_HEADERS)

    def request(
        self,
        method: str,
        url: str,
        *,
        use_cache: bool = False,
        timeout: float = DEFAULT_TIMEOUT,
        **kwargs: Any,
    ) -> HTTPResponse:
        """Send a request; `kwargs` go to `requests` (`json`, `data`,
        `files`, `headers`). Logs name the host only: URLs may carry tokens.
        `use_cache` applies to GET only."""
        cacheable = use_cache and method.upper() == "GET"
        host = urlsplit(url).hostname
        if cacheable:
            try:
                response = decode_entry(self.cache.get(url))
                LOGGER.debug(f"{method} {host}: from cache")
                return response
            except cache.CacheMissError:
                pass

        answer = self.session.request(method, url, timeout=timeout, **kwargs)
        response = HTTPResponse(
            answer.status_code,
            {name.lower(): value for name, value in answer.headers.items()},
            answer.content,
        )
        LOGGER.debug(
            f"{method} {host}: {response.status}, {len(response.content)} bytes"
        )
        # Error pages must not be served from cache for the whole TTL.
        if cacheable and response.ok:
            self.cache.set(url, encode_entry(response))
        return response

    def get(self, url: str, *, use_cache: bool = True) -> HTTPResponse:
        """GET `url`, through the cache; raise `HTTPStatusError` on 4xx/5xx."""
        response = self.request("GET", url, use_cache=use_cache)
        if not response.ok:
            raise HTTPStatusError(url, response.status)
        return response

    def post(self, url: str, **kwargs: Any) -> HTTPResponse:
        """POST to an API, never cached, asking for JSON. The status is not
        checked: APIs explain their errors in the body."""
        headers = {"Accept": "application/json", **kwargs.pop("headers", {})}
        return self.request("POST", url, headers=headers, **kwargs)
