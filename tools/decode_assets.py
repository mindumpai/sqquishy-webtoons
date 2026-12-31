#!/usr/bin/env python3
"""Decode base64 assets into dist/ for Cloudflare Pages build."""
import base64, os, shutil
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
dist = os.path.join(root, "dist")
if os.path.exists(dist):
    shutil.rmtree(dist)
os.makedirs(dist)
shutil.copy(os.path.join(root, "index.html"), os.path.join(dist, "index.html"))
count = 0
for dirpath, _, names in os.walk(os.path.join(root, "assets")):
    for name in names:
        if not name.endswith(".b64"):
            continue
        src = os.path.join(dirpath, name)
        rel = os.path.relpath(src, root)[:-4]
        out = os.path.join(dist, rel)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(src, "rb") as f, open(out, "wb") as o:
            o.write(base64.b64decode(f.read()))
        count += 1
print(f"decoded {count} assets into dist/")
