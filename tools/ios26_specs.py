"""Per-icon compositions for GlassIcons iOS 26: instead of one coloured disc behind every symbol,
each icon gets its own second element that belongs to it (like the sun behind the gallery mountain).
Shapes are in the same 512 coordinates as the symbol in glyphs (make_icons.G / glyphs_more.MORE).
  glass : the frosted glass shape (default: the icon's own symbol)
  back  : [(shape, colour top, colour bottom)] solid shapes behind the glass
  front : raw SVG drawn on top of the glass
  color : tile colour for this pack only (default: the app colour from colors.py)
"""
from glyphs_more import star

HEART = "M0 30C-30 10-44-6-44-22-44-36-32-46-20-46-10-46-4-40 0-34 4-40 10-46 20-46 32-46 44-36 44-22 44-6 30 10 0 30z"
BUBBLE = "M256 124c-84 0-152 56-152 124 0 34 18 66 46 88l-12 52c-2 8 6 14 14 10l58-30c14 4 30 6 46 6 84 0 152-56 152-126S340 124 256 124z"
CLOUD = "M178 370c-46 0-82-34-82-78 0-40 30-72 70-76 12-50 56-86 108-86 60 0 108 46 112 104 34 6 60 34 60 68 0 38-32 68-72 68z"
SHIELD = "M0-74l66 24v48c0 44-28 72-66 84-38-12-66-40-66-84v-48z"
FOLDER = "M-90-50c0-12 10-22 22-22h44c8 0 14 2 20 8l12 14h70c12 0 22 10 22 22v80c0 12-10 22-22 22H-68c-12 0-22-10-22-22z"

def at(x, y, s=1, rot=0):
    return f'transform="translate({x} {y}) rotate({rot}) scale({s})"'

