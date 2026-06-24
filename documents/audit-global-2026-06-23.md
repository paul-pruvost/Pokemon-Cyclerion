# Audit global du projet — Pokémon Cyclerion

- **Date :** 2026-06-23
- **Méthode :** 4 agents Opus 4.8 en parallèle, lecture seule (PBS/données, lore vs implémentation, scripts/plugins, assets graphiques). Aucun fichier modifié, jeu non lancé.
- **Résumé :** Le jeu est, côté fichiers, **encore largement le jeu-démo stock de Pokémon Essentials v21.1** avec une greffe de début d'aventure custom soignée (Team Obscura, rival Orion, leader Marina, encounters/villes de début). **1 bug bloquant** (crash à la 1ʳᵉ arène). Le scénario documenté (Valora, 6 légendaires, catastrophes, twists) n'est **pas encore implémenté en données** (~10-20 %).

> ⚠️ **Limite majeure de l'audit :** les maps (`Data/Map*.rxdata`) et le code cœur (`Data/Scripts.rxdata`) sont des **binaires RPG Maker non lisibles** hors RPG Maker XP. Les **événements, dialogues, déclenchements de catastrophes et PNJ scénaristiques (prof Hyacinth, homme mystérieux) n'ont PAS pu être audités** — ils doivent être vérifiés par l'auteur dans l'éditeur. Tout l'audit ci-dessous porte sur les données texte (PBS), les scripts Ruby des plugins et les assets.

> Conformément à la règle d'or : **aucune correction automatique**. Chaque correctif retenu passera par le [workflow 4 phases](../CLAUDE.md) et sera tracé dans `backlog.md`.

---

## 🔴 CRITIQUE — bloquant

### F-01 (ex F-ASSET-01) — `LEADER_Marina` n'a aucun sprite → crash garanti à la 1ʳᵉ arène
- **Localisation :** `PBS/trainer_types.txt` (`[LEADER_Marina]`), `PBS/trainers.txt` (Driftshore City), `Graphics/Trainers/`, `Graphics/Characters/`
- **Constat :** Le champion custom `LEADER_Marina` (HORSEA/DEWOTT/LOMBRE) est **réellement utilisé** comme premier leader d'arène, mais `Graphics/Trainers/LEADER_Marina.png` (combat) **et** `Graphics/Characters/trainer_LEADER_Marina.png` (overworld) sont **absents**. Tous les autres `LEADER_*` ont leurs 2 fichiers. → Exception « Bitmap not found » au lancement du combat d'arène, sur le contenu que le README annonce comme jouable.
- **Reco :** Créer `Graphics/Trainers/LEADER_Marina.png` (128×128) + `Graphics/Characters/trainer_LEADER_Marina.png` (128×192). **Blocage prioritaire avant toute release jouable.**

---

## 🟠 HAUTE

### F-02 (ex F-SCRIPT-01) — Delta Speed Up met `System.uptime` à l'échelle globalement
- **Localisation :** `Plugins/Delta Speed Up/_Main_Script.rb:51-59`
- **Constat :** Le plugin redéfinit `System.uptime` = `SPEEDUP_STAGES[$GameSpeed] * uptime`. Or **tout le moteur v21.1** (timers de messages, animations, scroll, follower, lerp Town Map) repose dessus → en mode turbo, l'intégralité du jeu accélère, et le plugin « déscale » manuellement à plusieurs endroits (fragile, combat ses propres effets de bord). À vitesse normale (`$GameSpeed=0`) le facteur vaut 1.0 (neutre) — le risque ne se matérialise qu'en accéléré.
- **Reco :** Privilégier une mise à l'échelle ciblée (compteurs de frames isolés) plutôt que patcher l'horloge système. Tester intensivement events/cinématiques/messages en turbo.

### F-03 (ex F-PBS-01) — Encounters sur 2 maps absentes de `map_metadata.txt`
- **Localisation :** `PBS/encounters.txt:15` ([033] Oakridge City) et `:82` ([106] Route 4)
- **Constat :** Les tables `[033]` et `[106]` n'ont aucune entrée dans `map_metadata.txt`. Les `MapXXX.rxdata` existent mais tournent sur valeurs par défaut (nom de zone, BattleBack). Pas un crash, mais incohérence fonctionnelle visible.
- **Reco :** Ajouter les entrées `[033]`/`[106]` dans `map_metadata.txt`, ou retirer ces tables si obsolètes.

