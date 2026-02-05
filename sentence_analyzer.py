"""
SENTENCE ANALYZER APP
=====================
Application d'analyse de phrases avec LangChain, Groq et Streamlit
Utilise des Runnables Parallèles et Output Parsers

Version avec support .env pour la clé API
"""

import os
import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableParallel, RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

# ============================================================================
# CHARGEMENT DES VARIABLES D'ENVIRONNEMENT
# ============================================================================
load_dotenv()  # Charge le fichier .env

# ============================================================================
# CONFIGURATION DE LA PAGE STREAMLIT
# ============================================================================
st.set_page_config(
    page_title="Sentence Analyzer",
    page_icon="🔍",
    layout="wide"
)

# ============================================================================
# EN-TÊTE DE L'APPLICATION
# ============================================================================
st.title("🔍 Sentence Analyzer App")
st.markdown("Analysez vos phrases avec l'IA - Sentiment, Topic et Questions de suivi")

# ============================================================================
# BARRE LATÉRALE (SIDEBAR) - CONFIGURATION
# ============================================================================
with st.sidebar:
    st.header("⚙️ Configuration")
    
    # Charger la clé API depuis .env
    api_key_from_env = os.getenv("GROQ_API_KEY", "")
    
    # Si la clé existe dans .env, l'utiliser et afficher un message
    if api_key_from_env and api_key_from_env != "gsk_votre_cle_api_ici":
        groq_api_key = api_key_from_env
        st.success("✅ Clé API chargée depuis .env")
        st.caption(f"Clé : {groq_api_key[:20]}...")
    else:
        # Sinon, demander à l'utilisateur de l'entrer manuellement
        st.warning("⚠️ Clé API non trouvée dans .env")
        groq_api_key = st.text_input(
            "Groq API Key", 
            type="password", 
            help="Entrez votre clé API Groq ou configurez le fichier .env"
        )
    
    st.markdown("---")
    
    # Informations sur les fonctionnalités
    st.markdown("### 📊 Fonctionnalités")
    st.markdown("✅ Analyse de sentiment")
    st.markdown("✅ Détection du sujet principal")
    st.markdown("✅ Questions de follow-up")
    
    st.markdown("---")
    
    # Instructions d'utilisation
    st.markdown("### ℹ️ Instructions")
    st.markdown("1. Configurez votre clé API dans `.env`")
    st.markdown("2. Saisissez une ou plusieurs phrases")
    st.markdown("3. Cliquez sur 'Analyser'")
    
    st.markdown("---")
    
    # Lien pour obtenir une clé API
    st.markdown("### 🔑 Obtenir une clé API")
    st.markdown("[console.groq.com](https://console.groq.com)")
    
    st.markdown("---")
    
    # Section d'aide pour .env
    with st.expander("💡 Comment configurer .env ?"):
        st.code("""
# Créez un fichier .env à la racine
# et ajoutez cette ligne :

GROQ_API_KEY=gsk_votre_cle_ici
        """, language="bash")

# ============================================================================
# ZONE PRINCIPALE - ENTRÉE DES DONNÉES
# ============================================================================
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("📝 Entrée")
    
    # Radio button pour choisir le mode d'entrée
    input_mode = st.radio(
        "Mode d'entrée:",
        ["Une seule phrase", "Plusieurs phrases"],
        horizontal=True
    )
    
    # Input différent selon le mode choisi
    if input_mode == "Une seule phrase":
        user_input = st.text_area(
            "Entrez votre phrase:",
            height=100,
            placeholder="Ex: J'adore cette nouvelle technologie d'intelligence artificielle!"
        )
        sentences = [user_input] if user_input.strip() else []
    else:
        user_input = st.text_area(
            "Entrez vos phrases (une par ligne):",
            height=200,
            placeholder="Ex:\nJ'adore cette technologie!\nC'est vraiment incroyable.\nJe suis très impressionné."
        )
        # Séparer les phrases par ligne et retirer les lignes vides
        sentences = [s.strip() for s in user_input.split('\n') if s.strip()]

