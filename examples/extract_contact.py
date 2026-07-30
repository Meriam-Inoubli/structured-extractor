"""Example: extract a structured contact from a messy paragraph."""
from pydantic import BaseModel, Field

from structured_extractor import StructuredExtractor


class Contact(BaseModel):
    full_name: str = Field(description="Person's full name")
    email: str | None = Field(default=None, description="Email address")
    company: str | None = Field(default=None, description="Company / organization")
    role: str | None = Field(default=None, description="Job title or role")


TEXT = (
    "Hi! I'm Dr. Lina Haddad, Head of Data at NovaHealth. "
    "Feel free to reach out at lina.haddad@novahealth.io — happy to chat."
)

if __name__ == "__main__":
    contact = StructuredExtractor().extract(TEXT, Contact)
    print(contact.model_dump_json(indent=2))
