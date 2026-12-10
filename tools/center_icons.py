#!/usr/bin/env python3
"""Measures where each iOS 26 icon's drawing really sits on its tile (everything that differs
clearly from the empty tile, soft shadows and glows ignored) and writes the correction that puts
its centre exactly in the middle of the tile to ios26_nudge.json."""
import os, sys, json, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ios26, make_icons as m

S = 512
def measure(i, d=None, name=None):
    """Bounding box of the drawing's own shapes (every layer, after its centring transform)."""
    tf = i.offset()
    defs = "".join(x for x in i.defs if x.startswith("<linear"))
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}"><defs>{defs}</defs>'
           f'<g transform="translate({i.nudge[0]} {i.nudge[1]}) {tf}">{"".join(i.layout)}</g></svg>')
    box = ios26.bbox(svg)
    if not box:
        return None
    x0, y0, x1, y1 = box
    return (x0 + x1) / 2 - S / 2, (y0 + y1) / 2 - S / 2, box

KEEP = {"megaphone"}   # X: the glass X itself is centred, the card behind may sit off to one side

if __name__ == "__main__":
    out = {}
    report = []
    with tempfile.TemporaryDirectory() as d:
        for name in m.G:
            if name in KEEP:
                continue
            r = measure(ios26.icon(name, nudge=False))
            if not r:
                continue
            dx, dy, box = r
            out[name] = [round(-dx), round(-dy)]
            report.append((abs(dx) + abs(dy), name, round(dx), round(dy)))
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ios26_nudge.json"), "w"), indent=0, sort_keys=True)
    bad = [(n, dx, dy) for _, n, dx, dy in sorted(report, reverse=True) if abs(dx) > 2 or abs(dy) > 2]
    print(f"{len(report)} icons measured, {len(bad)} more than 2 px (of 512) off centre:")
    for n, dx, dy in bad:
        print(f"  {n:14s} x={dx:+d} y={dy:+d}")
