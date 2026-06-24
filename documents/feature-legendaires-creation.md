# Feature — Création des 6 légendaires (espèces PBS)

- **Date :** 2026-06-24
- **Source :** audit global (finding **F-04**) — les 6 légendaires du lore n'existent pas comme espèces dans `PBS/pokemon.txt`.
- **Statut :** Document de décision + plan. **Aucun PBS modifié.** En attente de validation auteur (Phase 4) avant ouverture des entrées backlog et implémentation.
- **Résumé :** Prépare la création des espèces AETHERION, CHAORION, SPRINIS, SUMMIS, AUTIS, WINTIS. Le **canon** (noms + types) est fixé ; tout le reste (stats, talents, mouvements, etc.) est **proposé** et doit être tranché par l'auteur.

> ⚖️ Rappel règle d'or : le lore pilote le contenu. Ci-dessous, la section **Canon** ne contient QUE des faits écrits dans `documents/lore-*.md`. Tout le reste est une **proposition** explicitement marquée comme telle (Phase 2/3), à valider.

---

## 1. Canon (faits déjà fixés par le lore)

Sources : [lore-legendaires-saisons.md](lore-legendaires-saisons.md), [lore-histoire-region.md](lore-histoire-region.md), [lore-scenario-principal.md](lore-scenario-principal.md), [lore-post-game.md](lore-post-game.md).

| Légendaire | Type (CANON) | Rôle (CANON) | Antre (CANON) |
|---|---|---|---|
| **AETHERION** | Dragon / Fée | Gardien **suprême** des 4 saisons ; régule les saisons ; s'est sacrifié il y a 60 ans et se repose ; capturable **uniquement en fin de post-game** | Son habitat protégé par la barrière des 4 gardiens |
| **CHAORION** | Dragon / Ténèbres | Légendaire du **chaos** ; apparaît en **post-game**, attiré par les dérèglements ; capturé par Obscura puis affrontable | — (apparaît via le chaos climatique) |
| **SPRINIS** | Plante / Fée | Gardien du **printemps** | Un jardin fleuri parcouru de rivières |
| **SUMMIS** | Feu / Dragon | Gardien de l'**été** | Un volcan |
| **AUTIS** | Eau / Spectre | Gardien de l'**automne** | Une forêt d'arbres sans feuilles, marécageuse |
| **WINTIS** | Glace / Psy | Gardien de l'**hiver** | Une cave glacée (façon Artikodin) |

Autres faits canon utiles à l'équilibrage / au design :

- **Hiérarchie** : Aetherion est **suprême** ; les 4 gardiens sont **ses subordonnés** de rang égal entre eux. Chaorion est son **pendant chaotique** (antagoniste de même rang « suprême »). → justifie 2 paliers de stats : suprêmes (Aetherion, Chaorion) > 4 gardiens.
- **Mécanique** : chaque gardien peut individuellement ouvrir une brèche ; les 4 **ensemble** peuvent contrôler Aetherion (lore-legendaires-saisons).
- **Progression** : les 4 gardiens sont capturés (de force par Obscura, puis recapturables par le joueur) **avant** Aetherion ; Aetherion + Chaorion sont la **récompense post-game** ultime (lore-post-game). → CatchRate très bas pour les suprêmes.
- **Item lié déjà présent** : `TEMPESTCHARM` (Tempest Charm) — key item « Left by Sprinis » (`PBS/items.txt`). Le **Charme Chroma** (récompense finale, lore-post-game) **n'existe pas encore** comme item.

**Types — vérification PBS :** tous les types nécessaires existent déjà dans `PBS/types.txt` (DRAGON, FAIRY, DARK, GRASS, FIRE, WATER, GHOST, ICE, PSYCHIC). **Aucun nouveau type à créer.**

---

## 2. Format PBS de référence (`pokemon.txt`)

Modèle relevé sur les légendaires stock (Rayquaza, Xerneas, Yveltal, Dialga…). Champs utilisés pour un légendaire :

