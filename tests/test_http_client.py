import json
import socket
from pathlib import Path
from typing import Any

import pytest

from core.http_client import HttpClient
from core.models import (
    ApiKeyLocation,
    Auth,
    AuthType,
    Body,
    BodyType,
    ErrorKind,
    HttpMethod,
    KeyValue,
    RequestError,
    RequestSpec,
    ResponseData,
)


def echoed(response: ResponseData) -> dict[str, Any]:
    payload: dict[str, Any] = json.loads(response.text)
    return payload


@pytest.mark.parametrize("method", list(HttpMethod))
def test_sends_every_method(
    client: HttpClient,
    server_url: str,
    method: HttpMethod,
) -> None:
    response = client.send(RequestSpec(method=method, url=f"{server_url}/echo"))

    assert response.status_code == 200
    assert echoed(response)["method"] == method.value


def test_sends_only_enabled_params_and_headers(
    client: HttpClient,
    server_url: str,
) -> None:
    spec = RequestSpec(
        url=f"{server_url}/echo?page=1",
        params=(
            KeyValue("tag", "a"),
            KeyValue("tag", "b"),
            KeyValue("off", "x", enabled=False),
        ),
        headers=(
            KeyValue("X-On", " yes "),
            KeyValue("X-Off", "no", enabled=False),
        ),
    )

    received = echoed(client.send(spec))

    assert received["query"] == [["page", "1"], ["tag", "a"], ["tag", "b"]]
    assert received["headers"]["x-on"] == "yes"
    assert "x-off" not in received["headers"]


@pytest.mark.parametrize(
    ("body", "content_type", "sent"),
    [
        (
            Body(BodyType.JSON, text='{"name": "Ana"}'),
            "application/json",
            '{"name": "Ana"}',
        ),
        (
            Body(BodyType.FORM, form=(KeyValue("a", "1"), KeyValue("b", "2"))),
            "application/x-www-form-urlencoded",
            "a=1&b=2",
        ),
        (
            Body(BodyType.TEXT, text="hola"),
            "text/plain; charset=utf-8",
            "hola",
        ),
    ],
)
def test_sends_each_body_type(
    client: HttpClient,
    server_url: str,
    body: Body,
    content_type: str,
    sent: str,
) -> None:
    spec = RequestSpec(method=HttpMethod.POST, url=f"{server_url}/echo", body=body)

    received = echoed(client.send(spec))

    assert received["headers"]["content-type"] == content_type
    assert received["body"] == sent


def test_keeps_the_content_type_written_by_the_user(
    client: HttpClient,
    server_url: str,
) -> None:
    spec = RequestSpec(
        method=HttpMethod.PATCH,
        url=f"{server_url}/echo",
        headers=(KeyValue("content-type", "application/merge-patch+json"),),
        body=Body(BodyType.JSON, text="{}"),
    )

    received = echoed(client.send(spec))

    assert received["headers"]["content-type"] == "application/merge-patch+json"


@pytest.mark.parametrize(
    ("auth", "header", "value"),
    [
        (Auth(AuthType.BEARER, token="abc\n"), "authorization", "Bearer abc"),
        (
            Auth(AuthType.BASIC, username="ana", password="1234"),
            "authorization",
            "Basic YW5hOjEyMzQ=",
        ),
        (
            Auth(AuthType.API_KEY, key_name="X-Api-Key", key_value="k1"),
            "x-api-key",
            "k1",
        ),
    ],
)
def test_sends_auth_header(
    client: HttpClient,
    server_url: str,
    auth: Auth,
    header: str,
    value: str,
) -> None:
    spec = RequestSpec(url=f"{server_url}/echo", auth=auth)

    assert echoed(client.send(spec))["headers"][header] == value


def test_sends_api_key_in_query(
    client: HttpClient,
    server_url: str,
) -> None:
    auth = Auth(
        AuthType.API_KEY,
        key_name="api_key",
        key_value="k1",
        key_location=ApiKeyLocation.QUERY,
    )

    received = echoed(client.send(RequestSpec(url=f"{server_url}/echo", auth=auth)))

    assert received["query"] == [["api_key", "k1"]]


