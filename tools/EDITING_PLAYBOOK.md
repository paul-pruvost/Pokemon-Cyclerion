# Playbook — éditer les maps de Pokémon Cyclerion par script

Ce guide rend l'édition des `.rxdata` (maps RPG Maker XP) fiable et sûre. **Lis-le en entier avant d'éditer.**

## 0. Environnement

- Python 3.11 + lib `rubymarshal` déjà installés. Lance via `python`.
- Outils du projet (ajoute-les au `sys.path`) :
  - `tools/rxcodec.py` : `load_rxdata(path)`, `save_rxdata(path, tree, backup=True)`, `roundtrip_ok(path)`, `faithful_writes(tree)`.
  - `tools/rxrender.py` : `render_map(game_dir, map_id, out_png, grid=False, map_path=None)` → PNG.
- Dossier jeu : `Pokemon Essentials v21.1 2023-07-30` (espaces !). Maps : `<jeu>/Data/MapNNN.rxdata`.
- Fichiers temporaires : utilise le dossier scratchpad fourni, avec un **préfixe unique** (ex. `m084_...`) pour éviter les collisions entre agents.

```python
import sys, copy, struct
sys.path.insert(0, r"C:/Users/p_pruvost/Documents/Perso/Projets/Pokemon-Cyclerion/tools")
from rxcodec import load_rxdata, save_rxdata, roundtrip_ok
from rubymarshal.classes import RubyObject
GAME = r"C:/Users/p_pruvost/Documents/Perso/Projets/Pokemon-Cyclerion/Pokemon Essentials v21.1 2023-07-30"
```

## 1. PROTOCOLE DE SÉCURITÉ (obligatoire, dans cet ordre)

