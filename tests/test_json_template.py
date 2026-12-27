import pytest

from core.json_template import check_json_template, format_json_template


@pytest.mark.parametrize(
    "text",
    [
        '{"id": 7}',
        '{"id": {{id}}}',
        '{"url": "{{base_url}}/users", "ids": [{{a}}, {{ b }}]}',
        '{"quote": "say \\"{{word}}\\""}',
    ],
)
def test_accepts_valid_json_with_or_without_variables(text: str) -> None:
    assert check_json_template(text) is None


def test_reports_where_the_error_is_despite_the_variables() -> None:
    error = check_json_template('{"id": {{identificador}},\n "tags": [{{tag}},]}')

    assert error is not None
    assert error.startswith("línea 2, columna 18")


def test_formats_keeping_the_variables_as_written() -> None:
    text = '{"name":"Ana {{last}}","id":{{id}},"ref":{{ id }},"ñ":[{{id}}]}'

    assert format_json_template(text) == (
        "{\n"
        '    "name": "Ana {{last}}",\n'
        '    "id": {{id}},\n'
        '    "ref": {{ id }},\n'
        '    "ñ": [\n'
        "        {{id}}\n"
        "    ]\n"
        "}"
    )


def test_formats_many_variables_without_mixing_them() -> None:
    text = "[" + ",".join(f"{{{{v{n}}}}}" for n in range(12)) + "]"

    lines = format_json_template(text).splitlines()

    assert lines[2] == "    {{v1}},"
    assert lines[11] == "    {{v10}},"


def test_refuses_to_format_invalid_json() -> None:
    with pytest.raises(ValueError):
        format_json_template('{"id": {{id}},}')
