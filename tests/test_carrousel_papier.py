"""Le style « papier » d'OTEA Production (scripts/carrousel_papier.py), sans Chrome ni réseau."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import carrousel  # noqa: E402
import carrousel_papier as papier  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
THEMES = carrousel.load_themes()
MODELE = ROOT / "carrousels/otea-production/2027-01-06-erreurs-captation-seminaire.json"


@pytest.fixture
def spec():
    return json.loads(MODELE.read_text(encoding="utf-8"))


def test_le_modele_passe_et_le_style_vient_du_compte(spec):
    del spec["style"]
    assert carrousel.style_du_spec(spec, THEMES) == "papier"
    assert papier.valider(spec, THEMES) == []


def test_meme_spec_meme_image(spec):
    s = spec["slides"][1]
    a, b = (papier.svg_slide(spec, s, THEMES["otea-production"], 2, 8) for _ in range(2))
    assert a == b


@pytest.mark.parametrize("casse, attendu", [
    (lambda s: s[1].update(objet="fusee"), "inconnu"),
    (lambda s: s[1].pop("date"), "champ manquant : date"),
    (lambda s: s[1].update(photo="17"), "pas encore découpée"),
    (lambda s: s[1].update(photo="19"), "déjà utilisée"),
    (lambda s: s[1].update(title="Un titre beaucoup trop long pour tenir sur une bande"), "titre trop long"),
    (lambda s: s[1].update(body="constitutionnellement " * 30), "déborde"),
    (lambda s: s[1].update(body="Un tiret \u2014 interdit"), "tiret cadratin"),
    (lambda s: s[0].update(gabarit="scene", objet="ondes"), "la couverture ouvre"),
])
def test_un_spec_fautif_est_refuse(spec, casse, attendu):
    casse(spec["slides"])
    assert any(attendu in e for e in papier.valider(spec, THEMES))


@pytest.mark.parametrize("date", ["2027-02-10", "2027-05-31", "2027-08-01"])
def test_le_calendrier_tient_pour_4_5_et_6_semaines(date):
    svg = papier._calendrier({"date": date}, "otea-production")
    assert papier.MOIS[int(date[5:7]) - 1].upper() in svg


def test_toutes_les_photos_sont_creditees(spec):
    photos = papier.banque(THEMES["otea-production"])
    assert len(papier.photos_du_spec(spec)) == 10
    assert all("Homé-Sanfaute" in photos[c]["credit"] for c in papier.photos_du_spec(spec))


def test_affiche_une_seule_slide():
    spec = json.loads((ROOT / "carrousels/otea-production/2027-01-01-bonne-annee.json").read_text(encoding="utf-8"))
    assert papier.valider(spec, THEMES) == []
    spec["slides"] *= 2
    assert papier.valider(spec, THEMES)
