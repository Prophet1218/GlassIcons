#!/usr/bin/env python3
"""Builds appfilter.xml, drawable.xml and hints.txt from tools/mapping.txt, tools/hints.txt and the icons."""
import os, glob
from xml.sax.saxutils import quoteattr

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
res = os.path.join(root, "app/src/main/res")
assets = os.path.join(root, "app/src/main/assets")
SPECIAL = ("iconback", "iconupon")
icons = sorted(os.path.basename(p)[:-4] for p in glob.glob(f"{res}/drawable-nodpi/*.png")
               if os.path.basename(p)[:-4] not in SPECIAL)

def lines(name):
    for n, line in enumerate(open(os.path.join(root, "tools", name), encoding="utf-8"), 1):
        line = line.split("#", 1)[0].strip()
        if line:
            yield n, line

items, seen = [], set()
for n, line in lines("mapping.txt"):
    name, comp = line.split()
    if name not in icons:
        raise SystemExit(f"mapping.txt:{n}: no icon called '{name}'")
    if comp in seen:
        continue
    seen.add(comp)
    items.append(f'    <item component={quoteattr("ComponentInfo{" + comp + "}")} drawable="{name}" />')

hints = []
for n, line in lines("hints.txt"):
    name, label = (s.strip() for s in line.split("|", 1))
    if name not in icons:
        raise SystemExit(f"hints.txt:{n}: no icon called '{name}'")
    hints.append(f"{name}|{label}")

head = ('    <!-- Apps without their own icon: original icon, shrunk onto a glass tile -->\n'
        '    <iconback img1="iconback" />\n    <iconupon img1="iconupon" />\n    <scale factor="0.62" />\n')
appfilter = '<?xml version="1.0" encoding="utf-8"?>\n<resources>\n' + head + "\n".join(items) + "\n</resources>\n"
drawable = ('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <version>1</version>\n    <category title="All" />\n'
            + "\n".join(f'    <item drawable="{i}" />' for i in icons) + "\n</resources>\n")
os.makedirs(assets, exist_ok=True)
for d in (f"{res}/xml", assets):
    open(f"{d}/appfilter.xml", "w", encoding="utf-8").write(appfilter)
    open(f"{d}/drawable.xml", "w", encoding="utf-8").write(drawable)
open(f"{assets}/hints.txt", "w", encoding="utf-8").write("\n".join(hints) + "\n")
print(f"{len(items)} mappings, {len(hints)} hints, {len(icons)} icons")
