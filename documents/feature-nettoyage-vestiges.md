# Nettoyage des vestiges du jeu-démo Essentials (F-21, F-22, F-23)

- **Date :** 2026-06-24
- **Auteur :** Claude (audit remediation)
- **Source :** `documents/audit-global-2026-06-23.md` (findings F-21, F-22, F-23, tous priorité FAIBLE)
- **Résumé :** F-22 appliqué (suppression sûre, prouvée orpheline) ; F-21 et F-23 = **plans uniquement**, aucune modification appliquée car fortement liés à des maps/events binaires non audités.

> ⚠️ Rappel règle d'or projet : maps et events sont des `Data/Map*.rxdata` **binaires non audités**. Un trainer-type, une map ou un item supprimé peut être référencé par un event invisible → crash. On n'applique QUE les suppressions **prouvées sûres**.

---

## ✅ F-22 — `[SCHOOLBOY]` / `[SCHOOLGIRL]` retirés (APPLIQUÉ)

### Décision
Suppression des deux entrées de `PBS/trainer_types.txt` (anciennes lignes 221-229).

### Preuve d'innocuité (recherches effectuées)
1. **Aucun sprite** : `Graphics/Trainers/` ne contient aucun fichier `SCHOOLBOY*` / `SCHOOLGIRL*` / `*chool*`.
2. **Aucune instance de dresseur** : `trainers.txt` ne contient que 27 entrées custom (RIVAL1, CAMPER, LASS, TEAMOBSCURA_*, LEADER_Marina, etc.) ; aucune n'utilise ces types.
3. **Aucune référence PBS** : recherche `SCHOOLBOY|SCHOOLGIRL` dans tout `PBS/` → seules les 2 définitions de `trainer_types.txt`.
4. **Aucune référence dans les maps/data binaires** : `grep` sur `Data/Map*.rxdata` et `Data/trainers.dat` → 0 occurrence. La seule trace binaire est `Data/trainer_types.dat` (= compilation du PBS, régénérée à la recompilation).

