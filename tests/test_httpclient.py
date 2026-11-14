import unittest
from unittest.mock import Mock

from foundation import cache

from newstool.errors import PluginFailure
from newstool.httpclient import (
    DEFAULT_TIMEOUT,
    HTTPClient,
    HTTPResponse,
    HTTPStatusError,
)

URL = "https://example.test/page"
SECRET_URL = "https://api.example.test/botS3CR3T/sendMessage?token=S3CR3T"


class DictCache:
    """A cache in memory, with the `get`/`set` of `foundation.cache.Cache`."""

    def __init__(self) -> None:
        self.entries: dict[str, bytes] = {}

    def get(self, key: str) -> bytes:
        try:
            return self.entries[key]
        except KeyError:
            raise cache.MissingKeyError(key) from None

    def set(self, key: str, value: bytes) -> None:
        self.entries[key] = value


def answer(status: int = 200, content: bytes = b"body", **headers: str) -> Mock:
    """What `requests.Session.request` returns."""
    return Mock(status_code=status, content=content, headers=headers)


class TestHTTPClient(unittest.TestCase):
    def setUp(self) -> None:
        self.cache = DictCache()
        self.client = HTTPClient(cache=self.cache)  # type: ignore[arg-type]
        self.client.session = Mock()
        self.request = self.client.session.request
        self.request.return_value = answer(**{"Content-Type": "text/html"})

    def test_a_get_is_cached_with_its_status_and_headers(self) -> None:
        first = self.client.get(URL)
        self.request.return_value = answer(content=b"changed")
        second = self.client.get(URL)

        self.assertEqual(
            first, HTTPResponse(200, {"content-type": "text/html"}, b"body")
        )
        self.assertEqual(second, first)
        self.assertEqual(second.content_type, "text/html")
        self.request.assert_called_once_with("GET", URL, timeout=DEFAULT_TIMEOUT)

    def test_use_cache_false_skips_the_cache(self) -> None:
        self.client.get(URL)
        self.request.return_value = answer(content=b"fresh")

        self.assertEqual(self.client.get(URL, use_cache=False).content, b"fresh")
        self.assertEqual(self.client.get(URL).content, b"body")

    def test_an_error_answer_raises_and_is_not_cached(self) -> None:
        for status in (404, 500):
            with self.subTest(status=status):
                self.request.return_value = answer(status, b"error page")

                with self.assertRaises(HTTPStatusError) as raised:
                    self.client.get(URL)

                self.assertEqual(raised.exception.status, status)
                self.assertEqual(self.cache.entries, {})

    def test_a_status_error_is_a_plugin_failure_naming_only_the_host(self) -> None:
        self.request.return_value = answer(403)

        with self.assertRaises(PluginFailure) as raised:
            self.client.get(SECRET_URL)

        self.assertEqual(str(raised.exception), "api.example.test answered 403")

    def test_a_post_is_never_cached_and_asks_for_json(self) -> None:
        self.request.return_value = answer(content=b'{"ok": true}')

        response = self.client.post(SECRET_URL, json={"text": "hi"})
        self.client.post(SECRET_URL, json={"text": "hi"})

        self.assertEqual(response.json(), {"ok": True})
        self.assertEqual(self.request.call_count, 2)
        self.assertEqual(self.cache.entries, {})
        self.request.assert_called_with(
            "POST",
            SECRET_URL,
            timeout=DEFAULT_TIMEOUT,
            headers={"Accept": "application/json"},
            json={"text": "hi"},
        )

    def test_a_post_returns_error_answers_for_the_caller_to_read(self) -> None:
        self.request.return_value = answer(400, b'{"error": "bad"}')

        self.assertEqual(self.client.post(SECRET_URL).status, 400)

    def test_logs_name_the_host_not_the_url(self) -> None:
        with self.assertLogs("newstool.httpclient", "DEBUG") as logs:
            self.client.post(SECRET_URL)
            self.client.get(URL)

        self.assertNotIn("S3CR3T", "\n".join(logs.output))
        self.assertIn("POST api.example.test", logs.output[0])

    def test_a_timeout_can_be_given_per_request(self) -> None:
        self.client.request("GET", URL, timeout=5)

        self.request.assert_called_once_with("GET", URL, timeout=5)


if __name__ == "__main__":
    unittest.main()
