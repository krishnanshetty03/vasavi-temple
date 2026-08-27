#!/usr/bin/env python3
import base64, re, pathlib

root = pathlib.Path(".")
src = (root / "index.html").read_text()

def datauri(rel):
    p = root / rel
    b = base64.b64encode(p.read_bytes()).decode()
    return f"data:image/webp;base64,{b}"

assets = ["assets/hero.webp", "assets/g_deity.webp", "assets/g_halo.webp",
          "assets/g_lamp.webp", "assets/g_sunrise.webp", "assets/g_water.webp"]
for i in range(1, 9):
    assets.append(f"assets/story-en-{i}.webp")
    assets.append(f"assets/story-te-{i}.webp")

for a in assets:
    src = src.replace(a, datauri(a))

src = src.replace("<!DOCTYPE html>\n", "")
src = re.sub(r'<html[^>]*>\n', "", src)
src = src.replace("<head>\n", "")
src = src.replace("</head>\n", "")
src = re.sub(r'<body>\n', "", src)
src = src.replace("</body>\n", "")
src = src.replace("</html>\n", "")
src = re.sub(r'<link rel="preconnect"[^>]*>\n', "", src)

out = root / "kadapa-dussehra-2026.artifact.html"
out.write_text(src)
mb = len(src.encode()) / 1024 / 1024
print(f"wrote {out}  {mb:.2f} MB")
