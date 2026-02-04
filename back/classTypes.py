from typing import Optional

from pydantic import BaseModel, Field


class AskSpacyRequest(BaseModel):
    text: str = Field(description="The sentence to analyze")
    model: Optional[str] = Field(default=None, description="Optional spaCy model override")

class AskSpacyBatchRequest(BaseModel):
    sentences: list[str] = Field(description="List of sentences to analyze")
    model: Optional[str] = Field(default=None, description="Optional spaCy model override")

# Response models
class Entity(BaseModel):
    text: str = Field(description="The extracted entity text")
    label: str = Field(description="Entity type (DEPARTURE or DESTINATION)")
    start: int = Field(description="Start character position")
    end: int = Field(description="End character position")

class SpacyResponse(BaseModel):
    sentence: str = Field(description="The analyzed sentence")
    entities: list[Entity] = Field(description="List of extracted entities")

class SpacyBatchResponse(BaseModel):
    results: list[SpacyResponse] = Field(description="List of analysis results")

class SpacyModelsResponse(BaseModel):
    models: dict[str, str] = Field(description="Available spaCy models")
