# 🌐 Application de Traduction avec Groq AI

Une application web simple et élégante pour traduire du texte entre différentes langues en utilisant l'API Groq (modèle Llama 3.3).

## 📋 Prérequis

- Python 3.8 ou supérieur
- Une clé API Groq (GRATUITE !)
- pip (gestionnaire de packages Python)

## 🚀 Installation (pour quelqu'un qui clone le projet)

### 1. Cloner le projet
```bash
git clone https://github.com/bslina/ai-projects.git
cd ai-projects
git checkout Translator
```

### 2. Créer un environnement virtuel
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Linux/Mac
python3 -m venv .venv
source .venv/bin/activate
```

Vous devriez voir `(.venv)` apparaître dans votre terminal.

### 3. Installer les dépendances
```bash
pip install -r requirements.txt
```

Cela installera automatiquement :
- ✅ streamlit (interface web)
- ✅ groq (client API)
- ✅ python-dotenv (gestion des variables d'environnement)

### 4. Obtenir une clé API Groq (GRATUIT - 2 minutes)

1. Visitez [https://console.groq.com](https://console.groq.com)
2. Cliquez sur "Sign Up" (ou connectez-vous avec Google/GitHub)
3. Allez dans l'onglet "API Keys"
4. Cliquez sur "Create API Key"
5. Donnez un nom (ex: "Translator App")
6. Copiez la clé (elle commence par `gsk_`)

**Aucune carte de crédit nécessaire !** 🎉

### 5. Créer le fichier .env

À la racine du projet, créez un fichier nommé `.env` (pas `.env.txt` !) :
```bash
# Windows (dans PowerShell)
echo GROQ_API_KEY=votre_cle_ici > .env

# Ou créez-le manuellement avec un éditeur de texte
```

Éditez le fichier `.env` et remplacez `votre_cle_ici` par votre vraie clé Groq :
```
GROQ_API_KEY=gsk_abc123xyz...
```

**⚠️ Important :** 
- Ne mettez PAS d'espaces autour du `=`
- Ne mettez PAS de guillemets
- Format correct : `GROQ_API_KEY=gsk_abc123`

## 🎯 Utilisation

### Lancer l'application
```bash
# 1. Assurez-vous que .venv est activé
# Vous devriez voir (.venv) dans le terminal

# 2. Lancez l'application
streamlit run translator_app.py
```

L'application s'ouvrira automatiquement dans votre navigateur à `http://localhost:8501`

### Fonctionnalités

1. **Sélection des langues**
   - Choisissez la langue source (langue du texte original)
   - Choisissez la langue cible (langue de traduction)

2. **Traduction**
   - Entrez ou collez votre texte dans la zone de texte
   - Cliquez sur "Traduire"
   - La traduction apparaît instantanément (Groq est ULTRA rapide ⚡)

3. **Téléchargement**
   - Téléchargez la traduction en format texte

## 🌍 Langues supportées

L'application supporte 24+ langues incluant :
- Anglais, Français, Espagnol, Allemand
- Italien, Portugais, Néerlandais, Russe
- Chinois, Japonais, Coréen, Arabe
- Hindi, Turc, Polonais, Suédois
- Et bien d'autres...

## 📁 Structure du projet
```
Translator/
├── .venv/                    # Environnement virtuel (à créer localement)
├── .env                      # Configuration (à créer, NON versionné)
├── .env.example              # Exemple de configuration
├── .gitignore                # Fichiers ignorés par Git
├── requirements.txt          # Dépendances Python
├── translator_app.py         # Application de traduction
└── GUIDE_INSTALLATION.md     # Ce fichier
```

## 🔧 Dépannage

### La clé API ne fonctionne pas

1. Vérifiez que votre fichier `.env` est à la racine du projet (même dossier que `translator_app.py`)
2. Vérifiez que la clé commence par `gsk_`
3. Vérifiez qu'il n'y a pas d'espaces : `GROQ_API_KEY=gsk_abc123` ✅
4. Vérifiez qu'il n'y a pas de guillemets : `GROQ_API_KEY="gsk_abc123"` ❌

### L'application ne démarre pas
```bash
# Vérifiez que vous êtes dans le bon dossier
cd chemin/vers/Translator

# Vérifiez que .venv est activé
# Le prompt devrait afficher (.venv)

# Windows
.venv\Scripts\activate

# Linux/Mac
source .venv/bin/activate

# Relancez l'app
streamlit run translator_app.py
```

### Erreur "Module groq not found"
```bash
# Réinstallez les dépendances
pip install -r requirements.txt

# Vérifiez l'installation
pip list | findstr groq  # Windows
pip list | grep groq     # Linux/Mac
```

### Erreur "No module named 'streamlit'"
```bash
# Assurez-vous que .venv est activé
# Vous DEVEZ voir (.venv) dans votre terminal

# Réactivez-le si nécessaire
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Linux/Mac

# Réinstallez
pip install -r requirements.txt
```

## 🎁 Pourquoi Groq ?

- ✅ **100% GRATUIT** - Pas de carte de crédit requise
- ⚡ **ULTRA RAPIDE** - Réponses en moins d'une seconde
- 🎯 **PRÉCIS** - Utilise Llama 3.3 (70B paramètres)
- 🚀 **SIMPLE** - Inscription en 2 minutes
- 🔒 **SÉCURISÉ** - Clé API stockée localement

## 💡 Conseils d'utilisation

- Pour de meilleurs résultats, utilisez des phrases complètes
- L'IA peut gérer du texte technique, littéraire ou conversationnel
- Les traductions sont contextuelles et naturelles
- Vous pouvez traduire de longs textes (jusqu'à plusieurs paragraphes)
- Groq est beaucoup plus rapide que GPT ou Claude ! ⚡

## 🆘 Support

Si vous rencontrez des problèmes :
1. Vérifiez ce guide étape par étape
2. Consultez la documentation de Streamlit : [docs.streamlit.io](https://docs.streamlit.io)
3. Consultez la documentation de Groq : [console.groq.com/docs](https://console.groq.com/docs)
4. Ouvrez une issue sur GitHub

## 🎯 Prochaines étapes possibles

Une fois l'application fonctionnelle, vous pouvez :
- Ajouter plus de modèles (Groq en propose plusieurs)
- Ajouter un historique de traductions
- Créer un mode "conversation" pour traduire des dialogues
- Ajouter la détection automatique de langue
- Déployer sur Streamlit Cloud (gratuit !)

## 📄 Licence

Ce projet est à usage éducatif.

---

## ⚡ Démarrage rapide (résumé)
```bash
# 1. Cloner et aller dans le projet
git clone https://github.com/bslina/ai-projects.git
cd ai-projects && git checkout Translator

# 2. Créer l'environnement virtuel
python -m venv .venv
.venv\Scripts\activate  # Windows
# ou
source .venv/bin/activate  # Linux/Mac

# 3. Installer les dépendances
pip install -r requirements.txt

# 4. Créer .env avec votre clé Groq
# GROQ_API_KEY=gsk_votre_cle_ici

# 5. Lancer l'app
streamlit run translator_app.py
```

Bon codage ! 🚀