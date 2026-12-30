"""Page Inspection : upload, prévisualisation, progression et résultats réels."""
import streamlit as st

from core.checkpoints import get_active_checkpoint
from core.history import append_records, to_history_record
from core.inspection import decode_image_bytes, run_inspection_batch, summarize_results
from core.settings import get_threshold
from patchcore_inference import load_model
from ui import components as ui
from ui.navigation import navigate


def _file_sig(uploaded_file) -> str:
    file_id = getattr(uploaded_file, "file_id", "") or ""
    return f"{file_id}:{uploaded_file.name}:{uploaded_file.size}"


def _sync_upload_cache(image_files):
    """Décode chaque image une seule fois et met en cache aperçu + BGR."""
    cache = st.session_state.setdefault("_upload_previews", {})
    active_sigs = set()
    entries = {}

    for uploaded in image_files:
        sig = _file_sig(uploaded)
        active_sigs.add(sig)
        entry = cache.get(sig)
        if entry is None:
            bgr = decode_image_bytes(uploaded.getvalue())
            if bgr is None:
                entry = {"bgr": None, "thumb": "", "width": 0, "height": 0}
            else:
                height, width = bgr.shape[:2]
                entry = {
                    "bgr": bgr,
                    "thumb": ui.bgr_to_thumbnail_uri(bgr),
                    "width": width,
                    "height": height,
                }
            cache[sig] = entry
        entries[sig] = entry

    for sig in list(cache.keys()):
        if sig not in active_sigs:
            cache.pop(sig, None)

    return entries


def _open_xai(result_id: str) -> None:
    st.session_state["xai_selected_id"] = result_id
    st.session_state["page"] = "XAI Analysis"


def _render_result_card(result: dict, is_first: bool) -> None:
    result_id = result["id"]
    with st.container(key=f"result_card_{result_id}"):
        col_image, col_info, col_heatmap = st.columns(
            [1.05, 1.12, 1.05], gap="medium", vertical_alignment="top"
        )
        with col_image:
            st.image(result["original_rgb"], caption=result["filename"], width="stretch")
        with col_info:
            st.markdown(ui.result_info_html(result), unsafe_allow_html=True)
            st.button(
                "Expliquer avec XAI",
                key=f"to_xai_{result_id}",
                icon=":material/insights:",
                width="stretch",
                on_click=_open_xai,
                args=(result_id,),
            )
        with col_heatmap:
            st.image(
                result["heatmap_rgb"],
                caption="Carte de chaleur + zone du défaut",
                width="stretch",
            )

        if is_first:
            with st.expander("Debug (premier produit) — type et contenu brut de la sortie modèle"):
                st.write(f"Type : `{result['debug_raw_output_type']}`")
                st.code(result["debug_raw_output_repr"])


