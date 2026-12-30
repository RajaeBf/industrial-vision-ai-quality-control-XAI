"""Page Calibration & Settings : catégorie, checkpoint, seuil et calibration."""
import os

import numpy as np
import streamlit as st

from config import CALIBRATION_MARGIN_PCT, CKPT_URLS
from core.checkpoints import (
    auto_checkpoint_status,
    clear_manual_checkpoint,
    ensure_auto_checkpoint,
    get_active_checkpoint,
    save_manual_checkpoint,
)
from core.inspection import decode_image_bytes, score_good_images
from core.settings import (
    default_threshold,
    ensure_threshold_default,
    prepare_threshold_widget,
    set_threshold,
    threshold_key,
)
from patchcore_inference import load_model
from ui import components as ui


def _on_category_change() -> None:
    st.session_state.pop("calibration_result", None)
    st.session_state.pop("_threshold_applied_msg", None)


def _retry_auto_callback(category: str) -> None:
    st.session_state.get("_auto_ckpt", {}).pop(category, None)
    st.session_state.pop("calibration_result", None)


def _clear_manual_callback() -> None:
    clear_manual_checkpoint()
    st.session_state.pop("calibration_result", None)


def _on_threshold_change(category: str) -> None:
    key = threshold_key(category)
    if key in st.session_state:
        set_threshold(category, st.session_state[key], sync_widget=False)


def _apply_threshold_callback(category: str, value: float, message: str) -> None:
    set_threshold(category, float(value))
    st.session_state["_threshold_applied_msg"] = message


def _manual_checkpoint_entry():
    manual = st.session_state.get("manual_ckpt")
    if manual and os.path.exists(manual.get("path", "")):
        return manual
    return None


