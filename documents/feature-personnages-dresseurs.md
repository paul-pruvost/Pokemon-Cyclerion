# Feature — Personnages & dresseurs custom (support données)

- **Date :** 2026-06-24
- **Auteur/source :** Claude (instruction audit findings F-12 & F-13)
- **Résumé :** Spécification du support **données** (PBS `trainer_types.txt`, `trainers.txt`, `metadata.txt`) pour les personnages scénaristiques de Cyclerion aujourd'hui absents ou stock : héros, rival (Orion), Professeur Hyacinth, leader de la Team Obscura, homme mystérieux. **Document de décision uniquement — aucun PBS n'est modifié ici.**

> ⚖️ **Règle d'or.** Ce document existe pour que la décision soit écrite **avant** toute implémentation. Tant que les *Questions ouvertes* ci-dessous ne sont pas tranchées par l'auteur, **aucune entrée PBS n'est à créer**. Les rosters précis (espèces, niveaux, objets, capacités) sont des **décisions de game design réservées à l'auteur** : les équipes ci-dessous sont des *gabarits* à valider, pas du canon.

---

## 1. Contexte (findings)

- **F-12** (`audit-global-2026-06-23.md`) — Le héros/héroïne utilise les types de dresseur **stock** `POKEMONTRAINER_Red` / `POKEMONTRAINER_Leaf` (`metadata.txt` lignes `[1]`/`[2]`). Genre et identité figés sur la démo Essentials.
- **F-13** — Aucun support données pour les personnages clés du scénario :
  - **Leader Obscura** : inexistant ; le type stock `[ROCKETBOSS]` (« Rocket Boss ») est toujours présent.
  - **Professeur Hyacinth** : seul le type générique `[PROFESSOR]` (« Professor ») existe, sans nom propre ni paramétrage.
  - **Homme mystérieux** : aucun support.
- ⚠️ Rappel **F-01** : un trainer type **instancié sans sprite** → **crash garanti** en combat. Tout nouveau type de dresseur **combattant** doit avoir ses 2 fichiers PNG **avant** d'être utilisé (voir §6).

> ⚠️ **Limite d'audit (rappelée par l'audit global).** Les **events, dialogues et PNJ scénaristiques** vivent dans les maps binaires `Data/Map*.rxdata`, **non auditables hors RPG Maker XP**. Il est **possible** qu'un PNJ « Professeur » ou « homme mystérieux » existe déjà en event (avec un charset stock). Ce document ne crée que le **support PBS** (types + équipes de combat). **L'auteur doit vérifier dans RPG Maker XP** quels events référencent déjà ces personnages et quels charsets ils utilisent, pour éviter doublons / incohérences.

---

## 2. Canon (renvoi aux docs lore — source de vérité)

Synthèse stricte, sans réinvention. Sources :
[personnages](lore-personnages.md), [team-obscura](lore-team-obscura.md), [twists-familiaux](lore-twists-familiaux.md), [scénario-principal](lore-scenario-principal.md).

| Personnage | Identité canon | Combat ? | Notes |
|---|---|---|---|
| **Héros / héroïne** | Jeune dresseur·se de Valora, aventure classique (badges, Ligue). **Nommé·e par le joueur.** | Non (c'est le joueur) | Besoin d'un **type de dresseur joueur** propre (pas de combat, mais sert l'identité, l'argent de base, le charset de marche). |
| **Rival — Orion** | **Du sexe opposé au héros.** Petit-fils du Pr Hyacinth, fils du leader d'Obscura (*qu'il ignore*). | Oui (déjà présent) | Déjà en jeu : `[RIVAL1,Orion]` (trainers.txt). Nom canon **Orion** confirmé. |
| **Professeur Hyacinth** | Le professeur du jeu (donne Pokédex + 1ʳᵉˢ Poké Balls). **Grand-père du rival** et **fondateur repenti d'Obscura** (60 ans). Bienveillant. | À trancher | Combat-il jamais le joueur ? (cf. Questions ouvertes). |
| **Leader d'Obscura** | **Père du rival**, **fils d'Hyacinth**. Veut contrôler les saisons (réchauffement imputé aux 5 légendaires). Capture les gardiens. | Oui (antagoniste majeur) | Remplace conceptuellement le `ROCKETBOSS` stock. |
| **Homme mystérieux** | Guide du héros ; révèle être le **grand-père du héros** (autre fondateur repenti). | Probablement non | Sans doute **PNJ d'event** uniquement (pas de combat). À confirmer. |