```
[INTERNALNAME]
Name = Nom affiché
Types = TYPE1,TYPE2
BaseStats = PV,Atq,Déf,Vit,AtqSpé,DéfSpé        # ordre Essentials : HP,ATK,DEF,SPEED,SPATK,SPDEF
GenderRatio = Genderless                         # légendaires : Genderless
GrowthRate = Slow                                # légendaires : Slow
BaseExp = 340
EVs = HP,3                                        # ou ATTACK,2,SPECIAL_ATTACK,1 ...
CatchRate = 45                                    # 3 pour les plus rares
Happiness = 0
Abilities = TALENT                               # 1 ou 2 (séparés par virgule)
Moves = niveau,MOVE,niveau,MOVE,...              # liste plate niveau,move
TutorMoves = MOVE,MOVE,...                        # (optionnel — peut être omis au départ)
EggGroups = Undiscovered
HatchSteps = 30720
Height = 7.0                                      # mètres
Weight = 206.5                                    # kg
Color = Green                                     # Red/Blue/Green/Yellow/Purple/Brown/Pink/Gray/White/Black
Shape = Serpentine
Category = Sky High                               # = catégorie Pokédex (« Pokémon X »)
Pokedex = Texte de description.
Generation = 3
Flags = Legendary                                 # ou Mythical
```

**Ordre BaseStats = `HP, Attack, Defense, Speed, Sp.Atk, Sp.Def`** (spécificité Essentials, le PV-Atk-Déf-Vit-AtqSpé-DéfSpé, **la Vitesse est 4ᵉ**). À respecter impérativement.

`Generation` = génération Pokémon stock. **Proposition : utiliser `Generation = 9`** (ou autre valeur réservée aux fakemons) pour les distinguer ; **à trancher** (voir Questions ouvertes).

---

## 3. Proposition de game design par espèce (À VALIDER)

> Seuls les **types** sont canon. **Toutes les valeurs ci-dessous (stats, talents, mouvements, catch rate, taille/poids, Pokédex) sont des propositions** de l'auteur de ce doc et restent à arbitrer.

### Cibles de Base Stat Total (BST) — justification des paliers
- **Suprêmes (Aetherion, Chaorion)** : BST **720** (niveau Mega/box-legendary fort, type Arceus/primal). Reflète le statut « suprême » canon et le rôle de récompense post-game ultime.
- **4 gardiens** : BST **600** chacun, **identique** entre eux (rang égal canon), avec des **répartitions différenciées** selon le rôle/type de chaque saison (offensif spécial, tank, etc.). 600 = standard des légendaires « trio/box » jouables.

Format BaseStats ci-dessous = **HP, ATK, DEF, SPEED, SPATK, SPDEF**.

---

### AETHERION — Dragon / Fée (suprême, gardien des saisons)
- **Rôle visé :** mur offensif polyvalent, « gardien bienveillant ». BST 720, équilibré et légèrement tanky.
- **BaseStats (HP,ATK,DEF,SPE,SPA,SPD) :** `120,110,115,100,140,135` (=720)
- **Abilities (proposition) :** `MULTISCALE` (encaisse à PV pleins, colle au lore du protecteur). Talent caché possible : `FAIRYAURA`. — *custom non requis.*
- **Mouvements signature (existants) :** MOONBLAST (Fée), DRACOMETEOR / OUTRAGE (Dragon), CALMMIND, RECOVER/ROOST, DAZZLINGGLEAM. Move de niveau 1 emblématique : DRACOMETEOR ou DRAGONPULSE.
- **CatchRate :** `3` (le plus dur — capture post-game ultime).
- **GenderRatio :** Genderless. **GrowthRate :** Slow. **BaseExp :** 340. **EVs :** SPECIAL_ATTACK,3.
- **Height/Weight :** 7.5 m / 280.0 kg (silhouette de gardien suprême serpentin/draconique).
- **Color :** White (ou Blue). **Shape :** Serpentine. **Flags :** Legendary.
- **Catégorie :** « Saisons ». **Pokédex (FR) :** « Gardien suprême des quatre saisons. On dit qu'il veille sur Valora depuis son antre scellé, ne s'éveillant que lorsque l'équilibre du monde vacille. »

