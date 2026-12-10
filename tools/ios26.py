"""GlassIcons iOS 26: illustrated icons with layered frosted glass, big simple shapes, layered frosted glass with bright rims,
one light source from the top. Original designs. 512 box."""
import os, sys, subprocess, tempfile, colorsys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gear import gear, squircle
from PIL import Image

S = 512
FONT = "Inter Display"

def bbox(svg_text, threshold=24):
    """Bounding box (x0, y0, x1, y1) of everything drawn in an SVG, in 512-box units
    (measured on a canvas twice as large, so shapes running past the edge are counted too)."""
    svg_text = svg_text.replace(f'viewBox="0 0 {S} {S}" width="{S}" height="{S}"',
                                f'viewBox="-{S // 2} -{S // 2} {2 * S} {2 * S}" width="{2 * S}" height="{2 * S}"', 1)
    with tempfile.TemporaryDirectory() as d:
        src, png = os.path.join(d, "a.svg"), os.path.join(d, "a.png")
        open(src, "w").write(svg_text)
        subprocess.run(["rsvg-convert", "-w", str(2 * S), "-h", str(2 * S), src, "-o", png], check=True)
        a = Image.open(png).convert("RGBA").split()[3].point(lambda v: 255 if v > threshold else 0)
        b = a.getbbox()
        return tuple(v - S // 2 for v in b) if b else None


TILE_ALPHA = 1.0  # tile opacity (1 = solid)
MAX_SIZE = 352   # largest side of a whole composition

class Icon:
    def __init__(self, top, bot):
        self.top, self.bot = top, bot
        self.defs, self.body, self.drawn, self.n = [], [], [], 0
        self.layout = []
        self.autocenter = True
        self.nudge = (0, 0)
        self.tile_alpha = TILE_ALPHA   # < 1: the tile lets the wallpaper show through a little

    def _id(self, p):
        self.n += 1
        return f"{p}{self.n}"

    def grad(self, c1, c2, x2=0, y2=1):
        i = self._id("g")
        self.defs.append(f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>')
        return f"url(#{i})"

    def solid(self, shape, fill, shadow=True):
        """shape: svg elements without fill (fill applied through a mask)."""
        m = self._id("m")
        self.defs.append(f'<mask id="{m}" maskUnits="userSpaceOnUse" x="-512" y="-512" width="1536" height="1536"><g fill="#fff" stroke="#fff">{shape}</g></mask>')
        self.layout.append(f'<g fill="#fff" stroke="#fff">{shape}</g>')
        el = f'<rect width="{S}" height="{S}" fill="{fill}" mask="url(#{m})"/>'
        self.body.append(f'<g filter="url(#sh)">{el}</g>' if shadow else el)
        self.drawn.append(el)

    def glass(self, shape, tint="#FFFFFF", alpha=(.78, .48)):
        """Frosted glass layer: blurs what is behind it, milky fill, bright rim from the top."""
        m = self._id("m")
        self.defs.append(f'<mask id="{m}" maskUnits="userSpaceOnUse" x="-512" y="-512" width="1536" height="1536"><g fill="#fff" stroke="#fff">{shape}</g></mask>')
        self.layout.append(f'<g fill="#fff" stroke="#fff">{shape}</g>')
        g = self._id("f")
        self.defs.append(f'<linearGradient id="{g}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{tint}" stop-opacity="{alpha[0]}"/><stop offset="1" stop-color="{tint}" stop-opacity="{alpha[1]}"/></linearGradient>')
        behind = "".join(self.drawn)
        # soft shadow of the glass shape
        self.body.append(f'<g filter="url(#gsh)"><rect width="{S}" height="{S}" fill="#000" mask="url(#{m})"/></g>')
        # tile + earlier layers, blurred, seen through the glass
        self.body.append(f'<g mask="url(#{m})"><g filter="url(#blur)"><rect x="-64" y="-64" width="640" height="640" fill="url(#bg)" opacity="{self.tile_alpha}"/>{behind}</g></g>')
        self.body.append(f'<rect width="{S}" height="{S}" fill="url(#{g})" mask="url(#{m})"/>')
        # bright rim, strongest on the top edge
        self.body.append(f'<g filter="url(#rim)"><rect width="{S}" height="{S}" fill="url(#rimg)" mask="url(#{m})"/></g>')
        self.drawn.append(f'<rect width="{S}" height="{S}" fill="url(#{g})" mask="url(#{m})"/>')

    def raw(self, svg):
        self.layout.append(svg)
        self.body.append(svg)
        self.drawn.append(svg)

    def offset(self):
        """Transform that puts the drawing's bounding box in the middle of the tile and,
        if it is too big, shrinks it so nothing runs off the edge."""
        if not self.autocenter:
            return ""
        box = bbox(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}">'
                   f'<defs>{"".join(d for d in self.defs if d.startswith("<linear"))}</defs>{"".join(self.layout)}</svg>')
        if not box:
            return ""
        x0, y0, x1, y1 = box
        k = min(1.0, MAX_SIZE / max(x1 - x0, y1 - y0))
        return f"translate({S / 2} {S / 2}) scale({k:.3f}) translate({-(x0 + x1) / 2:.1f} {-(y0 + y1) / 2:.1f})"

    def svg(self):
        outer = squircle(S, 0)
        tf = self.offset()
        return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}">
