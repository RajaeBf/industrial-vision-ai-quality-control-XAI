"""Composants visuels réutilisables (HTML/SVG natif, sans dépendance externe)."""
import base64
import html as html_lib
import math
from datetime import datetime

import cv2
import streamlit as st

from core.inspection import status_to_label


def esc(value) -> str:
    return html_lib.escape(str(value), quote=True)


# Icônes minimalistes (SVG inline, trait fin)
ICONS = {
    "layers": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3 3 8l9 5 9-5-9-5Z"/><path d="m3 12 9 5 9-5"/><path d="m3 16 9 5 9-5"/></svg>',
    "check-circle": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="m8.5 12.3 2.4 2.4 4.8-5"/></svg>',
    "alert-circle": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7.5v5.2"/><circle cx="12" cy="16.4" r="0.7" fill="currentColor" stroke="none"/></svg>',
    "trending-up": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="m3 17 6-6 4 4 8-8"/><path d="M15 7h6v6"/></svg>',
    "image": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="16" rx="3"/><circle cx="8.5" cy="9.5" r="1.5"/><path d="m21 15-4.5-4.5L7 20"/></svg>',
    "insights": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19V5"/><path d="M4 19h16"/><path d="M8 15v-4"/><path d="M12 15V8"/><path d="M16 15v-6"/></svg>',
    "inbox": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 13h4l2 3h4l2-3h4"/><path d="M5.5 5h13l1.5 8v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1v-5l1.5-8Z"/></svg>',
    "info": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 11v5"/><circle cx="12" cy="7.8" r="0.7" fill="currentColor" stroke="none"/></svg>',
    "warning": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4 3 20h18L12 4Z"/><path d="M12 10v4.2"/><circle cx="12" cy="17" r="0.7" fill="currentColor" stroke="none"/></svg>',
    "x-circle": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="m9 9 6 6"/><path d="m15 9-6 6"/></svg>',
}

CALLOUT_ICONS = {
    "success": "check-circle",
    "danger": "x-circle",
    "warning": "warning",
    "info": "info",
}


# ---------- Formatage / images ----------

def format_datetime(iso_value) -> str:
    try:
        parsed = datetime.fromisoformat(str(iso_value))
        return parsed.strftime("%d/%m/%Y · %H:%M")
    except (ValueError, TypeError):
        return str(iso_value or "—")[:16].replace("T", " ")


def rgb_to_data_uri(rgb_image, fmt: str = ".jpeg", quality: int = 86) -> str:
    """Encode une image RGB numpy en data URI pour l'affichage HTML."""
    bgr = cv2.cvtColor(rgb_image, cv2.COLOR_RGB2BGR)
    if fmt == ".jpeg":
        ok, buffer = cv2.imencode(fmt, bgr, [int(cv2.IMWRITE_JPEG_QUALITY), int(quality)])
        mime = "image/jpeg"
    else:
        ok, buffer = cv2.imencode(fmt, bgr)
        mime = "image/png"
    if not ok:
        return ""
    encoded = base64.b64encode(buffer.tobytes()).decode("ascii")
    return f"data:{mime};base64,{encoded}"


def bgr_to_thumbnail_uri(bgr_image, max_width: int = 420, quality: int = 80) -> str:
    """Crée une miniature JPEG (data URI) à partir d'une image BGR."""
    if bgr_image is None:
        return ""
    height, width = bgr_image.shape[:2]
    thumb = bgr_image
    if width > max_width:
        scale = max_width / float(width)
        thumb = cv2.resize(bgr_image, (max_width, max(1, int(height * scale))), interpolation=cv2.INTER_AREA)
    rgb = cv2.cvtColor(thumb, cv2.COLOR_BGR2RGB)
    return rgb_to_data_uri(rgb, ".jpeg", quality)


# ---------- Éléments de base ----------

def status_badge(status: str) -> str:
    label = status_to_label(status)
    if status == "OK":
        return f'<span class="badge badge-ok"><span class="badge-dot"></span>{esc(label)}</span>'
    if status == "DEFAUT":
        return f'<span class="badge badge-bad"><span class="badge-dot"></span>{esc(label)}</span>'
    return f'<span class="badge badge-bad"><span class="badge-dot"></span>{esc(label)}</span>'


