# Veille trends quotidienne · Otea Filmakers et OTEA Production

Mise en place le 18/11/2026 à la demande de Maxime : « on va le faire tous les jours ». Avant,
la veille était une étape du lundi, et elle a été sautée : la trend « GTA 5 contre GTA 6 » a été
repérée par Maxime, pas par nous. Tâche planifiée locale : `veille-trends-quotidienne` (7 h 45).

## Les deux comptes et ce qu'une trend doit y devenir

| Compte | blogId | Réseaux visés | Voix | Ce que la trend doit porter |
|---|---|---|---|---|
| Otea Filmakers | 4728418 | Instagram (+ TikTok si le format est photo ou vidéo prête) | « je », tutoiement, B2C athlètes | la course, l'athlète, l'émotion de l'arrivée, le film de sa course |
| OTEA Production | 5733269 | Page LinkedIn + Instagram | « je » et « chez OTEA PRODUCTION, on », **vouvoiement** | la vidéo d'entreprise, mettre les gens à l'aise devant la caméra |

Le LinkedIn branché sur Filmakers est le profil perso de Maxime : n'y rien mettre sans sa demande.

## Où chercher, chaque matin

1. Formats et mèmes de la semaine : TikTok Creative Center, pages « trends this week » (Later, NewEngen,
   SocialPilot, Napoleon Cat), Know Your Meme (entrées récentes), Google Trends France.
