"""Page Dashboard : KPI réels, distribution des inspections et dernières analyses."""
import streamlit as st

from config import CKPT_URLS
from core.history import combined_history
from ui import components as ui
from ui.navigation import navigate


def _open_xai(result_id: str) -> None:
    st.session_state["xai_selected_id"] = result_id
    st.session_state["page"] = "XAI Analysis"


def render() -> None:
    items = combined_history()
    total = len(items)
    ok = sum(1 for item in items if item.get("status") == "OK")
    defect = sum(1 for item in items if item.get("status") == "DEFAUT")
    rate_value = f"{ok / total * 100:.1f} %" if total else "—"

    header_col, cta_col = st.columns([4.0, 1.35], vertical_alignment="bottom")
    with header_col:
        ui.page_header(
            "Bienvenue sur Industrial Vision AI",
            "Une plateforme claire pour inspecter vos produits, comprendre les décisions de PatchCore "
            "et garder le contrôle sur la qualité.",
            eyebrow="Vue d'ensemble",
        )
    with cta_col:
        st.button(
            "Nouvelle inspection",
            type="primary",
            icon=":material/add_a_photo:",
            key="dash_new_inspection",
            width="stretch",
            on_click=navigate,
            args=("Inspection",),
        )

    ui.kpi_cards(
        [
            {
                "label": "Produits inspectés",
                "value": str(total),
                "hint": "Toutes sessions confondues",
                "tone": "blue",
                "icon": "layers",
            },
            {
                "label": "Produits conformes",
                "value": str(ok),
                "hint": "Statut CONFORME",
                "tone": "green",
                "icon": "check-circle",
            },
            {
                "label": "Produits non conformes",
                "value": str(defect),
                "hint": "Statut NON CONFORME",
                "tone": "red",
                "icon": "alert-circle",
            },
            {
                "label": "Taux de conformité",
                "value": rate_value,
                "hint": "Conformes / produits inspectés",
                "tone": "blue",
                "icon": "trending-up",
            },
        ]
    )

    left, right = st.columns(2, gap="large")
    with left:
        ui.donut_panel(ok, defect)
    with right:
        ui.category_panel(items, sorted(CKPT_URLS.keys()))

    with st.container(key="card_last_inspections"):
        title_col, action_col = st.columns([4, 1.15], vertical_alignment="center")
        with title_col:
            st.markdown(
                '<div class="panel-title">Dernières inspections</div>'
                '<div class="panel-subtitle">Les 8 analyses les plus récentes enregistrées localement.</div>',
                unsafe_allow_html=True,
            )
        with action_col:
            session_results = st.session_state.get("results", [])
            if session_results:
                latest = session_results[-1]
                st.button(
                    "Voir dans XAI",
                    key="dash_open_xai",
                    icon=":material/insights:",
                    width="stretch",
                    on_click=_open_xai,
                    args=(latest["id"],),
                )

        ui.last_inspections_table(items[:8])

        if total == 0:
            empty_left, empty_mid, empty_right = st.columns([1.2, 1, 1.2])
            with empty_mid:
                st.button(
                    "Lancer une inspection",
                    type="primary",
                    icon=":material/play_arrow:",
                    key="dash_empty_start",
                    width="stretch",
                    on_click=navigate,
                    args=("Inspection",),
                )