SPEC = {
 # ---------- social ----------
 "people": dict(
    glass='<circle cx="206" cy="196" r="56"/><path d="M96 380c0-58 48-98 110-98s110 40 110 98c0 10-8 16-18 16H114c-10 0-18-6-18-16z"/>',
    back=[('<circle cx="334" cy="196" r="50"/><path d="M262 300c20-14 44-22 72-22 52 0 94 36 94 86 0 8-6 14-14 14H300z"/>', "#9CD0FF", "#3D8BFF")]),
 "bubbleheart": dict(
    color="#1E8BFF",
    glass=f'<path transform="translate(70 96) scale(.8)" d="{BUBBLE}"/>',
    back=[(f'<path transform="translate(480 20) scale(-.72 .72)" d="{BUBBLE}"/>', "#9FD3FF", "#3A8DFF")]),
 "photoheart": dict(
    back=[('<rect x="170" y="80" width="250" height="250" rx="60" transform="rotate(14 295 205)"/>', "#FFC36B", "#FF5E8E")]),
 "megaphone": dict(
    glass='<path d="M150 150L362 362M362 150L150 362" fill="none" stroke="#fff" stroke-width="62" stroke-linecap="round"/>',
    back=[('<rect x="150" y="130" width="250" height="250" rx="60" transform="rotate(12 275 255)"/>', "#A6B0C2", "#5B6478")]),
 "upvote": dict(
    back=[('<path d="M256 70l96 104h-58v90h-76v-90h-58z"/>', "#FFB36B", "#FF4500")]),
 "bubbles2": dict(
    glass='<path stroke-width="14" stroke-linejoin="round" d="M424 112L84 252l140 46z"/>',
    back=[('<path stroke-width="14" stroke-linejoin="round" d="M424 112L224 298l46 108z"/>', "#4F7DFF", "#1B3FA8"),
          ('<path d="M206 330c-40 30-70 40-110 40" fill="none" stroke="#fff" stroke-width="16" stroke-linecap="round" stroke-dasharray="2 30"/>', "#FFFFFF", "#CDEFFF")]),
 "pushpin": dict(
    back=[('<rect x="150" y="150" width="240" height="240" rx="30" transform="rotate(-10 270 270)"/>', "#FFE680", "#FFC300")]),
 "headset": dict(
    back=[('<g><rect x="200" y="250" width="24" height="90" rx="12"/><rect x="244" y="220" width="24" height="150" rx="12"/><rect x="288" y="260" width="24" height="70" rx="12"/></g>', "#A5B4FF", "#5865F2")]),
 # ---------- video & charts ----------
 "filmreel": dict(
    back=[('<rect x="200" y="300" width="290" height="76" rx="10" transform="rotate(-14 345 338)"/>', "#4A4A55", "#1C1C22")],
    front='<g fill="#fff" opacity=".85" transform="rotate(-14 345 338)">' + "".join(f'<rect x="{x}" y="{y}" width="20" height="14" rx="3"/>' for x in (402, 440, 470) for y in (310, 352)) + '</g>'),
 "barchart": dict(
    back=[('<path d="M110 300l110-90 70 50 120-130M350 130h62v62" fill="none" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/>', "#FFD166", "#FF8A00")]),
 # ---------- games ----------
 "gamepad": dict(
    front='<g><circle cx="328" cy="236" r="18" fill="#FF5A5F"/><circle cx="364" cy="272" r="18" fill="#3DDC97"/><path d="M176 232v56M148 260h56" stroke="#0A84FF" stroke-width="22" stroke-linecap="round"/></g>'),
 "cube": dict(
    back=[('<path d="M170 80l90 48v104l-90 48-90-48V128z"/>', "#FF8F8F", "#E2231A")]),
 "palm": dict(
    back=[('<path d="M120 300a136 136 0 0 1 272 0z"/>', "#FFD36B", "#FF7A45")]),
 "trophy": dict(
    back=[(f'<path d="{star(256, 150, 120, 52, 5)}"/>', "#FFE27A", "#FFB020")]),
 "sword": dict(
    back=[(f'<path {at(290, 290, 2.3)} d="{SHIELD}"/>', "#8FC1FF", "#2F6BEA")]),
 # ---------- food & shopping ----------
 "food": dict(
    back=[('<path d="M330 120h100l-16 190h-68z"/><path d="M392 120l22-60" fill="none" stroke-width="16" stroke-linecap="round"/>', "#FF8A80", "#E5383B")]),
 "fries": dict(
    glass='<path d="M144 222h224l-28 170H172z"/>',
    back=[('<g><rect x="168" y="112" width="30" height="160" rx="15" transform="rotate(-8 183 192)"/><rect x="214" y="96" width="30" height="176" rx="15"/><rect x="262" y="100" width="30" height="172" rx="15"/><rect x="310" y="116" width="30" height="156" rx="15" transform="rotate(8 325 194)"/></g>', "#FFE27A", "#FFB020")]),
 "cart": dict(
    back=[('<rect x="200" y="96" width="90" height="90" rx="16" transform="rotate(-10 245 141)"/><rect x="286" y="120" width="76" height="76" rx="14" transform="rotate(8 324 158)"/>', "#FFD166", "#FF8A00")]),
 "parcel": dict(
    back=[('<path d="M376 120l70 32v84l-70 32-70-32v-84z"/>', "#FFC9A8", "#E0894E")]),
 "loyalty": dict(
    back=[('<rect x="140" y="96" width="300" height="200" rx="36" transform="rotate(-10 290 196)"/>', "#7FB8FF", "#1E5BD8")]),
 # ---------- money & fuel ----------
 "bankbuilding": dict(
    back=[('<g><ellipse cx="390" cy="380" rx="62" ry="20"/><rect x="328" y="330" width="124" height="50"/><ellipse cx="390" cy="330" rx="62" ry="20"/><rect x="328" y="284" width="124" height="46"/><ellipse cx="390" cy="284" rx="62" ry="20"/></g>', "#FFE27A", "#F5A300")]),
 "fuel": dict(
    back=[('<path d="M400 100c30 42 60 76 60 108 0 34-26 54-60 54s-60-20-60-54c0-32 30-66 60-108z"/>', "#8FC1FF", "#2F6BEA")]),
 # ---------- cloud ----------
 "cloudup": dict(
    back=[(f'<path {at(190, 150, 1.4)} d="{FOLDER}"/>', "#FFE27A", "#F5B400")]),
 "cloudstar": dict(
    back=[(f'<path d="{star(330, 140, 84, 38, 5)}"/>', "#FFE27A", "#FFB020")]),
 "cloudlock": dict(
    back=[(f'<path {at(256, 150, 1.6)} d="{SHIELD}"/>', "#FF8A80", "#D9272E")]),
 # ---------- AI & web ----------
 "chatspark": dict(
    glass=f'<path d="{BUBBLE}"/>',
    back=[('<path d="M360 60c8 52 34 78 86 86-52 8-78 34-86 86-8-52-34-78-86-86 52-8 78-34 86-86z"/>', "#7CF0C8", "#10A37F")]),
 "ai": dict(
    glass='<path d="M228 112c10 62 46 98 108 108-62 10-98 46-108 108-10-62-46-98-108-108 62-10 98-46 108-108z"/>',
    back=[('<path d="M340 268c6 36 26 56 62 62-36 6-56 26-62 62-6-36-26-56-62-62 36-6 56-26 62-62z"/>', "#C9B8FF", "#7B61FF")]),
 "browser": dict(
    back=[('<ellipse cx="256" cy="256" rx="190" ry="70" transform="rotate(-25 256 256)" fill="none" stroke-width="22"/>', "#FFD166", "#FF8A00")]),
 "planet": dict(
    back=[('<circle cx="392" cy="126" r="40"/>', "#FFF2B0", "#FFC94D")]),
 "search": dict(
    back=[('<rect x="210" y="84" width="200" height="250" rx="30"/>', "#FFFFFF", "#D6E4F5")],
    front=''),
 "wallet": dict(
    back=[('<rect x="170" y="100" width="210" height="130" rx="22" transform="rotate(-8 275 165)"/>', "#7CF0C8", "#13B887")]),
 "videocall": dict(
    back=[('<circle cx="210" cy="190" r="56"/><path d="M110 330c0-56 44-92 100-92s100 36 100 92z"/>', "#FFFFFF", "#CFE9FF")]),
}