def chip(label: str, value=None) -> str:
    if value is None:
        return f'<span class="chip">{esc(label)}</span>'
    return f'<span class="chip">{esc(label)} <strong>{esc(value)}</strong></span>'


def page_header(title: str, subtitle: str, eyebrow: str = "") -> None:
    eyebrow_html = f'<div class="page-eyebrow">{esc(eyebrow)}</div>' if eyebrow else ""
    st.markdown(
        f'<div class="page-header">{eyebrow_html}'
        f'<h1 class="page-title">{esc(title)}</h1>'
        f'<div class="page-subtitle">{esc(subtitle)}</div></div>',
        unsafe_allow_html=True,
    )


def callout(kind: str, title: str, body: str = "") -> None:
    icon = ICONS.get(CALLOUT_ICONS.get(kind, "info"), ICONS["info"])
    body_html = f'<div class="callout-body">{esc(body)}</div>' if body else ""
    st.markdown(
        f'<div class="callout callout-{esc(kind)}">'
        f'<div class="callout-icon">{icon}</div>'
        f'<div><div class="callout-title">{esc(title)}</div>{body_html}</div></div>',
        unsafe_allow_html=True,
    )


def empty_state(icon: str, title: str, text: str) -> None:
    icon_svg = ICONS.get(icon, ICONS["inbox"])
    st.markdown(
        f'<div class="empty-state"><div class="empty-icon">{icon_svg}</div>'
        f'<div class="empty-title">{esc(title)}</div>'
        f'<div class="empty-text">{esc(text)}</div></div>',
        unsafe_allow_html=True,
    )


def panel(title: str, subtitle: str, body_html: str) -> str:
    subtitle_html = f'<div class="panel-subtitle">{esc(subtitle)}</div>' if subtitle else ""
    return (
        f'<div class="panel"><div class="panel-head"><div>'
        f'<div class="panel-title">{esc(title)}</div>{subtitle_html}'
        f"</div></div>{body_html}</div>"
    )


def context_bar(category: str, threshold: float, checkpoint) -> None:
    if checkpoint:
        ckpt_html = chip("Checkpoint", checkpoint.get("label", "chargé"))
    else:
        ckpt_html = '<span class="chip" style="border-color:#F5DFC0;background:#FDF5E8;color:#A9751F;">Checkpoint non chargé</span>'
    st.markdown(
        f'<div class="context-bar"><span class="context-label">Contexte actuel</span>'
        f'{chip("Catégorie", category)}'
        f'{chip("Seuil", f"{float(threshold):.2f}")}'
        f"{ckpt_html}</div>",
        unsafe_allow_html=True,
    )


# ---------- Sidebar ----------

def sidebar_brand() -> None:
    logo = (
        '<svg viewBox="0 0 42 42" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Industrial Vision AI">'
        '<rect width="42" height="42" rx="13" fill="#4169E1"/>'
        '<path d="M10.5 15V11.5a1 1 0 0 1 1-1H15M31.5 15v-3.5a1 1 0 0 0-1-1H27M10.5 27v3.5a1 1 0 0 0 1 1H15M31.5 27v3.5a1 1 0 0 1-1 1H27" '
        'fill="none" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round"/>'
        '<circle cx="21" cy="21" r="7.2" fill="none" stroke="#FFFFFF" stroke-width="2"/>'
        '<circle cx="21" cy="21" r="2.8" fill="#FFFFFF"/>'
        "</svg>"
    )
    st.markdown(
        f'<div class="brand"><div class="brand-logo">{logo}</div>'
        '<div><div class="brand-name">Industrial Vision AI</div>'
        '<div class="brand-sub">Quality Control</div></div></div>',
        unsafe_allow_html=True,
    )


def sidebar_status(category: str, threshold: float, checkpoint) -> None:
    if checkpoint:
        dot = '<span class="status-dot ok"></span>Checkpoint chargé'
    else:
        dot = '<span class="status-dot off"></span>Checkpoint non chargé'
    st.markdown(
        f'<div class="sidebar-status"><div class="status-row"><span>{dot}</span></div>'
        '<div class="status-meta">'
        f'<div class="status-meta-row"><span>Catégorie</span><strong>{esc(category)}</strong></div>'
        f'<div class="status-meta-row"><span>Seuil actif</span><strong>{float(threshold):.2f}</strong></div>'
        "</div></div>",
        unsafe_allow_html=True,
    )


