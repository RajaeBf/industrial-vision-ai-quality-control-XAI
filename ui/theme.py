"""Thème visuel « White Creative Interface » (CSS global Streamlit)."""
import streamlit as st

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

:root {
    --iv-bg: #FAFBFD;
    --iv-surface: #FFFFFF;
    --iv-primary: #4169E1;
    --iv-primary-dark: #3558C8;
    --iv-primary-soft: #EEF3FF;
    --iv-text: #202938;
    --iv-muted: #8490A3;
    --iv-border: #E9EDF3;
    --iv-success: #16A36A;
    --iv-success-soft: #EAF7F1;
    --iv-danger: #E05252;
    --iv-danger-soft: #FCEEEE;
    --iv-warning: #E9A23B;
    --iv-warning-soft: #FDF5E8;
    --iv-shadow: 0 1px 2px rgba(32, 41, 56, 0.04), 0 8px 24px rgba(32, 41, 56, 0.035);
    --iv-radius: 18px;
}

/* ---------- Base ---------- */
html, body, .stApp {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}
.stApp {
    background: var(--iv-bg);
    color: var(--iv-text);
}
[data-testid="stHeader"] {
    background: transparent;
}
[data-testid="stToolbar"] {
    display: none !important;
}
[data-testid="stDecoration"] {
    display: none;
}
#MainMenu, footer {
    visibility: hidden;
}
[data-testid="stSidebarHeader"] {
    height: 2.6rem;
    min-height: 2.6rem;
    padding-top: 0.35rem;
}
.block-container {
    padding-top: 2.2rem;
    padding-bottom: 4rem;
    max-width: 1220px;
}
.stMarkdown {
    color: var(--iv-text);
}
.stMarkdown p {
    margin-bottom: 0.55rem;
}
h1, h2, h3, h4 {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
    letter-spacing: -0.02em;
}

/* ---------- Sidebar ---------- */
[data-testid="stSidebar"] {
    background: #FFFFFF;
    border-right: 1px solid var(--iv-border);
}
[data-testid="stSidebar"] > div:first-child {
    background: #FFFFFF;
}
[data-testid="stSidebarContent"] {
    background: #FFFFFF;
}
[data-testid="stSidebarUserContent"] {
    padding: 1.35rem 1rem 1.3rem 1rem;
}
[data-testid="stSidebar"] [data-testid="stVerticalBlock"] {
    gap: 0.22rem;
}
[data-testid="stSidebar"] .stButton button {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    color: #5C677A !important;
    justify-content: flex-start !important;
    text-align: left;
    padding: 0.62rem 0.78rem !important;
    min-height: 2.55rem;
    border-radius: 12px !important;
    font-weight: 500;
    font-size: 0.9rem;
    gap: 0.55rem;
    transition: background 0.16s ease, color 0.16s ease;
    width: 100%;
}
[data-testid="stSidebar"] .stButton button > div,
[data-testid="stSidebar"] .stButton button > div > span {
    justify-content: flex-start !important;
    width: 100%;
}
[data-testid="stSidebar"] .stButton button:hover {
    background: #F4F6FB !important;
    color: var(--iv-text) !important;
    transform: none;
}
[data-testid="stSidebar"] .stButton button[kind="primary"],
[data-testid="stSidebar"] .stButton button[data-testid="stBaseButton-primary"] {
    background: var(--iv-primary-soft) !important;
    color: var(--iv-primary) !important;
    font-weight: 600;
}
[data-testid="stSidebar"] .stButton button p {
    font-weight: inherit;
    white-space: nowrap;
}
[data-testid="stSidebar"] .st-key-sidebar_configure button {
    color: var(--iv-primary) !important;
    font-weight: 600;
    font-size: 0.84rem;
    min-height: 2.2rem;
    padding: 0.45rem 0.78rem !important;
}
[data-testid="stSidebarCollapseButton"] button,
[data-testid="stExpandSidebarButton"] button {
    border-radius: 10px !important;
    color: var(--iv-muted) !important;
}
.brand {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    padding: 0.35rem 0.35rem 1.35rem 0.35rem;
}
.brand-logo {
    width: 42px;
    height: 42px;
    flex: 0 0 42px;
    border-radius: 13px;
    overflow: hidden;
    box-shadow: 0 6px 14px rgba(65, 105, 225, 0.22);
}
.brand-logo svg {
    width: 100%;
    height: 100%;
    display: block;
}
.brand-name {
    font-size: 0.94rem;
    font-weight: 700;
    letter-spacing: -0.015em;
    color: var(--iv-text);
    line-height: 1.2;
}
.brand-sub {
    font-size: 0.67rem;
    color: var(--iv-muted);
    font-weight: 600;
    letter-spacing: 0.11em;
    text-transform: uppercase;
    margin-top: 0.22rem;
}
.sidebar-divider {
    height: 1px;
    background: var(--iv-border);
    margin: 1.15rem 0 1rem 0;
}
.sidebar-status {
    background: #FAFBFD;
    border: 1px solid var(--iv-border);
    border-radius: 14px;
    padding: 0.85rem 0.9rem;
    margin: 0.15rem 0 0.45rem 0;
}
.status-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.5rem;
    font-size: 0.82rem;
    font-weight: 600;
    color: var(--iv-text);
}
.status-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    display: inline-block;
    margin-right: 0.4rem;
}
.status-dot.ok {
    background: var(--iv-success);
    box-shadow: 0 0 0 3px rgba(22, 163, 106, 0.12);
}
.status-dot.off {
    background: var(--iv-warning);
    box-shadow: 0 0 0 3px rgba(233, 162, 59, 0.14);
}
.status-meta {
    margin-top: 0.6rem;
    padding-top: 0.6rem;
    border-top: 1px solid var(--iv-border);
    display: flex;
    flex-direction: column;
    gap: 0.35rem;
}
.status-meta-row {
    display: flex;
    justify-content: space-between;
    gap: 0.5rem;
    font-size: 0.77rem;
    color: var(--iv-muted);
}
.status-meta-row strong {
    color: var(--iv-text);
    font-weight: 600;
}
.sidebar-footer {
    text-align: center;
    font-size: 0.7rem;
    color: #A6B0BF;
    letter-spacing: 0.02em;
    margin-top: 0.35rem;
}

