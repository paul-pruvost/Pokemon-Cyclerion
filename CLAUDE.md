# Pokémon Cyclerion — Instructions pour Claude

> Fangame développé en solo avec **Pokémon Essentials v21.1** (RPG Maker XP, Ruby/RGSS).
> Région inédite **Valora**, scénario original autour des saisons, des légendaires gardiens et de la **Team Obscura**.

## ⚖️ Règle d'or absolue (prime sur toutes les autres)

> **La documentation (lore + game design) pilote le contenu du jeu, et non l'inverse. Toute décision de scénario, de game design ou technique doit être écrite dans la documentation AVANT d'être implémentée dans le jeu.**

Conséquences pratiques :

1. **Aucun contenu de jeu** (map, événement, dialogue, combat, PBS, script) ne doit être produit tant que la décision correspondante (point de lore, mécanique, équilibrage, comportement attendu) **n'est pas documentée** dans `./documents/` et référencée dans l'[Index documentaire](#index-documentaire).
2. Si une décision n'est pas encore documentée, Claude **arrête la production de contenu** et :
   - rédige (ou demande à l'utilisateur de valider) le document de décision dans `./documents/`,
   - met à jour l'index,
   - ouvre une entrée correspondante dans `./backlog.md` si l'implémentation suit.
3. Quand une modification révèle une décision implicite jamais documentée (ex. un point de lore supposé, une règle d'équilibrage), **on documente d'abord, puis on implémente** — jamais l'inverse.
4. La documentation est la **source de vérité** ; en cas de désaccord doc ↔ jeu, c'est le jeu qui est considéré comme à corriger (réaligner sur la doc), sauf si l'utilisateur valide explicitement une mise à jour de la doc.
5. Le **canon du lore** vit dans `./documents/` (voir l'index). En cas de doute sur une question d'histoire, de personnage ou de légendaire, Claude lit ces documents avant de répondre et **ne réinvente jamais** un point d'histoire.

## 🔁 Workflow standard en 4 phases (déclenché à chaque expression de besoin)

Quand l'utilisateur exprime un besoin (nouvelle zone, arène, événement scénarisé, mécanique, équilibrage, correction de bug), Claude **suit strictement ces 4 phases dans l'ordre**, sans en sauter aucune.

### Phase 1 — Écoute

- Claude est en **mode prise de notes uniquement**.
- **Aucune proposition de contenu**, aucune solution, aucune mécanique suggérée.
- Claude consigne ce que dit l'utilisateur dans un document dédié sous `./documents/` (créé à l'ouverture de la phase, format `feature-<slug>.md` ou réutilisation d'un doc existant ; on peut aussi démarrer via `/brainstorm <thème>`).
- Claude peut reformuler pour vérifier, mais sans extrapoler ni inventer de lore.

### Phase 2 — Challenge

- Claude relit le document de Phase 1 + l'**Index documentaire** (RAG) pour identifier ce qui existe déjà (lore, mécaniques, zones liées).
- Claude **challenge** le besoin :
  - questions de clarification (cas limites, cohérence scénaristique, équilibrage),
  - recoupement avec le lore et les docs existants (incohérences, contradictions de canon, dépendances entre zones/événements),
  - analyse d'impact sur le reste du jeu (progression, accès, séquence d'événements, PBS partagés).
- Les questions et l'analyse d'impact sont **ajoutées au document** (sections _Questions ouvertes_, _Impact_, _Décisions_).
- On itère **tant qu'il reste un doute**. Pas de passage à la Phase 3 tant que la section _Décisions_ n'est pas complète et validée par l'utilisateur.

### Phase 3 — Planification

- Une fois les doutes levés et le doc de décisions validé, Claude **lance un agent** pour produire un plan d'implémentation concret.
- **Contrainte stricte** : l'agent doit être appelé avec `model: "opus"`. Pas de Sonnet, pas de Haiku pour cette étape.
- L'agent reçoit en briefing : le document de décisions validé + les contraintes du projet (règle d'or, conventions backlog, spécificités Essentials ci-dessous).
- Le plan retourné est enregistré dans le même document (ou un doc lié, `plan-<slug>.md`) et indexé. Il précise notamment : maps RPG Maker à toucher, fichiers PBS concernés, scripts/plugins, sprites/graphismes requis, switches/variables, et l'ordre de réalisation.

### Phase 4 — Validation

- Claude analyse le plan **point par point** face aux décisions de la Phase 2.
- Vérifie : couverture complète des décisions, absence de dérive (l'agent n'invente rien hors décisions/canon), faisabilité dans Essentials, ordre de réalisation, dépendances.
- Liste explicitement les **écarts éventuels** doc ↔ plan et propose à l'utilisateur de soit (a) corriger le plan, soit (b) mettre à jour le doc de décisions si une nouvelle info émerge.
- Seulement après validation explicite de l'utilisateur, on ouvre les entrées correspondantes dans `./backlog.md` et l'implémentation peut commencer.

> ⚠️ **Aucun contenu de jeu n'est produit avant la fin validée de la Phase 4.** Les 4 phases sont l'application opérationnelle de la [règle d'or](#️-règle-dor-absolue-prime-sur-toutes-les-autres).

## Rôle de ce fichier

Ce `CLAUDE.md` sert d'**index documentaire (RAG)** pour le projet. Il référence tous les documents stockés dans `./documents/` afin que Claude retrouve rapidement la source pertinente (lore, game design, plans) avant de répondre ou d'agir.

## Convention obligatoire

1. **Tout document de référence** (lore, game design, specs, notes, plans, brainstorms) doit être placé dans `./documents/`.
2. **Chaque nouveau document ajouté ou modifié** doit être référencé dans la section [Index documentaire](#index-documentaire), sous la forme :
   - `- [Titre court](documents/<fichier>) — résumé en une ligne (tags: tag1, tag2)`
3. Avant de répondre à une question susceptible d'être couverte par un document (lore, mécanique, progression), **Claude lit l'index, identifie les documents pertinents via leur résumé/tags, puis lit les fichiers concernés** avant de formuler la réponse.
4. Si Claude crée ou reçoit un nouveau document, il l'enregistre dans `./documents/` **et** met à jour l'index dans le même tour.
5. Si un document devient obsolète, le retirer de l'index (ou le marquer `[obsolète]`) et déplacer le fichier dans `./documents/_archive/` plutôt que le supprimer.

## Format recommandé pour les documents

- Extension `.md` par défaut (autres acceptés : `.txt`, `.csv`, `.json`, images de référence).
- Nom de fichier en `kebab-case`, ex. `lore-legendaires-saisons.md`.
- Inclure en tête : titre, date (`YYYY-MM-DD`), auteur/source, et un résumé de 1-3 lignes.

## Index documentaire

<!-- Ajouter ici une entrée par document. Garder l'ordre par thème puis par date décroissante. -->

### Lore canon — Pokémon Cyclerion (source de vérité)

- [Lore — Légendaires des saisons](documents/lore-legendaires-saisons.md) — Aetherion (Dragon/Fée, gardien suprême), Chaorion (Dragon/Ténèbres, chaos), 4 gardiens (Sprinis/Summis/Autis/Wintis) avec types et antres, mécanique de régulation des saisons (tags: lore, canon, légendaires, saisons)
- [Lore — Histoire de la région (Valora)](documents/lore-histoire-region.md) — grande catastrophe il y a ~60 ans, sacrifice d'Aetherion, barrière des 4 gardiens, retrait d'Aetherion (tags: lore, canon, région, histoire)
- [Lore — Scénario principal](documents/lore-scenario-principal.md) — trame jouable : aventure classique, perturbations climatiques, plan d'Obscura, boucle capture forcée → catastrophe → rééquilibrage en antre (tags: lore, canon, scénario, gameplay)
- [Lore — Team Obscura](documents/lore-team-obscura.md) — mobile et idéologie du leader (réchauffement climatique imputé aux 5 légendaires, famille de vignerons ruinée), rôle dans le jeu (tags: lore, canon, obscura, antagoniste)
- [Lore — Twists familiaux & fondation d'Obscura](documents/lore-twists-familiaux.md) — 3 fondateurs il y a 50 ans, vraie cause de la catastrophe, repentir du grand-père du héros + professeur, dérive du grand-père du rival (tags: lore, canon, twists, famille, obscura)
- [Lore — Personnages](documents/lore-personnages.md) — héros, rival, professeur Hyacinth, homme mystérieux (grand-père du héros), leader d'Obscura (père du rival) (tags: lore, canon, personnages)
- [Lore — Post-game](documents/lore-post-game.md) — Chaorion attiré par le chaos, capturé par Obscura, combat final avec Aetherion, maîtrise des saisons + Charme Chroma (tags: lore, canon, post-game, chaorion)
- [Lore — Incohérences à trancher](documents/lore-incoherences-a-trancher.md) — registre des arbitrages de canon, **INC-1/2/3 tous tranchés le 2026-06-23** : catastrophe = 60 ans, Hyacinth = grand-père du rival + fondateur repenti, son fils a ravivé Obscura (tags: lore, incohérences, canon, arbitrages)

### Contenu & features

- [Feature — Mini-quête de Willowrise « L'eau fraîche perdue »](documents/feature-quete-willowrise-eau-fraiche.md) — 1ʳᵉ quête annexe ajoutée par script (map 022) : PNJ donneur + objet caché FRESHWATER + récompense 3 Potions + dessin d'un patch de hautes herbes. WQ-D-1..6. **Implémentée le 2026-06-23, à tester en jeu** (tags: contenu, quête, willowrise, map-022)
- [Feature — Contenu multi-zones (3 agents Opus)](documents/feature-contenu-multi-agents-2026-06-23.md) — 3 zones ajoutées en parallèle le 2026-06-23 : Willowrise PNJ+panneau (022), **1ʳᵉ perturbation climatique canon** Route 1 (002, flaque+homme mystérieux), avant-poste Obscura Bramblepath (084, grunt+objet+campement). WZ/RZ/BZ-D. **À tester en jeu** (tags: contenu, multi-agents, route-1, willowrise, bramblepath, obscura)

- [Proposition — Noms des villes de Valora](documents/proposition-noms-villes-valora.md) — suggestions de noms (style composés nature : Willowrise/Oakridge/Driftshore/Bramblepath) par marqueur de la carte + option thématique saisons ; Willowrise = marqueur bleu (11,10). **À choisir par l'auteur, rien d'appliqué** (tags: proposition, noms, villes, valora, lore)
- [Feature — Placement des maps custom sur la Town Map Valora](documents/feature-placement-town-map-valora.md) — `mapRegion.png` EST la carte Valora faite main (région encore nommée « Essen » à corriger). `MapPosition` proposés pour 022/083/084/085/086/033/106 (à corriger en jeu) + chantier de **re-placement global** (tous les coords stock désalignés ; matcher le graphe `map_connections.txt`). Grille : `documents/valora-town-map-grid-overlay.png` (tags: contenu, town-map, mapposition, valora, f-03, f-07)

- [Feature — Création des 6 légendaires (espèces PBS)](documents/feature-legendaires-creation.md) — prépare AETHERION/CHAORION/SPRINIS/SUMMIS/AUTIS/WINTIS dans pokemon.txt ; types canon fixés, stats/talents/moves proposés à valider ; aucun type ni move à créer (F-04). **Décision — rien implémenté** (tags: contenu, pbs, légendaires, espèces, audit-f04)
- [Feature — Personnages & dresseurs custom (support données)](documents/feature-personnages-dresseurs.md) — support PBS des personnages scénaristiques (héros, rival Orion, Pr Hyacinth, leader Obscura) pour F-12/F-13 : trainer types/équipes/metadata proposés, dépendances sprites (anti-crash F-01), questions ouvertes + plan. **Décision — rien implémenté** (tags: contenu, personnages, dresseurs, pbs, F-12, F-13)
- [Feature — Nettoyage des vestiges démo (F-21/F-22/F-23)](documents/feature-nettoyage-vestiges.md) — F-22 appliqué (SCHOOLBOY/SCHOOLGIRL retirés de trainer_types.txt, prouvés orphelins) ; plans prudents pour F-21 (faune des routes) et F-23 (purge Battle Frontier/Safari/Tiall/Rocket/leaders Kanto, lié au binaire) (tags: nettoyage, vestiges, pbs, audit)
- [Feature — Town Map Valora : finition et marqueurs](documents/feature-townmap-finition.md) — inventaire des marqueurs détectés par analyse pixel (15 confirmés + verts/marrons/blancs à confirmer), affectation PBS proposée, cases incertaines. Image annotée `documents/valora-townmap-markers-all.png` (tags: contenu, town-map, marqueurs, map-metadata)
- [Feature — Rosters Boss Obscura & Pr Hyacinth](documents/feature-rosters-obscura-hyacinth.md) — équipes prêtes-à-coller pour `LEADER_Obscura` (3 variantes mi-jeu/pré-ligue/final, thème contrôle météo + Ténèbres, as Hydreigon) et `PROFESSOR_Hyacinth` (combat optionnel) ; espèces/moves/items vérifiés. **Proposition, rien écrit** (tags: contenu, dresseurs, obscura, hyacinth, trainers, roster)
- [Feature — Faune des routes de début](documents/feature-faune-routes.md) — tables de rencontre 12 slots par biome pour Route 1→4 (002/083/084/085/106). **Appliqué dans encounters.txt** (densité 21, légendaires exclus, starters retirés) (tags: contenu, encounters, faune, équilibrage, biome)
- [Feature — Design des 8 arènes de Valora](documents/feature-8-arenes-valora.md) — design des 8 arènes (ville, type, leader, gimmick, équipe niv. 17→48), quatuor des saisons (F-14). **Données implémentées** (7 types `LEADER_*` + équipes + sprites placeholder) ; maps/events de salle bloqués (RMXP) (tags: contenu, arènes, gym, saisons, F-14)
- [Feature — Création de map : Oakridge Gym (arène 2)](documents/feature-map-oakridge-gym.md) — 1ᵉʳ map créé par script (pilote `rxmap`) : intérieur du gym de Sylas (Plante) + warps avec Oakridge City (033) ; clone d'un gym existant ré-affecté à `LEADER_Sylas`, badge 2 (tags: contenu, map, gym, oakridge, rxmap, pilote)
- [Feature — Plan d'events scénario (début d'aventure)](documents/feature-events-scenario.md) — beats du début découpés en events concrets + map existante cible (ou « bloqué : map RMXP ») ; **B4 implémenté** (PNJ rumeur Team Obscura, map 022 Willowrise) (tags: contenu, scénario, events, willowrise)

- [Feature — Pass qualité d'écriture des événements](documents/feature-polish-evenements-2026-06-23.md) — polissage conservateur de 100 dialogues custom (résidus de dev retirés, fautes/ponctuation/style Pokémon, bug Oran Berry, **cohérence canon 50→60 ans**), humour préservé. 11 maps, backups `.bak`. **À tester en jeu** (tags: contenu, qualité, dialogues, polish)

### Audits

- [Audit global du projet — 2026-06-23](documents/audit-global-2026-06-23.md) — audit 4 agents Opus 4.8 (PBS/données, lore vs implémentation, scripts/plugins, assets), 30 findings (1 Critique : crash 1ʳᵉ arène sprite `LEADER_Marina` ; 5 Hautes ; 9 Moyennes ; 9 Faibles ; 6 Info). Constat : jeu encore ~80 % démo Essentials, scénario implémenté ~10-20 %. Events/maps binaires non audités (tags: audit, multi-agents, pbs, scripts, assets, lore)

### Notes & meta

- [Avancements — chantiers en cours](Idées et avancements du jeu/Avancements.txt) — notes libres de tâches restantes par map (Test Town, Route 1...) (tags: avancements, todo, maps)
- [Idées — notes d'origine (migrées)](Idées et avancements du jeu/Idées.txt) — **[migré]** le 2026-06-23 vers les docs `documents/lore-*.md` ci-dessus, qui font désormais foi ; conservé pour historique (tags: lore, source-originale, migré)
- [README projet](README.md) — présentation publique, histoire, nouveautés, crédits, licence/redistribution, usage de l'IA (tags: présentation, licence, crédits)

<!-- Les futurs brainstorms, plans Phase 3 et features s'ajoutent ici. -->

## ⚙️ Spécificités techniques Pokémon Essentials (à connaître avant de toucher au jeu)

Le jeu vit dans `./Pokemon Essentials v21.1 2023-07-30/`. Points clés :

- **Maps & événements** (`Data/MapXXX.rxdata`) : **fichiers binaires RPG Maker** (objets Ruby Marshal). Ils ne s'éditent pas à la main, **mais Claude peut les lire ET les modifier par script** via `tools/rxcodec.py` (writer Marshal corrigé, round-trip **byte-identique validé sur les 107 maps**). Pour l'**ajout/édition d'events et d'objets** (Poké Ball, PNJ, warp…). Le **dessin des tuiles (géométrie)** ET la **création de maps neuves** sont désormais possibles par script via **`tools/rxmap.py`** (peinture de tuiles régulières + **copie de régions** + `create_map`/`register_map` qui génère le `MapNNN.rxdata` et l'entrée `MapInfos`). Protocole obligatoire : backup `.bak` automatique (`save_rxdata`), puis **test en jeu par l'auteur** (seul RGSS valide définitivement). Dépend de `pip install rubymarshal`.
- **PBS** (`PBS/*.txt`) : données du jeu en texte éditable (pokémon, moves, items, trainers, encounters, types, town_map, metadata...). Ce sont des **sources éditables**, mais elles doivent être **recompilées dans le jeu** (au lancement, en maintenant Ctrl, ou via l'éditeur) pour régénérer les `.rxdata` correspondants. Toujours documenter une modif PBS avant de l'appliquer.
- **Scripts / mécaniques** : via les **Plugins** (`Plugins/`) — actuellement *Delta Speed Up*, *Following Pokemon EX*, *v21.1 Hotfixes*. Ne pas modifier le cœur d'Essentials directement ; privilégier un plugin.
- **Sprites / graphismes** (`Graphics/`, dossier `Sprites/`) : assets PNG. Les sprites IA actuels sont **provisoires** (voir README) et destinés à être remplacés.
- **Lancement du jeu** : `Game.exe` (ou via RPG Maker XP). C'est **l'humain** qui lance et teste le jeu ; Claude ne lance pas l'exécutable.

> Procédure complète d'édition des maps (events, objets, quêtes, dessin de tuiles, protocole de sécurité) : **`tools/EDITING_PLAYBOOK.md`**.
>
> En résumé : Claude peut **lire et modifier** les PBS, plugins, sprites, **les events/objets des maps** (via `tools/rxcodec.py`), **dessiner les tuiles** ET **créer des maps neuves** (via `tools/rxmap.py` : peinture + copie de régions + `create_map`/`register_map`), toujours avec backup et vérification visuelle (`tools/rxrender.py`). Restent à la charge de l'humain : la **recompilation PBS** (lancer avec Ctrl) et les **tests in-game** (RGSS fait foi, surtout pour la passabilité et le rendu final des autotiles). Le **tilework artistique complexe** peut toujours être affiné dans RPG Maker XP si besoin.

## Git — interdiction d'exécution

- **Claude n'exécute JAMAIS** `git commit`, `git push`, ni aucune commande qui modifie l'historique distant ou crée un commit. L'humain s'en charge.
- Rôle de Claude côté Git : **proposer des messages de commit**, rien d'autre.
- Les messages de commit doivent être :
  - **en anglais**,
  - conformes à **Conventional Commits** : `feat:`, `fix:`, `chore:`, `docs:`, `refactor:`, `content:`, `balance:`, `assets:` (avec scope optionnel : `feat(route-1): ...`).
- Claude peut exécuter les commandes Git **en lecture seule** (`git status`, `git diff`, `git log`, `git show`...) pour analyser l'état et rédiger un bon message, mais pas plus.

## Backlog (`./backlog.md`)

- **Toute évolution** du jeu (zone, événement, mécanique, équilibrage, bug, idée) doit être tracée dans `./backlog.md`.
- Priorités autorisées (KISS) : `HOT`, `WARM`, `COLD`. **Aucune autre.**
- Statuts : `TODO`, `DOING`, `DONE`.
- **Règle absolue : Claude ne passe JAMAIS une entrée à `DONE` de sa propre initiative.** Seul l'utilisateur valide le passage en `DONE` (car le test in-game lui appartient). Claude peut créer/éditer/déplacer entre `TODO`/`DOING` mais s'arrête là.

## Notes

- Le dossier `./documents/` est la source de vérité **documentaire** (lore, game design, décisions, brainstorms, plans).
- Le canon du **lore** prime et vit désormais dans les docs `documents/lore-*.md` (migrés le 2026-06-23 depuis `Idées.txt`). Avant de répondre à toute question de scénario, Claude lit ces docs et **ne réinvente jamais** un point d'histoire. Les contradictions connues sont listées dans [incohérences à trancher](documents/lore-incoherences-a-trancher.md) et **ne doivent pas être résolues d'office par Claude**.
- L'index ci-dessus doit rester court (1 ligne par doc). Les détails restent dans les fichiers eux-mêmes.
- Langue de travail : **français** (le projet et son lore sont en français).