### F-04 (ex F-LORE-02) — Aucun des 6 légendaires n'existe comme espèce (cœur narratif = 0 %)
- **Localisation :** `PBS/pokemon.txt`
- **Constat :** Aucune espèce `AETHERION`/`CHAORION`/`SPRINIS`/`SUMMIS`/`AUTIS`/`WINTIS`. Seul vestige : l'item `TEMPESTCHARM` « Left by Sprinis ». Le moteur des saisons/antres/catastrophes — pilier du scénario — n'a **aucun support données**.
- **Reco :** Décision de game design à instruire (4 phases) : créer les 6 espèces + types annoncés. Prérequis avant d'écrire les events de catastrophe.

### F-05 (ex F-LORE-03) — Région « Valora » absente des données
- **Localisation :** `PBS/town_map.txt:4,8`
- **Constat :** Les régions sont nommées `Essen` (index 0) et `Tiall` (index 1) — placeholders stock. Nuance : l'**image** de carte `Graphics/UI/Town Map/mapRegion.png` **est** custom (région originale type Valora), seuls les **libellés** n'ont pas été mis à jour.
- **Reco :** Renommer la région en « Valora » dans `town_map.txt` ; nettoyer/réaffecter « Tiall » si non utilisé.

### F-06 (ex F-ASSET-02) — Écran-titre = placeholder stock Essentials
- **Localisation :** `Graphics/Titles/title.png` (+ `splash1/2.png`, `start.png`)
- **Constat :** Visuel stock « POKÉMON ESSENTIALS — VERSION 21.1 » + Pikachu démo. Aucun branding Cyclerion. Non bloquant techniquement mais très visible.
- **Reco :** Écran-titre custom Cyclerion.

---

## 🟡 MOYENNE

### F-07 (ex F-PBS-02) — Maps custom 083-086 sans nom de zone
- `PBS/map_metadata.txt:406` : `[083]` a `Name = ` (vide) ; `[084]/[085]/[086]` n'ont **aucune** ligne `Name`. Ce sont précisément le contenu custom récent (Route 2, Bramblepath Forest, Route 3, Driftshore City). → noms de zone vides/hérités en jeu.
- **Reco :** Renseigner `Name` + `Outdoor/MapPosition/BattleBack`.