def render() -> None:
    category = st.session_state.get("category", "default")
    threshold = get_threshold(category)
    checkpoint = get_active_checkpoint(category)
    auto_state = st.session_state.get("_auto_ckpt", {}).get(category, {})

    ui.page_header(
        "Inspection",
        "Déposez une ou plusieurs images de produits. Chaque image est analysée comme un produit unique "
        "par le modèle PatchCore chargé.",
        eyebrow="Contrôle qualité",
    )
    ui.context_bar(category, threshold, checkpoint)

    if checkpoint is None:
        if auto_state.get("error"):
            ui.callout(
                "danger",
                "Checkpoint indisponible",
                f"Échec du téléchargement automatique du checkpoint : {auto_state['error']}",
            )
        else:
            ui.callout(
                "warning",
                "Aucun checkpoint disponible",
                "Chargez un checkpoint dans Calibration & Settings (téléchargement automatique ou upload manuel) "
                "avant de lancer une inspection.",
            )
        st.button(
            "Ouvrir Calibration & Settings",
            key="inspection_open_settings",
            icon=":material/tune:",
            on_click=navigate,
            args=("Calibration & Settings",),
        )

    with st.container(key="card_upload"):
        st.markdown(
            '<div class="panel-title">Images à inspecter</div>'
            '<div class="panel-subtitle">Formats acceptés : PNG, JPG, JPEG — une image correspond à un seul produit.</div>',
            unsafe_allow_html=True,
        )
        image_files = st.file_uploader(
            "Images de produits (une image = un produit)",
            type=["png", "jpg", "jpeg"],
            accept_multiple_files=True,
            key="images",
            label_visibility="collapsed",
        )

    decoded_entries = {}
    if image_files:
        decoded_entries = _sync_upload_cache(image_files)
        cards = []
        for uploaded in image_files:
            entry = decoded_entries.get(_file_sig(uploaded)) or {
                "thumb": "",
                "width": 0,
                "height": 0,
            }
            cards.append(
                ui.preview_card_html(uploaded.name, entry["width"], entry["height"], entry["thumb"])
            )
        ui.preview_grid(cards)
    else:
        # Libère les images décodées lorsque l'utilisateur retire tous les fichiers
        st.session_state.pop("_upload_previews", None)

    action_col, hint_col = st.columns([1.1, 3.5], vertical_alignment="center")
    with action_col:
        run_images = st.button(
            "Start Inspection",
            type="primary",
            icon=":material/play_arrow:",
            key="run_inspection",
            width="stretch",
            disabled=(checkpoint is None or not image_files),
        )
    with hint_col:
        if checkpoint is None:
            st.caption("Start Inspection sera disponible dès qu'un checkpoint sera chargé.")
        elif not image_files:
            st.caption("Ajoutez au moins une image pour activer Start Inspection.")
        else:
            st.caption(f"{len(image_files)} image(s) prête(s) — seuil appliqué : {threshold:.2f}")

    if run_images:
        if checkpoint is None or not image_files:
            ui.callout(
                "danger",
                "Analyse impossible",
                "Merci d'avoir un checkpoint chargé (auto ou upload manuel) ET au moins une image.",
            )
        else:
            model = None
            with st.spinner("Chargement du modèle..."):
                try:
                    model, device = load_model(checkpoint["path"])
                except Exception as exc:
                    ui.callout("danger", "Échec du chargement du modèle", str(exc))

            if model is not None:
                items = []
                unreadable = []
                for uploaded in image_files:
                    sig = _file_sig(uploaded)
                    entry = decoded_entries.get(sig)
                    bgr = entry["bgr"] if entry else decode_image_bytes(uploaded.getvalue())
                    if bgr is None:
                        unreadable.append(uploaded.name)
                        continue
                    items.append((uploaded.name, bgr))

                if unreadable:
                    ui.callout(
                        "warning",
                        "Image(s) ignorée(s)",
                        "Impossible de lire : " + ", ".join(unreadable),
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
                        results = run_inspection_batch(
                            model, device, items, threshold, category, _progress
                        )
                    except Exception as exc:
                        progress_slot.empty()
                        ui.callout("danger", "Erreur pendant l'analyse", str(exc))
                        results = []

                    if results:
                        progress_slot.empty()
                        write_error = None
                        try:
                            append_records([to_history_record(item) for item in results])
                        except Exception as exc:
                            write_error = str(exc)

                        st.session_state["results"] = results
                        st.session_state["current_batch_ids"] = [item["id"] for item in results]
                        st.session_state["last_write_error"] = write_error
                        st.session_state["xai_selected_id"] = results[-1]["id"]

    batch_ids = st.session_state.get("current_batch_ids", [])
    results_by_id = {item["id"]: item for item in st.session_state.get("results", [])}
    batch = [results_by_id[result_id] for result_id in batch_ids if result_id in results_by_id]

    if batch:
        st.markdown('<div style="height:0.35rem;"></div>', unsafe_allow_html=True)
        summary = summarize_results(batch)
        ui.results_summary(summary)

        write_error = st.session_state.get("last_write_error")
        if write_error:
            ui.callout(
                "warning",
                "Historique non enregistré",
                "Les résultats restent disponibles dans cette session, mais n'ont pas pu être ajoutés à "
                f"l'historique local : {write_error}",
            )

        if summary["identical"]:
            ui.callout(
                "warning",
                "Scores identiques",
                "Tous les scores sont identiques : le checkpoint a probablement un problème de calibration "
                "plutôt qu'un problème de pipeline.",
            )

        for index, result in enumerate(batch):
            _render_result_card(result, is_first=(index == 0))
    else:
        ui.empty_state(
            "image",
            "Prêt pour une nouvelle inspection",
            "Ajoutez vos images ci-dessus puis cliquez sur Start Inspection. Les résultats réels, la jauge "
            "de score et la heatmap apparaîtront ici.",
        )
