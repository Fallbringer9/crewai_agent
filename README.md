

#  Système Multi-Agents CrewAI

##  Description

Ce projet démontre un système simple d'**agents IA multi-agents** construit avec CrewAI.

Il utilise :
- Plusieurs agents IA avec des rôles distincts
- Un outil externe réel (Serper) pour la recherche web
- Une architecture propre basée sur des design patterns (Factory & Facade)

---

## ⚙️ Fonctionnalités

- 🤖 Orchestration multi-agents (Researcher + Writer)
- 🔍 Intégration de recherche web via Serper
- 🧩 Architecture propre :
  - Pattern Factory pour la création des agents
  - Pattern Facade pour l’orchestration
- 🔐 Configuration via variables d’environnement (.env)

---

## 🏗️ Architecture

```
main.py
↓
CrewFacade (Facade)
↓
AgentFactory (Factory)
↓
Agents CrewAI + Tools
```

### Composants

- **Factory (`factory.py`)**
  - Crée les agents (Researcher, Writer)

- **Facade (`facade.py`)**
  - Orchestre les tâches et l’exécution du crew

- **Main (`main.py`)**
  - Point d’entrée de l’application

---

## 🧪 Exemple de fonctionnement

1. L’agent Researcher recherche des informations via Serper
2. L’agent Writer génère une explication claire
3. Le résultat final est retourné

---

## 🔧 Installation

### 1. Cloner le dépôt

```bash
git clone <ton_repo_url>
cd crewai_agent
```

---

### 2. Créer un environnement virtuel

```bash
python -m venv venv
source venv/bin/activate  # Mac/Linux
venv\\Scripts\\activate     # Windows
```

---

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

---

### 4. Configurer les variables d’environnement

Créer un fichier `.env` :

```env
OPENAI_API_KEY=ta_clef_openai
SERPER_API_KEY=ta_clef_serper
```

---

## ▶️ Lancer le projet

```bash
python main.py
```

---

## 🧠 Ce que démontre ce projet

- Collaboration entre agents IA
- Orchestration de tâches
- Intégration d’outils externes
- Architecture propre et maintenable

---

## 🚀 Améliorations possibles

- Ajouter un troisième agent (Reviewer / Critic)
- Introduire le pattern Strategy pour des comportements dynamiques
- Intégrer AWS (Lambda / API Gateway)
- Améliorer les prompts

---

## 📌 Notes

Ce projet est volontairement simple afin de se concentrer sur :
- la compréhension des systèmes multi-agents
- l’application des design patterns dans un cas réel IA

👉 La documentation et certaines parties explicatives ont été réalisées avec l’aide de l’intelligence artificielle, dans une démarche d’apprentissage et de productivité.