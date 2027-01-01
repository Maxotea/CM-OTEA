#!/usr/bin/env python3
"""Mini story animée en papier découpé : un ancien carrousel raconté en 10 à 15 s, 1080x1920, muette.

    python3 scripts/mini_story.py stories/<client>/<slug>.json            # rend medias/<client>/mini-stories/<slug>.mp4
    python3 scripts/mini_story.py stories/<client>/<slug>.json --check    # contrôle seul, sans rendu
    python3 scripts/mini_story.py stories/<client>/<slug>.json --page D   # écrit la page dans D (aperçus)

Demande de Maxime du 31/12/2026. Même papier que scripts/carrousel_papier.py (vraies photos détourées, rien de
généré) ; ici chaque objet fait un GESTE qui raconte la phrase : pages arrachées, rature, traîneau, clap.
`temps_fort` (AAAA-MM-JJ, ou AAAA-MM quand seul le mois compte) commande la date de sortie, J-120 à J-90, et
les pages du calendrier : changer la date suffit à remettre une story à jour. Sans `temps_fort`, c'est une
story du jour : une à quatre scènes, tous les objets sauf le calendrier, aucune fenêtre de sortie.

Mac seulement : Chrome, ffmpeg et hyperframes (npx --no-install). Rendu à 12 images/s, comme du papier animé.
"""
import argparse
import datetime as dt
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import carrousel_papier as P  # noqa: E402
import credits  # noqa: E402

W, H, FPS = 1080, 1920, 12
AVANCE = (120, 90)                  # règle de Maxime du 31/12/2026 : trois à quatre mois avant le temps fort
STATIONS = ("SKI", "PUSH", "PULL", "BURPEE", "ROW", "FARMER", "LUNGE", "WALL")
CHARTES = {"otea-production": dict(accent=P.ORANGE, sombre="#C94600", fonds=("orange", "sauge", "creme", "orange")),
           # jaune : réservé aux vidéos HYROX du compte (skill typo-otea)
           "otea-filmakers": dict(accent="#F2E600", sombre="#B8AF00", fonds=("encre", "sauge", "orange", "encre"))}


def echeance(txt):
    """Le jour du temps fort ; un mois seul compte à partir de son milieu."""
    return dt.date.fromisoformat(txt if len(txt) > 7 else f"{txt}-15")


def jours_avant(spec):
    return (echeance(spec["temps_fort"]) - dt.date.fromisoformat(spec["date_time"][:10])).days


# ---------------------------------------------------------------- briques animées

def el(i, svg):
    return f'<g id="{i}">{svg}</g>'


def trait(i, d, coul=P.ORANGE, ep=12):
    return (f'<path id="{i}" d="{d}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" opacity="0" stroke="{coul}" '
            f'stroke-width="{ep}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')


def trace(i, t, duree=.4):
    return f'tl.set("#{i}",{{opacity:1}},{t:.2f});tl.to("#{i}",{{strokeDashoffset:0,duration:{duree}}},{t:.2f});'


def pose(i, t, depuis="y:260,rotation:9", duree=.42):
    return f'tl.from("#{i}",{{{depuis},opacity:0,transformOrigin:"50% 50%",duration:{duree},ease:"back.out(1.5)"}},{t:.2f});'


def ajuste(txt, taille, lmax, cle="s"):
    while P.larg(txt, taille, cle) > lmax:
        taille -= 1
    if taille < 40:
        raise ValueError(f"texte trop long : « {txt} »")
    return taille


def mots(x, y, txt, taille, lmax, coul=P.ENCRE, ancre="middle", cle="s"):
    return P.texte(txt, x, y, ajuste(txt, taille, lmax, cle), cle, coul, ancre)


# ---------------------------------------------------------------- objets : (svg, animation)

