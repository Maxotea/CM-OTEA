---
name: bilan-en-pages
description: Rend tout bilan, review, point d'étape, business plan, prévisionnel ou benchmark destiné à Maxime sous forme de présentation en pages (une idée par page, chiffres en grand, repère de progression, mouvement léger) au lieu d'un long texte dans la conversation. Utilise ce skill dès que la réponse à Maxime serait une analyse de plus d'une vingtaine de lignes, bilan de mi-parcours, plan 90 jours, revue de la semaine ou du mois, comparatif d'outils, prévisionnel client, business plan, audit, même s'il ne demande pas explicitement une présentation. Ne l'utilise pas pour une réponse courte, un mail, une légende ou le compte rendu d'une routine de quelques lignes.
---

# Bilan en pages : une présentation, pas un pavé

## Pourquoi

Demande de Maxime du 4 décembre 2026, après un bilan de mi-parcours rendu en long texte :
« au lieu de me faire des gros pâtés d'écriture, fais-moi un doc beaucoup plus lisible, beaucoup
plus contextuel, avec du motion design, des pages, une présentation où je m'égare pas. Il y a
trop d'infos, je sais que je vais lire en diagonale et je risque de rater des infos. »

Un long message se lit en diagonale. Une page qui ne dit qu'une chose se lit en entier.

## Quand

- Bilan, review, point d'étape, revue du plan 90 jours.
- Business plan, prévisionnel, scénarios chiffrés.
- Benchmark ou comparatif (outils, abonnements, offres).
- Audit, diagnostic, toute analyse qui croise plusieurs sources.

Repère simple : si le texte dépasserait une vingtaine de lignes ou contient plus de trois
chiffres à retenir, c'est une présentation.

## Ce que Maxime reçoit dans la conversation

Trois choses, pas plus :

1. Le verdict en une phrase, avec le chiffre qui compte.
2. Le lien de la présentation.
3. Les questions qui attendent sa réponse (deux ou trois, numérotées).

Tout le reste vit dans les pages. Ne jamais recopier le contenu des pages dans le message.

## Comment construire

Outil : l'artefact de type Slides (appel `Artifact` avec `action: "quickstart"` et
`intent: "slides"`, puis suivre ce que l'outil renvoie). La présentation reste privée : elle
est pour Maxime. Pour un client, on exporte en PDF ou PowerPoint et on dépose sur Google
Drive, jamais de lien Claude.

### La structure

- **10 à 14 pages**, quatre parties au maximum, toujours dans cet ordre : le verdict, l'argent
  ou les chiffres, le terrain (ce qui a marché, ce qui manque), la suite (décisions, questions).
- **Une idée par page.** Le titre dit la conclusion (« Un tiers seulement est sur le compte »),
  pas le sujet (« Trésorerie »).
- **Un seul élément fort par page** : un chiffre géant, une jauge, des barres, un tableau de
  six lignes au plus, trois ou quatre cartes, ou des lignes avec un statut à droite.
- **Un repère de progression sur chaque page** : les traits des parties en haut (la partie en
  cours en orange), le nom de la partie, et « page 4 / 13 » en bas. C'est ce qui évite de se
  perdre.
- **La source et la date en pied de page** (« source Pennylane, 4 décembre 2026 »).
- Les détails et les nuances vont dans les notes de la page, pas sur la page.
- La dernière partie sépare toujours « ce qui est décidé » et « ce qui reste à trancher ».

### Le mouvement

- À l'arrivée sur une page, les blocs montent l'un après l'autre (une demi-seconde, environ
  un dixième de seconde d'écart), la page entière est affichée en une seconde.
- Les jauges et les barres se remplissent.
- Rien ne clignote, rien ne tourne en boucle à côté d'un texte.

### Le style

- Charte OTEA : orange `#FF5800`, noir chaud `#16130F`, papier `#FAF6F0`. Sur fond clair, le
  texte orange passe en `#C84400` pour rester lisible.
- Fond clair pour le courant, fond sombre pour la couverture et les décisions, une seule page
  orange : le verdict.
- Titres en Space Grotesk, texte en Inter. Aucun texte sous 24 px sur une page de 1920 px.
- Français, tutoiement, aucun jargon, aucun tiret cadratin ni demi-cadratin.

## Les règles de fond qui ne changent pas

1. **Aucun fait inventé.** Ce qui n'est pas vérifié porte `[à confirmer]` sur la page.
2. **Distinguer facturé et encaissé**, HT et TTC, sur chaque chiffre d'argent.
3. **Avant d'écrire « pas fait » ou « aucun devis parti », chercher dans Gmail.** Une
   proposition peut être partie en PDF par mail sans passer par Pennylane, surtout sur un
   dossier partagé avec Memorem. Erreur commise le 4 décembre 2026 sur l'Agence Béatrice
   Elisabeth : la proposition était partie le 9 novembre.
4. **Les décisions de Maxime prises pendant l'échange entrent tout de suite dans les pages**
   (statut à droite de la ligne concernée), avec leur date.
5. **Une erreur corrigée se dit** : dans la note de la page et dans le message.

## Vérifier avant de rendre

Regarder le rendu des pages qui portent une jauge, des barres ou un tableau : rien ne déborde,
aucun libellé ne passe sur deux lignes par accident, les chiffres du tableau tombent juste
avec le total annoncé.
