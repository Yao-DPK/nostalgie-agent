# app.py
import streamlit as st
from agent import NostalgieAgent
from PIL import Image

st.set_page_config(page_title="Agent Nostalgie", page_icon="📻")

# Personnalisation visuelle rétro
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
    }
    .retro-box {
        background: rgba(255, 255, 255, 0.1);
        border-radius: 10px;
        padding: 20px;
        border: 2px solid #ffd700;
    }
    </style>
""", unsafe_allow_html=True)

st.title("📻 Agent Nostalgie - Le Voyageur Temporel")
st.markdown("*Ravivez vos souvenirs, explorez les époques*")

# Initialisation de l'agent
if 'agent' not in st.session_state:
    st.session_state.agent = NostalgieAgent()

# Interface principale
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 🎮 Mode Interactif")
    user_input = st.text_input("Posez votre question nostalgique :", 
                               placeholder="Ex: 'Que se passait-il en 1987 pour un ado de 15 ans ?'")
    
    if st.button("Voyager dans le temps"):
        with st.spinner("Recherche dans les archives temporelles..."):
            response = st.session_state.agent.agent.run(user_input)
            st.success("Voyage temporel réussi !")
            st.markdown(f"**Réponse :** {response}")

with col2:
    st.markdown("### 📅 Mode Chronologie")
    year = st.slider("Choisissez une année", 1970, 2010, 1995)
    
    if st.button("Générer un souvenir"):
        # Génération automatique pour l'année
        context = f"Génère un souvenir immersif pour l'année {year}"
        with st.spinner(f"Réveil des souvenirs de {year}..."):
            memory = st.session_state.agent.agent.run(context)
            st.markdown(f"### ✨ Souvenir de {year}")
            st.info(memory)

# Ajout d'une fonction de partage
st.markdown("---")
st.markdown("### 📤 Partagez votre souvenir")
if st.button("Générer une carte postale nostalgique"):
    # Génère une image avec le souvenir
    st.image("https://via.placeholder.com/400x200?text=Carte+Postale+Nostalgique")