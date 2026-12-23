# Higgsfield : les images se font sur le site, pas par le connecteur

**Règle de Maxime, 23/12/2026.** Toute image Higgsfield se génère sur le site
higgsfield.ai. Le connecteur (MCP) ne sert plus à produire des images.

## Pourquoi
L'illimité image du forfait (Ultra 3 000 crédits, pris fin décembre 2026) ne
s'applique que sur le site. Chaque image passée par le connecteur consomme des
crédits : en décembre 2026, environ 65 % des crédits partaient en images. Les
crédits sont gardés pour la vidéo.

## Ce que ça implique à la production
- Pas de `generate_image` ni de `generate_image_batch` par le connecteur.
- Passer par le site : navigateur quand il est disponible, sinon préparer les
  prompts et les références, et Maxime lance sur le site.
- L'illimité ne couvre que certains modèles (au 23/12/2026 : Nano Banana,
  Seedream 4.5, Seedream 5.0 Lite, Kling Image 4.0 2K, Flux.2 Pro 2K).
  Vérifier la liste en cours avant de choisir le modèle ; Seedream 5.5 n'y
  est pas.
- Le connecteur reste utilisé pour la vidéo (i2v des stories, Kling, etc.).

## Artlist
Le forfait Artlist sert uniquement aux musiques et aux vidéos, jamais aux
images (même décision, 23/12/2026).
