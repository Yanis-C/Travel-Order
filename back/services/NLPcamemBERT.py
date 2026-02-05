from transformers import AutoTokenizer, AutoModelForTokenClassification
from transformers import pipeline
from pathlib import Path

parent_path = Path(__file__).parent.parent.parent
model_folder = parent_path / "models" / "BERT"


def load_models(models: list[str]):
    print("camemBERT load_models", parent_path, model_folder, models)
    loaded_models = {}
    for model_name in models:
        path = model_folder / model_name
        tokenizer = AutoTokenizer.from_pretrained(path)
        model = AutoModelForTokenClassification.from_pretrained(path)
        loaded_models[model_name] = {"tokenizer": tokenizer, "model": model}
    return loaded_models
    

def ask_nlp_api(text: str, nlp_model):
    if (not nlp_model) or ("model" not in nlp_model) or ("tokenizer" not in nlp_model):
        print("Invalid model provided to ask_nlp_api")
        return []
    
    nlp = pipeline('ner', model=nlp_model["model"], tokenizer=nlp_model["tokenizer"], aggregation_strategy="simple")
    result = nlp(text)
    
    print("[Debug] camemBERT result:", result)
    entities = [{"text": ent["word"], "start": ent["start"], "end": ent["end"], "label": ent["entity_group"]} for ent in result]
    return entities


"""sentence = input("Entrez votre phrase de demande de billet de train : ")
entities = ask_nlp_api(sentence, nlp_model={"model": model, "tokenizer": tokenizer})
"""