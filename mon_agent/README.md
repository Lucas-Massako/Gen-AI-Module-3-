# mon_agent — Atelier 1 Gen AI (Module 3)

Agent ReAct local en Python, réalisé dans le cadre de l'**Atelier 1 — Construire son propre agent** (Module 3 : Agents, MCP et génération d'images en local).

L'agent tourne sur **Ollama** en local, expose des outils Python, et se pilote en ligne de commande via une boucle **ReAct** (Reason + Act).

---

## Contexte matériel et limites

Ce projet a été développé et testé sur un **Mac Intel 2020**, sans GPU dédié ni accélération Apple Silicon.

Pour cette raison, **je n'ai pas pu aller plus loin** que ce qui est décrit ci-dessous :

- Impossible de faire tourner confortablement des modèles lourds comme **Llama 4**, **Mistral large** ou **Qwen** en local — la RAM et le CPU ne suivent pas.
- Le modèle utilisé est donc **`gemma3:4b`** (~3,3 Go), le plus petit modèle compatible **tool calling** disponible sur ma machine.
- Les réponses peuvent être **lentes** (plusieurs secondes par tour de boucle) et parfois **moins fiables** sur l'enchaînement d'outils qu'avec un modèle plus capable.
- Je n'ai pas pu tester la génération d'images en local ni des scénarios plus avancés (MCP, agents multi-modèles, etc.) prévus dans la suite du module.

L'architecture et le code de l'agent sont en place et fonctionnels ; la contrainte est **matérielle**, pas conceptuelle.

---

## Ce qui est en place

### Architecture (4 fichiers, ~150 lignes)

```
mon_agent/
├── agent.py      ← classe Agent + boucle ReAct
├── tools.py      ← fonctions outils + schémas JSON (format Ollama)
├── prompts.py    ← system prompt
├── main.py       ← point d'entrée CLI
└── requirements.txt
```

### Boucle ReAct (`agent.py`)

- Appel au LLM via `ollama.chat()` avec historique de conversation.
- Si le modèle demande un outil → exécution → résultat renvoyé comme observation.
- Si pas d'outil → réponse finale à l'utilisateur.
- **Gestion d'erreurs** : les exceptions sont capturées et transmises au LLM (l'agent ne crashe pas).
- Maximum **10 itérations** par question pour éviter les boucles infinies.
- Parsing des arguments JSON (string ou dict) pour compatibilité Ollama.

### Outils disponibles (`tools.py`)

| Outil | Origine | Description |
|---|---|---|
| `get_current_time` | TP (base) | Heure courante au format ISO 8601 |
| `list_directory` | TP (base) | Liste les fichiers et dossiers d'un chemin |
| `read_file` | TP (base) | Lit un fichier texte (max 4 096 caractères) |
| `search_wikipedia` | Exercice — API publique | Recherche Wikipedia (FR/EN), renvoie un résumé |
| `get_folder_stats` | Exercice — système | Compte les fichiers, taille totale, fichier le plus récent |

Les schémas `TOOLS_SCHEMA` décrivent chaque outil au format JSON-Schema, compatible Ollama / OpenAI.

### System prompt (`prompts.py`)

Prompt adapté au domaine **exploration de fichiers + recherche d'informations** : l'agent est cadré pour utiliser les outils disponibles, enchaîner plusieurs appels si nécessaire, et répondre en français.

### Interface CLI (`main.py`)

Boucle interactive : l'utilisateur pose des questions, l'agent répond.  
Commandes de sortie : `exit` ou `quit`.

---

## Critères de réussite de l'atelier

| Critère | Statut |
|---|---|
| Agent ReAct from scratch en Python | ✅ |
| 3 outils de base du TP | ✅ |
| 2 outils personnels (API + système) | ✅ |
| System prompt adapté | ✅ |
| Enchaînement de ≥ 2 outils sur une question | ✅ (architecture prête ; dépend du modèle) |
| Les erreurs ne crashent pas l'agent | ✅ |

---

## Installation

**Prérequis :** Python 3.10+, [Ollama](https://ollama.com/) installé et lancé.

```bash
pip install -r requirements.txt
ollama pull gemma3:4b
```

> Sur un Mac Intel 2020, `gemma3:4b` est un compromis réaliste. Des modèles plus gros (Llama 4, Mistral 7B+) risquent de saturer la RAM ou de ne pas répondre dans un délai acceptable.

## Lancement

```bash
python main.py
```

Exemple de session :

```
> Quelle heure est-il ?
Il est 11h15.

> Analyse mon dossier Downloads et résume le fichier le plus récent.
[appelle get_folder_stats → read_file → répond]
```

## Questions de test suggérées (multi-outils)

1. *« Analyse mon dossier Downloads puis résume-moi le fichier le plus récent. »*  
   → `get_folder_stats` + `read_file`

2. *« Quelle heure est-il, et combien de fichiers contient mon dossier Documents ? »*  
   → `get_current_time` + `get_folder_stats`

3. *« Cherche sur Wikipedia ce qu'est Python (langage), puis liste les fichiers de mon bureau. »*  
   → `search_wikipedia` + `list_directory`

---

## Ce qui n'a pas été fait (par manque de puissance)

- Passage à **Llama 4** ou modèle équivalent recommandé dans le TP.
- Tests approfondis avec des modèles > 7B paramètres.
- Génération d'images en local (Module 3, parties suivantes).
- Intégration **MCP** (Module 3, parties suivantes).
- Optimisations de performance (quantization custom, GPU externe, etc.).

Sur une machine plus récente (Apple Silicon M-series, ou PC avec GPU NVIDIA ≥ 8 Go VRAM), il suffirait de changer le nom du modèle dans `main.py` et de `ollama pull` le modèle souhaité — le reste du code est prêt.
