# spaCy Dataset Versions - Evolution

## TO-dataset-base.json
- **600 examples** | Entities: `DEPARTURE`, `DESTINATION`, `TIME`
- Initial baseline with time extraction
- Formal language, limited template variety
- ✅ Real French stations (>1M passengers/year)
- From frequentation-gares.csv

## TO-dataset-v1.json
**Improvements from base:**
- ❌ Removed `TIME` entities → focus on location extraction only
- ✅ **+400 examples** (600 → 1,000)
- ✅ More template patterns (~50 templates)

## TO-dataset-v1.1.json
**Improvements from base:**
- ✅ **+200 examples** (1,000 → 1,200)
- Random case changes (30%) in cities name

**Model Performance:**
- `TO_model_v1_fr`: Precision 80.89% | Recall 82.92% | F1 81.89%
- `TO_model_v1_blank`: Precision 98.10% | Recall 96.67% | F1 97.38% (maybe overtraining)

## TO-dataset-v2.json
**Improvements from v1.0:**
- ✅ **+800 examples** (1,000 → 1,200)
- ✅ **+90 diverse templates** (formal, informal, SMS style, shorthand)
- ✅ **Natural variations**:
  - Synonym substitutions ("depuis" → "de", "au départ de")
  - Common typos ("bilet", "aler", "ver")
  - Accent removal (20%)
  - Spacing variations
- ✅ Better robustness for real-world user input

**Model Performance (70/10/20 split):**
- `TO_model_v2_fr`: Precision 88.50% | Recall 84.62% | F1 86.52%

## TO-dataset-v2.1.json (Current - Recommended)
**Improvements from v2.0:**
- ✅ **Uses `fr_core_news_lg`** instead of `fr_core_news_md` for better base model
- ❌ **Removed synonym substitutions** due to difficulties with "depuis" handling
- ✅ Maintains typos, accent removal, and spacing variations
- ✅ Improved entity recognition accuracy
- Uses 50 epoch max. for model

**Model Performance (70/10/20 split):**
- `TO_model_v2.1_fr`: Precision: 81.20% Recall: 82.62% F1-Score: 81.91%
---

| Version | Examples | Entities | Templates | Key Feature |
|---------|----------|----------|-----------|-------------|
| base    | 600      | 3 types  | ~15       | TIME included |
| v1.0    | 1,000    | 2 types  | ~50       | Location focus |
| v1.1    | 1,200    | 2 types  | ~50       | Downcase |
| v2.0    | 2,000    | 2 types  | ~90       | Typos + variations |
| **v2.1** | **2,000** | **2 types** | **~90** | **french_lg + no synonyms** |


# Unified dataset versions
Now we will use a dataset in a format BERT can use to train. This format will also be converted to spacy format (by python exported function unified_to_spacy)