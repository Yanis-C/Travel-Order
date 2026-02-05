import os
from dotenv import load_dotenv

from contextlib import asynccontextmanager
from fastapi import FastAPI

from services.NLPcamemBERT import ask_nlp_api as ask_bert_api, load_models as load_bert_models
from services.NLPSpacy import ask_nlp_api as ask_spacy_api, load_models as load_spacy_models
from classTypes import (
    AskNLPBatchRequest, 
    AskNLPRequest,
    NLPModelsResponse,
    NLPResponse,
    NLPBatchResponse,
)

load_dotenv()

DEFAULT_SPACY_MODEL = os.getenv("SPACY_DEFAULT_MODEL", "travel_order_model_fr")

spacy_models_loaded = {}
#Display in list
spacy_models_list = {
    "travel_order_model_fr": "spaCy Model Order base",
    "TO_model_v1_fr": "spaCy Model v1 (fr_md)",
    "TO_model_v1_blank": "spaCy Model v1 (blank)",
    "TO_model_v2.0_fr": "spaCy Model v2.0 (fr_md)",
    "TO_model_v2.0_blank": "spaCy Model v2.0 (blank)",
    "TO_model_v2.1_fr": "spaCy Model v2.1 (fr_lg)",
}

bert_models_loaded = {}
bert_models_list = {
    "camembert-ner-travel-v1.1": "CamemBERT Model v1.1",
}


@asynccontextmanager
async def lifespan(app: FastAPI):
    global spacy_models_loaded, bert_models_loaded
    print("Loading spaCy models...")
    spacy_models_names = list(spacy_models_list.keys())
    spacy_models_loaded = load_spacy_models(spacy_models_names)
    print("spaCy models loaded.", spacy_models_loaded.keys())

    print("Loading BERT models...")
    bert_models_names = list(bert_models_list.keys())
    bert_models_loaded = load_bert_models(bert_models_names)
    print("BERT models loaded.", bert_models_loaded.keys())

    yield
    # Cleanup if needed
    spacy_models_loaded.clear()
    bert_models_loaded.clear()

app = FastAPI(lifespan=lifespan)


@app.get("/nlpList", response_model=NLPModelsResponse)
async def list_nlp_models():
    """List all available NLP models (spaCy + BERT)"""
    all_models = {**spacy_models_list, **bert_models_list}
    return {"models": all_models}


@app.post("/askNLP", response_model=NLPResponse)
async def ask_nlp(body: AskNLPRequest):
    text = body.text
    model = body.model or "travel_order_model_fr"
    print(f"ask_nlp called with text: {text}, model: {model}")
    
    # Check if model is BERT or spaCy
    if model in bert_models_loaded:
        model_to_use = bert_models_loaded.get(model)
        result = ask_bert_api(text, model_to_use)
    else:
        model_to_use = spacy_models_loaded.get(model)
        result = ask_spacy_api(text, model_to_use)
    
    print(f"Entities extracted: {result}")
    return {"sentence": text, "entities": result}


@app.post("/askNLPBatch", response_model=NLPBatchResponse)
async def ask_nlp_batch(body: AskNLPBatchRequest):
    sentences = body.sentences
    model = body.model or "travel_order_model_fr"
    print(f"ask_nlp_batch called with {len(sentences)} sentences, model: {model}")
    
    # Check if model is BERT or spaCy
    is_bert = model in bert_models_loaded

    model_to_use = bert_models_loaded.get(model) if is_bert else spacy_models_loaded.get(model)
    ask_api = ask_bert_api if is_bert else ask_spacy_api

    results = []
    for text in sentences:
        result = ask_api(text, model_to_use)
        results.append({"sentence": text, "entities": result})
        print(f"Processed sentence: {text}, Entities extracted: {result}")
    return {"results": results}