# Colonne de droite - Statistiques
with col2:
    st.subheader("📈 Statistiques")
    st.metric("Nombre de phrases", len(sentences))
    
    if sentences:
        total_words = sum(len(s.split()) for s in sentences)
        st.metric("Total de mots", total_words)

# ============================================================================
# BOUTON D'ANALYSE
# ============================================================================
analyze_button = st.button("🚀 Analyser", type="primary", use_container_width=True)

# ============================================================================
# FONCTION DE CRÉATION DES CHAÎNES D'ANALYSE
# ============================================================================
def create_analysis_chain(llm):
    """
    Crée les chaînes parallèles pour l'analyse de phrases
    
    Cette fonction utilise RunnableParallel pour exécuter simultanément
    trois analyses différentes : sentiment, topic, et follow-up question.
    
    Args:
        llm: Le modèle de langage (ChatGroq)
        
    Returns:
        RunnableParallel: Chaîne parallèle combinant les trois analyses
    """
    
    # -------------------------------------------------------------------------
    # PROMPT 1 : ANALYSE DE SENTIMENT
    # -------------------------------------------------------------------------
    sentiment_prompt = ChatPromptTemplate.from_template(
        """Analyze the sentiment of the following sentence and respond with ONLY one word: 
        Positive, Negative, or Neutral.
        
        Sentence: {sentence}
        
        Sentiment:"""
    )
    
    # -------------------------------------------------------------------------
    # PROMPT 2 : DÉTECTION DU SUJET PRINCIPAL
    # -------------------------------------------------------------------------
    topic_prompt = ChatPromptTemplate.from_template(
        """Identify the main topic of the following sentence in 2-4 words.
        
        Sentence: {sentence}
        
        Main topic:"""
    )
    
    # -------------------------------------------------------------------------
    # PROMPT 3 : GÉNÉRATION DE QUESTION DE SUIVI
    # -------------------------------------------------------------------------
    followup_prompt = ChatPromptTemplate.from_template(
        """Based on the following sentence, generate ONE relevant follow-up question 
        that would deepen the conversation.
        
        Sentence: {sentence}
        
        Follow-up question:"""
    )
    
    # -------------------------------------------------------------------------
    # OUTPUT PARSER
    # -------------------------------------------------------------------------
    # Convertit la réponse du LLM en chaîne de caractères propre
    output_parser = StrOutputParser()
    
    # -------------------------------------------------------------------------
    # CRÉATION DES CHAÎNES INDIVIDUELLES
    # -------------------------------------------------------------------------
    # Utilisation de l'opérateur | pour créer des pipelines
    # Format : prompt | llm | parser
    
    sentiment_chain = sentiment_prompt | llm | output_parser
    topic_chain = topic_prompt | llm | output_parser
    followup_chain = followup_prompt | llm | output_parser
    
    # -------------------------------------------------------------------------
    # COMBINAISON EN CHAÎNE PARALLÈLE
    # -------------------------------------------------------------------------
    # RunnableParallel exécute toutes les chaînes simultanément
    # Cela optimise les performances en évitant les appels séquentiels
    
    parallel_chain = RunnableParallel(
        sentiment=sentiment_chain,          # Analyse de sentiment
        topic=topic_chain,                   # Détection du sujet
        followup=followup_chain,             # Question de suivi
        original_sentence=RunnablePassthrough()  # Garde la phrase originale
    )
    
    return parallel_chain

