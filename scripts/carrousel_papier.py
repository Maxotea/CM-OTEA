#!/usr/bin/env python3
"""Style « papier » des carrousels d'OTEA Production : papier découpé, adopté par Maxime le 31/12/2026.

Appelé par scripts/carrousel.py quand le thème ou le spec porte `"style": "papier"`. Chaque slide montre
son idée avec un OBJET en papier et une vraie photo détourée (jamais une image générée). Une pellicule
traverse le fond et se poursuit d'une slide à l'autre.

Gabarits : couverture (champ `chiffre`), scene (champ `objet`), reflexes (4 `items`), cta.
Objets de scène : calendrier, deroule, ondes, tirages, invitation, voeux.
Un post à image unique = le même spec avec `"format": "affiche"` et une seule slide, de gabarit scene (01/01/2027). Un sujet qui demande un autre objet :
ajouter sa fonction et sa mise en place dans SCENES, ne pas recycler un objet qui ne raconte pas la phrase.

Le SVG est rendu par Chrome sans fenêtre (présent sur le Mac et sur les runners GitHub ubuntu).
"""
import base64
import calendar
import json
import math
import random
import re
import shutil
import subprocess
import tempfile
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageFont

from carrousel import H, MAX_SLIDES, W

ROOT = Path(__file__).resolve().parent.parent
ORANGE, SAUGE, ENCRE, CREME = "#FF5800", "#ACC1C0", "#201E1E", "#F1F1F1"
FONDS = {"orange": ORANGE, "sauge": SAUGE, "encre": ENCRE, "creme": CREME}
ROTATION = ("orange", "creme", "sauge", "encre", "orange", "sauge", "creme", "orange")
POLICES = {"s": "sofia-sans/SofiaSansExtraCondensed-BlackItalic.ttf",
           "m": "inter-display/InterDisplay-Medium.ttf", "b": "inter-display/InterDisplay-Bold.ttf"}
GABARITS = ("couverture", "scene", "reflexes", "cta")
TITRE_MIN = 90                      # en dessous, couper le titre en deux lignes
MOIS = ("janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre",
        "novembre", "décembre")
R = random.Random()                 # regrainé à chaque slide : même spec, même image


# ---------------------------------------------------------------- fichiers

def chemin_decoupe(client, cle):
    return ROOT / "assets/decoupes" / client / f"{cle}.webp"


@lru_cache(maxsize=None)
def _data(chemin, mime):
    return f"data:{mime};base64," + base64.b64encode(Path(chemin).read_bytes()).decode()


def chemin_tirage(client, cle):
    return ROOT / "assets/decoupes" / client / f"{cle}-tirage.webp"


def banque(theme):
    """Le manifeste du compte, plus les photos validées pour ce style seulement (`photos_papier`)."""
    data = json.loads((ROOT / theme["fond"]["manifeste"]).read_text(encoding="utf-8"))
    return {p["cle"]: p for p in data["photos"] + data.get("photos_papier", [])}


def photos_du_spec(spec):
    """Les clés de toutes les photos montrées, tirages compris : c'est ce que le crédit doit couvrir."""
    return [c for s in spec["slides"] for c in [s.get("photo"), *(t["photo"] for t in s.get("tirages", []))] if c]


# ---------------------------------------------------------------- papier

def _d(pts):
    return "M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + "Z"


def _dechire(pts, amp, pas=9):
    out, d = [], 0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        long = math.hypot(x1 - x0, y1 - y0)
        n = max(1, int(long / pas))
        nx, ny = -(y1 - y0) / long, (x1 - x0) / long
        for i in range(n):
            d = d * .72 + R.uniform(-amp, amp) * .6
            out.append((x0 + (x1 - x0) * i / n + nx * d, y0 + (y1 - y0) * i / n + ny * d))
    return out


