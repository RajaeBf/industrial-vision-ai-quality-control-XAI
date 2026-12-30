"""Historique réel des inspections (métadonnées, stockage JSON local)."""
import json
import os

import streamlit as st

from config import DATA_DIR, HISTORY_LIMIT, HISTORY_PATH


def _clean_item(item) -> bool:
    return (
        isinstance(item, dict)
        and isinstance(item.get("id"), str)
        and isinstance(item.get("filename"), str)
        and isinstance(item.get("status"), str)
        and isinstance(item.get("score"), (int, float))
    )


def load_history() -> list:
    """Lit l'historique persistant. Retourne [] si absent ou illisible."""
    if not os.path.exists(HISTORY_PATH):
        return []
    try:
        with open(HISTORY_PATH, "r", encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, ValueError):
        return []

    items = data.get("items", []) if isinstance(data, dict) else data
    if not isinstance(items, list):
        return []
    return [item for item in items if _clean_item(item)]


def append_records(records: list) -> None:
    """Ajoute des inspections réelles à l'historique (écriture atomique)."""
    items = load_history()
    items.extend(records)
    items = items[-HISTORY_LIMIT:]

    os.makedirs(DATA_DIR, exist_ok=True)
    tmp_path = HISTORY_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as handle:
        json.dump({"version": 1, "items": items}, handle, ensure_ascii=False, indent=2)
    os.replace(tmp_path, HISTORY_PATH)


def to_history_record(result: dict) -> dict:
    """Extrait les métadonnées persistables d'un résultat d'inspection."""
    bbox = result.get("defect_bbox")
    return {
        "id": result["id"],
        "timestamp": result["timestamp"],
        "filename": result["filename"],
        "category": result["category"],
        "score": float(result["score"]),
        "threshold": float(result["threshold"]),
        "status": result["status"],
        "defect_bbox": list(bbox) if bbox else None,
        "width": int(result["width"]),
        "height": int(result["height"]),
    }


def combined_history() -> list:
    """Historique disque + résultats de la session non encore persistés.

    Retourne les entrées les plus récentes en premier.
    """
    items = load_history()
    known_ids = {item.get("id") for item in items}

    for result in st.session_state.get("results", []):
        if result.get("id") not in known_ids:
            items.append(to_history_record(result))

    return sorted(items, key=lambda item: item.get("timestamp", ""), reverse=True)
