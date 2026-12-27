"""Sustitución de {{variables}} en una petición."""

import re
from collections.abc import Callable, Mapping
from dataclasses import replace

from core.models import (
    Auth,
    AuthType,
    Body,
    BodyType,
    ErrorKind,
    KeyValue,
    RequestError,
    RequestSpec,
)

_PLACEHOLDER = re.compile(r"\{\{\s*([A-Za-z_][\w.-]*)\s*\}\}")

Resolver = Callable[[str], str]


def resolve_variables(
    spec: RequestSpec,
    variables: Mapping[str, str],
) -> RequestSpec:
    """Devuelve una copia de la petición con las variables sustituidas.

    Solo mira lo que de verdad se va a enviar: las filas activas y los campos
    del tipo de auth y de body elegidos.
    """
    missing: dict[str, None] = {}  # dict y no set para conservar el orden

    def resolve(text: str) -> str:
        def substitute(match: re.Match[str]) -> str:
            name = match.group(1)
            if name in variables:
                return variables[name]
            missing[name] = None
            return match.group(0)

        return _PLACEHOLDER.sub(substitute, text)

    resolved = replace(
        spec,
        url=resolve(spec.url),
        params=_resolve_rows(spec.params, resolve),
        headers=_resolve_rows(spec.headers, resolve),
        auth=_resolve_auth(spec.auth, resolve),
        body=_resolve_body(spec.body, resolve),
    )

    if missing:
        raise RequestError(
            ErrorKind.MISSING_VARIABLE,
            f"Faltan variables en el entorno: {', '.join(missing)}",
        )
    return resolved


def _resolve_rows(
    rows: tuple[KeyValue, ...],
    resolve: Resolver,
) -> tuple[KeyValue, ...]:
    return tuple(
        replace(row, key=resolve(row.key), value=resolve(row.value))
        if row.enabled
        else row
        for row in rows
    )


def _resolve_auth(
    auth: Auth,
    resolve: Resolver,
) -> Auth:
    match auth.type:
        case AuthType.NONE:
            return auth
        case AuthType.BEARER:
            return replace(auth, token=resolve(auth.token))
        case AuthType.BASIC:
            return replace(
                auth,
                username=resolve(auth.username),
                password=resolve(auth.password),
            )
        case AuthType.API_KEY:
            return replace(
                auth,
                key_name=resolve(auth.key_name),
                key_value=resolve(auth.key_value),
            )


def _resolve_body(
    body: Body,
    resolve: Resolver,
) -> Body:
    match body.type:
        case BodyType.NONE:
            return body
        case BodyType.JSON | BodyType.TEXT:
            return replace(body, text=resolve(body.text))
        case BodyType.FORM:
            return replace(body, form=_resolve_rows(body.form, resolve))