1. `assert roundtrip_ok(path)` **avant** toute édition (sinon stop : le writer ne maîtrise pas ce fichier).
2. `tree = load_rxdata(path)` ; édite l'arbre.
3. `save_rxdata(path, tree, backup=True)` → crée `path + ".bak"` automatiquement + refait la garde round-trip.
4. **Après écriture** : recharge, `assert roundtrip_ok(path)`, puis **rends la map (`render_map`) et REGARDE le PNG** (outil Read sur l'image) pour vérifier visuellement. Zoom en croppant la zone éditée.
5. Une seule map par agent. Ne touche jamais une map qu'un autre agent édite.

## 2. Structure d'une map (`tree.attributes`)

- `@width`, `@height`, `@tileset_id`, `@events` (dict {id:Event}), `@data` (UserDef `Table`, les tuiles).
- `RPG::Event`.attributes : `@id`, `@name` (bytes), `@x`, `@y`, `@pages` (list).
- `RPG::Event::Page`.attributes : `@list` (commandes), `@graphic`, `@condition`, `@trigger` (0=action,1=joueur touche,2=event touche,3=autorun,4=parallèle), `@move_type`, `@move_route`, flags.
- `RPG::EventCommand`.attributes : `@code` (int), `@indent` (int), `@parameters` (list). La liste finit toujours par `@code=0`.
- `RPG::Event::Page::Graphic` : `@character_name` (bytes, ex `b"NPC 05"` ; `b""`=invisible), `@tile_id`, `@direction`, `@pattern`, `@opacity`...
- `Condition` : `@self_switch_valid` (bool), `@self_switch_ch` (bytes `b"A"`), `@switch1_valid`, etc.

## 3. RÈGLE D'OR DES EVENTS : cloner, ne pas construire de zéro

Pour garantir des objets valides, **clone un event existant** et ne change que les valeurs feuilles (coords, textes, codes).

> ⚠️ **Ne pas utiliser `copy.deepcopy`** : il lève une `RecursionError` sur les events complexes (objets rubymarshal très imbriqués). Clone par sérialisation, robuste :
> ```python
> from rxcodec import faithful_writes
> from rubymarshal.reader import loads
> def clone(obj): return loads(faithful_writes(obj))   # copie independante, sans deepcopy
> ```

Construis seulement des `RPG::EventCommand` à la main :

```python
def mkcmd(code, params, indent=0):
    return RubyObject("RPG::EventCommand", {"@code": code, "@indent": indent, "@parameters": params})
```

- **Textes = `bytes` ASCII**, en **ANGLAIS** (le jeu est en anglais). Ex. `b"Hello!"`. Accents à éviter.
- ⚠️ **Deux types de texte coexistent** : certains params 101/401 sont des `bytes` (RMXP), d'autres des **`RubyString`** (UTF-8). `isinstance(x, str)` est **faux** pour `RubyString` — pour lire/éditer du dialogue existant, traite `bytes` **et** `RubyString` (`from rubymarshal.classes import RubyString` ; reconstruis via `RubyString(texte, dict(p.attributes))`).
- Nouvel id d'event : `max(evs.keys())+1`. Ajoute via `evs[newid] = ev` après avoir mis `ev.attributes["@id"]=newid`.

### Patterns de commandes
- **Dialogue PNJ** : `mkcmd(101, [b"Line of text."])` (une commande par boîte de message).
- **Choix** : `102` puis `402`/`403` (clone un exemple si besoin).
- **Script Ruby** : 1ʳᵉ ligne `mkcmd(355,[b"line1"])`, lignes suivantes `mkcmd(655,[b"line2"])`. Tout le bloc est `eval` ensemble.
- **Self-switch** : `mkcmd(123,[b"A", 0])` (0=ON, 1=OFF).
- **Son objet** : `mkcmd(249,[audiofile])` (clone l'AudioFile d'une item ball existante).

### Page multi-états (quête) sans switch global
Utilise **self-switch + possession d'objet** (zéro collision) :
- Page 0 (sans condition) = état initial. Page 1 (`@self_switch_valid=True`, `@self_switch_ch=b"A"`) = après complétion.
- Dans un script : `pbSetSelfSwitch(@event_id,"A",true)` ferme l'étape.

### API Essentials utiles (dans les scripts code 355/655)
- `pbMessage(_INTL("text"))`, `pbConfirmMessage(...)`.
- Objets : `$bag.add(:POTION,3)`, `$bag.has?(:FRESHWATER)`, `$bag.remove(:FRESHWATER)`.
- Self-switch : `pbSetSelfSwitch(@event_id,"A",true)`.
- Item ball clé en main : `pbItemBall(:POTION)` (gère message + retrait + self-switch).

### Templates existants à cloner (map 022 Willowrise)
- **Item ball** : events 11/12 (`249` son + `355` `$bag.add(:SYM,1)` + `101` message + `123` self-switch A ; page 2 invisible). Graphic `b"Object ball"`.
- **PNJ simple** : events 5/9/10 (`101` lignes ; graphic `b"NPC 05/07/29"`).
- **Dresseur** : cherche un event de dresseur existant dans une map de route (`@list` commençant par un commentaire `108`/`408` `Trainer(...)`) et clone-le ; change le type (`TEAMOBSCURA_M/F`) et le nom/dialogue. Les types de dresseurs Obscura sont déjà dans `PBS/trainer_types.txt`.

## 4. DESSIN DE TUILES (`tools/rxmap.py`)

Plus besoin de manipuler `struct` à la main : utilise **`rxmap`** (testé, round-trip sûr).

```python
sys.path.insert(0, r"C:/Users/p_pruvost/Documents/Perso/Projets/Pokemon-Cyclerion/tools")
from rxmap import MapData, copy_region, export_tileset_palette
md = MapData(path)                  # path = COPIE scratch d'abord !
md.set(x, y, z, tile_id)            # z : 0 sol, 1 décor bas, 2 décor haut
md.fill(z, x0,y0, x1,y1, tile_id)
md.column(x,y) ; md.set_column(x,y,[id0,id1,id2])
md.save(backup=True)                # garde round-trip + .bak (via rxcodec)
```

### Deux familles de tuiles — méthode selon le cas
- **Tuiles régulières (id ≥ 384)** : `id = 384 + col + row*8` (tileset large de 8). Elles se
  rendent **EXACTEMENT** dans l'aperçu `rxrender` → **peins-les directement**. Sur une route/ville
  outdoor, l'herbe, les arbres, les chemins et les bâtiments en sont. Pour trouver les ids :
  ```python
  export_tileset_palette(GAME, map_id, r"<scratch>/pal.png")  # PNG du tileset avec les ids écrits
  ```
  puis **REGARDE le PNG** (croppe la zone utile — le tileset « Outside » est très grand, ~500 lignes).
- **Autotiles (id 48..383)** : bords qui s'auto-raccordent (mer, rivage, sable, fleurs, fontaine…).
  L'algorithme RMXP des 48 variantes **n'est pas réimplémenté** et l'aperçu les **approxime**. Donc
  **ne les peins pas à la main** → **COPIE une région existante** qui contient déjà cet autotile
  (les sous-ids corrects sont préservés, rendu en jeu exact). `export_tileset_palette` liste les
  autotiles du tileset (index + nom).

### Composer par COPIE de région (méthode reine pour une nouvelle zone)
```python
copy_region(src_map_path, sx,sy, w,h, md, dx,dy)   # toutes couches (0,1,2) par défaut
```
Récupère un morceau **déjà dessiné et éprouvé** (champ d'herbe avec bordures, plage, mare, massif
d'arbres, maison…) depuis **n'importe quelle map existante** et colle-le. Pour repérer les coords
sources : rends la map source avec `render_map(..., grid=True)` (grille tous les 5 tiles) et REGARDE.

### Passabilité & couches
- z=0 = sol praticable (herbe régulière) ; z=1/2 = décor. **Ne bloque jamais un chemin** nécessaire.
- **Coordonnées d'events** : cellules de sol libres (décor z1/z2 = 0) non occupées par un event.

> ⚠️ Créer une **map vierge entièrement neuve** (nouveau `MapNNN.rxdata` + entrée `MapInfos.rxdata`
> + connexions) reste plus sûr dans **RPG Maker XP**. `rxmap` sert à **dessiner/composer** dans une
> map existante (ou une copie scratch). Le rendu **en jeu (RGSS) fait foi**.

## 4bis. CRÉER UNE MAP NEUVE (`rxmap.create_map`)

```python
from rxmap import create_map, free_map_id, MapData, copy_region
nid = free_map_id(GAME)                       # 1er id de map libre
create_map(GAME, nid, width=20, height=15, tileset_id=1,
           name="Oakridge City", template_map_id=83, bgm_name="Route 2")
# -> cree Data/Map{nid}.rxdata (Table vierge 3 couches) + entree MapInfos.rxdata (backup)
md = MapData(os.path.join(GAME,"Data","Map%03d.rxdata"%nid))
md.fill(0,0,0, md.xs-1, md.ys-1, 385)         # fond herbe
copy_region(os.path.join(GAME,"Data","Map083.rxdata"), 8,4, 20,15, md, 0,0)  # composer le decor
md.save(backup=False)                         # nouveau fichier : pas de .bak utile
```

- `create_map` clone la structure d'un template (`template_map_id`), met `@data` a zero a la taille
  voulue, vide `@events`, enregistre la `MapInfo` (round-trip verifie automatiquement).
- **`tileset_id`** : 1 = « Outside » (routes/villes). Autres via `Data/Tilesets.rxdata`.
- Taille mini conseillee **20×15**. Choisis un `template_map_id` au tileset proche de ta cible.
- **Ensuite** : dessine (section 4), pose les events (section 3), relie la map au monde via
  `PBS/map_connections.txt` (bords) et/ou des warps (events code 201), et renseigne
  `PBS/map_metadata.txt` (`Name`/`Outdoor`/`MapPosition`/`BattleBack`…). **Test en jeu obligatoire.**

## 5. Rendu & vérification visuelle

```python
from rxrender import render_map
render_map(".", MAP_ID, r"<scratch>/mNNN_preview.png", grid=True, map_path=path)  # cwd = dossier jeu
# puis croppe/zoome la zone et REGARDE le PNG (outil Read)
```
- L'aperçu **ne montre pas** les sprites d'events (PNJ/objets) ni les bords d'autotiles. Il sert à vérifier le **dessin de tuiles** et le layout. Le rendu en jeu (RGSS) fait foi.

## 6. Rapport final attendu

- Map éditée, events ajoutés (ids, noms, coords), dessin (cellules, ids).
- Confirmation : `roundtrip_ok` True après écriture, `.bak` créé, aperçu regardé.
- **Étapes de test en jeu** pour l'auteur (où aller, quoi vérifier).
- Tout point incertain (API, passabilité) explicitement signalé.