/* ---------- Page headers ---------- */
.page-header {
    margin: 0 0 1.55rem 0;
}
.page-eyebrow {
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.13em;
    text-transform: uppercase;
    color: var(--iv-primary);
    margin-bottom: 0.45rem;
}
.page-title {
    font-size: clamp(1.8rem, 2.35vw, 2.3rem);
    font-weight: 700;
    letter-spacing: -0.035em;
    color: var(--iv-text);
    line-height: 1.14;
    margin: 0;
}
.page-subtitle {
    color: var(--iv-muted);
    font-size: 0.96rem;
    line-height: 1.6;
    margin-top: 0.55rem;
    max-width: 740px;
}

/* ---------- Streamlit buttons ---------- */
.stButton button,
button[data-testid="stBaseButton-primary"],
button[data-testid="stBaseButton-secondary"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
    border-radius: 12px;
    font-weight: 600;
    font-size: 0.88rem;
    min-height: 2.55rem;
    padding: 0.55rem 1.1rem;
    transition: background 0.16s ease, border-color 0.16s ease, box-shadow 0.16s ease, transform 0.16s ease;
}
.stButton button[kind="primary"],
.stButton button[data-testid="stBaseButton-primary"] {
    background: var(--iv-primary);
    border: 1px solid var(--iv-primary);
    color: #FFFFFF;
    box-shadow: 0 6px 16px rgba(65, 105, 225, 0.2);
}
.stButton button[kind="primary"]:hover,
.stButton button[data-testid="stBaseButton-primary"]:hover {
    background: var(--iv-primary-dark);
    border-color: var(--iv-primary-dark);
    color: #FFFFFF;
    transform: translateY(-1px);
    box-shadow: 0 8px 20px rgba(65, 105, 225, 0.25);
}
.stButton button[kind="secondary"],
.stButton button[data-testid="stBaseButton-secondary"] {
    background: #FFFFFF;
    border: 1px solid var(--iv-border);
    color: var(--iv-text);
    box-shadow: 0 1px 2px rgba(32, 41, 56, 0.03);
}
.stButton button[kind="secondary"]:hover,
.stButton button[data-testid="stBaseButton-secondary"]:hover {
    border-color: #D6DEEB;
    background: #FAFBFD;
    color: var(--iv-text);
}
.stButton button:focus-visible {
    outline: none;
    box-shadow: 0 0 0 3px rgba(65, 105, 225, 0.22) !important;
}
.stButton button:disabled {
    opacity: 0.5;
    box-shadow: none !important;
    transform: none !important;
    cursor: not-allowed;
}
.st-key-dash_new_inspection button p,
.st-key-dash_empty_start button p,
.st-key-xai_empty_start button p,
.st-key-inspection_open_settings button p {
    white-space: nowrap;
}
.st-key-card_last_inspections {
    margin-top: 0.55rem;
}
.st-key-card_xai_compare {
    margin-top: 0.55rem;
    margin-bottom: 0.55rem;
}
.st-key-card_settings_checkpoint [data-testid="stSelectbox"] {
    margin-top: 0.3rem;
}
.st-key-card_settings_threshold [data-testid="stNumberInput"] input {
    font-weight: 600;
}

