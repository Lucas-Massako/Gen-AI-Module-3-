import json
import os
import urllib.parse
import urllib.request
from datetime import datetime
from pathlib import Path


def get_current_time() -> str:
    """Renvoie l'heure courante au format ISO 8601."""
    return datetime.now().isoformat()


def list_directory(path: str) -> list[str]:
    """Liste les fichiers et dossiers d'un chemin donné."""
    return os.listdir(os.path.expanduser(path))


def read_file(path: str) -> str:
    """Lit le contenu d'un fichier texte (max 4096 caractères renvoyés)."""
    content = Path(os.path.expanduser(path)).read_text(encoding="utf-8")
    return content[:4096]


def search_wikipedia(query: str, lang: str = "fr") -> str:
    """Recherche un sujet sur Wikipedia et renvoie un extrait du premier résultat."""
    headers = {"User-Agent": "mon_agent/1.0 (atelier-gen-ai; contact@local)"}

    params = urllib.parse.urlencode(
        {
            "action": "query",
            "list": "search",
            "srsearch": query,
            "format": "json",
            "utf8": 1,
        }
    )
    search_url = f"https://{lang}.wikipedia.org/w/api.php?{params}"
    search_request = urllib.request.Request(search_url, headers=headers)

    with urllib.request.urlopen(search_request, timeout=10) as response:
        data = json.loads(response.read().decode("utf-8"))

    results = data.get("query", {}).get("search", [])
    if not results:
        return f"Aucun résultat Wikipedia pour « {query} »."

    page = results[0]
    title = page["title"]
    snippet = page.get("snippet", "").replace('<span class="searchmatch">', "").replace("</span>", "")

    extract_params = urllib.parse.urlencode(
        {
            "action": "query",
            "prop": "extracts",
            "exintro": 1,
            "explaintext": 1,
            "titles": title,
            "format": "json",
        }
    )
    extract_url = f"https://{lang}.wikipedia.org/w/api.php?{extract_params}"
    extract_request = urllib.request.Request(extract_url, headers=headers)

    with urllib.request.urlopen(extract_request, timeout=10) as response:
        extract_data = json.loads(response.read().decode("utf-8"))

    pages = extract_data.get("query", {}).get("pages", {})
    extract = next(iter(pages.values()), {}).get("extract", snippet)

    return f"{title}\n\n{extract[:1500]}"


def get_folder_stats(path: str) -> str:
    """Compte les fichiers, calcule la taille totale et trouve le fichier le plus récent d'un dossier."""
    root = Path(os.path.expanduser(path))
    if not root.exists():
        return f"Erreur : le chemin « {path} » n'existe pas."
    if not root.is_dir():
        return f"Erreur : « {path} » n'est pas un dossier."

    file_count = 0
    total_size = 0
    latest_file: Path | None = None
    latest_mtime = 0.0

    for entry in root.rglob("*"):
        if not entry.is_file():
            continue
        file_count += 1
        total_size += entry.stat().st_size
        mtime = entry.stat().st_mtime
        if mtime > latest_mtime:
            latest_mtime = mtime
            latest_file = entry

    size_mb = total_size / (1024 * 1024)
    latest_info = "aucun fichier"
    if latest_file:
        latest_date = datetime.fromtimestamp(latest_mtime).isoformat()
        latest_info = f"{latest_file.name} (modifié le {latest_date})"

    return (
        f"Dossier : {root}\n"
        f"Fichiers : {file_count}\n"
        f"Taille totale : {size_mb:.2f} Mo\n"
        f"Fichier le plus récent : {latest_info}"
    )


TOOLS = {
    "get_current_time": get_current_time,
    "list_directory": list_directory,
    "read_file": read_file,
    "search_wikipedia": search_wikipedia,
    "get_folder_stats": get_folder_stats,
}

TOOLS_SCHEMA = [
    {
        "type": "function",
        "function": {
            "name": "get_current_time",
            "description": "Renvoie l'heure courante.",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "list_directory",
            "description": "Liste les fichiers d'un dossier.",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "Chemin du dossier"},
                },
                "required": ["path"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "Lit le contenu d'un fichier texte (max 4096 caractères).",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "Chemin du fichier"},
                },
                "required": ["path"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "search_wikipedia",
            "description": "Recherche un sujet sur Wikipedia et renvoie un résumé.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "Terme à rechercher"},
                    "lang": {
                        "type": "string",
                        "description": "Code langue Wikipedia (fr, en…). Défaut : fr.",
                    },
                },
                "required": ["query"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_folder_stats",
            "description": "Analyse un dossier : nombre de fichiers, taille totale, fichier le plus récent.",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "Chemin du dossier à analyser"},
                },
                "required": ["path"],
            },
        },
    },
]
