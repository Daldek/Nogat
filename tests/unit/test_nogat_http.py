"""How a program asks a provider: the rules of nogat_http.py (DAT-9.3, DEV-13.2)."""

import doctest
from datetime import UTC, datetime, timedelta

import nogat_http
import pytest
from nogat_http import pause_before_retry, retryable, second_try, user_agent

NOW = datetime(2026, 12, 24, 10, 0, tzinfo=UTC)
ADDRESS = "https://github.com/Daldek/Koga"


def test_the_examples_hold() -> None:
    assert doctest.testmod(nogat_http).failed == 0


@pytest.mark.parametrize(
    ("tool", "version", "address"),
    [
        ("Koga", "1.0.0", ADDRESS),
        ("koga", "1.0.0\r\nX-Key: a", ADDRESS),
        ("koga", "", ADDRESS),
        ("koga", "1.0.0", "http://github.com/Daldek/Koga"),
        ("koga", "1.0.0", "mailto:someone@example.org"),
        ("koga", "1.0.0", "https://example.org/someone@example.org"),
        ("koga", "1.0.0", "https://example.org/a) other/1 (b"),
    ],
)
def test_a_name_that_breaks_the_header_or_names_a_person_is_refused(
    tool: str, version: str, address: str
) -> None:
    with pytest.raises(ValueError, match="cannot stand in a User-Agent"):
        user_agent(tool, version, address)


def test_a_development_version_introduces_itself_too() -> None:
    assert user_agent("koga", "0.1.0.dev0+g1a2b3c4", ADDRESS) == (
        f"koga/0.1.0.dev0+g1a2b3c4 (+{ADDRESS})"
    )


@pytest.mark.parametrize(
    ("status", "again"),
    [
        *((status, True) for status in (None, 408, 429, 500, 503, 599)),
        *((status, False) for status in (304, 400, 401, 403, 404, 410, 422, 600)),
    ],
)
def test_only_what_may_pass_is_tried_again(status: int | None, again: bool) -> None:
    assert retryable(status) is again
    assert (pause_before_retry(1, status) is not None) is again


def test_a_request_is_sent_three_times_at_most() -> None:
    pauses = [pause_before_retry(attempt, None) for attempt in range(1, 6)]
    assert pauses == [2.0, 4.0, None, None, None]


@pytest.mark.parametrize(
    ("retry_after", "pause"),
    [
        ("30", 30.0),
        (" 60 ", 60.0),
        ("0", 2.0),
        ("Thu, 24 Dec 2026 10:00:45 GMT", 45.0),
        ("Thu, 24 Dec 2026 10:00:45 -0000", 45.0),
        ("Thu, 24 Dec 2026 09:00:00 GMT", 2.0),
        ("soon", 2.0),
        ("-5", 2.0),
        ("³", 2.0),
        ("", 2.0),
    ],
)
def test_the_provider_s_wish_lengthens_the_pause(
    retry_after: str, pause: float
) -> None:
    assert pause_before_retry(1, 429, retry_after, now=NOW) == pause


@pytest.mark.parametrize("retry_after", ["61", "Thu, 24 Dec 2026 11:00:00 GMT"])
def test_a_provider_that_asks_for_longer_is_not_asked_sooner(retry_after: str) -> None:
    assert pause_before_retry(1, 503, retry_after, now=NOW) is None


def test_a_failed_scheduled_download_is_tried_once_more_before_its_next_run() -> None:
    later = NOW + timedelta(hours=1)
    assert second_try(NOW, None) == later
    assert second_try(NOW, NOW + timedelta(days=1)) == later
    assert second_try(NOW, later) is None
    assert second_try(NOW, NOW + timedelta(minutes=10)) is None
