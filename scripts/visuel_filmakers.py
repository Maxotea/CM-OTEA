#!/usr/bin/env python3
"""Visuels d'Otea Filmakers, style choisi par Maxime le 02/01/2027 : toujours une vraie photo, jamais une carte de texte.

    python3 scripts/visuel_filmakers.py visuels/otea-filmakers/<slug>.json [--check]   # rend medias/otea-filmakers/visuels/<slug>.jpg

couverture : un mot géant jaune passe DERRIÈRE la personne (couvertures de Reels, 1080x1920, tout tient dans le 3:4 de la grille).
pellicule  : la photo dans une bande de film, entourée au crayon, une note courte (photos seules 1080x1350, stories 1080x1920).
Mac seulement : Chrome, et Vision (scripts/detourer.swift) pour la couverture.
"""
import argparse
import html
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import carrousel_papier as P  # noqa: E402

ROOT, JAUNE, NOIR, BLANC = P.ROOT, "#F2E600", "#08080A", "#F3F2EE"
POLICE = next((ROOT / "fonts/sofia-sans").glob("*ondensed*talic*.ttf"))
FORMATS = {"couverture": {"couverture": (1080, 1920)}, "pellicule": {"post": (1080, 1350), "story": (1080, 1920)}}


def taille(spec):
    return FORMATS[spec["type"]].get(spec.get("format", "couverture" if spec["type"] == "couverture" else "post"))


def valider(spec):
    if spec.get("type") not in FORMATS:
        return ["type : couverture ou pellicule"]
    errs = [f"champ manquant : {c}" for c in ("slug", "photo", "texte") + (("voisines", "cercle") if spec["type"] == "pellicule" else ())
            if not spec.get(c)]
    if errs:
        return errs
    if not taille(spec):
        errs.append(f"format inconnu : {spec['format']}")
    textes = spec["texte"] + " " + spec.get("lieu", "") + " " + spec.get("credit", "")
    if re.search(r"[—–\[\]]", textes):
        errs.append("crochet ou tiret long dans un texte publié")
    if spec["type"] == "couverture" and (" " in spec["texte"].strip() or len(spec["texte"]) > 10):
        errs.append("couverture : un seul mot, 10 lettres au plus")
    if spec["type"] == "pellicule" and len(spec["texte"]) > 16:
        errs.append("pellicule : note de 16 signes au plus")
    for p in [spec["photo"], *spec.get("voisines", [])]:
        if not (ROOT / p).exists():
            errs.append(f"photo introuvable : {p}")
    if spec["type"] == "pellicule" and (len(spec["voisines"]) != 2 or len(spec["cercle"]) != 4):
        errs.append("pellicule : deux voisines, et cercle [x, y, rx, ry] en fraction de la photo")
    return errs


def _photo(src, x, y, w, h, filtre, pos="50% 50%"):
    return (f'<img src="{src}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;object-position:{pos};filter:{filtre}">')


def _texte(txt, style, large):
    """`large` = largeur maximale : le script de la page réduit le texte jusqu'à ce qu'il tienne."""
    return f'<div class="t" data-l="{large}" style="{style}">{html.escape(txt)}</div>'


