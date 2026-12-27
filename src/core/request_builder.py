"""Convierte un RequestSpec en los argumentos que espera requests."""

import json
import re
from dataclasses import dataclass
from urllib.parse import urlsplit

from core.formatting import describe_json_error
from core.models import (
    ApiKeyLocation,
    Auth,
    AuthType,
    Body,
    BodyType,
    ErrorKind,
    KeyValue,
    RequestError,
    RequestSpec,
)

_SCHEME = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*://")

Pairs = list[tuple[str, str]]


@dataclass(frozen=True, slots=True)
class PreparedArgs:
    method: str
    url: str
    params: Pairs
    headers: dict[str, str]
    data: bytes | Pairs | None
    basic_auth: tuple[str, str] | None
    timeout_seconds: float
    verify_ssl: bool


def build_request(spec: RequestSpec) -> PreparedArgs:
    """Valida la petición y la prepara. Las variables ya deben estar resueltas."""
    if spec.timeout_seconds <= 0:
        raise RequestError(
            ErrorKind.INVALID_REQUEST,
            "El timeout debe ser mayor que 0.",
        )

    params = _active_pairs(spec.params)
    headers = {key: value.strip() for key, value in _active_pairs(spec.headers)}
    data = _build_body(spec.body, headers)
    basic_auth = _apply_auth(spec.auth, headers, params)

    return PreparedArgs(
        method=spec.method.value,
        url=normalize_url(spec.url),
        params=params,
        headers=headers,
        data=data,
        basic_auth=basic_auth,
        timeout_seconds=spec.timeout_seconds,
        verify_ssl=spec.verify_ssl,
    )


def normalize_url(url: str) -> str:
    """Añade http:// si falta el esquema y rechaza lo que no sea HTTP."""
    candidate = url.strip()
    if not candidate:
        raise RequestError(ErrorKind.INVALID_URL, "Escribe una URL.")
    if not _SCHEME.match(candidate):
        candidate = f"http://{candidate}"

    invalid = RequestError(ErrorKind.INVALID_URL, f"URL no válida: {url}")
    try:
        parts = urlsplit(candidate)
        _ = parts.port  # lanza ValueError si el puerto no es un número válido
    except ValueError as error:
        raise invalid from error
    if parts.scheme.lower() not in ("http", "https") or not parts.hostname:
        raise invalid
    return candidate


def _active_pairs(rows: tuple[KeyValue, ...]) -> Pairs:
    return [
        (row.key.strip(), row.value) for row in rows if row.enabled and row.key.strip()
    ]


def _build_body(
    body: Body,
    headers: dict[str, str],
) -> bytes | Pairs | None:
    match body.type:
        case BodyType.NONE:
            return None
        case BodyType.FORM:
            # requests pone el Content-Type de formulario por su cuenta
            return _active_pairs(body.form) or None
        case BodyType.JSON:
            if not body.text.strip():
                return None
            _check_json(body.text)
            _add_default_header(headers, "Content-Type", "application/json")
            return body.text.encode("utf-8")
        case BodyType.TEXT:
            if not body.text:
                return None
            _add_default_header(headers, "Content-Type", "text/plain; charset=utf-8")
            return body.text.encode("utf-8")


def _check_json(text: str) -> None:
    try:
        json.loads(text)
    except json.JSONDecodeError as error:
        raise RequestError(
            ErrorKind.INVALID_JSON,
            f"El body no es JSON válido ({describe_json_error(error)})",
        ) from error


def _apply_auth(
    auth: Auth,
    headers: dict[str, str],
    params: Pairs,
) -> tuple[str, str] | None:
    """Añade la auth a headers o params. Basic se devuelve aparte."""
    match auth.type:
        case AuthType.NONE:
            return None
        case AuthType.BEARER:
            if token := auth.token.strip():
                _set_header(headers, "Authorization", f"Bearer {token}")
            return None
        case AuthType.BASIC:
            return (auth.username, auth.password)
        case AuthType.API_KEY:
            if name := auth.key_name.strip():
                if auth.key_location is ApiKeyLocation.QUERY:
                    params.append((name, auth.key_value))
                else:
                    _set_header(headers, name, auth.key_value.strip())
            return None


def _add_default_header(
    headers: dict[str, str],
    name: str,
    value: str,
) -> None:
    """Añade el header solo si el usuario no lo escribió."""
    if not any(key.lower() == name.lower() for key in headers):
        headers[name] = value


def _set_header(
    headers: dict[str, str],
    name: str,
    value: str,
) -> None:
    """Pone el header, sustituyendo cualquiera con el mismo nombre."""
    for key in [key for key in headers if key.lower() == name.lower()]:
        del headers[key]
    headers[name] = value
