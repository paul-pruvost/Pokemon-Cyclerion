# Feature — Rosters Boss Obscura & Pr Hyacinth (proposition prête-à-coller)

- **Date :** 2026-06-24
- **Auteur/source :** Claude (proposition de game design — données dresseurs)
- **Résumé :** Propositions d'**équipes** (`trainers.txt`) pour les deux types de dresseur scénaristiques déjà déclarés dans `trainer_types.txt` mais sans équipe : **`LEADER_Obscura`** (« Boss Obscura », père du rival) et **`PROFESSOR_Hyacinth`**. Rosters thématiques alignés sur le lore (idéologie climat/saisons), avec fourchettes de niveaux selon l'avancement scénaristique. **Document de décision uniquement — aucun PBS n'est modifié ici.**

> ⚖️ **Règle d'or.** Les rosters, niveaux, objets et capacités sont des **décisions de game design réservées à l'auteur**. Les équipes ci-dessous sont des **gabarits prêts-à-coller à valider**, pas du canon. Tant que les *Questions ouvertes* (§5) ne sont pas tranchées, **rien n'est écrit dans `trainers.txt`**.

> 🔗 Complète [feature-personnages-dresseurs](feature-personnages-dresseurs.md) (support PBS des personnages : types, sprites, anti-crash F-01) et [feature-rosters](feature-personnages-dresseurs.md). Ce doc se concentre sur les **deux équipes manquantes**.

---

## 1. État vérifié (sources du projet)

- `trainer_types.txt` contient déjà :
  - `[LEADER_Obscura]` → `Name = Boss Obscura`, `Gender = Male`, `BaseMoney = 100`. **Pas de `BattleBGM`/`VictoryBGM`.**
  - `[PROFESSOR_Hyacinth]` → `Name = Professor`, `Gender = Male`, `BaseMoney = 100`.
