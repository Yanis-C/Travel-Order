import streamlit as st
from apiCalls import callAskSpacy

st.title("Travel order resolver")

# Initialize session state
if 'last_sentence' not in st.session_state:
    st.session_state.last_sentence = None
if 'results' not in st.session_state:
    st.session_state.results = None


# Input & Button
col1, col2 = st.columns([4, 1], vertical_alignment="bottom")

with col1:
    sentence_input = st.text_input("Quel trajet souhaitez-vous effectuer ?", key="sentence", label_visibility="visible")

with col2:
    send_button = st.button("Envoyer")


# Sidebar model selection
models_available = {
    "spacy_travel_order_model_fr": "Spacy - TO French V1",
    "spacy_travel_order_model_blank": "Spacy - TO Blank V1"
}

model_to_key = {v: k for k, v in models_available.items()} # reverse loop

st.sidebar.write("Options")
selected_display = st.sidebar.selectbox("Modèle", list(models_available.values()), key="model_used")

selected_key = model_to_key[selected_display]


# On button submit
if send_button:
    if sentence_input:
        st.session_state.last_sentence = sentence_input
        st.write(sentence_input)
        
        with st.spinner("Analyse en cours..."):
            try:
                model_type, model_name = selected_key.split("_", 1)
                print(f"Sending request to API with model {model_name} type {model_type} and sentence: {sentence_input}")

                if (model_type == "spacy"):
                    response_json = callAskSpacy(sentence_input, model_name)
                else:
                    st.error(f"Type de modèle inconnu: {model_type}")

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