/* ---------- Cards / containers ---------- */
[class*="st-key-card_"],
[class*="st-key-result_card_"] {
    background: #FFFFFF;
    border: 1px solid var(--iv-border);
    border-radius: var(--iv-radius);
    padding: 1.4rem 1.5rem;
    box-shadow: var(--iv-shadow);
    animation: ivFadeUp 0.22s ease both;
}
[class*="st-key-result_card_"] {
    padding: 1.2rem 1.25rem 1rem 1.25rem;
    margin-bottom: 0.25rem;
}
[class*="st-key-card_"] [data-testid="stVerticalBlock"],
[class*="st-key-result_card_"] [data-testid="stVerticalBlock"] {
    gap: 0.55rem;
}

/* ---------- Panels (HTML) ---------- */
.panel {
    background: #FFFFFF;
    border: 1px solid var(--iv-border);
    border-radius: var(--iv-radius);
    padding: 1.4rem 1.5rem;
    box-shadow: var(--iv-shadow);
    animation: ivFadeUp 0.22s ease both;
    height: 100%;
}
.panel-head {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 1rem;
    margin-bottom: 1.05rem;
}
.panel-title {
    font-size: 1rem;
    font-weight: 600;
    color: var(--iv-text);
    letter-spacing: -0.01em;
    margin: 0;
}
.panel-subtitle {
    font-size: 0.82rem;
    color: var(--iv-muted);
    margin-top: 0.25rem;
    line-height: 1.45;
}
.panel-section-title {
    font-size: 1rem;
    font-weight: 600;
    color: var(--iv-text);
    letter-spacing: -0.01em;
    margin: 0 0 0.25rem 0;
}

