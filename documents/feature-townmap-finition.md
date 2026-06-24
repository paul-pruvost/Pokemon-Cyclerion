# Feature — Town Map Valora : finition et affectation des marqueurs

**Date :** 2026-06-24  
**Auteur :** Claude (analyse automatique par script Python/PIL)  
**Statut :** Inventaire + propositions à confirmer par l'auteur (aucune modification PBS effectuée)

---

## Résumé

Analyse pixel-par-pixel de `Graphics/UI/Town Map/mapRegion.png` (372×297 px, 23×18 cases de 16 px).  
Convention case : `col = floor(px_x / 16)`, `row = floor(px_y / 16)`.  
Image annotée produite : `documents/valora-townmap-markers-all.png` (×3, grille + marqueurs).

Méthode de détection :
- **Rouge** : pixels R>150, G<110, B<120, R>G×1,5 (gradient 3 tons des icônes de ville)
- **Bleu Willowrise** : pixels B>190, R<100, G<130 (distinct de l'eau de mer)
- **Orange départ** : pixels R>240, G~127, B~39 (icône spéciale ville de départ)
- **Vert foncé** : pixels RGB(65-75, 120-156, 87-107) = vert distinct du terrain clair (97,195,146)
- **Marron** : pixels RGB(110-120, 95-105, 78-88) = teinte rocheuse distincte du sable/terrain
- **Blanc compact** : clusters ≥60 px blancs (R>240,G>240,B>240) à ratio <3,5 et taille <20 px

---

## 1. Inventaire complet des marqueurs détectés (42 marqueurs)

### Légende
- **Cercle** dans l'image annotée = confirmé (reconnu ou identifié par PBS)
- **Carré** dans l'image annotée = à confirmer par l'auteur en jeu

| Case    | Px centre    | Catégorie   | Confirmé ? | Description / Map PBS                              |
|---------|--------------|-------------|------------|----------------------------------------------------|
| (5,2)   | px(88,40)    | rouge       | OUI        | Ville de départ (icône orange superposée visible)  |
| (5,5)   | px(88,88)    | rouge       | OUI        | Ville                                              |
| (6,13)  | px(104,216)  | rouge       | OUI        | Driftshore City (map 086, MapPosition 6,13)        |
| (8,8)   | px(136,136)  | rouge       | OUI        | Hearthvale City (map 007, MapPosition 8,8)         |
| (10,5)  | px(168,88)   | rouge       | OUI        | Oakridge City (map 033, MapPosition 10,5)          |
| (10,14) | px(168,232)  | rouge       | OUI        | Ville                                              |
| (11,11) | px(184,184)  | bleu        | OUI        | Willowrise Town (map 022, MapPosition 11,11)       |
| (12,2)  | px(200,40)   | rouge       | OUI        | Ville                                              |
| (12,4)  | px(200,72)   | rouge       | OUI        | Ville                                              |
| (12,7)  | px(200,120)  | rouge       | OUI        | Ville                                              |
| (14,14) | px(232,232)  | rouge       | OUI        | Ingido Plateau / Ligue Pokémon (map 035?)          |
| (15,1)  | px(248,24)   | rouge       | OUI        | Mistmere Town (map 023, PBS=16,4 → décalage)       |
| (16,4)  | px(264,72)   | rouge       | OUI        | Ville                                              |
| (16,7)  | px(264,120)  | rouge       | OUI        | Ville                                              |
| (19,8)  | px(312,136)  | rouge       | OUI        | Ville                                              |
| (8,7)   | px(133,122)  | rouge ?     | NON        | NOUVEAU : ville (142 px, bloc centré en (8,7))     |
| (12,1)  | px(196,26)   | rouge ?     | NON        | NOUVEAU : ville (120 px, nord du hub)              |
| (14,1)  | px(232,24)   | rouge ?     | NON        | NOUVEAU : ville (46 px, NE isolée)                 |
| (15,7)  | px(248,120)  | rouge ?     | NON        | NOUVEAU : ville (46 px, E isolée)                  |
| (16,3)  | px(259,59)   | rouge ?     | NON        | NOUVEAU : ville (80 px, débord sur (15,3))         |
| (18,1)  | px(296,24)   | vert ?      | NON        | Zone boisée NE (23 px vert foncé)                  |
| (18,2)  | px(296,40)   | vert ?      | NON        | Zone boisée NE (59 px vert foncé, groupe arbre)    |
| (19,2)  | px(312,40)   | vert ?      | NON        | Zone boisée NE (26 px vert foncé)                  |
| (9,6)   | px(152,104)  | vert ?      | NON        | Zone boisée centrale (4 px, continuité de (10,7))  |
| (9,7)   | px(152,120)  | vert ?      | NON        | Zone boisée centrale (15 px, continuité)           |
| (10,6)  | px(168,104)  | vert ?      | NON        | Zone boisée centrale N (30 px)                     |
| (10,7)  | px(168,120)  | vert ?      | NON        | Zone boisée centrale (61 px, principal)            |
| (4,6)   | px(72,104)   | marron ?    | NON        | Zone rocheuse O (8 px, continuité de (4,7))        |
| (4,7)   | px(72,120)   | marron ?    | NON        | Zone rocheuse O (17 px, probable grotte/rocher)    |
| (13,16) | px(216,264)  | marron ?    | NON        | Zone marron SO (3 px, bas de carte)                |
| (14,16) | px(232,264)  | marron ?    | NON        | Zone marron SO (25 px, bas de carte, icône isolée) |
| (20,7)  | px(328,120)  | marron ?    | NON        | Zone rocheuse E (31 px, probable grotte)           |
| (20,8)  | px(328,136)  | marron ?    | NON        | Zone rocheuse E (19 px, continuité de (20,7))      |
| (6,7)   | px(105,116)  | blanc ?     | NON        | POI blanc compact (106 px, 16×15)                  |
| (10,13) | px(170,213)  | blanc ?     | NON        | POI blanc compact (100 px, 16×16)                  |
| (12,5)  | px(194,89)   | blanc ?     | NON        | POI blanc compact (61 px, 13×13)                   |
| (12,8)  | px(196,137)  | blanc ?     | NON        | POI blanc compact (71 px, 8×14)                    |
| (13,14) | px(214,229)  | blanc ?     | NON        | POI blanc compact (84 px, 16×9)                    |
| (14,12) | px(229,200)  | blanc ?     | NON        | POI blanc compact (88 px, 16×13)                   |
| (17,3)  | px(281,57)   | blanc ?     | NON        | POI blanc compact (97 px, 15×16)                   |
| (17,7)  | px(279,124)  | blanc ?     | NON        | POI blanc ambigu (61 px, 16×6, ratio 2,7)          |
| (21,9)  | px(345,147)  | blanc ?     | NON        | POI blanc SE (106 px, 15×10)                       |

**Total : 42 marqueurs — 15 confirmés, 27 à confirmer.**

> **Note sur les débordements :** Les cases (11,1), (15,3), (9,4), (10,4), (9,5), (7,7), (6,12), (14,13), (15,13), (15,14), (19,7) contiennent des pixels rouges débordants des marqueurs voisins. Ce ne sont PAS des marqueurs indépendants.

---

## 2. Croisement avec `map_metadata.txt` et `map_connections.txt`

### Maps avec `MapPosition` explicite (région 0 = Valora)

| Map | Nom PBS               | PBS MapPosition (col,row) | Marqueur carte à (col,row)     |
|-----|-----------------------|---------------------------|-------------------------------|
| 002 | Route 1               | (13,12)                   | aucun                         |
| 007 | Hearthvale City       | (8,8)                     | rouge ✓ (8,8) — PARFAIT       |
| 021 | Route 2               | (14,8)                    | aucun                         |
| 022 | Willowrise Town       | (11,11)                   | bleu ✓ (11,11) — PARFAIT      |
| 023 | Mistmere Town         | (16,4)                    | rouge ✓ (15,1) → décalage 1 col, 3 rows |
| 028 | Natural Park          | (16,8)                    | aucun marqueur distinct       |
| 031 | Route 3               | (14,6)                    | aucun                         |
| 033 | Oakridge City         | (10,5)                    | rouge ✓ (10,5) — PARFAIT      |
| 035 | Ingido Plateau        | (13,6)                    | aucun à (13,6) → voir (14,14) |
| 039 | Route 4               | (11,6)                    | aucun                         |
| 044 | Route 6               | (11,10)                   | aucun                         |
| 047 | Route 7               | (15,10)                   | aucun                         |
| 052 | Battle Frontier       | (17,10)                   | blanc? (17,7) proche mais pas exact |
| 066 | Safari Zone           | (12,12)                   | aucun                         |
| 069 | Route 8               | (13,13)                   | aucun                         |
| 072 | Berth Island          | (18,17)                   | hors grille visible            |
| 073 | Faraday Island        | (22,16)                   | hors grille visible            |
| 083 | Route 2 (nord)        | (11,9)                    | aucun                         |
| 084 | Bramblepath Forest    | (13,7)                    | voisin de vert (10,7)         |
| 085 | Route 3               | (8,13)                    | aucun                         |
| 086 | Driftshore City       | (6,13)                    | rouge ✓ (6,13) — PARFAIT      |
| 106 | Route 4 (doublon)     | (12,3)                    | aucun                         |

### Maps "stock Essentials" sans position Valora définie

| Map(s)   | Groupe fonctionnel       | Position PBS actuelle | Marqueur le plus proche | Proposition |
|----------|--------------------------|----------------------|-------------------------|-------------|
| 035-038  | Ingido Plateau / Ligue   | (13,6)               | rouge ✓ (14,14)        | Déplacer vers (14,14) si c'est la Ligue finale |
| 041      | Route 5 (vélo N-S)       | (11,7)               | aucun                  | OK, route interne                               |
| 052      | Battle Frontier          | (17,10)              | blanc? (17,7)          | (17,10) ou (21,9) selon topologie               |
| 066-068  | Safari Zone              | (12,12)              | aucun                  | Confirmer en jeu                                |
| 069-071  | Route 8 (mer)            | (13,13)              | blanc? (10,13)         | Route sous-marine, OK                           |
| 072      | Berth Island             | (18,17)              | hors grille            | Vérifier si la carte couvre cette zone          |
| 073      | Faraday Island           | (22,16)              | hors grille            | Idem                                            |
| 028-030  | Natural Park             | (16,8)               | aucun                  | Zone de jeu-concours, pas de marqueur visible   |
| 034      | Ice Cave                 | (15,6)               | aucun                  | Cave interne Route 3                            |
| 049-051  | Rock Cave (3 niveaux)    | (16,10)              | aucun                  | Cave interne Route 7                            |

---

## 3. Proposition d'affectation des marqueurs non identifiés

### Marqueurs rouges (villes à nommer)

| Marqueur | Voisins / topologie                | Map PBS candidate              | Confiance   |
|----------|------------------------------------|-------------------------------|-------------|
| (8,7)    | Entre (8,8) et (5,5), route grise  | Aucune map PBS ici            | FAIBLE — à créer ou renommer |
| (12,1)   | Nord du hub, route blanche          | Aucune map PBS ici            | FAIBLE — à créer             |
| (14,1)   | NE, voisin de (15,1) Mistmere      | Possible extension Mistmere ? | FAIBLE                        |
| (15,7)   | E, entre (16,7) et (12,7)          | Aucune map PBS ici            | FAIBLE — à créer             |
| (16,3)   | NE, voisin de (16,4)               | Possible ville NE associée à (16,4) ? | FAIBLE           |

### Marqueurs verts (zones naturelles)

| Groupe     | Cases              | Identification probable                          |
|------------|--------------------|--------------------------------------------------|
| Boisé NE   | (18,1)(18,2)(19,2) | Forêt ou zone naturelle NE — Natural Park (16,8) est PBS à (16,8) → mais ces cases sont plus à l'est. Probable zone de légendaire ou forêt Valora NE. |
| Boisé central | (9,6)(10,6)(9,7)(10,7) | Zone boisée/parc central — Bramblepath Forest (084) est PBS à (13,7) → proche mais pas exact. Ou autre forêt interne. |

### Marqueurs marrons (zones rocheuses)

| Groupe       | Cases            | Identification probable                        |
|--------------|------------------|------------------------------------------------|
| Rocher O     | (4,6)(4,7)       | Zone montagneuse/grotte Ouest                  |
| Grotte E     | (20,7)(20,8)     | Grotte Est — Rock Cave (047-051) est PBS à (16,10) → décalage. Ou autre grotte. |
| Marron SO    | (13,16)(14,16)   | En bas de carte isolé — probable spot légendaire, Route Victoire, ou grotte finale |

### Marqueurs blancs (POI)

| Case    | Voisinage                      | Identification probable                    |
|---------|--------------------------------|-------------------------------------------|
| (6,7)   | Entre (5,5) et (8,8)           | Centre Pokémon ou entrée de route ?        |
| (12,5)  | Hub entre (12,4)(10,5)(12,7)   | Centre Pokémon hub central ?               |
| (12,8)  | Sud de (12,7)                  | Centre Pokémon ou POI ?                    |
| (17,3)  | NE, voisin de (15,1)(16,4)     | Centre Pokémon NE ?                        |
| (17,7)  | Voisin de (16,7)(19,8)         | Battle Frontier (PBS=17,10) ou route ?     |
| (21,9)  | SE isolée                      | Berth/Faraday Island approach ? (PBS=18,17/22,16) |
| (14,12) | Entre (14,14) et le reste      | Route Victoire / avant-Ligue ?             |
| (10,13) | Près de (10,14)(6,13)          | Centre ou jonction SW ?                    |
| (13,14) | Voisin de (14,14) Ligue        | Entrée Ligue / Route Victoire finale ?     |

---

## 4. Discordances PBS ↔ carte détectées

| # | Discordance | Description | Action recommandée |
|---|-------------|-------------|-------------------|
| D-1 | **Map 023 Mistmere** | PBS=(16,4) mais marqueur visible à (15,1) → décalage 1 col + 3 rows | Vérifier en jeu ; si le marqueur est à (15,1), corriger PBS |
| D-2 | **Map 035 Ingido Plateau** | PBS=(13,6) mais Ligue logiquement au marqueur (14,14) | Décider : garder (13,6) ou déplacer vers (14,14) |
| D-3 | **Map 005 Willowrise** | Plusieurs maps ont MapPosition=(13,11) au lieu de (11,11) | Aligner toutes les maps Willowrise sur (11,11) |
| D-4 | **Route 4 doublon** | Maps 039 et 106 s'appellent toutes deux "Route 4" | Audit F-20 : arbitrer le renommage |
| D-5 | **Berth/Faraday Islands** | PBS=(18,17) et (22,16) → cases hors de la grille 23×18 | Ces îles sont peut-être sur mapRegion0.png ou mapRegion1.png (Tiall) |

---

## 5. Cases incertaines à confirmer par l'auteur

### Priorité haute

1. **(8,7)** — Quelle ville occupe ce gros marqueur rouge (142 px) entre (8,8) et (5,5) ?
2. **(12,1)** — Quelle ville est représentée dans le nord du hub ?
3. **(14,14)** — Est-ce l'Ingido Plateau / Ligue ? Si oui, corriger PBS (13,6) → (14,14).
4. **(15,1)** vs PBS (16,4) — Le marqueur visible est à (15,1) mais Mistmere est à (16,4) en PBS. Lequel est juste ?
5. **(14,16)** — Le marron isolé en bas = légendaire, grotte, ou Route Victoire ?

### Priorité moyenne

6. **(14,1)** et **(15,7)** — Ces villes sont-elles planifiées dans le design ou des artefacts graphiques ?
7. **(16,3)** — Ville distincte ou débordement de (16,4) ?
8. **(18,1)(18,2)(19,2)** — Zones boisées NE : forêt, parc naturel, ou spots de légendaires ?
9. **(10,7)(10,6)(9,7)(9,6)** — Zone boisée centrale : Bramblepath (PBS=13,7) ou autre forêt ?
10. **(20,7)(20,8)** — Zone rocheuse E : Rock Cave (PBS=16,10) ou nouvelle grotte ?
11. Blancs compacts (6,7), (12,5), (12,8), (10,13), (13,14), (14,12), (17,3) — Centres Pokémon, POI, ou artefacts graphiques ?

### Priorité basse

12. **(21,9)** — POI blanc SE : île Berth/Faraday ou autre ?
13. **(4,6)(4,7)** — Zone marron O : montagne ou grotte O ?
14. Toutes les maps sans MapPosition (Safari, Natural Park, grottes, Battle Frontier) nécessitent placement après validation.

---

## 6. Image de référence

`documents/valora-townmap-markers-all.png` (1116×891 px, grille 16 px visible, numéros col/row en bords) :

- **Cercle rouge** = ville confirmée (PBS ou précédemment connue)
- **Carré rouge** = ville nouvelle à confirmer
- **Cercle bleu** = Willowrise (confirmée)
- **Carré vert** = zone boisée naturelle à identifier
- **Carré marron** = zone rocheuse/grotte à identifier
- **Carré jaune** = POI blanc compact à identifier

---

## Entrées backlog suggérées (à valider par l'auteur avant ajout)

| Priorité | Tâche |
|----------|-------|
| WARM | Confirmer les 5 villes "nouvelles" (8,7)(12,1)(14,1)(15,7)(16,3) en jeu |
| WARM | Identifier les 8 blancs compacts (POI/Centres Pokémon) et affecter une map |
| WARM | Trancher la discordance Mistmere (15,1) vs PBS (16,4) |
| WARM | Trancher Ingido Plateau (13,6) vs Ligue (14,14) |
| COLD | Identifier zones verts NE et centrale (forêt, parc, légendaire) |
| COLD | Identifier zones marrons O, E, SO (grottes) |
| COLD | Placer les maps sans MapPosition (Safari, Natural Park, grottes, îles, Battle Frontier) |
| COLD | Arbitrer doublon Route 4 (maps 039 vs 106) |
