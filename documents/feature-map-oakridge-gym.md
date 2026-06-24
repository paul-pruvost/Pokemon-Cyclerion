# Feature — Création de map : Oakridge Gym (arène 2)

- **Date :** 2026-06-24
- **Statut :** design validé (pilote de production de maps) → à construire par script.
- **Résumé :** Oakridge a déjà sa ville (map 033), son Mart (76) et son Centre (77), mais **aucun
  gym**. On crée l'intérieur du **Oakridge Gym** (arène 2, leader **Sylas**, type Plante) pour
  rendre l'arène 2 jouable. Premier map créé entièrement par script (`rxmap`), sert de pilote au
  workflow de production.

## Contexte / données déjà en place
- Leader **Sylas** : type `LEADER_Sylas` (trainer_types.txt) + équipe dans `trainers.txt`
  (**Petilil 19, Sunkern 19, Lilligant 21**) + sprites placeholder (combat + overworld). ✅
- Design d'arène : voir [8 arènes](feature-8-arenes-valora.md) (Sylas = Oakridge / Plante /
  quatuor des saisons — Printemps).
- Badge : **2e badge** (après Marina/Driftshore).

## Décision de design
1. **Base** : cloner un **gym interieur fonctionnel existant** comme structure de départ
   (de préférence un gym **sans puzzle d'eau** ; inspecter `Cedolan/Hearthvale Gym` map 010 et
   `Driftshore Water Gym` map 105, choisir le plus neutre). On réutilise sa salle + sa case
   d'entrée + le motif d'event « leader » et le motif de **warp**.
2. **Tileset** : `Gyms interior` (ou celui du gym cloné). Re-thématisation Plante = **bonus**
   (copier quelques décors végétaux si dispo) ; sinon garder la base et peaufiner plus tard dans
   RMXP (non bloquant pour la jouabilité).
3. **Leader event** : cloner l'event du leader du gym source, remplacer le dresseur par
   `Trainer(:LEADER_SYLAS, "Sylas")`, dialogues FR/EN **selon la langue des events du gym source**,
   remise du **2e badge** + (optionnel) MT de type Plante. Self-switch pour ne pas recombattre.
4. **Gimmick** (du doc 8 arènes) : à intégrer si simple ; sinon salle basique jouable d'abord.
5. **Câblage des warps** :
   - Dans **Oakridge City (033)** : ajouter une **porte de gym** (event warp) vers le nouveau gym.
     Si aucun bâtiment de gym n'est dessiné, dessiner la façade en **copiant la région du bâtiment
     de gym** d'une ville qui en a une (ex. Driftshore 086) via `copy_region`.
   - Dans le **nouveau gym** : warp de sortie → retour devant la porte d'Oakridge (033).
6. **Metadata** (`PBS/map_metadata.txt`) : `Name = Oakridge Gym`, `BattleBack`/`Environment`
   cohérents, `MapPosition` = celle d'Oakridge (10,5), `Flags = DisableBoxLink`.

## Protocole (playbook)
- `roundtrip_ok` avant/après, `save_rxdata(backup=True)`, `render_map` + **regarder le PNG**.
- Maps touchées : **nouveau Map{id}** (gym) + **Map033** (porte). Une seule passe, vérifiée.

## Reste / à valider en jeu (auteur)
- Passabilité de la salle + de la porte, déclenchement du combat + remise du badge, warps
  aller/retour, recompilation PBS (Ctrl) pour la metadata.
- Re-thématisation végétale fine + gimmick de puzzle : itération suivante.
