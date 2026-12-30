"""Navigation interne de l'application (une seule page Streamlit, routeur léger)."""
import streamlit as st

NAV_ITEMS = [
    ("Dashboard", "Vue d'ensemble", "dashboard"),
    ("Inspection", "Analyser des images", "center_focus_strong"),
    ("XAI Analysis", "Comprendre le modèle", "insights"),
    ("Calibration & Settings", "Modèle et seuils", "tune"),
]

PAGES = [label for label, _subtitle, _icon in NAV_ITEMS]


def navigate(page: str) -> None:
    """Callback de navigation utilisé par les boutons."""
    if page in PAGES:
        st.session_state["page"] = page