2. Sons Reels en hausse (seulement pour un Reel qu'on peut vraiment monter, la musique se pose à la main).
3. Le calendrier des 7 jours : sorties culturelles attendues (jeux, films, séries), fêtes, Black Friday,
   courses HYROX et résultats, événements business (salons, chiffres du marché vidéo).
4. LinkedIn : ce qui tourne dans le fil en France (formats « avant / après », « ce que j'aurais aimé savoir »,
   carrousels), sans copier un post nommé.

Recouper chaque fait cité (date, chiffre, nom) avec deux sources, ou une source officielle.

## Filtre (une trend ne passe que si les quatre sont oui)

1. **Elle se joue maintenant** : pic dans les 72 h, ou date fixe dans les 7 jours.
2. **Elle porte le message du compte sans le tordre** (test Filmakers : un athlète a-t-il envie de la lire ?
   test OTEA : un responsable communication y voit-il la vidéo d'entreprise ?).
3. **On a de quoi la faire vrai** : vraies photos ou vrais rushes, faits vérifiables. Jamais de personne
   générée par IA, jamais de chiffre inventé, jamais de souvenir personnel de Maxime qu'il n'a pas raconté
   (lui demander plutôt la photo ou le fait).
4. **Elle ne vient pas déjà d'être faite** sur le compte (voir le journal ci-dessous).

Pas de trend qui passe le filtre ce jour-là : on ne publie rien, et on le note. Une trend forcée fait
plus de mal qu'un jour sans post.

## Fabrication

- Visuels : photos retouchées de Maxime (`~/Desktop/DOSSIER HYROX/SELECTION GOLD/`, iCloud
  « photo concours selection », Nice dans `~/Pictures/Adobe Lightroom/`) ; cartes Filmakers jaune
  #F2E600 et noir en Inter Black ; cartes OTEA en orange #FF5800 et encre #201E1E, Forma DJR, monogramme.
  Exemple de script : `~/CLAUDE CODE/trends/2026-11-19-gta6/rendu.py`.
- **Texte derrière le sujet** (Maxime, 24/11/2026) : détourer l'athlète pour que le grand texte passe un peu derrière lui, pour la profondeur. Outil `~/CLAUDE CODE/trends/outils/texte_derriere.py` (`masque`, `placer` vise 12 % de texte caché, `derriere`). Un mot court sur une ligne marche le mieux ; jamais de lettre entière cachée ; regarder l'image. En vidéo, masque recalculé à chaque image.
- Hooks : `~/.claude/skills/ig-reel/hookscore.py` (prendre le premier à 70 ou plus) ; légendes :
  `ig-caption/caption.py` (READY) puis `ig-human/detect.py` (PASS). Garder l'espace avant « ? : ! »,
  ne pas reprendre la sortie de `humanize.py` qui l'enlève.
- LinkedIn : jamais de lien dans le texte, Calendly en premier commentaire, ligne « 📅 Un projet vidéo ?
  Le lien de l'appel découverte est en commentaire. »
- Hébergement des médias : Higgsfield `media_upload` puis PUT (`Content-Type` + `If-None-Match: *`) puis
  `media_confirm`, et l'URL cloudfront dans Metricool.
- Français (règles de Maxime, 18/11/2026) : « combien d'HYROX », « un HYROX », « des HYROX », « l'HYROX de Bordeaux », « à l'HYROX de Rome ». Jamais « de HYROX », « le HYROX », « au HYROX », ni « HYROX Bordeaux » au milieu d'une phrase (hashtags exceptés). Chercher `(de|le|du|au|que) HYROX` et `HYROX [A-Z]` dans légendes, cartes et textes alternatifs avant de créer.
- Mode : la tâche planifiée crée en **brouillon** (`draft: true`, `autoPublish: false`) ; seul Maxime, dans
  une conversation, fait passer en publication automatique.

## Journal (le plus récent en haut)

| Date | Trend | Compte | Réseau | Publication | État |
|---|---|---|---|---|---|
| 29/11/2026 | Aucune trend retenue : rien créé. Calendriers relus : Filmakers a un post feed les 29, 30/11 (brouillon, « [CRÉDIT PHOTOGRAPHE] » encore à remplir), 1, 2, 3, 4 et 5/12 (aucun jour libre ; le Reel du mini-jeu, id 443433527, n'apparaît toujours pas dans la liste), OTEA Production les 1, 2 et 4/12 (libres : 29, 30/11, 3 et 5/12) | les deux | | | rien à valider |
| 29/11/2026 | HYROX de Londres, ExCeL, du 2 au 6/12 (page officielle hyrox.com) ; Elite 15 en simple le jeudi 3/12, Elite 15 Doubles le vendredi 4/12 (hommes 18 h 30, femmes 20 h, « subject to change ») | Otea Filmakers | Instagram, Reel | déjà au calendrier : Reel d'annonce du 24/11 (uuid 7945899488570656173) | écartée : déjà faite, et un post par jour jusqu'au 5/12. Idée qui attend Maxime : il est sur place le 4/12, jour des Elite 15 Doubles ; quelques plans de l'arène ce soir-là feraient un Reel à chaud le week-end |
| 29/11/2026 | « We felt the mog across the gym » (Virlo, nouveau sur TikTok, pas encore en Reels) | Otea Filmakers | Instagram, Reel | | écartée : une seule source, la phrase est introuvable ailleurs ; « mog » vient du vocabulaire de la manosphère (NPR, NBC, Dexerto), pas le ton du compte |
| 29/11/2026 | « Pretty Little Liars -A messages », « Teaching him new habits », « Sean O'Pry snapping fingers » (sons Virlo au 26/11) ; « Dear Santa », « Nobody cares what you wear to work » (Later) ; « I feel like I haven't done much this year » (Chatfuel, Later) | les deux | Instagram, Reel | | écartées : une seule source ou déjà écartées les 21 au 28/11 (Noël, playback, série avec personnes connues) ; le récap mois par mois attend toujours les photos de Maxime |
| 29/11/2026 | Spotify Wrapped 2026 : toujours aucune annonce de Spotify (prédiction mercredi 2/12, Official Charts, Techloy ; NewsNation : « probablement cette semaine ») ; Cyber Monday le 30/11 ; LinkedIn : aucun format daté de décembre (documents et carrousels toujours en tête, Socialinsider) | les deux | | | écartées : date non confirmée, Black Friday déjà fait le 27/11, rien de daté. Wrapped attend toujours les vrais chiffres 2026 de Maxime |
| 28/11/2026 | Aucune trend retenue : rien créé. Calendriers relus : Filmakers a un post feed les 29, 30/11 (brouillon, « [CRÉDIT PHOTOGRAPHE] » encore à remplir), 1, 2, 3, 4 et 5/12 (libre : 28 ; le Reel du mini-jeu, id 443433527, n'apparaît toujours pas dans la liste), OTEA Production les 1, 2 et 4/12 (libres : 28, 29, 30/11, 3 et 5/12) | les deux | | | rien à valider |
| 28/11/2026 | « Nobody cares what you wear to... » (texte « personne ne regarde ta tenue à [niche] », puis coupe sur les plus belles tenues ; Later) | Otea Filmakers | Instagram, Reel | | écartée : une seule source (Later), introuvable ailleurs ; il faut un Reel monté et le son posé à la main. Idée qui attend Maxime : « personne ne regarde ta tenue à un HYROX », puis 4 ou 5 plans d'athlètes en tenue, s'il la veut pour Londres ou Paris |
| 28/11/2026 | « Sean O'Pry snapping fingers » (claquement de doigts pour passer d'une option à une meilleure, Virlo au 26/11), « The Night We Met » ralentie, « Blindfold If You're Happy and You Know It » | les deux | Instagram, Reel | | écartées : une seule source (Virlo), Know Your Meme ne décrit pas ce format ; extrait d'un clip avec une personne connue, défi les yeux bandés sans lien avec la course ni la vidéo d'entreprise |
| 28/11/2026 | Spotify Wrapped 2026 : toujours aucune annonce de Spotify (prédiction 2/12, Official Charts) ; Cyber Monday le 30/11 ; HYROX Utrecht jusqu'au 30/11, aucun résultat ; ciné du 2/12 (« Astérix, le Royaume de Nubie », « Violent Night 2 ») ; LinkedIn : aucun format daté de fin novembre | les deux | | | écartées : date non confirmée, Black Friday déjà fait le 27/11 sur les deux comptes, Maxime n'y filme pas, rien qui porte la course ou la vidéo d'entreprise. Wrapped attend toujours les vrais chiffres 2026 de Maxime |
| 28/11/2026 | Toujours en tête : « First to react loses », « POV : you're the villain », « In this town everybody goes out partying except me », « He wanna pay full price », « Dear Santa » sur « Last Christmas » | les deux | | | écartées : mêmes raisons que les 24 au 27/11 |
| 27/11/2026 | Aucune trend retenue : rien créé. Calendriers relus : Filmakers a un post feed les 27 (Reel Cologne 12 h + Black Friday 18 h), 29, 30/11 (brouillon, « [CRÉDIT PHOTOGRAPHE] » encore à remplir), 1, 2, 3 et 4/12 (libre : 28 ; le Reel du mini-jeu annoncé en brouillon au 28/11 12 h 30, id 443433527, n'apparaît pas dans la liste), OTEA Production les 27/11, 1, 2 et 4/12 (libres : 28, 29, 30/11 et 3/12) | les deux | | | rien à valider |
| 27/11/2026 | « In this town everybody goes out partying except me » (Virlo, semaine du 23 au 29/11 : « Fresh », 278 créateurs, +1 753 % ; même format que « While they're out partying btw » écarté le 26/11 pour recul) | Otea Filmakers | Instagram, Reel | | écartée : une seule source, qui se contredit d'un jour à l'autre ; il faut un Reel monté et le son posé à la main. Idée qui attend Maxime : 7 s d'un athlète au sled ou de lui au dérush un samedi soir |
| 27/11/2026 | « btw it's cool to do both » (deux facettes opposées de sa vie, Later, daté du 13/11) | les deux | Instagram, LinkedIn | | écartée : une seule source, datée de 14 jours ; la bonne version est celle de Maxime (la semaine le corpo, le week-end l'HYROX, déjà racontée sur son LinkedIn perso le 28/10), B2B interdit sur Filmakers. Idée qui attend Maxime |
| 27/11/2026 | « Text zoom » (Later, 27/11), « He wanna pay full price » (SNL, Virlo), « GTA 6 loading screen intro » (filtre illustration sur une personne, Virlo), « Boom Clap confetti pop », « My coffee sounded weird this morning » (« Last Christmas »), « Candle makeup transformation », « Dear Santa » | les deux | | | écartées : une seule source chacune, filtre IA sur une personne, GTA 6 déjà fait le 19/11, Noël, playback ou maquillage sans lien avec la course ni la vidéo d'entreprise |
| 27/11/2026 | Spotify Wrapped 2026 : toujours aucune annonce de Spotify (prédiction 2/12, Official Charts, Techloy) ; HYROX Utrecht en cours (26 au 30/11), aucun résultat ; ciné du 2/12 (« Astérix, le Royaume de Nubie », Allociné) ; LinkedIn : aucun format daté de fin novembre | les deux | | | écartées : date non confirmée, Maxime n'y filme pas, rien qui porte la course ou la vidéo d'entreprise. Wrapped attend toujours les vrais chiffres 2026 de Maxime |
| 26/11/2026 | Aucune trend retenue : rien créé. Calendriers relus : Filmakers a un post feed les 26, 27, 29, 30/11 (brouillon, crédit photographe encore à remplir), 1, 2 et 3/12 (libre : 28), OTEA Production les 26, 27/11, 1 et 2/12 (libres : 28, 29, 30/11 et 3/12) | les deux | | | rien à valider |
| 26/11/2026 | « While they're out partying btw » (une tâche ordinaire faite avec une intensité absurde, texte à l'écran, son de respiration « huss huss huss » ; Virlo, Trendhaus, Social Growth Engineers) | Otea Filmakers | Instagram, Reel | | écartée : née le 27/10, Virlo la donne en recul de 75 % cette semaine, le pic est passé ; il faudrait un Reel monté et le son posé à la main. Idée qui attend Maxime : 7 s d'un athlète au sled ou de lui au dérush, s'il la veut encore |
| 26/11/2026 | Spotify Wrapped 2026 : entré dans la fenêtre si c'est bien le 2/12, mais toujours aucune annonce de Spotify (prédiction Official Charts, Techloy) | les deux | | | écartée : date non confirmée. Attend les vrais chiffres 2026 de Maxime (courses filmées, athlètes, films livrés) pour un « mon année en chiffres » |
| 26/11/2026 | HYROX Utrecht commence aujourd'hui (26 au 30/11, page officielle), aucun résultat ; ciné du 2/12 (« Astérix, le Royaume de Nubie », « Violent Night 2 ») ; série Harry Potter annoncée au 25/12 sans communiqué HBO | les deux | | | écartées : Maxime n'y filme pas, hors fenêtre ou date non confirmée, rien qui porte la course ou la vidéo d'entreprise |
| 26/11/2026 | Toujours en tête : « First to react loses », « POV : you're the villain », « Time » (Pink Floyd), « Last Christmas » et sons de Noël, « My moon my man » ; LinkedIn : aucun format daté de novembre (carrousels document toujours en tête) | les deux | | | écartées : mêmes raisons que les 21 au 25/11 |
| 25/11/2026 | Aucune trend retenue : rien créé. Calendriers relus : Filmakers a un post feed les 25 (Reel étalonnage en brouillon + Reel Londres), 26, 27, 29, 30/11, 1 et 2/12 (libre : 28), OTEA Production les 25, 26, 27/11, 1 et 2/12 (libres : 28, 29 et 30) | les deux | | | rien à valider |
| 25/11/2026 | « Remember November 2026 » (ours polaire chanteur généré par IA, Know Your Meme, né en septembre) et « Great Meme Reset of 2026 » (retour aux mèmes de 2016) | les deux | Instagram | | écartées : visuel IA au ton inquiétant, sans lien avec la course ni la vidéo d'entreprise ; le « 2016 / 2026 » ferait doublon avec GTA 5 / GTA 6 du 19/11 |
| 25/11/2026 | Spotify Wrapped 2026 : toujours aucune annonce de Spotify (prédiction 2/12, Official Charts, Techloy) ; HYROX Utrecht du 26 au 30/11 (Jaarbeurs, page officielle), aucun résultat ; ciné du 25/11, « Quasimodo » sur Netflix le 27/11 | les deux | | | écartées : date non confirmée, Maxime n'y filme pas, rien qui porte la course ou la vidéo d'entreprise |
| 25/11/2026 | Toujours en tête : « First to react loses », « Housewife », « Stop the Wedding », « Time » (Pink Floyd), « Dear Santa », « Last Christmas » ; LinkedIn : aucun format daté de novembre (carrousels document toujours en tête) | les deux | | | écartées : mêmes raisons que les 21 au 24/11 |
| 24/11/2026 | Aucune trend retenue : rien créé. Calendriers relus : Filmakers a un post feed les 24, 25, 26, 27, 29 et 30/11 et le 1/12 (libre : 28), OTEA Production les 24, 25, 26 et 27/11 et le 1/12 (libres : 28, 29 et 30) | les deux | | | rien à valider |
| 24/11/2026 | « First to react loses challenge », « POV : you're the villain but... », « Morning brain stack » (Virlo, semaine au 23/11) | les deux | Instagram, Reel | | écartées : une seule source (Virlo), aucune autre page ne les décrit ; jeu de réaction ou playback sans lien avec la course ni la vidéo d'entreprise |
| 24/11/2026 | Spotify Wrapped 2026 : toujours aucune annonce de Spotify (prédiction mercredi 2/12, Official Charts, Techloy) | les deux | | | écartée : date non confirmée. Toujours en attente des vrais chiffres 2026 de Maxime si on le fait |
| 24/11/2026 | HYROX : Dallas fini (aucun résultat 2026 publié), Utrecht du 26 au 30/11 ; ciné du 25/11 (« Billie, à la croisée des mondes », « Mon beau-père, ma belle-fille et moi »), « Blade Runner 2099 » sur Prime Video le 25/11 | les deux | | | écartées : Maxime n'y filme pas, rien qui porte la course ou la vidéo d'entreprise |
| 24/11/2026 | Toujours en tête : « Housewife », « Stop the Wedding », « It's time » (Noël), « Dame Hombro » ; LinkedIn : aucun format daté de novembre (études générales 2026 : carrousels document en tête) | les deux | | | écartées : mêmes raisons que les 21 au 23/11 |
| 23/11/2026 | Aucune trend retenue : rien créé. Calendriers relus : Filmakers a un post feed les 23, 24, 25, 27, 29 et 30/11 (libres : 26 et 28), OTEA Production les 23, 24, 25, 26 et 27/11 (libres : 28, 29 et 30) | les deux | | | rien à valider |
| 23/11/2026 | « Vlog timestamps » / journée racontée heure par heure (Later au 23/10, Inmagic au 16/11) | OTEA Production | Instagram, Reel | | écartée : pic passé (Later d'octobre), et il faut de vrais rushes horodatés d'une journée de tournage. Idée qui attend Maxime : filmer sa prochaine journée de tournage en plans courts avec l'heure |
| 23/11/2026 | « I feel like I haven't done much this year » (Later), toujours une seule source | Otea Filmakers | Instagram | | déjà en attente de Maxime (21/11) : une vraie photo par mois de 2026 et la course filmée chaque mois |
| 23/11/2026 | Spotify Wrapped 2026 : toujours aucune date officielle (prédiction 2/12, Official Charts, Techloy) ; HYROX Dallas fini, aucun résultat 2026 publié ; Hunger Games préquelle (date FR 18 ou 25/11 selon les sources) | les deux | | | écartées : date non confirmée, Maxime n'y filme pas, rien qui porte la course ou la vidéo d'entreprise |
| 23/11/2026 | Toujours en tête : « Housewife », « Stop the Wedding », « Coming Up Roses », « Dear Santa », « My moon my man », transitions maquillage (Virlo au 18/11) ; LinkedIn : aucun format daté de novembre | les deux | | | écartées : mêmes raisons que les 21 et 22/11 |
| 22/11/2026 | Aucune trend retenue : rien créé. Calendriers relus : Filmakers a un post feed les 22, 23, 24, 25, 27 et 29/11 (libres : 26 et 28), OTEA Production les 23, 24, 25, 26 et 27/11 (libres : 22, 28 et 29) | les deux | | | rien à valider |
| 22/11/2026 | Spotify Wrapped 2026, date seulement prédite au mercredi 2/12 (Official Charts), aucune annonce de Spotify | les deux | Instagram, LinkedIn | | écartée : hors fenêtre de 7 jours et date non confirmée. À revoir dès que Spotify l'annonce (format « mon année en chiffres » possible si Maxime fournit ses vrais chiffres 2026) |
| 22/11/2026 | « Yes… But » (écran partagé, l'attrait puis le revers) | Otea Filmakers | Instagram | | écartée : une seule source (SocialBee, liste du 29/10), pic passé |
| 22/11/2026 | Toujours en tête : « Housewife », « Stop the Wedding », « Coming Up Roses », « It's time », « Dear Santa », « Dame Hombro » ; formats FR début novembre « La plus belle photo », « Deux quotidiens, une journée » (Media.io, non daté) | les deux | | | écartées : mêmes raisons que le 21/11 (Noël, playback, danse) ; formats FR sur une seule source non datée |
| 22/11/2026 | HYROX Dallas finit aujourd'hui (résultats 2026 pas encore publiés), Utrecht du 26 au 30/11 ; Thanksgiving 26/11 ; ciné du 25/11 | les deux | | | écartées : Maxime n'y filme pas, fête américaine, aucun mème lié |
| 21/11/2026 | Aucune trend retenue : rien créé. Calendriers relus : Filmakers a un post feed les 22, 23, 24, 25 et 27/11 (libres : 21, 26 et 28), OTEA Production les 23, 24, 25, 26 et 27/11 (libres : 21, 22 et 28) | les deux | | | rien à valider |
| 21/11/2026 | « I feel like I haven't done much this year » (récap mois par mois de la pellicule, Later au 20/11) | Otea Filmakers | Instagram, carrousel ou Reel | | écartée : une seule source, et il faut savoir quelle course Maxime a filmée chaque mois de 2026 avec une vraie photo par mois. Idée qui attend Maxime, plutôt pour début décembre |
| 21/11/2026 | « It's NO-vember », « Christmas Wrapping Paper Reveal », « Dear Santa », « Coming Up Roses » (Harry Styles), sons « Housewife », « Last Christmas » | les deux | | | écartées : Noël (interdit sur Filmakers), une seule source par format, rien qui porte la course ou la vidéo d'entreprise |
| 21/11/2026 | « Purple Rain » riff, « I'm still Gibby », « Oops, wrong way », « Dame Hombro » | les deux | | | écartées : sources faibles (blog d'outil IA, presse espagnole), playback ou danse sans lien avec les deux comptes |
| 21/11/2026 | Novemb'Run à Paris le 22/11 ; HYROX Dallas (18 au 22/11) puis Utrecht (26 au 30/11), aucun résultat 2026 publié | Otea Filmakers | | | écartée : Maxime n'y filme pas |
| 20/11/2026 | Aucune trend retenue : rien créé. Calendriers relus : Filmakers a un post les 20, 22, 23, 24, 25 et 27/11 (libres : 21 et 26), OTEA Production les 20, 23, 24, 25, 26 et 27/11 (libres : 21 et 22) | les deux | | | rien à valider |
| 20/11/2026 | Black Friday, vendredi 27/11 (entré dans la fenêtre de 7 jours) | les deux | Instagram, LinkedIn | déjà au calendrier : Filmakers 27/11 18 h « le matériel qui a vraiment filmé l'HYROX de Rome » (uuid 2999143641081135997), OTEA Production 27/11 12 h « pas de promo chez nous. Une date, oui. » (uuid 1854608371791383726) | écartée : déjà faite sur les deux comptes, un second post doublerait le créneau |
| 20/11/2026 | Son « Flower In A Hurricane » (bande originale de GTA VI), son le plus utilisé en Reels selon Virlo au 18/11 | les deux | Instagram, Reel | | écartée : GTA 6 déjà fait le 19/11 sur les deux comptes, une seule source, pas de Reel prêt |
| 20/11/2026 | « I saw you on 8th Avenue » et « Entiende, corazón glow-up » (liste Postdom du 16/11) | Otea Filmakers | Instagram, Reel | | écartées : une seule source, aucune explication du format trouvée ailleurs ; le glow-up ferait doublon avec le Reel avant / après du 25/11 |
| 20/11/2026 | Toujours en tête : « My moon, my man », « Time : then and now », « It's time » et sons de Noël | les deux | | | écartées le 19/11, mêmes raisons (couple, photo ancienne de Maxime à fournir, Noël) |
| 20/11/2026 | HYROX : Dallas en cours (18 au 22/11), Utrecht du 26 au 30/11 | Otea Filmakers | | | écartée : Maxime n'y filme pas, aucun résultat officiel 2026 publié dans les sources |
| 20/11/2026 | Sorties du 25/11 au cinéma (« Billie, à la croisée des mondes », « Mon beau-père, ma belle-fille et moi ») et « Quasimodo » sur Netflix le 27/11 | les deux | | | écartées : rien qui porte la course ou la vidéo d'entreprise, aucun mème associé repéré |
| 19/11/2026 | Aucune trend retenue : rien créé (les deux calendriers ont déjà un post par jour du 19 au 26/11, sauf le 21 et le 22 sur OTEA Production) | les deux | | | rien à valider |
| 19/11/2026 | « Then and now » sur « Time » de Pink Floyd (vieille photo, puis la même pose aujourd'hui, années à l'écran) | Otea Filmakers | Instagram | | écartée : trop proche du GTA 5 / GTA 6 de la veille, et demande une vraie photo ancienne de Maxime (ses premiers appareils à 16 ans). En attente de Maxime |
| 19/11/2026 | « Lately on my SD card » (visuel de carte SD, puis une rafale d'images récentes) | Otea Filmakers | Instagram, Reel | | écartée : une seule source (New Engen, 13/11), et il faut des rushes vraiment récents montés en Reel. En attente de Maxime |
| 19/11/2026 | Black Friday, vendredi 27/11 (« Add to cart », « Zoom in » avec code caché) | les deux | Instagram, LinkedIn | | écartée aujourd'hui : hors fenêtre de 7 jours, et aucune offre décidée. À revoir dès le 20/11 si Maxime fixe une offre athlètes ou un angle « une vidéo ne se solde pas » |
| 19/11/2026 | « My moon, my man », « Paid me no mind », « It's time » et sons de Noël, « Housewife », planches de Thanksgiving (26/11) | les deux | | | écartées : couple, playback, Noël (interdit sur Filmakers) ou fête américaine, rien qui porte la course ou la vidéo d'entreprise |
| 19/11/2026 | HYROX : Dallas du 18 au 22/11, Utrecht du 26 au 30/11 ; résultats du 13 au 15/11 (Le Caire, Dublin, Denver, Séoul, Barcelone) | Otea Filmakers | | | écartée : Maxime n'y filme pas, aucun athlète suivi cité par les sources |
| 18/11/2026 | GTA 6 sort le 19/11 (mèmes « We got X before GTA 6 », « moi à la sortie de GTA 5 / de GTA 6 ») | Otea Filmakers | Instagram, carrousel 5 photos « On a eu HYROX avant GTA 6 » | 19/11 12 h (uuid -6016211617704819680) | armé, demandé par Maxime dans la conversation |
| 18/11/2026 | idem | OTEA Production | Page LinkedIn, carrousel 6 cartes « 2013 / 2026 : la vidéo sur les réseaux » | 19/11 8 h 30 (uuid -3492881609517675769) | armé, demandé par Maxime |
| 18/11/2026 | idem | OTEA Production | Instagram, même carrousel | 19/11 12 h 30 (uuid -2148991710398429454) | armé, demandé par Maxime |
| 18/11/2026 | « moi à la sortie de GTA 5 / moi aujourd'hui » version perso de Maxime | Maxime | à décider | | en attente d'une photo de Maxime en 2013 |

Trends vues le 18/11 et non retenues : son « All I Want for Christmas » (pas de Reel prêt), « soft launch »
sur « My Moon My Man » (rien à annoncer), « 5 stages of » (à garder pour un Reel Filmakers, Roxzone).
