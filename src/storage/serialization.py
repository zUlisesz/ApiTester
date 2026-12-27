"""Conversión entre los modelos y diccionarios JSON.

Los campos que falten toman su valor por defecto, para que un archivo antiguo
siga cargando cuando un modelo gane campos nuevos.
"""

from dataclasses import asdict
from datetime import datetime
from typing import Any

from core.models import (
    ApiKeyLocation,
    Auth,
    AuthType,
    Body,
    BodyType,
    Environment,
    EnvironmentSet,
    ErrorKind,
    HistoryEntry,
    HttpMethod,
    KeyValue,
    RequestSpec,
    SavedRequest,
)

JsonDict = dict[str, Any]


def saved_request_to_dict(saved: SavedRequest) -> JsonDict:
    return asdict(saved)


def saved_request_from_dict(data: JsonDict) -> SavedRequest:
    return SavedRequest(
        id=str(data["id"]),
        name=str(data["name"]),
        spec=_spec_from_dict(data["spec"]),
    )


def history_entry_to_dict(entry: HistoryEntry) -> JsonDict:
    return {**asdict(entry), "sent_at": entry.sent_at.isoformat()}


def history_entry_from_dict(data: JsonDict) -> HistoryEntry:
    error_kind = data.get("error_kind")
    return HistoryEntry(
        id=str(data["id"]),
        sent_at=datetime.fromisoformat(data["sent_at"]),
        spec=_spec_from_dict(data["spec"]),
        status_code=data.get("status_code"),
        elapsed_ms=data.get("elapsed_ms"),
        error_kind=ErrorKind(error_kind) if error_kind else None,
    )


def environment_set_to_dict(environments: EnvironmentSet) -> JsonDict:
    return asdict(environments)


def environment_set_from_dict(data: JsonDict) -> EnvironmentSet:
    return EnvironmentSet(
        environments=tuple(
            Environment(
                name=str(item["name"]),
                variables=_rows_from_list(item.get("variables", [])),
            )
            for item in data.get("environments", [])
        ),
        active=str(data.get("active", "")),
    )


def _spec_from_dict(data: JsonDict) -> RequestSpec:
    return RequestSpec(
        method=HttpMethod(data.get("method", HttpMethod.GET)),
        url=str(data.get("url", "")),
        params=_rows_from_list(data.get("params", [])),
        headers=_rows_from_list(data.get("headers", [])),
        auth=_auth_from_dict(data.get("auth", {})),
        body=_body_from_dict(data.get("body", {})),
        timeout_seconds=float(data.get("timeout_seconds", 30.0)),
        verify_ssl=bool(data.get("verify_ssl", True)),
    )


def _rows_from_list(items: list[JsonDict]) -> tuple[KeyValue, ...]:
    return tuple(
        KeyValue(
            key=str(item.get("key", "")),
            value=str(item.get("value", "")),
            enabled=bool(item.get("enabled", True)),
        )
        for item in items
    )


def _auth_from_dict(data: JsonDict) -> Auth:
    return Auth(
        type=AuthType(data.get("type", AuthType.NONE)),
        token=str(data.get("token", "")),
        username=str(data.get("username", "")),
        password=str(data.get("password", "")),
        key_name=str(data.get("key_name", "")),
        key_value=str(data.get("key_value", "")),
        key_location=ApiKeyLocation(data.get("key_location", ApiKeyLocation.HEADER)),
    )


def _body_from_dict(data: JsonDict) -> Body:
    return Body(
        type=BodyType(data.get("type", BodyType.NONE)),
        text=str(data.get("text", "")),
        form=_rows_from_list(data.get("form", [])),
    )
