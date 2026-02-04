# Travel Order Resolver - Assistant IA pour Billets de Train

## 📋 Présentation du Projet

Ce projet est un système de résolution de demandes de voyages en train utilisant l'intelligence artificielle et le traitement du langage naturel (NLP). Le système extrait automatiquement les informations de voyage (départ, destination) à partir de requêtes en langage naturel grâce à la NER (Named Entity Recognition) de spaCy & BERT.

## 🏗️ Architecture

Le projet suit une architecture client-serveur avec trois composants principaux :

### Backend
- Serveur FastAPI avec deux endpoints :
    - `GET /spacyList` : Liste les modèles spaCy disponibles
    - `POST /askSpacy` : Traite les requêtes de voyage avec NER
- Service NLP gérant le chargement des modèles et l'extraction d'entités
- Modèles Pydantic pour la validation des requêtes/réponses

### Frontend
- Interface web Streamlit pour les interactions utilisateur
- Client API pour la communication avec le backend

### Modèles (`models/`)
- **`models/spaCy/`** : Contient les modèles spaCy entraînés (travel_order_model_fr, travel_order_model_blank)
- **`models/BERT/`** : Réservé pour les modèles BERT

## 📊 Jeux de Données

Le projet inclut plusieurs datasets dans `models_training/datasets/` :
- **`liste-des-gares.csv`** : Liste complète des gares françaises
- **`liste-des-gares-voyageur.csv`** : Gares voyageurs
- **`frequentation-gares.csv`** : Données de fréquentation des gares
Ces jeux de données proviennent du [site officiel de la SNCF](https://ressources.data.sncf.com/explore/dataset/liste-des-gares/table/).

Ces jeux de données contiennent chacun une liste des gares françaises.

## 🔧 Entraînement des Modèles

Le dataset d'entraînement (`models_training/datasets/spaCy/travel-order-dataset.json`) contient 600 exemples annotés avec différents patterns de phrases.

Pour générer de nouveaux exemples d'entraînement :
```bash
python models_training/generate-spacy.py
```

Pour entraîner un modèle, utilisez le notebook :
```bash
jupyter notebook models_training/train-spacy.ipynb
```

## 🏷️ Types d'Entités Reconnues

Les modèles reconnaissent trois types d'entités :
- **DEPARTURE** : Lieu de départ
- **DESTINATION** : Lieu d'arrivée

## 🚀 Installation

### 1. Créer et activer l'environnement virtuel

**Windows (PowerShell) :**
```powershell
python -m venv .venv
.venv\Scripts\activate.ps1
```

**Linux/Mac :**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Installer les dépendances

```bash
pip install -r requirements.txt
```
Or
```bash
uv pip install -r requirements.txt
```

## 💻 Utilisation

### Démarrer le serveur Backend

```bash
fastapi dev back\main.py
```
L'API sera disponible sur `http://localhost:8000`

### Démarrer l'interface Frontend

```bash
streamlit run front\main.py
```
L'interface web s'ouvrira sur `http://localhost:8501`

### Modèles Disponibles

- **Spacy - TO French V1** : Modèle basé sur le corpus de langue française (`travel_order_model_fr`)
- **Spacy - TO Blank V1** : Modèle entraîné depuis zéro (`travel_order_model_blank`)

## 📝 Exemples de Requêtes

Le système peut comprendre différents formats de demandes :

- "je voudrais un billet Écouen - Ézanville Arpajon pour le 15 mars"
- "trajet de Paris à Lyon demain matin"
- "comment me rendre à Gargan depuis Val de Fontenay à 14h"
- "un aller pour Marseille ce soir"
- "billet de train de Bordeaux à Toulouse lundi prochain"

## ⚙️ Configuration

Les variables d'environnement peuvent être définies dans un fichier `.env` :
```env
SPACY_DEFAULT_MODEL=travel_order_model_fr
```

## 📁 Structure du Projet

```
.
├── back/                          # API Backend
│   ├── main.py                   # Application FastAPI
│   ├── services/
│   │   └── NLPSpacy.py          # Service de traitement NLP
│   └── classTypes.py            # Modèles de données
├── front/                        # Interface utilisateur
│   ├── main.py                  # Application Streamlit
│   └── apiCalls.py              # Client API
├── models/                       # Modèles ML entraînés
│   ├── spaCy/                   # Modèles spaCy entraînés
│   │   ├── travel_order_model_fr/   # Modèle basé sur corpus français
│   │   └── travel_order_model_blank/# Modèle entraîné depuis zéro
│   └── BERT/                    # Modèles BERT entraînés
├── models_training/             # Scripts et datasets d'entraînement
│   ├── datasets/                # Données d'entraînement
│   │   ├── csv/                # CSV des gares SNCF
│   │   ├── spaCy/              # Datasets annotés spaCy
│   │   └── BERT/               # Datasets BERT
│   ├── generate-spacy.py        # Générateur de dataset
│   └── train-spacy.ipynb        # Notebook d'entraînement
├── .env                         # Configuration environnement
├── .gitignore                   # Fichiers ignorés par Git
├── requirements.txt             # Dépendances Python
└── README.md                    # Ce fichier
```

## 🛠️ Technologies Utilisées

- **spaCy 3.8+** : Framework NLP pour la reconnaissance d'entités
- **FastAPI** : Framework web Python moderne
- **Streamlit** : Interface web interactive

## 📄 Licence

Veuillez consulter les licences des modèles :
- Le modèle français est basé sur `fr_core_news_md` (LGPL-LR)
- Les datasets peuvent avoir des licences spécifiques

## 👥 Auteurs

Projet développé dans le cadre du cursus Epitech - IA

---
