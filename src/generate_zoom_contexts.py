import os, json
from PIL import Image
import figs_spec as fs

SHOTS_DIR = "/mnt/user-data/uploads/reaper-test/shots"
OUT_DIR = "/home/claude/zoomctx"
os.makedirs(OUT_DIR, exist_ok=True)

K_DESIRED = 2.6
MAX_LONG_EDGE = 1000

meta = {}
missing = []

for fid, (src, crop, boxes) in fs.S.items():
    path = os.path.join(SHOTS_DIR, f"{src}.png")
    if not os.path.exists(path):
        missing.append((fid, src))
        continue
    im = Image.open(path).convert("RGB")
    W, H = im.size
    cx, cy, cw, ch = crop
    k_eff = min(K_DESIRED, W / cw, H / ch)
    ctx_w = cw * k_eff
    ctx_h = ch * k_eff
    center_x = cx + cw / 2
    center_y = cy + ch / 2
    ctx_x = min(max(center_x - ctx_w / 2, 0), W - ctx_w)
    ctx_y = min(max(center_y - ctx_h / 2, 0), H - ctx_h)
    origin_x_pct = (center_x - ctx_x) / ctx_w * 100
    origin_y_pct = (center_y - ctx_y) / ctx_h * 100

    box = (int(ctx_x), int(ctx_y), int(ctx_x + ctx_w), int(ctx_y + ctx_h))
    ctx_im = im.crop(box)
    # resize so long edge <= MAX_LONG_EDGE
    w0, h0 = ctx_im.size
    scale_down = min(1.0, MAX_LONG_EDGE / max(w0, h0))
    if scale_down < 1.0:
        ctx_im = ctx_im.resize((max(1, int(w0 * scale_down)), max(1, int(h0 * scale_down))), Image.LANCZOS)
    out_path = os.path.join(OUT_DIR, f"{fid}.jpg")
    ctx_im.save(out_path, quality=75, optimize=True)

    meta[fid] = {
        "scale": round(k_eff, 3),
        "ox": round(origin_x_pct, 2),
        "oy": round(origin_y_pct, 2),
        "cw": cw,
        "ch": ch,
    }

with open("/home/claude/zoom_meta.py", "w", encoding="utf-8") as f:
    f.write("ZOOM = ")
    f.write(json.dumps(meta, indent=1, ensure_ascii=False))
    f.write("\n")

print("generated", len(meta), "context images; missing:", missing)
total = sum(os.path.getsize(os.path.join(OUT_DIR, f)) for f in os.listdir(OUT_DIR))
print("total zoomctx size:", round(total / 1e6, 2), "MB")
