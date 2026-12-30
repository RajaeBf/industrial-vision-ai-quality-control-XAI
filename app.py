"""
Industrial Vision AI — Quality Control.

Plateforme de contrôle qualité visuel basée sur PatchCore.
Lancement :
    pip install -r requirements.txt
    streamlit run app.py --server.maxUploadSize 500
"""
import streamlit as st

from config import CKPT_URLS
from core.checkpoints import ensure_auto_checkpoint, get_active_checkpoint
from core.settings import ensure_threshold_default, get_threshold
from ui import components as ui
from ui.navigation import NAV_ITEMS, PAGES, navigate
from ui.theme import inject_theme
from views import calibration, dashboard, inspection, xai

st.set_page_config(
    page_title="Industrial Vision AI — Quality Control",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded",
)
inject_theme()

# ---------- État de session ----------
CATEGORIES = sorted(CKPT_URLS.keys())
DEFAULT_CATEGORY = CATEGORIES[0] if CATEGORIES else "default"

if st.session_state.get("page") not in PAGES:
    st.session_state["page"] = "Dashboard"

if "category" not in st.session_state or (
    CATEGORIES and st.session_state.get("category") not in CATEGORIES
):
    st.session_state["category"] = DEFAULT_CATEGORY

category = st.session_state["category"]
ensure_threshold_default(category)
page = st.session_state["page"]

# Le téléchargement automatique n'est tenté que sur les pages qui utilisent le modèle,
# afin que le Dashboard reste immédiatement disponible.
manual_entry = st.session_state.get("manual_ckpt")
has_manual = bool(manual_entry)
if page in ("Inspection", "Calibration & Settings") and category in CKPT_URLS and not has_manual:
    ensure_auto_checkpoint(category)

# ---------- Sidebar ----------
with st.sidebar:
    ui.sidebar_brand()

    for index, (label, _subtitle, icon) in enumerate(NAV_ITEMS):
        st.button(
            label,
            key=f"nav_{index}",
            icon=f":material/{icon}:",
            type="primary" if page == label else "secondary",
            width="stretch",
            on_click=navigate,
            args=(label,),
        )

    st.markdown('<div class="sidebar-divider"></div>', unsafe_allow_html=True)
    ui.sidebar_status(category, get_threshold(category), get_active_checkpoint(category))
    st.button(
        "Configurer",
        key="sidebar_configure",
        icon=":material/settings:",
        width="stretch",
        on_click=navigate,
        args=("Calibration & Settings",),
    )
    st.markdown(
        '<div class="sidebar-footer">PatchCore · Contrôle qualité visuel</div>',
        unsafe_allow_html=True,
    )

# ---------- Routage ----------
if page == "Dashboard":
    dashboard.render()
elif page == "Inspection":
    inspection.render()
elif page == "XAI Analysis":
    xai.render()
else:
    calibration.render()
