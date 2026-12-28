from core.formatting import pretty_json
from core.json_tokens import TokenKind, tokenize_json


def kinds(text: str) -> list[tuple[TokenKind, str]]:
    return [
        (kind, chunk)
        for kind, chunk in tokenize_json(text)
        if kind is not TokenKind.PLAIN
    ]


def test_tells_keys_strings_and_values_apart() -> None:
    assert kinds('{"id": 12, "ok": true, "nota": null, "t": "hola"}') == [
        (TokenKind.KEY, '"id"'),
        (TokenKind.VALUE, "12"),
        (TokenKind.KEY, '"ok"'),
        (TokenKind.VALUE, "true"),
        (TokenKind.KEY, '"nota"'),
        (TokenKind.VALUE, "null"),
        (TokenKind.KEY, '"t"'),
        (TokenKind.STRING, '"hola"'),
    ]


def test_ignores_what_looks_like_json_inside_a_string() -> None:
    assert kinds(r'["a \"b\": 1, true"]') == [(TokenKind.STRING, r'"a \"b\": 1, true"')]


def test_joining_the_chunks_gives_the_same_text() -> None:
    text = pretty_json('{"a": [-1.5e3, "ñ\\\\", {}], "b": {"c": false}}')
    assert "".join(chunk for _, chunk in tokenize_json(text)) == text
