"""Envía peticiones con requests y traduce sus errores."""

import time

import requests
from requests.auth import AuthBase, HTTPBasicAuth
from urllib3.exceptions import ReadTimeoutError

from core.models import ErrorKind, RequestError, RequestSpec, ResponseData
from core.request_builder import build_request


class _ExplicitAuthOnly(AuthBase):
    """Deja la petición como está.

    Si no se le pasa `auth`, requests busca credenciales en ~/.netrc y pisa el
    header Authorization que escribió el usuario.
    """

    def __call__(
        self,
        request: requests.PreparedRequest,
    ) -> requests.PreparedRequest:
        return request


class HttpClient:
    """Mantiene una sesión: las cookies se conservan entre peticiones."""

    def __init__(
        self,
        session: requests.Session | None = None,
    ) -> None:
        self._session = session or requests.Session()

    def send(self, spec: RequestSpec) -> ResponseData:
        """Envía la petición, ya sin variables. Bloquea hasta la respuesta."""
        args = build_request(spec)
        auth: AuthBase = (
            HTTPBasicAuth(*args.basic_auth) if args.basic_auth else _ExplicitAuthOnly()
        )

        started = time.perf_counter()
        try:
            response = self._session.request(
                method=args.method,
                url=args.url,
                params=args.params,
                headers=args.headers,
                data=args.data,
                auth=auth,
                timeout=args.timeout_seconds,
                verify=args.verify_ssl,
            )
        except (requests.RequestException, ValueError) as error:
            raise _to_request_error(error, args.timeout_seconds) from error
        elapsed_ms = (time.perf_counter() - started) * 1000

        return _to_response_data(response, elapsed_ms)

    def clear_cookies(self) -> None:
        self._session.cookies.clear()

    def close(self) -> None:
        self._session.close()


def _to_request_error(
    error: Exception,
    timeout_seconds: float,
) -> RequestError:
    timed_out = f"El servidor no respondió en {timeout_seconds:g} s."

    # El orden importa: varias de estas excepciones heredan unas de otras.
    match error:
        case requests.exceptions.SSLError():
            return RequestError(
                ErrorKind.SSL,
                "Falló la conexión SSL. Revisa el certificado o la URL, "
                "o desactiva la verificación SSL.",
            )
        case requests.exceptions.Timeout():
            return RequestError(ErrorKind.TIMEOUT, timed_out)
        case requests.exceptions.ConnectionError() if _is_read_timeout(error):
            return RequestError(ErrorKind.TIMEOUT, timed_out)
        case requests.exceptions.ConnectionError():
            return RequestError(
                ErrorKind.CONNECTION,
                "No se pudo conectar. ¿Está encendido el servidor y bien la URL?",
            )
        case requests.exceptions.InvalidURL():
            return RequestError(ErrorKind.INVALID_URL, f"URL no válida: {error}")
        case requests.exceptions.InvalidHeader():
            return RequestError(
                ErrorKind.INVALID_REQUEST,
                f"Header no válido: {error}",
            )
        case UnicodeEncodeError():
            return RequestError(
                ErrorKind.INVALID_REQUEST,
                "Hay un carácter no permitido en un header o en las credenciales.",
            )
        case _:
            return RequestError(ErrorKind.UNKNOWN, f"La petición falló: {error}")


def _is_read_timeout(error: requests.exceptions.ConnectionError) -> bool:
    """requests reporta como ConnectionError un timeout al descargar el body."""
    return bool(error.args) and isinstance(error.args[0], ReadTimeoutError)


def _to_response_data(
    response: requests.Response,
    elapsed_ms: float,
) -> ResponseData:
    content = response.content
    is_binary = b"\x00" in content[:1024]

    return ResponseData(
        status_code=response.status_code,
        reason=response.reason,
        url=response.url,
        headers=tuple(response.headers.items()),
        text="" if is_binary else _decode(response),
        size_bytes=len(content),
        elapsed_ms=elapsed_ms,
        is_binary=is_binary,
        redirects=tuple((step.status_code, step.url) for step in response.history),
    )


def _decode(response: requests.Response) -> str:
    """Sin charset declarado prueba UTF-8 antes de dejar que requests adivine."""
    content_type = response.headers.get("content-type", "")
    if "charset=" not in content_type.lower():
        try:
            return response.content.decode("utf-8-sig")
        except UnicodeDecodeError:
            pass
    return response.text
