import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import visuel_filmakers as V  # noqa: E402

LOGO = "assets/logos/otea-filmakers-blanc.png"      # un fichier présent partout : medias/ n'est pas dans le dépôt
PELLICULE = dict(type="pellicule", slug="x", photo=LOGO, texte="On garde", voisines=[LOGO, LOGO], cercle=[.5, .4, .2, .2])
COUVERTURE = dict(type="couverture", slug="x", photo=LOGO, texte="Encore")


def test_specs_valides():
    assert V.valider(PELLICULE) == [] and V.valider(COUVERTURE) == []


def test_refus():
    assert V.valider({**PELLICULE, "photo": ""})                    # jamais de carte de texte sans photo
    assert V.valider({**COUVERTURE, "texte": "deux mots"})
    assert V.valider({**PELLICULE, "texte": "[à compléter]"})
    assert V.valider({**PELLICULE, "format": "carre"})
    assert V.valider({**PELLICULE, "type": "carte"})


def test_specs_du_depot_sans_erreur_de_texte():
    for f in (ROOT / "visuels/otea-filmakers").glob("*.json"):
        errs = [e for e in V.valider(json.loads(f.read_text(encoding="utf-8"))) if not e.startswith("photo introuvable")]
        assert errs == [], f.name