# ---------------- second batch: every remaining icon gets its own companion ----------------
MOON = "M0-60a60 60 0 1 0 52 92a50 50 0 1 1-52-92z"
DROP = "M0-60c20 28 40 52 40 76 0 24-18 40-40 40s-40-16-40-40c0-24 20-48 40-76z"
NOTE = "M-30-60l70-16c8-2 14 4 14 10v96c0 20-18 34-38 34s-32-12-32-26 14-28 34-28c4 0 8 0 10 2V-30l-40 10v74c0 20-18 34-38 34s-32-12-32-26 14-28 34-28c4 0 8 0 10 2V-46c0-6 4-12 10-14z"
BOLT = "M14-70L-40 10h34l-12 60 58-82h-34z"
LEAF = "M-50 50C-60-20-10-60 60-60 60 10 20 60-50 50zM-50 50L20-20"
BAG = "M-56-30h112l-8 86c-1 10-9 18-20 18h-56c-11 0-19-8-20-18zM-28-30v-14c0-16 12-28 28-28s28 12 28 28v14"
LOCK = "M-40-6h80v62c0 8-6 14-14 14h-52c-8 0-14-6-14-14zM-24-6v-20c0-14 10-24 24-24s24 10 24 24v20"
MIC = "M-22-60h44v80a22 22 0 0 1-44 0zM-44 10c0 26 20 46 44 46s44-20 44-46M0 56v24"
PHONE_R = '<rect x="-46" y="-80" width="92" height="160" rx="22"/>'

def sp(cx, cy, r):                       # 4-point sparkle
    return f'<path d="{star(cx, cy, r, r * .36, 4)}"/>'

def p(d, x, y, s=1, rot=0, extra=""):
    return f'<path {at(x, y, s, rot)} {extra} d="{d}"/>'

def arcs(cx, cy, r1, r2, w=20, start=-60, end=60):
    import math
    out = []
    for r in (r1, r2):
        a, b = math.radians(start - 90), math.radians(end - 90)
        x1, y1 = cx + r * math.cos(a), cy + r * math.sin(a)
        x2, y2 = cx + r * math.cos(b), cy + r * math.sin(b)
        out.append(f'M{x1:.0f} {y1:.0f}A{r} {r} 0 0 1 {x2:.0f} {y2:.0f}')
    return f'<path d="{"".join(out)}" fill="none" stroke-width="{w}" stroke-linecap="round"/>'

def card(x, y, w, h, rot=0, r=30):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" transform="rotate({rot} {x + w / 2} {y + h / 2})"/>'

def bars(x, ys, w=22):
    return "".join(f'<rect x="{x + i * (w + 14)}" y="{y}" width="{w}" height="{h}" rx="{w / 2}"/>' for i, (y, h) in enumerate(ys))