/* ---------- KPI ---------- */
.kpi-grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 1rem;
    margin: 0 0 1.35rem 0;
}
.kpi-card {
    background: #FFFFFF;
    border: 1px solid var(--iv-border);
    border-radius: var(--iv-radius);
    padding: 1.2rem 1.25rem;
    box-shadow: var(--iv-shadow);
    transition: border-color 0.18s ease, box-shadow 0.18s ease, transform 0.18s ease;
    animation: ivFadeUp 0.24s ease both;
}
.kpi-card:nth-child(2) { animation-delay: 0.03s; }
.kpi-card:nth-child(3) { animation-delay: 0.06s; }
.kpi-card:nth-child(4) { animation-delay: 0.09s; }
.kpi-card:hover {
    border-color: #DCE4F2;
    transform: translateY(-1px);
    box-shadow: 0 6px 18px rgba(32, 41, 56, 0.06);
}
.kpi-top {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 0.75rem;
}
.kpi-label {
    font-size: 0.82rem;
    font-weight: 500;
    color: var(--iv-muted);
    line-height: 1.35;
}
.kpi-icon {
    width: 38px;
    height: 38px;
    flex: 0 0 38px;
    border-radius: 12px;
    display: grid;
    place-items: center;
}
.kpi-icon svg {
    width: 19px;
    height: 19px;
}
.kpi-icon.tone-blue { background: var(--iv-primary-soft); color: var(--iv-primary); }
.kpi-icon.tone-green { background: var(--iv-success-soft); color: var(--iv-success); }
.kpi-icon.tone-red { background: var(--iv-danger-soft); color: var(--iv-danger); }
.kpi-icon.tone-neutral { background: #F2F5F9; color: #5C677A; }
.kpi-value {
    font-size: 1.95rem;
    font-weight: 700;
    letter-spacing: -0.035em;
    color: var(--iv-text);
    line-height: 1.15;
    margin-top: 0.65rem;
    font-variant-numeric: tabular-nums;
}
.kpi-hint {
    font-size: 0.76rem;
    color: var(--iv-muted);
    margin-top: 0.3rem;
}

/* ---------- Badges / chips / callouts ---------- */
.badge {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    padding: 0.28rem 0.62rem;
    border-radius: 999px;
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 0.045em;
    white-space: nowrap;
    line-height: 1.2;
}
.badge-dot {
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: currentColor;
}
.badge-ok {
    background: var(--iv-success-soft);
    color: #138A59;
    border: 1px solid #CDEBDD;
}
.badge-bad {
    background: var(--iv-danger-soft);
    color: #C63F3F;
    border: 1px solid #F7D4D4;
}
.chip {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
    padding: 0.3rem 0.65rem;
    border-radius: 9px;
    background: #F5F7FB;
    border: 1px solid var(--iv-border);
    color: #5C677A;
    font-size: 0.78rem;
    font-weight: 500;
    line-height: 1.3;
}
.chip strong {
    color: var(--iv-text);
    font-weight: 600;
}
.context-bar {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.5rem;
    margin: -0.35rem 0 1.3rem 0;
}
.context-label {
    color: var(--iv-muted);
    font-size: 0.78rem;
    margin-right: 0.1rem;
}
.callout {
    display: flex;
    gap: 0.75rem;
    align-items: flex-start;
    padding: 0.85rem 0.95rem;
    border-radius: 14px;
    border: 1px solid transparent;
    margin: 0.25rem 0 0.9rem 0;
}
.callout-icon {
    flex: 0 0 20px;
    width: 20px;
    height: 20px;
    margin-top: 1px;
}
.callout-icon svg {
    width: 20px;
    height: 20px;
    display: block;
}
.callout-title {
    font-weight: 600;
    font-size: 0.88rem;
    line-height: 1.35;
}
.callout-body {
    font-size: 0.82rem;
    line-height: 1.5;
    margin-top: 0.15rem;
    opacity: 0.92;
    word-break: break-word;
}
.callout-success {
    background: var(--iv-success-soft);
    border-color: #CDEBDD;
    color: #138A59;
}
.callout-danger {
    background: var(--iv-danger-soft);
    border-color: #F7D4D4;
    color: #C63F3F;
}
.callout-warning {
    background: var(--iv-warning-soft);
    border-color: #F5DFC0;
    color: #A9751F;
}
.callout-info {
    background: var(--iv-primary-soft);
    border-color: #D9E3FF;
    color: #3558C8;
}

/* ---------- Empty state ---------- */
.empty-state {
    text-align: center;
    padding: 1.9rem 1.2rem;
    color: var(--iv-muted);
}
.empty-icon {
    width: 50px;
    height: 50px;
    margin: 0 auto 0.85rem auto;
    border-radius: 15px;
    background: var(--iv-primary-soft);
    color: var(--iv-primary);
    display: grid;
    place-items: center;
}
.empty-icon svg {
    width: 24px;
    height: 24px;
}
.empty-title {
    color: var(--iv-text);
    font-weight: 600;
    font-size: 0.98rem;
}
.empty-text {
    color: var(--iv-muted);
    font-size: 0.84rem;
    max-width: 440px;
    margin: 0.35rem auto 0 auto;
    line-height: 1.55;
}

/* ---------- Dashboard: donut & categories ---------- */
.dist-layout {
    display: flex;
    align-items: center;
    gap: 1.6rem;
}
.donut-wrap {
    position: relative;
    width: 152px;
    height: 152px;
    flex: 0 0 152px;
}
.donut-wrap svg {
    width: 100%;
    height: 100%;
    display: block;
}
.donut-value {
    font-size: 27px;
    font-weight: 700;
    fill: var(--iv-text);
    font-family: 'Inter', -apple-system, 'Segoe UI', sans-serif;
}
.donut-label {
    font-size: 10px;
    font-weight: 500;
    fill: var(--iv-muted);
    font-family: 'Inter', -apple-system, 'Segoe UI', sans-serif;
}
.legend {
    flex: 1;
    min-width: 0;
}
.legend-item {
    display: flex;
    align-items: center;
    gap: 0.55rem;
    padding: 0.38rem 0;
    font-size: 0.85rem;
}
.legend-dot {
    width: 9px;
    height: 9px;
    border-radius: 50%;
    flex: 0 0 9px;
}
.legend-name {
    color: #5C677A;
}
.legend-value {
    margin-left: auto;
    font-weight: 600;
    color: var(--iv-text);
    font-variant-numeric: tabular-nums;
}
.legend-pct {
    min-width: 46px;
    text-align: right;
    font-size: 0.78rem;
    color: var(--iv-muted);
    font-variant-numeric: tabular-nums;
}
.cat-row {
    margin: 0.95rem 0;
}
.cat-row:last-child {
    margin-bottom: 0.2rem;
}
.cat-top {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    gap: 1rem;
    margin-bottom: 0.38rem;
}
.cat-name {
    font-size: 0.86rem;
    font-weight: 600;
    color: var(--iv-text);
    text-transform: capitalize;
}
.cat-counts {
    font-size: 0.77rem;
    color: var(--iv-muted);
    font-variant-numeric: tabular-nums;
}
.cat-bar {
    height: 8px;
    border-radius: 999px;
    background: #EEF2F7;
    overflow: hidden;
    display: flex;
}
.cat-bar-ok {
    background: var(--iv-success);
    height: 100%;
}
.cat-bar-bad {
    background: var(--iv-danger);
    height: 100%;
}

/* ---------- Dashboard: table ---------- */
.table-scroll {
    overflow-x: auto;
}
.data-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 0.85rem;
}
.data-table th {
    text-align: left;
    color: var(--iv-muted);
    font-weight: 600;
    font-size: 0.69rem;
    text-transform: uppercase;
    letter-spacing: 0.07em;
    padding: 0 0.7rem 0.65rem 0.7rem;
    border-bottom: 1px solid var(--iv-border);
    white-space: nowrap;
}
.data-table td {
    padding: 0.78rem 0.7rem;
    border-bottom: 1px solid #F1F4F8;
    color: var(--iv-text);
    vertical-align: middle;
}
.data-table tr:last-child td {
    border-bottom: none;
}
.data-table tbody tr:hover {
    background: #FAFBFD;
}
.cell-muted { color: var(--iv-muted); }
.cell-strong { font-weight: 600; }
.cell-file { font-weight: 500; max-width: 260px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.mono {
    font-family: 'SFMono-Regular', Consolas, 'Liberation Mono', monospace;
    font-size: 0.8rem;
    font-variant-numeric: tabular-nums;
}

/* ---------- Inspection: preview & results ---------- */
.preview-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(170px, 1fr));
    gap: 0.85rem;
    margin: 0.85rem 0 0.2rem 0;
}
.preview-card {
    background: #FFFFFF;
    border: 1px solid var(--iv-border);
    border-radius: 14px;
    overflow: hidden;
    box-shadow: 0 1px 2px rgba(32, 41, 56, 0.03);
    animation: ivFadeUp 0.2s ease both;
}
.preview-card img {
    width: 100%;
    height: 128px;
    object-fit: cover;
    display: block;
    background: #F4F6FA;
}
.preview-meta {
    padding: 0.6rem 0.75rem;
    display: flex;
    flex-direction: column;
    gap: 0.15rem;
}
.preview-name {
    font-size: 0.79rem;
    font-weight: 600;
    color: var(--iv-text);
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}
.preview-dims {
    font-size: 0.72rem;
    color: var(--iv-muted);
}
.summary-grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 0.85rem;
    margin: 0.85rem 0 1rem 0;
}
.summary-card {
    background: #FFFFFF;
    border: 1px solid var(--iv-border);
    border-radius: 14px;
    padding: 0.85rem 1rem;
    box-shadow: 0 1px 2px rgba(32, 41, 56, 0.03);
}
.summary-label {
    font-size: 0.74rem;
    color: var(--iv-muted);
    font-weight: 500;
}
.summary-value {
    font-size: 1.35rem;
    font-weight: 700;
    color: var(--iv-text);
    letter-spacing: -0.025em;
    margin-top: 0.2rem;
    font-variant-numeric: tabular-nums;
}
.summary-value.ok { color: var(--iv-success); }
.summary-value.bad { color: var(--iv-danger); }
.result-status-row {
    display: flex;
    align-items: center;
    gap: 0.55rem;
    flex-wrap: wrap;
    margin-bottom: 0.75rem;
}
.result-filename {
    font-size: 0.79rem;
    color: var(--iv-muted);
    word-break: break-word;
}
.score-caption {
    font-size: 0.7rem;
    color: var(--iv-muted);
    text-transform: uppercase;
    letter-spacing: 0.08em;
    font-weight: 700;
}
.score-value {
    font-size: 1.8rem;
    font-weight: 700;
    letter-spacing: -0.035em;
    color: var(--iv-text);
    line-height: 1.2;
    font-variant-numeric: tabular-nums;
}
.score-meta {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 0.55rem;
    margin-top: 0.8rem;
}
.meta-box {
    background: #FAFBFD;
    border: 1px solid var(--iv-border);
    border-radius: 10px;
    padding: 0.52rem 0.68rem;
}
.meta-label {
    font-size: 0.66rem;
    text-transform: uppercase;
    letter-spacing: 0.07em;
    color: var(--iv-muted);
    font-weight: 700;
}
.meta-value {
    font-size: 0.81rem;
    font-weight: 600;
    color: var(--iv-text);
    margin-top: 0.15rem;
    word-break: break-word;
}
.gauge {
    margin: 0.7rem 0 0.9rem 0;
}
.gauge-track {
    position: relative;
    height: 8px;
    border-radius: 999px;
    background: #EDF1F7;
    margin: 8px 0 6px 0;
}
.gauge-fill {
    height: 100%;
    border-radius: 999px;
    transition: width 0.4s ease;
}
.gauge-ok .gauge-fill { background: var(--iv-success); }
.gauge-bad .gauge-fill { background: var(--iv-danger); }
.gauge-marker {
    position: absolute;
    top: -5px;
    bottom: -5px;
    width: 2px;
    background: var(--iv-text);
    border-radius: 2px;
    opacity: 0.72;
    transform: translateX(-1px);
}
.gauge-labels {
    display: flex;
    justify-content: space-between;
    gap: 0.75rem;
    font-size: 0.7rem;
    color: var(--iv-muted);
    font-variant-numeric: tabular-nums;
}