def render() -> None:
    category = st.session_state.get("category", "default")
    ensure_threshold_default(category)
    applied_message = st.session_state.pop("_threshold_applied_msg", None)

    manual = _manual_checkpoint_entry()
    if category in CKPT_URLS and manual is None:
        ensure_auto_checkpoint(category)

    auto_state = st.session_state.get("_auto_ckpt", {}).get(category) or auto_checkpoint_status(category)
    checkpoint = get_active_checkpoint(category)

    ui.page_header(
        "Calibration & Settings",
        "Choisissez la catégorie de produit, gérez le checkpoint PatchCore, ajustez le seuil de décision "
        "et calibrez-le à partir d'images de référence conformes.",
        eyebrow="Configuration",
    )

    # ---------- 1. Catégorie & checkpoint ----------
    with st.container(key="card_settings_checkpoint"):
        st.markdown(
            '<div class="panel-title">Catégorie & checkpoint</div>'
            '<div class="panel-subtitle">Sélectionnez la catégorie de produit et vérifiez le checkpoint utilisé par le modèle.</div>',
            unsafe_allow_html=True,
        )

        if CKPT_URLS:
            st.selectbox(
                "Catégorie de produit",
                sorted(CKPT_URLS.keys()),
                key="category",
                on_change=_on_category_change,
            )

        if manual:
            ui.callout(
                "info",
                "Checkpoint manuel actif",
                f"{manual['name']} remplace le checkpoint automatique pour toutes les analyses de cette session.",
            )

        if CKPT_URLS and manual is None:
            if auto_state.get("error"):
                ui.callout(
                    "danger",
                    "Échec du téléchargement automatique du checkpoint",
                    str(auto_state["error"]),
                )
                st.button(
                    "Réessayer le téléchargement",
                    key="retry_auto_ckpt",
                    icon=":material/refresh:",
                    on_click=_retry_auto_callback,
                    args=(category,),
                )
            elif auto_state.get("path"):
                ui.callout(
                    "success",
                    f"Checkpoint '{category}' chargé automatiquement",
                    "Le modèle est prêt pour l'inspection et la calibration.",
                )
            else:
                ui.callout(
                    "warning",
                    "Checkpoint non chargé",
                    "Téléchargez un checkpoint automatiquement ou utilisez l'upload manuel ci-dessous.",
                )

        with st.expander("Utiliser un autre checkpoint (upload manuel)", expanded=(checkpoint is None)):
            ckpt_file = st.file_uploader(
                "Checkpoint entraîné (.ckpt)",
                type=["ckpt"],
                key="manual_ckpt_uploader",
            )
            if ckpt_file is not None:
                _entry, changed = save_manual_checkpoint(ckpt_file)
                if changed:
                    st.session_state.pop("calibration_result", None)
                    st.session_state.pop("_threshold_applied_msg", None)
                    st.rerun()

            if manual:
                st.button(
                    "Revenir au checkpoint automatique",
                    key="clear_manual_ckpt",
                    icon=":material/delete:",
                    on_click=_clear_manual_callback,
                )

    # ---------- 2. Seuil de décision ----------
    with st.container(key="card_settings_threshold"):
        st.markdown(
            '<div class="panel-title">Seuil de décision</div>'
            '<div class="panel-subtitle">Le score brut PatchCore n\'est pas borné entre 0 et 1 : '
            "le seuil se règle avec précaution, idéalement à partir de la calibration ci-dessous.</div>",
            unsafe_allow_html=True,
        )

        default_value = default_threshold(category)
        widget_key = prepare_threshold_widget(category)
        input_col, reset_col = st.columns([2.6, 1], vertical_alignment="bottom")
        with input_col:
            st.number_input(
                "Seuil de décision (score d'anomalie)",
                min_value=0.0,
                max_value=1000.0,
                step=0.1,
                key=widget_key,
                on_change=_on_threshold_change,
                args=(category,),
                help=(
                    "Le score brut Patchcore n'est PAS borné entre 0 et 1. Utilise la calibration par "
                    "images de référence pour obtenir une valeur fiable, puis applique-la ici."
                ),
            )
        with reset_col:
            st.button(
                "Seuil par défaut",
                key="reset_threshold",
                icon=":material/restart_alt:",
                width="stretch",
                on_click=_apply_threshold_callback,
                args=(
                    category,
                    default_value,
                    f"Seuil de la catégorie « {category} » rétabli à {default_value:.2f}.",
                ),
            )
        st.caption(
            f"Seuil par défaut pour cette catégorie : **{default_value:.2f}** (modifiable ci-dessus)."
        )
        if applied_message:
            ui.callout("success", "Seuil mis à jour", applied_message)

    # ---------- 3. Calibration par images de référence ----------
    with st.container(key="card_settings_calibration"):
        st.markdown(
            '<div class="panel-title">Calibration par images de référence</div>'
            '<div class="panel-subtitle">Calculez un seuil suggéré à partir d\'images que vous savez conformes.</div>',
            unsafe_allow_html=True,
        )
        st.caption(
            "Uploadez une série d'images que vous savez être BONNES (issues de votre set de test/validation, "
            "statut good). L'application calcule leurs scores bruts et suggère un seuil placé juste au-dessus "
            "du pire d'entre eux, avec une marge. Plus vous fournissez d'images good variées (différents "
            "angles/reflets), plus le seuil sera fiable."
        )

        good_files = st.file_uploader(
            "Images 'good' connues (plusieurs)",
            type=["png", "jpg", "jpeg"],
            accept_multiple_files=True,
            key="calib_good",
        )

        margin_pct = CALIBRATION_MARGIN_PCT
        run_calib = st.button(
            "Calculer le seuil suggéré",
            type="primary",
            icon=":material/science:",
            key="run_calibration",
            disabled=(checkpoint is None or not good_files),
        )
        if checkpoint is None:
            st.caption("Un checkpoint est nécessaire pour lancer la calibration.")
        elif not good_files:
            st.caption("Ajoutez des images de référence conformes pour activer la calibration.")

        if run_calib:
            if checkpoint is None or not good_files:
                ui.callout(
                    "danger",
                    "Calibration impossible",
                    "Merci d'avoir un checkpoint chargé (auto ou upload manuel) ET plusieurs images 'good'.",
                )
            else:
                st.session_state.pop("calibration_result", None)
                model = None
                with st.spinner("Chargement du modèle..."):
                    try:
                        model, device = load_model(checkpoint["path"])
                    except Exception as exc:
                        ui.callout("danger", "Échec du chargement du modèle", str(exc))

                if model is not None:
                    items = []
                    invalid = []
                    for uploaded in good_files:
                        bgr = decode_image_bytes(uploaded.getvalue())
                        if bgr is None:
                            invalid.append(uploaded.name)
                            continue
                        items.append((uploaded.name, bgr))

                    if invalid:
                        ui.callout(
                            "warning",
                            "Image(s) ignorée(s)",
                            "Impossible de lire : " + ", ".join(invalid),
                        )

                    if not items:
                        ui.callout("warning", "Aucune image valide", "Aucune des images fournies n'a pu être lue.")
                    else:
                        progress_slot = st.empty()

                        def _progress(done, total, current_name):
                            if not total:
                                return
                            fraction = max(0.0, min(1.0, done / total))
                            if current_name is not None:
                                text = f"Analyse {min(done + 1, total)}/{total} — {current_name}"
                            else:
                                text = f"{done}/{total} image(s) traitée(s)"
                            progress_slot.progress(fraction, text=text)

                        try:
                            scores, rows = score_good_images(model, device, items, _progress)
                        except Exception as exc:
                            progress_slot.empty()
                            ui.callout("danger", "Erreur pendant la calibration", str(exc))
                            scores, rows = [], []

                        progress_slot.empty()

                        if scores:
                            good_scores = np.array(scores, dtype=float)
                            worst_good = float(good_scores.max())
                            suggested_threshold = worst_good * (1 + margin_pct / 100)
                            st.session_state["calibration_result"] = {
                                "category": category,
                                "count": int(good_scores.size),
                                "min": float(good_scores.min()),
                                "mean": float(good_scores.mean()),
                                "max": worst_good,
                                "suggested": float(suggested_threshold),
                                "margin_pct": margin_pct,
                                "rows": rows,
                            }

        calib = st.session_state.get("calibration_result")
        if calib and calib.get("category") == category:
            st.markdown(ui.calibration_result_html(calib), unsafe_allow_html=True)
            apply_col, note_col = st.columns([1.2, 2.8], vertical_alignment="center")
            with apply_col:
                st.button(
                    "Appliquer ce seuil",
                    key="apply_suggested_threshold",
                    type="primary",
                    icon=":material/check:",
                    width="stretch",
                    on_click=_apply_threshold_callback,
                    args=(
                        category,
                        calib["suggested"],
                        f"Seuil de la catégorie « {category} » mis à jour à {calib['suggested']:.3f}.",
                    ),
                )
            with note_col:
                st.caption("Le seuil est appliqué à la catégorie active. La règle de décision du modèle reste inchangée.")
            with st.expander("Détail par image"):
                st.markdown(ui.calibration_rows_html(calib["rows"]), unsafe_allow_html=True)

    # ---------- 4. Informations sur la calibration ----------
    st.markdown(ui.calibration_info_html(margin_pct), unsafe_allow_html=True)
