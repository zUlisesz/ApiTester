"""Servidor HTTP local para probar el cliente sin salir a internet."""

import json
import threading
import time
from collections.abc import Iterator
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qsl, urlsplit

import pytest

from core.http_client import HttpClient


class EchoHandler(BaseHTTPRequestHandler):
    """Devuelve en JSON lo que recibe; algunas rutas simulan casos concretos."""

    def do_GET(self) -> None:
        path = urlsplit(self.path).path
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length).decode("utf-8")

        match path:
            case "/slow":
                time.sleep(0.5)
                self._reply(200, b"{}")
            case "/slow-body":
                self.send_response(200)
                self.send_header("Content-Length", "10")
                self.end_headers()
                time.sleep(0.5)
            case "/redirect":
                self._reply(302, b"", headers={"Location": "/echo"})
            case "/login":
                self._reply(200, b"", headers={"Set-Cookie": "session=abc"})
            case "/binary":
                self._reply(200, b"\x89PNG\x00\x01", "image/png")
            case "/text":
                self._reply(200, "canción".encode(), "text/plain")
            case "/missing":
                self._reply(404, b'{"detail": "Not found"}')
            case _:
                self._reply(200, self._echo(body))

    do_POST = do_PUT = do_PATCH = do_DELETE = do_GET

    def log_message(
        self,
        format: str,
        *args: object,
    ) -> None:
        pass

    def _echo(self, body: str) -> bytes:
        parts = urlsplit(self.path)
        payload = {
            "method": self.command,
            "path": parts.path,
            "query": parse_qsl(parts.query),
            "headers": {key.lower(): value for key, value in self.headers.items()},
            "body": body,
        }
        return json.dumps(payload).encode()

    def _reply(
        self,
        status: int,
        content: bytes,
        content_type: str = "application/json",
        headers: dict[str, str] | None = None,
    ) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(content)))
        for name, value in (headers or {}).items():
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(content)


@pytest.fixture(scope="session")
def server_url() -> Iterator[str]:
    server = ThreadingHTTPServer(("127.0.0.1", 0), EchoHandler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield f"http://127.0.0.1:{server.server_port}"
    server.shutdown()
    server.server_close()


@pytest.fixture(autouse=True)
def no_proxy(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("NO_PROXY", "127.0.0.1,localhost")


@pytest.fixture
def client() -> Iterator[HttpClient]:
    http_client = HttpClient()
    yield http_client
    http_client.close()