### CHAORION — Dragon / Ténèbres (suprême, chaos, post-game)
- **Rôle visé :** sweeper offensif brut, miroir maléfique d'Aetherion. BST 720, biaisé attaque/vitesse.
- **BaseStats :** `110,140,100,120,140,110` (=720)
- **Abilities (proposition) :** `DARKAURA` (boost Ténèbres, miroir du FairyAura d'Aetherion). Alt : `PRESSURE`. — *custom non requis.*
- **Mouvements signature (existants) :** DARKPULSE / FOULPLAY (Ténèbres), DRACOMETEOR / OUTRAGE (Dragon), NASTYPLOT, CRUNCH. Move niv. 1 : DARKPULSE.
- **CatchRate :** `3`.
- **GenderRatio :** Genderless. **GrowthRate :** Slow. **BaseExp :** 340. **EVs :** ATTACK,2,SPECIAL_ATTACK,1.
- **Height/Weight :** 8.0 m / 310.0 kg.
- **Color :** Black (ou Purple). **Shape :** Serpentine. **Flags :** Legendary.
- **Catégorie :** « Chaos ». **Pokédex (FR) :** « Le Pokémon du chaos. Attiré par les dérèglements climatiques, il rallonge ou raccourcit les saisons à son gré et sème la discorde sur son passage. »

---

### SPRINIS — Plante / Fée (printemps)
- **Rôle visé :** soutien / attaquant spécial « vie et renouveau ». BST 600.
- **BaseStats :** `90,75,95,110,135,95` (=600) — rapide, attaquant spécial.
- **Abilities (proposition) :** `GRASSYSURGE` (champ herbu = printemps fleuri) ou `FLOWERVEIL`. — *custom non requis.*
- **Mouvements signature (existants) :** MOONBLAST, GIGADRAIN, PETALDANCE / ENERGYBALL, SYNTHESIS, DAZZLINGGLEAM, AROMATHERAPY.
- **CatchRate :** `30` (gardien capturable mid/late-game).
- **GenderRatio :** Genderless. **GrowthRate :** Slow. **BaseExp :** 290. **EVs :** SPECIAL_ATTACK,3.
- **Height/Weight :** 1.6 m / 32.0 kg. **Color :** Pink (ou Green). **Shape :** Quadruped. **Flags :** Legendary.
- **Catégorie :** « Printemps ». **Pokédex (FR) :** « Gardien du printemps. Là où il pose la patte, les fleurs éclosent et les rivières reprennent vie. Il veille depuis un jardin fleuri traversé de ruisseaux. »

### SUMMIS — Feu / Dragon (été)
- **Rôle visé :** attaquant lourd « canicule ». BST 600.
- **BaseStats :** `95,130,90,95,130,60` (=600) — bi-offensif puissant, défenses moyennes.
- **Abilities (proposition) :** `DROUGHT` (soleil = été) ou `FLASHFIRE`. — *custom non requis.*
- **Mouvements signature (existants) :** ERUPTION / FLAMETHROWER / FIREBLAST (Feu), DRACOMETEOR / DRAGONPULSE (Dragon), SOLARBEAM (sous soleil), SUNNYDAY.
- **CatchRate :** `30`.
- **GenderRatio :** Genderless. **GrowthRate :** Slow. **BaseExp :** 290. **EVs :** ATTACK,2,SPECIAL_ATTACK,1.
- **Height/Weight :** 2.2 m / 180.0 kg. **Color :** Red. **Shape :** Quadruped (ou Winged). **Flags :** Legendary.
- **Catégorie :** « Été ». **Pokédex (FR) :** « Gardien de l'été. Son corps brûle d'une chaleur volcanique. Il sommeille au cœur d'un volcan et y régule les ardeurs de la saison chaude. »

### AUTIS — Eau / Spectre (automne)
- **Rôle visé :** mur spécial / attaquant « mélancolie automnale ». BST 600.
- **BaseStats :** `100,70,110,75,125,120` (=600) — tank spécial.
- **Abilities (proposition) :** `WATERABSORB` ou `CURSEDBODY`. — *custom non requis.*
- **Mouvements signature (existants) :** HYDROPUMP / SURF (Eau), SHADOWBALL (Spectre), HEXX/HEX, GIGADRAIN, RAINDANCE, NASTYPLOT.
- **CatchRate :** `30`.
- **GenderRatio :** Genderless. **GrowthRate :** Slow. **BaseExp :** 290. **EVs :** SPECIAL_DEFENSE,2,SPECIAL_ATTACK,1.
- **Height/Weight :** 2.0 m / 95.0 kg. **Color :** Brown (ou Purple). **Shape :** Quadruped. **Flags :** Legendary.
- **Catégorie :** « Automne ». **Pokédex (FR) :** « Gardien de l'automne. On l'aperçoit glissant entre les arbres dénudés des marécages. On dit que sa brume porte les âmes des feuilles tombées. »

### WINTIS — Glace / Psy (hiver)
- **Rôle visé :** attaquant spécial / contrôle « gel ». BST 600.
- **BaseStats :** `90,65,100,105,140,100` (=600) — attaquant spécial rapide.
- **Abilities (proposition) :** `SNOWWARNING` (chutes de neige = hiver) ou `ICEBODY`. — *custom non requis.*
- **Mouvements signature (existants) :** ICEBEAM / BLIZZARD / FREEZEDRY (Glace), PSYCHIC / PSYSHOCK (Psy), CALMMIND, AURORAVEIL, HAIL.
- **CatchRate :** `30`.
- **GenderRatio :** Genderless. **GrowthRate :** Slow. **BaseExp :** 290. **EVs :** SPECIAL_ATTACK,3.
- **Height/Weight :** 1.7 m / 50.0 kg. **Color :** White (ou Blue). **Shape :** Winged (façon Artikodin). **Flags :** Legendary.
- **Catégorie :** « Hiver ». **Pokédex (FR) :** « Gardien de l'hiver. Tapi dans une caverne de glace, il étend le givre sur Valora et apaise les tempêtes de neige avant qu'elles ne deviennent mortelles. »

---

## 4. Questions ouvertes / décisions à trancher par l'auteur

Rien ci-dessous n'est dans le lore : ce sont des choix de **game design** à valider.

1. **Niveau de puissance (BST).** Valider les paliers proposés : suprêmes **720**, gardiens **600**. (Alt possible : gardiens à 580, suprêmes à 700.)
2. **Répartition fine des stats** de chaque espèce (chiffres exacts ci-dessus). Les valider ou ajuster (notamment les rôles : attaquant spé / tank / mixte par saison).
3. **Talents (Abilities).** Tous les talents proposés sont **stock** (aucun custom requis). Valider chaque choix, ou demander des **talents custom** (→ déclencherait un doc + ajout dans le code Essentials, hors scope PBS pur).
4. **Mouvements signature.** Proposition : **réutiliser uniquement des moves existants** (vérifiés présents dans `moves.txt`). Question : l'auteur veut-il des **moves signature inédits** (ex. un move « Saison » par gardien) ? Si oui → doc séparé + ajout dans `moves.txt` (voir dépendances).
5. **Liste de niveaux d'apprentissage complète (`Moves =`).** Ce doc donne les moves emblématiques ; la **liste niveau-par-niveau complète** reste à rédiger à l'implémentation. À valider : densité (~12-16 moves par espèce comme les box legendaries).
6. **`Generation`.** Valeur à mettre dans le champ `Generation` (proposition : `9`, ou une valeur conventionnelle pour fakemons). À trancher.
7. **Numéro de Pokédex / ordre d'insertion.** Les insérer en **fin** de `pokemon.txt` ? Ou définir un ordre Pokédex Valora dédié ? (impacte le Pokédex régional, non couvert ici).
8. **Catégorie / Color / Shape / Height / Weight / Pokédex FR** : proposés ci-dessus, à valider (purement cosmétique mais visible en jeu).
9. **Formes / variantes.** Aucun lore ne mentionne de formes alternatives (pas de FormName). Confirmer : **une seule forme par espèce**.
10. **Items liés.** `TEMPESTCHARM` (Sprinis) existe déjà. Faut-il **3 charmes supplémentaires** (un par autre gardien) par symétrie, et le **Charme Chroma** (récompense finale, lore-post-game) ? → **hors scope de ce doc** (items, pas espèces), mais à noter au backlog.

---

## 5. Plan d'implémentation concret

> ⚠️ À exécuter **après** validation auteur (Phase 4). Édition **PBS uniquement** par l'humain ou par Claude après go ; **recompilation requise**.

### Dépendances
- **Types :** ✅ aucun nouveau type (tous présents dans `types.txt`).
- **Moves :** ✅ si on s'en tient aux moves existants (proposition par défaut). ❌ si l'auteur veut des moves signature inédits → étape préalable « ajouter N moves dans `PBS/moves.txt` » + recompilation.
- **Items :** `TEMPESTCHARM` déjà présent. Charmes des autres gardiens + Charme Chroma = **hors scope** (à traiter dans un doc items dédié).
- **Sprites :** chaque espèce a besoin de `Graphics/Pokemon/Front/`, `Back/`, `Icons/` (+ Shiny). Sprites IA provisoires acceptés (cf. README). **Sans sprite, l'espèce s'affiche en blanc/erreur** — à prévoir avant test en jeu.
- **Dépendance Python (si édition par script) :** non requis ici, `pokemon.txt` est du texte éditable directement.

### Ordre des étapes
1. **(si moves custom validés)** Ajouter les moves signature dans `PBS/moves.txt`.
2. Ajouter les **6 blocs d'espèces** en fin de `PBS/pokemon.txt` (format §2), valeurs validées en §3.
   - Bien respecter l'ordre **BaseStats = HP,ATK,DEF,SPEED,SPATK,SPDEF**.
   - Bien fermer chaque bloc par la ligne séparatrice `#-------------------------------`.
3. Déposer les **sprites** (au moins provisoires) dans `Graphics/Pokemon/...` pour chaque internal name.
4. **(optionnel)** Référencer les espèces dans `encounters.txt` (antres) et/ou `trainers.txt` (Obscura) — **hors scope F-04**, à traiter quand les antres/maps existeront.
5. **Recompiler les PBS** : lancer le jeu en maintenant **Ctrl** (ou via l'éditeur Essentials) pour régénérer les `.rxdata`. **C'est l'humain qui lance et teste.**
6. **Test en jeu** par l'auteur : invoquer chaque espèce (debug), vérifier types/stats/talents/sprite/Pokédex.

### Blocs `pokemon.txt` à ajouter (gabarit prêt, valeurs §3 — À VALIDER avant collage)

```
#-------------------------------
[AETHERION]
Name = Aetherion
Types = DRAGON,FAIRY
BaseStats = 120,110,115,100,140,135
GenderRatio = Genderless
GrowthRate = Slow
BaseExp = 340
EVs = SPECIAL_ATTACK,3
CatchRate = 3
Happiness = 0
Abilities = MULTISCALE
Moves = 1,DRACOMETEOR,1,MOONBLAST,1,CALMMIND,1,DRAGONPULSE
EggGroups = Undiscovered
HatchSteps = 30720
Height = 7.5
Weight = 280.0
Color = White
Shape = Serpentine
Category = Saisons
Pokedex = Gardien suprême des quatre saisons. On dit qu'il veille sur Valora depuis son antre scellé, ne s'éveillant que lorsque l'équilibre du monde vacille.
Generation = 9
Flags = Legendary
#-------------------------------
[CHAORION]
Name = Chaorion
Types = DRAGON,DARK
BaseStats = 110,140,100,120,140,110
GenderRatio = Genderless
GrowthRate = Slow
BaseExp = 340
EVs = ATTACK,2,SPECIAL_ATTACK,1
CatchRate = 3
Happiness = 0
Abilities = DARKAURA
Moves = 1,DARKPULSE,1,DRACOMETEOR,1,NASTYPLOT,1,CRUNCH
EggGroups = Undiscovered
HatchSteps = 30720
Height = 8.0
Weight = 310.0
Color = Black
Shape = Serpentine
Category = Chaos
Pokedex = Le Pokémon du chaos. Attiré par les dérèglements climatiques, il rallonge ou raccourcit les saisons à son gré et sème la discorde sur son passage.
Generation = 9
Flags = Legendary
#-------------------------------
[SPRINIS]
Name = Sprinis
Types = GRASS,FAIRY
BaseStats = 90,75,95,110,135,95
GenderRatio = Genderless
GrowthRate = Slow
BaseExp = 290
EVs = SPECIAL_ATTACK,3
CatchRate = 30
Happiness = 0
Abilities = GRASSYSURGE
Moves = 1,GIGADRAIN,1,MOONBLAST,1,AROMATHERAPY,1,DAZZLINGGLEAM
EggGroups = Undiscovered
HatchSteps = 30720
Height = 1.6
Weight = 32.0
Color = Pink
Shape = Quadruped
Category = Printemps
Pokedex = Gardien du printemps. Là où il pose la patte, les fleurs éclosent et les rivières reprennent vie. Il veille depuis un jardin fleuri traversé de ruisseaux.
Generation = 9
Flags = Legendary
#-------------------------------
[SUMMIS]
Name = Summis
Types = FIRE,DRAGON
BaseStats = 95,130,90,95,130,60
GenderRatio = Genderless
GrowthRate = Slow
BaseExp = 290
EVs = ATTACK,2,SPECIAL_ATTACK,1
CatchRate = 30
Happiness = 0
Abilities = DROUGHT
Moves = 1,ERUPTION,1,DRAGONPULSE,1,FLAMETHROWER,1,SUNNYDAY
EggGroups = Undiscovered
HatchSteps = 30720
Height = 2.2
Weight = 180.0
Color = Red
Shape = Quadruped
Category = Été
Pokedex = Gardien de l'été. Son corps brûle d'une chaleur volcanique. Il sommeille au cœur d'un volcan et y régule les ardeurs de la saison chaude.
Generation = 9
Flags = Legendary
#-------------------------------
[AUTIS]
Name = Autis
Types = WATER,GHOST
BaseStats = 100,70,110,75,125,120
GenderRatio = Genderless
GrowthRate = Slow
BaseExp = 290
EVs = SPECIAL_DEFENSE,2,SPECIAL_ATTACK,1
CatchRate = 30
Happiness = 0
Abilities = WATERABSORB
Moves = 1,HYDROPUMP,1,SHADOWBALL,1,NASTYPLOT,1,GIGADRAIN
EggGroups = Undiscovered
HatchSteps = 30720
Height = 2.0
Weight = 95.0
Color = Brown
Shape = Quadruped
Category = Automne
Pokedex = Gardien de l'automne. On l'aperçoit glissant entre les arbres dénudés des marécages. On dit que sa brume porte les âmes des feuilles tombées.
Generation = 9
Flags = Legendary
#-------------------------------
[WINTIS]
Name = Wintis
Types = ICE,PSYCHIC
BaseStats = 90,65,100,105,140,100
GenderRatio = Genderless
GrowthRate = Slow
BaseExp = 290
EVs = SPECIAL_ATTACK,3
CatchRate = 30
Happiness = 0
Abilities = SNOWWARNING
Moves = 1,ICEBEAM,1,PSYCHIC,1,CALMMIND,1,FREEZEDRY
EggGroups = Undiscovered
HatchSteps = 30720
Height = 1.7
Weight = 50.0
Color = White
Shape = Winged
Category = Hiver
Pokedex = Gardien de l'hiver. Tapi dans une caverne de glace, il étend le givre sur Valora et apaise les tempêtes de neige avant qu'elles ne deviennent mortelles.
Generation = 9
Flags = Legendary
```

> Les listes `Moves =` ci-dessus sont **minimales** (4 moves niv.1) pour amorcer ; à étoffer en liste niveau-par-niveau complète une fois la décision §4-5 prise.

---

## Liens
- Canon types/antres/mécanique : [lore-legendaires-saisons.md](lore-legendaires-saisons.md)
- Catastrophe & retrait d'Aetherion : [lore-histoire-region.md](lore-histoire-region.md)
- Progression de capture : [lore-scenario-principal.md](lore-scenario-principal.md)
- Chaorion & Charme Chroma : [lore-post-game.md](lore-post-game.md)
- Audit source (F-04) : [audit-global-2026-06-23.md](audit-global-2026-06-23.md)
