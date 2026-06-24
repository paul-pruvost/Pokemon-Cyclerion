# Feature — Plan d'events scénario (début d'aventure)

- **Date :** 2026-06-24
- **Source :** dérivé de `lore-scenario-principal.md`, `lore-team-obscura.md`, `lore-personnages.md`
- **Statut :** plan (Volet 1). Un seul event implémenté côté jeu pour l'instant (voir [Implémenté](#implémenté-maintenant)).
- **Résumé :** Découpage en *beats* du début d'aventure de Valora, avec pour chacun l'event concret à créer, la map existante cible (ou « bloqué : map à créer »). Sépare clairement ce qui est faisable maintenant (maps déjà présentes, ajout d'events additifs via `tools/rxcodec.py`) de ce qui est bloqué par une map manquante (à créer dans RPG Maker XP).

> ⚠️ Ce document est un **plan**, pas une autorisation d'implémenter. Conformément au workflow 4 phases du `CLAUDE.md`, chaque beat doit passer par challenge + validation utilisateur + entrée backlog avant production. Seul le beat marqué *Implémenté* a été produit (event additif, sûr).

## Inventaire des maps de référence (existantes)

Maps présentes : `001-099` et `102-107`. Repères connus :

- **004** — Labo du Professeur Hyacinth.
- **022** — Willowrise Town (ville de départ ; maison du héros, labo accès, rival).
- **002** — Route 1 (1ʳᵉ perturbation climatique canon déjà posée : flaque + homme mystérieux, cf. `feature-contenu-multi-agents-2026-06-23.md`).
- **084** — Bramblepath Forest (avant-poste Obscura : grunt, item, campement).
- **086** — Driftshore (zone côtière).

Toute map non identifiée ici doit être confirmée (nom/usage) avant d'y poser un beat.

## Beats du début d'aventure

Ordre narratif (cf. `lore-scenario-principal.md` § Point de départ → § Le plan d'Obscura).

### Faisable maintenant (maps existantes)

| # | Beat | Event à créer | Map cible | Notes lore |
|---|------|---------------|-----------|------------|
| B1 | Réveil / sortie de la maison du héros | Cutscene légère au lever : le héros se prépare, mère/parent (si présent) le pousse vers le labo. | **022** (Willowrise) — intérieur maison = map dédiée à confirmer | Aventure classique (`lore-scenario-principal`). Ne pas inventer de parent si non documenté. |
| B2 | Premier dialogue rival avant le labo | Étendre l'event rival existant (ev7 `Rival` @23,3 sur 022) : réplique d'intro renforcée. | **022** | Rival = fils du leader d'Obscura, **l'ignore** (`lore-personnages`). Aucun spoiler. |
| B3 | Remise Pokédex + 1ʳᵉ Poké Balls par Hyacinth | Scène labo : choix du starter (si pas déjà géré), don du Pokédex + Poké Balls. | **004** (labo) | Hyacinth = grand-père du rival + fondateur repenti (`lore-personnages` INC-2/3). Reste **bienveillant**, aucun indice de son passé ici. |
| B4 | Rumeur Team Obscura en ville (foreshadowing) | **PNJ villageois** évoquant une rumeur sur des gens en noir / la météo détraquée, sans nommer le plan. | **022** | Premier nom « Team Obscura » lâché en rumeur. **Implémenté** (voir ci-dessous). |
| B5 | 1ʳᵉ perturbation climatique + homme mystérieux | Déjà posé : flaque qui s'évapore + mise en garde de l'homme mystérieux. | **002** (Route 1) | Canon (`lore-scenario-principal` § Première perturbation). Déjà implémenté (cf. multi-agents 2026-06-23), **à tester**. |
| B6 | Avant-poste / présence Obscura sur le chemin | Déjà posé : grunt + campement Bramblepath. Possibilité d'ajouter un PNJ témoin sur une route existante. | **084** (Bramblepath) ; route existante à confirmer | Obscura crée des perturbations « mineures » pour attirer les gardiens (`lore-team-obscura`). |
| B7 | Indice sur le mobile d'Obscura (vignobles ruinés) | PNJ secondaire (aubergiste / ancien) évoquant des récoltes/vignes ruinées par les sécheresses — graine du mobile du leader. | Map de bourg existante à confirmer (p. ex. 022 ou ville suivante) | Mobile du leader = famille de vignerons ruinée par sécheresses/feux (`lore-team-obscura`). Reste une **rumeur d'ambiance**, ne révèle pas la filiation. |

### Bloqué : map à créer (RPG Maker XP)

| # | Beat | Pourquoi bloqué |
|---|------|-----------------|
| C1 | Intérieur maison du héros (chambre + réveil) | Map d'intérieur dédiée non confirmée dans l'inventaire ; à créer/identifier en RMXP avant de scripter B1. |
| C2 | Antre du 1ᵉ gardien des saisons (rééquilibrage) | Maps d'antres saisonniers non identifiées ; géométrie spécifique → RMXP. Hors « début », mais dépend de la 1ʳᵉ capture forcée. |
| C3 | QG / base d'Obscura | Map de base non identifiée ; à créer en RMXP. |

> Géométrie/tiles et création de nouvelles maps = **RMXP par l'humain** (cf. `EDITING_PLAYBOOK.md`). Les events ci-dessus « faisable maintenant » sont des **ajouts additifs** sur maps existantes, scriptables via `tools/rxcodec.py` après validation.

## Implémenté maintenant

- **B4 — Rumeur Team Obscura (map 022, Willowrise)** : un PNJ villageois additif a été ajouté (voir section dédiée). C'est le **premier endroit** où le nom « Team Obscura » est évoqué, en rumeur, sans dévoiler leur plan ni la filiation. Cohérent avec le foreshadowing climatique déjà en place (ev16/17/18).
  - Détails techniques : event id, coords, dialogue → rapportés dans le message d'implémentation et testables en jeu.

## Dépendances & ordre conseillé

1. B1/B3 dépendent de la confirmation des maps d'intérieur (maison, labo) — clarifier avant scripting.
2. B4 (fait) et B7 sont des ajouts d'ambiance indépendants → faciles, additifs.
3. B5/B6 déjà posés → priorité = **test en jeu** (cf. `feature-contenu-multi-agents-2026-06-23.md`).
4. C1/C2/C3 attendent des maps RMXP.

## Liens

- Trame : [scénario principal](lore-scenario-principal.md).
- Antagoniste : [Team Obscura](lore-team-obscura.md).
- Personnages : [personnages](lore-personnages.md).
- Contenu déjà posé : [contenu multi-agents 2026-06-23](feature-contenu-multi-agents-2026-06-23.md).