/* ---------- XAI ---------- */
.xai-hero {
    background: #FFFFFF;
    border: 1px solid var(--iv-border);
    border-radius: 20px;
    padding: 1.55rem 1.65rem;
    box-shadow: var(--iv-shadow);
    margin-bottom: 1.35rem;
    animation: ivFadeUp 0.22s ease both;
}
.xai-hero-top {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.55rem;
    margin-bottom: 0.85rem;
}
.xai-hero-title {
    font-size: 1.32rem;
    font-weight: 700;
    letter-spacing: -0.025em;
    margin: 0 0 0.35rem 0;
    color: var(--iv-text);
}
.xai-hero-text {
    color: #5C677A;
    font-size: 0.92rem;
    line-height: 1.6;
    max-width: 830px;
    margin: 0;
}
.xai-metrics {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 0.75rem;
    margin-top: 1.2rem;
}
.xai-metric {
    background: #FAFBFD;
    border: 1px solid var(--iv-border);
    border-radius: 12px;
    padding: 0.72rem 0.8rem;
}
.xai-metric-label {
    font-size: 0.68rem;
    text-transform: uppercase;
    letter-spacing: 0.07em;
    color: var(--iv-muted);
    font-weight: 700;
}
.xai-metric-value {
    font-size: 1.12rem;
    font-weight: 700;
    margin-top: 0.2rem;
    color: var(--iv-text);
    font-variant-numeric: tabular-nums;
    letter-spacing: -0.015em;
}
.xai-metric-value.ok { color: var(--iv-success); }
.xai-metric-value.bad { color: var(--iv-danger); }
.xai-hero .gauge { margin: 1.05rem 0 0 0; }

