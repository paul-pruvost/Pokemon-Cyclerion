# Backlog — Pokémon Cyclerion

> Toute évolution du jeu (zone, événement, mécanique, équilibrage, bug, idée) est tracée ici.
>
> **Priorités (KISS) :** `HOT` · `WARM` · `COLD` — aucune autre.
> **Statuts :** `TODO` · `DOING` · `DONE`.
>
> ⚠️ **Règle absolue :** seul l'utilisateur valide le passage en `DONE`. Claude crée/édite/déplace entre `TODO` et `DOING`, jamais jusqu'à `DONE`.

## Légende

`[PRIORITÉ] [STATUT] — Titre court` _(réf. doc/décision si applicable)_

---

> ⚠️ **À faire par l'utilisateur avant validation `DONE` :** les correctifs PBS (`map_metadata.txt`) **nécessitent une recompilation** — lancer le jeu en maintenant **Ctrl** (ou via l'éditeur) pour régénérer les `.rxdata` — puis **tester en jeu**.

## HOT

- `[HOT] [DOING]` — **Production de maps — pilote Oakridge Gym (arène 2) CONSTRUIT** : **Map108 « Oakridge Gym »** créée par script (clone du gym de Hearthvale), leader **Sylas** (badge 2 « Verdant », TM53 Energy Ball, anti-recombat), **warps des 2 sens** + **bâtiment GYM** copié dans Oakridge City (033), metadata `[108]` ajoutée. Round-trip OK + `.bak`, rendus vérifiés. **À recompiler (Ctrl) + tester en jeu** (combat, badge, warps, passabilité). _Cosmétique à peaufiner :_ intérieur encore rocheux (à re-thématiser Plante), `LoseText` Sylas en FR vs dialogues map en EN (langue à arbitrer). _(voir [design](documents/feature-map-oakridge-gym.md))_
- `[HOT] [TODO]` — **Production de maps — suite** : gyms des villes existantes (Hearthvale/Aldric) puis **villes futures** Meadowbrook(3)/Emberfall(4)/Thornbury(5)/Ridgeforth(6)/Frostgate(7) + leurs gyms, puis antres légendaires + Solcrown/Route Victoire.

- `[HOT] [DOING]` — **Mini-quête Willowrise « L'eau fraîche perdue »** : implémentée sur map 022 (PNJ + objet caché + 3 Potions + dessin hautes herbes), backup `Map022.rxdata.bak`. **À tester en jeu** puis valider `DONE` _(voir [feature](documents/feature-quete-willowrise-eau-fraiche.md))_
- `[HOT] [DOING]` — **Willowrise PNJ + panneau** (map 022) : 3 villageois (indices climatiques) + panneau d'entrée + décors. **À tester en jeu** _(voir [feature multi-zones](documents/feature-contenu-multi-agents-2026-06-23.md))_
- `[HOT] [DOING]` — **Route 1 — 1ʳᵉ perturbation climatique** (map 002) : cutscene autorun flaque qui s'évapore + homme mystérieux (canon). **À tester en jeu — vérifier cadrage caméra + non-rejouabilité** _(voir feature multi-zones)_
- `[HOT] [DOING]` — **Bramblepath — avant-poste Obscura** (map 084) : grunt `TEAMOBSCURA_F` + item Super Potion + campement dessiné. **À tester en jeu — confirmer l'event dresseur** _(voir feature multi-zones)_
- `[WARM] [DOING]` — **Pass qualité dialogues** : 100 corrections sur 11 maps custom (fautes, résidus de dev, bug Oran Berry, canon 50→60). **À relire en jeu** _(voir [feature polish](documents/feature-polish-evenements-2026-06-23.md))_

## WARM

