import os
from dotenv import load_dotenv

from contextlib import asynccontextmanager
from fastapi import FastAPI

from services.NLPSpacy import ask_nlp_api, load_models
from classTypes import (
    AskSpacyBatchRequest, 
    AskSpacyRequest,
    SpacyModelsResponse,
    SpacyResponse,
    SpacyBatchResponse,
)

load_dotenv()

DEFAULT_SPACY_MODEL = os.getenv("SPACY_DEFAULT_MODEL", "travel_order_model_fr")

spacy_models = {}
#Display in list
spacy_models_list = {
    "TO_model_v2.1_fr": "Travel Order Model v2.1 (fr_lg)",
    "TO_model_v2.1_blank": "Travel Order Model v2.1 (Blank)",
}

all_spacy_list = {
    "travel_order_model_fr": "Model Travel Order French",
    "travel_order_model_blank": "Model Travel Order Blank",
    "TO_model_v1_fr": "Travel Order Model v2.0 (fr_md)",
    "TO_model_v1_blank": "Travel Order Model v2.0 (Blank)",
    "TO_model_v2.0_fr": "Travel Order Model v2.0 (fr_md)",
    "TO_model_v2.0_blank": "Travel Order Model v2.0 (Blank)",
    "TO_model_v2.1_fr": "Travel Order Model v2.1 (fr_lg)",
    "TO_model_v2.1_blank": "Travel Order Model v2.1 (Blank)",
}

@asynccontextmanager
async def lifespan(app: FastAPI):
    global spacy_models
    print("Loading spaCy models...")
    spacy_models_names = list(spacy_models_list.keys())
    spacy_models = load_models(spacy_models_names)
    print("spaCy models loaded.", spacy_models.keys())
    yield
    # Cleanup if needed
    spacy_models.clear()

app = FastAPI(lifespan=lifespan)


@app.get("/spacyList", response_model=SpacyModelsResponse)
async def list_spacy_models():
    return {"models": spacy_models_list}

@app.post("/askSpacy", response_model=SpacyResponse)
async def ask_spacy(body: AskSpacyRequest):
    text = body.text
    model = body.model or "travel_order_model_fr"
    print(f"ask_spacy called with text: {text}, model: {model}")
    model_to_use = spacy_models.get(model)

    result = ask_nlp_api(text, model_to_use)
    print(f"Entities extracted: {result}")
    return {"sentence": text, "entities": result}

@app.post("/askSpacyBatch", response_model=SpacyBatchResponse)
async def ask_spacy_batch(body: AskSpacyBatchRequest):
    sentences = body.sentences
    model = body.model or "travel_order_model_fr"
    print(f"ask_spacy_batch called with {len(sentences)} sentences, model: {model}")
    model_to_use = spacy_models.get(model)

    results = []
    for text in sentences:
        result = ask_nlp_api(text, model_to_use)
        results.append({"sentence": text, "entities": result})
        print(f"Processed sentence: {text}, Entities extracted: {result}")
    return {"results": results}