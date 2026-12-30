"""Configuration centrale de la plateforme Industrial Vision AI."""
import os
import tempfile

# Checkpoints chargés automatiquement au démarrage des pages d'analyse / réglages.
# Format : {nom_categorie: URL de telechargement direct}
CKPT_URLS = {
    "cable": "1xqSKlTAGl5DscPSt47M4hBMyUOwn7Fq3",
    "bouteille": "1lejiSBVlJ1jz-8ivXGvEElDc1EmEeKsh",
}

# Seuil de décision PAR DEFAUT par catégorie (modifiable dans Calibration & Settings)
DEFAULT_THRESHOLDS = {
    "cable": 42.00,
    "bouteille": 30.00,
}

CKPT_CACHE_DIR = os.path.join(tempfile.gettempdir(), "patchcore_ckpts")
os.makedirs(CKPT_CACHE_DIR, exist_ok=True)

# Historique réel des inspections (métadonnées uniquement, aucune image stockée)
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(PROJECT_ROOT, "data")
HISTORY_PATH = os.path.join(DATA_DIR, "inspection_history.json")
HISTORY_LIMIT = 500

# Marge fixe appliquée au pire score "good" lors de la calibration
CALIBRATION_MARGIN_PCT = 4