def page(spec, decoupe=None):
    W, H = taille(spec)
    src, pos = (ROOT / spec["photo"]).as_uri(), spec.get("cadrage", "50% 50%")
    logo = (ROOT / "assets/logos/otea-filmakers-blanc.png").as_uri()
    if spec["type"] == "couverture":
        bas = (H - 1440) // 2                                  # marge hors grille 3:4
        corps = (_photo(src, 0, 0, W, H, "brightness(.62) saturate(.8)", pos)
                 + _texte(spec["texte"].upper(), f"left:0;width:{W}px;text-align:center;top:{spec.get('hauteur', .33) * H:.0f}px;"
                          f"font-size:520px;color:{JAUNE}", W - 70)
                 + _photo(Path(decoupe).as_uri(), 0, 0, W, H, "contrast(1.05) brightness(1.04)", pos)
                 + f'<div style="inset:0;background:linear-gradient(#0000 62%,{NOIR}e6 88%)"></div>'
                 + _texte(spec.get("lieu", "").upper(), f"left:64px;bottom:{bas + 64}px;font-size:84px;color:{BLANC}", 560)
                 + f'<img src="{logo}" style="right:56px;bottom:{bas + 58}px;height:84px">')
    else:
        x, w, h = 84, W - 168, 1060 if H == 1350 else 1240
        y = (H - h) // 2
        perfs = "".join(f'<rect x="{a}" y="{b}" width="26" height="38" rx="6" fill="{BLANC}" opacity=".9"/>'
                        for a in (14, W - 40) for b in range(-10, H, 84))
        sombre = "brightness(.5) saturate(.7)"
        cx, cy, rx, ry = (v * m for v, m in zip(spec["cercle"], (w, h, w, h)))
        cx, cy = cx + x, cy + y
        crayon = (f"M{cx + rx * .35:.0f} {cy - ry * 1.08:.0f} C{cx - rx * .9:.0f} {cy - ry * 1.15:.0f} {cx - rx * 1.35:.0f} {cy - ry * .1:.0f} "
                  f"{cx - rx * .95:.0f} {cy + ry * .55:.0f} C{cx - rx * .55:.0f} {cy + ry * 1.2:.0f} {cx + rx * .75:.0f} {cy + ry * 1.12:.0f} "
                  f"{cx + rx * 1.02:.0f} {cy + ry * .3:.0f} C{cx + rx * 1.25:.0f} {cy - ry * .5:.0f} {cx + rx * .5:.0f} {cy - ry * 1.1:.0f} "
                  f"{cx - rx * .25:.0f} {cy - ry * .93:.0f}")
        haut, dessous = ((ROOT / v).as_uri() for v in spec["voisines"])
        droite = spec.get("note") == "droite"
        bord = f'font-family="Menlo,monospace" font-size="17" letter-spacing="3" fill="{JAUNE}"'
        corps = (_photo(haut, x, y - 24 - h, w, h, sombre) + _photo(src, x, y, w, h, "contrast(1.05)", pos) + _photo(dessous, x, y + h + 24, w, h, sombre)
                 + f'<div style="left:{x}px;top:{y + h - 300}px;width:{w}px;height:300px;background:linear-gradient(#0000,{NOIR}b0)"></div>'
                 + f'<svg width="{W}" height="{H}">{perfs}<text {bord} transform="translate(68 {H * .55:.0f}) rotate(-90)">OTEA FILMAKERS</text>'
                 f'<text {bord} transform="translate({W - 68} {H * .46:.0f}) rotate(90)">{html.escape(spec.get("lieu", "").upper())}</text>'
                 f'<filter id="c" x="-20%" y="-20%" width="140%" height="140%"><feTurbulence baseFrequency=".035" numOctaves="3" seed="4"/>'
                 f'<feDisplacementMap in="SourceGraphic" scale="11"/></filter><path filter="url(#c)" d="{crayon}" fill="none" stroke="{JAUNE}" '
                 f'stroke-width="11" stroke-linecap="round"/></svg>'
                 + _texte(spec["texte"].upper(), f"{'right' if droite else 'left'}:{x + 34}px;bottom:{H - y - h + 40}px;font-size:132px;color:{JAUNE};"
                          f"transform:rotate(-4deg);transform-origin:{'right' if droite else 'left'} bottom", 600)
                 + f'<img src="{logo}" style="{"left" if droite else "right"}:{x + 28}px;bottom:{H - y - h + 34}px;height:66px">'
                 + (_texte(spec["credit"], f"{'left' if droite else 'right'}:{x + 28}px;top:{y + 22}px;font-size:30px;color:{BLANC};font-weight:600", 500)
                    if spec.get("credit") else ""))
    return (f'<!doctype html><meta charset="utf-8"><style>@font-face{{font-family:S;src:url({POLICE.as_uri()});font-weight:1 1000;font-style:italic}}'
            f'*{{margin:0;box-sizing:border-box}}body{{width:{W}px;height:{H}px;overflow:hidden;background:{NOIR}}}body>*{{position:absolute}}'
            f'img[style*=object]{{object-fit:cover}}svg{{left:0;top:0}}.t{{font:italic 900 10px/.8 S;white-space:nowrap}}</style><body>{corps}'
            '<script>document.fonts.load("italic 900 99px S").then(()=>document.querySelectorAll(".t").forEach(e=>{const r=document.createRange();'
            'r.selectNodeContents(e);const o=e.style.transform;e.style.transform="none";const l=r.getBoundingClientRect().width;'
            'if(l>+e.dataset.l)e.style.fontSize=parseFloat(e.style.fontSize)*e.dataset.l/l+"px";e.style.transform=o}))</script>')


def rendre(spec, sortie):
    W, H = taille(spec)
    with tempfile.TemporaryDirectory() as tmp:
        dec = Path(tmp) / "d.png"
        if spec["type"] == "couverture":
            subprocess.run(["swift", str(ROOT / "scripts/detourer.swift"), str(ROOT / spec["photo"]), str(dec)]
                           + ([spec["sujets"]] if spec.get("sujets") else []), check=True, capture_output=True)
        (Path(tmp) / "p.html").write_text(page(spec, dec), encoding="utf-8")
        subprocess.run([P._chrome(), "--headless=new", "--hide-scrollbars", "--allow-file-access-from-files", "--virtual-time-budget=3000",
                        f"--window-size={W},{H}", f"--screenshot={tmp}/p.png", f"file://{tmp}/p.html"], check=True, capture_output=True, timeout=120)
        sortie.parent.mkdir(parents=True, exist_ok=True)
        from PIL import Image
        Image.open(f"{tmp}/p.png").convert("RGB").save(sortie, quality=94)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("spec", type=Path, nargs="+")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    for f in a.spec:
        spec = json.loads(f.read_text(encoding="utf-8"))
        errs = valider(spec)
        if errs:
            sys.exit("\n".join(f"✗ {f.name} : {e}" for e in errs))
        if not a.check:
            sortie = ROOT / "medias/otea-filmakers/visuels" / f"{spec['slug']}.jpg"
            rendre(spec, sortie)
            print(f"✓ {sortie.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
