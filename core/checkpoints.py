"""Chargement et résolution des checkpoints PatchCore.

La logique de téléchargement (gdown + cache temporaire) est identique à
celle de l'application d'origine ; seule l'orchestration côté interface change.
"""
import os
import tempfile

import gdown
import streamlit as st

from config import CKPT_CACHE_DIR, CKPT_URLS


@st.cache_resource(show_spinner="Téléchargement du checkpoint (une seule fois par catégorie)...")
def download_ckpt(category: str, file_id: str) -> str:
    """Télécharge le checkpoint via gdown, avec cache local par catégorie."""
    dest = os.path.join(CKPT_CACHE_DIR, f"{category}.ckpt")
    if os.path.exists(dest) and os.path.getsize(dest) > 0:
        return dest

    gdown.download(id=file_id, output=dest, quiet=False)
    return dest


def _python_cached_auto(category: str):
    """Retourne le checkpoint automatique déjà présent sur disque, sans réseau."""
    dest = os.path.join(CKPT_CACHE_DIR, f"{category}.ckpt")
    if os.path.exists(dest) and os.path.getsize(dest) > 0:
        return dest
    return None


def ensure_auto_checkpoint(category: str, force: bool = False) -> dict:
    """Tente une seule fois par session le chargement automatique de la catégorie."""
    attempts = st.session_state.setdefault("_auto_ckpt", {})
    if not force and category in attempts:
        return attempts[category]

    if category not in CKPT_URLS:
        entry = {"path": None, "error": None}
        attempts[category] = entry
        return entry

    try:
        path = download_ckpt(category, CKPT_URLS[category])
        if not path or not os.path.exists(path) or os.path.getsize(path) == 0:
            raise RuntimeError("fichier de checkpoint introuvable après téléchargement")
        entry = {"path": path, "error": None}
    except Exception as exc:  # message affiché tel quel dans les réglages
        entry = {"path": None, "error": str(exc)}

    attempts[category] = entry
    return entry


def auto_checkpoint_status(category: str) -> dict:
    """État du checkpoint automatique sans déclencher de téléchargement."""
    attempts = st.session_state.get("_auto_ckpt", {})
    if category in attempts:
        return attempts[category]
    return {"path": _python_cached_auto(category), "error": None}


def get_active_checkpoint(category: str):
    """Retourne le checkpoint actif (manuel prioritaire, sinon automatique)."""
    manual = st.session_state.get("manual_ckpt")
    if manual and os.path.exists(manual.get("path", "")):
        return {
            "path": manual["path"],
            "source": "manual",
            "label": manual.get("name", "checkpoint manuel"),
        }

    auto = auto_checkpoint_status(category)
    if auto.get("path") and os.path.exists(auto["path"]):
        return {
            "path": auto["path"],
            "source": "auto",
            "label": f"{category}.ckpt",
        }

    return None


def save_manual_checkpoint(uploaded_file):
    """Enregistre un checkpoint uploadé dans un fichier temporaire stable.

    Retourne (entrée, changed). Le fichier n'est réécrit que si l'upload change.
    """
    sig = f"{getattr(uploaded_file, 'file_id', '')}:{uploaded_file.name}:{uploaded_file.size}"
    current = st.session_state.get("manual_ckpt")
    if current and current.get("sig") == sig and os.path.exists(current.get("path", "")):
        return current, False

    if current and os.path.exists(current.get("path", "")):
        try:
            os.unlink(current["path"])
        except OSError:
            pass

    with tempfile.NamedTemporaryFile(suffix=".ckpt", delete=False) as tmp:
        tmp.write(uploaded_file.getvalue())
        path = tmp.name

    entry = {"path": path, "name": uploaded_file.name, "sig": sig}
    st.session_state["manual_ckpt"] = entry
    return entry, True


def clear_manual_checkpoint() -> None:
    """Retire le checkpoint manuel actif et son fichier temporaire."""
    current = st.session_state.pop("manual_ckpt", None)
    if current and os.path.exists(current.get("path", "")):
        try:
            os.unlink(current["path"])
        except OSError:
            pass
