# -*- coding: utf-8 -*-
"""Rendu d'une map RPG Maker XP -> PNG (pour voir ce qu'on edite).

v1 : tiles reguliers exacts ; autotiles approximes par leur tuile 'pleine'
(grid (1,1) du template, soit pixel (32,32)). Suffisant pour visualiser le
layout ; les bords d'autotiles (rivages, chemins) ne sont pas calcules.
"""
import os, struct
from PIL import Image
from rubymarshal.reader import loads

TILE = 32

def _bytes(x):
    if isinstance(x, bytes): return x.decode("utf-8", "replace")
    return str(x)

def read_table(userdef):
    pd = userdef._private_data
    dim, xs, ys, zs, cnt = struct.unpack("<5i", pd[:20])
    vals = struct.unpack("<%dh" % cnt, pd[20:20+cnt*2])
    return xs, ys, zs, vals

def get(vals, xs, ys, x, y, z):
    return vals[x + y*xs + z*xs*ys]

def render_map(game_dir, map_id, out_png, grid=False, map_path=None):
    mp = map_path or os.path.join(game_dir,"Data","Map%03d.rxdata"%map_id)
    m = loads(open(mp,"rb").read()).attributes
    xs, ys, zs, vals = read_table(m['@data'])
    tilesets = loads(open(os.path.join(game_dir,"Data","Tilesets.rxdata"),"rb").read())
    ts = tilesets[m['@tileset_id']].attributes
    tsname = _bytes(ts['@tileset_name'])
    tileset_img = Image.open(os.path.join(game_dir,"Graphics","Tilesets",tsname+".png")).convert("RGBA")
    autotiles = []
    for nm in ts['@autotile_names']:
        nm = _bytes(nm)
        if nm:
            p = os.path.join(game_dir,"Graphics","Autotiles",nm+".png")
            autotiles.append(Image.open(p).convert("RGBA") if os.path.exists(p) else None)
        else:
            autotiles.append(None)

    canvas = Image.new("RGBA",(xs*TILE, ys*TILE),(0,0,0,255))
    for z in range(zs):
        for y in range(ys):
            for x in range(xs):
                tid = get(vals,xs,ys,x,y,z)
                if tid == 0: continue
                if tid < 384:
                    ai = tid//48 - 1
                    if 0 <= ai < len(autotiles) and autotiles[ai] is not None:
                        at = autotiles[ai]
                        # tuile pleine approximee : grid (1,1) = pixel (32,32)
                        sx, sy = 32, 32
                        if sx+TILE<=at.width and sy+TILE<=at.height:
                            tile = at.crop((sx,sy,sx+TILE,sy+TILE))
                            canvas.alpha_composite(tile,(x*TILE,y*TILE))
                else:
                    idx = tid-384
                    col, row = idx%8, idx//8
                    sx, sy = col*TILE, row*TILE
                    if sx+TILE<=tileset_img.width and sy+TILE<=tileset_img.height:
                        tile = tileset_img.crop((sx,sy,sx+TILE,sy+TILE))
                        canvas.alpha_composite(tile,(x*TILE,y*TILE))
    if grid:
        from PIL import ImageDraw
        d = ImageDraw.Draw(canvas)
        for x in range(0,xs*TILE,TILE*5): d.line([(x,0),(x,ys*TILE)],fill=(255,0,0,90))
        for y in range(0,ys*TILE,TILE*5): d.line([(0,y),(xs*TILE,y)],fill=(255,0,0,90))
    canvas.convert("RGB").save(out_png)
    return xs, ys, out_png
