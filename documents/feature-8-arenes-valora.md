# Feature — Design des 8 arènes de Valora

- **Date :** 2026-06-24
- **Auteur/source :** Claude (proposition de design, audit **F-14**) — **à valider par l'auteur**
- **Statut :** Phase de planification (Phase 3). **Aucun PBS n'est modifié** par ce document (règle d'or : on documente d'abord). Les équipes, niveaux, gimmicks et récompenses ci-dessous sont des **propositions** ; une fois validées par l'auteur, elles deviennent canon et pourront être implémentées (`trainers.txt`, events de map, `map_metadata.txt`).
- **Résumé :** structure complète des 8 arènes de la région Valora, alignée sur le canon des 4 gardiens des saisons. Met en avant le **quatuor des saisons** (arènes 2 / 4 / 6 / 7 = Printemps / Été / Automne / Hiver), écho jouable et anticipé des gardiens Sprinis / Summis / Autis / Wintis.

---

## 0. Cadre & contraintes (rappel canon)

Sources lues avant rédaction :

- [Lore — Légendaires des saisons](lore-legendaires-saisons.md) : 4 gardiens et leurs types —
  **Sprinis** (Plante/Fée, Printemps), **Summis** (Feu/Dragon, Été),
  **Autis** (Eau/Spectre, Automne), **Wintis** (Glace/Psy, Hiver).
- [Lore — Scénario principal](lore-scenario-principal.md) : aventure classique badges + Ligue, perturbations climatiques croissantes, plan d'Obscura sur les gardiens.
- [Lore — Histoire de la région](lore-histoire-region.md) : catastrophe il y a 60 ans, retrait d'Aetherion, barrière des 4 gardiens.
- [Lore — Personnages](lore-personnages.md) : héros, rival, prof. Hyacinth, Belladon (leader Obscura).
- [Proposition noms de villes](proposition-noms-villes-valora.md) : cases town map.
- `PBS/pokemon.txt` : **dex national complet** disponible + custom `AETHERION/CHAORION/SPRINIS/SUMMIS/AUTIS/WINTIS`. Toutes les espèces citées ci-dessous existent dans le PBS.
- `PBS/trainers.txt` : **Marina** déjà implémentée (badge 1, équipe `HORSEA 15 / DEWOTT 16 / LOMBRE 17`) ; boss Obscura **Belladon** ~niv. 22-26 (repère mi-jeu).

### Ancrage : le « quatuor des saisons »

Les arènes **2, 4, 6, 7** forment un quatuor thématique calqué sur les 4 gardiens. Ce n'est PAS un hasard de design : c'est un **clin d'œil diégétique** — ces régions sont historiquement marquées par la saison de leur gardien, et leurs Champions cultivent le type associé. Le joueur ressent ainsi la mécanique des saisons **bien avant** la révélation du plan d'Obscura.

| Arène | Saison | Type d'arène | Gardien en écho | Type du gardien |
|------|--------|--------------|------------------|-----------------|
| 2 — Oakridge | 🌱 Printemps | Plante | **Sprinis** | Plante/Fée |
| 4 — Emberfall | 🔥 Été | Feu | **Summis** | Feu/Dragon |
| 6 — Ridgeforth | 🍂 Automne | Roche/Sol | **Autis** | Eau/Spectre |
| 7 — Frostgate | ❄️ Hiver | Glace | **Wintis** | Glace/Psy |

> ⚠️ Décalage de type assumé : l'arène **Automne** est **Roche/Sol** (saison de la terre qui se dénude, des récoltes, des éboulis), alors que le gardien Autis est **Eau/Spectre** (forêt marécageuse d'arbres morts). C'est volontaire : l'arène reflète **l'ambiance de la saison**, pas le type exact du gardien. Voir _Questions ouvertes_ Q3 pour un choix alternatif (arène Spectre).

### Courbe de niveaux (badge 1 → 8)

