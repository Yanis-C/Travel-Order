import os
from dotenv import load_dotenv

from contextlib import asynccontextmanager
from fastapi import FastAPI

from services.NLPSpacy import ask_nlp_api, load_models
from classTypes import AskSpacyRequest

load_dotenv()

DEFAULT_SPACY_MODEL = os.getenv("SPACY_DEFAULT_MODEL", "travel_order_model_fr")

spacy_models = {}
spacy_models_list = {
    "travel_order_model_fr": "Model Travel Order French",
    "travel_order_model_blank": "Model Travel Order Blank"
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


@app.get("/spacyList")
async def list_spacy_models():
    return {"models": spacy_models_list}

@app.post("/askSpacy")
async def ask_spacy(body: AskSpacyRequest):
    text = body.text
    model = body.model or "travel_order_model_fr"
    print(f"ask_spacy called with text: {text}, model: {model}")
    model_to_use = spacy_models.get(model)

    result = ask_nlp_api(text, model_to_use)
    print(f"Entities extracted: {result}")
    return {"sentence": text, "entities": result}