# ---------- Dashboard ----------

def kpi_cards(items: list) -> None:
    cards = []
    for item in items:
        tone = item.get("tone", "neutral")
        icon_svg = ICONS.get(item.get("icon", "layers"), ICONS["layers"])
        cards.append(
            '<div class="kpi-card">'
            '<div class="kpi-top">'
            f'<div class="kpi-label">{esc(item.get("label", ""))}</div>'
            f'<div class="kpi-icon tone-{esc(tone)}">{icon_svg}</div>'
            "</div>"
            f'<div class="kpi-value">{esc(item.get("value", "—"))}</div>'
            f'<div class="kpi-hint">{esc(item.get("hint", ""))}</div>'
            "</div>"
        )
    st.markdown(f'<div class="kpi-grid">{"".join(cards)}</div>', unsafe_allow_html=True)


def donut_panel(ok: int, defect: int) -> None:
    total = ok + defect
    if total == 0:
        body = (
            '<div class="empty-state"><div class="empty-icon">'
            f'{ICONS["inbox"]}</div><div class="empty-title">Aucune inspection pour le moment</div>'
            '<div class="empty-text">Le graphique se remplira automatiquement après votre première analyse dans la page Inspection.</div></div>'
        )
        st.markdown(panel("Distribution des inspections", "Répartition réelle des produits analysés.", body), unsafe_allow_html=True)
        return

    radius = 52.0
    circumference = 2 * math.pi * radius
    gap = 5.0 if ok > 0 and defect > 0 else 0.0
    ok_arc = max(ok / total * circumference - gap, 0.0) if ok > 0 else 0.0
    bad_arc = max(defect / total * circumference - gap, 0.0) if defect > 0 else 0.0
    ok_offset = 0.0
    bad_offset = -(ok / total * circumference)

    svg = (
        '<div class="donut-wrap"><svg viewBox="0 0 140 140" role="img" aria-label="Distribution des inspections">'
        f'<circle cx="70" cy="70" r="{radius}" fill="none" stroke="#EEF2F7" stroke-width="14"/>'
        f'<circle cx="70" cy="70" r="{radius}" fill="none" stroke="#16A36A" stroke-width="14" '
        f'stroke-dasharray="{ok_arc:.2f} {circumference - ok_arc:.2f}" stroke-dashoffset="{ok_offset:.2f}" '
        'stroke-linecap="round" transform="rotate(-90 70 70)"/>'
        f'<circle cx="70" cy="70" r="{radius}" fill="none" stroke="#E05252" stroke-width="14" '
        f'stroke-dasharray="{bad_arc:.2f} {circumference - bad_arc:.2f}" stroke-dashoffset="{bad_offset:.2f}" '
        'stroke-linecap="round" transform="rotate(-90 70 70)"/>'
        f'<text x="70" y="67" text-anchor="middle" class="donut-value">{total}</text>'
        '<text x="70" y="84" text-anchor="middle" class="donut-label">inspection(s)</text>'
        "</svg></div>"
    )
    legend = (
        '<div class="legend">'
        '<div class="legend-item"><span class="legend-dot" style="background:#16A36A;"></span>'
        f'<span class="legend-name">Conformes</span><span class="legend-value">{ok}</span>'
        f'<span class="legend-pct">{ok / total * 100:.1f} %</span></div>'
        '<div class="legend-item"><span class="legend-dot" style="background:#E05252;"></span>'
        f'<span class="legend-name">Non conformes</span><span class="legend-value">{defect}</span>'
        f'<span class="legend-pct">{defect / total * 100:.1f} %</span></div>'
        "</div>"
    )
    st.markdown(
        panel("Distribution des inspections", "Répartition réelle des produits analysés.", f'<div class="dist-layout">{svg}{legend}</div>'),
        unsafe_allow_html=True,
    )


