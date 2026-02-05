import random
import json
import pandas as pd
from string import Formatter

## Permet la création de phrases à partir des jeux de données, et fournit un dataset au format json

def normalize_text(text):
    """Normalize text by converting to lowercase and removing accents."""
    import unicodedata
    text = text.lower()
    text = unicodedata.normalize('NFD', text)
    text = ''.join(char for char in text if unicodedata.category(char) != 'Mn')
    return text

stations_dataset = pd.read_csv('models_training/datasets/csv/frequentation-gares.csv', sep=';')
stations_dataset = stations_dataset[stations_dataset['Total Voyageurs 2024'] > 1000000]
ENTRIES = stations_dataset['Nom de la gare'].tolist()

TIMES = [
    "demain", "ce soir", "lundi prochain", "à 14h", "vers 10 heures",
    "le 15 mars", "ce week-end", "en fin de journée", "mardi à 8h30",
    "tout de suite", "après-demain", "avant midi", "dans l'après-midi",
    "ce matin", "tôt le matin", "à 17h", "en soirée", "samedi à 15h",
    "vendredi soir", "le 22 avril", "entre 13h et 14h", "ce vendredi",
    "pour ce jeudi", "ce mercredi matin", "le week-end prochain",
    "la semaine prochaine", "après le déjeuner", "dès que possible", "fin de matinée",
    "avant le dîner", "au plus tôt", "dans deux jours"
]

TIMES_NORMALIZED = [
    normalize_text(t) for t in TIMES
]

TEMPLATES = [
    # Formal/standard requests
    "je voudrais un billet {departure} {destination}",
    "je souhaite me rendre à {destination} depuis {departure}",
    "A quelle heure y a t il des trains vers {destination} en partance de {departure} ?",
    "comment me rendre a {destination} depuis {departure}",
    "je veux aller à {destination} en partant de {departure}",
    "je cherche un trajet de {departure} a {destination}",
    "Billet de train {departure} {destination}",
    "quels sont les horaires pour {destination} au départ de {departure}",
    "est ce qu il y a un train de {departure} a {destination}",
    "Trajet {departure} {destination} le moins cher",
    "{departure} vers {destination}",
    "quels sont les prochains départs de {departure} à destination de {destination}",
    "Reserver un billet entre {departure} et {destination}",
    "je cherche a voyager de {departure} a {destination}",
    "possibilité d aller à {destination} depuis {departure}",
    "{departure} destination {destination}",
    "Existe t-il un trajet de {departure} a {destination}",
    "quand part le prochain train pour {destination} depuis {departure}",
    "aller simple {departure} {destination}",
    "Combien coûte un billet de {departure} à {destination}",
    "je voudrais partir de {departure} a {destination}",
    "quels itinéraires pour aller à {destination} à partir de {departure}",
    "Je souhaite aller a {destination} depuis {departure}",
    "partons de {departure} vers {destination}",
    "{destination} en provenance de {departure}",
    "Allons de {departure} à destination de {destination}",
    "partons de {departure} {destination} nous attend",
    "{departure} à {destination}",
    "{departure} partir {destination}",
    "le voyage {departure} {destination}",
    "je souhaite aller de {departure} a {destination}",
    "Mon trajet {departure} vers {destination}",
    "donne le {departure} {destination} stp",
    "le {departure} {destination} est dispo ?",
    "jveux aller de {departure} a {destination}",
    "on part de {departure} pour aller a {destination}",
    "on est à {departure} on veut décaler à {destination}",
    "Je pars de {departure} je vais aller a {destination}",
    "comment je me déplace à {destination} de {departure}",
    "a {departure} je pars a {destination}",
    "Je pars de {departure} et je veux aller à {destination}",
    "nous voulons aller a {destination} nous partons de {departure}",
    "je m échappe à {destination} il y a des billets depuis {departure}",
    "Il va a {destination} en partant de {departure}",
    "je suis situé à {departure} un train pour {destination} est-il disponible",
    "je souhaite aller de {departure} vers {destination}",
    "Puis je partir de {departure} et arriver à {destination}",
    "le trajet {departure} {destination}, il est disponible ?",
    "billet {departure} {destination} svp",
    "Je cherche un {departure} - {destination}",
    "{departure} -> {destination} pour moi svp",
    
    # Informal/SMS style
    "train pour {destination} depuis {departure} ?",
    "ya un train {departure} {destination} ?",
    "besoin daller a {destination} je suis a {departure}",
    "comment jfais pour aller a {destination} de {departure}",
    "faut que jaille a {destination} depuis {departure}",
    "jdois aller a {destination} jepars de {departure}",
    "un truc pour {destination} au depart de {departure}",
    "{departure} {destination} ca marche ?",
    "jvais a {destination} depuis {departure}",
    "jsuis a {departure} jveux aller a {destination}",
    
    # Questions/interrogative forms
    "Peut on aller de {departure} vers {destination} ?",
    "Y a t il un train de {departure} a {destination} ?",
    "C est possible {departure} {destination} ?",
    "Comment faire pour aller de {departure} a {destination} ?",
    "Quel train prendre de {departure} pour {destination} ?",
    "On peut partir de {departure} et arriver a {destination} ?",
    "Il existe un trajet {departure}, {destination} ?",
    
    # Reversed/varied word order
    "{destination} svp, je pars de {departure}",
    "Pour aller a {destination}, je suis a {departure}",
    "Direction {destination}, depart de {departure}",
    "Arrivee {destination}, depart {departure}",
    "{destination} en partant de {departure}, c est possible ?",
    "Vers {destination} au depart de {departure}",
    "partir a {destination} depuis {departure}",
    
    # With typos/common mistakes
    "je voudrai aller a {destination} depuis {departure}",
    "aler a {destination} depuis {departure}",
    "un bilet {departure} {destination}",
    "trajet de {departure} ver {destination}",
    "je veu aller de {departure} a {destination}",
    
    # Contextual/natural
    "je dois me rendre a {destination} je suis actuellement a {departure}",
    "comment rejoindre {destination} en partant de {departure}",
    "je me trouve a {departure} et je veux rejoindre {destination}",
    "besoin de voyager de {departure} a {destination}",
    "faut que je parte de {departure} pour aller a {destination}",
    "je cherche a me deplacer de {departure} vers {destination}",
    "je voudrais rejoindre {destination} depuis {departure}",
    
    # Arrow/shorthand notation
    "{departure} => {destination}",
    "{departure} > {destination}",
    "{departure} - {destination}",
    "trajet: {departure} -> {destination}",
]

