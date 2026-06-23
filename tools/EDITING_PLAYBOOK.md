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

## 4. DESSIN DE TUILES (`@data`)

```python
data = tree.attributes["@data"]._private_data
dim, xs, ys, zs, cnt = struct.unpack("<5i", data[:20])
vals = list(struct.unpack("<%dh" % cnt, data[20:20+cnt*2]))
def idx(x,y,z): return x + y*xs + z*xs*ys          # 3 couches z=0(sol),1,2
# ... vals[idx(x,y,1)] = <tile_id> ...
tree.attributes["@data"]._private_data = data[:20] + struct.pack("<%dh"%cnt, *vals)
```

- **IDs de tuiles** : 0=vide ; 48..383 = autotiles (à ÉVITER, mal rendus par l'aperçu) ; **≥384 = tuiles régulières** (sûres, rendu fidèle).
- **Dessine en COPIANT des ids de décor existants** (sûr et cohérent). Pour trouver les bons ids : rends un *swatch* du tileset (croppe `Graphics/Tilesets/<nom>.png`, 8 tuiles/ligne, `idx=id-384`, `col=idx%8`, `row=idx//8`) et REGARDE-le.
- **Tileset « Outside » (routes/villages) — ids utiles** : `385` herbe (sol), `386-389` herbe à touffes, `390/391` **hautes herbes**, `820` **buisson rond**. (Vérifie selon le tileset de ta map via `@tileset_id` + `Data/Tilesets.rxdata`.)
- **Passabilité** : pose les décors sur **z=1 au-dessus de l'herbe** (cellule avec `z0=385, z1=0, z2=0`) pour rester praticable. Ne bloque jamais un chemin nécessaire. Ne mets pas un décor impassable là où le joueur/event doit passer.
- **Coordonnées d'events** : choisis des cellules d'herbe libres (`z0=385, z1=0, z2=0`) non occupées par un event existant (`{(e.@x,e.@y)}`).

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
