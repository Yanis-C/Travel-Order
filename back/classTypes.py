from typing import Optional

from pydantic import BaseModel, Field


class AskNLPRequest(BaseModel):
    text: str = Field(description="The sentence to analyze")
    model: Optional[str] = Field(default=None, description="Optional NLP model override")

class AskNLPBatchRequest(BaseModel):
    sentences: list[str] = Field(description="List of sentences to analyze")
    model: Optional[str] = Field(default=None, description="Optional NLP model override")

# Response models
class Entity(BaseModel):
    text: str = Field(description="The extracted entity text")
    label: str = Field(description="Entity type (DEPARTURE or DESTINATION)")
    start: int = Field(description="Start character position")
    end: int = Field(description="End character position")

class NLPResponse(BaseModel):
    sentence: str = Field(description="The analyzed sentence")
    entities: list[Entity] = Field(description="List of extracted entities")

class NLPBatchResponse(BaseModel):
    results: list[NLPResponse] = Field(description="List of analysis results")

class NLPModelsResponse(BaseModel):
    models: dict[str, str] = Field(description="Available NLP models")
