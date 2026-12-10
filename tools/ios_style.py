"""iOS Liquid Glass style: coloured squircle tile with a frosted glass symbol and bright rim."""
import sys, subprocess
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import make_icons as m
from colors import C
S = 512

def lum(h):
    r, g, b = (int(h[i:i+2], 16) / 255 for i in (1, 3, 5))
    return .2126 * r + .7152 * g + .0722 * b

def ios(name, style="glass", glyph_src=None):
    glyph = m.dedupe(m.G[name] if glyph_src is None else glyph_src)
    col = C.get(name, "#8E8E93")
    light = lum(col) > .72
    top, bot = m.shade(col, .28), m.shade(col, -.18)
    if light:                       # very light app colour: light tile, dark symbol
        top, bot = "#FFFFFF", "#E3E6EC"
    outer = m.squircle(S, 0)
    sym_dark = "#1C1C1E"
    if style == "classic":
        sym = (f'<g filter="url(#sh)"><rect width="{S}" height="{S}" fill="{sym_dark if light else "#fff"}" mask="url(#m)"/></g>')
        extra = ""
    else:  # iOS 26 liquid glass: frosted glass symbol with a bright rim
        base = sym_dark if light else "#fff"
        sym = (f'<g filter="url(#sh)"><rect width="{S}" height="{S}" fill="url(#gfill)" mask="url(#m)"/></g>'
               f'<g filter="url(#rimf)"><rect width="{S}" height="{S}" fill="#fff" mask="url(#m)"/></g>')
        extra = (f'<radialGradient id="tglow" cx=".5" cy="0" r=".9"><stop offset="0" stop-color="#fff" stop-opacity=".28"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>')
    gtop, gbot = ("#3A3A3C", "#1C1C1E") if light else ("#FFFFFF", "#FFFFFF")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}">
<defs>
 <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient>
 <linearGradient id="gfill" x1="0" y1="100" x2="0" y2="412" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{gtop}" stop-opacity=".95"/><stop offset="1" stop-color="{gbot}" stop-opacity=".62"/></linearGradient>
 <linearGradient id="rimg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="1"/><stop offset=".5" stop-color="#fff" stop-opacity=".2"/><stop offset="1" stop-color="#fff" stop-opacity=".7"/></linearGradient>
 {extra}
 <mask id="m" maskUnits="userSpaceOnUse" x="0" y="0" width="{S}" height="{S}"><rect width="{S}" height="{S}" fill="#000"/>{glyph}</mask>
 <filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur in="SourceAlpha" stdDeviation="8"/><feOffset dy="8" result="b"/><feFlood flood-color="#000" flood-opacity=".22"/><feComposite in2="b" operator="in"/><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>
 <filter id="rimf"><feMorphology in="SourceAlpha" operator="erode" radius="5" result="e"/><feComposite in="SourceAlpha" in2="e" operator="out" result="ring"/><feFlood flood-color="#fff" flood-opacity=".9"/><feComposite in2="ring" operator="in"/></filter>
 <clipPath id="cl"><path d="{outer}"/></clipPath>
</defs>
<path d="{outer}" fill="url(#bg)"/>
{'<g clip-path="url(#cl)"><rect width="512" height="512" fill="url(#tglow)"/></g>' if style != "classic" else ""}
{sym}
</svg>'''

def render(name, style, px, out):
    open(out + ".svg", "w").write(ios(name, style))
    subprocess.run(["rsvg-convert", "-w", str(px), "-h", str(px), out + ".svg", "-o", out + ".png"], check=True)


def back():
    """Plain grey iOS tile for apps the pack has no icon for (their own icon is drawn on it)."""
    return ios("iconback", glyph_src="")

def upon():
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}"/>'