def test_netrc_does_not_override_authorization(
    client: HttpClient,
    server_url: str,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    netrc = tmp_path / "netrc"
    netrc.write_text("machine 127.0.0.1 login other password secret\n")
    monkeypatch.setenv("NETRC", str(netrc))
    spec = RequestSpec(
        url=f"{server_url}/echo",
        headers=(KeyValue("Authorization", "Token mine"),),
    )

    assert echoed(client.send(spec))["headers"]["authorization"] == "Token mine"


def test_adds_the_scheme_when_missing(
    client: HttpClient,
    server_url: str,
) -> None:
    bare = server_url.removeprefix("http://")
    spec = RequestSpec(url=f"{bare}/echo?next=https://example.com")

    received = echoed(client.send(spec))

    assert received["query"] == [["next", "https://example.com"]]


def test_returns_error_statuses_as_responses(
    client: HttpClient,
    server_url: str,
) -> None:
    response = client.send(RequestSpec(url=f"{server_url}/missing"))

    assert (response.status_code, response.reason) == (404, "Not Found")
    assert response.size_bytes == len(response.text)
    assert response.elapsed_ms > 0


def test_reports_redirects(
    client: HttpClient,
    server_url: str,
) -> None:
    response = client.send(RequestSpec(url=f"{server_url}/redirect"))

    assert response.url == f"{server_url}/echo"
    assert response.redirects == ((302, f"{server_url}/redirect"),)


def test_does_not_decode_binary_content(
    client: HttpClient,
    server_url: str,
) -> None:
    response = client.send(RequestSpec(url=f"{server_url}/binary"))

    assert response.is_binary
    assert response.text == ""
    assert response.size_bytes == 6


def test_reads_utf8_text_without_charset(
    client: HttpClient,
    server_url: str,
) -> None:
    assert client.send(RequestSpec(url=f"{server_url}/text")).text == "canción"


def test_keeps_cookies_until_cleared(
    client: HttpClient,
    server_url: str,
) -> None:
    client.send(RequestSpec(url=f"{server_url}/login"))
    spec = RequestSpec(url=f"{server_url}/echo")

    assert echoed(client.send(spec))["headers"]["cookie"] == "session=abc"
    client.clear_cookies()
    assert "cookie" not in echoed(client.send(spec))["headers"]


@pytest.mark.parametrize("path", ["/slow", "/slow-body"])
def test_reports_timeout(
    client: HttpClient,
    server_url: str,
    path: str,
) -> None:
    spec = RequestSpec(url=f"{server_url}{path}", timeout_seconds=0.1)

    with pytest.raises(RequestError) as caught:
        client.send(spec)

    assert caught.value.kind is ErrorKind.TIMEOUT


def test_reports_connection_refused(client: HttpClient) -> None:
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        free_port = probe.getsockname()[1]

    with pytest.raises(RequestError) as caught:
        client.send(RequestSpec(url=f"127.0.0.1:{free_port}"))

    assert caught.value.kind is ErrorKind.CONNECTION


def test_reports_ssl_failure(
    client: HttpClient,
    server_url: str,
) -> None:
    spec = RequestSpec(url=server_url.replace("http://", "https://"))

    with pytest.raises(RequestError) as caught:
        client.send(spec)

    assert caught.value.kind is ErrorKind.SSL


@pytest.mark.parametrize(
    ("spec", "kind"),
    [
        (RequestSpec(url="   "), ErrorKind.INVALID_URL),
        (RequestSpec(url="ftp://example.com"), ErrorKind.INVALID_URL),
        (RequestSpec(url="http://"), ErrorKind.INVALID_URL),
        (RequestSpec(url="localhost:abc"), ErrorKind.INVALID_URL),
        (
            RequestSpec(url="localhost", timeout_seconds=0),
            ErrorKind.INVALID_REQUEST,
        ),
        (
            RequestSpec(url="localhost", body=Body(BodyType.JSON, text="{a: 1}")),
            ErrorKind.INVALID_JSON,
        ),
    ],
)
def test_reports_invalid_requests(
    client: HttpClient,
    spec: RequestSpec,
    kind: ErrorKind,
) -> None:
    with pytest.raises(RequestError) as caught:
        client.send(spec)

    assert caught.value.kind is kind


@pytest.mark.parametrize("value", ["a\nb", "“comillas”"])
def test_reports_invalid_header_values(
    client: HttpClient,
    server_url: str,
    value: str,
) -> None:
    spec = RequestSpec(url=server_url, headers=(KeyValue("X-A", value),))

    with pytest.raises(RequestError) as caught:
        client.send(spec)

    assert caught.value.kind is ErrorKind.INVALID_REQUEST
