# Feature — Faune des routes de début (tables de rencontre)

- **Date :** 2026-06-24
- **Source :** audit F-21 (tables de rencontre sous-remplies), demande utilisateur
- **Statut :** **PROPOSITION** — game design / équilibrage à valider. **Rien n'est écrit dans `encounters.txt`** (règle d'or).
- **Résumé :** Propositions de tables de rencontre complètes (slots standard Essentials) pour les zones jouables custom de début (Route 1 → Route 4), cohérentes par biome et à progression de niveaux croissante. Pose la question clé de la variation **saisonnière** (pilier du lore Cyclerion).

> ⚠️ Ce document **propose** des tables prêtes-à-coller. Le contenu d'`encounters.txt` est une décision d'équilibrage : aucune écriture PBS tant que l'utilisateur n'a pas validé les [décisions à valider](#décisions-à-valider).

---

## 1. État des lieux (existant dans `encounters.txt`)

Constat audit F-21 confirmé : les tables `Land` des routes custom sont **sous-remplies**. En Essentials v21.1, une table `Land` standard comporte **12 slots** suivant la distribution de probabilités fixe :

`20, 20, 10, 10, 10, 10, 5, 5, 4, 4, 1, 1` (somme = 100).

| Map | Type(s) présents | Slots Land remplis | Manque |
|---|---|---|---|
| **002 Route 1** | Land,11 | 9 (20/20/20/15/15/10/10/10/5) | distribution non-standard ; ~3 slots |
| **083 Route 2** | Land,11 | 8 (20/20/15/15/10/10/5/5) | 4 slots |
| **084 Bramblepath Forest** | Land,12 | 8 (20/20/15/15/10/10/5/5) | 4 slots |
| **085 Route 3** | Land,11 + Water,2 + rods | 9 Land | 3 slots Land |
| **106 Route 4** | Land,11 | **4** (30/30/25/15) | **8 slots** (le plus critique) |
| **022 Willowrise** | *(aucune table)* | — | ville → pas de rencontres sauvages (normal) |

Remarques de format :
- Le 1ᵉ nombre après `Land,` est la **densité** (probabilité de rencontre par pas). Les tables existantes utilisent `11`/`12` ; le **défaut Essentials est 25**. Densité 11-12 = rencontres rares. → voir [décisions](#décisions-à-valider) (DEC-1).
- Les lignes de slot : `proba,ESPECE,niveauMin[,niveauMax]`. Les probas doivent suivre la distribution standard ci-dessus pour 12 slots (sinon Essentials renormalise, mais on perd la lisibilité).
- Le canon (`lore-legendaires-saisons.md`) : les 5 légendaires (AETHERION, CHAORION, SPRINIS, SUMMIS, AUTIS, WINTIS) sont des gardiens **scénarisés** → **exclus des tables sauvages** (DEC-3).

## 2. Biomes (croisé avec `map_metadata.txt`)

| Map | `Environment` / `BattleBack` | Biome retenu | Progression niveaux |
|---|---|---|---|
| 002 Route 1 | Outdoor, `field` | Plaine / prairie (départ) | 2-5 |
| 083 Route 2 | Outdoor, `field` | Prairie buissonnante | 3-6 |
| 084 Bramblepath Forest | `Environment = Forest`, `BattleBack = forest` | **Forêt** | 4-7 |
| 085 Route 3 | Outdoor, `field` (+ Water) | Prairie + point d'eau | 6-9 |
| 106 Route 4 | Outdoor, `field` | Route rocailleuse / abords montagneux | 11-14 |

Toutes les espèces citées ci-dessous ont été **vérifiées présentes dans `pokemon.txt`**.

---

## 3. Tables proposées (prêtes-à-coller, format `encounters.txt`)

> Niveaux croissants Route 1 → Route 4. On **conserve les espèces déjà choisies par l'auteur** quand elles sont cohérentes (continuité), on **complète** jusqu'à 12 slots et on **régularise** les probabilités. Densité harmonisée à **21** (proche du défaut, cohérent avec les routes "héritées" 028-075 du projet) — modifiable (DEC-1).

### [002] Route 1 — plaine de départ (niv. 2-5)

```
[002] # Route 1
Land,21
    20,PIDGEY,2,4
    20,SEEDOT,2,4
    10,SKITTY,2,4
    10,ZIGZAGOON,2,4
    10,BUDEW,2,4
    10,SHROOMISH,2,4
    5,PIDGEY,4,5
    5,WURMPLE,2,4
    4,POOCHYENA,3,5
    4,SNOVER,3,4
    1,MAGNEMITE,3,4
    1,EEVEE,3,5
```
*Notes : retiré le doublon de densité non-standard. SNOVER (rare) gardé comme clin d'œil "hiver" discret (cf. saisonnier, DEC-4). EEVEE conservé en ultra-rare (1 %).*

### [083] Route 2 — prairie buissonnante (niv. 3-6)

```
[083] # Route 2
Land,21
    20,ZIGZAGOON,3,5
    20,PIDGEY,3,5
    10,SEEDOT,3,5
    10,LOTAD,3,5
    10,TAILLOW,3,5
    10,BUDEW,3,5
    5,SHINX,4,6
    5,POOCHYENA,3,5
    4,SWABLU,4,6
    4,SKITTY,3,5
    1,RIOLU,4,6
    1,EEVEE,4,6
```
*Notes : reprend les choix de l'auteur (TAILLOW, SHINX, SWABLU, RIOLU rare). LOTAD prépare le point d'eau de Route 3.*

### [084] Bramblepath Forest — forêt (niv. 4-7)

```
[084] # Bramblepath Forest
Land,21
    20,WURMPLE,4,6
    20,VENIPEDE,4,6
    10,SEWADDLE,4,6
    10,SHROOMISH,4,6
    10,BUDEW,4,6
    10,TAILLOW,4,6
    5,PIDGEY,4,6
    5,SILCOON,5,7
    4,CASCOON,5,7
    4,ELECTRIKE,4,6
    1,SCYTHER,6,7
    1,SHINX,5,7
```
*Notes : palette "forêt" cohérente (bugs + plante). SILCOON/CASCOON ajoutés (évos de WURMPLE, immersifs). SCYTHER rare conservé.*

### [085] Route 3 — prairie + point d'eau (niv. 6-9)

```
[085] # Route 3
Land,21
    20,NIDORANmA,6,8
    20,NIDORANfE,6,8
    10,MEOWTH,6,8
    10,BUDEW,6,8
    10,SHINX,7,9
    10,STANTLER,7,9
    5,SPOINK,7,9
    5,ELECTRIKE,7,9
    4,SWABLU,7,9
    4,MURKROW,7,9
    1,STARLY,7,9
    1,EEVEE,7,9
Water,2
    60,WOOPER,7,9
    30,BUIZEL,7,9
    10,SURSKIT,7,8
OldRod
    70,MAGIKARP,5,7
    30,SHELLDER,6,8
GoodRod
    50,TYMPOLE,8,11
    30,PSYDUCK,9,11
    20,SHELLDER,9,12
SuperRod
    40,FINNEON,10,12
    40,BARBOACH,10,12
    20,CORPHISH,10,13
```
*Notes : Land complété à 12 slots ; Water et rods de l'auteur **conservés tels quels** (déjà bien remplis et cohérents). Les 3 starters R/S (TREECKO/TORCHIC/MUDKIP à 2 % chacun) de la table actuelle ont été **retirés du sauvage** — choix de design à confirmer (DEC-5).*

### [106] Route 4 — route rocailleuse (niv. 11-14)

```
[106] # Route 4
Land,21
    20,GEODUDE,11,13
    20,MAKUHITA,11,13
    10,NOSEPASS,11,13
    10,GLIGAR,11,13
    10,PHANPY,11,13
    10,MEDITITE,11,13
    5,ARON,12,14
    5,SPOINK,11,13
    4,SANDSHREW,12,14
    4,ELECTRIKE,12,14
    1,LARVITAR,12,14
    1,RIOLU,12,14
```
*Notes : biome rocailleux (GEODUDE/NOSEPASS/ARON/GLIGAR de l'auteur conservés). LARVITAR et RIOLU en ultra-rares (1 %) comme "perles" de zone. Plus gros gain : on passe de 4 → 12 slots.*

---

## 4. Question ouverte clé — variation saisonnière des rencontres

La **régulation des 4 saisons** est le pilier du lore (`lore-legendaires-saisons.md`). Faut-il, **dès maintenant**, faire varier les rencontres selon la saison ?

Essentials v21.1 **ne gère pas nativement** des tables `Land` par saison (il a `LandMorning`/`LandDay`/`LandNight`, mais **pas** `LandSpring/...`). Trois options :

- **Option A — Tables fixes (proposé par défaut).** On pose d'abord la faune de base (ce document), on **n'introduit pas** la saisonnalité tout de suite. Simple, testable immédiatement, réversible. La saisonnalité devient une feature dédiée plus tard (script/plugin + doc).
- **Option B — Saisonnalité légère par script (plugin).** Un plugin qui, selon une variable/switch de saison, **substitue** quelques slots (ex. SNOVER plus fréquent en "hiver", SEEDOT/BUDEW en "printemps"). Nécessite : décision de design de la mécanique de saison **documentée d'abord** (quelle variable, comment elle change), puis dev plugin. Hors périmètre de ce doc.
- **Option C — Maps dupliquées par saison.** Trop lourd (×4 maps), non retenu.

➡️ **Recommandation : Option A maintenant**, et ouvrir une feature séparée "rencontres saisonnières" (Option B) quand la **mécanique de saison** elle-même sera spécifiée dans `documents/`. Les tables ci-dessus laissent des "graines" cohérentes (SNOVER, SEEDOT, BUDEW) qui pourront devenir saisonnières sans refonte. **À trancher : DEC-4.**

---

## 5. Décisions à valider

| ID | Décision | Proposition par défaut |
|---|---|---|
| **DEC-1** | **Densité** des tables Land (probabilité de rencontre/pas). | Harmoniser à **21** (proche défaut). Alternative : garder 11-12 (rencontres rares) ou pousser à 25. |
| **DEC-2** | Adopter la **distribution standard 12 slots** (20/20/10/10/10/10/5/5/4/4/1/1) pour toutes les routes. | **Oui** (lisibilité + remplit l'audit F-21). |
| **DEC-3** | **Exclure les 5 légendaires** (AETHERION, CHAORION, SPRINIS, SUMMIS, AUTIS, WINTIS) de toute table sauvage (ils sont scénarisés). | **Oui** (cohérent canon). |
| **DEC-4** | **Saisonnalité** des rencontres dès maintenant ? | **Non** (Option A : tables fixes), feature dédiée plus tard. |
| **DEC-5** | **Starters sauvages** sur Route 3 (TREECKO/TORCHIC/MUDKIP à 2 % chacun, présents dans la table actuelle) : garder ou retirer ? | **Retirer** du sauvage (les starters se choisissent ; rareté incohérente). À confirmer. |
| **DEC-6** | **Raretés "perles"** (EEVEE, RIOLU, LARVITAR, SCYTHER à 1 %) early-game : OK ou trop généreux ? | **OK** à 1 % (motive l'exploration). |
| **DEC-7** | **Espèces** précises par route (palette biome) : valider la liste finale. | Voir tables §3. |

---

## 6. Vérifications faites

- **Format** confirmé sur les tables existantes (`Land,<densité>` puis `proba,ESPECE,nivMin[,nivMax]`).
- **Biomes** croisés avec `map_metadata.txt` (084 = `Environment = Forest` ; autres `Outdoor`/`field`).
- **Existence des espèces** : toutes les espèces proposées sont présentes dans `pokemon.txt` (vérifié sur la liste complète des `[ESPECE]`).
- **Canon** : légendaires exclus du sauvage ; aucun point de lore inventé. La saisonnalité reste une **question ouverte** (non tranchée d'office, conforme à la règle d'or).

## 7. Liens

- Lore saisons : [lore-legendaires-saisons.md](lore-legendaires-saisons.md)
- Audit F-21 : [audit-global-2026-06-23.md](audit-global-2026-06-23.md)
