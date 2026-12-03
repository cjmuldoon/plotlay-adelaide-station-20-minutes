# Ground heights for the walk's box from Plotlay's own bare-earth terrain tiles (Mapterhorn's Australian tiles:
# Geoscience Australia 5 m LiDAR DEM, CC BY 4.0, where there is LiDAR), Terrarium-coded WebP, 512 px, zoom 14.
# Writes data/terrain-<name>.json: { width, height, gt (EPSG:3857), data (metres, null where none), z, source }, the grid
# core/raster.js terrainRaster makes in the app. Usage: py3 -I scripts/terrain.py . <name> s w n e
import io, json, math, sys, urllib.request
from PIL import Image
here, name, s, w, n, e = sys.argv[1], sys.argv[2], *map(float, sys.argv[3:7])
URL, TILE, Z, R = 'https://plotlay-terrain.cjmuldoon.workers.dev/{z}/{x}/{y}.webp', 512, 14, 6378137
def wpx(lat, lng):
    k = TILE * 2 ** Z; si = math.sin(math.radians(lat))
    return ((lng + 180) / 360 * k, (0.5 - math.log((1 + si) / (1 - si)) / (4 * math.pi)) * k)
x0, y0 = wpx(n, w); x1, y1 = wpx(s, e)
px0, py0 = math.floor(x0), math.floor(y0); W, H = math.ceil(x1) - px0, math.ceil(y1) - py0
data = [None] * (W * H); tiles = 0
for ty in range(py0 // TILE, (py0 + H - 1) // TILE + 1):
    for tx in range(px0 // TILE, (px0 + W - 1) // TILE + 1):
        req = urllib.request.Request(URL.format(z=Z, x=tx, y=ty), headers={'User-Agent': 'Plotlay showcase build', 'Origin': 'http://localhost:8090'})
        im = Image.open(io.BytesIO(urllib.request.urlopen(req, timeout=60).read())).convert('RGB'); tiles += 1
        pix = im.load()
        for y in range(TILE):
            gy = ty * TILE + y - py0
            if gy < 0 or gy >= H: continue
            for x in range(TILE):
                gx = tx * TILE + x - px0
                if gx < 0 or gx >= W: continue
                r, g, b = pix[x, y]; v = r * 256 + g + b / 256 - 32768
                data[gy * W + gx] = round(v, 2) if -500 < v < 9000 else None
cell = 2 * math.pi * R / (TILE * 2 ** Z)
gt = [px0 * cell - math.pi * R, cell, 0, math.pi * R - py0 * cell, 0, -cell]
json.dump({'width': W, 'height': H, 'gt': gt, 'data': data, 'z': Z, 'tiles': tiles, 'source': 'Plotlay terrain tiles (Mapterhorn, Geoscience Australia 5 m LiDAR DEM, CC BY 4.0)'}, open(f'{here}/data/terrain-{name}.json', 'w'))
print(name, W, H, tiles, 'tiles', 'min', min(v for v in data if v is not None), 'max', max(v for v in data if v is not None))
