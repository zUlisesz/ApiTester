"""Validar y formatear un JSON que todavía lleva {{variables}}.

`{"id": {{id}}}` no es JSON hasta que se sustituye la variable, así que las que
quedan fuera de una cadena se disfrazan de cadena mientras se analiza el texto.
"""

import json
import re
from typing import Final

from core.formatting import describe_json_error, pretty_json
from core.variables import PLACEHOLDER

_STRING: Final = r'"(?:\\.|[^"\\])*"'
# Las cadenas van primero para saltarse las variables que ya estén dentro de una
_STRING_OR_PLACEHOLDER: Final = re.compile(f"{_STRING}|{PLACEHOLDER.pattern}")
_MARK: Final = "\x1a"  # carácter de control que no se puede escribir en el editor


def check_json_template(text: str) -> str | None:
    """Devuelve por qué no es válido, o None si lo es."""

    def hide(match: re.Match[str]) -> str:
        found = match.group(0)
        if found.startswith('"'):
            return found
        # Una cadena del mismo largo mantiene la línea y la columna del error
        return f'"{"_" * (len(found) - 2)}"'

    try:
        json.loads(_STRING_OR_PLACEHOLDER.sub(hide, text))
    except json.JSONDecodeError as error:
        return describe_json_error(error)
    except RecursionError:
        return "El JSON tiene demasiados niveles anidados."
    return None


def format_json_template(text: str) -> str:
    """Indenta el JSON conservando las variables. Lanza ValueError si no es válido."""
    placeholders: list[str] = []

    def hide(match: re.Match[str]) -> str:
        found = match.group(0)
        if found.startswith('"'):
            return found
        placeholders.append(found)
        return f'"\\u001a{len(placeholders) - 1}"'

    formatted = pretty_json(_STRING_OR_PLACEHOLDER.sub(hide, text))
    for index, placeholder in enumerate(placeholders):
        formatted = formatted.replace(json.dumps(f"{_MARK}{index}"), placeholder)
    return formatted
