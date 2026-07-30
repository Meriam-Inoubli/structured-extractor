"""Turn unstructured text into validated, structured data using an LLM.

The model is prompted with a JSON schema derived from a Pydantic model, its
output is parsed and validated, and invalid answers trigger an automatic
self-repair retry.
"""
from __future__ import annotations

import json
import os
import re
from typing import Type, TypeVar

import google.generativeai as genai
from dotenv import load_dotenv
from pydantic import BaseModel, ValidationError

load_dotenv()

T = TypeVar("T", bound=BaseModel)

_DEFAULT_MODEL = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")


class ExtractionError(RuntimeError):
    """Raised when the model output cannot be parsed/validated after retries."""


class StructuredExtractor:
    """Extract a validated Pydantic object from free text via an LLM."""

    def __init__(self, model: str | None = None, api_key: str | None = None) -> None:
        api_key = api_key or os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise RuntimeError("Set GEMINI_API_KEY (see .env.example).")
        genai.configure(api_key=api_key)
        self._model = genai.GenerativeModel(model or _DEFAULT_MODEL)

    def extract(self, text: str, schema: Type[T], max_retries: int = 2) -> T:
        """Extract an instance of ``schema`` from ``text``.

        On invalid output, the model is re-prompted with its own mistake up to
        ``max_retries`` times before raising :class:`ExtractionError`.
        """
        prompt = self._build_prompt(text, schema)
        last_error: Exception | None = None

        for _ in range(max_retries + 1):
            raw = self._model.generate_content(prompt).text or ""
            try:
                data = json.loads(self._extract_json(raw))
                return schema.model_validate(data)
            except (json.JSONDecodeError, ValidationError) as error:
                last_error = error
                prompt = self._repair_prompt(text, schema, raw, error)

        raise ExtractionError(f"Could not extract valid data: {last_error}")

    # -- prompting ----------------------------------------------------------
    @staticmethod
    def _build_prompt(text: str, schema: Type[BaseModel]) -> str:
        return (
            "You are a precise information-extraction engine.\n"
            "Extract the fields described by the JSON schema below from the text.\n"
            "Return ONLY a JSON object — no prose, no markdown, no code fences.\n"
            "Use null for any field you cannot find.\n\n"
            f"JSON schema:\n{json.dumps(schema.model_json_schema(), indent=2)}\n\n"
            f'Text:\n"""\n{text}\n"""'
        )

    @classmethod
    def _repair_prompt(
        cls, text: str, schema: Type[BaseModel], bad_output: str, error: Exception
    ) -> str:
        return (
            f"{cls._build_prompt(text, schema)}\n\n"
            f"Your previous answer was invalid ({error}).\n"
            f"Previous answer:\n{bad_output}\n"
            "Return corrected JSON only."
        )

    # -- parsing ------------------------------------------------------------
    @staticmethod
    def _extract_json(raw: str) -> str:
        """Pull the JSON object out of the model output, ignoring stray text."""
        match = re.search(r"\{.*\}", raw.strip(), re.DOTALL)
        return match.group(0) if match else raw