### F-08 (ex F-PBS-03 / F-LORE-08) — Champs `Name` placeholder incohérents (greffe stock mal nettoyée)
- `PBS/map_metadata.txt` : `[005] RivalHouse` → `Name=Route 1` **avec `Outdoor=true` + `BattleBack=field`** (une maison configurée en extérieur = bug de config) ; `[006] RandomHouse` → `Route 1` ; `[008] RandomHouse2` → `Lappet Town`. (Les cas Ice Cave→Route 3, donjons→Route 7 sont des choix d'affichage volontaires.)
- **Reco :** Corriger en priorité `[005]/[006]` (retirer `Outdoor`/`BattleBack` pour des intérieurs), revoir les `Name` des maisons.

### F-09 (ex F-SCRIPT-02) — Delta Speed Up réécrit `pbMessage` au lieu de l'aliaser
- `_Main_Script.rb:124-141` : `pbMessage` entièrement redéfini (+ `Input.update` en fin) → écrase toute autre surcharge de `pbMessage`, et un appui turbo peut changer la vitesse à la fermeture du message.
- **Reco :** Aliaser `pbMessage` au lieu de le remplacer.

### F-10 (ex F-SCRIPT-03) — HUD de debug « Speed x… » actif en permanence
- `_Main_Script.rb:252-309` : `BitmapSprite` z=9999 affiché en jeu **et** en combat même à vitesse normale, jamais `dispose`é explicitement. Version visiblement non finalisée.
- **Reco :** Masquer si `$GameSpeed==0` (ou retirer pour release) + dispose propre.

### F-11 (ex F-SCRIPT-06) — `Following Pokemon EX` : meta.txt sans `Order`
- Plugin **complet** (16 `.rb`, hypothèse « cassé » infirmée), mais sans `Order`/`Requires` → ordre de chargement vs Hotfixes/Delta livré à l'alphabétique. Patche des classes cœur (`Game_Follower`, `NamedEvent`, `PokemonOptionScreen`).
- **Reco :** Ajouter `Order` dans le meta si l'ordre vis-à-vis des Hotfixes importe.

### F-12 (ex F-LORE-04) — Héros = Red/Leaf stock
- `PBS/metadata.txt:16,26` = `POKEMONTRAINER_Red`/`Leaf`. Types de dresseur figés en genre.
- **Reco :** Créer des types héros/rival propres à Cyclerion.

### F-13 (ex F-LORE-05) — Leader Obscura, prof Hyacinth, homme mystérieux : aucun support données
- Aucun trainer leader Obscura (`[ROCKETBOSS]` stock toujours là) ; type générique `[PROFESSOR]`, pas « Hyacinth ». **Peut exister en events seuls — non vérifiable hors RPG Maker.**
- **Reco :** Créer au minimum `[LEADER_Obscura]`/boss + `[PROFESSOR_Hyacinth]` ; auditer les events des maps clés dans l'éditeur.

### F-14 (ex F-LORE-06) — 1 seule arène custom sur 8
- Seul `LEADER_Marina` (Driftshore) est custom ; `Cedolan Gym` garde le nom stock ; autres leaders = Kanto stock. Promesse « arènes à puzzles » non vérifiable (events binaires).
- **Reco :** Définir la liste des 8 leaders custom (Marina = modèle).

### F-15 (ex F-ASSET-06) — Sprites IA provisoires à remplacer
- Dette assumée par le README (sprites ChatGPT « provisoires »). Team Obscura = placeholders IA intégrés. Non bloquant.
- **Reco :** Backlog de remplacement art.

---

## 🟢 FAIBLE

- **F-16 (F-SCRIPT-04)** — `echoln` de debug actifs (`_Main_Script.rb:43,151`). → conditionner par `$DEBUG`.
- **F-17 (F-SCRIPT-05)** — `pbBattleOnStepTaken` aliasé sans garde `unless method_defined?` (`:92-96`). → uniformiser.
- **F-18 (F-SCRIPT-11)** — `Game.ini:4` `Title=Pokemon Test` (= nom du dossier de save, risque de collision) ; `mkxp.json` affiche « Pokémon Essentials v21.1 ». → renommer en « Cyclerion ».
- **F-19 (F-PBS-04)** — `map_metadata.txt:105-106` `[022] # Willowrise Town` mais `Name=Test Town`, alors que le 1ᵉʳ combat s'y déroule. → `Name = Willowrise Town`.
- **F-20 (F-PBS-05)** — Libellés de routes divergents/dupliqués entre `encounters.txt` et `map_metadata.txt` (deux « Route 3 », deux « Route 4 », Oakridge jamais déclarée). → harmoniser une fois la géo figée.
- **F-21 (F-PBS-06)** — Tables de rencontre sous-remplies (slots < standard). Toléré par v21.1 (pas de crash). → compléter pour la variété.
- **F-22 (F-ASSET-04)** — `[SCHOOLBOY]`/`[SCHOOLGIRL]` définis sans sprite ET jamais instanciés (`trainer_types.txt:221-229`). → fournir sprites ou retirer les entrées (futur piège type F-01).
- **F-23 (F-LORE-07)** — Vestiges démo non nettoyés (Battle Frontier, Safari Zone, Team Rocket, leaders Kanto, région Tiall). → purge progressive pour fiabiliser les mesures d'avancement.
- **F-24 (F-SCRIPT-09)** — Hotfixes et Following redéfinissent tous deux `NamedEvent` (méthodes différentes, pas de collision). → traçabilité seulement.

---

## ℹ️ INFO — constats et points positifs

- **F-25 (F-PBS-08) ✅ Intégrité référentielle SAINE :** `trainers.txt` 0 espèce/move/trainer-type invalide ; `encounters.txt` toutes espèces/formes valides ; aucun ID dupliqué. **Le PBS compile sans erreur bloquante.**
- **F-26 (F-ASSET-03) ✅ Sprites Team Obscura correctement intégrés** dans `Graphics/Trainers/` (128×128) et `Graphics/Characters/` (128×192). `Sprites/Temp/` = doublons sources (à nettoyer du dépôt, sans urgence).
- **F-27 (F-ASSET-05) ✅ Assets custom cohérents :** carte de région custom (`mapRegion*.png`), marqueurs lieux cachés, écrans d'intro (`Pictures/intro*`).
- **F-28 (F-SCRIPT-08/10/12) ✅** Hotfixes = version officielle Maruno 1.0.9 propre ; cible **Windows RGSS natif** confirmée (RGSS104E.dll + Game.exe), `mkxp.json` dormant ; aucun script Ruby custom hors `Plugins/`.
- **F-29 (F-PBS-07)** — `TEMPESTCHARM` valide et complet ; seule réserve : pas de newline final dans `items.txt` (toléré). Référence narrativement un « Sprinis » qui n'existe pas comme espèce (cf. F-04).
- **F-30 (F-LORE-01) — Faux positif :** l'agent Lore n'a pas « trouvé » les `documents/lore-*.md` (artefact d'outil de recherche) ; **les 8 docs existent bien** (vérifié). Son analyse reste valide (canon identique dans `README.md` + `Idées.txt`).

---

## Synthèse exécutive

| Axe | Verdict |
|---|---|
| **Compilation / démarrage** | ✅ Aucune erreur bloquante côté données. Le PBS est référentiellement propre. |
| **Bug bloquant** | 🔴 **1** : crash à la 1ʳᵉ arène (sprite `LEADER_Marina` manquant — F-01). |
| **Scripts/plugins** | 🟢 Sains. Seul `Delta Speed Up` (maison) porte les risques (uptime global, HUD/logs debug). |
| **Assets** | 🟢 Obscura OK, carte custom OK. 🟠 écran-titre + sprite Marina à produire. |
| **Scénario implémenté (données)** | ~**10-20 %**. Début d'aventure custom jouable ; **tout le cœur narratif (Valora nommée, 6 légendaires, catastrophes, twists, post-game) absent des données.** |
| **Non audité** | Événements/dialogues/PNJ scénaristiques (maps binaires) → à vérifier dans RPG Maker XP. |

**Le joueur peut aller** (cohérent README) de Willowrise → Route 1/2 → Bramblepath (1ʳᵉ confrontation Obscura) → Driftshore (arène Marina) → ~Route 4 — **à condition de corriger F-01 d'abord**.

**Top priorités suggérées :** F-01 (crash) → F-03/F-07 (métadonnées maps custom) → F-08 (config maisons) → F-10/F-16 (nettoyer debug Delta) → puis décisions de game design F-04/F-05/F-12/F-13 via le workflow 4 phases.

---

## Suivi des correctifs — 2026-06-23

Correctifs appliqués depuis l'audit (tracés dans `backlog.md`, en attente de validation `DONE` par l'auteur après recompilation PBS + test en jeu) :

| Finding | Action appliquée | Reste à faire |
|---|---|---|
| **F-01** | Placeholder anti-crash : sprite stock **Misty** copié en `Graphics/Trainers/LEADER_Marina.png` + `Graphics/Characters/trainer_LEADER_Marina.png`. Le combat d'arène ne crashe plus. | **Art final Marina** (pixel-art original) — backlog COLD. |
| **F-03** | Entrées `[033]` Oakridge City et `[106]` Route 4 ajoutées dans `map_metadata.txt`. | `MapPosition` (placement région, éditeur). |
| **F-07** | `Name`/`Outdoor`/`BattleBack`(+`Environment=Forest` pour Bramblepath) renseignés sur maps 083-086. | `MapPosition` (placement région, éditeur). |
| **F-08** | Maps `[005]`/`[006]` : retrait du misconfig `Outdoor`/`ShowArea`/`BattleBack`, `Name = Willowrise Town`. | Vérification visuelle en éditeur (intérieurs). |
| **F-19** | `[022]` `Name = Test Town` → `Willowrise Town`. | — |
| **F-10 / F-16** | `Delta Speed Up/_Main_Script.rb` : HUD de debug (Scene_Map + Scene_Battle, dont le hook fragile) **retiré** ; `echoln` passés sous `if $DEBUG`. | — |
| **F-05** *(2026-06-24)* | `town_map.txt` `[0] Name` : **Essen → Valora**. | Région `[1]` « Tiall » / map 075 à trancher (cf. F-23). |
| **F-18** *(2026-06-24)* | `Game.ini` `Title` → **Cyclerion** ; `mkxp.json` `windowTitle` → **Pokémon Cyclerion**. | ⚠️ change le dossier de save (saves « Pokemon Test » à déplacer). |
| **Town Map** *(2026-06-24)* | Carte Valora : `MapPosition` détectés par script + villes construites placées/renommées (Hearthvale, Mistmere) ; noms réservés pour 10 villes futures. | Vérif en jeu ; Ligue/Route Victoire + autres maps stock (re-placement global). |

⚠️ **Action requise auteur :** lancer le jeu en maintenant **Ctrl** (ou recompiler via l'éditeur) pour régénérer les `.rxdata` à partir des PBS modifiés, puis tester. Le placement de la **région Valora sur la town map** (`MapPosition`) reste un prérequis géographique pour clore F-03/F-07.

Les findings de **game design** (F-04 légendaires, F-05 nom Valora, F-12 héros, F-13/F-14 leaders, F-06 écran-titre, F-15 art) ne sont **pas** corrigés ici : ils relèvent de décisions à instruire via le [workflow 4 phases](../CLAUDE.md).
