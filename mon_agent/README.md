# mon_agent — Atelier 1 Gen AI

Agent ReAct local en Python, connecté à Ollama.

## Installation

```bash
pip install -r requirements.txt
```

Assurez-vous qu'Ollama tourne et qu'un modèle compatible tool calling est installé :

```bash
ollama pull gemma3:4b
```

Adaptez le nom du modèle dans `main.py` si vous utilisez Mistral, Qwen ou Llama 4.

## Lancement

```bash
python main.py
```

## Outils disponibles

| Outil | Type |
|---|---|
| `get_current_time` | Système (base TP) |
| `list_directory` | Système (base TP) |
| `read_file` | Système (base TP) |
| `search_wikipedia` | API publique (Wikipedia) |
| `get_folder_stats` | Système (compteur, taille, dernière modif) |

## Questions de test (enchaînement multi-outils)

1. « Analyse mon dossier Downloads puis résume-moi le fichier le plus récent. »
2. « Quelle heure est-il, et combien de fichiers contient mon dossier Documents ? »
3. « Cherche sur Wikipedia ce qu'est Python (langage), puis liste les fichiers de mon bureau. »
