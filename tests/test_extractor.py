from pydantic import BaseModel

from structured_extractor.extractor import StructuredExtractor


class _Person(BaseModel):
    name: str


def test_extract_json_from_fenced_output():
    raw = 'Sure, here you go:\n```json\n{"a": 1, "b": "x"}\n```'
    assert StructuredExtractor._extract_json(raw) == '{"a": 1, "b": "x"}'


def test_extract_json_plain():
    assert StructuredExtractor._extract_json('{"k": 2}') == '{"k": 2}'


def test_build_prompt_includes_schema_fields():
    prompt = StructuredExtractor._build_prompt("hello", _Person)
    assert "name" in prompt
    assert "JSON" in prompt
