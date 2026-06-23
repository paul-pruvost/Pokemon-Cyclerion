# Feature — Contenu multi-zones (3 agents Opus 4.8) — 2026-06-23

- **Date :** 2026-06-23
- **Statut :** implémenté (maps 002, 022, 084), **à tester en jeu** par l'auteur
- **Résumé :** Trois zones de contenu ajoutées par script en parallèle (3 agents Opus 4.8), via `tools/rxcodec.py` + `tools/rxrender.py` + `tools/EDITING_PLAYBOOK.md`. Round-trip byte-parfait et backup `.bak` sur chaque map.

## Zone A — Willowrise Town (map 022) : ambiance + entrée

- **WZ-D-1** — 3 PNJ d'ambiance (ev16 `VillagerWell` @22,9 ; ev17 `VillagerEast` @30,24 ; ev18 `VillagerWest` @12,28), dialogues anglais avec **2 indices climatiques subtils** (puits qui baisse, saisons brouillées) cohérents avec le canon, sans spoiler.
- **WZ-D-2** — Panneau d'entrée (ev19 `WillowriseSign` @22,1, event invisible sur tuile panneau 1337) : « Willowrise Town » + accroche.
- **WZ-D-3** — Décors dessinés (z=1) : panneau 1337, parterres fleurs 1340/1341, buissons 859. Aucun chemin bloqué.
- Coexiste avec la [quête « eau fraîche »](feature-quete-willowrise-eau-fraiche.md) (ev14/15) — préservée. Total 19 events.

## Zone B — Route 1 (map 002) : 1ʳᵉ perturbation climatique (CANON)

Hook du scénario principal (cf. [lore-scenario-principal](lore-scenario-principal.md)) : la flaque qui s'évapore + l'homme mystérieux.

- **RZ-D-1** — ev32 `ClimatePuddle` @12,52 : flaque = **event** (graphic tuile d'eau 1086, `through=true`) ; page 2 (self-switch A) invisible = « évaporée ». Aucune géométrie de tuile modifiée.
- **RZ-D-2** — ev33 `MysteriousMan` @13,53 : charset `NPC 10` (vieil homme) ; apparaît via self-switch A, repart via self-switch B. Identité (grand-père) **non révélée** ici (cf. [lore-twists-familiaux](lore-twists-familiaux.md)).
- **RZ-D-3** — ev34 `ClimateScene` @11,56 : cutscene **autorun** (trigger 3, sans condition, jouée une fois) : caméra → flaque, flash (`225`), évaporation (self-switch A de ev32), apparition de l'homme, mise en garde sur le dérèglement + **Team Obscura** (sans détails), il repart, puis self-switch A de ev34 (page neutre stoppe l'autorun).
- **RZ-D-4** — **Zéro switch global** : toute la logique via self-switches A/B des ev32/33/34. Patterns (`smooth_scroll_to_tile`, `225`, `pbSetSelfSwitch`…) copiés de scènes existantes (ev16/19 de la map).

## Zone C — Bramblepath Forest (map 084) : avant-poste Obscura

Obscura était **déjà présent** (cinématique « Mysterious Man » sur la capture de Sprinis, 4 grunts, boss, quête Tempest Charm) → étoffé, pas dupliqué.

- **BZ-D-1** — ev24 grunt `TEAMOBSCURA_F` @53,45 (`Trainer(2)`, clone fidèle d'un grunt existant), dialogue menaçant.
- **BZ-D-2** — ev25 item ball `:SUPERPOTION` @51,45, gardée près du grunt.
- **BZ-D-3** — Campement dessiné (z=1) : caisses 746/754, rochers 1207/1287, buisson 859. Colonne centrale et passages libres.

## Vérification (faite)

- Les 3 maps : `roundtrip_ok` **True** après écriture, `.bak` créé, nouveaux events présents (002 : 32/33/34 ; 022 : 16-19 ; 084 : 24/25). Aperçus PNG regardés (dessins OK, layout praticable).

## ⚠️ À TESTER EN JEU (runtime non vérifiable hors RGSS)

- **Route 1 — autorun & caméra** (RZ-D-3) : la scène se lance à l'entrée sud ; vérifier le **cadrage caméra** et que la flaque/l'homme s'affichent ; qu'elle ne se **rejoue pas**. `smooth_scroll_to_tile`/`smooth_center_camera_on_player` supposés dispo (repris de la map). Si changement de page lent, ajouter un `106` après les `pbSetSelfSwitch`.
- **Bramblepath — event dresseur** (BZ-D-1) : `TrainerBattle.start(:TEAMOBSCURA_F,"Grunt",2)` cloné ; `[TEAMOBSCURA_F,Grunt,2]` existe dans `trainers.txt`. À confirmer.
- **Flaque = graphic tuile** (ev32 `tile_id=1086`) : confirmer l'affichage de l'eau.
- Passabilité des décors et accessibilité des objets/PNJ.

## Note outillage

`copy.deepcopy` lève une `RecursionError` sur les objets rubymarshal imbriqués → cloner via `loads(faithful_writes(obj))` (corrigé dans `tools/EDITING_PLAYBOOK.md`).