<defs>
 <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{self.top}"/><stop offset="1" stop-color="{self.bot}"/></linearGradient>
 <radialGradient id="gloss" cx=".5" cy="-.05" r=".9"><stop offset="0" stop-color="#fff" stop-opacity=".30"/><stop offset=".6" stop-color="#fff" stop-opacity=".04"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
 <linearGradient id="rimg" x1="0" y1="0" x2=".35" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="1"/><stop offset=".45" stop-color="#fff" stop-opacity=".25"/><stop offset="1" stop-color="#fff" stop-opacity=".55"/></linearGradient>
 <filter id="rim" x="0" y="0" width="100%" height="100%"><feMorphology in="SourceAlpha" operator="erode" radius="4" result="e"/><feComposite in="SourceGraphic" in2="e" operator="out"/></filter>
 <filter id="blur" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="16"/></filter>
 <filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur in="SourceAlpha" stdDeviation="10"/><feOffset dy="10" result="b"/><feFlood flood-color="#000" flood-opacity=".22"/><feComposite in2="b" operator="in"/><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>
 <filter id="gsh" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="12"/><feOffset dy="12"/><feComponentTransfer><feFuncA type="linear" slope=".22"/></feComponentTransfer></filter>
 <clipPath id="cl"><path d="{outer}"/></clipPath>
 {"".join(self.defs)}
