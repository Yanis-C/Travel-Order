from typing import Optional

from pydantic import BaseModel, Field


class AskSpacyRequest(BaseModel):
    text: str = Field(description="The sentence to analyze")
    model: Optional[str] = Field(default=None, description="Optional spaCy model override")