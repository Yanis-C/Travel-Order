import spacy
from spacy import displacy
from pathlib import Path

parent_path = Path(__file__).parent.parent.parent
model_folder = parent_path / "models" / "spaCy"


def load_models(models: list[str]):
    print("load_models", parent_path, model_folder, models)
    loaded_models = {}
    for model in models:
        loaded_models[model] = spacy.load(model_folder / model)
    return loaded_models
    

def ask_nlp(sentence: str, nlp_model):
    return nlp_model(sentence)

def ask_nlp_api(text: str, nlp_model):
    doc = nlp_model(text)
    
    print("ents found:", doc.ents)
    entities = [{"text": ent.text, "start": ent.start_char, "end": ent.end_char, "label": ent.label_} for ent in doc.ents]
    print("Entities found:", entities)
    return entities


"""sentence = input("Entrez votre phrase de demande de billet de train : ")
doc = ask_nlp(sentence)
for ent in doc.ents:
    print(f"{ent.label_}: {ent.text}")"""