LABELS = {"departure": "DEPARTURE", "destination": "DESTINATION"}

# Synonym variations to add diversity
SYNONYMS = {
    "depuis": ["de", "au depart de", "en partant de", "a partir de"],
    "vers": ["a", "pour", "direction", "destination"],
    "à": ["a", "vers", "pour"],
    "train": ["TGV", "TER", "transport"],
    "billet": ["ticket", "titre de transport"],
    "trajet": ["voyage", "parcours", "itineraire"],
}

def apply_synonyms(text):
    #Randomly replace words with synonyms
    if random.random() < 0.15:  # 15% chance
        for word, synonyms in SYNONYMS.items():
            if word in text and random.random() < 0.5:
                text = text.replace(word, random.choice(synonyms), 1)
    return text

def add_random_variations(text):
    #Add natural variations that DON'T change text length (to preserve entity alignment)
    
    # 15% chance: remove some accents
    if random.random() < 0.15:
        text = text.replace("à", "a").replace("é", "e").replace("è", "e").replace("ê", "e")
    
    # 10% chance: remove punctuation
    if random.random() < 0.10:
        text = text.replace("?", " ").replace("!", " ").replace(",", " ").replace("-", " ")
    
    return text

def generate_example():
    template = random.choice(TEMPLATES)
    departure, destination = random.sample(ENTRIES, 2)

    # Randomly downcase some entries to add variability
    if random.random() < 0.3:
        departure = departure.lower()
    if random.random() < 0.3:
        destination = destination.lower()
    
    # Apply synonym variations to template (commented out)
    #template = apply_synonyms(template)

    values = {"departure": departure, "destination": destination}

    entities = []
    parts = []
    pos = 0

    for literal, field_name, _, _ in Formatter().parse(template):
        parts.append(literal)
        pos += len(literal)

        if field_name:
            value = values[field_name]
            entities.append({"start": pos, "end": pos + len(value), "label": LABELS[field_name]})
            parts.append(value)
            pos += len(value)

    final_text = "".join(parts)
    
    # Apply random variations (accents, spacing, etc.)
    final_text = add_random_variations(final_text)
    
    return {"text": final_text, "entities": entities}

def generate_dataset(n=500):
    return [generate_example() for _ in range(n)]




# ----------------------------------------------------
version = "v1"

json_dataset = generate_dataset(2000)  # Increased from 1200 to 2000

with open(f'models_training/datasets/json/TO-dataset-{version}.json', 'w', encoding='utf-8') as f:
    json.dump(json_dataset, f, ensure_ascii=False, indent=4)

print(f"Dataset generated with {len(json_dataset)} examples.")
print(f"Templates used: {len(TEMPLATES)}")
print("\nSample variations:")
for i in range(5):
    print(f"  {json_dataset[i]['text']}")