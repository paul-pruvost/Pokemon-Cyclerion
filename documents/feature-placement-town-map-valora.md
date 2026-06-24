# Feature — Placement provisoire des maps custom sur la Town Map

- **Date :** 2026-06-24
- **Auteur/source :** Paul (décision) + Claude (analyse)
- **Statut :** Décision validée (stratégie) → placement provisoire à appliquer puis tester en jeu.

## Résumé (1-3 lignes)

Les maps custom (Willowrise 022, Route 2 083, Bramblepath 084, Route 3 085, Driftshore 086,
Oakridge 033, Route 4 106) n'ont pas de `MapPosition` (audit F-03/F-07). On leur en assigne sur
la **vraie carte de région Valora** (`mapRegion.png`, dessinée main par l'auteur). **Les coordonnées
doivent donc tomber sur les bons marqueurs de la carte** et seront vérifiées/ajustées en jeu.

> ⚠️ **Correction 2026-06-24 :** une première version de ce doc disait que `mapRegion.png` était la
> carte stock Essentials et que le placement était « jetable ». **C'est faux** — l'auteur confirme
> que l'image EST sa carte de Valora, faite main. Le placement n'est donc **pas** provisoire ; il
> doit pointer sur les vrais emplacements. Reliquat à corriger : la région est encore **nommée
> « Essen »** (et non « Valora ») dans `town_map.txt`.

## Contexte / constat

- L'image de région `mapRegion.png` (région `[0]` de `town_map.txt`) est la **carte de Valora
  faite par l'auteur**. Reliquat du template : son `Name` est encore **« Essen »** → à renommer
  « Valora ».
- Les `MapPosition` doivent correspondre aux marqueurs réels de cette carte. Les valeurs ci-dessous
  sont une **première proposition à vérifier en jeu** (l'auteur identifie quel marqueur = quelle
  ville).
- Format : `MapPosition = region_id, x, y` (coordonnées de case sur l'image de région).

## Contraintes topologiques réelles (`map_connections.txt`)

Seules deux relations sont réellement définies :

1. **Willowrise (022) Nord ↔ Route 1 (002) Sud** → Willowrise est **au sud** de Route 1
   (Route 1 = `0,13,12`).
2. **Driftshore (086) Est ↔ Route 3 (085) Ouest** → Driftshore est **à l'ouest** de Route 3.

Les autres maps (Route 2 083, Bramblepath 084, Oakridge 033, Route 4 106) **n'ont aucune
connexion** : leur position est un choix provisoire sans valeur canon.

## Décision — coordonnées proposées (7 maps custom) — à VÉRIFIER en jeu

Méthode validée (2026-06-24) : **« Claude propose, l'auteur corrige en jeu ».** Coordonnées posées
sur les marqueurs visibles de la carte Valora, en respectant les 2 adjacences réelles.

| Map | `MapPosition` | Ancrage |
|-----|---------------|---------|
| `[022]` Willowrise Town | `0,11,10` | **CONFIRMÉ** (marqueur bleu, auteur) |
| `[083]` Route 2 | `0,10,8` | proposition (chemin N de Willowrise) |
| `[084]` Bramblepath Forest | `0,13,7` | proposition (près icônes forêt) |
| `[086]` Driftshore City | `0,16,14` | proposition (côte sud) ; ouest de Route 3 |
| `[085]` Route 3 | `0,17,13` | proposition ; est de Driftshore |
| `[033]` Oakridge City | `0,8,5` | proposition (collines/forêt NO) |
| `[106]` Route 4 | `0,8,3` | proposition (nord d'Oakridge) |

> Willowrise est confirmé. Les 6 autres sont des **meilleures estimations** à corriger en jeu
> (places originales non identifiables depuis l'image). Voir aussi les noms proposés :
> `documents/proposition-noms-villes-valora.md`.

> Grille de référence : `documents/valora-town-map-grid-overlay.png` (case 16 px ;
> colonnes = rouge en haut, lignes = bleu à gauche).

## Marqueurs détectés par script (autoritatif)

Image `mapRegion.png` = **372 × 297 px**, case **16 px**. Conversion : `case = floor(pixel_centre / 16)`
(validé : la ville sud = px 236 → case 14 = lecture auteur). Overlay annoté avec les cases :
`documents/valora-town-map-grid-overlay.png`.

**14 villes 🔴 (rouge) + Willowrise 🔵 :**

| Case (col,ligne) | Taille | Affectation |
|------------------|--------|-------------|
| (8,8) | grande | **Hearthvale City** (ex-Cedolan, hub 4 routes) ✅ |
| (11,11) | — (bleu) | **Willowrise** (x sur limite 10/11, à confirmer) ✅ |
| (10,5) | grande | **Oakridge City** (best-effort) ✅ |
| (16,4) | grande | **Mistmere Town** (ex-Lerucean, bord de lac) (best-effort) ✅ |
| (6,13) | petite | **Driftshore City** (côte SO) (best-effort) ✅ |
| (14,14) | grande | ville avant Route Victoire (fin de jeu) — *future* |
| (5,2) | petite | ? *future* |
| (5,5) | petite | ? *future* |
| (10,14) | petite | ? *future* |
| (12,2) | grande | ? *future* |
| (12,4) | petite | ? *future* |
| (12,7) | petite | ? *future* |
| (15,1) | petite | ? *future* |
| (16,7) | petite | ? *future* |
| (19,8) | petite | ? *future* |

**Routes/forêt custom placées (best-effort)** : Route 2 `(11,9)`, Bramblepath Forest `(13,7)` 🟢,
Route 3 `(8,13)` (est de Driftshore), Route 4 `(12,3)`.

> 5 villes construites placées : Willowrise ✅, Hearthvale ✅, Oakridge, Mistmere, Driftshore.
> Les 9 cases rouges restantes = **villes futures** (noms en réserve dans
> `proposition-noms-villes-valora.md`). Marqueurs 🟢/🟤 non détectables par couleur → overlay.

## Chantier connexe — re-placement GLOBAL de la Town Map

Décision 2026-06-24 : l'image `mapRegion.png` étant la vraie carte Valora, **tous** les
`MapPosition` hérités du stock (Cedolan, Lerucean, Routes 1/5/6/7/8, Ingido, Battle Frontier,
Safari, Berth, Faraday…) sont à re-caler sur les marqueurs dessinés. Méthode :

- **Faire correspondre le graphe de `map_connections.txt`** (qui ville relie quelle ville) **au
  graphe visuel** des marqueurs reliés par les chemins blancs de la carte.
- Indice fort : le **hub central à 4 branches ≈ (8,7)** = candidat **Cedolan City** (seul lieu à
  4 connexions dans `map_connections.txt`).
- Vérifier en jeu, itérer. Renommer aussi la région `[0]` `Name = Essen` → **« Valora »** dans
  `PBS/town_map.txt` (en attente de validation auteur).
- ⚠️ Tous les lieux stock n'existent peut-être pas sur la carte Valora → certains marqueurs/lieux
  seront à supprimer ou réaffecter (décision auteur).

## Impact / dépendances

- **Recompilation PBS requise** : lancer le jeu en maintenant **Ctrl** pour régénérer les
  `.rxdata` après modif de `map_metadata.txt`, puis **tester en jeu** (Town Map).
- Couvre l'aspect « placement » des findings **F-03** et **F-07** (les 7 custom).
- **F-20 non résolu** : `[039]` et `[106]` portent toutes deux le label « Route 4 » — doublon à
  arbitrer (renommer l'une), indépendant du placement.

## Points laissés ouverts (à arbitrer par l'utilisateur)

- **Incohérence Willowrise** : `[005]` (RivalHouse) et `[006]` (RandomHouse), renommées
  « Willowrise Town » (F-08), sont à `0,13,11`, et `[003]` PlayerHouse / `[004]` Lab à `0,13,12` —
  à réaligner sur `[022]` lors du re-placement global.
- **Renommage région** « Essen » → « Valora ».