.image-panel {
    background: #FFFFFF;
    border: 1px solid var(--iv-border);
    border-radius: var(--iv-radius);
    padding: 0.95rem;
    box-shadow: var(--iv-shadow);
    animation: ivFadeUp 0.22s ease both;
}
.image-panel img {
    width: 100%;
    height: 340px;
    object-fit: contain;
    display: block;
    border-radius: 12px;
    background: #F8FAFC;
    border: 1px solid var(--iv-border);
}
.image-panel-caption {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    gap: 0.75rem;
    margin-top: 0.65rem;
    padding: 0 0.15rem;
}
.image-panel-title {
    font-weight: 600;
    font-size: 0.88rem;
    color: var(--iv-text);
    white-space: nowrap;
}
.image-panel-sub {
    font-size: 0.74rem;
    color: var(--iv-muted);
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
}
.region-layout {
    display: flex;
    gap: 1rem;
    align-items: flex-start;
}
.region-thumb {
    width: 42%;
    flex: 0 0 42%;
    border-radius: 12px;
    border: 1px solid var(--iv-border);
    background: #F8FAFC;
    display: block;
}
.region-stats {
    flex: 1;
    min-width: 0;
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 0.55rem;
}
.region-empty {
    background: #FAFBFD;
    border: 1px dashed #D8DFEA;
    border-radius: 12px;
    padding: 1.05rem;
    color: var(--iv-muted);
    font-size: 0.85rem;
    line-height: 1.55;
}
.guide-steps {
    display: flex;
    flex-direction: column;
    gap: 0.85rem;
}
.guide-step {
    display: flex;
    gap: 0.75rem;
    align-items: flex-start;
}
.guide-num {
    flex: 0 0 26px;
    width: 26px;
    height: 26px;
    border-radius: 50%;
    background: var(--iv-primary-soft);
    color: var(--iv-primary);
    display: grid;
    place-items: center;
    font-size: 0.74rem;
    font-weight: 700;
}
.guide-title {
    font-size: 0.86rem;
    font-weight: 600;
    color: var(--iv-text);
}
.guide-text {
    font-size: 0.81rem;
    color: #5C677A;
    line-height: 1.55;
    margin-top: 0.15rem;
}

