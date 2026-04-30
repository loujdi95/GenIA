# Projet Gen AI - PDF Chatbot

Ce projet est une application RAG (Retrieval-Augmented Generation) 100% locale et gratuite utilisant Ollama (Phi-3) pour répondre à des questions sur des documents PDF.

## 📁 Architecture du projet

```text
GenAI-Chatbot/
├── backend/                  <-- [ÉQUIPE BACKEND]
│   ├── main.py               (Point d'entrée de l'API FastAPI)
│   ├── requirements.txt      (Dépendances Python)
│   └── services/
│       └── ai_service.py     (Logique d'Intelligence Artificielle)
│
└── frontend/                 <-- [ÉQUIPE FRONTEND]
    ├── package.json          (Dépendances React)
    └── src/
        ├── App.jsx           (Page principale)
        ├── index.css         (Design et style)
        └── components/
            ├── FileUpload.jsx    (Bouton pour uploader le PDF)
            └── ChatInterface.jsx (Interface de discussion avec l'IA)
```

---

## 🎯 Liste exhaustive des tâches (Jusqu'à la fin du projet)

Voici la feuille de route complète pour mener le projet de A à Z. Utilisez-la comme une "To-Do list" à cocher.

### Phase 1 : Configuration initiale (Tout le monde)
- [ ] **1.1** Installer Python (v3.10+) et Node.js (v18+).
- [ ] **1.2** Installer **Ollama** sur le PC qui fera tourner le backend.
- [ ] **1.3** Télécharger les modèles IA dans le terminal en lançant ces commandes : 
  - `ollama run nomic-embed-text` (nécessaire pour la compréhension du PDF).
  - `ollama run phi3` (nécessaire pour générer les réponses).

### Phase 2 : Équipe Backend (Python & API)
- [ ] **2.1** Créer l'environnement virtuel et installer les dépendances : `pip install -r requirements.txt`.
- [ ] **2.2** Dans `services/ai_service.py`, écrire la fonction `process_pdf(file_path)` :
  - Utiliser `PyPDFLoader` de LangChain pour lire le texte du fichier.
  - Découper le texte en petits morceaux avec `RecursiveCharacterTextSplitter`.
  - Sauvegarder les morceaux dans une base de données vectorielle `ChromaDB` locale.
- [ ] **2.3** Dans `services/ai_service.py`, écrire la fonction `ask_question(question)` :
  - Créer un `Retriever` sur la base ChromaDB pour trouver les paragraphes pertinents à la question.
  - Envoyer le contexte trouvé et la question au modèle local via `Ollama(model="phi3")`.
  - Retourner la réponse textuelle générée.
- [ ] **2.4** Dans `main.py`, configurer FastAPI et activer le CORS (pour autoriser le frontend à s'y connecter).
- [ ] **2.5** Dans `main.py`, créer la route POST `/upload` pour :
  - Recevoir le fichier PDF envoyé par le frontend.
  - Le sauvegarder temporairement.
  - Appeler `process_pdf()` pour l'analyser.
- [ ] **2.6** Dans `main.py`, créer la route POST `/chat` pour :
  - Recevoir la question de l'utilisateur.
  - Renvoyer la réponse générée par `ask_question()`.
- [ ] **2.7** Tester le backend indépendamment (via Swagger UI disponible automatiquement sur `http://localhost:8000/docs`).

### Phase 3 : Équipe Frontend (React & Design)
- [ ] **3.1** Installer les dépendances : `npm install` dans le dossier frontend.
- [ ] **3.2** Créer un design moderne dans `index.css` (Thème sombre recommandé, design "premium").
- [ ] **3.3** Dans `FileUpload.jsx` :
  - Créer une interface pour sélectionner un fichier (Drag & Drop ou simple bouton).
  - Ajouter une fonction `fetch()` qui envoie le fichier vers l'API Backend `http://localhost:8000/upload` en utilisant `FormData`.
  - Gérer visuellement l'état de chargement (ex: "Analyse du PDF en cours...").
- [ ] **3.4** Dans `ChatInterface.jsx` :
  - Créer l'historique des messages (les messages de l'utilisateur à droite, ceux de l'IA à gauche).
  - Ajouter une zone de texte (input) et un bouton d'envoi.
  - Ajouter une petite animation "L'IA écrit..." pendant le temps de calcul.
  - Faire une requête POST `fetch()` vers `http://localhost:8000/chat` pour obtenir la réponse et l'afficher.
- [ ] **3.5** Dans `App.jsx` : Lier les deux composants. Le but est de n'afficher l'interface de Chat qu'une fois que l'Upload du PDF a réussi.

### Phase 4 : Intégration et Tests finaux (Toute l'équipe)
- [ ] **4.1** Lancer le backend (`uvicorn main:app --reload`) et le frontend (`npm run dev`) simultanément sur le même PC.
- [ ] **4.2** Effectuer un test de bout en bout : Vérifier que l'upload d'un vrai PDF ne génère pas d'erreur dans la console Python.
- [ ] **4.3** Poser une question complexe dont la réponse se trouve *uniquement* dans le PDF pour vérifier que le système RAG ne fabule pas (hallucination) et trouve la bonne information.
- [ ] **4.4** Corriger les derniers bugs d'interface (exemple : s'assurer que le chat "scroll" automatiquement vers le bas quand de nouveaux messages arrivent).

### Phase 5 : Livraison
- [ ] **5.1** Nettoyer le code (supprimer les `console.log` et les commentaires inutiles).
- [ ] **5.2** Rédiger un document récapitulant les technologies utilisées pour la présentation finale.

---

## 🌿 Stratégie Git pour votre équipe

Pour éviter d'écraser le travail des uns et des autres :
1. **L'équipe Backend** doit travailler sur sa propre branche : `git checkout -b feature/backend`
2. **L'équipe Frontend** doit travailler sur sa propre branche : `git checkout -b feature/frontend`
3. À la fin de chaque étape importante, le chef de projet fusionne les deux branches sur `main` pour consolider le projet.