def _calendrier(s, spec, n, t):
    """De la date de sortie au temps fort : les pages s'arrachent une à une, puis la bonne est entourée."""
    debut, fin = dt.date.fromisoformat(spec["date_time"][:10]), echeance(spec["temps_fort"])
    pages = [divmod(debut.year * 12 + debut.month - 1 + k, 12)
             for k in range((fin.year - debut.year) * 12 + fin.month - debut.month + 1)]
    x, y, w, h = 56, 660, 500, 560
    out, js = "", ""
    for k, (an, m) in reversed(list(enumerate(pages))):
        der = k == len(pages) - 1
        page = P.ciseaux(x, y, w, h, "#FFFFFF") + P.ciseaux(x, y, w, 120, P.ENCRE, 3)
        page += P.texte(str(an), x + w / 2, y + 88, 84, "s", P.CREME, "middle")
        if der and len(spec["temps_fort"]) > 7:
            page += P.texte(str(fin.day), x + w / 2, y + 390, 330, "s", ancre="middle")
            page += mots(x + w / 2, y + 505, P.MOIS[m].upper(), 120, w - 60)
        else:
            page += mots(x + w / 2, y + 390, P.MOIS[m].upper(), 230, w - (150 if der else 50))
        out += el(f"p{n}_{k}", page)
        if not der:
            js += (f'tl.to("#p{n}_{k}",{{x:{-260 if k % 2 else 200},y:1500,rotation:{-50 if k % 2 else 42},'
                   f'transformOrigin:"50% 0%",duration:.55,ease:"power2.in"}},{t + .75 + k * .34:.2f});')
    cx, cy, rx, ry = x + w / 2, y + 345, 236, 218
    out += trait(f"o{n}", f"M{cx - rx},{cy} C{cx - rx},{cy - ry * 1.35} {cx + rx},{cy - ry * 1.3} {cx + rx},{cy} "
                 f"C{cx + rx},{cy + ry * 1.3} {cx - rx},{cy + ry * 1.3} {cx - rx * .94},{cy - ry * .4}", ep=14)
    boucles = "".join(P.feutre(f"M{x + 60 + k * 54},{y - 22} v44", P.ENCRE, 11) for k in range(8))
    return (f'<g transform="rotate(-4,{cx},{cy})">{el(f"c{n}", out + boucles)}</g>',
            pose(f"c{n}", t + .2, "x:-600,rotation:-14") + js + trace(f"o{n}", t + .95 + len(pages) * .34, .5))


def _barre(s, spec, n, t):
    """Chaque idée reçue se colle, puis le feutre la raye."""
    out, js = "", ""
    for k, txt in enumerate(s["items"]):
        y, x, a = 890 + k * 128, (50, 90, 50)[k], (-2, 1.5, -1)[k]
        ta = ajuste(txt.upper(), 78, 760)
        lo = P.larg(txt.upper(), ta) + 50
        ligne = P.ciseaux(x, y, lo, 104, P.CREME) + P.texte(txt.upper(), x + 25, y + 78, ta, "s")
        ligne += trait(f"r{n}_{k}", f"M{x + 6},{y + 66} Q{x + lo / 2},{y + 40} {x + lo + 14},{y + 58}", ep=10)
        out += f'<g transform="rotate({a},{x + lo / 2},{y + 52})">{el(f"i{n}_{k}", ligne)}</g>'
        js += pose(f"i{n}_{k}", t + .5 + k * .95, "x:-700,rotation:-8", .35) + trace(f"r{n}_{k}", t + 1.3 + k * .95, .25)
    return out, js


