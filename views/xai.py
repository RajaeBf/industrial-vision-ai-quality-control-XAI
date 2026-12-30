"""Page XAI Analysis : comparaison image / heatmap et explication des décisions."""
import streamlit as st
import streamlit.components.v1 as components

from core.inspection import status_to_label
from ui import components as ui
from ui.navigation import navigate


def render() -> None:
    results = st.session_state.get("results", [])

    ui.page_header(
        "XAI Analysis",
        "Visualisez ce que le modèle a analysé et comprenez, en langage clair, pourquoi un produit est "
        "classé conforme ou non conforme.",
        eyebrow="Explicabilité",
    )

    if not results:
        ui.empty_state(
            "insights",
            "Aucune analyse à expliquer",
            "Lancez une inspection pour afficher l'image originale, la heatmap, la région anormale et "
            "l'explication détaillée du score obtenu.",
        )
        left, mid, right = st.columns([1.2, 1, 1.2])
        with mid:
            st.button(
                "Lancer une inspection",
                type="primary",
                icon=":material/play_arrow:",
                key="xai_empty_start",
                width="stretch",
                on_click=navigate,
                args=("Inspection",),
            )
        return

    ordered = list(reversed(results))
    result_ids = [item["id"] for item in ordered]

    if st.session_state.get("xai_selected_id") not in result_ids:
        st.session_state["xai_selected_id"] = result_ids[0]

    def _format_option(result_id: str) -> str:
        for item in ordered:
            if item["id"] == result_id:
                return (
                    f"{item['filename']} · {status_to_label(item['status'])} · "
                    f"{ui.format_datetime(item['timestamp'])}"
                )
        return result_id

    st.selectbox(
        "Inspection à analyser",
        options=result_ids,
        format_func=_format_option,
        key="xai_selected_id",
    )

    result = next(item for item in ordered if item["id"] == st.session_state["xai_selected_id"])
    ui.xai_hero(result)

    original_uri = ui.rgb_to_data_uri(result["original_rgb"], ".jpeg", 88)
    heatmap_uri = ui.rgb_to_data_uri(result["heatmap_rgb"], ".jpeg", 88)

    left, right = st.columns(2, gap="large")
    with left:
        st.markdown(
            ui.image_panel_html("Image originale", result["filename"], original_uri),
            unsafe_allow_html=True,
        )
    with right:
        st.markdown(
            ui.image_panel_html("Heatmap", "Superposition JET + zone du défaut", heatmap_uri),
            unsafe_allow_html=True,
        )

    with st.container(key="card_xai_compare"):
        st.markdown(
            '<div class="panel-title">Comparaison interactive</div>'
            '<div class="panel-subtitle">Faites glisser le curseur pour comparer l\'image originale et la heatmap.</div>',
            unsafe_allow_html=True,
        )
        components.html(
            ui.comparison_slider_html(original_uri, heatmap_uri),
            height=480,
            scrolling=False,
        )

    details_left, details_right = st.columns([1.05, 1], gap="large")
    with details_left:
        ui.region_panel(result)
    with details_right:
        ui.guide_panel(result)