/* ---------- Calibration ---------- */
.calib-stats {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 0.75rem;
    margin: 0.85rem 0 0.95rem 0;
}
.calib-stat {
    background: #FAFBFD;
    border: 1px solid var(--iv-border);
    border-radius: 12px;
    padding: 0.75rem 0.85rem;
}
.calib-stat-label {
    font-size: 0.7rem;
    color: var(--iv-muted);
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}
.calib-stat-value {
    font-size: 1.05rem;
    font-weight: 700;
    color: var(--iv-text);
    margin-top: 0.2rem;
    font-variant-numeric: tabular-nums;
}
.calib-suggested {
    background: var(--iv-primary-soft);
    border: 1px solid #D9E3FF;
    border-radius: 14px;
    padding: 0.95rem 1.05rem;
    margin: 0.35rem 0 0.85rem 0;
}
.calib-suggested-label {
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #3558C8;
}
.calib-suggested-value {
    font-size: 1.65rem;
    font-weight: 700;
    letter-spacing: -0.03em;
    color: var(--iv-primary);
    font-variant-numeric: tabular-nums;
    line-height: 1.25;
}
.calib-suggested-note {
    font-size: 0.79rem;
    color: #5C677A;
    margin-top: 0.1rem;
    line-height: 1.45;
}
.calib-rows {
    display: flex;
    flex-direction: column;
    gap: 0.35rem;
}
.calib-row {
    display: flex;
    justify-content: space-between;
    gap: 1rem;
    padding: 0.45rem 0.65rem;
    border-radius: 8px;
    background: #FAFBFD;
    font-size: 0.81rem;
    color: var(--iv-text);
}
.calib-row-score {
    font-family: 'SFMono-Regular', Consolas, monospace;
    font-weight: 600;
    color: var(--iv-primary);
    white-space: nowrap;
}
.info-list {
    display: flex;
    flex-direction: column;
    gap: 0.75rem;
}
.info-item {
    display: flex;
    gap: 0.7rem;
    align-items: flex-start;
}
.info-bullet {
    flex: 0 0 7px;
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: var(--iv-primary);
    margin-top: 0.42rem;
}
.info-title {
    font-size: 0.85rem;
    font-weight: 600;
    color: var(--iv-text);
}
.info-text {
    font-size: 0.8rem;
    color: #5C677A;
    line-height: 1.55;
    margin-top: 0.1rem;
}