def carte(y, coul, pente):
    """Le bas de la slide, déchiré : la fibre claire dépasse au-dessus de la couleur."""
    def bande(dy):
        return _d(_dechire([(-40, y + pente - dy), (W + 40, y - pente - dy), (W + 40, H + 60), (-40, H + 60)], 9))
    fibre = f'<path d="{bande(11)}" fill="{CREME}"/>' if coul != CREME else ""
    return f'<g filter="url(#omb)">{fibre}<path d="{bande(0)}" fill="{coul}"/></g>'


def ciseaux(x, y, w, h, coul, j=7):
    def b():
        return R.uniform(-j, j)
    p = [(x + b(), y + b()), (x + w + b(), y + b()), (x + w + b(), y + h + b()), (x + b(), y + h + b())]
    return f'<path d="{_d(p)}" fill="{coul}" filter="url(#omb)"/>'


def rond(cx, cy, r, coul, n=22, j=.03):
    p = []
    for i in range(n):
        a = 2 * math.pi * i / n
        p.append((cx + r * (1 + R.uniform(-j, j)) * math.cos(a), cy + r * (1 + R.uniform(-j, j)) * math.sin(a)))
    return f'<path d="{_d(p)}" fill="{coul}" filter="url(#omb)"/>'


def feutre(d, coul=ORANGE, ep=10):
    return (f'<path d="{d}" stroke="{coul}" stroke-width="{ep}" fill="none" stroke-linecap="round" '
            f'stroke-linejoin="round"/>')


def perso(client, cle, x, bas, h):
    f = chemin_decoupe(client, cle)
    w0, h0 = Image.open(f).size
    return (f'<g filter="url(#omb)"><image href="{_data(str(f), "image/webp")}" x="{x}" y="{bas - h}" '
            f'width="{w0 * h / h0:.1f}" height="{h}"/></g>')


def pellicule(i):
    """Une seule pellicule traverse les slides : elle se poursuit quand on fait défiler."""
    ys = [760, 520, 640, 470, 700, 560, 640, 470, 600]
    d = f"M-300,600 S-200,{ys[0]} 0,{ys[0]}" + "".join(
        f" S{k * W - W * .45:.0f},{ys[k] + (170 if k % 2 else -170)} {k * W},{ys[k]}" for k in range(1, 9))

    def b(coul, ep, tirets=""):
        return f'<path d="{d}" fill="none" stroke="{coul}" stroke-width="{ep}" stroke-dasharray="{tirets or "none"}"/>'
    return (f'<g transform="translate({-i * W},0)" filter="url(#omb)">{b(CREME, 166)}{b(ENCRE, 152)}'
            f'{b(CREME, 132, "15 17")}{b(ENCRE, 104)}{b(SAUGE, 88, "118 12")}</g>')


# ---------------------------------------------------------------- texte

@lru_cache(maxsize=None)
def _police(cle, taille):
    return ImageFont.truetype(str(ROOT / "fonts" / POLICES[cle]), taille)


def larg(txt, taille, cle="s"):
    return _police(cle, taille).getlength(txt)


def esc(txt):
    return txt.replace("&", "&amp;").replace("<", "&lt;")


def texte(txt, x, y, taille, cle="m", coul=ENCRE, ancre="start"):
    return f'<text x="{x}" y="{y}" class="{cle}" font-size="{taille}" fill="{coul}" text-anchor="{ancre}">{esc(txt)}</text>'


def bande(txt, x, y, taille, fond, encre, rot=0, mini=TITRE_MIN):
    """Une ligne de titre = une bande de papier. Elle rétrécit pour tenir, et refuse sous `mini`."""
    txt = txt.upper()
    while x + larg(txt, taille) + taille * .42 > W - 44:
        taille -= 1
    if taille < mini:
        raise ValueError(f"titre trop long : « {txt} ». Le couper en deux lignes ou le raccourcir.")
    w, h = larg(txt, taille) + taille * .42, taille * .98
    return (f'<g transform="rotate({rot},{x + w / 2},{y + h / 2})">{ciseaux(x, y, w, h, fond, 6)}'
            f'{texte(txt, x + taille * .2, y + h * .5 + taille * .345, taille, "s", encre)}</g>')


