# Kit du contributeur — ateliers Epitech Academy

Tu as un atelier de programmation et tu veux qu'il tourne sur la plateforme d'ateliers d'Epitech
Academy ? Ce dépôt contient de quoi le porter.

La plateforme est un plugin CTFd : les étapes se débloquent une à une, l'application de
l'atelier (éditeur, jeu, console) s'ouvre à côté du texte, et la progression de chaque
participant est suivie. Un atelier, c'est donc deux choses :

- **le sujet** : le texte, les étapes, les indices, les quiz, rangés dans un dépôt de sujet au
  format « convention 2.0 » ;
- **l'application** (facultative) : la page web où l'élève travaille, que la plateforme appelle
  un *runtime*.

## Ce qu'il y a ici

| Dossier | À quoi il sert |
|---|---|
| [`workshop-subject/PROMPT.md`](workshop-subject/PROMPT.md) | Porter le **sujet** : un atelier en Markdown, PDF, DOCX ou page web devient un dépôt de sujet, vérifié par le linter de la plateforme. |
| [`workshop-app/PROMPT.md`](workshop-app/PROMPT.md) | Porter ou créer l'**application** : une application web existante (sources ou simple fichier construit), ou une nouvelle, branchée sur la plateforme et capable, si elle le peut, de valider elle-même les étapes. |
| [`workshop-subject/check_format.py`](workshop-subject/check_format.py) | Le **contrôle de la forme d'une étape** : longueur du texte, cases à cocher, pas d'indice, un visuel par étape (voir plus bas). |
| [`skills/workshop-capture/`](skills/workshop-capture/) | Le **skill de capture** pour Claude Code : captures d'écran et GIF d'une application en marche, cadres et flèches posés par sélecteur, et animations manim (style 3Blue1Brown) rendues en WebP et en vidéo à chapitres. C'est ce que le prompt du sujet utilise pour illustrer chaque étape. |

Ce sont des prompts à donner à un assistant IA de code, Claude Code par exemple. Ils sont en
anglais parce qu'ils s'adressent à l'IA. L'assistant te parle dans ta langue, et le texte de
ton atelier reste dans la sienne.

Commence par le sujet. Ne passe à l'application que si l'atelier en a besoin et que la
plateforme ne l'a pas déjà : TIC-80, Python turtle, Pac-Man, MiniASM et le terminal Linux
existent.

## Comment s'en servir

1. **Rassemble tes fichiers** dans un dossier : le texte, les images, le code de départ, les
   corrigés, et l'application (ses sources, ou ce que tu en as).
2. **Installe le skill de capture**, si tu utilises Claude Code : copie `skills/workshop-capture/`
   dans `~/.claude/skills/`, puis suis la section « Installation » de son `SKILL.md` (Playwright,
   ffmpeg, manim). Sans lui, l'assistant laisse des marqueurs `[CAPTURE À FAIRE]` à la place des
   images, et quelqu'un devra les prendre à la main.
3. **Ouvre ton assistant IA** dans un dossier vide, colle le contenu du prompt (tout ce qui suit
   `PROMPT STARTS HERE`), et dis-lui où sont tes fichiers.
4. **Réponds à ses questions** et relis le plan qu'il te montre : il attend ton accord avant
   d'écrire quoi que ce soit.
5. **Récupère le résultat** :
   - pour le sujet, un dépôt `<nom>_subject` qui passe le linter ;
   - pour l'application, un dépôt `<nom>_runtime` testé, et les fichiers à ajouter côté
     plateforme.

   Dans les deux cas, il te remet un rapport : ce qui a été fait, ce qui a été testé, ce qui
   manque, et les questions à trancher.

## Les règles qui ne se négocient pas

- **On ne donne jamais à l'élève le code d'une étape qu'il doit écrire**, ni dans le texte, ni
  dans un indice, ni dans une capture, ni dans l'application (pas de bouton « corrigé »). Seules
  les étapes « de modelage » donnent le code, et c'est marqué dans le sujet.
- **Les réponses ne sont jamais dans le Markdown**, et les corrigés ne sont jamais dans ce qui est
  servi aux élèves. Ils vivent à part, chiffrés ou dans un dépôt privé.
- **L'application ne valide jamais une étape à la place de l'élève** : elle vérifie, montre, et
  propose. C'est l'élève qui soumet.
- **Tout est dans les dépôts** : pas d'image en lien vers un autre site, pas de bibliothèque
  chargée depuis Internet pendant l'atelier.
- **Pas de secret** (mot de passe, jeton, e-mail personnel) dans un fichier ou un commit.
- **Rien n'est mis en ligne sans l'équipe** : pas de push sur `main`, pas de déploiement.

## Le ton d'un sujet

Un sujet s'adresse à un lycéen qui découvre, seul devant son écran. Ce que ça impose, tiré des
relectures de l'équipe :

- **Des mots simples et techniques, pas d'images ni de blagues** : « multiplication » plutôt que
  « fois », « le dernier bloc posé est gardé » plutôt que « c'est le dernier qui gagne ». Une
  phrase qui fait se sentir lent coûte toujours plus qu'elle n'amuse.
- **L'élève est le sujet de la phrase** : « Ce que tu dois avoir pour valider cette étape »,
  pas « Ce que l'encadrant vérifie ».
- **Un résultat se décrit comme l'élève le voit à l'écran** : « tout le sol est recouvert
  d'herbe », pas « les 16 384 colonnes ont un bloc à y = 0 ».
