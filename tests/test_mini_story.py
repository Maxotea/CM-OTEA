"""Les mini stories en papier découpé (scripts/mini_story.py), sans Chrome ni réseau."""
import copy
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import carrousel  # noqa: E402
import mini_story as M  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
THEMES = carrousel.load_themes()
SPECS = sorted(ROOT.glob("stories/*/*.json"))


@pytest.fixture
def spec():
    return json.loads((ROOT / "stories/otea-production/2027-01-19-seminaires-de-mai.json").read_text(encoding="utf-8"))


@pytest.mark.parametrize("chemin", SPECS, ids=lambda p: p.stem)
def test_chaque_story_du_depot_est_valide(chemin):
    s = json.loads(chemin.read_text(encoding="utf-8"))
    assert M.valider(s, THEMES) == []
    assert (s["client"], s["slug"]) == (chemin.parent.name, chemin.stem)


@pytest.mark.parametrize("jour, bon", [("2027-01-14", False), ("2027-01-15", True), ("2027-02-14", True), ("2027-02-15", False)])
def test_trois_a_quatre_mois_avant(spec, jour, bon):
    spec["date_time"], spec["temps_fort"] = f"{jour}T12:00:00", "2027-05-15"
    assert any("sortie à J-" in e for e in M.valider(spec, THEMES)) is not bon


@pytest.mark.parametrize("texte", ["Le film [À CONFIRMER]", "Un film — le vôtre"])
def test_crochet_et_tiret_long_refuses(spec, texte):
    spec["scenes"][0]["body"] = texte
    assert any("crochet ou tiret" in e for e in M.valider(spec, THEMES))


def test_tiers_sans_accord_refuse(spec, monkeypatch):
    banque = copy.deepcopy(M.P.banque(THEMES[spec["client"]]))
    banque[spec["scenes"][0]["photo"]]["accord_a_obtenir"] = True
    monkeypatch.setattr(M.P, "banque", lambda theme: banque)
    assert any("accord de la personne" in e for e in M.valider(spec, THEMES))


def test_une_photo_ne_sert_qu_une_fois(spec):
    spec["scenes"][1]["photo"] = spec["scenes"][0]["photo"]
    assert any("déjà vue" in e for e in M.valider(spec, THEMES))


def test_story_du_jour_sans_temps_fort(spec):
    del spec["temps_fort"]
    assert any("calendrier demande" in e for e in M.valider(spec, THEMES))
    spec["scenes"] = [dict(spec["scenes"][1], duree=6)]
    assert M.valider(spec, THEMES) == []
    assert M.duree(spec["scenes"][0]) == 6