def corps(txt, x, y, lmax, encre, taille=44):
    """Texte courant ; **fort** passe en gras avec un trait de feutre dessous."""
    txt = re.sub(r"\*\*([.,]) ?", r"\1** ", txt)     # la ponctuation reste collée au mot fort
    mots = [(m, i % 2 == 1) for i, bloc in enumerate(txt.split("**")) for m in bloc.split()]
    lignes, cx, esp = [[]], 0, larg(" ", taille, "m")
    for m, gras in mots:
        lo = larg(m, taille, "b" if gras else "m")
        if cx + lo > lmax and lignes[-1]:
            lignes.append([])
            cx = 0
        lignes[-1].append((m, gras, cx, lo))
        cx += lo + esp
    if y + (len(lignes) - 1) * taille * 1.32 > H - 40:
        raise ValueError(f"le texte déborde, le raccourcir : « {txt} »")
    s = ""
    for i, ligne in enumerate(lignes):
        yy = y + i * taille * 1.32
        forts = [a for a in ligne if a[1]]
        if forts:
            a, b = x + forts[0][2] - 3, x + forts[-1][2] + forts[-1][3] + 3
            s += feutre(f"M{a},{yy + 13} Q{(a + b) / 2},{yy + 6} {b},{yy + 12}", ep=9)
        s += "".join(texte(m, x + c, yy, taille, "b" if g else "m", encre) for m, g, c, _ in ligne)
    return s


# ---------------------------------------------------------------- objets en papier

def feuille_deroule(x, y, w, h, rot, lignes=None, titre="Le déroulé", entoure=None, col=90):
    s = f'<g transform="rotate({rot},{x + w / 2},{y + h / 2})">{ciseaux(x, y, w, h, CREME, 5)}'
    if not lignes:                  # pictogramme
        for k, c in ((.2, ENCRE), (.38, SAUGE), (.55, ORANGE), (.72, SAUGE)):
            s += f'<path d="M{x + w * .16},{y + h * k} H{x + w * (.84 if k < .7 else .55)}" stroke="{c}" stroke-width="11"/>'
        return s + "</g>"
    s += texte(titre.upper(), x + 38, y + 92, 84, "s")
    for i, (heure, quoi) in enumerate(lignes):
        yy = y + 172 + i * 68
        s += texte(heure, x + 38, yy, 33, "b") + texte(quoi, x + 38 + col, yy, 33)
        s += f'<path d="M{x + 38},{yy + 22} H{x + w - 38}" stroke="{SAUGE}" stroke-width="3"/>'
    if entoure:
        yy = y + 172 + (entoure - 1) * 68
        s += feutre(f"M{x + 20},{yy - 8} C{x + 26},{yy - 52} {x + w - 30},{yy - 54} {x + w - 20},{yy - 12} "
                    f"C{x + w - 20},{yy + 34} {x + 36},{yy + 34} {x + 18},{yy - 14}", ep=8)
    return s + "</g>"


def micro(x, y, e, rot):
    grille = "".join(f'<path d="M{-44 + k * 22},-128 V-30 M-58,{-122 + k * 22} H58" stroke="{CREME}" '
                     f'stroke-width="3" opacity=".45"/>' for k in range(5))
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({e})">'
            f'<path d="M-34,-5 L34,-2 L20,210 L-18,212Z" fill="{ORANGE}" filter="url(#omb)"/>'
            f'<path d="M-48,-22 L50,-26 L48,8 L-46,10Z" fill="{CREME}" filter="url(#omb)"/>'
            f'<clipPath id="mt"><circle cy="-78" r="60"/></clipPath>{rond(0, -78, 62, ENCRE)}'
            f'<g clip-path="url(#mt)">{grille}</g></g>')


def cible(x, y, e):
    anneaux = "".join(rond(0, 0, r, c) for r, c in ((110, ORANGE), (78, CREME), (46, ORANGE), (17, ENCRE)))
    return f'<g transform="translate({x},{y}) scale({e})">{anneaux}</g>'


