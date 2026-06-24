# Proposition — Noms des villes de Valora

- **Date :** 2026-06-24
- **Auteur/source :** Claude (proposition) — **à valider/choisir par l'auteur**
- **Résumé :** suggestions de noms pour les marqueurs « ville » de la carte Valora, dans le style
  des noms existants (Willowrise, Oakridge, Driftshore, Bramblepath = composés nature anglais).
  **Rien n'est appliqué dans le jeu** tant que l'auteur n'a pas choisi (règle d'or : on documente
  d'abord). Coordonnées de la grille : `documents/valora-town-map-grid-overlay.png`.

## Statut

**Tous les noms ci-dessous sont approuvés par l'auteur (2026-06-24).** Reste à les **affecter au
bon marqueur / au bon map-ID**, puis à appliquer les `Name =` (étape suivante, voir
`feature-placement-town-map-valora.md`).

## Légende des marqueurs (auteur)

- 🔴 **Rouge = ville** · 🔵 **Bleu = Willowrise** (exception) · 🟢 **Vert = point naturel**
  (forêt, plaine, volcan, **spots de légendaires**) · 🟤 **Marron = grotte**.

## Déjà fixé

- **Willowrise** = marqueur **bleu** `(11,10)`, ville de départ.
- Custom déjà nommées : **Oakridge City** (rouge), **Driftshore City** (rouge),
  **Bramblepath Forest** (vert / forêt).

## 🔴 Villes (marqueurs rouges, cases détectées par script)

**Construites & placées :**

| Case | Nom | Statut |
|------|-----|--------|
| (8,8) | **Hearthvale City** *(ex-Cedolan, hub)* | ✅ appliqué |
| (11,11) 🔵 | **Willowrise** | ✅ appliqué |
| (10,5) | **Oakridge City** | ✅ placé (best-effort) |
| (16,4) | **Mistmere Town** *(ex-Lerucean, lac)* | ✅ appliqué |
| (6,13) | **Driftshore City** | ✅ placé (best-effort) |

**Villes futures (non construites) — noms en réserve par case :**

| Case | Décor | Nom réservé | Alternatives |
|------|-------|-------------|--------------|
| (12,2) grande | plateau nord | **Frostgate** | Pinehollow, Northwick |
| (15,1) | nord-est | **Birchholm** | Snowmere, Hollowfrost |
| (5,2) | NO, volcan | **Emberfall** | Cindercrest, Cinderton |
| (5,5) | NO, montagne | **Ashridge** | Cragmont, Stonereach |
| (12,4) | centre-nord (lac) | **Clearbrook** | Lakeshade, Brookhaven |
| (12,7) | plaines centrales | **Meadowbrook** | Fernvale, Hollowmede |
| (16,7) | centre-est | **Thornbury** | Fernwick, Bracken |
| (19,8) | est, montagne/grotte | **Ridgeforth** | Eastmarch, Stonereach |
| (10,14) | côte sud | **Tidewater** | Saltmarsh, Brinemouth |
| (14,14) grande | sud, avant Route Victoire (fin de jeu) | **Solcrown City** | Grandhollow, Crossreach |

## 🟢 Points naturels (marqueurs verts — forêts, plaines, volcan, antres légendaires)

| Case | Type | Nom proposé |
|------|------|-------------|
| (13,7) | forêt | **Bramblepath Forest** *(custom)* |
| (5,3) | volcan (antre légendaire ?) | **Cindercrest** (volcan) |
| (11,7) | plaine / bosquet | **Fernglade** |
| (2,13) | île ouest (antre légendaire ?) | **Saltisle** / sanctuaire |
| (22,8) | est (antre légendaire ?) | **Verdant Hollow** |

> Hypothèse lore : les spots verts « légendaires » pourraient être les **antres des gardiens des
> saisons** (Sprinis/Summis/Autis/Wintis). À confirmer avec [lore légendaires](lore-legendaires-saisons.md).

## 🟤 Grottes (marqueurs marron)

| Case | Nom proposé | Alternatives |
|------|-------------|--------------|
| (19,8) | **Cragmaw Cave** | Stonehollow, Deepmoor |

## 🏆 Route Victoire & Ligue (corrigé par l'auteur)

Géographie du coin sud confirmée par l'auteur + détection script (cases en `floor(px/16)`) :
- **(14,14)** 🔴 = **ville de fin de jeu** (avant la Route Victoire). Nom **réservé : Solcrown City** (validé).
- **(14,16)** 🟤 = **Route Victoire** = **Solstice Pass** ✅ (validé) *(alt. Equinox Cavern, Wardens' Pass)*.
- **(14,17)** = **Ligue Pokémon** = **Aetheris Plateau** ✅ (validé) → maps 035-038 **renommées** « Aetheris Plateau » + placées `0,14,17` (réf. Aetherion, gardien suprême).

## Option thématique — saisons (lien lore)

Le lore de Valora tourne autour des **4 saisons** (gardiens Sprinis/Summis/Autis/Wintis). Si tu
veux ancrer la géographie aux saisons, on peut nommer 4 villes-clés par saison, ex. :

- Printemps → **Bloomhaven** / Blossomvale
- Été → **Sunmeadow** / Emberfall
- Automne → **Amberfall** / Mapleton
- Hiver → **Frostgate** / Snowmere

> À toi de choisir : composés nature « neutres » (tableau ci-dessus) ou ancrage saisonnier, ou un
> mix. Une fois tes choix faits, je renomme les `Name = ...` correspondants dans
> `PBS/map_metadata.txt` (après validation).
