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

- `[HOT] [DOING]` — **Mini-quête Willowrise « L'eau fraîche perdue »** : implémentée sur map 022 (PNJ + objet caché + 3 Potions + dessin hautes herbes), backup `Map022.rxdata.bak`. **À tester en jeu** puis valider `DONE` _(voir [feature](documents/feature-quete-willowrise-eau-fraiche.md))_
- `[HOT] [DOING]` — **Willowrise PNJ + panneau** (map 022) : 3 villageois (indices climatiques) + panneau d'entrée + décors. **À tester en jeu** _(voir [feature multi-zones](documents/feature-contenu-multi-agents-2026-06-23.md))_
- `[HOT] [DOING]` — **Route 1 — 1ʳᵉ perturbation climatique** (map 002) : cutscene autorun flaque qui s'évapore + homme mystérieux (canon). **À tester en jeu — vérifier cadrage caméra + non-rejouabilité** _(voir feature multi-zones)_
- `[HOT] [DOING]` — **Bramblepath — avant-poste Obscura** (map 084) : grunt `TEAMOBSCURA_F` + item Super Potion + campement dessiné. **À tester en jeu — confirmer l'event dresseur** _(voir feature multi-zones)_
- `[WARM] [DOING]` — **Pass qualité dialogues** : 100 corrections sur 11 maps custom (fautes, résidus de dev, bug Oran Berry, canon 50→60). **À relire en jeu** _(voir [feature polish](documents/feature-polish-evenements-2026-06-23.md))_

## WARM

- `[WARM] [DOING]` — **F-01** : crash 1ʳᵉ arène corrigé via **placeholder** (sprite stock Misty copié en `LEADER_Marina` battle + overworld). ⚠️ **Art final Marina à créer** → voir entrée COLD. _À valider en jeu._
- `[WARM] [DOING]` — F-03 : entrées `[033]` Oakridge City / `[106]` Route 4 ajoutées dans `map_metadata.txt`. **Reste : définir `MapPosition`** (placement région) — voir entrée dédiée ci-dessous.
- `[WARM] [DOING]` — F-07 : `Name`/`Outdoor`/`BattleBack`/`Environment` renseignés sur maps 083-086. **Reste : `MapPosition`** (placement région).
- `[WARM] [DOING]` — F-08 : maps `[005]`/`[006]` corrigées (retrait `Outdoor`/`ShowArea`/`BattleBack`, `Name = Willowrise Town`). _À vérifier en éditeur (intérieurs)._
- `[WARM] [DOING]` — F-19 : `map_metadata.txt` `[022]` → `Name = Willowrise Town`.
- `[WARM] [DOING]` — F-10/F-16 : HUD de debug retiré + `echoln` passés sous `if $DEBUG` (plugin Delta Speed Up).
- `[WARM] [TODO]` — **Placer la région Valora sur la town map** : définir les `MapPosition` des maps custom (083-086, 033, 106, Willowrise 022…) — prérequis pour finir F-03/F-07. Décision géographique à faire dans RPG Maker XP.

## COLD

- `[COLD] [TODO]` — **Art final `LEADER_Marina`** : remplacer le placeholder Misty par un sprite original (battle 128×128 + charset overworld 128×192). _(reste de F-01)_
- `[COLD] [TODO]` — Refaire l'intérieur des autres maisons de Test Town _(voir `Idées et avancements du jeu/Avancements.txt` — RPG Maker XP)_
- `[COLD] [TODO]` — Ajouter plus de détail sur la Route 1 _(voir `Idées et avancements du jeu/Avancements.txt` — RPG Maker XP)_

---

## Terminé (archive)

_(les entrées validées `DONE` par l'utilisateur sont déplacées ici)_
