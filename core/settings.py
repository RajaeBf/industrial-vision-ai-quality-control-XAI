"""Gestion des paramètres de session (catégorie, seuil)."""
import streamlit as st

from config import DEFAULT_THRESHOLDS

# Clé de session non-widget : les seuils y restent stockés même quand le champ
# de saisie n'est plus affiché (Streamlit nettoie l'état des widgets absents).
THRESHOLDS_STATE_KEY = "thresholds"


def threshold_key(category: str) -> str:
    """Clé de widget du seuil pour une catégorie donnée."""
    return f"threshold_{category or 'default'}"


def default_threshold(category: str) -> float:
    return float(DEFAULT_THRESHOLDS.get(category, 0.5))


def _store() -> dict:
    store = st.session_state.get(THRESHOLDS_STATE_KEY)
    if not isinstance(store, dict):
        store = {}
        st.session_state[THRESHOLDS_STATE_KEY] = store
    return store


def ensure_threshold_default(category: str) -> str:
    """Initialise le seuil persistant de la catégorie avec sa valeur par défaut si absent."""
    store = _store()
    if category not in store:
        store[category] = default_threshold(category)
    return threshold_key(category)


def prepare_threshold_widget(category: str) -> str:
    """Prépare la clé de widget du seuil juste avant la création du champ de saisie.

    La valeur est réinjectée dans le même run que la création du widget, ce qui
    garantit un affichage correct après un changement de page.
    """
    key = ensure_threshold_default(category)
    if key not in st.session_state:
        st.session_state[key] = get_threshold(category)
    return key


def get_threshold(category: str) -> float:
    store = st.session_state.get(THRESHOLDS_STATE_KEY) or {}
    return float(store.get(category, default_threshold(category)))


def set_threshold(category: str, value: float, sync_widget: bool = True) -> None:
    """Met à jour le seuil persistant de la catégorie (et le champ affiché si présent)."""
    value = float(value)
    _store()[category] = value
    key = threshold_key(category)
    if sync_widget and key in st.session_state:
        st.session_state[key] = value