- `trainers.txt` : **aucune équipe** pour ces deux types (vérifié — le fichier s'arrête à la Route 4, dernier dresseur `CRUSHKIN`).
- ⚠️ **Anti-crash F-01** : instancier un combat avec ces types **sans** `Graphics/Trainers/LEADER_Obscura.png` / `PROFESSOR_Hyacinth.png` = **crash garanti**. À vérifier/fournir **avant** la première instanciation (au pire, placeholder = copie d'un sprite stock comme `ROCKETBOSS.png`).

### Format `trainers.txt` (rappel, d'après les entrées existantes)
En-tête `[TYPE,Nom]` ou `[TYPE,Nom,Version]` (Version = entier qui distingue plusieurs équipes du même type+nom, ex. grunts `TEAMOBSCURA_M,Grunt,1..4`). Puis :
- `LoseText` (obligatoire), `AfterBattleText` (optionnel).
- `Pokemon = ESPECE,NIVEAU` (1 à 6 fois) ; lignes **indentées** optionnelles juste après : `Moves`, `IV`, `Ability` (ou `AbilityIndex`), `Item`, `Nature`, etc.
- `BattleBGM` (optionnel, override).

Exemple existant (grunt) :
```
[TEAMOBSCURA_F,Grunt,4]
LoseText = Ugh... snuffed out so easily?!
Pokemon = ZUBAT,8
Pokemon = HOUNDOUR,10
```

> Le rival `RIVAL1,Orion` montre l'usage de `Moves` + `IV` indentés. Les `Item`/`Ability`/`Nature` ne sont pas encore utilisés dans ce projet mais sont standard Essentials v21.1.

---

## 2. Cohérence niveaux (courbe observée dans le jeu)

Pour ancrer les fourchettes (le jeu n'a aujourd'hui de contenu que jusqu'à la Route 4) :

| Repère existant | Niveaux |
|---|---|
| Grunts Obscura (Bramblepath, map 084) | 8–10 |
| Selene (mini-boss Obscura) | 11–12 |
| Marina (1ʳᵉ arène, Driftshore) | 15–17 |
| Dresseurs Route 4 | 15–17 |

→ Le **Boss Obscura** doit se situer **bien au-dessus** des grunts et au moins au niveau d'une arène majeure ; ses apparitions s'échelonnent au fil du scénario (capture des 4 gardiens, puis affrontement final). On propose donc **3 variantes** de niveaux croissants.

---

## 3. Thématique des rosters (alignée lore)

Sources : [team-obscura](lore-team-obscura.md), [scenario-principal](lore-scenario-principal.md), [twists-familiaux](lore-twists-familiaux.md), [personnages](lore-personnages.md).

- Le leader **veut contrôler les saisons / le climat** (réchauffement imputé aux 5 légendaires). → Roster bâti autour du **contrôle de la météo** : invocateurs de soleil, pluie, tempête de sable, grêle (Drought / Drizzle / Sand Stream / Snow Warning), exploitant chacun une « saison » détournée.
- Cohérence avec les **grunts** (déjà type Ténèbres/Poison : Purrloin, Houndour, Murkrow, Stunky, Gastly…). → Le boss conserve une **épine dorsale Ténèbres** (il dirige les mêmes troupes), évoluée et plus dangereuse (Houndoom, Honchkrow, Liepard…), couronnée par un **as** Ténèbres puissant.
- **Exclusion stricte** des 6 légendaires custom (Aetherion, Chaorion, Sprinis/Summis/Autis/Wintis) : ils ont un **rôle scénaristique à part** (capturés/relâchés), jamais dans une équipe de dresseur.
- **Espèces toutes vérifiées présentes** dans `pokemon.txt` ; moves dans `moves.txt` ; abilities dans `abilities.txt` (voir §6).

Lecture symbolique des 4 météo-invocateurs (les « 4 saisons asservies » que le boss prétend maîtriser) :
- **Ninetales** (Drought) → été/sécheresse (le drame des vignes brûlées de sa famille).
- **Pelipper** (Drizzle) → automne/pluies.
- **Hippowdon** (Sand Stream) → climat aride/désertification.
- **Vanilluxe** (Snow Warning) → hiver/grêle.

---

## 4. Propositions prêtes-à-coller — `trainers.txt`

### 4.A — Boss Obscura (3 variantes de niveaux)

> Même type+nom `[LEADER_Obscura,Leader]` ; on distingue les apparitions par le **3ᵉ champ Version** (`,2`, `,3`), exactement comme les grunts. **Coller la/les variantes correspondant aux moments scénaristiques effectivement implémentés.** Le lore ne donne **pas de prénom** au leader → on garde le nom de combat `Leader` (affiché « Boss Obscura Leader »). Si un prénom est décidé, remplacer `Leader` partout (Q-OH-3).

#### Variante 1 — Mi-jeu (1ʳᵉ vrai affrontement) — niveaux ~22–26
Le boss n'a pas encore tous ses météo-invocateurs ; équipe partielle, plus agressive que défensive.

```ini
#-------------------------------
# Boss Obscura — mi-jeu (1er affrontement)
#-------------------------------
[LEADER_Obscura,Leader]
LoseText = Impossible... Les saisons devaient m'obéir, pas ce gamin !
AfterBattleText = Profite de ta victoire. Bientôt, je n'aurai plus besoin de me battre : le climat lui-même sera mon armée.
Pokemon = MIGHTYENA,22
    Item = SITRUSBERRY
    Moves = CRUNCH,FIREFANG,THUNDERFANG,SUNNYDAY
Pokemon = LIEPARD,23
    Moves = NIGHTSLASH,SUCKERPUNCH,FAKEOUT,NASTYPLOT
Pokemon = TORKOAL,23
    Ability = DROUGHT
    Item = CHARCOAL
    Moves = FLAMETHROWER,SOLARBEAM,EARTHPOWER,BODYPRESS
Pokemon = HONCHKROW,25
    Item = DUSKSTONE
    Moves = DARKPULSE,HEATWAVE,HURRICANE,SUCKERPUNCH
Pokemon = HOUNDOOM,26
    Ability = FLASHFIRE
    Item = SITRUSBERRY
    Moves = DARKPULSE,FIREBLAST,SUNNYDAY,NASTYPLOT
BattleBGM = Battle trainer
```

#### Variante 2 — Tardif / avant-ligue (après captures de gardiens) — niveaux ~38–42
Le boss a « domestiqué » les 4 météos ; équipe complète à 6, chaque membre exploite une saison.

```ini
#-------------------------------
# Boss Obscura — pré-ligue (climat maîtrisé)
#-------------------------------
[LEADER_Obscura,Leader,2]
LoseText = Non... Le climat parfait m'échappe encore... à cause de toi !
AfterBattleText = Tu crois avoir gagné ? Les légendaires, eux, ne se rendront pas aussi facilement que moi.
Pokemon = NINETALES,38
    Ability = DROUGHT
    Item = HEATROCK
    Moves = FIREBLAST,SOLARBEAM,NASTYPLOT,WILLOWISP
Pokemon = PELIPPER,38
    Ability = DRIZZLE
    Item = DAMPROCK
    Moves = HURRICANE,HYDROPUMP,SCALD,ROOST
Pokemon = HIPPOWDON,39
    Ability = SANDSTREAM
    Item = SMOOTHROCK
    Moves = EARTHQUAKE,STONEEDGE,SLACKOFF,YAWN
Pokemon = VANILLUXE,39
    Ability = SNOWWARNING
    Item = ICYROCK
    Moves = BLIZZARD,FREEZEDRY,FLASHCANNON,AURORAVEIL
Pokemon = HONCHKROW,40
    Item = LIFEORB
    Moves = DARKPULSE,HEATWAVE,HURRICANE,SUCKERPUNCH
Pokemon = HOUNDOOM,42
    Ability = FLASHFIRE
    Item = LIFEORB
    Moves = DARKPULSE,FIREBLAST,SOLARBEAM,NASTYPLOT
BattleBGM = Battle trainer
```

#### Variante 3 — Affrontement final (montée en puissance) — niveaux ~50–54
Identique en composition à la V2 mais relevée ; **as Ténèbres** remplacé par un poids lourd (Hydreigon) pour le climax.

```ini
#-------------------------------
# Boss Obscura — affrontement final
#-------------------------------
[LEADER_Obscura,Leader,3]
LoseText = Tout ça... pour rien ? Le réchauffement nous engloutira tous, et c'est TOI qui l'auras voulu !
AfterBattleText = ...Peut-être que je me suis trompé de combat depuis le début.
Pokemon = NINETALES,50
    Ability = DROUGHT
    Item = HEATROCK
    Moves = FIREBLAST,SOLARBEAM,NASTYPLOT,WILLOWISP
Pokemon = PELIPPER,50
    Ability = DRIZZLE
    Item = DAMPROCK
    Moves = HURRICANE,HYDROPUMP,SCALD,ROOST
Pokemon = HIPPOWDON,51
    Ability = SANDSTREAM
    Item = LEFTOVERS
    Moves = EARTHQUAKE,STONEEDGE,SLACKOFF,YAWN
Pokemon = VANILLUXE,51
    Ability = SNOWWARNING
    Item = ICYROCK
    Moves = BLIZZARD,FREEZEDRY,FLASHCANNON,AURORAVEIL
Pokemon = HOUNDOOM,52
    Ability = FLASHFIRE
    Item = LIFEORB
    Moves = DARKPULSE,FIREBLAST,SOLARBEAM,NASTYPLOT
Pokemon = HYDREIGON,54
    Ability = LEVITATE
    Item = LIFEORB
    Moves = DARKPULSE,DRACOMETEOR,FIREBLAST,FLASHCANNON
BattleBGM = Battle trainer
```

> **Note BGM :** `[LEADER_Obscura]` n'a pas de `BattleBGM`/`VictoryBGM` dans `trainer_types.txt`. Tant qu'aucun thème dédié n'est ajouté, l'override `BattleBGM = Battle trainer` ci-dessus (déjà utilisé partout dans le projet) évite le silence. Si un thème boss est importé plus tard, ajouter `BattleBGM`/`VictoryBGM` au **type** plutôt qu'à chaque équipe (Q-OH-5).

### 4.B — Pr Hyacinth (combat **optionnel** — à coller SEULEMENT si Q-OH-1 = oui)

Le lore fait d'Hyacinth un **mentor bienveillant et repenti** ([personnages](lore-personnages.md), [twists-familiaux](lore-twists-familiaux.md)) : il **n'est pas un antagoniste** et n'a aucune scène de combat scénarisée requise. **Recommandation par défaut : pas d'entrée `trainers.txt`** (le type seul ne crashe pas tant qu'il n'est pas instancié en combat).

**Si** l'auteur veut un combat (deux cadres cohérents avec le lore) :

#### Option a — Combat tutoriel (tout début, niveaux ~5)
Petite équipe douce, rôle pédagogique (montrer les bases). Le mentor « teste » le héros.

```ini
#-------------------------------
# Pr Hyacinth — combat tutoriel (optionnel)
#-------------------------------
[PROFESSOR_Hyacinth,Hyacinth]
LoseText = Ha ! Voilà exactement ce que j'espérais voir. Tu es prêt·e pour le voyage.
AfterBattleText = Prends soin de ces Pokémon... et n'oublie jamais : ce sont des partenaires, pas des outils.
Pokemon = PIDGEY,5
Pokemon = EEVEE,6
```

#### Option b — Combat post-game (mentor de haut niveau, niveaux ~55)
Après la Ligue : le professeur révèle son passé et offre un dernier défi de prestige (équipe « héritage » de chercheur).

```ini
#-------------------------------
# Pr Hyacinth — défi post-game (optionnel)
#-------------------------------
[PROFESSOR_Hyacinth,Hyacinth]
LoseText = Magnifique. Tu portes mieux que moi le poids de cette région.
AfterBattleText = J'ai cofondé Obscura par orgueil, autrefois. Toi, tu protèges Valora par cœur. C'est toute la différence.
Pokemon = NINETALES,54
    Ability = DROUGHT
Pokemon = ESPEON,55
Pokemon = AMBIPOM,55
Pokemon = TANGROWTH,55
Pokemon = ALAKAZAM,56
Pokemon = ARCANINE,57
```

> Les deux options Hyacinth sont **mutuellement exclusives** (une seule entrée `[PROFESSOR_Hyacinth,Hyacinth]` possible sans champ Version). Si l'auteur veut **les deux** (tutoriel + post-game), ajouter une Version : `[PROFESSOR_Hyacinth,Hyacinth,2]` pour la seconde.

---

## 5. Questions ouvertes (à trancher AVANT toute écriture PBS)

- **Q-OH-1 — Hyacinth combat-il ?** Défaut recommandé : **non** (pas d'entrée). Si oui : Option a (tutoriel) ou b (post-game) ou les deux (Versions). Décision réservée auteur.
- **Q-OH-2 — Niveaux exacts du Boss Obscura.** Les 3 variantes (22–26 / 38–42 / 50–54) sont **indexées sur l'avancement** ; à recaler quand les arènes/gardiens intermédiaires seront placés (le jeu s'arrête aujourd'hui Route 4 / arène 1). Combien d'apparitions du boss exactement ?
- **Q-OH-3 — Nom propre du leader ?** Le lore n'en donne pas. Garde-t-on le nom de combat `Leader` (« Boss Obscura Leader ») ou lui attribue-t-on un prénom (à reporter dans tous les en-têtes) ?
- **Q-OH-4 — Objets tenus.** Validés ? (Heat/Damp/Smooth/Icy Rock prolongent la météo ; Life Orb pour l'offensive ; Sitrus/Leftovers pour la survie.) Tous **vérifiés présents** dans `items.txt` (§6) ; reste une décision de design (équilibrage), pas de faisabilité.
- **Q-OH-5 — BGM Obscura.** Réutilise-t-on `Battle trainer` ou importe-t-on un thème boss dédié (à mettre sur le **type** `[LEADER_Obscura]`) ?
- **Q-OH-6 — Sprites (anti-F-01).** `Graphics/Trainers/LEADER_Obscura.png` existe-t-il ? Et `PROFESSOR_Hyacinth.png` si Hyacinth combat ? Sinon fournir (au pire placeholder `ROCKETBOSS.png` / `PROFESSOR.png`) **avant** la 1ʳᵉ instanciation.
- **Q-OH-7 — Difficulté.** EV/IV/Nature non spécifiés (laisse les défauts Essentials). Veut-on un boss « tryhard » (IV 31, EV répartis, Natures) pour le combat final ? À documenter si oui.

---

## 6. Vérifications faites (existence des entités citées)

Toutes vérifiées présentes dans les PBS du projet le 2026-06-24 :

- **Espèces** (`pokemon.txt`) : MIGHTYENA, LIEPARD, TORKOAL, HONCHKROW, HOUNDOOM, NINETALES, PELIPPER, HIPPOWDON, VANILLUXE, HYDREIGON. (Hyacinth opt. : PIDGEY, EEVEE, ESPEON, AMBIPOM, TANGROWTH, ALAKAZAM, ARCANINE — espèces stock Essentials, présentes.)
- **Abilities** (`abilities.txt`) : DROUGHT, DRIZZLE, SANDSTREAM, SNOWWARNING vérifiées. Cohérence : Torkoal (DROUGHT = 2ᵉ ability), Ninetales (DROUGHT = hidden), Pelipper (DRIZZLE = 2ᵉ), Hippowdon (SANDSTREAM = 1ʳᵉ), Vanilluxe (SNOWWARNING = 2ᵉ), Houndoom (FLASHFIRE = 2ᵉ), Hydreigon (LEVITATE). → l'usage de `Ability = X` (ID direct) est volontaire pour **forcer la bonne capacité** sans dépendre de l'index ; c'est supporté par Essentials v21.1.
- **Moves** (`moves.txt`) — **tous vérifiés présents** : CRUNCH, NIGHTSLASH, SUCKERPUNCH, DARKPULSE, FOULPLAY, FLAMETHROWER, FIREBLAST, HEATWAVE, SUNNYDAY, SOLARBEAM, EARTHQUAKE, HYDROPUMP, SCALD, HURRICANE, BLIZZARD, ICEBEAM, DRAGONPULSE, FIREFANG, THUNDERFANG, FAKEOUT, EARTHPOWER, BODYPRESS, WILLOWISP, ROOST, STONEEDGE, SLACKOFF, YAWN, FREEZEDRY, FLASHCANNON, AURORAVEIL, DRACOMETEOR, NASTYPLOT.
- **Items** (`items.txt`) — **tous vérifiés présents** : SITRUSBERRY, CHARCOAL, DUSKSTONE, HEATROCK, DAMPROCK, SMOOTHROCK, ICYROCK, LIFEORB, LEFTOVERS.
- 🛈 Note : SNOWSCAPE **n'existe pas** en v21.1 → on utilise bien HAIL / Snow Warning + Aurora Veil. Toutes les espèces/moves/abilities/items des rosters ci-dessus sont donc confirmés ; le compilateur PBS ne devrait rejeter aucun ID.

---

## 7. Prochaines étapes (après validation des Q)

1. Trancher Q-OH-1 à Q-OH-7 (consigner les réponses ici, section *Décisions*).
2. **Sprites d'abord** (anti-F-01) : confirmer/fournir `LEADER_Obscura.png` (+ `PROFESSOR_Hyacinth.png` si combat).
3. Coller dans `trainers.txt` la/les variantes validées (auteur ou Claude, après feu vert explicite).
4. Vérifier moves/items restants (§6) dans les PBS.
5. **Recompilation PBS** (auteur, lance le jeu en maintenant Ctrl).
6. **Test in-game** (auteur) : déclencher chaque combat, vérifier identité affichée, météo, argent gagné. Seul le test RGSS valide.

## 8. Décisions

*(à compléter par l'auteur — vide tant que les Questions ouvertes ne sont pas tranchées ; aucune écriture PBS avant.)*
