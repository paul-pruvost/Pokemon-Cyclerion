# -*- coding: utf-8 -*-
"""rxmap — dessiner / composer des maps RPG Maker XP par script.

Complete rxcodec (events) et rxrender (apercu PNG). Deux usages :

1) PEINDRE des tuiles regulieres (id >= 384) ou vider des cellules (0).
2) COPIER des regions de tuiles depuis une map existante (`copy_region`) :
   les sous-ids d'AUTOTILES sont preserves tels quels -> rendu CORRECT en jeu,
   sans avoir a recalculer l'algorithme d'autotiles RMXP. C'est la methode
   recommandee pour composer une nouvelle zone a partir de morceaux eprouves.

Couches z : 0 = sol, 1 = decor bas, 2 = decor haut.
Ids tuiles : 0 = vide ; 48..383 = autotiles (48 ids par autotile, index = id//48 - 1) ;
             >= 384 = tuiles regulieres (id = 384 + col + row*8 ; tileset large de 8).

Securite : MapData.save() passe par rxcodec.save_rxdata (backup .bak + garde
round-trip). Toujours editer une COPIE scratch d'abord, rendre (rxrender) et
REGARDER le PNG, puis tester en jeu (RGSS fait foi).
"""
import os
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rxcodec import load_rxdata, save_rxdata, roundtrip_ok, faithful_writes  # noqa: E402
from rubymarshal.reader import loads  # noqa: E402


def clone(obj):
    """Copie independante d'un objet rubymarshal (evite RecursionError de deepcopy)."""
    return loads(faithful_writes(obj))


def _s(x):
    return x.decode("utf-8", "replace") if isinstance(x, bytes) else str(x)


class MapData:
    """Acces lecture/ecriture aux tuiles d'une map (Table @data)."""

    def __init__(self, path):
        self.path = path
        self.tree = load_rxdata(path)
        self.tbl = self.tree.attributes["@data"]
        pd = self.tbl._private_data
        self.dim, self.xs, self.ys, self.zs, self.cnt = struct.unpack("<5i", pd[:20])
        self.vals = list(struct.unpack("<%dh" % self.cnt, pd[20:20 + self.cnt * 2]))

    @property
    def tileset_id(self):
        return self.tree.attributes["@tileset_id"]

    def _i(self, x, y, z):
        return x + y * self.xs + z * self.xs * self.ys

    def inb(self, x, y, z=0):
        return 0 <= x < self.xs and 0 <= y < self.ys and 0 <= z < self.zs

    def get(self, x, y, z):
        return self.vals[self._i(x, y, z)]

    def set(self, x, y, z, v):
        if self.inb(x, y, z):
            self.vals[self._i(x, y, z)] = v

    def fill(self, z, x0, y0, x1, y1, v):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                self.set(x, y, z, v)

    def column(self, x, y):
        return [self.get(x, y, z) for z in range(self.zs)]

    def set_column(self, x, y, vals):
        for z, v in enumerate(vals):
            if v is not None:
                self.set(x, y, z, v)

    def flush(self):
        pd = self.tbl._private_data
        self.tbl._private_data = pd[:20] + struct.pack("<%dh" % self.cnt, *self.vals)

    def save(self, backup=True):
        self.flush()
        return save_rxdata(self.path, self.tree, backup=backup)


def copy_region(src_path, sx, sy, w, h, dst, dx, dy, layers=(0, 1, 2)):
    """Copie un rectangle WxH de tuiles depuis la map `src_path` vers `dst`
    (MapData) en (dx,dy). Toutes couches par defaut. Preserve les autotiles.
    Retourne le nombre de cellules ecrites."""
    src = MapData(src_path)
    n = 0
    for z in layers:
        if z >= src.zs or z >= dst.zs:
            continue
        for j in range(h):
            for i in range(w):
                if src.inb(sx + i, sy + j, z) and dst.inb(dx + i, dy + j, z):
                    dst.set(dx + i, dy + j, z, src.get(sx + i, sy + j, z))
                    n += 1
    return n


def autotile_names(game_dir, tileset_id):
    """Liste (index, base_id, nom) des autotiles d'un tileset.
    base_id = valeur a ecrire pour la tuile 'pleine' approx. (index+1)*48 + 0..47.
    Pour un remplissage fiable, prefere copier une zone existante de cet autotile."""
    tilesets = loads(open(os.path.join(game_dir, "Data", "Tilesets.rxdata"), "rb").read())
    ts = tilesets[tileset_id].attributes
    out = []
    for i, nm in enumerate(ts["@autotile_names"]):
        nm = _s(nm)
        if nm:
            out.append((i, (i + 1) * 48, nm))
    return out