/* ---------- Streamlit widgets ---------- */
[data-testid="stWidgetLabel"] p {
    font-size: 0.85rem;
    font-weight: 600;
    color: var(--iv-text);
}
[data-testid="stCaptionContainer"] {
    color: var(--iv-muted);
    font-size: 0.8rem;
    line-height: 1.5;
}
[data-baseweb="input"],
[data-baseweb="select"] > div,
[data-testid="stNumberInput"] [data-baseweb="input"] {
    border-radius: 10px !important;
    border-color: var(--iv-border) !important;
    background: #FFFFFF !important;
}
[data-baseweb="input"]:focus-within,
[data-baseweb="select"] > div:focus-within {
    border-color: var(--iv-primary) !important;
    box-shadow: 0 0 0 3px rgba(65, 105, 225, 0.12) !important;
}
[data-testid="stFileUploaderDropzone"] {
    background: #FFFFFF;
    border: 1.5px dashed #CBD5E1;
    border-radius: 16px;
    padding: 1.45rem 1.2rem;
    transition: border-color 0.18s ease, background 0.18s ease;
}
[data-testid="stFileUploaderDropzone"]:hover {
    border-color: var(--iv-primary);
    background: #F8FAFF;
}
[data-testid="stFileUploaderDropzone"] button {
    border-radius: 10px !important;
    border: 1px solid #D9E3FF !important;
    background: var(--iv-primary-soft) !important;
    color: var(--iv-primary) !important;
    font-weight: 600 !important;
    box-shadow: none !important;
}
[data-testid="stFileUploaderDropzoneInstructions"] {
    color: var(--iv-muted) !important;
}
[data-testid="stFileUploaderDropzoneInstructions"] span {
    color: var(--iv-text) !important;
    font-weight: 500;
}
[data-testid="stFileUploaderFile"] {
    background: #FAFBFD;
    border: 1px solid var(--iv-border);
    border-radius: 10px;
    padding: 0.35rem 0.5rem;
    margin-top: 0.4rem;
}
[data-testid="stExpander"] {
    background: #FFFFFF;
    border: 1px solid var(--iv-border);
    border-radius: 14px;
    box-shadow: 0 1px 2px rgba(32, 41, 56, 0.03);
    margin: 0.45rem 0;
}
[data-testid="stExpander"] details {
    border: none !important;
}
[data-testid="stExpander"] summary {
    font-weight: 500;
    color: var(--iv-text);
    font-size: 0.85rem;
}
[data-testid="stImage"] img {
    border-radius: 12px;
    border: 1px solid var(--iv-border);
    background: #F8FAFC;
}
[data-testid="stImageCaption"] {
    color: var(--iv-muted);
    font-size: 0.77rem;
    text-align: left;
}
[data-testid="stProgress"] > div {
    background: #EDF1F7 !important;
    border-radius: 999px !important;
    height: 8px !important;
}
[data-testid="stProgress"] div[role="progressbar"] {
    background: #EDF1F7 !important;
    border-radius: 999px !important;
    height: 8px !important;
}
[data-testid="stProgress"] div[role="progressbar"] > div {
    background-color: var(--iv-primary) !important;
    border-radius: 999px !important;
}
[data-testid="stSpinner"] {
    color: var(--iv-muted);
}
[data-testid="stCode"] {
    border-radius: 12px;
}
[data-testid="stVerticalBlockBorderWrapper"] {
    border-color: var(--iv-border);
    border-radius: 14px;
}

/* ---------- Animations ---------- */
@keyframes ivFadeUp {
    from { opacity: 0; transform: translateY(5px); }
    to { opacity: 1; transform: none; }
}

/* ---------- Responsive ---------- */
@media (max-width: 1024px) {
    .kpi-grid, .summary-grid, .calib-stats, .xai-metrics {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }
}
@media (max-width: 720px) {
    .block-container {
        padding-left: 1.1rem;
        padding-right: 1.1rem;
        padding-top: 1.4rem;
    }
    .kpi-grid, .summary-grid, .calib-stats, .xai-metrics {
        grid-template-columns: 1fr;
    }
    .dist-layout {
        flex-direction: column;
        align-items: flex-start;
    }
    .region-layout {
        flex-direction: column;
    }
    .region-thumb {
        width: 100%;
        flex-basis: auto;
    }
    .image-panel img {
        height: 260px;
    }
}

@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
        animation: none !important;
        transition: none !important;
    }
}
"""


def inject_theme() -> None:
    """Injecte le CSS global dans l'application Streamlit."""
    st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)