def _traineau(s, spec, n, t):
    """Le traîneau parcourt son mètre ruban, le compteur suit."""
    out = P.ciseaux(-20, 1150, W + 40, 70, P.CREME, 4)
    for k in range(6):
        out += P.feutre(f"M{125 + k * 78},1150 v34", P.ENCRE, 6) + P.texte(f"{k * 10}", 125 + k * 78, 1210, 30, "b", ancre="middle")
    engin = (P.ciseaux(20, 860, 34, 260, s["encre"], 3) + P.ciseaux(196, 860, 34, 260, s["encre"], 3)
             + "".join(P.ciseaux(58, 1040 - k * 46, 134, 40, c, 4) for k, c in enumerate((P.ORANGE, P.CREME, P.ORANGE)))
             + P.ciseaux(-10, 1104, 270, 40, s["encre"], 5))
    out += el(f"e{n}", engin)
    js, d, d0 = "", 2.1, t + .6
    for k in range(6):
        out += el(f"m{n}_{k}", P.texte(f"{k * 10} M", 60, 800, 250, "s", s["encre"]))
        if k:
            js += f'tl.set("#m{n}_{k}",{{opacity:0}},0);tl.set("#m{n}_{k}",{{opacity:1}},{d0 + d * k / 5:.2f});'
            js += f'tl.set("#m{n}_{k - 1}",{{opacity:0}},{d0 + d * k / 5:.2f});'
    for k in range(5):              # par à-coups, comme on le pousse
        js += f'tl.to("#e{n}",{{x:{(k + 1) * 78},duration:{d / 5:.2f},ease:"power2.inOut"}},{d0 + d * k / 5:.2f});'
    return out, js


