# 🚀 GUIDE D'INSTALLATION RAPIDE
# Sentence Analyzer App

## 📁 STRUCTURE DU PROJET
```
sentence-analyzer/
├── .env                      ← Votre clé API (créer ce fichier)
├── .gitignore                ← Pour Git (optionnel)
├── sentence_analyzer.py      ← Code principal
├── requirements.txt          ← Dépendances
└── README.md                 ← Documentation
```

## 🔧 ÉTAPE 1 : Créer les fichiers

### 1. Créer le dossier
```bash
mkdir sentence-analyzer
cd sentence-analyzer
code .
```

### 2. Créer les fichiers dans VS Code
- `sentence_analyzer.py` (télécharger depuis les fichiers fournis)
- `requirements.txt` (voir contenu ci-dessous)
- `.env` (voir contenu ci-dessous)

## 📝 CONTENU DES FICHIERS

### requirements.txt
```
streamlit==1.31.0
langchain==0.1.16
langchain-groq==0.1.3
langchain-core==0.1.42
python-dotenv==1.0.0
```

### .env
```
GROQ_API_KEY=gsk_votre_cle_api_ici
```

**IMPORTANT : Remplacez `gsk_votre_cle_api_ici` par votre vraie clé !**

## 🔑 ÉTAPE 2 : Obtenir votre clé API Groq

1. Visitez : https://console.groq.com
2. Créez un compte (gratuit)
3. Allez dans "API Keys"
4. Créez une nouvelle clé
5. Copiez la clé (commence par `gsk_...`)
6. Collez-la dans `.env`

## 💻 ÉTAPE 3 : Installation des dépendances

**PROBLÈME RÉSOLU : Si `pip` n'est pas reconnu, utilisez `python -m pip`**

```bash
# Mettre à jour pip
python -m pip install --upgrade pip

# Installer toutes les dépendances
python -m pip install -r requirements.txt
```

OU installer une par une :
```bash
python -m pip install streamlit
python -m pip install langchain
python -m pip install langchain-groq
python -m pip install langchain-core
python -m pip install python-dotenv
```

## ▶️ ÉTAPE 4 : Lancer l'application

```bash
streamlit run sentence_analyzer.py
```

OU si la commande `streamlit` n'est pas reconnue :
```bash
python -m streamlit run sentence_analyzer.py
```

## ✅ VÉRIFICATION

Votre application devrait :
1. S'ouvrir dans votre navigateur (http://localhost:8501)
2. Afficher "✅ Clé API chargée depuis .env" dans la sidebar
3. Être prête à analyser vos phrases !

## 🐛 RÉSOLUTION DE PROBLÈMES

### Problème 1 : `pip` n'est pas reconnu
**Solution** : Utilisez `python -m pip` au lieu de `pip`

### Problème 2 : `streamlit` n'est pas reconnu
**Solution** : Utilisez `python -m streamlit run sentence_analyzer.py`

### Problème 3 : Clé API non chargée
**Vérifiez** :
- Le fichier `.env` existe bien à la racine
- Le contenu est : `GROQ_API_KEY=gsk_votre_vraie_cle`
- Pas d'espaces avant ou après le `=`
- Pas de guillemets autour de la clé

### Problème 4 : Erreur d'importation
```bash
python -m pip install --upgrade streamlit langchain langchain-groq langchain-core python-dotenv
```

## 🎯 EXEMPLE D'UTILISATION

1. L'app se lance → Clé API chargée automatiquement depuis .env ✅
2. Entrez une phrase : "J'adore cette nouvelle technologie!"
3. Cliquez sur "🚀 Analyser"
4. Résultats :
   - Sentiment : 😊 Positive
   - Sujet : Nouvelle technologie
   - Question : Qu'est-ce qui vous plaît le plus ?

## 🔒 SÉCURITÉ

**IMPORTANT** :
- ✅ Ne partagez JAMAIS votre fichier `.env`
- ✅ Ajoutez `.env` dans `.gitignore` si vous utilisez Git
- ✅ Ne mettez JAMAIS votre clé API dans le code

## 📚 RESSOURCES

- Documentation Groq : https://console.groq.com/docs
- Documentation LangChain : https://python.langchain.com
- Documentation Streamlit : https://docs.streamlit.io

## ❓ BESOIN D'AIDE ?

Si quelque chose ne fonctionne pas :
1. Vérifiez que tous les fichiers sont au bon endroit
2. Vérifiez que votre clé API est valide
3. Assurez-vous d'avoir une connexion internet
4. Relisez ce guide étape par étape

---

**Prêt à analyser vos phrases ! 🚀**