def export_tileset_palette(game_dir, map_id, out_png, scale=2):
    """Rend le tileset de la map `map_id` avec l'id de chaque tuile reguliere
    ecrit dessus (pour savoir quel id peindre). Imprime aussi les autotiles."""
    from PIL import Image, ImageDraw, ImageFont
    m = load_rxdata(os.path.join(game_dir, "Data", "Map%03d.rxdata" % map_id))
    tsid = m.attributes["@tileset_id"]
    tilesets = loads(open(os.path.join(game_dir, "Data", "Tilesets.rxdata"), "rb").read())
    ts = tilesets[tsid].attributes
    name = _s(ts["@tileset_name"])
    img = Image.open(os.path.join(game_dir, "Graphics", "Tilesets", name + ".png")).convert("RGBA")
    TILE, COLS = 32, 8
    rows = img.height // TILE
    big = img.resize((img.width * scale, img.height * scale), Image.NEAREST)
    d = ImageDraw.Draw(big)
    try:
        font = ImageFont.truetype("arial.ttf", 11)
    except Exception:
        font = ImageFont.load_default()
    for r in range(rows):
        for c in range(COLS):
            tid = 384 + c + r * COLS
            x, y = c * TILE * scale, r * TILE * scale
            d.rectangle([x, y, x + TILE * scale - 1, y + TILE * scale - 1], outline=(255, 0, 0))
            s = str(tid)
            for ox in (-1, 0, 1):
                for oy in (-1, 0, 1):
                    d.text((x + 2 + ox, y + 2 + oy), s, fill=(0, 0, 0), font=font)
            d.text((x + 2, y + 2), s, fill=(255, 255, 0), font=font)
    big.convert("RGB").save(out_png)
    ats = autotile_names(game_dir, tsid)
    return {"tileset": name, "tileset_id": tsid, "cols": COLS, "rows": rows,
            "regular_id_base": 384, "autotiles": ats, "png": out_png}


def create_map(game_dir, new_id, width, height, tileset_id=1, name="New Map",
               template_map_id=83, encounter_step=30, bgm_name=None, register=True,
               parent_id=0):
    """Cree une map VIERGE `Data/Map{new_id}.rxdata` (clone structurel d'un template,
    @data remis a zero a la taille voulue, events vides) et l'enregistre dans
    `MapInfos.rxdata`. Retourne le chemin du fichier map cree.

    A utiliser sur le VRAI dossier jeu pour une map neuve, ou avec un game_dir/scratch
    pour tester. Verifie le round-trip du fichier produit."""
    if width < 1 or height < 1:
        raise ValueError("dimensions invalides")
    tpl_path = os.path.join(game_dir, "Data", "Map%03d.rxdata" % template_map_id)
    tree = clone(load_rxdata(tpl_path))
    a = tree.attributes
    a["@width"] = width
    a["@height"] = height
    a["@tileset_id"] = tileset_id
    a["@encounter_step"] = encounter_step
    a["@events"] = {}
    a["@encounter_list"] = []
    if bgm_name is not None:
        a["@bgm"].attributes["@name"] = bgm_name.encode() if isinstance(bgm_name, str) else bgm_name
    # @data : nouvelle Table vierge (3 couches), meme classe userdef que le template
    cnt = width * height * 3
    a["@data"]._private_data = struct.pack("<5i", 3, width, height, 3, cnt) + b"\x00\x00" * cnt
    out = os.path.join(game_dir, "Data", "Map%03d.rxdata" % new_id)
    if os.path.exists(out):
        raise FileExistsError(out)
    save_rxdata(out, tree, backup=False)
    if not roundtrip_ok(out):
        raise RuntimeError("la map creee ne round-trip pas : %s" % out)
    if register:
        register_map(game_dir, new_id, name, parent_id=parent_id)
    return out


def register_map(game_dir, new_id, name, parent_id=0, order=None):
    """Ajoute/maj l'entree `RPG::MapInfo` du map `new_id` dans `MapInfos.rxdata`
    (backup .bak). Clone une MapInfo existante pour garantir une structure valide."""
    mi_path = os.path.join(game_dir, "Data", "MapInfos.rxdata")
    mi = load_rxdata(mi_path)
    sample = mi[sorted(mi.keys())[0]]
    info = clone(sample)
    ia = info.attributes
    ia["@name"] = name.encode() if isinstance(name, str) else name
    ia["@parent_id"] = parent_id
    ia["@expanded"] = False
    ia["@scroll_x"] = 0
    ia["@scroll_y"] = 0
    ia["@order"] = (order if order is not None
                    else max(m.attributes["@order"] for m in mi.values()) + 1)
    mi[new_id] = info
    save_rxdata(mi_path, mi, backup=True)
    return new_id


def free_map_id(game_dir):
    """Renvoie le plus petit id de map libre (fichier absent ET non dans MapInfos)."""
    mi = load_rxdata(os.path.join(game_dir, "Data", "MapInfos.rxdata"))
    used = set(mi.keys())
    i = 1
    while True:
        if i not in used and not os.path.exists(
                os.path.join(game_dir, "Data", "Map%03d.rxdata" % i)):
            return i
        i += 1


if __name__ == "__main__":
    print("rxmap : MapData / copy_region / export_tileset_palette / create_map / register_map")
