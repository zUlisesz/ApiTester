"""Las tres formas de autenticarse, con credenciales públicas de mentira."""

from typing import Annotated

from fastapi import Depends, HTTPException, status
from fastapi.security import (
    APIKeyHeader,
    APIKeyQuery,
    HTTPAuthorizationCredentials,
    HTTPBasic,
    HTTPBasicCredentials,
    HTTPBearer,
)

USERNAME = "demo"
PASSWORD = "demo"
TOKEN = "demo-token"
API_KEY = "demo-key"
API_KEY_HEADER = "X-API-Key"
API_KEY_PARAM = "api_key"

_bearer = HTTPBearer(auto_error=False)
_basic = HTTPBasic(auto_error=False)
_key_header = APIKeyHeader(name=API_KEY_HEADER, auto_error=False)
_key_query = APIKeyQuery(name=API_KEY_PARAM, auto_error=False)


def unauthorized(
    message: str,
    scheme: str,
) -> HTTPException:
    return HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail=message,
        headers={"WWW-Authenticate": scheme},
    )


def require_token(
    credentials: Annotated[HTTPAuthorizationCredentials | None, Depends(_bearer)],
) -> None:
    if credentials is None or credentials.credentials != TOKEN:
        raise unauthorized(
            "Falta el token o no es válido. Pídelo en POST /auth/login.",
            "Bearer",
        )


def require_basic(
    credentials: Annotated[HTTPBasicCredentials | None, Depends(_basic)],
) -> str:
    """Devuelve el nombre del usuario."""
    if credentials is None or (credentials.username, credentials.password) != (
        USERNAME,
        PASSWORD,
    ):
        raise unauthorized("Usuario o contraseña incorrectos.", "Basic")
    return credentials.username


def require_api_key(
    header: Annotated[str | None, Depends(_key_header)],
    query: Annotated[str | None, Depends(_key_query)],
) -> None:
    if API_KEY not in (header, query):
        raise unauthorized(
            f"Falta la API key: header {API_KEY_HEADER} o param {API_KEY_PARAM}.",
            "APIKey",
        )