- **L'adulte dans la salle est « l'encadrant »**, jamais « l'animateur ».
- **On ne promet pas plus que l'étape ne tient** : pas de « un bonus t'attend » dans l'intro.
- **Un mot de précision quand il aide** : « 10 en y (en hauteur) ».
- **Une courte histoire en tête d'étape** est bienvenue, en prose, sans titre, et elle nomme tôt
  la notion de l'étape (« répéter des actions en boucle »).
- **Jamais d'étape pour recueillir un avis** : une étape « Donne ton avis » compte dans la
  progression, bloque la suite et fausse les statistiques. Le feedback passe par les mécanismes de
  la plateforme (l'avis proposé après chaque étape, l'étape de clôture, le rapport des encadrants)
  ou ceux de Jump.

## La forme d'une étape

Utiliser ce kit pour créer de nouveaux sujets a fait apparaître trois besoins :

- **voir qu'on avance** : une liste à cocher dans chaque étape, côté participant, pour qu'il
  sente sa progression et ne reste pas bloqué en attendant le retour de l'encadrant ;
- **aller à l'objectif** : des explications plus courtes, sans texte qui ne sera jamais lu ;
- **un seul endroit pour l'aide** : les indices et la boîte à outils servaient presque à la même
  chose. Les indices disparaissent, et la boîte à outils devient une pièce indispensable de
  chaque étape.

Chaque étape a donc la même forme, et rien d'autre ne s'affiche tant que l'élève ne déplie rien :

1. **Un visuel** : le résultat attendu, ou un schéma de l'idée. Quand le résultat bouge et que
   l'application se filme, une **démo filmée** de la solution de référence, qui tourne en boucle,
   remplace l'explication en texte (recette : `skills/workshop-capture/references/recipes.md`,
   « Cas 10 », avec ffmpeg).
2. **Une ou deux phrases** qui nomment la notion de l'étape, en gras.
3. **« À toi de jouer »** : une liste à cocher, une case par chose à faire ou à voir. Chaque case
   décrit ce que l'élève voit à l'écran : « La balle tombe de plus en plus vite et sort par le
   bas ». Quand tout est coché, la plateforme affiche « Prêt à valider l'étape ».
4. **La boîte à outils** : tout ce qu'il faut savoir pour l'étape, un outil par bloc, avec un
   exemple neutre. La plateforme n'affiche que leurs noms dans l'étape, et les regroupe sur une
   page « Boîte à outils ».

Et trois règles :

- **Pas d'indice.** Ce qu'un indice apprenait devient un outil de la boîte, ou une note sous un
  outil. Un indice qui donnait seulement le coup suivant de la solution disparaît.
- **50 mots visibles au plus par étape**, 120 pour l'intro. Le code, les titres et la boîte à
  outils ne comptent pas. Une étape trop longue ne se coupe pas : son contenu passe dans la boîte.
- **L'intro finit par la règle de la liste** : « Coche chaque consigne au fur et à mesure : quand
  tout est coché, montre ton jeu à l'encadrant. Il te donne le code de validation. »
- **Des codes de validation en mots** : un mot français de 5 lettres au plus, sans accent ni
  chiffre, lié à ce que l'étape construit (`envol` pour l'étape où le personnage décolle), un par
  étape, choisi dans `checkpoint_codes.yaml` et chiffré avant d'être commité. L'encadrant le dit
  à voix haute, l'élève le tape sans se tromper.

`workshop-subject/check_format.py` vérifie tout cela (il lui faut
[workshop-content-tools](https://github.com/EpitechAcademy/workshop-content-tools)) :

```sh
python3 workshop-subject/check_format.py <sujet> --tools <workshop-content-tools>
```

Les cases à cocher s'affichent avec les listes à cocher de la plateforme
(`checklist.py` dans [ctfd-workshop-platform](https://github.com/EpitechAcademy/ctfd-workshop-platform),
décrites dans son `DESIGN.md`). Sans elles, le sujet reste lisible : les cases apparaissent comme
du texte `[ ]`.

Le guide de style complet (outils, public) est dans
[ContributionGuide](https://github.com/Manta-Epitech-Academy/ContributionGuide).

## Références

- La convention des sujets et son linter :
  [workshop-content-tools](https://github.com/kevin-cazal/workshop-content-tools).
- La plateforme, le guide court des auteurs et le protocole des applications :
  [ctfd-workshop-platform](https://github.com/Manta-Epitech-Academy/ctfd-workshop-platform)
  (`docs/CONTRIBUER.md`, `docs/RUNTIME_PROTOCOL.md`).
- Des sujets déjà portés :
  [tortue_subject](https://github.com/kevin-cazal/tortue_subject),
  [pacman-ghost-ai_subject](https://github.com/kevin-cazal/pacman-ghost-ai_subject),
  [voxel-world_subject](https://github.com/Manta-Epitech-Academy/voxel-world_subject/tree/ctfd-workshop-plugin).
- Des applications déjà branchées :
  - [pacman-ghost-ai_runtime](https://github.com/Manta-Epitech-Academy/pacman-ghost-ai_runtime) :
    site statique, sans validation par l'application ;
  - [miniasm_runtime](https://github.com/Manta-Epitech-Academy/miniasm_runtime) : l'application
    valide les étapes et donne un code ;
  - [voxel-world_runtime](https://github.com/Manta-Epitech-Academy/voxel-world_runtime/tree/wrp-port) :
    application sans sources, portée en patchant sa page construite, avec un plan de portage.
