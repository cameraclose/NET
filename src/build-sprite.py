import base64, io, json, re
from PIL import Image

im = Image.open("assets/goccia-originale.png").convert("RGBA")
a = im.getchannel("A"); px = a.load(); W, H = im.size
TB0, TB1 = 0, 150

cols = [x for x in range(W) if any(px[x, y] for y in range(TB0, TB1))]
runs = []; start = prev = None
for x in cols:
    if prev is None or x != prev + 1:
        if start is not None: runs.append((start, prev))
        start = x
    prev = x
if start is not None: runs.append((start, prev))

boxes = []
for (x0, x1) in runs:
    ys = [y for y in range(TB0, TB1) if any(px[x, y] for x in range(x0, x1 + 1))]
    boxes.append((x0, ys[0], x1 + 1, ys[-1] + 1))
print("box dei trattini:", boxes)

def enc(img, q=96):
    buf = io.BytesIO()
    img.convert("RGBA").quantize(colors=q, method=Image.FASTOCTREE).save(buf, format="PNG", optimize=True)
    return buf.getvalue()

out = {}

# --- il corpo: posizione naturale, bulbo in basso e punta in alto ---
# una goccia che cade non puo' avere la punta in basso: il bulbo guida,
# la punta e' la coda, e i trattini restano sopra.
DROP = im.crop((182, 215, 618, 908))
TH = 430
TW = int(round(TH * DROP.size[0] / DROP.size[1]))
DROP = DROP.resize((TW, TH), Image.LANCZOS)
d = enc(DROP); open("assets/goccia.png", "wb").write(d)
out["goccia"] = "data:image/png;base64," + base64.b64encode(d).decode()
print("goccia", DROP.size, len(d), "-> bulbo in basso, punta in alto")

# --- i trattini di scia ---
for i, (x0, y0, x1, y1) in enumerate(boxes):
    dash = im.crop((x0, y0, x1, y1))
    hh = 150
    ww = max(2, int(round(hh * dash.size[0] / dash.size[1])))
    dash = dash.resize((ww, hh), Image.LANCZOS)
    dd = enc(dash, 64); open("assets/scia%d.png" % (i + 1), "wb").write(dd)
    out["scia%d" % (i + 1)] = "data:image/png;base64," + base64.b64encode(dd).decode()
    print("scia%d" % (i + 1), dash.size, len(dd))

json.dump(out, open("assets/sprite.json", "w"))

# --- l'HTML riceve i nuovi data URI ---
html = open("NET.html", encoding="utf-8").read()
old = re.findall(r'src="data:image/png;base64,[^"]+"', html)
assert len(old) == 4, old
for o, key in zip(old, ["goccia", "scia1", "scia2", "scia3"]):
    html = html.replace(o, 'src="' + out[key] + '"')
open("NET.html", "w", encoding="utf-8").write(html)
print("html aggiornato")
