from datetime import datetime

import pytest

from core.formatting import (
    format_body,
    format_elapsed,
    format_seconds,
    format_sent_at,
    format_size,
    latency_fraction,
    parse_seconds,
    split_url,
)
from core.models import ResponseData


def make_response(
    text: str,
    is_binary: bool = False,
) -> ResponseData:
    return ResponseData(
        status_code=200,
        reason="OK",
        url="http://api.test",
        headers=(),
        text=text,
        size_bytes=2048,
        elapsed_ms=1.0,
        is_binary=is_binary,
    )


@pytest.mark.parametrize(
    ("size_bytes", "expected"),
    [(512, "512 B"), (1536, "1.5 KB"), (2 * 1024**2, "2.0 MB")],
)
def test_formats_size(
    size_bytes: int,
    expected: str,
) -> None:
    assert format_size(size_bytes) == expected


@pytest.mark.parametrize(
    ("elapsed_ms", "expected"),
    [(85.4, "85 ms"), (1250.0, "1.25 s")],
)
def test_formats_elapsed_time(
    elapsed_ms: float,
    expected: str,
) -> None:
    assert format_elapsed(elapsed_ms) == expected


def test_indents_json_bodies() -> None:
    body = format_body(make_response('{"name":"Peña"}'))

    assert body == '{\n    "name": "Peña"\n}'


def test_leaves_other_bodies_untouched() -> None:
    assert format_body(make_response("<h1>Hi</h1>")) == "<h1>Hi</h1>"


def test_describes_binary_bodies() -> None:
    response = make_response("", is_binary=True)

    assert format_body(response) == "[Contenido binario: 2.0 KB]"


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("30", 30.0),
        ("2.5", 2.5),
        ("", None),
        ("0", None),
        (".", None),
        ("-1", None),
        ("inf", None),
        ("nan", None),
    ],
)
def test_parses_only_positive_seconds(
    text: str,
    expected: float | None,
) -> None:
    assert parse_seconds(text) == expected


def test_formats_seconds_without_useless_decimals() -> None:
    assert (format_seconds(30.0), format_seconds(2.5)) == ("30", "2.5")


def test_history_time_shows_the_date_only_for_other_days() -> None:
    now = datetime(2026, 12, 27, 18, 0).astimezone()

    assert format_sent_at(datetime(2026, 12, 27, 9, 5).astimezone(), now) == "09:05"
    earlier = datetime(2026, 12, 3, 23, 40).astimezone()
    assert format_sent_at(earlier, now) == "03/12 23:40"


@pytest.mark.parametrize(
    ("url", "expected"),
    [
        ("localhost:5001/api/notas?x=1", ("localhost:5001", "/api/notas?x=1")),
        ("https://api.test/v1", ("api.test", "/v1")),
        ("http://api.test", ("api.test", "/")),
        ("api.test?x=1", ("api.test", "?x=1")),
        ("{{base_url}}/notas", ("{{base_url}}", "/notas")),
        ("https://{{ host }}:5001/notas/{{id}}", ("{{ host }}:5001", "/notas/{{id}}")),
        ("", ("", "/")),
    ],
)
def test_splits_the_url(url: str, expected: tuple[str, str]) -> None:
    assert split_url(url) == expected


def test_latency_fraction_stays_between_the_limits() -> None:
    assert latency_fraction(0) == 0.04
    assert latency_fraction(100) == pytest.approx(2 / 3)
    assert latency_fraction(5000) == 1.0