def category_panel(items: list, categories: list) -> None:
    counts = {}
    for item in items:
        cat = str(item.get("category", "—"))
        bucket = counts.setdefault(cat, {"total": 0, "ok": 0, "defaut": 0})
        bucket["total"] += 1
        if item.get("status") == "OK":
            bucket["ok"] += 1
        elif item.get("status") == "DEFAUT":
            bucket["defaut"] += 1

    ordered = []
    for cat in list(categories) + sorted(counts.keys()):
        if cat not in ordered:
            ordered.append(cat)
    ordered = [cat for cat in ordered if counts.get(cat, {}).get("total", 0) > 0]

    if not ordered:
        body = (
            '<div class="empty-state"><div class="empty-icon">'
            f'{ICONS["layers"]}</div><div class="empty-title">Pas encore de répartition</div>'
            '<div class="empty-text">Les catégories analysées apparaîtront ici avec leur taux de conformité réel.</div></div>'
        )
        st.markdown(panel("Répartition par catégorie", "Conformité observée pour chaque catégorie.", body), unsafe_allow_html=True)
        return

    rows = []
    for cat in ordered:
        bucket = counts[cat]
        total = bucket["total"]
        ok_pct = bucket["ok"] / total * 100 if total else 0
        bad_pct = bucket["defaut"] / total * 100 if total else 0
        rows.append(
            '<div class="cat-row">'
            f'<div class="cat-top"><span class="cat-name">{esc(cat)}</span>'
            f'<span class="cat-counts">{total} inspection(s) · {bucket["ok"]} conformes · {bucket["defaut"]} non conformes</span></div>'
            '<div class="cat-bar">'
            f'<div class="cat-bar-ok" style="width:{ok_pct:.1f}%"></div>'
            f'<div class="cat-bar-bad" style="width:{bad_pct:.1f}%"></div>'
            "</div></div>"
        )
    st.markdown(panel("Répartition par catégorie", "Conformité observée pour chaque catégorie de produit.", "".join(rows)), unsafe_allow_html=True)


def last_inspections_table(items: list) -> None:
    if not items:
        st.markdown(
            '<div class="empty-state"><div class="empty-icon">'
            f'{ICONS["inbox"]}</div><div class="empty-title">Aucune inspection enregistrée</div>'
            '<div class="empty-text">Lancez une première analyse pour voir apparaître ici vos dernières inspections réelles.</div></div>',
            unsafe_allow_html=True,
        )
        return

    rows = []
    for item in items:
        rows.append(
            "<tr>"
            f'<td class="cell-file" title="{esc(item.get("filename", ""))}">{esc(item.get("filename", "—"))}</td>'
            f'<td><span class="chip">{esc(item.get("category", "—"))}</span></td>'
            f'<td class="mono">{float(item.get("score", 0.0)):.3f}</td>'
            f'<td class="mono cell-muted">{float(item.get("threshold", 0.0)):.2f}</td>'
            f'<td>{status_badge(item.get("status", ""))}</td>'
            f'<td class="cell-muted" style="white-space:nowrap;">{esc(format_datetime(item.get("timestamp", "")))}</td>'
            "</tr>"
        )
    table = (
        '<div class="table-scroll"><table class="data-table">'
        "<thead><tr><th>Fichier</th><th>Catégorie</th><th>Score</th><th>Seuil</th><th>Statut</th><th>Date</th></tr></thead>"
        f'<tbody>{"".join(rows)}</tbody></table></div>'
    )
    st.markdown(table, unsafe_allow_html=True)


# ---------- Inspection ----------

def preview_card_html(name: str, width, height, thumb_uri: str) -> str:
    if not thumb_uri:
        return (
            '<div class="preview-card">'
            '<div style="height:128px;display:grid;place-items:center;background:#FCEEEE;color:#C63F3F;font-size:0.78rem;">Image illisible</div>'
            f'<div class="preview-meta"><span class="preview-name" title="{esc(name)}">{esc(name)}</span>'
            '<span class="preview-dims">Format non pris en charge</span></div></div>'
        )
    return (
        '<div class="preview-card">'
        f'<img src="{thumb_uri}" alt="Aperçu de {esc(name)}">'
        f'<div class="preview-meta"><span class="preview-name" title="{esc(name)}">{esc(name)}</span>'
        f'<span class="preview-dims">{int(width)} × {int(height)} px</span></div></div>'
    )


def preview_grid(cards: list) -> None:
    st.markdown(f'<div class="preview-grid">{"".join(cards)}</div>', unsafe_allow_html=True)


