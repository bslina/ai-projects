import streamlit as st
import os
from groq import Groq
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

# Configuration du client Groq
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def translate_text(text, source_lang, target_lang):
    """
    Traduit le texte de la langue source vers la langue cible en utilisant Groq.
    """
    try:
        prompt = f"""Translate the following text from {source_lang} to {target_lang}.
Only provide the translation without any explanations or additional text.

Text to translate:
{text}"""

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",  # Modèle Groq recommandé
            messages=[
                {"role": "system", "content": "You are a professional translator. Provide only the translation without any additional commentary."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,
            max_tokens=2000
        )
        
        translation = response.choices[0].message.content.strip()
        return translation
    
    except Exception as e:
        return f"Erreur lors de la traduction : {str(e)}"

# Configuration de la page Streamlit
st.set_page_config(
    page_title="Traducteur LLM",
    page_icon="🌐",
    layout="wide"
)

# En-tête de l'application
st.title("🌐 Traducteur utilisant Groq AI")
st.markdown("*Traduction alimentée par l'intelligence artificielle - Powered by Llama 3.3*")
st.divider()

# Créer deux colonnes pour les sélecteurs de langue
col1, col2 = st.columns(2)

# Liste des langues disponibles
languages = [
    "English", "French", "Spanish", "German", "Italian", "Portuguese",
    "Dutch", "Russian", "Chinese", "Japanese", "Korean", "Arabic",
    "Hindi", "Turkish", "Polish", "Swedish", "Norwegian", "Danish",
    "Finnish", "Greek", "Hebrew", "Thai", "Vietnamese", "Indonesian"
]

with col1:
    source_language = st.selectbox(
        "🗣️ Langue source",
        languages,
        index=0  # English par défaut
    )

with col2:
    target_language = st.selectbox(
        "🎯 Langue cible",
        languages,
        index=1  # French par défaut
    )

st.divider()

# Zone de texte pour l'entrée
st.subheader("📝 Texte à traduire")
input_text = st.text_area(
    "Entrez votre texte ici",
    height=200,
    placeholder="Tapez ou collez le texte que vous souhaitez traduire..."
)

# Bouton de traduction
col_button1, col_button2, col_button3 = st.columns([1, 1, 1])

with col_button2:
    translate_button = st.button(
        "🔄 Traduire",
        type="primary",
        use_container_width=True
    )

st.divider()

# Affichage de la traduction
if translate_button:
    if not input_text.strip():
        st.warning("⚠️ Veuillez entrer du texte à traduire.")
    elif source_language == target_language:
        st.warning("⚠️ La langue source et la langue cible doivent être différentes.")
    else:
        with st.spinner("🔄 Traduction en cours..."):
            translation = translate_text(input_text, source_language, target_language)
        
        st.subheader("✅ Traduction")
        st.success(translation)
        
        # Bouton pour copier la traduction
        st.download_button(
            label="📋 Télécharger la traduction",
            data=translation,
            file_name="traduction.txt",
            mime="text/plain"
        )

# Pied de page
st.divider()
st.markdown(
    """
    <div style='text-align: center; color: gray; font-size: 0.9em;'>
    Propulsé par Groq AI (Llama 3.3) | Développé avec Streamlit
    </div>
    """,
    unsafe_allow_html=True
)

# Informations dans la barre latérale
with st.sidebar:
    st.header("ℹ️ À propos")
    st.markdown("""
    Cette application utilise **Groq AI** (modèle Llama 3.3) pour fournir des traductions 
    de haute qualité entre plusieurs langues.
    
    **Fonctionnalités :**
    - ✨ Traduction alimentée par IA
    - 🌍 Support de 24+ langues
    - 🎯 Interface simple et intuitive
    - 📥 Téléchargement des traductions
    - ⚡ Très rapide grâce à Groq
    
    **Comment utiliser :**
    1. Sélectionnez la langue source
    2. Sélectionnez la langue cible
    3. Entrez votre texte
    4. Cliquez sur "Traduire"
    """)
    
    st.divider()
    
    # Vérification de la clé API
    if os.getenv("GROQ_API_KEY"):
        st.success("✅ Clé API Groq configurée")
    else:
        st.error("❌ Clé API non trouvée")
        st.info("Ajoutez GROQ_API_KEY dans votre fichier .env")