> 🔗 Le **rival Orion** existe déjà et **fonctionne** (sprite `RIVAL1.png` présent). Il est **hors périmètre de création** mais cité pour cohérence ; voir §5 pour une éventuelle montée en gamme (`RIVAL2`).

---

## 3. Rappel du format PBS (vérifié dans les sources du projet)

### `trainer_types.txt` — un type de dresseur
Bloc `[IDENTIFIANT]` puis champs `Clé = Valeur`. Champs observés / utiles :
- `Name` (obligatoire) — libellé affiché (ex. « Gym Leader », « Professor »).
- `Gender` — `Male` / `Female` / `Unknown`.
- `BaseMoney` (obligatoire) — argent gagné = `BaseMoney × niveau du dernier Pokémon`.
- `SkillLevel` (optionnel) — niveau d'IA.
- `Flags`, `IntroBGM`, `BattleBGM`, `VictoryBGM` (optionnels) — ex. les leaders ont `BattleBGM = Battle Gym Leader`, `VictoryBGM = Battle victory leader`.
- **Sprites attendus (non déclarés dans le PBS, résolus par nom)** :
  - Sprite de combat : `Graphics/Trainers/<IDENTIFIANT>.png`
  - Charset event : `Graphics/Characters/trainer_<IDENTIFIANT>.png`

### `trainers.txt` — une équipe de dresseur
En-tête `[TYPE,Nom]` ou `[TYPE,Nom,Version]` (la *Version* est un entier qui distingue plusieurs équipes du même type+nom, ex. les 4 grunts Obscura). Puis :
- `LoseText` (obligatoire), `AfterBattleText` (optionnel).
- `Pokemon = ESPECE,NIVEAU` (1 à 6 fois) ; lignes indentées optionnelles : `Moves`, `IV`, `Ability`, `Item`, `Nature`, etc.
- `BattleBGM` (optionnel, override).

