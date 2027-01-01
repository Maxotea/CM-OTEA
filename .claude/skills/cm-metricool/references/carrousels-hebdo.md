# Carrousel hebdomadaire — un par semaine, par client

**⛔ Exception : Otea Filmakers, plus jamais de carrousel (Maxime, 28/12/2026).** `scripts/publier.py` les refuse (`SANS_CARROUSEL`).

Depuis août 2026, **chaque autre compte client publie un carrousel par semaine**. C'est le format qui
produit le plus de sauvegardes et de partages — deux signaux qui portent bien plus loin qu'un like,
et les seuls qui font sortir un post de l'audience déjà acquise.

## 1. Le créneau : le mercredi devient carrousel

Le carrousel **remplace** le post feed du mercredi, il ne s'y ajoute pas.

| Jour | Avant | Maintenant |
|---|---|---|
| Lundi | post P2 (actu secteur) | inchangé |
| **Mercredi** | post P1 ou P3 | **carrousel** (pilier selon l'archétype) |
| Vendredi | post P5 ou P4 | inchangé |

Conséquence à retenir : **le volume mensuel ne bouge pas** (12 posts feed), donc le palier vendu est
respecté et la marge est protégée. Ce qui change, c'est la valeur produite par le même slot — un
carrousel se sauvegarde, un post photo se scrolle.

Horaire : celui du compte (18 h en B2C, 12 h en B2B). Si un événement majeur tombe un mercredi,
le carrousel glisse au jeudi plutôt que d'être supprimé — c'est le format qui travaille le plus,
on ne le sacrifie pas.

**Vérifier la cadence réelle du compte avant d'appliquer la règle.** Tous les comptes ne publient
pas le mercredi : La Galerie Immobilière sort ses posts feed le vendredi à 12h30, le carrousel s'y
**ajoute** au lieu de remplacer. C'est acceptable sur un forfait haut de gamme, pas sur un palier
d'entrée où le volume est le mécanisme qui protège la marge. Un coup d'œil au planning du compte
avant le premier carrousel évite de découvrir l'écart après coup.

## 2. Anatomie : 8 slides, jamais plus

L'API Metricool accepte jusqu'à 10 médias (`media01` … `media10`). On plafonne à **8** : au-delà,
le taux de complétion s'effondre et il reste une marge si une slide doit être ajoutée en correction.

| Slide | Rôle | Règle d'écriture |
|---|---|---|
| 1 | **Couverture** | La promesse, en 6 mots maximum, si possible chiffrée. Plus un indice de swipe visible. C'est la seule slide que 100 % de l'audience verra. |
| 2 | **Le problème** | Pourquoi ça compte *pour la cible*, pas pour le client. Une phrase, à la deuxième personne. |
| 3 à 6 | **Le corps** | Une idée par slide. Jamais deux. Un titre court + 20 à 30 mots. |
| 7 | **À retenir** | Le récapitulatif condensé. C'est la slide qui déclenche la sauvegarde — elle doit se suffire à elle-même. |
| 8 | **CTA** | Un seul, celui de l'offre du client. Plus un élément de preuve (note, ancienneté, nombre de clients). |

Format : **1080 × 1350 px (4:5)**. C'est le ratio qui occupe le plus de surface dans le fil.
Marge de sécurité de 90 px sur tous les bords : Instagram rogne les coins sur certains appareils.

### L'accentuation : ce qui fait lire une slide en diagonale

Dans chaque slide, **un à deux groupes de mots passent en gras et en couleur d'accent**. On les
balise `**ainsi**` dans le spec, le moteur s'occupe du reste.

Ce n'est pas de la décoration. Une slide non accentuée se lit entièrement ou pas du tout ; une
slide accentuée se lit en deux temps — l'œil accroche d'abord le mot décisif, puis revient lire
la phrase s'il est intéressé. C'est ce deuxième temps qu'on gagne.

Ce qu'on accentue, dans cet ordre de priorité :

1. **Le chiffre ou la quantité** — « 5 erreurs », « à partir de 48 euros », « toutes les quatre
   semaines », « 4,9 sur 5 ». C'est ce qui rend une affirmation vérifiable.
2. **Le mot qui renverse** — la contre-intuition de la slide : « c'est la peau dessous »,
   « coiffé, pas trempé », « ça remonte en séchant ».
3. **Rien d'autre.** Deux groupes maximum par slide, le script refuse au-delà : tout accentuer
   revient à ne rien accentuer.

Sur la slide CTA, le fond **est** la couleur d'accent : l'accentuation s'y fait au gras seul,
sans changement de couleur, sinon le mot disparaît.

Trois règles de lisibilité qui ne se négocient pas :

- Un contraste texte/fond d'au moins 4,5:1 — la moitié de l'audience lit dehors, en plein soleil.
- Le corps de texte à 44 px minimum sur une base 1080 px de large.
- Pas plus de 40 mots par slide, chiffres compris.

## 3. Les huit archétypes

Chaque carrousel entre dans un de ces moules. Le moule décide de la structure ; le client décide du
contenu. Ne jamais improviser une structure : c'est ce qui fait perdre une heure sur un format qui
doit en coûter vingt minutes.

| # | Archétype | Pilier | Ce qu'il déclenche | Quand l'utiliser |
|---|---|---|---|---|
| A1 | **La méthode en N étapes** | P1 | Sauvegarde | Un process que la cible aimerait reproduire ou comprendre |
| A2 | **Les N erreurs à ne pas faire** | P1 | Sauvegarde + partage | Le plus performant du lot. Une erreur par slide, la correction juste en dessous |
| A3 | **Avant / après commenté** | P5 | Preuve + DM | Trois cas, chacun avec ce qui a été fait et pourquoi |
| A4 | **Mythe contre réalité** | P1/P2 | Commentaires | Cinq idées reçues du secteur, démontées une par slide |
| A5 | **Le guide de choix** | P1/P2 | Sauvegarde + DM | La cible doit décider entre plusieurs options et ne sait pas comment |
| A6 | **Le décryptage chiffré** | P2 | Partage + autorité | Une actualité ou une donnée du secteur, lue pour la cible |
| A7 | **Les coulisses expliquées** | P3 | Attachement | Ce que le client ne voit jamais et qui justifie le prix |
| A8 | **La checklist saisonnière** | P4 | Sauvegarde | Un temps fort approche, la cible a quelque chose à préparer. Le carrousel sort un à deux mois avant le temps fort (J-60 à J-30), jamais la semaine même : publié pendant, il n'est plus actionnable (règle de Maxime, 12/10/2026, `.claude/memories/anticipation-evenements.md`) |

**Rotation conseillée sur un mois** : A2, A1 ou A5, A6 ou A7, A8 ou A3. Ne jamais servir deux fois
le même archétype dans le mois — l'audience le sent avant de savoir le nommer.

## 4. Adapter à la typologie du client

La typologie décide de la **structure de preuve** : ce qu'il faut montrer pour être cru.

| Typologie | Comptes | Ce que la cible veut vérifier | Archétypes prioritaires | Preuve à mettre en slide 8 |
|---|---|---|---|---|
| **Récurrence forte, panier moyen** (barbier, institut, spa) | Le Loft, Gossip | Que ce sera bien fait, et que le lieu lui correspond | A2, A1, A8, A7 | Note et nombre d'avis, ancienneté |
| **Vente unitaire chère, expertise technique** | J Lawson Golf | Que l'expertise est réelle et mesurable | A5, A6, A3 | Donnée mesurée, matériel, méthode |
| **Très forte valeur unitaire, décision longue** | La Galerie Immobilière | Qu'elle ne va pas se tromper sur un engagement lourd | A2, A5, A6, A8 | Biens traités, années d'expérience, secteur maîtrisé |
| **B2B projet** | OTEA Production | Que ça sert un objectif business, pas une envie | A1, A2, A6 | Cas clients, format de collaboration, délai |
| **Personal branding** | Pierre Huiban | Que c'est vrai et que ça se travaille vraiment | A1, A6, A7 | Chronos, volumes, échéance |

## 5. Adapter à la cible

La typologie donne la structure ; **la cible donne la langue**. Quatre curseurs à régler avant
d'écrire une seule slide :

| Curseur | Grand public de proximité | Passionné / initié | Décideur / investisseur |
|---|---|---|---|
| **Jargon** | Aucun. Un mot technique = une explication dans la même slide | Assumé, c'est un signal d'appartenance | Toléré si économique ou juridique, jamais technique |
| **Chiffre** | Concret et vécu (durée, prix, fréquence) | Mesuré (données, écarts, tolérances) | Financier (rendement, coût, délai) |
| **Longueur** | 20 mots par slide, phrases courtes | 30 mots, on peut développer | 25 mots, mais chaque mot engage |
| **CTA** | Réserver, passer, appeler | Prendre rendez-vous, tester | Estimer, échanger, demander |

Trois vérifications avant validation :

1. **Le ton de la fiche client est respecté** — tutoiement ou vouvoiement, émojis ou non.
   Un carrousel qui vouvoie sur un compte qui tutoie se repère à la première slide.
2. **La cible se reconnaît en slide 2.** Si la slide « problème » pourrait s'appliquer à n'importe
   qui, elle ne parle à personne. Elle doit nommer une situation précise.
3. **Les interdits de la fiche sont respectés** — promesses réglementées en esthétique, prix jamais
   inventés, concurrents jamais cités, personnes qui refusent la photo.

## 6. Direction artistique

Chaque compte a sa DA de carrousel, dérivée de son élément de référence Higgsfield et déclarée dans
`scripts/themes.json`. Elle ne se réinvente pas d'une semaine à l'autre : **la régularité visuelle
est ce qui fait reconnaître le compte dans le fil avant même de lire le nom.**

Trois éléments constants sur tous les comptes :

- Le numéro de slide, discret, en bas — l'audience sait où elle en est.
- L'indice de swipe sur la couverture uniquement.
- Une slide de CTA visuellement distincte des autres (fond inversé) : c'est ce qui la fait lire.

Les slides sont **typographiques**, pas photographiques. C'est délibéré : ça se produit en secondes
avec `scripts/carrousel.py`, ça reste lisible, et ça n'épuise pas la banque photos, qui reste
réservée aux posts simples et aux reels. Une photo réelle peut s'insérer en couverture quand elle
existe et sert le sujet — jamais une photo IA présentée comme un résultat client.

### Le style « educatif » (Otea Filmakers, 08/11/2026)

**Arrêté pour Filmakers le 28/12/2026 : ce compte ne publie plus de carrousel.**

Pour les séries pédagogiques de Filmakers (programme `plans/otea/2026-11-filmakers-educatif.md`), un
spec peut porter `"style": "educatif"`. Le rendu passe alors par `scripts/carrousel_educatif.py` : chaque
slide est posée comme l'écran d'une caméra (repères de viseur, « REC » sur la couverture, mentions
techniques en Space Mono, barre de progression et compteur en bas, grain 18). Six gabarits, un par
slide : `couverture`, `chapitre` (numéro géant en filigrane, champ `numero`), `chiffre` (`chiffre` et
`legende`), `liste` (`items`, 2 à 5), `duel` (`gauche` et `droite`, chacun `label` et `texte`), `cta`
(fond inversé). Première slide couverture, dernière slide cta. Les champs `serie` et `mention` du spec
remplacent ceux du bloc `educatif` du thème.

Typographique par construction : pas de champ `photo`, les images de compétition restent aux reels et
aux stories. Tout le reste de la doctrine s'applique : 8 slides, 40 mots, deux accents `**ainsi**`,
aucun crochet, aucun tiret cadratin, un texte qui déborde fait échouer le rendu. Mêmes sorties
(slides, `caption.txt`, `manifest.json` avec `style`), même planification par `publier.py`.

### Le style « papier » (OTEA Production, 31/12/2026)

**Depuis le 01/01/2027, il vaut pour tout le compte OTEA Production** : carrousels, posts à une image
(`"format": "affiche"`, une slide) et stories (`scripts/mini_story.py`). Détail dans `clients/otea-production.md`.

Adopté par Maxime le 31/12/2026 : l'ancien rendu montrait trop de texte. C'est le style par défaut du
compte (`"style": "papier"` dans `themes.json`), rendu par `scripts/carrousel_papier.py`. Modèle :
`carrousels/otea-production/2027-01-06-erreurs-captation-seminaire.json`.

- **Une idée, un visuel** : chaque slide montre sa phrase avec un objet en papier et une vraie photo
  détourée en noir et blanc. Jamais une slide de texte seul, jamais d'image générée, jamais deux fois la même photo.
- **Gabarits** : `couverture` (grand `chiffre`), `scene` (`objet` : `calendrier`, `deroule`, `ondes`,
  `tirages`, `invitation`), `reflexes` (4 `items`), `cta`. Titre en une ou deux lignes, séparées par `\n`.
- **Sujet sans objet adapté** : ajouter une fonction dans `SCENES`, plutôt que recycler un objet hors sujet.
- **Nouvelle photo** : la découper sur le Mac avec `python3 scripts/decoupe-papier.py <client> <clé> <original>`,
  puis regarder le résultat (visage, mains, objectif). La découpe est versionnée dans `assets/decoupes/`.
- Le rendu utilise Chrome ; `--check` mesure les textes sans lui.

## 7. Production

```bash
python3 scripts/carrousel.py carrousels/le-loft/2026-08-12-headspa.json
```

Le script lit le spec JSON, rend les slides en PNG dans `medias/<client>/carrousels/<slug>/`, et
écrit la légende à côté. Il refuse un spec de plus de 8 slides ou un texte qui déborde de sa slide —
c'est volontaire : un débordement se corrige à l'écriture, pas à la publication.

Structure d'un spec :

```json
{
  "client": "le-loft",
  "slug": "2026-08-12-erreurs-barbe",
  "archetype": "A2",
  "pilier": "P1",
  "date_time": "2026-08-12T18:00:00",
  "cible": "Homme 25-45 ans, actif La Défense, se rase seul et rate sa barbe",
  "slides": [
    {"kicker": "BARBE", "title": "**5 erreurs** qui ruinent ta barbe", "body": "", "cover": true},
    {"kicker": "ERREUR 1", "title": "Tu tailles sur barbe mouillée",
     "body": "Le poil s'allonge, **ça remonte en séchant**, et tu perds 5 mm."}
  ],
  "caption": "…",
  "hashtags": ["#barbierputeaux", "…"]
}
```

## 8. Planification Metricool

Un carrousel = **un seul appel `schedule_post`** avec les slides dans `media01` … `media08`,
**dans l'ordre**. L'ordre des paramètres est l'ordre d'affichage : une inversion se voit et se
corrige en supprimant/recréant le post.

⚠️ Le code action `bulk_schedule_posts` **ne gère pas les médias** — il ne convient pas aux
carrousels. Passer par `schedule_post` unitaire.

Séquence complète :

0. **Supprimer le post feed déjà planifié ce mercredi-là.** Le carrousel le remplace ; le laisser
   ferait deux publications le même jour et dépasserait le palier. Si ce post était déjà validé par
   le client, décaler le carrousel au jeudi plutôt que de toucher à ce qu'il a validé.
1. Rendre les slides (`scripts/carrousel.py`).
2. Les héberger sur URL publique (pipeline `media_upload` → URL cloudfront, comme pour les stories).
3. `schedule_post` : `blogId`, réseaux du compte, `type: POST`, `media01`…`media0N`, `draft: true`,
   `autoPublish: false`, texte = légende.
4. Corriger le décalage de fuseau avec `bulk_update_post_times` (le bug +7 h s'applique aussi aux
   carrousels), puis **re-verrouiller le brouillon avec `bulk_set_draft`** — la correction fait
   sauter le statut.
5. Vérifier via `list_scheduled_posts` que le post existe, à la bonne heure, avec le bon nombre de
   médias. `hasMedia` est trompeur : contrôler avec `get_post_raw` en cas de doute.

Rappel des limites déjà mesurées : Zapier rate-limite après ~6 créations — procéder par vagues avec
une pause d'environ 90 secondes, et vérifier `resolvedParams.blogId.label` à chaque création, le
résolveur se trompant régulièrement de compte.

## 9. Checklist avant de livrer un carrousel

- [ ] 8 slides maximum, ordre vérifié après upload
- [ ] La couverture tient sa promesse — ce qui est annoncé est bien livré à l'intérieur
- [ ] Une seule idée par slide
- [ ] **Une à deux accentuations par slide**, portant le chiffre ou le mot qui renverse
- [ ] Slide 7 lisible seule (c'est elle qu'on sauvegarde)
- [ ] Un seul CTA, et il pointe vers l'offre du client
- [ ] Ton, interdits et vocabulaire conformes à la fiche client
- [ ] Aucun prix, aucune date, aucun chiffre non vérifié — recherche web pour tout ce qui est daté
- [ ] Archétype différent de ceux des trois semaines précédentes
- [ ] Contraste et taille de texte vérifiés sur l'aperçu, pas seulement dans le spec

## 10. Ce qu'on mesure

Le carrousel ne se juge ni au like ni à la portée. Trois chiffres, relevés dans Metricool au
reporting mensuel :

| Métrique | Ce qu'elle dit | Repère |
|---|---|---|
| **Sauvegardes** | Le contenu a une valeur d'usage | La métrique reine du format |
| **Partages** | Il a une valeur sociale | Signal de portée le plus fort |
| **Taux de complétion** (vues dernière slide ÷ vues 1re) | La promesse de couverture était honnête | Sous 40 %, la couverture sur-promet ou le corps traîne |

Un carrousel qui bat les autres se **recycle** : même structure, sujet voisin, quatre à six semaines
plus tard. C'est le gisement de contenu le moins cher du système.

## 11. Automatisation hebdomadaire

Deux boucles, séparées parce qu'elles n'ont pas les mêmes contraintes.

**La rédaction** — a besoin de jugement et de recherche web (dates, prix, actualité du secteur).
Elle tourne dans une session Claude hebdomadaire : écrire les 6 specs de la semaine suivante,
vérifier les faits, ouvrir une pull request. Une session Claude distante ne peut pas publier :
sa politique réseau bloque `app.metricool.com` et les hébergeurs d'images.

**La publication** — a besoin de réseau, pas de jugement. Elle tourne dans GitHub Actions
(`.github/workflows/carrousels.yml`, chaque lundi), qui n'a aucune restriction d'egress :
rendu des slides, hébergement, planification en brouillon via `scripts/publier.py`.

Attaquer l'API Metricool en direct plutôt que Zapier fait disparaître deux plaies connues :
le décalage horaire de +7 h (artefact de l'intégration Zapier, donc plus de
`bulk_update_post_times` ni de `bulk_set_draft` derrière) et le rate limit à ~6 créations.

Sur l'hébergement, une croyance à corriger : `GET /api/actions/normalize/image/url?url=...`
valide le média mais **ne le recopie pas** sur le CDN de Metricool. Vérifié sur le premier
carrousel réellement planifié — le post conserve les URLs `i.ibb.co` de l'hébergeur. Il faut
donc que l'hébergement reste accessible **jusqu'à la publication effective**, pas seulement le
temps de la planification. C'est le seul point de fragilité externe du système.

Secrets attendus par l'action : `METRICOOL_USER_ID`, `METRICOOL_TOKEN` (plan Advanced
minimum, en-tête `X-Mc-Auth` — jamais `Authorization: Bearer`, c'est un 401) et `IMGBB_API_KEY`.

Metricool exige une URL publique **qui n'expire pas** — une URL signée ou temporaire est ignorée
sans message d'erreur. C'est ce qui disqualifie les liens présignés et impose un hébergeur
d'images. `heberger()` dans `scripts/publier.py` est le seul point de contact : basculer vers un
bucket S3/R2 ne touche que cette fonction.

**Ce qui est vérifié en production** (premier run réussi, La Galerie Immobilière, 06/08/2026) :

- Un carrousel de 8 slides part en un seul appel, les slides arrivent **dans l'ordre**.
- **Aucun décalage horaire** : demandé 18h00, planifié 18h00. Le bug +7h était bien un artefact
  de Zapier — plus besoin de `bulk_update_post_times` ni de `bulk_set_draft`.
- Le post arrive en brouillon, `autoPublish: false`, sur les réseaux du compte.
- `hasMedia` reste trompeur : pour compter réellement les slides, passer par `get_post_raw`
  (paramètres `blog_id` et `post_id`, en serpent — pas `blogId`).

Le garde-fou ne change pas : tout arrive en **brouillon**, et c'est Maxime qui valide dans
Metricool. L'automatisation supprime la manipulation, pas la validation.

⚠️ **Régénérer le token Metricool casse la connexion Zapier.** Zapier stocke l'ancien token :
toutes les actions Metricool passant par lui tombent en erreur — récap hebdo, stories,
lecture des posts programmés, pas seulement les carrousels. Le symptôme est trompeur, Zapier
renvoie un « Code execution hit an error » opaque plutôt qu'un 401 lisible. Après toute
rotation, reconnecter la connexion Metricool dans Zapier, puis vérifier par un
`list_scheduled_posts` sur un compte avant de considérer le système rétabli. Mettre aussi à
jour le secret `METRICOOL_TOKEN` côté GitHub : les deux chemins utilisent le même token.