def results_summary(summary: dict) -> None:
    cards = [
        ("Total analysé", str(summary["total"]), ""),
        ("Conformes", str(summary["ok"]), "ok"),
        ("Non conformes", str(summary["defaut"]), "bad"),
        ("Plage de scores", f'{summary["min"]:.3f} — {summary["max"]:.3f}', ""),
    ]
    html = "".join(
        f'<div class="summary-card"><div class="summary-label">{esc(label)}</div>'
        f'<div class="summary-value {css}">{esc(value)}</div></div>'
        for label, value, css in cards
    )
    st.markdown(f'<div class="summary-grid">{html}</div>', unsafe_allow_html=True)


def score_gauge(score: float, threshold: float, status: str) -> str:
    """Jauge purement visuelle : position du score et du seuil sur une même échelle."""
    score = float(score)
    threshold = float(threshold)
    scale = max(abs(score), abs(threshold), 1e-9) * 1.18
    fill_pct = max(0.0, min(100.0, score / scale * 100.0))
    threshold_pct = max(0.0, min(100.0, threshold / scale * 100.0))
    tone = "ok" if status == "OK" else "bad"
    return (
        f'<div class="gauge gauge-{tone}">'
        '<div class="gauge-track">'
        f'<div class="gauge-fill" style="width:{fill_pct:.1f}%"></div>'
        f'<div class="gauge-marker" style="left:{threshold_pct:.1f}%"></div>'
        "</div>"
        '<div class="gauge-labels">'
        f"<span>Seuil {threshold:.2f}</span><span>Score {score:.2f}</span>"
        "</div></div>"
    )


def result_info_html(result: dict) -> str:
    score = float(result["score"])
    threshold = float(result["threshold"])
    bbox = result.get("defect_bbox")
    if bbox:
        x, y, w, h = bbox
        zone_text = f"({x}, {y}, {w}, {h})"
    else:
        zone_text = "Aucune"

    return (
        '<div class="result-status-row">'
        f'{status_badge(result["status"])}'
        f'{chip("Seuil", f"{threshold:.2f}")}'
        "</div>"
        '<div class="score-caption">Score d\'anomalie</div>'
        f'<div class="score-value">{score:.6f}</div>'
        f"{score_gauge(score, threshold, result['status'])}"
        '<div class="score-meta">'
        f'<div class="meta-box"><div class="meta-label">Seuil de décision</div><div class="meta-value">{threshold:.2f}</div></div>'
        f'<div class="meta-box"><div class="meta-label">Zone du défaut (x, y, w, h)</div><div class="meta-value">{esc(zone_text)}</div></div>'
        "</div>"
    )


# ---------- XAI ----------

def xai_hero(result: dict) -> None:
    score = float(result["score"])
    threshold = float(result["threshold"])
    status = result["status"]
    is_bad = status != "OK"
    tone = "bad" if is_bad else "ok"

    if status == "DEFAUT":
        decision = (
            f"Le score d'anomalie brut est de {score:.6f}, supérieur ou égal au seuil de {threshold:.2f} : "
            "le produit est classé NON CONFORME."
        )
    elif status == "OK":
        decision = (
            f"Le score d'anomalie brut est de {score:.6f}, inférieur au seuil de {threshold:.2f} : "
            "le produit est classé CONFORME."
        )
    else:
        decision = f"Score d'anomalie brut : {score:.6f} ; seuil appliqué : {threshold:.2f}."

    gap = score - threshold
    ratio_txt = f"{score / threshold:.2f}×" if threshold > 0 else "—"

    st.markdown(
        '<div class="xai-hero"><div class="xai-hero-top">'
        f'{status_badge(status)}'
        f'{chip("Catégorie", result.get("category", "—"))}'
        f'{chip("Date", format_datetime(result.get("timestamp", "")))}'
        "</div>"
        f'<h2 class="xai-hero-title">Analyse de {esc(result.get("filename", "produit"))}</h2>'
        f'<p class="xai-hero-text">{esc(decision)}</p>'
        '<div class="xai-metrics">'
        f'<div class="xai-metric"><div class="xai-metric-label">Score brut</div><div class="xai-metric-value {tone}">{score:.6f}</div></div>'
        f'<div class="xai-metric"><div class="xai-metric-label">Seuil appliqué</div><div class="xai-metric-value">{threshold:.2f}</div></div>'
        f'<div class="xai-metric"><div class="xai-metric-label">Écart au seuil</div><div class="xai-metric-value {tone}">{gap:+.3f}</div></div>'
        f'<div class="xai-metric"><div class="xai-metric-label">Ratio score / seuil</div><div class="xai-metric-value">{ratio_txt}</div></div>'
        "</div>"
        f"{score_gauge(score, threshold, status)}"
        "</div>",
        unsafe_allow_html=True,
    )