Exemple existant (Marina, leader d'eau de Driftshore) :
```
[LEADER_Marina,Marina]
LoseText = Amazing... You kept your balance even against my waves...
Pokemon = HORSEA,15
Pokemon = DEWOTT,16
Pokemon = LOMBRE,17
BattleBGM = Battle leader
```

### `metadata.txt` — joueurs jouables
Blocs `[1]`, `[2]`, … = personnages jouables. Champs charset :
```
[1]
TrainerType = POKEMONTRAINER_Red
WalkCharset = trainer_POKEMONTRAINER_Red
RunCharset = boy_run
CycleCharset = boy_bike
SurfCharset = boy_surf
DiveCharset = boy_surf
FishCharset = boy_fish_offset
SurfFishCharset = boy_fish_offset
```
`PlayerA` = bloc `[1]`, `PlayerB` = bloc `[2]` (référencés via `metadata.txt` global `[0]` n'a pas de Player ici ; les blocs joueurs sont sélectionnés au choix du genre au début).

---

## 4. État actuel (ce qui existe déjà)

| Élément | Type PBS | Sprite combat | Charset event | Statut |
|---|---|---|---|---|
| Rival Orion | `RIVAL1` (`trainers.txt:5`) | `RIVAL1.png` ✅ | `trainer_RIVAL1.png` ✅ | **OK, fonctionnel** |
| Rival (montée) | `RIVAL2` (type défini, **non instancié**) | `RIVAL2.png` ✅ | `trainer_RIVAL2.png` ✅ | Type+sprites prêts, pas d'équipe |
| Grunts Obscura | `TEAMOBSCURA_M` / `_F` | `TEAMOBSCURA_*.png` ✅ | `trainer_TEAMOBSCURA_*.png` ✅ | **OK** (grunts + Selene en jeu) |
| Boss Obscura | — (stock `ROCKETBOSS`) | `ROCKETBOSS.png` ✅ | `trainer_ROCKETBOSS.png` ✅ | **Manquant en identité Cyclerion** |
| Professeur | générique `PROFESSOR` | `PROFESSOR.png` ✅ | `trainer_PROFESSOR.png` ✅ | **Pas d'identité « Hyacinth »** |
| Héros / héroïne | `POKEMONTRAINER_Red` / `Leaf` | stock ✅ | stock ✅ | **Stock, non custom** |

> Constat : les **sprites stock existent** pour tous les types qu'on réutiliserait, donc **aucun risque F-01 immédiat** tant qu'on réutilise un type doté de son PNG. Le risque F-01 n'apparaît **que** si on crée un **nouvel identifiant** de type sans fournir les 2 PNG correspondants (voir §6).

---

## 5. Proposition PBS (à valider avant implémentation)

### 5.1 Nouveaux trainer types — `trainer_types.txt`

**Option recommandée : créer des identifiants propres à Cyclerion.** (Le maintien des stock `Red`/`Leaf`/`ROCKETBOSS` est l'alternative « moindre effort » — voir Questions ouvertes Q1, Q3.)

```ini
#------------------------------- Héros (joueurs)
[POKEMONTRAINER_Hero]      # garçon — joueur, ne combat pas
Name = Trainer
Gender = Male
BaseMoney = 60

[POKEMONTRAINER_Heroine]   # fille — joueur, ne combat pas
Name = Trainer
Gender = Female
BaseMoney = 60

#------------------------------- Professeur
[PROFESSOR_Hyacinth]
Name = Professor
Gender = Male
BaseMoney = 100
# BattleBGM/VictoryBGM seulement s'il combat (cf. Q4)

#------------------------------- Leader Team Obscura (boss)
[LEADER_Obscura]           # ou OBSCURABOSS — nommage à trancher (Q3)
Name = Obscura Leader
Gender = Male
BaseMoney = 100
BattleBGM = Battle trainer   # à choisir : thème boss dédié si dispo
VictoryBGM = Battle victory trainer
```

Notes :
- `Name` = libellé **affiché en combat** (« <Name> <Nom> » → ex. « Obscura Leader … »). Le **nom propre** du leader (s'il en a un) va dans `trainers.txt`, pas ici (cf. Q3).
- Les héros n'ont **pas besoin** de `BattleBGM` (ils ne combattent pas comme PNJ). Leur intérêt : identité + `BaseMoney` + résolution du charset.
- `LEADER_Obscura` : utiliser `LEADER_` est cohérent avec la convention Essentials des boss à thème, mais ce **n'est pas un leader d'arène** — `OBSCURABOSS` est plus explicite. À trancher (Q3).

### 5.2 Équipes — `trainers.txt` (GABARITS, rosters réservés auteur)

> ⚠️ Espèces / niveaux / objets ci-dessous = **placeholders structurels** pour montrer le format. **L'auteur décide des vrais rosters** (cohérence types Ténèbres pour Obscura, courbe de niveaux, etc.).

```ini
#------------------------------- Boss Obscura (1ʳᵉ rencontre — exemple)
[LEADER_Obscura,Leader]            # remplacer "Leader" par le nom canon si défini
LoseText = Impossible... les saisons devaient m'obéir !
Pokemon = HOUNDOOM,XX
Pokemon = MIGHTYENA,XX
Pokemon = ...,XX
BattleBGM = Battle trainer

#------------------------------- Professeur Hyacinth (SEULEMENT s'il combat — cf. Q4)
[PROFESSOR_Hyacinth,Hyacinth]
LoseText = ...
Pokemon = ...,XX
```

- Plusieurs apparitions du boss à des niveaux croissants → utiliser le **3ᵉ champ Version** : `[LEADER_Obscura,Leader,2]`, `[...,3]` (comme les grunts `TEAMOBSCURA_M,Grunt,1..4`).
- Si Hyacinth **ne combat jamais**, **ne créer aucune entrée `trainers.txt`** pour lui (le type seul ne crashe pas tant qu'il n'est pas instancié en combat).

### 5.3 Joueurs — `metadata.txt`

Si on adopte des types héros propres (Q1 = oui), remplacer dans les blocs joueurs :
```ini
[1]
TrainerType = POKEMONTRAINER_Hero      # était POKEMONTRAINER_Red
WalkCharset = trainer_POKEMONTRAINER_Hero
RunCharset = boy_run
CycleCharset = boy_bike
SurfCharset = boy_surf
DiveCharset = boy_surf
FishCharset = boy_fish_offset
SurfFishCharset = boy_fish_offset

[2]
TrainerType = POKEMONTRAINER_Heroine   # était POKEMONTRAINER_Leaf
WalkCharset = trainer_POKEMONTRAINER_Heroine
RunCharset = girl_run
... (idem girl_*)
```
- `WalkCharset` exige `Graphics/Characters/trainer_POKEMONTRAINER_Hero.png` (et `_Heroine`). **Sans ce PNG → joueur invisible / erreur.** (cf. §6)
- Les charsets `RunCharset`/`CycleCharset`/`Surf…`/`Fish…` stock (`boy_*`, `girl_*`) peuvent être **conservés** au début (réutilisent les assets démo) ; à remplacer plus tard si art custom.
- Le **back-sprite de combat du joueur** (`Graphics/Trainers/POKEMONTRAINER_Hero_back.png`) est requis **dès qu'il a un combat** (combats rivaux, etc. utilisent le back-sprite du joueur). À prévoir (cf. Q6).

---

## 6. Dépendances assets (anti-crash F-01)

Pour **chaque identifiant** de type **utilisé**, les fichiers requis :

| Identifiant | `Graphics/Trainers/<id>.png` (combat) | `Graphics/Characters/trainer_<id>.png` (event) | `…_back.png` (si joueur/combat) |
|---|---|---|---|
| `POKEMONTRAINER_Hero` | requis (avatar Dressmenu) | **requis** (WalkCharset) | requis si combats joueur |
| `POKEMONTRAINER_Heroine` | requis | **requis** | requis si combats |
| `PROFESSOR_Hyacinth` | requis **seulement s'il combat** | requis si event utilise ce charset | non |
| `LEADER_Obscura` | **requis** (il combat) | requis si event boss utilise ce charset | non |

**Repli sans nouvel art (zéro risque de crash) :** réutiliser les identifiants **stock** déjà pourvus de PNG (`POKEMONTRAINER_Red/Leaf`, `PROFESSOR`, `ROCKETBOSS`, `RIVAL1`) et ne donner l'identité custom **que via le `Name` et le nom dans `trainers.txt`**. Inconvénient : identifiants peu lisibles dans le PBS. **Décision Q1/Q3.**

> ⚠️ Si on crée `LEADER_Obscura` (ou `OBSCURABOSS`) **et** qu'on l'instancie en combat **sans** fournir `Graphics/Trainers/LEADER_Obscura.png` → **crash identique à F-01**. **Toujours fournir le PNG avant la 1ʳᵉ instanciation** (au pire, copier `ROCKETBOSS.png` comme placeholder anti-crash, comme cela a été fait pour Marina avec Misty).

---

## 7. Questions ouvertes (à trancher par l'auteur AVANT implémentation)

- **Q1 — Héros : types custom ou stock ?** Créer `POKEMONTRAINER_Hero/Heroine` (identité propre, **nécessite charsets `trainer_…` custom**) ou garder `Red/Leaf` (zéro asset) ? *Réco : custom, mais seulement quand les charsets sont prêts.*
- **Q2 — Genre du héros :** confirmé garçon=`[1]`/fille=`[2]` ? Le rival est « du sexe opposé » : si le joueur choisit fille, le rival Orion (mâle) reste cohérent ; si le joueur choisit garçon, **Orion doit-il devenir une rivale féminine ?** (impacte sprite `RIVAL2`/genre). **Point canon à clarifier** (le lore dit « sexe opposé au héros », donc le rival devrait être à genre variable — non géré par un type fixe).
- **Q3 — Boss Obscura : identifiant et nom.** `LEADER_Obscura` vs `OBSCURABOSS` ? Le leader a-t-il un **nom propre** (à mettre dans `trainers.txt`) ou reste-t-il « le Leader » ? (Le lore ne lui donne pas de prénom.)
- **Q4 — Hyacinth combat-il ?** Si non → **pas d'entrée `trainers.txt`**, juste éventuellement un type pour le `Name`/charset d'event. Si oui (ex. combat tutoriel ou révélation finale) → roster + sprites + BGM requis.
- **Q5 — Homme mystérieux :** PNJ d'event pur (aucun PBS) ? Quel charset (custom « vieil homme » ou stock) ? À vérifier dans RPG Maker XP.
- **Q6 — Back-sprites joueur :** prévoit-on des combats où le joueur a besoin de son back-sprite custom (rival, boss) ? Si oui, `POKEMONTRAINER_Hero_back.png` / `_Heroine_back.png` requis.
- **Q7 — Rosters & courbes de niveaux** (boss Obscura multi-apparitions, Hyacinth s'il combat) : **décision de game design réservée auteur**, à documenter dans un doc d'équilibrage dédié avant implémentation.
- **Q8 — BGM dédiés** Obscura (boss) : réutiliser `Battle trainer` ou produire/importer un thème ?

---

## 8. Plan d'implémentation (après validation des Q ci-dessus)

> Ordre conçu pour ne **jamais** instancier un combat sans sprite (anti-F-01).

1. **Trancher Q1–Q8** (ce doc) ; consigner les réponses dans une section *Décisions* ici-même.
2. **Assets d'abord** (si types custom retenus) :
   - Héros : `Graphics/Characters/trainer_POKEMONTRAINER_Hero.png` + `_Heroine.png` (charsets marche, format 128×192 comme les charsets stock) ; back-sprites si Q6.
   - Boss Obscura : `Graphics/Trainers/LEADER_Obscura.png` (128×128). **Placeholder anti-crash** possible : copier `ROCKETBOSS.png`.
   - Hyacinth (si combat / charset event custom) : PNG correspondants.
3. **`trainer_types.txt`** : ajouter les nouveaux blocs (§5.1) ; décider du sort de `ROCKETBOSS` (laisser ou retirer — laisser est plus sûr s'il est référencé ailleurs).
4. **`trainers.txt`** : ajouter les équipes validées (§5.2) avec rosters auteur. Pour le boss multi-apparitions, utiliser le champ Version.
5. **`metadata.txt`** : mettre à jour blocs `[1]`/`[2]` (§5.3) **seulement après** que les charsets `trainer_…` héros existent.
6. **Recompilation PBS** : l'**auteur** lance le jeu en maintenant **Ctrl** (ou via l'éditeur) pour régénérer les `.rxdata`. *(Claude ne lance pas le jeu.)*
7. **Vérification events (RPG Maker XP, par l'auteur)** : ouvrir les maps clés (labo du professeur, points de rencontre Obscura, apparitions de l'homme mystérieux) et :
   - vérifier quels events appellent un combat de dresseur (TrainerBattle) → pointer vers les **nouveaux** identifiants ;
   - vérifier les charsets d'event des PNJ scénaristiques (Hyacinth, leader, homme mystérieux) ;
   - confirmer qu'aucun combat n'instancie un type sans PNG.
8. **Test in-game (auteur)** : déclencher chaque combat custom + vérifier l'affichage des PNJ, l'identité affichée, l'argent gagné. Seul le test RGSS valide définitivement.

### Dépendances / ordre critique
- (2) **avant** (3)/(4)/(5) : pas de type instancié sans sprite.
- (5) **avant** test joueur : charsets héros requis pour `WalkCharset`.
- (7) ne peut être fait que par l'auteur dans RPG Maker XP (maps binaires).

---

## 9. Décisions

*(à compléter par l'auteur — vide tant que les Questions ouvertes ne sont pas tranchées ; aucune implémentation PBS avant.)*
