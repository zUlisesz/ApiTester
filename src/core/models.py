"""Tipos de datos que comparten todas las capas."""

from dataclasses import dataclass, field
from datetime import datetime
from enum import StrEnum


class HttpMethod(StrEnum):
    GET = "GET"
    POST = "POST"
    PUT = "PUT"
    PATCH = "PATCH"
    DELETE = "DELETE"


class BodyType(StrEnum):
    NONE = "none"
    JSON = "json"
    FORM = "form"
    TEXT = "text"


class AuthType(StrEnum):
    NONE = "none"
    BEARER = "bearer"
    BASIC = "basic"
    API_KEY = "api_key"


class ApiKeyLocation(StrEnum):
    HEADER = "header"
    QUERY = "query"


class ErrorKind(StrEnum):
    INVALID_REQUEST = "invalid_request"
    INVALID_URL = "invalid_url"
    INVALID_JSON = "invalid_json"
    MISSING_VARIABLE = "missing_variable"
    TIMEOUT = "timeout"
    SSL = "ssl"
    CONNECTION = "connection"
    UNKNOWN = "unknown"


@dataclass(frozen=True, slots=True)
class KeyValue:
    """Una fila de params, headers o formulario."""

    key: str = ""
    value: str = ""
    enabled: bool = True


@dataclass(frozen=True, slots=True)
class Auth:
    """Solo se usan los campos que correspondan a `type`."""

    type: AuthType = AuthType.NONE
    token: str = ""
    username: str = ""
    password: str = ""
    key_name: str = ""
    key_value: str = ""
    key_location: ApiKeyLocation = ApiKeyLocation.HEADER


@dataclass(frozen=True, slots=True)
class Body:
    """`text` sirve para JSON y texto plano; `form`, para formularios."""

    type: BodyType = BodyType.NONE
    text: str = ""
    form: tuple[KeyValue, ...] = ()


@dataclass(frozen=True, slots=True)
class RequestSpec:
    """Una petición tal como la escribe el usuario, con sus {{variables}}."""

    method: HttpMethod = HttpMethod.GET
    url: str = ""
    params: tuple[KeyValue, ...] = ()
    headers: tuple[KeyValue, ...] = ()
    auth: Auth = field(default_factory=Auth)
    body: Body = field(default_factory=Body)
    timeout_seconds: float = 30.0
    verify_ssl: bool = True


@dataclass(frozen=True, slots=True)
class ResponseData:
    status_code: int
    reason: str
    url: str
    headers: tuple[tuple[str, str], ...]
    text: str
    size_bytes: int
    elapsed_ms: float
    is_binary: bool = False
    # (código, URL) de cada salto antes de llegar a `url`
    redirects: tuple[tuple[int, str], ...] = ()


@dataclass(frozen=True, slots=True)
class SavedRequest:
    id: str
    name: str
    spec: RequestSpec


@dataclass(frozen=True, slots=True)
class HistoryEntry:
    """Un envío. Tiene `status_code` si hubo respuesta y `error_kind` si no."""

    id: str
    sent_at: datetime
    spec: RequestSpec  # con las {{variables}} sin sustituir
    status_code: int | None = None
    elapsed_ms: float | None = None
    error_kind: ErrorKind | None = None


@dataclass(frozen=True, slots=True)
class Environment:
    name: str
    variables: tuple[KeyValue, ...] = ()


@dataclass(frozen=True, slots=True)
class EnvironmentSet:
    """Todos los entornos y cuál está en uso ("" si ninguno)."""

    environments: tuple[Environment, ...] = ()
    active: str = ""

    def active_variables(self) -> dict[str, str]:
        return {
            row.key.strip(): row.value
            for environment in self.environments
            if environment.name == self.active
            for row in environment.variables
            if row.enabled and row.key.strip()
        }


class RequestError(Exception):
    """Error con un mensaje listo para mostrar al usuario."""

    def __init__(
        self,
        kind: ErrorKind,
        message: str,
    ) -> None:
        super().__init__(message)
        self.kind = kind
        self.message = message
