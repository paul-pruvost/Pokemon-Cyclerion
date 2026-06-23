# Feature — Mini-quête de Willowrise « L'eau fraîche perdue »

- **Date :** 2026-06-23
- **Statut :** implémentée (map 022), **à tester en jeu** par l'auteur
- **Résumé :** Première quête annexe ajoutée par script (preuve de la chaîne d'édition `tools/rxcodec.py` + `tools/rxrender.py`). Un villageois a perdu son eau fraîche dans les hautes herbes ; le joueur la retrouve et la rapporte contre une récompense.

## Décisions (WQ-D)

- **WQ-D-1** — Lieu : **Willowrise Town (map 022)**, village de départ. Quête entièrement contenue dans une seule map (pas de cross-map en v1).
- **WQ-D-2** — Objet perdu : **FRESHWATER** (item existant, pas de modif PBS). Clin d'œil discret au thème climatique/sécheresse du canon, sans toucher au scénario principal.
- **WQ-D-3** — Récompense : **3× POTION**.
- **WQ-D-4** — Langue du texte **en jeu = anglais** (cohérent avec le texte existant du jeu, ex. « Professor Hyacinth Lab »), stocké en `bytes` ASCII comme l'existant.
- **WQ-D-5** — État de quête porté par **possession de l'objet + self-switch** (aucun switch global → zéro risque de collision) :
  - Objet caché (ev `LostFreshWater`, item ball clonée) en (30,31) : donne FRESHWATER, self-switch A → disparaît.
  - PNJ donneur (ev `WaterQuestGiver`, charset `NPC 05`) en (18,28) :
    - page 1 (script) : `if $bag.has?(:FRESHWATER)` → retire l'objet, donne 3 Potions, message, `pbSetSelfSwitch(@event_id,"A",true)` ; `else` → message « j'ai perdu mon eau fraîche… ».
    - page 2 (self-switch A) : message de remerciement.
- **WQ-D-6** — Dessin : petit **patch de hautes herbes** (tiles régulières 390/391, couche z=1, passables) autour de l'objet en (29–31, 31), pour signaler « cherche ici ». Tuiles copiées du tileset existant (rendu fiable, pas d'autotile).

## Implémentation

- 2 events ajoutés (ids 14, 15) + édition de la couche z=1 du `@data`.
- Écrit via `tools/rxcodec.py` (`save_rxdata`, backup `Map022.rxdata.bak`, garde round-trip).
- Aperçu validé via `tools/rxrender.py` (events bien formés + patch d'herbe correct).

## Reste à faire / vérifier (auteur, en jeu)

- Lancer le jeu, aller à Willowrise : parler au PNJ (18,28), trouver l'objet dans les hautes herbes (30,31), le rapporter.
- Vérifier accessibilité des cases (passabilité), rendu des hautes herbes, et que le PNJ reste cohérent après complétion.
- Si OK → passer l'entrée backlog en `DONE`.

## Limites connues (v1 de l'outillage)

- L'aperçu PNG n'affiche **pas** les sprites d'events (PNJ/objet) ni les bords d'autotiles (approximés). Le rendu en jeu (RGSS) fait foi.
- `pbSetSelfSwitch(@event_id,…)` et `$bag.has?/remove/add` : API Essentials v21.1 standard, à confirmer en jeu.