def enveloppe(x, y, w, h, dedans):
    """Dos, contenu qui sort, puis face avant."""
    return (f'<g transform="translate({x},{y})"><path d="M0,0 L{w / 2},{-h * .52} L{w},0 V{h} H0Z" fill="#C94600" '
            f'filter="url(#omb)"/>{dedans}<path d="M0,4 L{w * .5},{h * .56} L{w},0 V{h} L0,{h + 3}Z" fill="{ORANGE}" '
            f'filter="url(#omb)"/><path d="M0,{h + 2} L{w * .42},{h * .47} M{w},{h} L{w * .58},{h * .47}" '
            f'stroke="#C94600" stroke-width="4"/></g>')


PICTOS = {
    "deroule": lambda x, y: feuille_deroule(x - 75, y - 100, 150, 195, -5),
    "micro": lambda x, y: micro(x + 12, y - 4, .56, 14),
    "cible": lambda x, y: cible(x, y, .9),
    "enveloppe": lambda x, y: enveloppe(x - 105, y - 40, 210, 135, ciseaux(25, -62, 160, 150, CREME, 3)),
}


# ---------------------------------------------------------------- objets de scène

def _calendrier(s, client):
    """`date` (AAAA-MM-JJ) est entourée, les jours d'avant sont barrés."""
    an, mois, jour = map(int, s["date"].split("-"))
    premier, nb = calendar.monthrange(an, mois)
    x, y, w = 36, 410, 570
    c = w / 7.6
    h, x0 = c * (2.75 + math.ceil((premier + nb) / 7) * .82), x + c * .3
    out = f'<g transform="rotate(-4,{x + w / 2},{y + h / 2})">{ciseaux(x + 14, y + 18, w, h, SAUGE)}'
    out += ciseaux(x, y, w, h, "#FFFFFF") + ciseaux(x, y, w, c * 1.35, ENCRE, 3)
    out += texte(f"{MOIS[mois - 1]} {an}".upper(), x0, y + c * 1.14, c * .9, "s", CREME)
    out += "".join(feutre(f"M{x + w * (.08 + k * .105)},{y - 24} v40", ep=11) for k in range(9))
    pas = (h - c * 2.6) / (math.ceil((premier + nb) / 7) - 1)
    for j in range(1, nb + 1):
        k = j + premier - 1
        cx, cy = x0 + (k % 7) * c + c / 2, y + c * 1.95 + (k // 7) * pas
        if j == jour:
            out += ciseaux(cx - c * .5, cy - c * .46, c, c * .92, ORANGE, 4)
            jx, jy = cx, cy
        out += texte(str(j), cx, cy + c * .16, c * .42, "b", ancre="middle")
        if j < jour:
            out += feutre(f"M{cx - c * .3},{cy + c * .28} L{cx + c * .3},{cy - c * .3}", ENCRE, 5)
    r = c * .66
    out += feutre(f"M{jx - r},{jy} C{jx - r},{jy - r * 1.3} {jx + r},{jy - r * 1.25} {jx + r},{jy} "
                  f"C{jx + r * .95},{jy + r * 1.25} {jx - r},{jy + r * 1.2} {jx - r * .92},{jy - r * .33}", ep=9)
    return out + "</g>"


def _deroule(s, client):
    return feuille_deroule(50, 270, 440, 520, -6, s["lignes"], s.get("titre_objet", "Le déroulé"), s.get("entoure"))


def _ondes(s, client):
    return "".join(rond(690, 640, r, c, 30, .035) for r, c in
                   ((640, "#3A3636"), (520, ORANGE), (400, ENCRE), (285, ORANGE), (170, CREME)))


def _tirages(s, client):
    """Trois vraies photos : paysage, carré, vertical. `tirages` = [{photo, texte, cote}] dans cet ordre."""
    out = ""
    for (x, y, w, h, rot), t in zip(((44, 170, 400, 225, -6), (56, 494, 250, 250, 4), (838, 330, 198, 352, 5)),
                                    s["tirages"]):
        cote = {"gauche": "xMin", "droite": "xMax"}.get(t.get("cote"), "xMid")
        cid = f"c{x}"
        out += (f'<g transform="rotate({rot},{x + w / 2},{y + h / 2})">{ciseaux(x - 14, y - 14, w + 28, h + 82, CREME, 4)}'
                f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath>'
                f'<image href="{_data(str(chemin_tirage(client, t["photo"])), "image/webp")}" x="{x}" y="{y}" width="{w}" height="{h}" '
                f'preserveAspectRatio="{cote}YMid slice" clip-path="url(#{cid})"/>'
                f'{texte(t["texte"].upper(), x + w / 2, y + h + 50, 50, "s", ancre="middle")}</g>')
    return out


def _invitation(s, client):
    l1, l2 = s["message"]
    carton = (f'<g transform="rotate(-3)">{ciseaux(28, -300, 434, 480, CREME, 4)}'
              + texte(s.get("titre_objet", "Invitation").upper(), 265, -190, 94, "s", ancre="middle")
              + f'<path d="M85,-160 H445" stroke="{SAUGE}" stroke-width="4"/>'
              + texte(l1, 265, -104, 36, ancre="middle") + texte(l2, 265, -56, 40, "b", ancre="middle")
              + feutre("M150,-38 Q265,-48 385,-40", ep=8) + "</g>")
    return enveloppe(40, 710, 490, 310, carton)


def _voeux(s, client):
    """L'année en deux étages de papier et une pluie de confettis. `annee` = quatre chiffres."""
    out = "".join(f'<g filter="url(#omb)">{texte(str(s["annee"])[k:k + 2], 40, y, 590, "s", CREME)}</g>'
                  for k, y in ((0, 445), (2, 868)))
    for _ in range(46):
        x, y, c = R.uniform(0, W), R.uniform(20, 900), R.uniform(14, 30)
        out += (f'<g transform="rotate({R.uniform(0, 180):.0f},{x:.0f},{y:.0f})">'
                + ciseaux(x, y, c * 1.7, c, R.choice((ENCRE, SAUGE, CREME)), 3) + "</g>")
    return out


# Mise en place : titre = (x, y, taille, rotation) par ligne, perso = (x, bas, hauteur) par défaut,
# carte = (y, pente), corps = (y, largeur), devant = l'objet passe devant la personne.
HAUT_1 = ((56, 152, 176, -2), (300, 300, 120, 1))
SCENES = {
    "calendrier": dict(f=_calendrier, titre=((56, 84, 150, -2), (110, 226, 150, 1)), perso=(588, 1100, 680),
                       carte=(1015, -22), corps=(1110, 890), devant=False, requis=("date",)),
    "deroule": dict(f=_deroule, titre=((56, 830, 128, -1.5), (56, 954, 128, 1)), perso=(370, 1050, 960),
                    carte=(860, 26), corps=(1150, 860), devant=True, requis=("lignes",)),
    "ondes": dict(f=_ondes, titre=HAUT_1, perso=(20, 1130, 830), carte=(1030, 26), corps=(1130, 930),
                  devant=False, requis=()),
    "tirages": dict(f=_tirages, titre=((56, 850, 128, -1.5), (56, 972, 128, 1)), perso=(250, 1060, 900),
                    carte=(905, 26), corps=(1160, 900), devant=True, requis=("tirages",)),
    "invitation": dict(f=_invitation, titre=((56, 146, 150, -2), (530, 262, 150, 1.5)), perso=(480, 1120, 640),
                       carte=(1025, -20), corps=(1112, 930), devant=True, requis=("message",)),
    "voeux": dict(f=_voeux, titre=((56, 880, 190, -2),), perso=(530, 1100, 1000), carte=(1000, 26),
                  corps=(1140, 900), devant=False, requis=("annee",)),
}


# ---------------------------------------------------------------- gabarits

def _couleurs(fond):
    """Bandes de titre 1 et 2, étiquette, carte du bas : (papier, encre) lisibles sur ce fond."""
    b1 = {"orange": (CREME, ENCRE), "encre": (ORANGE, ENCRE)}.get(fond, (ENCRE, CREME))
    b2 = (CREME, ENCRE) if fond == "encre" else (ORANGE, ENCRE)
    etiq = {"orange": (ENCRE, CREME), "encre": (CREME, ENCRE)}.get(fond, (ORANGE, ENCRE))
    bas = (ENCRE, CREME) if fond in ("orange", "creme") else (CREME, ENCRE)
    return b1, b2, etiq, bas


def _fond(slide, index):
    return "orange" if slide["gabarit"] in ("couverture", "cta") else slide.get("fond", ROTATION[index - 1])


def signature(theme, papier):
    """Le logo blanc en bas à droite, sur une étiquette noire quand le bas est clair."""
    logo = _data(str(ROOT / theme["story"]["logo"]["fichier"]), "image/png")
    fond = "" if papier == ENCRE else ciseaux(826, 1246, 206, 84, ENCRE, 4)
    return f'{fond}<image href="{logo}" x="840" y="1254" width="178" height="68"/>'


def _titre(slide, places, b1, b2):
    lignes = slide["title"].split("\n")
    return "".join(bande(t, x, y, ta, *c, rot) for t, (x, y, ta, rot), c in zip(lignes, places, (b1, b2)))


def svg_slide(spec, slide, theme, index, total):
    """Le contenu SVG d'une slide. Lève ValueError si un texte ne tient pas."""
    R.seed(f"{spec['slug']}-{index}")
    client, fond = spec["client"], _fond(slide, index)
    b1, b2, etiq, (papier, encre) = _couleurs(fond)
    kick = bande(slide["kicker"], 64, 70, 62, *etiq, -3, mini=48) if slide.get("kicker") else ""
    num = texte(f"{index}/{total}", W - 70, H - 52, 28, "b", encre, "end")
    if total == 1:                  # une affiche se signe, elle ne se numérote pas
        num = signature(theme, papier)
    place = slide.get("place")
    g = slide["gabarit"]
    if g == "couverture":
        s = (f'<g filter="url(#omb)">{texte(str(slide["chiffre"]), 22, 800, 1010, "s", CREME)}</g>'
             + perso(client, slide["photo"], *(place or (385, 1130, 1010))) + carte(1010, ENCRE, 30) + kick
             + _titre(slide, ((56, 880, 142, -2.2), (56, 1032, 112, -1)), b1, b2)
             + corps(slide.get("body", ""), 70, H - 90, 640, CREME)
             + feutre(f"M{W - 250},{H - 105} H{W - 86} M{W - 128},{H - 142} L{W - 84},{H - 105} L{W - 128},{H - 68}", ep=13))
    elif g == "scene":
        c = SCENES[slide["objet"]]
        objet = c["f"](slide, client)
        qui = perso(client, slide["photo"], *(place or c["perso"]))
        s = ((qui + objet if c["devant"] else objet + qui) + carte(c["carte"][0], papier, c["carte"][1]) + kick
             + _titre(slide, c["titre"], b1, b2) + corps(slide["body"], 70, *c["corps"], encre) + num)
    elif g == "reflexes":
        s = kick + _titre(slide, ((56, 134, 116, -1.5), (330, 246, 116, 1)), b1, b2)
        for k, it in enumerate(slide["items"]):
            x, y = 62 + (k % 2) * 492, 385 + (k // 2) * 428
            s += f'<g transform="rotate({(-1.6, 1.3, 1.2, -1.4)[k]},{x + 232},{y + 200})">'
            s += ciseaux(x, y, 464, 400, (SAUGE, "#FFFFFF", "#FFFFFF", SAUGE)[k], 6) + PICTOS[it["picto"]](x + 232, y + 125)
            for n, ligne in enumerate(it["texte"].upper().split("\n")):
                if larg(ligne, 76) > 420:
                    raise ValueError(f"réflexe trop long : « {ligne} »")
                s += texte(ligne, x + 232, y + 308 + n * 66, 76, "s", ancre="middle")
            s += rond(x + 410, y + 48, 38, ORANGE) + feutre(f"M{x + 392},{y + 48} l13,15 l24,-31", CREME, 9) + "</g>"
        s += texte(f"{index}/{total}", W - 70, H - 52, 28, "b", ENCRE, "end")
    else:
        logo = _data(str(ROOT / theme["story"]["logo"]["fichier"]), "image/png")
        s = (rond(640, 560, 430, CREME, 34, .02) + perso(client, slide["photo"], *(place or (190, 1090, 950)))
             + carte(890, ENCRE, 30) + kick + _titre(slide, ((56, 790, 150, -2), (56, 930, 150, 1)), b1, b2)
             + corps(slide["body"], 70, 1150, 640, CREME) + f'<image href="{logo}" x="790" y="1150" width="220" height="93"/>')
    return f'<rect width="{W}" height="{H}" fill="{FONDS[fond]}"/>{pellicule(index - 1)}{s}'


# ---------------------------------------------------------------- validation

def _textes(s):
    return " ".join([s.get(k, "") for k in ("kicker", "title", "body", "titre_objet")] + [i.get("texte", "") for i in s.get("items", [])]
                    + [t.get("texte", "") for t in s.get("tirages", [])] + list(s.get("message", []))
                    + [str(m) for li in s.get("lignes", []) for m in li])


def valider(spec, themes):
    """Les erreurs d'un spec « papier ». Liste vide quand tout est bon."""
    theme = themes.get(spec.get("client")) or {}
    if not theme.get("fond"):
        return [f"client « {spec.get('client')} » : pas de banque photo dans scripts/themes.json"]
    errs = [f"champ obligatoire manquant : {f}" for f in
            ("client", "slug", "archetype", "pilier", "date_time", "cible", "slides", "caption") if not spec.get(f)]
    slides, photos, vues = spec.get("slides") or [], banque(theme), []
    affiche = spec.get("format") == "affiche"
    if affiche and (len(slides) != 1 or slides[0].get("gabarit") != "scene"):
        errs.append("une affiche, c'est une seule slide, de gabarit scene")
    elif not affiche and not 4 <= len(slides) <= MAX_SLIDES:
        errs.append(f"{len(slides)} slides, il en faut 4 à {MAX_SLIDES}")
    for i, s in enumerate(slides, 1):
        g, avant = s.get("gabarit"), len(errs)
        if g not in GABARITS:
            errs.append(f"slide {i} : gabarit « {g} » inconnu (attendu : {', '.join(GABARITS)})")
            continue
        if not affiche and ((i == 1) != (g == "couverture") or (i == len(slides)) != (g == "cta")):
            errs.append(f"slide {i} : la couverture ouvre et le cta ferme, une seule fois chacun")
        requis = {"couverture": ("chiffre", "photo"), "scene": ("objet", "photo", "body"),
                  "reflexes": ("items",), "cta": ("photo", "body")}[g] + ("title",)
        if s.get("objet") and s["objet"] not in SCENES:
            errs.append(f"slide {i} : objet « {s['objet']} » inconnu (attendu : {', '.join(SCENES)})")
        elif g == "scene" and s.get("objet"):
            requis += SCENES[s["objet"]]["requis"]
        errs += [f"slide {i} : champ manquant : {f}" for f in requis if not s.get(f)]
        if s.get("fond", "orange") not in FONDS:
            errs.append(f"slide {i} : fond « {s['fond']} » inconnu (attendu : {', '.join(FONDS)})")
        if len(s.get("title", "").split("\n")) > 2:
            errs.append(f"slide {i} : deux lignes de titre au maximum")
        if g == "reflexes" and (len(s.get("items", [])) != 4 or any(it.get("picto") not in PICTOS for it in s["items"])):
            errs.append(f"slide {i} : quatre items, picto parmi {', '.join(PICTOS)}")
        if s.get("objet") == "tirages" and len(s.get("tirages", [])) != 3:
            errs.append(f"slide {i} : trois tirages")
        cles = ([s["photo"]] if s.get("photo") else []) + [t.get("photo") for t in s.get("tirages", [])]
        errs += [f"slide {i} : photo « {c} » absente du manifeste" for c in cles if c not in photos]
        errs += [f"slide {i} : photo « {c} » déjà utilisée dans ce carrousel" for c in cles if c in vues]
        vues += cles
        if s.get("photo") in photos and not chemin_decoupe(spec["client"], s["photo"]).exists():
            errs.append(f"slide {i} : photo « {s['photo']} » pas encore découpée, sur le Mac : "
                        f"python3 scripts/decoupe-papier.py {spec['client']} {s['photo']} <original>")
        errs += [f"slide {i} : tirage « {t.get('photo')} » absent, sur le Mac : decoupe-papier.py --tirage"
                 for t in s.get("tirages", []) if not chemin_tirage(spec["client"], t.get("photo")).exists()]
        brut = _textes(s)
        lu = f"{s.get('title', '')} {s.get('body', '')}".replace("**", " ").split()
        if len(lu) > 40:
            errs.append(f"slide {i} : {len(lu)} mots (maximum 40)")
        if brut.count("**") % 2 or brut.count("**") > 4:
            errs.append(f"slide {i} : balises ** non refermées, ou plus de deux groupes accentués")
        if "[" in brut or re.search("[—–]", brut):
            errs.append(f"slide {i} : crochet ou tiret cadratin dans un texte publié")
        if len(errs) == avant:
            try:                    # mesure les textes, sans Chrome
                svg_slide(spec, s, theme, i, len(slides))
            except ValueError as exc:
                errs.append(f"slide {i} : {exc}")
    if "[" in spec.get("caption", "") or re.search("[—–]", spec.get("caption", "")):
        errs.append("crochet ou tiret cadratin dans la légende")
    return errs


# ---------------------------------------------------------------- rendu

def _chrome():
    for c in ("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "google-chrome", "chromium"):
        if shutil.which(c):
            return c
    raise ValueError("Chrome introuvable : il rend les slides du style « papier »")


def rendre_slide(spec, slide, theme, index, total):
    faces = "".join(f"@font-face{{font-family:{k};src:url({_data(str(ROOT / 'fonts' / f), 'font/ttf')})}}.{k}{{font-family:{k}}}"
                    for k, f in POLICES.items())
    grain = _data(str(ROOT / "assets/papier/grain.jpg"), "image/jpeg")
    page = (f'<!DOCTYPE html><meta charset="utf-8"><style>{faces}body{{margin:0;width:{W}px;height:{H}px;overflow:hidden;'
            f'position:relative}}#g{{position:absolute;inset:0;background:url({grain});mix-blend-mode:multiply}}</style>'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="display:block"><defs>'
            f'<filter id="omb" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="2" dy="3" stdDeviation="2" '
            f'flood-opacity=".32"/><feDropShadow dx="7" dy="13" stdDeviation="12" flood-opacity=".3"/></filter></defs>'
            f'{svg_slide(spec, slide, theme, index, total)}</svg><div id="g"></div>')
    with tempfile.TemporaryDirectory() as tmp:
        html, png = Path(tmp) / "s.html", Path(tmp) / "s.png"
        html.write_text(page, encoding="utf-8")
        subprocess.run([_chrome(), "--headless=new", "--hide-scrollbars", "--force-device-scale-factor=1",
                        f"--window-size={W},{H}", "--virtual-time-budget=4000", f"--screenshot={png}", html.as_uri()],
                       check=True, capture_output=True, timeout=120)
        img = Image.open(png).convert("RGB")
    if img.size != (W, H):
        raise ValueError(f"slide {index} : rendu en {img.size}, attendu {W}x{H}")
    return img