Y, O, R, G, B, P, K, W, PK, CY = (("#FFE27A", "#FFB020"), ("#FFC36B", "#FF7A00"), ("#FF8A80", "#E5383B"),
    ("#8FF0B4", "#1FAF5A"), ("#9CD0FF", "#2F6BEA"), ("#D4B8FF", "#8A4DFF"), ("#6A6F7C", "#2E323C"),
    ("#FFFFFF", "#D6E2F2"), ("#FFB3D1", "#FF4F8B"), ("#9BEFFF", "#12B5D9"))

def b(shape, col):
    return (shape, col[0], col[1])

THUMB = "M96 254c0-10 8-18 18-18h36c10 0 18 8 18 18v140c0 10-8 18-18 18h-36c-10 0-18-8-18-18zM188 236l70-112c10-16 30-22 46-12 14 8 20 26 16 42l-14 54h86c26 0 46 24 40 50l-24 110c-4 22-24 36-46 36H188z"

SPEC.update({
 "people": dict(
    glass='<circle cx="226" cy="206" r="66"/><path d="M98 396c0-68 56-114 128-114s128 46 128 114c0 10-8 18-18 18H116c-10 0-18-8-18-18z"/>',
    back=[(f'<path transform="translate(218 40) scale(.62)" stroke-width="26" stroke-linejoin="round" d="{THUMB}"/>', "#8FC1FF", "#1877F2")]),
 "upvote": dict(
    glass='<path stroke-width="28" stroke-linejoin="round" d="M256 110L392 262h-76v132H196V262h-76z"/>',
    back=[(f'<path transform="translate(118 108) scale(.86)" d="{BUBBLE}"/>', "#FFC09A", "#FF6A2B")]),

 "megaphone": dict(SPEC["megaphone"], center="glass"),
 "contacts":  dict(back=[b('<circle cx="350" cy="190" r="48"/><path d="M276 300c18-14 44-22 74-22 50 0 90 34 90 82H300z"/>', B)]),
 "files":     dict(back=[b(card(170, 92, 190, 130, -6, 18), W)]),
 "shopping":  dict(back=[b(card(300, 96, 120, 80, 18, 16), Y)]),
 "recorder":  dict(back=[b(bars(70, [(230, 60), (200, 120)]) + bars(390, [(200, 120), (230, 60)]), PK)]),
 "video":     dict(back=[b(card(170, 96, 260, 190, 10, 36), R)]),
 "themes":    dict(back=[b('<rect x="300" y="80" width="40" height="230" rx="20" transform="rotate(35 320 195)"/>', Y)]),
 "security":  dict(back=[b(p(LOCK, 380, 150, .9), Y)]),
 "cloud":     dict(back=[b('<circle cx="330" cy="150" r="62"/>', Y)]),
 "translate": dict(back=[b(f'<path transform="translate(240 40) scale(.55)" d="{BUBBLE}"/>', O)]),
 "keyboard":  dict(back=[b(p(MIC, 380, 140, .9, 0, 'fill-rule="evenodd"'), PK)]),
 "tv":        dict(back=[b(sp(380, 130, 46) + sp(300, 100, 26), Y)]),
 "bank":      dict(back=[b(card(160, 110, 300, 190, -10, 36), G)]),
 "speed":     dict(back=[b('<path d="M128 330a128 128 0 0 1 64-110" fill="none" stroke-width="40" stroke-linecap="round"/>', G),
                         b('<path d="M320 220a128 128 0 0 1 64 110" fill="none" stroke-width="40" stroke-linecap="round"/>', R)]),
 "scanner":   dict(front='<rect x="110" y="244" width="292" height="24" rx="12" fill="#3DDC97"/>'),
 "health":    dict(back=[b('<path d="M360 60h40v50h50v40h-50v50h-40v-50h-50v-40h50z"/>', R)]),
 "sleep":     dict(back=[b(sp(390, 120, 40) + sp(430, 210, 22) + sp(330, 80, 18), Y)]),
 "wallpaper": dict(back=[b(card(240, 100, 180, 290, 14, 36), P)]),
 "photoedit": dict(back=[b(card(150, 96, 260, 200, -8, 30), O)]),
 "share":     dict(back=[b(card(90, 110, 150, 220, -10, 26) + card(290, 200, 140, 200, 10, 26), B)]),
 "watch":     dict(back=[b(arcs(256, 256, 170, 200, 18, 30, 150), G)]),
 "remote":    dict(back=[b(arcs(256, 120, 70, 110, 20), CY)]),
 "password":  dict(back=[b(card(130, 300, 280, 90, 0, 45), Y)],
                   front='<g fill="#fff"><circle cx="200" cy="345" r="12"/><circle cx="240" cy="345" r="12"/><circle cx="280" cy="345" r="12"/><circle cx="320" cy="345" r="12"/></g>'),
 "radio":     dict(back=[b(p(NOTE, 400, 120, .9), Y)]),
 "compass":   dict(back=[b('<path d="M60 430L190 250l60 80 60-60 140 160z"/>', G)]),
 "car":       dict(back=[b('<rect x="40" y="420" width="430" height="24" rx="12"/>', Y)]),
 "simcard":   dict(back=[b(bars(360, [(250, 60), (200, 110), (150, 160)], 20), G)]),
 "tips":      dict(back=[b('<path d="M256 50v40M110 110l28 28M402 110l-28 28M60 230h40M412 230h40" fill="none" stroke-width="22" stroke-linecap="round"/>', Y)]),
 "feedback":  dict(back=[b(f'<path d="{star(400, 120, 64, 28, 5)}"/>', Y)]),
 "alert":     dict(back=[b(arcs(256, 260, 190, 230, 20, -40, 40), R)]),
 "download":  dict(back=[b(f'<path transform="translate(150 20) scale(.5)" d="{CLOUD}"/>', W)]),
 "news":      dict(back=[b(card(150, 90, 300, 250, 8, 36), W)]),
 "briefcase": dict(back=[b(card(150, 70, 120, 150, -12, 14) + card(250, 60, 120, 160, 8, 14), W)]),
 "code":      dict(back=[b(card(130, 100, 300, 230, -6, 34), K)]),
 "monitor":   dict(back=[b(f'<g {at(400, 300, .9)}>{PHONE_R}</g>', P)]),
 "compare":   dict(back=[b(card(160, 80, 280, 220, 10, 34), Y)]),
 "hourglass": dict(back=[b(arcs(256, 256, 170, 200, 18, 200, 340), CY)]),
 "battery":   dict(back=[b(p(LEAF, 380, 150, 1, 0, 'fill-rule="evenodd"'), G)]),
 "subtitles": dict(back=[b(card(170, 80, 250, 170, 8, 30), R)]),
 "walkie":    dict(back=[b(arcs(256, 110, 60, 100, 20), CY)]),
 "signal":    dict(back=[b(arcs(170, 200, 60, 100, 20, -50, 50), CY)]),
 "assistant": dict(back=[b(sp(390, 110, 56) + sp(130, 380, 30), Y)]),
 "disc":      dict(back=[b(p(NOTE, 390, 130, 1), PK)]),
 "frame":     dict(back=[b(card(240, 150, 220, 260, 10, 30), CY)]),
 "cast":      dict(back=[b(f'<g {at(400, 320, .85, 12)}>{PHONE_R}</g>', B)]),
 "lyra":      dict(back=[b(bars(300, [(250, 40), (200, 140), (170, 200), (220, 100)], 20), P)]),
 "vitra":     dict(back=[b(f'<path transform="translate(220 -30) scale(.55)" d="{BUBBLE}"/>', CY)]),
 "glassbrowser": dict(
    back=[b('<ellipse cx="256" cy="256" rx="196" ry="72" transform="rotate(-22 256 256)" fill="none" stroke-width="24"/>', ("#FF8AD8", "#7B61FF"))],
    # the lower half of the ring passes in front of the globe
    front='<defs><linearGradient id="gbring" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FF8AD8"/><stop offset="1" stop-color="#7B61FF"/></linearGradient></defs>'
          '<path d="M452 256A196 72 0 0 1 60 256" transform="rotate(-22 256 256)" fill="none" stroke="url(#gbring)" stroke-width="24" stroke-linecap="round"/>'),
 "flame":     dict(back=[b('<path d="M250 230c30 40 70 70 70 120 0 40-30 64-70 64s-70-24-70-64c0-50 40-80 70-120z"/>', Y)]),
 "storefront": dict(back=[b(p(BAG, 400, 330, .9, 0, 'fill-rule="evenodd"'), O)]),
 "photostack": dict(glass='<rect x="120" y="176" width="240" height="212" rx="40"/><path fill="#000" d="M146 362l70-78 52 54 30-30 46 54z"/><circle cx="300" cy="234" r="22" fill="#000"/>',
                    back=[b('<rect x="170" y="104" width="232" height="200" rx="40" transform="rotate(8 286 204)"/>', Y)]),
 "filmspark": dict(back=[b(card(150, 90, 280, 190, 10, 30), P)]),
 "wand":      dict(back=[b(sp(170, 150, 34) + sp(420, 330, 26), Y)]),
 "brush":     dict(back=[b('<path d="M80 380c60-40 120 20 180-10s100-60 160-20" fill="none" stroke-width="40" stroke-linecap="round"/>', P)]),
 "scissors":  dict(back=[b('<path d="M60 240H452" fill="none" stroke-width="16" stroke-linecap="round" stroke-dasharray="1 34"/>', W)]),
 "lens":      dict(back=[b(card(70, 170, 372, 220, 0, 50), K)]),
 "burst":     dict(back=[b(f'<path d="{star(370, 150, 90, 44, 7)}"/>', R)]),
 "pricetag":  dict(back=[b('<path d="M160 120c0-20 16-36 36-36h104l136 136c14 14 14 36 0 50l-90 90c-14 14-36 14-50 0L160 224z" transform="rotate(-14 300 250)"/>', Y)]),
 "claws":     dict(back=[b(p(MOON, 380, 140, 1), Y)]),
 "clapper":   dict(back=[b(f'<path d="{star(390, 110, 64, 28, 5)}"/>', Y)]),
 "antennatv": dict(back=[b(arcs(256, 90, 60, 100, 18), CY)]),
 "popcorn":   dict(back=[b(card(250, 200, 200, 110, -18, 16), Y)]),
 "drumstick": dict(back=[b('<path d="M120 250h170l-20 160H140z"/>', R)]),
 "coupon":    dict(back=[b(f'<path d="{star(380, 130, 74, 56, 12)}"/>', Y)]),
 "truck":     dict(back=[b('<path d="M20 200h70M10 250h90M30 300h60" fill="none" stroke-width="20" stroke-linecap="round"/>', W)]),
 "bottle":    dict(back=[b(sp(380, 140, 44) + p(DROP, 150, 160, .7), CY)]),
 "smartphone": dict(back=[b(p(BAG, 380, 200, 1.1, 10, 'fill-rule="evenodd"'), O)]),
 "droplet":   dict(back=[b(p(DROP, 380, 170, 1.1), CY)]),
 "textscan":  dict(back=[b(card(170, 80, 220, 290, -8, 26), W)]),
 "dumbbell":  dict(back=[b(p(BOLT, 380, 130, 1.3), Y)]),
 "keycap":    dict(back=[b(card(190, 90, 260, 260, 14, 56), P)]),
 "waveform":  dict(back=[b(p(NOTE, 390, 110, 1), Y)]),
 "musiccard": dict(back=[b(card(180, 90, 248, 304, 12, 40), PK)]),
 "equalizer": dict(back=[b(p(NOTE, 400, 110, .9), Y)]),
 "infinity":  dict(back=[b(card(110, 100, 300, 300, 0, 60), P)]),
 "layers":    dict(back=[b(sp(400, 100, 50), Y)]),
 "snowflake": dict(back=[b('<path d="M40 330c60 0 80-30 130-30M50 380c90 0 120-20 190-20M60 430c60 0 90-20 150-20" fill="none" stroke-width="18" stroke-linecap="round"/>', CY)]),
 "puzzle":    dict(back=[b('<path d="M140 168h70c-10-34 12-62 46-62s56 28 46 62h70v70c34-10 62 12 62 46s-28 56-62 46v70h-74c10-32-12-58-42-58s-52 26-42 58h-74z" transform="translate(70 -60) rotate(18 290 250) scale(.7)"/>', Y)]),
 "bellslash": dict(back=[b(p(MOON, 390, 140, .9), Y)]),
 "receipt":   dict(back=[b(card(200, 80, 220, 300, 10, 10), Y)]),
 "balloon":   dict(back=[b('<ellipse cx="360" cy="180" rx="82" ry="94"/>', PK)]),
 "dotcircle": dict(back=[b('<circle cx="256" cy="256" r="186" fill="none" stroke-width="16"/>', R)]),
 "earbuds":   dict(back=[b(card(150, 300, 212, 130, 0, 60), W)]),
 "smarthome": dict(back=[b(arcs(380, 150, 40, 76, 18, -10, 100), CY)]),
 "iris":      dict(back=[b(card(70, 170, 372, 220, 0, 50), K)]),
 "cursor":    dict(back=[b(card(150, 80, 260, 160, -8, 30), Y)]),
})