# ============================================================================
# LOGIQUE D'ANALYSE (QUAND L'UTILISATEUR CLIQUE SUR "ANALYSER")
# ============================================================================
if analyze_button:
    
    # Validation : Vérifier que la clé API est fournie
    if not groq_api_key or groq_api_key == "gsk_votre_cle_api_ici":
        st.error("⚠️ Veuillez configurer votre clé API Groq")
        st.info("💡 Ajoutez votre clé dans le fichier `.env` ou entrez-la dans la barre latérale")
    
    # Validation : Vérifier qu'il y a au moins une phrase
    elif not sentences:
        st.warning("⚠️ Veuillez entrer au moins une phrase à analyser")
    
    # Tout est OK, on peut analyser !
    else:
        try:
            # -----------------------------------------------------------------
            # INITIALISATION DU MODÈLE GROQ
            # -----------------------------------------------------------------
            llm = ChatGroq(
                api_key=groq_api_key,
                model_name="llama-3.3-70b-versatile",  # Modèle performant de Groq
                temperature=0.3  # Température basse pour des réponses cohérentes
            )
            
            # -----------------------------------------------------------------
            # CRÉATION DE LA CHAÎNE D'ANALYSE
            # -----------------------------------------------------------------
            analysis_chain = create_analysis_chain(llm)
            
            # -----------------------------------------------------------------
            # AFFICHAGE DES RÉSULTATS
            # -----------------------------------------------------------------
            st.markdown("---")
            st.subheader("🎯 Résultats d'analyse")
            
            # Analyser chaque phrase avec un spinner de chargement
            with st.spinner("Analyse en cours..."):
                
                for idx, sentence in enumerate(sentences, 1):
                    
                    # Exécuter l'analyse parallèle
                    # invoke() appelle la chaîne avec les paramètres donnés
                    result = analysis_chain.invoke({"sentence": sentence})
                    
                    # Afficher les résultats dans un expandeur
                    with st.expander(
                        f"📄 Phrase {idx}: {sentence[:50]}{'...' if len(sentence) > 50 else ''}", 
                        expanded=True
                    ):
                        # Créer 3 colonnes pour afficher les 3 analyses
                        col1, col2, col3 = st.columns(3)
                        
                        # COLONNE 1 : SENTIMENT
                        with col1:
                            sentiment = result['sentiment'].strip()
                            
                            # Associer un emoji au sentiment
                            sentiment_emoji = {
                                "Positive": "😊",
                                "Negative": "😞",
                                "Neutral": "😐"
                            }
                            emoji = sentiment_emoji.get(sentiment, "🤔")
                            
                            st.markdown(f"**💭 Sentiment**")
                            st.markdown(f"## {emoji} {sentiment}")
                        
                        # COLONNE 2 : SUJET PRINCIPAL
                        with col2:
                            st.markdown(f"**🎯 Sujet principal**")
                            st.markdown(f"### {result['topic'].strip()}")
                        
                        # COLONNE 3 : QUESTION DE SUIVI
                        with col3:
                            st.markdown(f"**❓ Question de suivi**")
                            st.info(result['followup'].strip())
                    
                    # Ajouter une ligne de séparation entre les phrases
                    if idx < len(sentences):
                        st.markdown("---")
            
            # Message de succès
            st.success("✅ Analyse terminée avec succès!")
            
        except Exception as e:
            # Gestion des erreurs
            st.error(f"❌ Erreur lors de l'analyse: {str(e)}")
            
            # Messages d'aide selon l'erreur
            if "api" in str(e).lower() or "key" in str(e).lower():
                st.warning("🔑 Erreur liée à la clé API")
                st.info("Vérifiez que votre clé API est valide sur https://console.groq.com")
            else:
                st.info("💡 Vérifiez votre connexion internet et réessayez")

# ============================================================================
# FOOTER (PIED DE PAGE)
# ============================================================================
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: gray;'>
        <p>Développé avec ❤️ using LangChain + Groq + Streamlit</p>
        <p>Utilise des Runnables Parallèles pour des analyses simultanées</p>
        <p style='font-size: 0.8em; margin-top: 10px;'>🔒 Clé API stockée en sécurité dans .env</p>
    </div>
    """,
    unsafe_allow_html=True
)