### Action appliquée
- `PBS/trainer_types.txt` : suppression du bloc `[SCHOOLBOY]` + `[SCHOOLGIRL]` (et leur séparateur).
- **Reste à faire (auteur)** : recompiler le PBS (lancer le jeu en maintenant **Ctrl** ou via l'éditeur) pour régénérer `trainer_types.dat`, puis test en jeu.

> Type **prouvé orphelin** : aucun risque connu. Le seul cas où il faudrait annuler serait un event binaire qui instancierait un dresseur de ce type — exclu par les recherches ci-dessus (aucune instance dans `trainers.txt`, donc aucun event ne peut le déclencher : un combat dresseur référence une entrée de `trainers.txt`, pas un type seul).

---

## 📋 F-21 — Tables de rencontre sous-remplies (PLAN seulement)

### Constat
`PBS/encounters.txt` comporte deux ensembles :
- **Maps Valora actives (custom)** : `[002]` Route 1, `[033]` Oakridge City, `[083]` Route 2, `[084]` Bramblepath Forest, `[085]` Route 3, `[106]` Route 4.
- **Maps démo stock** (28, 31, 34, 39, 41, 44, 47, 49, 50, 51, 66, 68, 69, 70, 75) : voir F-23.

La table **`[106]` Route 4** est la plus pauvre : une seule méthode `Land,11` avec **4 espèces** (GEODUDE, MAKUHITA, NOSEPASS, GLIGAR) sommant 100 %, mais bien en dessous des 12 slots d'une table Land standard Essentials. Toléré par v21.1 (pas de crash), mais variété faible.

### Pourquoi c'est un PLAN et pas une application
Compléter une table = **choisir des espèces** = décision de game design (cohérence biome/saison, courbe de niveaux, rareté des starters/légendaires). La règle d'or impose de **documenter la décision avant d'implémenter**. Aucune doc de décision n'existe encore sur la faune de chaque route.

### Risques
- Faible risque technique (encounters.txt est du texte, recompilable, pas de lien binaire dur).
- Risque de cohérence : introduire des espèces qui contredisent le lore (saisons, biomes) ou la progression. Ex. Route 4 est rocheuse (Geodude/Makuhita/Nosepass) → toute ajout doit rester cohérent.

### Plan proposé (à valider via workflow 4 phases)
1. **Décision design préalable** : créer `documents/feature-faune-routes-valora.md` listant, par map Valora active, le biome, la saison dominante, la courbe de niveaux cible et les espèces autorisées (en cohérence avec `lore-legendaires-saisons.md`).
2. **Standard de remplissage** : viser ~8-12 slots pour `Land`, ajouter méthodes manquantes cohérentes (`Water`/`OldRod`/`GoodRod`/`SuperRod` là où il y a de l'eau) — mais **uniquement** si la map le justifie géographiquement.
3. **Priorité** : `[106]` Route 4 (la plus pauvre), puis revue des autres tables Valora actives.
4. **Implémentation** : éditer `PBS/encounters.txt`, recompiler (Ctrl), tester les rencontres en jeu.

### Décisions à valider
- Veut-on compléter toutes les tables Valora ou seulement Route 4 ?
- Faut-il introduire la variation par saison (`LandWinter`/`LandSummer`… si supporté par le plugin saisons) dès maintenant ou plus tard ?

---

## 📋 F-23 — Vestiges démo (PLAN de purge prudente, RIEN SUPPRIMÉ)

### Inventaire des vestiges (audité dans les PBS texte)

**Région fantôme « Tiall » (`town_map.txt`)**
- `[1] Name = Tiall` / `Filename = mapRegion1.png` / `Point = 13,16,Here` → 2ᵉ région démo, sans rapport avec Valora.

**Battle Frontier — `map_metadata.txt` `[052]`→`[065]`** (14 maps) :
- 052 Battle Frontier, 053 Poké Center, 054 Mart, 055 Battle Tower, 056 arena, 057 Stadium Cup lobby, 058 Battle Palace, 059 arena, 060 Battle Arena, 061 arena, 062 Battle Factory, 063 corridor, 064 arena, 065 corridor.
- **Connectée au monde jouable** : `map_connections.txt:27` → `Battle Frontier (52) - Route 7 (47)`. La Route 7 (47) est elle-même un nœud du graphe relié à Cedolan City (7), zone potentiellement traversée.

**Safari Zone — `map_metadata.txt` `[066]`,`[067]`,`[068]`** + `encounters.txt [066]/[068]` + `[068] SafariMap = true`. Item `SAFARIBALL` dans `items.txt`.

**Maps démo annexes** : `[069]` Route 8, `[070]` Route 8 underwater, `[071]` Route 8 harbor, `[072]` Berth Island, `[073]` Faraday Island, `[074]` Route 6 Cycling Road gate, `[075]` Tiall Region (map sur disque : `Data/Map075.rxdata` existe).

**Team Rocket**
- `trainer_types.txt` : `[TEAMROCKET_M]`, `[TEAMROCKET_F]`, `[ROCKETBOSS]`.
- **Aucune instance** dans `trainers.txt` (0 dresseur Rocket jouable).
- Référencés en masse dans `cup_little_trainers.txt` et `cup_poke_trainers.txt` (données de **Battle Tournament / Cup** — les fichiers `cup_*.txt` sont les rosters du tournoi chargés par les scripts Essentials du Battle Frontier).

**Leaders Kanto — `trainer_types.txt`**
- `[LEADER_Brock]`, `[LEADER_Misty]`, `[LEADER_Surge]`, `[LEADER_Erika]`, `[LEADER_Koga]`, `[LEADER_Sabrina]`, `[LEADER_Blaine]`, `[LEADER_Giovanni]` (8 types stock).
- **Aucune instance Kanto** dans `trainers.txt` (seul `LEADER_Marina` est custom et instancié). Les leaders Kanto que l'audit évoque (F-14) vivent dans les **events binaires des arènes**, pas dans le PBS texte.
- ⚠️ Note F-01 : le placeholder anti-crash de Marina a copié le sprite **Misty**. Tant que cette dette n'est pas levée, ne pas toucher aux assets Misty.

### Dépendances probables (pourquoi c'est risqué)
1. **Maps binaires non auditées** : chaque map démo (052-075) est un `Data/Map*.rxdata` avec des events (warps, PNJ, déclencheurs Battle Frontier/Safari). Supprimer une map ou casser un warp = crash potentiel au franchissement.
2. **Graphe de connexions vivant** : `map_connections.txt` relie Battle Frontier (52) à Route 7 (47), nœud du monde jouable (Cedolan City hub). Retirer 52 sans nettoyer la connexion = warp orphelin.
3. **Scripts Battle Frontier** : le Battle Frontier et la Cup s'appuient sur des données (`cup_*.txt`) et des scripts Essentials. Supprimer `TEAMROCKET_*` cassera la compilation des `cup_*_trainers.txt` qui les référencent (espèces/types invalides → erreur de compilation PBS).
4. **Leaders Kanto** : supprimer un `LEADER_*` type cassera tout event de gym binaire qui instancie encore ce type (F-14 confirme que la plupart des gyms sont encore stock Kanto). **Suppression impossible avant refonte des 8 arènes dans RPG Maker XP.**
5. **Item SAFARIBALL / Pewter Crunchies** : potentiellement référencés par des events de Mart/Safari binaires.

### Ordre de purge sûr proposé (du moins au plus risqué)

> Aucune étape n'est appliquée ici. Chaque étape doit être validée + testée individuellement en jeu (Ctrl + recompile + parcours).

**Étape 0 — Préparation (sans risque)**
- Documenter la décision « le jeu n'aura ni Battle Frontier, ni Safari Zone, ni 2ᵉ région Tiall » (ou l'inverse) dans une doc de décision dédiée. Tant que ce n'est pas tranché, **on ne purge rien**.

**Étape 1 — Coupes textuelles à faible risque, réversibles (git)**
- `town_map.txt` `[1] Tiall` : candidate la plus isolée — c'est une entrée de région de la carte du monde. Retirer **uniquement** après avoir vérifié qu'aucun event binaire n'appelle `pbShowMap`/`setRegion` vers la région 1 (vérif RPG Maker XP requise). Risque résiduel : faible.
- `encounters.txt` entrées des maps qu'on décide de supprimer (066, 068, 075, etc.) : sûres à retirer **seulement après** que les maps correspondantes soient retirées (sinon table vide = comportement par défaut, pas de crash, mais incohérent).

**Étape 2 — Connexions (avant toute suppression de map)**
- Retirer `map_connections.txt:27` (Battle Frontier 52 ↔ Route 7 47) **avant** de toucher à la map 52, pour éviter un warp orphelin. Vérifier qu'aucune autre connexion ne pointe vers 052-075.

**Étape 3 — Maps binaires (RPG Maker XP obligatoire, hors périmètre Claude)**
- Suppression effective des maps 052-075 = **uniquement dans RPG Maker XP** (gestion de l'arbre des maps + `mapinfos.rxdata`). Claude ne peut pas le faire.
- Avant suppression : ouvrir chaque map dans RPG Maker XP, vérifier les warps entrants/sortants, et qu'aucun event d'une map conservée ne fait `pbTransition`/warp vers ces IDs.
- Après suppression des maps : nettoyer leurs entrées `map_metadata.txt` correspondantes.

**Étape 4 — Trainer types Kanto & Team Rocket (en DERNIER, très risqué)**
- `LEADER_Brock/Misty/Surge/Erika/Koga/Sabrina/Blaine/Giovanni` : ne retirer qu'**après** que les 8 arènes soient refondues custom (cf. F-14) et qu'aucun event de gym binaire n'instancie plus ces types. Vérification exhaustive en éditeur requise.
- `TEAMROCKET_M/F`, `ROCKETBOSS` : **ne pas retirer tant que** les `cup_*_trainers.txt` les référencent. Deux options à trancher :
  - (a) supprimer aussi les rosters Cup/Battle Tournament (`cup_*.txt`) si le mode tournoi est abandonné, **puis** retirer les types Rocket ;
  - (b) conserver les types Rocket tant que le Battle Tournament reste actif.
- Sinon : **erreur de compilation PBS** (type de dresseur inconnu dans cup_*.txt).

**Étape 5 — Items**
- `SAFARIBALL`, `PEWTERCRUNCHIES` : ne retirer qu'après audit des events des Mart/Safari binaires (un event `pbReceiveItem`/boutique peut les référencer). Faible priorité.

### Ce qui exige RPG Maker XP (hors capacités Claude)
- Toute **suppression de map** (052-075) : arbre des maps + `mapinfos.rxdata`.
- Vérification des **warps/events** entrants vers ces maps.
- Refonte des **arènes custom** préalable à la suppression des `LEADER_*` Kanto.

### Décisions à valider (bloquantes avant toute purge)
1. Le jeu Cyclerion **abandonne-t-il** Battle Frontier, Safari Zone, Battle Tournament (Cup) et la région « Tiall » ? (Oui = on planifie la purge ; tant que non tranché, statu quo.)
2. Si le Battle Tournament est conservé, on **garde** `TEAMROCKET_*` (et donc on ne les purge pas).
3. Calendrier : la purge des `LEADER_*` Kanto est **subordonnée** à la refonte des 8 arènes (F-14) — accepté ?

---

## Récapitulatif

| Finding | Statut | Action |
|---|---|---|
| **F-22** | ✅ APPLIQUÉ (prouvé sûr) | `[SCHOOLBOY]`/`[SCHOOLGIRL]` retirés de `trainer_types.txt`. Recompile + test auteur requis. |
| **F-21** | 📋 PLAN | Aucune modif. Décision design (faune routes) à documenter d'abord. |
| **F-23** | 📋 PLAN | Aucune modif. Purge progressive subordonnée à validation + RPG Maker XP. |
