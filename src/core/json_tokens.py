"""Divide un JSON ya formateado en trozos para colorearlo."""

import re
from collections.abc import Iterator
from enum import StrEnum
from typing import Final


class TokenKind(StrEnum):
    KEY = "key"
    STRING = "string"
    VALUE = "value"  # números, true, false y null
    PLAIN = "plain"  # signos y espacios


_TOKEN: Final = re.compile(
    r"""
    (?P<key>"(?:\\.|[^"\\])*"(?=\s*:))
    |(?P<string>"(?:\\.|[^"\\])*")
    |(?P<value>-?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?|\b(?:true|false|null|NaN|-?Infinity)\b)
    """,
    re.VERBOSE,
)


def tokenize_json(text: str) -> Iterator[tuple[TokenKind, str]]:
    """Al unir los trozos se obtiene el mismo texto, sin perder nada."""
    position = 0
    for match in _TOKEN.finditer(text):
        if match.start() > position:
            yield TokenKind.PLAIN, text[position : match.start()]
        yield TokenKind(match.lastgroup or TokenKind.PLAIN), match.group(0)
        position = match.end()
    if position < len(text):
        yield TokenKind.PLAIN, text[position:]
