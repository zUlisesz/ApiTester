import pytest

from core.formatting import format_body, format_elapsed, format_size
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