</defs>
<path d="{outer}" fill="url(#bg)" opacity="{self.tile_alpha}"/>
<g clip-path="url(#cl)"><rect width="{S}" height="{S}" fill="url(#gloss)"/><g transform="translate({self.nudge[0]} {self.nudge[1]}) {tf}">{"".join(self.body)}</g></g>
</svg>'''

def T(x, y, s, size, fill, weight="bold", anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{FONT}" font-weight="{weight}" font-size="{size}" fill="{fill}">{s}</text>'

ICONS = {}

def make(name, label):
    def deco(f):
        ICONS[name] = (label, f)
        return f
    return deco

@make("calendar", "Calendar")
def _():
    i = Icon("#FF7A6B", "#E0312B")
    i.solid('<rect x="150" y="104" width="212" height="70" rx="30"/>', i.grad("#FFFFFF", "#FFD6D1"), shadow=False)
    i.glass('<rect x="104" y="136" width="304" height="276" rx="64"/>')
    i.raw(T(256, 214, "DEC", 50, "#E0312B", "800"))
    i.raw(T(256, 372, "10", 164, "#1C1C1E", "800"))
    return i

@make("mail", "Gmail")
def _():
    i = Icon("#5CC0FF", "#0A62E6")
    i.solid('<rect x="170" y="104" width="190" height="150" rx="28"/>', i.grad("#FFE36E", "#FFB800"))
    i.glass('<rect x="92" y="164" width="328" height="232" rx="56"/>')
    i.raw('<path d="M124 200l132 96 132-96" fill="none" stroke="#fff" stroke-width="26" stroke-linecap="round" stroke-linejoin="round" opacity=".95"/>')
    return i

@make("gallery", "Albums")
def _():
    i = Icon("#FFC27A", "#FF4F79")
    i.solid('<circle cx="320" cy="176" r="62"/>', i.grad("#FFF2A8", "#FFC233"))
    i.solid('<path d="M60 430L210 214c10-14 30-14 40 0l150 216z"/>', i.grad("#8A7CFF", "#5B3FE0"))
    i.glass('<path d="M190 440l124-160c10-12 28-12 38 0l124 160z"/>')
    return i

@make("weather", "Weather")
def _():
    i = Icon("#55C6FF", "#1C67DE")
    i.solid('<circle cx="208" cy="190" r="86"/>', i.grad("#FFF27A", "#FFAA00"))
    i.glass('<path d="M176 396c-46 0-82-34-82-76 0-40 30-72 70-76 14-50 58-86 112-86 62 0 112 46 116 106 36 6 62 34 62 68 0 36-30 64-68 64z"/>')
    return i

@make("music", "Music")
def _():
    i = Icon("#FF7AC0", "#8A3CFF")
    i.solid('<circle cx="256" cy="256" r="66"/>', i.grad("#FFD36B", "#FF5E8E", 1, 1))
    i.glass('<path fill-rule="evenodd" d="M256 98a158 158 0 1 0 0.1 0zM256 214a42 42 0 1 1-0.1 0z"/>')
    i.raw('<circle cx="256" cy="256" r="14" fill="#fff"/>')
    return i

@make("settings", "Settings")
def _():
    i = Icon("#D3D7DF", "#80868F")
    i.solid(f'<path fill-rule="evenodd" d="{gear(346, 342, 84, 64, 8, 26)}"/>', i.grad("#6FB2FF", "#1F5FE0", 1, 1))
    i.glass(f'<path fill-rule="evenodd" d="{gear(222, 222, 136, 108, 10, 50)}"/>')
    return i

@make("camera", "Camera")
def _():
    i = Icon("#45454D", "#101014")
    i.solid('<rect x="300" y="96" width="96" height="70" rx="20"/>', i.grad("#FFE27A", "#FFB020"), shadow=False)   # flash
    i.glass('<path d="M150 176h40l24-40h84l24 40h40c30 0 54 24 54 54v126c0 30-24 54-54 54H150c-30 0-54-24-54-54V230c0-30 24-54 54-54z"/>', alpha=(.55, .30))
    i.solid('<circle cx="256" cy="292" r="78"/>', i.grad("#7C5CFF", "#0B1A4A", 1, 1))
    i.raw('<circle cx="256" cy="292" r="40" fill="#05070F"/><ellipse cx="232" cy="266" rx="24" ry="13" fill="#fff" opacity=".55" transform="rotate(-30 232 266)"/><circle cx="376" cy="224" r="13" fill="#FFD60A"/>')
    return i

@make("maps", "Maps")
def _():
    i = Icon("#86E3A8", "#24A566")
    i.solid('<path d="M330 -10c-50 130 50 210-10 300s0 160-50 232h90c40-80 0-150 50-232S380 90 420-10z"/>', i.grad("#9EE0FF", "#2E8BEA"), shadow=False)
    i.solid('<path d="M-10 196L522 132" stroke-width="34" fill="none"/>', "#FFFFFF", shadow=False)
    i.glass('<path d="M256 420c-62-74-96-126-96-170 0-56 42-98 96-98s96 42 96 98c0 44-34 96-96 170z"/>', tint="#FF5A5F", alpha=(.95, .80))
    i.raw('<circle cx="256" cy="250" r="34" fill="#fff"/>')
    return i

@make("calculator", "Calculator")
def _():
    i = Icon("#FFB347", "#FF6A00")
    i.glass('<rect x="132" y="96" width="248" height="320" rx="60"/>', alpha=(.62, .40))
    i.raw('<rect x="166" y="132" width="180" height="62" rx="22" fill="#fff" opacity=".9"/>')
    i.raw("".join(f'<circle cx="{190 + c * 66}" cy="{246 + r * 58}" r="22" fill="{"#fff" if c < 2 else "#FF7A00"}" opacity="{.95 if c < 2 else 1}"/>' for r in range(3) for c in range(3)))
    return i

@make("clock", "Clock")
def _():
    i = Icon("#35425E", "#0C1220")
    i.glass('<circle cx="256" cy="256" r="164"/>', alpha=(.92, .78))
    i.raw('<g stroke="#1C1C1E" stroke-linecap="round"><path d="M256 256V160" stroke-width="20"/><path d="M256 256l74 44" stroke-width="16"/></g>'
          '<path d="M256 256l-66 76" stroke="#FF9F0A" stroke-width="8" stroke-linecap="round"/><circle cx="256" cy="256" r="16" fill="#FF9F0A"/>')
    return i

@make("notes", "Notes")
def _():
    i = Icon("#FFE66B", "#FFB400")
    i.solid('<rect x="150" y="90" width="230" height="120" rx="34" transform="rotate(8 265 150)"/>', i.grad("#FF9F6B", "#FF6B3D"), shadow=False)
    i.glass('<rect x="112" y="124" width="288" height="300" rx="56"/>')
    i.raw('<g stroke="#FFB400" stroke-width="22" stroke-linecap="round"><path d="M164 226h184M164 288h184M164 350h112"/></g>')
    return i

@make("lucent", "Lucent")
def _():
    i = Icon("#FF7A8A", "#C1123F")
    i.solid('<circle cx="300" cy="200" r="104"/>', i.grad("#FFB36B", "#FF4F6D"), shadow=False)
    i.glass('<circle cx="256" cy="262" r="146"/>')
    i.raw('<path d="M228 200l92 62-92 62z" fill="#fff" stroke="#fff" stroke-width="20" stroke-linejoin="round"/>')
    return i

@make("pennib", "Claude")
def _():
    i = Icon("#F8AE85", "#C14A2C")
    i.solid('<circle cx="256" cy="404" r="40"/>', i.grad("#5A3426", "#2B1712"), shadow=False)
    i.glass('<path d="M256 84l118 150-80 172h-76l-80-172z"/>', alpha=(.92, .70))
    i.raw('<path d="M256 236v150" stroke="#C14A2C" stroke-width="10" stroke-linecap="round"/><circle cx="256" cy="226" r="26" fill="#C14A2C"/>')
    return i

@make("messages", "Messages")
def _():
    i = Icon("#6FEA9A", "#11A043")
    i.solid('<path d="M308 96c66 0 118 42 118 96 0 26-12 50-32 66l10 44-46-22c-16 4-32 6-50 6-66 0-118-42-118-94s52-96 118-96z"/>', i.grad("#B8F5CC", "#7EE0A2"), shadow=False)
    i.glass('<path d="M216 180c-82 0-146 54-146 120 0 34 16 64 44 84l-12 52c-2 8 6 14 14 10l58-30c14 4 28 6 42 6 82 0 146-54 146-122s-64-120-146-120z"/>', alpha=(.95, .82))
    i.raw('<circle cx="156" cy="300" r="18" fill="#34C759"/><circle cx="216" cy="300" r="18" fill="#0A84FF"/><circle cx="276" cy="300" r="18" fill="#FF9F0A"/>')
    return i

@make("phone", "Phone")
def _():
    i = Icon("#62E8CF", "#0B9481")
    i.raw('<g fill="none" stroke-linecap="round" stroke-width="22"><path d="M310 140c36 6 62 32 68 68" stroke="#FFE066"/><path d="M314 84c66 8 112 54 120 120" stroke="#fff" opacity=".85"/></g>')
    i.glass('<path d="M196 138c-14-8-32-6-44 6l-22 22c-18 18-24 46-12 72 38 86 106 154 192 192 26 12 54 6 72-12l22-22c12-12 14-30 6-44l-24-38c-8-12-24-16-36-10l-42 22c-10 4-20 2-28-4-24-22-46-44-68-68-6-8-8-18-4-28l22-42c6-12 2-28-10-36z"/>', alpha=(.96, .82))
    return i

@make("store", "Play Store")
def _():
    i = Icon("#6FD8FF", "#2A64F0")
    i.raw('<path d="M196 196v-40c0-34 26-60 60-60s60 26 60 60v40" fill="none" stroke="#fff" stroke-width="24" stroke-linecap="round" opacity=".9"/>')
    i.glass('<path d="M130 186h252c14 0 24 12 22 26l-20 176c-2 20-20 36-40 36H168c-20 0-38-16-40-36l-20-176c-2-14 8-26 22-26z"/>')
    i.solid('<path d="M232 254l84 52-84 52z" stroke-width="20" stroke-linejoin="round"/>', i.grad("#3DDC97", "#0A84FF", 1, 1))
    return i



# ---------------- every other icon: its symbol as the glass layer ----------------
import make_icons as _m
from colors import C, DEFAULT

def _lum(h):
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
    return .2126 * r + .7152 * g + .0722 * b

def _accent(h):
    """A lighter, hue-shifted partner colour for the shape behind the glass."""
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
    hh, l, sat = colorsys.rgb_to_hls(r, g, b)
    r, g, b = colorsys.hls_to_rgb((hh + .11) % 1, min(.72, l + .18), min(1, sat + .1))
    return "#%02X%02X%02X" % (round(r * 255), round(g * 255), round(b * 255))

TARGET = 296   # largest side of a symbol, so every icon has the same visual size

def generic(name):
    from ios26_specs import SPEC
    spec = SPEC.get(name, {})
    col = spec.get("color") or C.get(name, DEFAULT)
    glyph = _m.dedupe(spec.get("glass") or _m.G[name])
    if _lum(col) > .72:          # very light app colour: dark tile, the colour goes to the accent
        top, bot, acc = "#4A4D57", "#17191F", col
    else:
        top, bot, acc = _m.shade(col, .30), _m.shade(col, -.18), _accent(col)
    # normalise the glass symbol's size and centre it on its own bounding box
    x0, y0, x1, y1 = bbox(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}">{glyph}</svg>')
    k = TARGET / max(x1 - x0, y1 - y0)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    # with the shapes behind (and in front), the whole group must stay inside the 512 box,
    # otherwise its outer parts get cut off: shrink it if needed and centre the group
    extra = "".join(sh for sh, _, _ in spec.get("back", [])) + spec.get("front", "")
    if extra:
        u = bbox(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}">'
                 f'<g fill="#fff" stroke="#fff">{extra}</g>{glyph}</svg>')
        if u:
            ux0, uy0, ux1, uy1 = u
            k = min(k, 440 / max(ux1 - ux0, uy1 - uy0))
            cx, cy = (ux0 + ux1) / 2, (uy0 + uy1) / 2
    tx, ty = S / 2 - k * cx, S / 2 - k * cy
    T = f'transform="translate({tx:.1f} {ty:.1f}) scale({k:.3f})"'
    i = Icon(top, bot)
    if spec.get("back") or spec.get("front"):
        for shape, c1, c2 in spec.get("back", []):
            i.solid(f'<g {T}>{shape}</g>', i.grad(c1, c2), shadow=False)
        i.autocenter = spec.get("center") != "glass"   # centre the whole composition (or just the glass)
    else:
        i.autocenter = False
        ax, ay = S / 2 + TARGET * .22, S / 2 - TARGET * .20
        i.solid(f'<circle cx="{ax:.0f}" cy="{ay:.0f}" r="{TARGET * .26:.0f}"/>', i.grad(_m.shade(acc, .25), acc), shadow=False)
    i.glass(f'<g {T}>{glyph}</g>', alpha=(.80, .52))
    if spec.get("front"):
        i.raw(f'<g {T}>{spec["front"]}</g>')
    return i

@make("messages", "Messages")
def _():
    i = Icon("#6FEA9A", "#11A043")
    i.solid('<circle cx="384" cy="128" r="40"/>', i.grad("#FF8A80", "#E5383B"), shadow=False)
    i.glass('<path d="M164 124h184c40 0 72 32 72 72v112c0 40-32 72-72 72H236l-64 46c-8 6-18 0-18-10v-36c-36-4-62-34-62-72V196c0-40 32-72 72-72z"/>', alpha=(.95, .82))
    i.raw('<g fill="#11A043"><circle cx="196" cy="252" r="20"/><circle cx="256" cy="252" r="20"/><circle cx="316" cy="252" r="20"/></g>')
    return i


@make("pennib", "Claude")
def _():
    i = Icon("#F8AE85", "#C14A2C")
    i.solid('<path d="M376 96c6 40 26 60 66 66-40 6-60 26-66 66-6-40-26-60-66-66 40-6 60-26 66-66z"/>', i.grad("#FFE27A", "#FFB020"), shadow=False)
    i.glass('<path d="M352 168a136 136 0 1 0 0 176" fill="none" stroke="#fff" stroke-width="70" stroke-linecap="round"/>')
    return i


_Light = Icon

class _Smoke(_Light):
    """Dark mode: graphite tile, smoky glass; only the shapes behind the glass keep their colour."""
    def __init__(self, top, bot):
        super().__init__("#2C2D33", "#0D0E11")

    def glass(self, shape, tint="#FFFFFF", alpha=(.78, .48)):
        return super().glass(shape, tint="#FFFFFF", alpha=(.38, .20))

    def grad(self, c1, c2, x2=0, y2=1):
        # very light solids (paper, calendar tab…) would glow on the graphite tile: tone them down
        def tone(c):
            r, g, b = (int(c[i:i + 2], 16) for i in (1, 3, 5))
            whitish = _lum(c) > .80 and max(r, g, b) - min(r, g, b) < 60   # white / pale grey only
            return _m.shade(c, -.38) if whitish else c
        return super().grad(tone(c1), tone(c2), x2, y2)

    def raw(self, svg):
        # near-black details turn light so they read on smoky glass; bright white details are dimmed
        svg = svg.replace("#1C1C1E", "#E6E8EE")
        svg = svg.replace('fill="#fff"', 'fill="#C9CDD6"').replace('stroke="#fff"', 'stroke="#C9CDD6"')
        return super().raw(svg)

def _nudges():
    import json
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ios26_nudge.json")
    return json.load(open(f)) if os.path.exists(f) else {}

NUDGE = _nudges()

def icon(name, dark=False, nudge=True):
    """nudge: apply the measured centring correction from ios26_nudge.json (tools/center_icons.py)."""
    global Icon
    Icon = _Smoke if dark else _Light
    try:
        i = ICONS[name][1]() if name in ICONS else generic(name)
    finally:
        Icon = _Light
    if nudge:
        i.nudge = tuple(NUDGE.get(name, (0, 0)))
    return i

def back(dark=False):
    i = _Smoke("", "") if dark else _Light("#9A9CA3", "#5D6068")
    return i.svg()

def upon():
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}"/>'