Repère imposé : Marina (badge 1) plafonne à **niv. 17**. On garde une progression régulière (~+5 niv. par badge sur l'ace), bornée pour rester sous le repère League. Belladon (mi-jeu, ~niv. 22-26) tombe naturellement **après le badge 3-4**.

| Badge | Arène | Ace (niv.) | Cap équipe |
|------|-------|-----------|-----------|
| 1 | Driftshore | 17 | 15-17 |
| 2 | Oakridge | 21 | 19-21 |
| 3 | Meadowbrook | 25 | 23-25 |
| 4 | Emberfall | 30 | 28-30 |
| 5 | Thornbury | 34 | 32-34 |
| 6 | Ridgeforth | 39 | 37-39 |
| 7 | Frostgate | 43 | 41-43 |
| 8 | Hearthvale | 48 | 45-48 |

> Tous les Champions ont **3 Pokémon** jusqu'au badge 4, puis **4 Pokémon** à partir du badge 5 (montée de difficulté), sauf le badge 8 (Aldric) qui en a **5**. À ajuster selon le ressenti de test.

---

## 1. Driftshore City — Eau 💧 (badge 1) — **Marina** *(existe déjà)*

- **Ville / case town map :** Driftshore City `(6,13)`, côte sud-ouest.
- **Type :** Eau.
- **Leader : Marina** *(déjà implémentée — ne pas réinventer son équipe sans validation).*
- **Personnalité / accroche :** surfeuse au calme olympien ; parle en métaphores de marée (« garde ton équilibre quand la vague monte »). Première vraie épreuve, pédagogue.
- **Gimmick de puzzle :** parcours sur **radeaux / courants** (tiles d'eau à courant directionnel) ; le joueur doit suivre le bon courant et utiliser des **interrupteurs de vannes** qui inversent le sens du courant pour atteindre la Championne. Combats de dresseurs (nageurs, marins) sur les îlots intermédiaires.
- **Équipe (ACTUELLE, conservée) :**
  - `HORSEA` 15 · `DEWOTT` 16 · `LOMBRE` 17 (ace).
- **Récompense :** Badge 1 + **CT/MT « Aqua Jet »** (ou Water Pulse, selon ce qui est implémenté) + **5 Potions** ou objet de soin de début.

---

## 2. Oakridge City — Plante 🌱 Printemps (badge 2) — **Sylas** · *quatuor des saisons*

- **Ville / case town map :** Oakridge City `(10,5)`, nord-ouest, bocage verdoyant.
- **Type :** Plante. **Saison : Printemps** (écho de **Sprinis**, gardien Plante/Fée).
- **Leader : Sylas.**
- **Personnalité / accroche :** jardinier-botaniste posé, jeune, optimiste ; voit chaque dresseur comme « une graine à faire germer ». Glisse une réplique sur « la saison qui s'éveille » (foreshadowing du gardien printanier, sans le nommer).
- **Gimmick de puzzle :** **labyrinthe de haies** qui « poussent » : des dalles de pression font surgir/abaisser des barrières végétales, ouvrant le chemin. Variante simple : pousser des **billots/souches** pour franchir des fosses.
- **Équipe (cap 19-21) :**
  - `PETILIL` 19 · `SUNKERN` 19 · `LILLIGANT` 21 (ace, light printanière).
  - *Alt. ace plus offensive :* `ROSELIA` 21.
- **Récompense :** Badge 2 + **MT « Magical Leaf »** (clin d'œil Plante/Fée → Sprinis) + **objet incubateur / graine** thématique (ex. Miracle Seed).

---

## 3. Meadowbrook Town — Insecte 🐛 (badge 3) — **Pernelle**

- **Ville / case town map :** Meadowbrook `(12,7)`, plaines centrales (proche de Bramblepath Forest `(13,7)`).
- **Type :** Insecte.
- **Leader : Pernelle.**
- **Personnalité / accroche :** entomologiste excentrique et enthousiaste, parle vite, collectionne tout ; sous-estime les débutants à tort. Décrit ses insectes comme « la vraie armée silencieuse de la prairie ».
- **Gimmick de puzzle :** **toiles d'araignée** ralentissantes + **passages bas** (tunnels) où l'on doit suivre des traces de phéromones (tiles colorées) pour trouver la sortie ; faux chemins gardés par des dresseurs (collectionneurs d'insectes).
- **Équipe (cap 23-25) :**
  - `DUSTOX` 23 · `BEEDRILL` 24 · `LEAVANNY` 25 (ace).
  - *Alt. :* `VESPIQUEN` 25 (effet de zone), `SCYTHER` 25 (offensif).
- **Récompense :** Badge 3 + **MT « Struggle Bug »** ou « Bug Bite » + **objet « Silver Powder »** (boost Insecte).

> Repère scénario : Belladon (boss Obscura mi-jeu, ~22-26) se situe **autour des badges 3-4**. La première perturbation climatique canon (Route 1) est déjà implémentée plus tôt ; voir [scénario principal](lore-scenario-principal.md).

---

## 4. Emberfall City — Feu 🔥 Été (badge 4) — **Pyra** · *quatuor des saisons*

- **Ville / case town map :** Emberfall `(5,2)`, nord-ouest, **flanc de volcan** (proche du spot vert « Cindercrest » `(5,3)`, antre potentiel de Summis).
- **Type :** Feu. **Saison : Été** (écho de **Summis**, gardien Feu/Dragon).
- **Leader : Pyra.**
- **Personnalité / accroche :** forgeronne / pyrotechnicienne intense, franche, compétitive ; vit au pied du volcan. Évoque « la chaleur d'été qui ne dort jamais » — foreshadowing fort de Summis, vu la proximité de l'antre.
- **Gimmick de puzzle :** **dalles brûlantes** à éviter / refroidir, **vannes de lave** à détourner via des leviers, et **plateformes mobiles** au-dessus de coulées. Risque de « brûlure » de progression (recul si on marche sur une dalle chaude).
- **Équipe (cap 28-30) :**
  - `GROWLITHE` 28 · `MAGCARGO` 28 · `TORKOAL` 29 · `ARCANINE` 30 (ace).
  - *Alt. ace dragon-adjacent (clin d'œil Summis) :* `CHARIZARD` 30 ou `TURTONATOR` 30.
- **Récompense :** Badge 4 + **MT « Flame Charge »** (ou Will-O-Wisp) + **« Charcoal »** (boost Feu).

> Note design : Pyra est l'arène où le lien quatuor↔gardien est le plus explicite (ville **au pied du volcan**, antre de Summis juste à côté). Bon endroit pour planter une intrigue Obscura (la Team rôde près du volcan).

---

## 5. Thornbury Town — Poison ☠️ (badge 5) — **Dahlia**

- **Ville / case town map :** Thornbury `(16,7)`, centre-est, fourrés d'épines et marais.
- **Type :** Poison.
- **Leader : Dahlia.**
- **Personnalité / accroche :** herboriste-apothicaire élégante et vénéneuse de répartie ; cultive des plantes toxiques « pour mieux soigner ». Ambiguïté charmante, jamais méchante. Pourrait avoir un lien d'information (sait des choses sur Obscura via ses remèdes) — **à valider**, voir Q4.
- **Gimmick de puzzle :** **mares de poison** qui infligent des dégâts (recul/perte de PV façon flaque acide) ; il faut **identifier les fleurs antidotes** (interrupteurs floraux) pour neutraliser une mare à la fois et tracer un chemin sûr.
- **Équipe (cap 32-34) :**
  - `SKUNTANK` 32 · `DRAPION` 33 · `AMOONGUSS` 33 · `ROSERADE` 34 (ace).
  - *Alt. :* `TOXICROAK` 34, `VILEPLUME` 34.
- **Récompense :** Badge 5 + **MT « Venoshock »** ou « Toxic » + **« Poison Barb »** (boost Poison) + lot d'**Antidotes / Full Heal**.

---

## 6. Ridgeforth City — Roche/Sol 🍂 Automne (badge 6) — **Garrick** · *quatuor des saisons*

- **Ville / case town map :** Ridgeforth `(19,8)`, est, montagne / grotte (proche de **Cragmaw Cave** `(19,8)`).
- **Type :** Roche / Sol. **Saison : Automne** (écho de **Autis**, gardien Eau/Spectre — voir le décalage de type assumé en §0).
- **Leader : Garrick.**
- **Personnalité / accroche :** mineur / géologue bourru au grand cœur, vétéran ; parle lentement, métaphores de pierre et de saison qui « tombe ». Mélancolie automnale assumée. Peut évoquer la forêt morte voisine (foreshadowing discret d'Autis).
- **Gimmick de puzzle :** **rochers à pousser** (style Sisyphe / Strength) dans des fosses pour créer des ponts, + **éboulis** qui bloquent des chemins jusqu'à activation d'un levier. Sol qui se dérobe (trous) façon grotte d'automne.
- **Équipe (cap 37-39) :**
  - `SUDOWOODO` 37 · `GOLEM` 38 · `DONPHAN` 38 · `RHYPERIOR` 39 (ace).
  - *Alt. clin d'œil automnal (feuilles mortes) :* `SAWSBUCK` (forme Automne) 38 en bonus thématique — mais c'est Plante/Normal, hors-type ; à réserver à un dialogue plutôt qu'à l'équipe. `GIGALITH` 39 en ace alt.
- **Récompense :** Badge 6 + **MT « Rock Slide »** ou « Earthquake » + **« Hard Stone » / « Soft Sand »**.

---

## 7. Frostgate City — Glace ❄️ Hiver (badge 7) — **Gelida** · *quatuor des saisons*

- **Ville / case town map :** Frostgate `(12,2)`, grand plateau nord enneigé.
- **Type :** Glace. **Saison : Hiver** (écho de **Wintis**, gardien Glace/Psy).
- **Leader : Gelida.**
- **Personnalité / accroche :** patineuse / exploratrice polaire, calme glaciale et précise, presque mystique ; parle de « l'hiver qui révèle ce qui est vraiment solide ». Le plus proche d'évoquer le gardien (Wintis a un côté Psy / mystique).
- **Gimmick de puzzle :** **sol glissant** classique (on glisse jusqu'à un obstacle) — puzzle de trajectoires pour atteindre les interrupteurs et la Championne sans rester bloqué. Optionnel : **blocs de glace** à faire fondre via des dalles chaudes.
- **Équipe (cap 41-43) :**
  - `GLALIE` 41 · `WALREIN` 42 · `ABOMASNOW` 42 · `FROSLASS` 43 (ace, touche Glace/Spectre + ambiance Wintis).
  - *Alt. ace Glace/Psy pur (lien direct Wintis) :* aucune espèce du dex n'est Glace/Psy ; `FROSLASS` (Glace/Spectre) ou `JYNX` (Glace/Psy !) 43 — **`JYNX` est littéralement Glace/Psy = type exact de Wintis**, excellent clin d'œil. À privilégier comme ace si l'auteur veut le lien le plus fort.
- **Récompense :** Badge 7 + **MT « Ice Beam »** ou « Aurora Veil » + **« Never-Melt Ice »**.

> Clin d'œil fort recommandé : **ace = JYNX** (Glace/Psy, le seul type identique à Wintis dans le dex). Renforce le quatuor sans casser l'équilibrage.

---

## 8. Hearthvale City — Dragon 🐉 (badge 8) — **Aldric**

- **Ville / case town map :** Hearthvale City `(8,8)`, **hub central** de la région (ex-Cedolan).
- **Type :** Dragon.
- **Leader : Aldric.**
- **Personnalité / accroche :** Champion vétéran prestigieux, dernier rempart avant la Ligue ; noblesse tranquille, respecte le héros comme un égal. Peut faire le lien thématique entre les **dragons** et **Aetherion** (Dragon/Fée) sans rien révéler du plan d'Obscura — un Champion qui « sent » que quelque chose dérègle les saisons.
- **Gimmick de puzzle :** **ascension** d'une tour/repaire de dragons — **plateformes en spirale**, courants ascendants (jets d'air) à emprunter, dalles d'ordre (activer dans le bon ordre les sceaux des saisons → renvoi visuel au quatuor et aux gardiens). Dresseurs dragon de plus en plus forts en montant.
- **Équipe (cap 45-48, 5 Pokémon) :**
  - `GABITE`→`GARCHOMP`? non : garder cohérence — `FRAXURE` 45 · `ALTARIA` 45 · `FLYGON` 46 · `GARCHOMP` 47 · `DRAGONITE` 48 (ace).
  - *Alt. ace plus « gardien » :* `HAXORUS` 48 ou `SALAMENCE` 48.
  - *Clin d'œil Aetherion (Dragon/Fée) :* inclure `ALTARIA` (Dragon/Fée après méga, sinon Dragon/Vol) ou un Pokémon Fée léger pour le symbole — **à valider** (risque de casser le mono-type Dragon ; voir Q5).
- **Récompense :** Badge 8 (accès Route Victoire) + **MT « Dragon Claw »** ou « Outrage » + **« Dragon Fang »** + objet rare de fin de parcours.

---

## Récapitulatif gimmicks (vue d'ensemble)

| # | Arène | Type | Gimmick puzzle |
|---|-------|------|----------------|
| 1 | Driftshore | Eau | Courants/radeaux + vannes inversant le flux |
| 2 | Oakridge | Plante/Printemps | Haies qui poussent (dalles de pression) |
| 3 | Meadowbrook | Insecte | Toiles ralentissantes + tunnels à phéromones |
| 4 | Emberfall | Feu/Été | Dalles brûlantes + vannes de lave + plateformes mobiles |
| 5 | Thornbury | Poison | Mares de poison neutralisées par fleurs-antidotes |
| 6 | Ridgeforth | Roche/Sol/Automne | Rochers à pousser + éboulis + trous |
| 7 | Frostgate | Glace/Hiver | Sol glissant (trajectoires) + blocs à faire fondre |
| 8 | Hearthvale | Dragon | Ascension : plateformes/courants ascendants + sceaux des saisons |

---

## Questions ouvertes / décisions à valider

- **Q1 — Équipes & niveaux :** valides-tu la courbe (ace 17→48) et les espèces proposées ? Marina est figée (existe déjà). Tout le reste est ajustable.
- **Q2 — 3 vs 4 vs 5 Pokémon :** OK pour 3 (badges 1-4) → 4 (badges 5-7) → 5 (badge 8) ? Ou plus uniforme ?
- **Q3 — Type de l'arène Automne (Ridgeforth) :** je propose **Roche/Sol** (ambiance saison) alors que le gardien Autis est **Eau/Spectre**. Préfères-tu (a) garder Roche/Sol, ou (b) en faire une arène **Spectre** (lien direct Autis, plus original) ?
- **Q4 — Champions liés au lore :** dois-je tisser des liens narratifs Champions ↔ gardiens/Obscura (ex. Pyra près de l'antre de Summis, Dahlia qui sait des choses, Aldric qui « sent » le dérèglement) ? Si oui, je rédige une note lore dédiée AVANT toute implémentation (règle d'or).
- **Q5 — Clins d'œil de type :** OK pour les easter eggs (ace JYNX Glace/Psy = Wintis ; touche Fée chez Aldric pour Aetherion) ? Ou on garde des mono-types stricts ?
- **Q6 — Genre / sprites des Champions :** Marina existe (sprite à corriger, cf. audit). Pour les 7 autres, faut-il des sprites custom (provisoires IA puis remplacés, cf. README) ? Lesquels homme/femme ?
- **Q7 — Noms définitifs :** Sylas / Pernelle / Pyra / Dahlia / Garrick / Gelida / Aldric — validés ou à renommer ?
- **Q8 — Ordre géographique vs ordre des badges :** l'ordre badge 1→8 implique un parcours Driftshore(SO)→Oakridge(NO)→Meadowbrook(centre)→Emberfall(NO volcan)→Thornbury(E)→Ridgeforth(E)→Frostgate(N)→Hearthvale(centre/hub). À recouper avec le tracé réel des routes (cohérence de la progression sur la map) — **dépend du design des routes, hors scope de ce doc**.

---

## Ordre d'implémentation proposé (après validation Phase 4)

> Aucune implémentation avant validation explicite de l'auteur (règle d'or). Ordre logique :

1. **Documenter les liens lore Champions ↔ saisons/Obscura** (Q4) si retenus → nouvelle note `documents/lore-champions-arenes.md` indexée. *(prérequis canon)*
2. **`PBS/trainers.txt`** : ajouter les 7 nouveaux Champions (`LEADER_Sylas`, …, `LEADER_Aldric`) avec équipes validées (Marina déjà OK). Recompiler (Ctrl au lancement) — **par l'auteur**.
3. **Sprites Champions** (Q6) : placeholders dans `Graphics/Trainers/` (provisoires).
4. **Maps d'arènes** : géométrie/tiles + gimmicks de puzzle → **RPG Maker XP (auteur)** ; events de combat/badge + objets → éditables par script (`tools/rxcodec.py`, avec backup `.bak`).
5. **`PBS/map_metadata.txt`** : noms des villes/arènes, points de heal, etc.
6. **Récompenses (MT/objets)** : vérifier l'existence des MT dans `PBS/` ; sinon documenter l'ajout avant.
7. **Test in-game par l'auteur** (seul RGSS valide) badge par badge ; ajuster l'équilibrage.

Chaque étape ouvre une entrée `backlog.md` correspondante (proposées ci-dessous), jamais passée en `DONE` par Claude.