def image_panel_html(title: str, subtitle: str, uri: str) -> str:
    return (
        '<div class="image-panel">'
        f'<img src="{uri}" alt="{esc(title)}">'
        '<div class="image-panel-caption">'
        f'<span class="image-panel-title">{esc(title)}</span>'
        f'<span class="image-panel-sub" title="{esc(subtitle)}">{esc(subtitle)}</span>'
        "</div></div>"
    )


def comparison_slider_html(original_uri: str, heatmap_uri: str) -> str:
    return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  html, body {{ margin: 0; padding: 0; background: transparent; font-family: 'Inter', -apple-system, 'Segoe UI', sans-serif; }}
  .stage {{ width: 100%; max-width: 480px; margin: 0 auto; }}
  .wrap {{
    position: relative; height: 400px; border-radius: 14px; overflow: hidden;
    background: #F8FAFC; border: 1px solid #E9EDF3; user-select: none; touch-action: none; cursor: ew-resize;
  }}
  .wrap img {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: contain; pointer-events: none; }}
  .overlay {{ clip-path: inset(0 calc(100% - var(--p)) 0 0); }}
  .divider {{ position: absolute; top: 0; bottom: 0; left: var(--p); width: 2px; background: #FFFFFF; box-shadow: 0 0 0 1px rgba(32,41,56,0.16); pointer-events: none; }}
  .handle {{
    position: absolute; top: 50%; left: var(--p); transform: translate(-50%, -50%);
    width: 34px; height: 34px; border-radius: 50%; background: #FFFFFF; border: 1px solid #E9EDF3;
    box-shadow: 0 4px 14px rgba(32,41,56,0.16); display: flex; align-items: center; justify-content: center;
    color: #4169E1; font-size: 15px; font-weight: 600; pointer-events: none;
  }}
  .tag {{
    position: absolute; top: 12px; padding: 4px 10px; border-radius: 999px; background: rgba(255,255,255,0.94);
    border: 1px solid #E9EDF3; font-size: 11px; font-weight: 600; color: #202938;
  }}
  .tag.left {{ left: 12px; }}
  .tag.right {{ right: 12px; }}
  .slider {{ display: flex; align-items: center; gap: 12px; margin-top: 12px; font-size: 11px; color: #8490A3; }}
  input[type=range] {{ flex: 1; accent-color: #4169E1; height: 4px; }}
  .lbl {{ min-width: 52px; font-weight: 600; color: #5C677A; }}
</style>
</head>
<body>
  <div class="stage">
    <div class="wrap" id="wrap" style="--p: 50%">
      <img src="{original_uri}" alt="Image originale">
      <img src="{heatmap_uri}" alt="Heatmap" class="overlay">
      <div class="tag left">Original</div>
      <div class="tag right">Heatmap</div>
      <div class="divider"></div>
      <div class="handle">⇆</div>
    </div>
    <div class="slider">
      <span class="lbl">Original</span>
      <input id="slider" type="range" min="0" max="100" value="50" aria-label="Comparer image originale et heatmap">
      <span class="lbl" style="text-align:right">Heatmap</span>
    </div>
  </div>
  <script>
    const wrap = document.getElementById('wrap');
    const slider = document.getElementById('slider');
    function setSplit(value) {{ wrap.style.setProperty('--p', value + '%'); }}
    slider.addEventListener('input', function (event) {{ setSplit(event.target.value); }});
    let dragging = false;
    function move(event) {{
      const rect = wrap.getBoundingClientRect();
      const pct = Math.max(0, Math.min(100, ((event.clientX - rect.left) / rect.width) * 100));
      slider.value = pct;
      setSplit(pct);
    }}
    wrap.addEventListener('pointerdown', function (event) {{
      dragging = true;
      wrap.setPointerCapture(event.pointerId);
      move(event);
    }});
    wrap.addEventListener('pointermove', function (event) {{ if (dragging) move(event); }});
    wrap.addEventListener('pointerup', function () {{ dragging = false; }});
    wrap.addEventListener('pointercancel', function () {{ dragging = false; }});
  </script>
</body>
</html>"""


def region_panel(result: dict) -> None:
    bbox = result.get("defect_bbox")
    if bbox and len(bbox) == 4:
        original = result["original_rgb"]
        img_h, img_w = original.shape[:2]
        x, y, w, h = [int(v) for v in bbox]
        x = max(0, min(x, img_w - 1))
        y = max(0, min(y, img_h - 1))
        w = max(1, min(w, img_w - x))
        h = max(1, min(h, img_h - y))

        pad = int(max(w, h) * 0.35)
        x0, y0 = max(0, x - pad), max(0, y - pad)
        x1, y1 = min(img_w, x + w + pad), min(img_h, y + h + pad)
        crop = original[y0:y1, x0:x1].copy()
        thickness = max(2, int(min(crop.shape[:2]) / 110))
        cv2.rectangle(crop, (x - x0, y - y0), (x - x0 + w, y - y0 + h), (224, 82, 52), thickness)
        crop_uri = rgb_to_data_uri(crop, ".jpeg", 88)

        area_pct = (w * h) / float(img_w * img_h) * 100
        cx, cy = x + w / 2.0, y + h / 2.0
        horiz = "à gauche" if cx < img_w / 3 else ("à droite" if cx > 2 * img_w / 3 else "au centre horizontal")
        vert = "en haut" if cy < img_h / 3 else ("en bas" if cy > 2 * img_h / 3 else "au centre vertical")
        position = f"{vert}, {horiz}"
        position = position[0].upper() + position[1:]

        body = (
            '<div class="region-layout">'
            f'<img class="region-thumb" src="{crop_uri}" alt="Zoom sur la région anormale">'
            '<div class="region-stats">'
            f'<div class="meta-box"><div class="meta-label">Coordonnées (x, y, w, h)</div><div class="meta-value">({x}, {y}, {w}, {h})</div></div>'
            f'<div class="meta-box"><div class="meta-label">Surface de l\'image</div><div class="meta-value">{area_pct:.1f} %</div></div>'
            f'<div class="meta-box"><div class="meta-label">Position</div><div class="meta-value">{esc(position)}</div></div>'
            f'<div class="meta-box"><div class="meta-label">Taille de la zone</div><div class="meta-value">{w} × {h} px</div></div>'
            "</div></div>"
        )
        st.markdown(
            panel(
                "Région anormale localisée",
                "Plus grande région au-dessus du 97e percentile de la carte d'anomalie, encadrée en rouge sur l'image originale.",
                body,
            ),
            unsafe_allow_html=True,
        )
        return

    if result.get("status") == "OK":
        message = (
            "Le produit est classé CONFORME : le modèle n'identifie aucune région défectueuse. "
            "La boîte englobante n'est calculée que lorsque le statut est NON CONFORME."
        )
    else:
        message = "Aucune boîte englobante n'a été retournée par le modèle pour cette image."
    st.markdown(
        panel(
            "Région anormale",
            "Localisation de la zone la plus anormale détectée par le modèle.",
            f'<div class="region-empty">{esc(message)}</div>',
        ),
        unsafe_allow_html=True,
    )


def guide_panel(result: dict) -> None:
    score = float(result["score"])
    threshold = float(result["threshold"])
    category = result.get("category", "—")
    has_bbox = bool(result.get("defect_bbox"))

    if has_bbox:
        zone_text = (
            "La boîte englobante encadre la plus grande région située au-dessus du 97e percentile "
            "de la carte d'anomalie normalisée, ramenée dans le repère de l'image."
        )
    else:
        zone_text = (
            "Aucune zone n'est encadrée pour ce résultat : le calcul de la boîte englobante est "
            "réservé au statut NON CONFORME."
        )

    steps = [
        (
            "Un score brut, pas une probabilité",
            f"PatchCore compare l'image à la mémoire de référence de la catégorie « {category} ». "
            f"Le score brut obtenu est {score:.6f} : plus il est élevé, plus l'image s'écarte de la normale.",
        ),
        (
            "La règle de décision",
            f"Le seuil appliqué est {threshold:.2f}. Si le score est supérieur ou égal au seuil, le produit est "
            "NON CONFORME ; sinon, il est CONFORME.",
        ),
        (
            "Lire la heatmap et la zone",
            "La heatmap superpose la carte d'anomalie en échelle JET : les zones rouges correspondent aux "
            f"valeurs d'anomalie les plus élevées. {zone_text}",
        ),
    ]
    steps_html = "".join(
        f'<div class="guide-step"><div class="guide-num">{idx}</div>'
        f'<div><div class="guide-title">{esc(title)}</div><div class="guide-text">{esc(text)}</div></div></div>'
        for idx, (title, text) in enumerate(steps, start=1)
    )
    st.markdown(
        panel(
            "Comment lire cette analyse ?",
            "Explication basée sur les valeurs réellement calculées pour ce produit.",
            f'<div class="guide-steps">{steps_html}</div>',
        ),
        unsafe_allow_html=True,
    )


# ---------- Calibration ----------

def calibration_result_html(calib: dict) -> str:
    stats = [
        ("Images analysées", str(calib["count"])),
        ("Score minimum", f'{calib["min"]:.3f}'),
        ("Score moyen", f'{calib["mean"]:.3f}'),
        ("Pire score good", f'{calib["max"]:.3f}'),
    ]
    stats_html = "".join(
        f'<div class="calib-stat"><div class="calib-stat-label">{esc(label)}</div>'
        f'<div class="calib-stat-value">{esc(value)}</div></div>'
        for label, value in stats
    )
    return (
        f'<div class="calib-stats">{stats_html}</div>'
        '<div class="calib-suggested">'
        '<div class="calib-suggested-label">Seuil suggéré</div>'
        f'<div class="calib-suggested-value">{calib["suggested"]:.3f}</div>'
        f'<div class="calib-suggested-note">Pire score good ({calib["max"]:.3f}) + marge fixe de '
        f'{int(calib["margin_pct"])} % → {calib["suggested"]:.3f}. Appliquez-le ou reportez-le dans le seuil de décision.</div>'
        "</div>"
    )


def calibration_rows_html(rows: list) -> str:
    ordered = sorted(rows, key=lambda row: -float(row["score"]))
    items = "".join(
        f'<div class="calib-row"><span>{esc(row["name"])}</span>'
        f'<span class="calib-row-score">{float(row["score"]):.3f}</span></div>'
        for row in ordered
    )
    return f'<div class="calib-rows">{items}</div>'


def calibration_info_html(margin_pct: int) -> str:
    items = [
        (
            "Un score brut, pas une probabilité",
            "Le score PatchCore n'est pas borné entre 0 et 1 et dépend de la catégorie et du checkpoint. "
            "C'est pourquoi le seuil de décision se règle séparément pour chaque catégorie.",
        ),
        (
            "Des images de référence variées",
            "Fournissez des images « good » représentatives (angles, reflets et éclairages différents). "
            "Plus elles sont variées, plus le pire score observé est fiable.",
        ),
        (
            f"Une marge fixe de {margin_pct} %",
            f"Le seuil suggéré est placé à {margin_pct} % au-dessus du pire score « good » observé, "
            "afin d'absorber la variabilité normale des produits conformes.",
        ),
        (
            "Appliquer le seuil",
            "Le bouton « Appliquer ce seuil » met à jour le seuil de décision de la catégorie active. "
            "La règle de décision reste inchangée : NON CONFORME si le score est supérieur ou égal au seuil.",
        ),
        (
            "Checkpoints",
            "Le checkpoint automatique est mis en cache dans le dossier temporaire système. "
            "Un checkpoint uploadé manuellement reste prioritaire pour la session en cours.",
        ),
    ]
    body = "".join(
        f'<div class="info-item"><span class="info-bullet"></span>'
        f'<div><div class="info-title">{esc(title)}</div><div class="info-text">{esc(text)}</div></div></div>'
        for title, text in items
    )
    return panel("Informations sur la calibration", "Bonnes pratiques pour un seuil fiable.", f'<div class="info-list">{body}</div>')
