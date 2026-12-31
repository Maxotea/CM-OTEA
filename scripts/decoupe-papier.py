#!/usr/bin/env python3
"""Découpe une vraie photo pour le style « papier » : sujet détouré, noir et blanc, liseré de ciseaux.

    python3 scripts/decoupe-papier.py otea-production 26 ~/CM-OTEA/medias/otea-production/HOME-SANFAUTE-….jpg
    python3 scripts/decoupe-papier.py otea-production 17 photo.jpg --sujets 1    # une seule personne
    python3 scripts/decoupe-papier.py otea-production 20 photo.jpg --tirage      # photo entière, en couleur

La clé est celle du manifeste photos/<client>.json. Sortie : assets/decoupes/<client>/<clé>.webp, lue par
scripts/carrousel_papier.py. Mac seulement (détection de sujet d'Apple, macOS 14+) : la découpe est
versionnée, le robot GitHub n'a donc jamais à la refaire. Toujours regarder le résultat : un profil en
contre-jour peut perdre un bout de nez.
"""
import argparse
import subprocess
import tempfile
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
HAUTEUR, BORD, MARGE = 1300, 17, 40


def decouper(photo, sortie, sujets=None):
    with tempfile.TemporaryDirectory() as tmp:
        brut = Path(tmp) / "brut.png"
        subprocess.run(["swift", str(ROOT / "scripts/detourer.swift"), str(photo), str(brut)]
                       + ([sujets] if sujets else []), check=True)
        im = Image.open(brut).convert("RGBA")
    im = im.crop(im.getchannel("A").getbbox())
    im = im.resize((round(im.width * HAUTEUR / im.height), HAUTEUR), Image.LANCZOS)
    a = cv2.copyMakeBorder(np.array(im), *(MARGE,) * 4, cv2.BORDER_CONSTANT)
    alpha = a[..., 3].astype(float) / 255
    gris = cv2.cvtColor(a[..., :3], cv2.COLOR_RGB2GRAY).astype(float)
    bas, haut = np.percentile(gris[alpha > .9], [1, 98])
    gris = np.clip((gris - bas) / (haut - bas), 0, 1) ** .82 * 255
    masque = cv2.dilate((alpha > .5).astype(np.uint8) * 255,
                        cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * BORD + 1,) * 2))
    masque = cv2.morphologyEx(masque, cv2.MORPH_CLOSE, np.ones((31, 31), np.uint8))
    papier = np.zeros_like(masque)
    for c in cv2.findContours(masque, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]:
        if cv2.contourArea(c) > 4000:
            cv2.fillPoly(papier, [cv2.approxPolyDP(c, 3.2, True)], 255, cv2.LINE_AA)
    k = alpha[..., None]
    rgb = np.repeat(gris[..., None], 3, 2) * k + 241 * (1 - k)
    sortie.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(np.dstack([rgb, np.maximum(papier, alpha * 255)]).astype(np.uint8)).save(sortie, quality=88)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("client")
    ap.add_argument("cle", help="clé de la photo dans photos/<client>.json")
    ap.add_argument("photo", type=Path)
    ap.add_argument("--sujets", help="numéros des sujets à garder, ex. 1,2 (tous par défaut)")
    ap.add_argument("--tirage", action="store_true", help="garde la photo entière en couleur (objet « tirages »)")
    a = ap.parse_args()
    dest = ROOT / "assets/decoupes" / a.client / f"{a.cle}{'-tirage' if a.tirage else ''}.webp"
    if a.tirage:
        im = ImageOps.exif_transpose(Image.open(a.photo.expanduser())).convert("RGB")
        im.thumbnail((1000, 1000))
        dest.parent.mkdir(parents=True, exist_ok=True)
        im.save(dest, quality=88)
    else:
        decouper(a.photo.expanduser(), dest, a.sujets)
    print(f"✓ {dest.relative_to(ROOT)}")
