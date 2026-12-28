"""Formato de la respuesta para mostrarla."""

import json
import math
from datetime import datetime

from core.models import ResponseData


def format_size(size_bytes: int) -> str:
    if size_bytes < 1024:
        return f"{size_bytes} B"

    size = size_bytes / 1024
    unit = "KB"
    for next_unit in ("MB", "GB"):
        if size < 1024:
            break
        size /= 1024
        unit = next_unit
    return f"{size:.1f} {unit}"


def format_elapsed(elapsed_ms: float) -> str:
    if elapsed_ms < 1000:
        return f"{elapsed_ms:.0f} ms"
    return f"{elapsed_ms / 1000:.2f} s"


def format_sent_at(
    sent_at: datetime,
    now: datetime,
) -> str:
    """La hora local, con la fecha delante si no es de hoy."""
    local = sent_at.astimezone()
    if local.date() == now.astimezone().date():
        return f"{local:%H:%M}"
    return f"{local:%d/%m %H:%M}"


def format_seconds(seconds: float) -> str:
    """Sin decimales cuando no hacen falta: 30, 2.5."""
    return str(int(seconds)) if seconds.is_integer() else str(seconds)


def parse_seconds(text: str) -> float | None:
    """Lee un número de segundos mayor que 0; None si no lo es."""
    try:
        seconds = float(text)
    except ValueError:
        return None
    return seconds if math.isfinite(seconds) and seconds > 0 else None


def describe_json_error(error: json.JSONDecodeError) -> str:
    return f"línea {error.lineno}, columna {error.colno}: {error.msg}"


def pretty_json(text: str) -> str:
    """Indenta un JSON. Lanza ValueError si el texto no lo es."""
    return json.dumps(json.loads(text), indent=4, ensure_ascii=False)


def format_body(response: ResponseData) -> str:
    """El JSON sale indentado; lo demás, tal cual llegó."""
    if response.is_binary:
        return f"[Contenido binario: {format_size(response.size_bytes)}]"
    try:
        return pretty_json(response.text)
    except (ValueError, RecursionError):
        return response.text