- `[WARM] [DOING]` — **F-01** : crash 1ʳᵉ arène corrigé via **placeholder** (sprite stock Misty copié en `LEADER_Marina` battle + overworld). ⚠️ **Art final Marina à créer** → voir entrée COLD. _À valider en jeu._
- `[WARM] [DOING]` — F-03 : `MapPosition` proposés sur carte **Valora** pour `[033]` Oakridge (`0,16,4`) et `[106]` Route 4 (`0,15,1`). **Proposition à corriger en jeu** _(voir [feature placement](documents/feature-placement-town-map-valora.md))_
- `[WARM] [DOING]` — F-07 : `MapPosition` proposés sur carte **Valora** pour 083-086 (022=`0,8,13`, 083=`0,11,13`, 084=`0,13,13`, 086=`0,16,14`, 085=`0,17,14`) ; adjacences réelles respectées (Willowrise=sud R1, Driftshore=ouest R3). **Proposition à corriger en jeu** _(voir [feature placement](documents/feature-placement-town-map-valora.md))_
- `[WARM] [DOING]` — F-08 : maps `[005]`/`[006]` corrigées (retrait `Outdoor`/`ShowArea`/`BattleBack`, `Name = Willowrise Town`). _À vérifier en éditeur (intérieurs)._
- `[WARM] [DOING]` — F-19 : `map_metadata.txt` `[022]` → `Name = Willowrise Town`.
- `[WARM] [DOING]` — F-10/F-16 : HUD de debug retiré + `echoln` passés sous `if $DEBUG` (plugin Delta Speed Up).
- `[WARM] [DOING]` — **Placer les 7 maps custom + villes construites sur la town map Valora** : cases détectées par script (`floor(px/16)`, image 372×297). Posé : Willowrise `(11,11)`✅, Hearthvale `(8,8)`✅, Oakridge `(10,5)`, Driftshore `(6,13)`, Mistmere `(16,4)`, Bramblepath `(13,7)`, Routes 2/3/4 `(11,9)/(8,13)/(12,3)`. **À recompiler (Ctrl) + vérifier en jeu** _(voir [feature placement](documents/feature-placement-town-map-valora.md))_
- `[WARM] [DOING]` — **Renommages Valora (villes stock construites)** : Cedolan City → **Hearthvale City** (+ placé sur le hub `(8,7)`), Lerucean Town → **Mistmere Town**. Légende marqueurs notée (🔴 ville / 🔵 Willowrise / 🟢 naturel+légendaires / 🟤 grotte). Route Victoire `(16,16)` = **Solstice Pass** (proposé), Ligue `(17,17)` = **Aetheris Plateau** (à valider). **À recompiler + tester** _(voir [noms](documents/proposition-noms-villes-valora.md))_
- `[WARM] [TODO]` — **Re-placement GLOBAL de la Town Map sur Valora** : l'image `mapRegion.png` est la vraie carte Valora ⇒ tous les `MapPosition` stock (Cedolan, Lerucean, Routes 1/5/6/7/8, Ingido, Battle Frontier, Safari, Berth, Faraday…) sont désalignés. Méthode : matcher le graphe `map_connections.txt` aux marqueurs (hub central (8,7) ≈ Cedolan), corriger en jeu. Inclut le réalignement du cluster ville de départ (`[003]`/`[004]`/`[005]`/`[006]`) sur Willowrise _(voir feature placement + grille `documents/valora-town-map-grid-overlay.png`)_
- `[WARM] [DOING]` — **F-05 — Région renommée « Essen » → « Valora »** dans `PBS/town_map.txt` (`[0] Name`). **À recompiler + vérifier.** _(Reste : statut de la région « Tiall » `[1]` / map 075 — vestige stock à trancher, cf. F-23)_
- `[WARM] [DOING]` — **F-18 — Branding** : `Game.ini` `Title=Pokemon Test` → **Cyclerion** ; `mkxp.json` `windowTitle` → **Pokémon Cyclerion**. ⚠️ Le `Title` sert aussi de **nom du dossier de sauvegarde** : tes saves de test sous « Pokemon Test » n'apparaîtront plus (les déplacer si besoin).
- `[WARM] [DOING]` — **F-22 — Trainers fantômes retirés** : `SCHOOLBOY`/`SCHOOLGIRL` supprimés de `trainer_types.txt` (prouvés orphelins : 0 sprite, 0 référence PBS/maps). **À recompiler (Ctrl) + test.** _(voir [nettoyage](documents/feature-nettoyage-vestiges.md))_
- `[WARM] [DOING]` — **F-04 — 6 légendaires écrits dans `pokemon.txt`** (validés : BST 720 suprêmes / 600 gardiens, types canon, talents stock, movesets 12 niv.). **À recompiler (Ctrl) + tester en debug.** Reste sprites (F-04b). _(voir [légendaires](documents/feature-legendaires-creation.md))_
- `[WARM] [DOING]` — **F-13 — Types dresseurs créés** : `PROFESSOR_Hyacinth` + `LEADER_Obscura` (nom provisoire « Boss Obscura ») dans `trainer_types.txt`, sprites placeholder stock copiés (anti-crash). **À recompiler + tester.** _(voir [personnages](documents/feature-personnages-dresseurs.md))_
- `[WARM] [DOING]` — **Town Map — Ligue placée** : maps « Ingido Plateau » 035-038 → `(14,17)` (sous la Route Victoire (14,16) ; ville fin de jeu = (14,14)). **À confirmer en jeu.** _(voir [finition town map](documents/feature-townmap-finition.md))_
- `[WARM] [TODO]` — **F-12 — Décisions personnages restantes** : types héros/rival (besoin back-sprites), nom canon du boss Obscura, rosters/niveaux des équipes _(voir [personnages](documents/feature-personnages-dresseurs.md))_
- `[WARM] [TODO]` — **Town Map — confirmer marqueurs incertains restants** (gros rouges (8,7)/(12,1), 9 POI blancs, verts/marrons) sur `documents/valora-townmap-markers-all.png` _(voir [finition town map](documents/feature-townmap-finition.md))_
- `[COLD] [TODO]` — **F-20** : doublon de label « Route 4 » entre `[039]` et `[106]` — renommer l'une.
- `[WARM] [DOING]` — **F-04b — Sprites placeholder légendaires posés** : 30 fichiers (6 espèces × Front/Back/shiny×2/Icons) copiés de légendaires stock (Aetherion←Rayquaza, Chaorion←Giratina, Sprinis←Shaymin, Summis←Reshiram, Autis←Suicune, Wintis←Articuno). Relancer le jeu pour voir. **Art final à créer (COLD).**
- `[COLD] [TODO]` — **F-04c/d** : art final des 6 légendaires + (optionnel) listes de moves plus étoffées. _(items charmes : faits)_ _(voir [légendaires](documents/feature-legendaires-creation.md))_
- `[WARM] [DOING]` — **Rosters dresseurs collés** : **Belladon** (Boss Obscura, Nv 22-26, météo+Ténèbres, as Houndoom) + **Pr Hyacinth** (post-game, Plante/Fée Nv 54-57) ajoutés à `trainers.txt`. **À recompiler + tester.** _(voir [rosters](documents/feature-rosters-obscura-hyacinth.md))_
- `[WARM] [DOING]` — **F-21 Faune collée** : 5 tables Land (Route 1→4, densité 21, 12 slots) dans `encounters.txt` ; Route 4 4→12 slots. **À recompiler + tester.** _(voir [faune](documents/feature-faune-routes.md))_
- `[WARM] [DOING]` — **Items charmes créés** : Blaze/Tide/Frost Charm + **Chroma Charm** ajoutés à `items.txt` (Key Items, calqués sur TempestCharm). **À recompiler.**
- `[WARM] [DOING]` — **Ligue renommée** : maps 035-038 « Ingido Plateau » → **Aetheris Plateau** (placées (14,17)). Route Victoire = Solstice Pass, ville fin de jeu (14,14) = Solcrown City (noms figés).
- `[WARM] [DOING]` — **F-14 — Données des 8 arènes implémentées** : 7 types `LEADER_*` (Sylas/Pernelle/Pyra/Dahlia/Garrick/Gelida/Aldric) + équipes (niv. 19→48) dans les PBS + **sprites placeholder** (Erika/Blaine/Koga/Brock/Lance…). **À recompiler + tester.** _(voir [8 arènes](documents/feature-8-arenes-valora.md))_
- `[COLD] [TODO]` — **F-14 reste** : maps d'arènes + puzzles (RMXP) + events de salle (combat/badge) + MT/objets récompense + art final des Champions. _(les villes des arènes 2-8 n'existent pas encore comme maps)_
- `[WARM] [DOING]` — **Events scénario — B4 fait** : PNJ rumeur Team Obscura ajouté à Willowrise (map 022, ev20, EN), backup `.bak`, round-trip OK. **À tester en jeu.** Plan complet des autres beats prêt _(voir [events scénario](documents/feature-events-scenario.md))_
- `[WARM] [TODO]` — **Events scénario — beats restants** : B1-B7 faisables sur maps existantes (labo 004, Route 1 002, Bramblepath 084…) ; 3 beats bloqués (maps à créer en RMXP) _(voir [events scénario](documents/feature-events-scenario.md))_
- `[WARM] [DOING]` — **Town map — placements stock confiance** : Route 1 (11,10), Route 6 (7,8), Route 7 (9,8), Route 3bis (16,3) recalés depuis `map_connections`. Reste (Battle Frontier, Safari, îles, Routes 4/5/8, Natural Park) **à confirmer** via marqueurs 🟢/🟤.
- `[COLD] [TODO]` — **Créer le PBS personnages** (types/équipes héros, boss Obscura, Pr Hyacinth) après validation des décisions + fourniture des sprites _(voir [personnages](documents/feature-personnages-dresseurs.md))_
- `[COLD] [TODO]` — **F-23** : purge progressive des vestiges démo (Battle Frontier 052-065, Safari 066-068, maps 069-075, région Tiall, leaders Kanto). ⚠️ Les `TEAMROCKET_*` sont référencés par `cup_*_trainers.txt` (les retirer casse la compile PBS) ; lié à F-14 (refonte arènes) + RPG Maker XP _(voir [nettoyage](documents/feature-nettoyage-vestiges.md))_

## COLD

- `[COLD] [TODO]` — **Art final `LEADER_Marina`** : remplacer le placeholder Misty par un sprite original (battle 128×128 + charset overworld 128×192). _(reste de F-01)_
- `[COLD] [TODO]` — Refaire l'intérieur des autres maisons de Test Town _(voir `Idées et avancements du jeu/Avancements.txt` — RPG Maker XP)_
- `[COLD] [TODO]` — Ajouter plus de détail sur la Route 1 _(voir `Idées et avancements du jeu/Avancements.txt` — RPG Maker XP)_

---

## Terminé (archive)

_(les entrées validées `DONE` par l'utilisateur sont déplacées ici)_
