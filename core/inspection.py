"""Exécution des inspections et de la calibration.

La logique de décision reste entièrement dans `patchcore_inference.analyze_product`,
qui n'est pas modifié : ce module ne fait qu'orchestrer les appels et conserver
les résultats réellement calculés pour l'affichage.
"""
import uuid
from datetime import datetime

import cv2
import numpy as np

from patchcore_inference import analyze_product
from lime_explanation import explain_with_lime


def decode_image_bytes(data: bytes):
    """Décode des octets d'image en BGR, ou None si illisible."""
    file_bytes = np.frombuffer(data, np.uint8)
    return cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)


def status_to_label(status: str) -> str:
    if status == "OK":
        return "CONFORME"
    if status == "DEFAUT":
        return "NON CONFORME"
    return status


def run_inspection_batch(model, device, items, threshold, category, progress_callback=None):
    """Analyse une liste de (nom, image_bgr) comme l'application d'origine."""
    results = []
    total = len(items)

    for idx, (name, bgr) in enumerate(items):
        if progress_callback:
            progress_callback(idx, total, name)

        result = analyze_product(model, device, bgr, threshold=threshold)

        lime_overlay = None
        lime_contributions = []
        lime_error = None
        try:
            lime_result = explain_with_lime(
                model=model,
                device=device,
                image_bgr=bgr,
                threshold=threshold,
                num_samples=50,
            )
            lime_overlay = np.clip(
                lime_result["lime_overlay"] * 255.0,
                0,
                255,
            ).astype(np.uint8)
            lime_contributions = lime_result.get("contributions", [])
        except Exception as exc:
            # LIME ne doit pas empêcher l'enregistrement de la décision PatchCore.
            lime_error = str(exc)

        timestamp = datetime.now().astimezone().isoformat(timespec="seconds")
        results.append(
            {
                "id": uuid.uuid4().hex,
                "timestamp": timestamp,
                "filename": name,
                "category": category,
                "score": float(result["score"]),
                "threshold": float(threshold),
                "status": result["status"],
                "defect_bbox": tuple(result["defect_bbox"]) if result["defect_bbox"] else None,
                "width": int(bgr.shape[1]),
                "height": int(bgr.shape[0]),
                "original_rgb": cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB),
                "heatmap_rgb": cv2.cvtColor(result["heatmap_overlay"], cv2.COLOR_BGR2RGB),
                "lime_overlay_rgb": lime_overlay,
                "lime_contributions": lime_contributions,
                "lime_error": lime_error,
                "debug_raw_output_type": result["debug_raw_output_type"],
                "debug_raw_output_repr": result["debug_raw_output_repr"],
            }
        )

        if progress_callback:
            progress_callback(idx + 1, total, None)

    if progress_callback and total == 0:
        progress_callback(0, 0, None)

    return results


def summarize_results(results: list) -> dict:
    scores = [float(item["score"]) for item in results]
    n_ok = sum(1 for item in results if item["status"] == "OK")
    n_defaut = sum(1 for item in results if item["status"] == "DEFAUT")
    score_min = min(scores) if scores else 0.0
    score_max = max(scores) if scores else 0.0
    return {
        "total": len(results),
        "ok": n_ok,
        "defaut": n_defaut,
        "min": score_min,
        "max": score_max,
        "identical": bool(scores) and (score_max - score_min) < 1e-6,
    }


def score_good_images(model, device, items, progress_callback=None):
    """Calcule les scores bruts d'images 'good' (seuil neutralisé, comme avant)."""
    scores = []
    rows = []
    total = len(items)

    for idx, (name, bgr) in enumerate(items):
        if progress_callback:
            progress_callback(idx, total, name)

        result = analyze_product(model, device, bgr, threshold=1e18)  # jamais DEFAUT ici
        score = float(result["score"])
        scores.append(score)
        rows.append({"name": name, "score": score})

        if progress_callback:
            progress_callback(idx + 1, total, None)

    if progress_callback and total == 0:
        progress_callback(0, 0, None)

    return scores, rows
