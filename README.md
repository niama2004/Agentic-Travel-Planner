# Agentic Travel Planner

## Présentation

Ce projet est une application d’agent de voyage intelligent qui combine :

- un front-end Streamlit (`app.py`) pour l’interface utilisateur,
- un agent LangChain/Ollama (`agent.py`) pour interpréter les demandes de voyage,
- plusieurs microservices FastAPI dans `mcp_servers/` pour fournir des outils spécialisés.

L’objectif est de permettre à un utilisateur de demander un plan de voyage complet, incluant :

- recherche de destination,
- estimation de budget,
- météo locale,
- conversion de devises,
- calculs simples.

---

## Architecture du projet

### 1. `app.py`

Ce fichier construit l’interface Streamlit :

- vérifie l’état des services MCP en local sur les ports 3001 à 3005,
- affiche des exemples de requêtes de voyage,
- permet à l’utilisateur de saisir sa demande,
- appelle l’agent via `run_travel_agent()` et affiche le résultat.

### 2. `agent.py`

C’est le cœur du système agentic. Il définit :

- des outils (`@tool`) qui appellent les services MCP,
- un agent `ChatOllama` configuré avec `llama3.2:3b` et température `0.0`,
- une boucle agentique qui exécute jusqu’à 8 itérations,
- un flux de conversation : demande utilisateur → outil → résultat → réponse finale.

Les outils disponibles sont :

- `search_destination(destination)` → recherche touristique,
- `estimate_budget(destination,days)` → estimation de budget de voyage,
- `get_weather(destination)` → météo de la destination,
- `convert_currency(amount,FROM,TO)` → conversion monétaire,
- `calculate(expression)` → calcul arithmétique.

### 3. `mcp_servers/`

Chaque fichier de ce dossier expose un petit service FastAPI contenant un endpoint utile.

- `travel_search.py`
  - Endpoint : `GET /search`
  - Retourne attractions, activités et zones recommandées pour une destination.

- `budget.py`
  - Endpoint : `GET /estimate`
  - Calcule un budget journalier et total en USD selon la destination et le nombre de jours.

- `weather.py`
  - Endpoint : `GET /weather`
  - Fournit température, condition, humidité et conseils météo.

- `currency.py`
  - Endpoint : `GET /convert`
  - Convertit un montant entre devises avec des taux définis.

- `calculator.py`
  - Endpoint : `GET /calculate`
  - Évalue une expression arithmétique simple de manière sécurisée.

---

## Comment utiliser

### Prérequis

- Python 3.10+ recommandé
- Un environnement virtuel Python (optionnel mais recommandé)
- Dépendances listées dans `requirements.txt`

### Installation

```bash
pip install -r requirements.txt
```

### Démarrage des services MCP

Ouvrez plusieurs terminaux et démarrez chaque service :

```bash
python mcp_servers/travel_search.py
python mcp_servers/budget.py
python mcp_servers/weather.py
python mcp_servers/currency.py
python mcp_servers/calculator.py
```

Chaque service écoute sur un port local différent :

- `travel_search` → 3001
- `budget` → 3002
- `weather` → 3003
- `currency` → 3004
- `calculator` → 3005

### Lancer l’application Streamlit

```bash
streamlit run app.py
```

### Exemple de requête

Parmi les exemples intégrés dans l’interface :

- `Plan a 5-day trip to Barcelona with budget in EUR`
- `I want to visit Tokyo for 7 days, what will it cost in MAD?`
- `Plan a 3-day trip to Paris, convert budget to GBP`

L’agent utilise automatiquement les services disponibles pour construire une réponse complète.

---

## Résultat attendu

L’interface présente un formulaire de requête, l’état des services MCP, et affiche un plan de voyage détaillé.

![Interface et résultat](result.png)

---

## Ce que fait ce projet

- Fournit une interface simple pour communiquer avec un agent de voyage.
- Sépare clairement les responsabilités : interface, agent reasoning, outils métier.
- Utilise des microservices légers pour rendre le système modulaire.
- Exploite un modèle LLM via Ollama pour orchestrer les appels aux services et produire une réponse utilisateur cohérente.

## Extensions possibles

Ce projet peut être enrichi avec :

- une base de données de destinations plus complète,
- des appels API externes réels pour la météo, le budget et la conversion de devises,
- un vrai moteur de dialogue multi-turn avec suivi d’historique,
- un déploiement Docker pour exécuter tous les services facilement.
