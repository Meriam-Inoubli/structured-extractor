<h1 align="center">🧩 structured-extractor</h1>

<p align="center">
  <b>Turn messy text into clean, validated data — with an LLM you can trust.</b><br>
  A tiny, production-minded library for reliable <i>structured output</i> extraction.
</p>

<p align="center">
  <a href="https://github.com/Meriam-Inoubli/structured-extractor/actions/workflows/ci.yml"><img src="https://github.com/Meriam-Inoubli/structured-extractor/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/LLM-Gemini-8E75B2?logo=googlegemini&logoColor=white" alt="Gemini">
  <img src="https://img.shields.io/badge/Validation-Pydantic_v2-E92063?logo=pydantic&logoColor=white" alt="Pydantic">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License: MIT">
</p>

---

## Why?

LLMs are great at reading text but notoriously loose about *format*. Ask for JSON and you might get prose, code fences, or an extra apology on top. **`structured-extractor` makes the output trustworthy**: you define a schema, you get back a **validated typed object** — or a clear error, never silent garbage.

## ✨ Features

- 🎯 **Schema-first** — describe what you want with a Pydantic model; the schema is sent to the LLM automatically.
- ✅ **Validated output** — every result is parsed **and** validated against your model. No more `json.loads` surprises.
- 🔁 **Self-repair retries** — on invalid output, the model is re-prompted *with its own mistake* and asked to fix it.
- 🧼 **Fence-proof parsing** — strips markdown/code fences and stray text, keeps the JSON.
- 🪶 **Tiny & dependency-light** — one class, ~90 lines, no framework lock-in.

## 🏗️ How it works

```
   text  ┐
         │   ┌──────────────┐   JSON    ┌───────────┐   valid?   ┌────────────┐
schema ──┼──▶│  build prompt│ ────────▶ │  LLM call │ ─────────▶ │ Pydantic   │──▶ ✅ object
         │   └──────────────┘           └───────────┘            │ validate   │
         │           ▲                                           └─────┬──────┘
         │           └───────────── self-repair prompt ◀──────────────┘ invalid
```

## ⚡ Quickstart

```bash
git clone https://github.com/Meriam-Inoubli/structured-extractor.git
cd structured-extractor
pip install -r requirements.txt
cp .env.example .env        # then add your GEMINI_API_KEY
```

> Get a free API key at **[Google AI Studio](https://aistudio.google.com/apikey)**.

## 💻 Usage

```python
from pydantic import BaseModel, Field
from structured_extractor import StructuredExtractor

class Contact(BaseModel):
    full_name: str
    email: str | None = None
    company: str | None = Field(default=None, description="Company / organization")

text = "Hi, I'm Dr. Lina Haddad, Head of Data at NovaHealth — lina.haddad@novahealth.io"

contact = StructuredExtractor().extract(text, Contact)
print(contact.model_dump_json(indent=2))
```

```json
{
  "full_name": "Lina Haddad",
  "email": "lina.haddad@novahealth.io",
  "company": "NovaHealth"
}
```

Run the ready-made example:

```bash
python -m examples.extract_contact
```

## 🧱 Project structure

```
structured-extractor/
├── structured_extractor/
│   ├── __init__.py
│   └── extractor.py        # StructuredExtractor + self-repair logic
├── examples/
│   └── extract_contact.py
├── requirements.txt
└── .env.example
```

## 🛠️ Tech stack

`Python` · `Google Gemini` · `Pydantic v2`

## 📄 License

MIT © [Meriam Inoubli](https://www.linkedin.com/in/mariem-inoubli)
