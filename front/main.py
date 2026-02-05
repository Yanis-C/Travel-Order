import streamlit as st
import pandas as pd
from apiCalls import callAskNLP, callAskNLPBatch, getNLPList

st.title("Travel order resolver")

# Initialize session state
if 'last_sentence' not in st.session_state:
    st.session_state.last_sentence = None
if 'results' not in st.session_state:
    st.session_state.results = None
if 'batch_results' not in st.session_state:
    st.session_state.batch_results = None


# Input & Button
col1, col2 = st.columns([4, 1], vertical_alignment="bottom")

with col1:
    sentence_input = st.text_input("Quel trajet souhaitez-vous effectuer ?", key="sentence", label_visibility="visible")

with col2:
    send_button = st.button("Envoyer")


# Sidebar model selection - fetch from API (cached)
@st.cache_data(ttl=600)  # Cache for 10 minutes
def get_models():
    return getNLPList()

models_available = get_models()  # {model_key: display_name}
if not models_available:
    st.sidebar.error("Impossible de charger les modèles depuis l'API")
    models_available = {"travel_order_model_fr": "spaCy - TO French V1 (fallback)"}

model_to_key = {v: k for k, v in models_available.items()}  # reverse lookup

st.sidebar.write("Options")
selected_display = st.sidebar.selectbox("Modèle", list(models_available.values()), key="model_used")

selected_model = model_to_key[selected_display]


# On button submit
if send_button:
    if sentence_input:
        st.session_state.last_sentence = sentence_input
        st.write(sentence_input)
        
        with st.spinner("Analyse en cours..."):
            try:
                print(f"Sending request to API with model {selected_model} and sentence: {sentence_input}")
                response_json = callAskNLP(sentence_input, selected_model)

                if 'error' in response_json:
                    st.error(f"Erreur lors de l'appel API: {response_json['error']}")
                else:
                    st.session_state.results = response_json
            except Exception as e:
                print(e)
                st.error(f"Erreur: {str(e)}")
    else:
        st.warning("Veuillez entrer une phrase à analyser.")


# Show results
if st.session_state.results:
    st.success("Analyse terminée !")
    with st.container():
        st.subheader("Résultats")
        entities = st.session_state.results.get('entities', [])
        if entities:
            st.write("**Entités détectées:**")
            for ent in entities:
                st.markdown(f"- **{ent['label']}**: {ent['text']}")
        else:
            st.info("Aucune entité détectée.")


# --- FILE PROCESSING SECTION ---
st.divider()
st.subheader("Traitement par fichier")

uploaded_file = st.file_uploader(
    "Charger un fichier (TXT ou CSV)", 
    type=["txt", "csv"],
    help="TXT: une phrase par ligne. CSV: colonne 'text' ou première colonne."
)

if uploaded_file is not None:
    # Parse file content
    sentences = []
    
    if uploaded_file.name.endswith('.csv'):
        df = pd.read_csv(uploaded_file)
        # Use 'text' column if exists, otherwise first column
        if 'text' in df.columns:
            sentences = df['text'].dropna().tolist()
        else:
            sentences = df.iloc[:, 0].dropna().tolist()
    else:  # TXT file
        content = uploaded_file.read().decode('utf-8')
        lines = [line.strip() for line in content.split('\n') if line.strip()]
        # Remove leading "number," pattern (e.g., "1,text" -> "text")
        sentences = []
        for line in lines:
            if ',' in line and line.split(',', 1)[0].isdigit():
                sentences.append(line.split(',', 1)[1].strip())
            else:
                sentences.append(line)
    
    st.info(f"{len(sentences)} phrases détectées dans le fichier")
    
    # Show preview
    with st.expander("Aperçu des phrases"):
        for i, sent in enumerate(sentences[:10]):
            st.write(f"{i+1}. {sent}")
        if len(sentences) > 10:
            st.write(f"... et {len(sentences) - 10} autres")
    
    # Process button
    if st.button("Analyser le fichier", key="batch_btn"):
        with st.spinner(f"Analyse de {len(sentences)} phrases en cours..."):
            try:
                response_json = callAskNLPBatch(sentences, selected_model)
                
                if 'error' in response_json:
                    st.error(f"Erreur: {response_json['error']}")
                else:
                    st.session_state.batch_results = response_json.get('results', [])
            except Exception as e:
                st.error(f"Erreur: {str(e)}")

# Show batch results
if st.session_state.batch_results:
    st.success(f"Analyse de {len(st.session_state.batch_results)} phrases terminée !")
    
    # Prepare data for both views
    rows = []
    for result in st.session_state.batch_results:
        sentence = result.get('sentence', '')
        entities = result.get('entities', [])
        departures = [e['text'] for e in entities if e['label'] == 'DEPARTURE']
        destinations = [e['text'] for e in entities if e['label'] == 'DESTINATION']
        rows.append({
            'Phrase': sentence,
            'Départ': ' | '.join(departures) if departures else '',
            'Destination': ' | '.join(destinations) if destinations else ''
        })
    df_results = pd.DataFrame(rows)
    
    # Tabs for different views
    tab_table, tab_details = st.tabs(["Tableau", "Détails"])
    
    with tab_table:
        st.dataframe(df_results, use_container_width=True)
    
    with tab_details:
        for i, result in enumerate(st.session_state.batch_results):
            sentence = result.get('sentence', '')
            entities = result.get('entities', [])
            
            with st.expander(f"{i+1}. {sentence[:50]}..." if len(sentence) > 50 else f"{i+1}. {sentence}"):
                st.write(f"**Phrase:** {sentence}")
                if entities:
                    st.write("**Entités détectées:**")
                    for ent in entities:
                        st.markdown(f"- **{ent['label']}**: {ent['text']}")
                else:
                    st.info("Aucune entité détectée.")