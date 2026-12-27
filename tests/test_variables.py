import pytest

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
from core.variables import resolve_variables


def test_replaces_variables_everywhere() -> None:
    spec = RequestSpec(
        url="{{base_url}}/users",
        params=(KeyValue("page", "{{ page }}"),),
        headers=(KeyValue("X-{{name}}", "{{name}}"),),
        auth=Auth(AuthType.BEARER, token="{{token}}"),
        body=Body(BodyType.JSON, text='{"id": {{page}}}'),
    )
    variables = {"base_url": "api.test", "page": "2", "name": "a", "token": "t"}

    resolved = resolve_variables(spec, variables)

    assert resolved.url == "api.test/users"
    assert resolved.params == (KeyValue("page", "2"),)
    assert resolved.headers == (KeyValue("X-a", "a"),)
    assert resolved.auth.token == "t"
    assert resolved.body.text == '{"id": 2}'
    assert spec.url == "{{base_url}}/users"


def test_lists_every_missing_variable() -> None:
    spec = RequestSpec(url="{{base_url}}/{{version}}/{{base_url}}")

    with pytest.raises(RequestError) as caught:
        resolve_variables(spec, {})

    assert caught.value.kind is ErrorKind.MISSING_VARIABLE
    assert caught.value.message.endswith("base_url, version")


def test_ignores_what_will_not_be_sent() -> None:
    spec = RequestSpec(
        url="api.test",
        params=(KeyValue("a", "{{off}}", enabled=False),),
        auth=Auth(AuthType.NONE, token="{{token}}"),
        body=Body(BodyType.NONE, text="{{body}}"),
    )

    assert resolve_variables(spec, {}) == spec