def _cases(s, spec, n, t):
    """Huit courses et huit stations : seize cases s'allument l'une après l'autre."""
    out, js, c = "", "", 148
    for k in range(16):
        x, y = 50 + (k % 4) * (c + 12), 610 + (k // 4) * (c + 12)
        nom = "1 KM" if k % 2 == 0 else STATIONS[k // 2]
        out += P.ciseaux(x, y, c, c, "#3A3636", 5)
        out += el(f"k{n}_{k}", P.ciseaux(x, y, c, c, P.CREME if k % 2 == 0 else P.ORANGE, 5)
                  + mots(x + c / 2, y + 98, nom, 66, c - 22))
        js += pose(f"k{n}_{k}", t + .45 + k * .15, "scale:.2,rotation:-30", .22)
    return out, js


def _bulles(s, spec, n, t):
    """Des messages en papier, un par info."""
    out, js = "", ""
    for k, txt in enumerate(s["items"]):
        x, y, a = (50, 110, 50)[k], 640 + k * 190, (-3, 2, -2)[k]
        ta = ajuste(txt.upper(), 92, 520)
        lo = P.larg(txt.upper(), ta) + 70
        fond, encre = ((P.CREME, P.ENCRE), (P.ORANGE, P.ENCRE), (P.SAUGE, P.ENCRE) if s["encre"] == P.CREME else (P.ENCRE, P.CREME))[k]
        queue = f'<path d="M{x + 60},{y + 128} l-26,56 l84,-52Z" fill="{fond}" filter="url(#omb)"/>'
        out += f'<g transform="rotate({a},{x + lo / 2},{y + 65})">' + el(
            f"b{n}_{k}", queue + P.ciseaux(x, y, lo, 134, fond) + P.texte(txt.upper(), x + 35, y + 98, ta, "s", encre)) + "</g>"
        js += pose(f"b{n}_{k}", t + .5 + k * .55, "scale:.1,rotation:-20", .4)
    return out, js


def _deroule(s, spec, n, t):
    lignes = len(s["lignes"])
    svg = P.feuille_deroule(50, 640, 440, 200 + lignes * 72, -5, s["lignes"], s.get("titre_objet", "Le déroulé"), col=132)
    y = 820 + (s.get("entoure", lignes) - 1) * 68
    svg += (f'<g transform="rotate(-5,270,{740 + lignes * 36})">'
            + trait(f"o{n}", f"M70,{y - 24} C76,{y - 74} 466,{y - 76} 474,{y - 28} C474,{y + 30} 86,{y + 32} 66,{y - 34}", ep=12) + "</g>")
    return el(f"f{n}", f'<g transform="translate(-14,-168) scale(1.25)">{svg}</g>'), pose(f"f{n}", t + .25, "y:-900,rotation:20", .5) + trace(f"o{n}", t + 1.5, .5)


def _clap(s, spec, n, t):
    """Le clap se ferme deux fois."""
    x, y, w = 60, 800, 500
    raies = "".join(f'<path d="M{x + 20 + k * 100},{{0}} l50,0 l-30,78 l-50,0Z" fill="{P.CREME}"/>' for k in range(5))
    corps = P.ciseaux(x, y, w, 400, P.ENCRE, 5) + raies.format(y + 6)
    for k, txt in enumerate(s["items"]):
        corps += mots(x + 34, y + 176 + k * 92, txt.upper(), 86, w - 68, (P.CREME, P.ORANGE, P.CREME)[k], "start")
    bras = P.ciseaux(x - 6, y - 92, w + 12, 84, P.ENCRE, 4) + raies.format(y - 89)
    ferme = "".join(f'tl.to("#v{n}",{{rotation:-24,svgOrigin:"{x} {y - 6}",duration:.3}},{a:.2f});'
                    f'tl.to("#v{n}",{{rotation:0,svgOrigin:"{x} {y - 6}",duration:.12,ease:"power3.in"}},{a + .42:.2f});'
                    for a in (t + .6, t + 1.7))
    return (f'<g transform="rotate(-4,300,1000)">{el(f"c{n}", corps + el(f"v{n}", bras))}</g>',
            pose(f"c{n}", t + .2, "x:-650,rotation:-16") + ferme)


def _enveloppe(s, spec, n, t):
    """La lettre sort de l'enveloppe."""
    l1, l2 = s["message"]
    lettre = el(f"l{n}", P.ciseaux(30, -290, 430, 480, P.CREME, 4) + mots(245, -170, l1.upper(), 100, 370)
                + mots(245, -80, l2.upper(), 78, 370) + P.feutre("M90,-48 Q245,-62 400,-50", ep=9))
    return (el(f"v{n}", P.enveloppe(50, 930, 490, 300, lettre)),
            pose(f"v{n}", t + .2, "y:700,rotation:-10") + f'tl.from("#l{n}",{{y:300,duration:.6,ease:"back.out(1.3)"}},{t + .75:.2f});')


OBJETS = {"calendrier": (_calendrier, None), "barre": (_barre, "items"), "traineau": (_traineau, None),
          "cases": (_cases, None), "bulles": (_bulles, "items"), "deroule": (_deroule, "lignes"),
          "clap": (_clap, "items"), "enveloppe": (_enveloppe, "message")}


# ---------------------------------------------------------------- scène, page

def _lisible(s):
    return f"{s['title']} {s['body']} {' '.join(s.get('items', []))}".replace("**", "").split()


def duree(s):
    """Le temps de lire, jamais moins que celui du geste."""
    return max(4.6 if s["objet"] == "barre" else 3.4, s.get("duree", 0), round(1.3 + len(_lisible(s)) * .16, 1))


def scene(spec, s, n, t, client):
    """Le SVG d'une scène et son animation. Lève ValueError si un texte ne tient pas."""
    P.R.seed(f"{spec['slug']}-{n}")
    fond = s.get("fond") or CHARTES[client]["fonds"][n % 4]
    b1, b2, etiq, _ = P._couleurs(fond)
    if fond == "sauge":             # deux bandes sombres et accent ressortent mieux sur le vert d'eau
        b1 = (P.ENCRE, P.CREME)
    svg, js = OBJETS[s["objet"]][0](dict(s, encre=P.CREME if fond == "encre" else P.ENCRE), spec, n, t)
    x, bas, h = s.get("place", (545 if client == "otea-production" else 500, 1330, 700))
    qui = f'<g id="q{n}">{el(f"w{n}", P.perso(client, s["photo"], x, bas, h))}</g>'
    if s.get("flash"):
        fx, fy = s["flash"]
        pts = [(fx + (150 if k % 2 else 52) * math.cos(k * .3927), fy + (150 if k % 2 else 52)
                * math.sin(k * .3927)) for k in range(16)]
        qui += el(f"z{n}", f'<path d="{P._d(pts)}" fill="#FFFFFF" filter="url(#omb)"/>')
        js += f'tl.set("#z{n}",{{opacity:0}},0);' + "".join(
            f'tl.set("#z{n}",{{opacity:1}},{a:.2f});tl.fromTo("#z{n}",{{scale:.3,transformOrigin:"50% 50%"}},{{scale:1.15,'
            f'duration:.16}},{a:.2f});tl.set("#z{n}",{{opacity:0}},{a + .24:.2f});' for a in (t + 1.3, t + 2.2))
    fibre = P._dechire([(-40, 1300), (W + 40, 1262), (W + 40, H + 60), (-40, H + 60)], 9)
    papier, encre = (P.CREME, P.ENCRE) if fond == "encre" else (P.ENCRE, P.CREME)
    bas_svg = (f'<g filter="url(#omb)"><path d="{P._d([(a, b - 12) for a, b in fibre])}" fill="{P.CREME}"/>'
               f'<path d="{P._d(fibre)}" fill="{papier}"/></g>')
    # `corps` contrôle le débordement sur la hauteur d'un carrousel : on le décale, il refuse au-delà de y = 1610
    bas_svg += f'<g transform="translate(0,300)">{P.corps(s["body"], 70, 1100, 930, encre, 50)}</g>'
    titres = [el(f"t{n}_{k}", P.bande(l, 56 + 40 * k, 336 + k * 140, 136, *c, r))
              for k, (l, c, r) in enumerate(zip(s["title"].split("\n"), (b1, b2), (-2, 1)))]
    kick = el(f"g{n}", P.bande(s["kicker"], 60, 262, 62, *etiq, -2, mini=46)) if s.get("kicker") else ""
    bord = P._d(P._dechire([(-60, -14), (W + 60, -14), (W + 60, H + 80), (-60, H + 80)], 10))
    d = duree(s)
    svg = el(f"j{n}", svg)
    js = (pose(f"q{n}", t + .12, "x:640,rotation:10", .5)
          + f'tl.to("#w{n}",{{keyframes:{{rotation:[0,-1.8,1.4,-1.2,0],y:[0,-9,0,-7,0]}},svgOrigin:"{x + h * .35:.0f} {bas}",'
          f'duration:{d - .6:.1f},ease:"none"}},{t + .6:.2f});'
          + f'tl.to("#j{n}",{{keyframes:{{rotation:[0,.9,-.8,.7,0]}},svgOrigin:"300 1000",duration:{d:.1f},ease:"none"}},{t:.2f});' + js
          + (pose(f"g{n}", t + .1, "x:-500", .3) if n and kick else ""))
    if n:                           # la première scène est entière dès l'image 0, les suivantes se posent dessus
        js = (f'tl.fromTo("#s{n}",{{y:{H + 40},rotation:2}},{{y:0,rotation:0,duration:.38,ease:"power3.out"}},{t:.2f});'
              + "".join(pose(f"t{n}_{k}", t + .25 + k * .16, "x:-900,rotation:-6", .34) for k in range(len(titres))) + js)
    else:
        js = "".join(f'tl.fromTo("#t0_{k}",{{rotation:{r},transformOrigin:"0% 50%"}},{{rotation:0,duration:.5,ease:"elastic.out(1,.4)"}},{k * .12});'
                     for k, r in enumerate((-4, 4)[:len(titres)])) + js
    film = el(f"f_{n}", f'<g transform="translate({-n * 700},180)">{P.pellicule(0)}</g>')
    js += f'tl.to("#f_{n}",{{x:-900,duration:{d + .4:.1f},ease:"none"}},{t:.2f});'
    corps = (f'<path d="{bord}" fill="{P.FONDS[fond]}" filter="url(#omb)"/>{film}'
             + (qui + svg if s.get("devant", True) else svg + qui) + bas_svg + "".join(titres) + kick)
    return corps, js


def credit(spec, banque):
    return credits.ligne_credit([banque[s["photo"]] for s in spec["scenes"] if s["photo"] in banque])


def composer(spec, theme):
    client, t, svgs, js = spec["client"], 0.0, "", ""
    for n, s in enumerate(spec["scenes"]):
        corps, anim = scene(spec, s, n, t, client)
        svgs += (f'<svg id="s{n}" viewBox="0 0 {W} {H}" width="{W}" height="{H}" style="z-index:{n + 1}">{corps}</svg>')
        js += anim
        t += duree(s)
    c = CHARTES[client]
    ligne = credit(spec, P.banque(theme))
    if ligne:                       # crédit lisible toute la durée, au-dessus de l'interface d'Instagram
        svgs += (f'<svg viewBox="0 0 {W} 60" width="{W}" height="60" style="z-index:60;top:1640px">'
                 f'<rect x="60" y="6" width="{P.larg(ligne, 28, "b") + 28:.0f}" height="44" fill="{P.CREME}"/>'
                 f'{P.texte(ligne, 74, 38, 28, "b")}</svg>')
    return (svgs + "").replace(P.ORANGE, c["accent"]).replace("#C94600", c["sombre"]), js, round(t, 2)


def page(spec, theme):
    svgs, js, total = composer(spec, theme)
    faces = "".join(f"@font-face{{font-family:{k};src:url({P._data(str(P.ROOT / 'fonts' / f), 'font/ttf')})}}.{k}{{font-family:{k}}}"
                    for k, f in P.POLICES.items())
    grain = P._data(str(P.ROOT / "assets/papier/grain.jpg"), "image/jpeg")
    return (f'<!doctype html><html lang="fr"><head><meta charset="UTF-8"><meta name="viewport" content="width={W}, height={H}">'
            f'<style>{faces}body{{margin:0}}#root{{position:relative;width:{W}px;height:{H}px;overflow:hidden}}'
            f'#root svg{{position:absolute;left:0;top:0;overflow:visible}}#g{{position:absolute;inset:0;z-index:70;'
            f'background:url({grain});mix-blend-mode:multiply}}</style><script src="gsap.min.js"></script></head><body>'
            f'<div id="root" data-composition-id="main" data-start="0" data-width="{W}" data-height="{H}" data-duration="{total}">'
            f'<svg width="0" height="0"><defs><filter id="omb" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="2" '
            f'dy="3" stdDeviation="2" flood-opacity=".32"/><feDropShadow dx="7" dy="13" stdDeviation="12" flood-opacity=".3"/>'
            f'</filter></defs></svg>{svgs}<div id="g"></div></div><script>const tl=gsap.timeline({{paused:true}});{js}'
            f'window.__timelines=window.__timelines||{{}};window.__timelines["main"]=tl;</script></body></html>'), total


# ---------------------------------------------------------------- contrôle

def valider(spec, themes):
    """Les erreurs d'un spec. Liste vide quand tout est bon."""
    errs = [f"champ manquant : {c}" for c in ("client", "slug", "date_time", "scenes") if not spec.get(c)]
    if errs:
        return errs
    if spec["client"] not in CHARTES:
        return [f"client « {spec['client']} » : pas de charte dans scripts/mini_story.py"]
    fort = bool(spec.get("temps_fort"))
    if fort and not AVANCE[1] <= (j := jours_avant(spec)) <= AVANCE[0]:
        errs.append(f"sortie à J-{j} du temps fort {spec['temps_fort']} : elle doit tomber entre J-{AVANCE[0]} et J-{AVANCE[1]}")
    banque, vues = P.banque(themes[spec["client"]]), []
    if not (2 if fort else 1) <= len(spec["scenes"]) <= 4:
        errs.append("deux à quatre scènes, ou une seule pour une story du jour")
    for n, s in enumerate(spec["scenes"], 1):
        manque = [c for c in ("objet", "photo", "title", "body") if not s.get(c)]
        if manque or s["objet"] not in OBJETS:
            errs.append(f"scène {n} : manque {', '.join(manque) or 'un objet connu (' + ', '.join(OBJETS) + ')'}")
            continue
        if s["objet"] == "calendrier" and not fort:
            errs.append(f"scène {n} : le calendrier demande un temps_fort")
        requis = OBJETS[s["objet"]][1]
        if requis and not s.get(requis):
            errs.append(f"scène {n} : champ manquant : {requis}")
        if len(s.get("items", [])) > 3 or len(s["title"].split("\n")) > 2:
            errs.append(f"scène {n} : trois items et deux lignes de titre au maximum")
        photo = banque.get(s["photo"])
        if not photo or not P.chemin_decoupe(spec["client"], s["photo"]).exists():
            errs.append(f"scène {n} : photo « {s['photo']} » absente du manifeste ou pas découpée")
        elif photo.get("accord_a_obtenir"):
            errs.append(f"scène {n} : photo « {s['photo']} » : accord de la personne à obtenir")
        if s["photo"] in vues:
            errs.append(f"scène {n} : photo « {s['photo']} » déjà vue dans cette story")
        vues.append(s["photo"])
        brut = json.dumps({k: v for k, v in s.items() if k not in ("place", "flash", "lignes", "items", "message")}, ensure_ascii=False) \
            + " ".join(s.get("items", []) + s.get("message", []) + [m for li in s.get("lignes", []) for m in li])
        if "[" in brut or re.search("[—–]|--", brut):
            errs.append(f"scène {n} : crochet ou tiret long dans un texte publié")
        if s["body"].count("**") % 2 or len(_lisible(s)) > 34:
            errs.append(f"scène {n} : ** non refermé, ou plus de 34 mots à lire")
    if not errs:
        try:                        # mesure tous les textes, sans Chrome
            composer(spec, themes[spec["client"]])
        except ValueError as exc:
            errs.append(str(exc))
    return errs


def ecrire_page(spec, theme, dossier):
    dossier.mkdir(parents=True, exist_ok=True)
    html, total = page(spec, theme)
    (dossier / "index.html").write_text(html, encoding="utf-8")
    shutil.copy(P.ROOT / "assets/gsap/gsap.min.js", dossier / "gsap.min.js")
    return total


def rendre(spec, theme, sortie):
    env = dict(os.environ, PRODUCER_BROWSER_GPU_MODE="hardware")
    with tempfile.TemporaryDirectory() as tmp:
        total = ecrire_page(spec, theme, Path(tmp) / "p")
        brut = Path(tmp) / "brut.mp4"
        subprocess.run(["npx", "--no-install", "hyperframes", "render", str(Path(tmp) / "p"), "--fps", str(FPS), "--quality", "high",
                        "-o", str(brut)], check=True, capture_output=True, env=env, timeout=900)
        sortie.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(brut), "-r", "24", "-an", "-c:v", "libx264", "-crf", "19", "-preset",
                        "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(sortie)], check=True)
    return total


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("spec", type=Path)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--page", type=Path)
    a = ap.parse_args()
    spec = json.loads(a.spec.read_text(encoding="utf-8"))
    themes = json.loads((P.ROOT / "scripts/themes.json").read_text(encoding="utf-8"))
    errs = valider(spec, themes)
    if errs:
        sys.exit("\n".join(f"✗ {e}" for e in errs))
    theme = themes[spec["client"]]
    if a.page:
        print(ecrire_page(spec, theme, a.page))
    elif not a.check:
        sortie = P.ROOT / "medias" / spec["client"] / "mini-stories" / f"{spec['slug']}.mp4"
        print(f"✓ {sortie.relative_to(P.ROOT)} ({rendre(spec, theme, sortie)} s)")
    quand = f"J-{jours_avant(spec)}" if spec.get("temps_fort") else "story du jour"
    print(f"✓ {spec['slug']} : {quand} ; {credit(spec, P.banque(theme)) or 'aucun crédit photo'}")


if __name__ == "__main__":
    main()
