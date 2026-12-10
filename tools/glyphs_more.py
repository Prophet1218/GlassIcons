"""Extra glyphs so every app on the phone gets its own symbol (512 box; white = symbol, black = hole)."""
import math

W = 'fill="none" stroke="#fff" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"'
H = 'fill="none" stroke="#000" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"'
F = 'fill="#fff"'
K = 'fill="#000"'

def star(cx, cy, ro, ri, n, rot=-90):
    pts = []
    for i in range(2 * n):
        a = math.radians(rot + 180 * i / n)
        r = ro if i % 2 == 0 else ri
        pts.append(f"{cx + r * math.cos(a):.1f} {cy + r * math.sin(a):.1f}")
    return "M" + " L".join(pts) + " Z"

def snow(cx, cy, r):
    out = []
    for i in range(6):
        a = math.radians(60 * i - 90)
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        out.append(f"M{cx} {cy}L{x:.1f} {y:.1f}")
        for s in (-1, 1):
            b = a + s * math.radians(38)
            mx, my = cx + 0.62 * r * math.cos(a), cy + 0.62 * r * math.sin(a)
            out.append(f"M{mx:.1f} {my:.1f}L{mx + 0.3 * r * math.cos(b):.1f} {my + 0.3 * r * math.sin(b):.1f}")
    return "".join(out)

CLOUD = "M178 370c-46 0-82-34-82-78 0-40 30-72 70-76 12-50 56-86 108-86 60 0 108 46 112 104 34 6 60 34 60 68 0 38-32 68-72 68z"
BUBBLE = "M256 124c-84 0-152 56-152 124 0 34 18 66 46 88l-12 52c-2 8 6 14 14 10l58-30c14 4 30 6 46 6 84 0 152-56 152-126S340 124 256 124z"
HEART = "M256 392C150 324 104 268 104 208c0-50 38-86 84-86 30 0 54 16 68 40 14-24 38-40 68-40 46 0 84 36 84 86 0 60-46 116-152 184z"

MORE = {
 # browsers & google
 "planet": f'<ellipse cx="256" cy="256" rx="178" ry="58" transform="rotate(-22 256 256)" fill="none" stroke="#fff" stroke-width="24"/><circle cx="256" cy="256" r="112" fill="#000"/><circle cx="256" cy="256" r="100" {F}/><path d="M160 300a100 100 0 0 0 190 -6" fill="none" stroke="#000" stroke-width="0"/><path d="M150 292c70 10 150-10 218-56" fill="none" stroke="#000" stroke-width="40" opacity="0"/><path d="M168 316c64 6 140-14 196-58" fill="none" stroke="#fff" stroke-width="24" stroke-linecap="round"/>',
 "flame": f'<path {F} d="M264 104c10 60-48 92-48 150 0 20 10 36 24 44-4-34 20-56 44-74 6 40 44 58 44 104 0 46-36 76-80 76-58 0-100-44-100-104 0-92 96-122 116-196z" transform="translate(0 0)"/><path {F} d="M330 168c28 30 50 74 50 118 0 34-12 62-30 82 8-16 12-34 12-52 0-50-36-74-32-148z"/>',
 "storefront": f'<path {F} d="M128 136h256l28 84c0 30-24 52-52 52-24 0-42-14-48-34-6 20-26 34-56 34s-50-14-56-34c-6 20-24 34-48 34-28 0-52-22-52-52z"/><path {F} d="M144 290h224v84c0 12-10 22-22 22H166c-12 0-22-10-22-22z"/><rect x="226" y="320" width="60" height="76" rx="12" {K}/>',
 "photostack": f'<rect x="160" y="112" width="232" height="200" rx="40" {F} opacity=".55"/><rect x="120" y="176" width="240" height="212" rx="40" {F}/><path {K} d="M146 362l70-78 52 54 30-30 46 54z"/><circle cx="300" cy="234" r="22" {K}/>',
 "cloudup": f'<path {F} d="{CLOUD}"/><path {H} d="M256 336v-110M210 268l46-46 46 46" stroke-width="28"/>',
 "cloudstar": f'<path {F} d="{CLOUD}"/><path {K} d="{star(256, 290, 62, 26, 5)}"/>',
 "cloudlock": f'<path {F} d="{CLOUD}"/><rect x="212" y="270" width="88" height="70" rx="14" {K}/><path {H} d="M228 270v-20c0-16 12-28 28-28s28 12 28 28v20" stroke-width="16"/>',
 # ai
 "chatspark": f'<path {F} d="{BUBBLE}"/><path {K} d="M256 168c6 42 28 64 70 70-42 6-64 28-70 70-6-42-28-64-70-70 42-6 64-28 70-70z"/>',
 "pennib": f'<path {F} d="M256 104l92 122-60 166h-64l-60-166z"/><path {H} d="M256 196v100" stroke-width="16"/><circle cx="256" cy="200" r="22" {K}/><rect x="196" y="384" width="120" height="30" rx="15" {F}/>',
 "filmspark": f'<rect x="104" y="148" width="304" height="216" rx="36" {F}/><g {K}><rect x="128" y="168" width="26" height="22" rx="6"/><rect x="128" y="322" width="26" height="22" rx="6"/><rect x="358" y="168" width="26" height="22" rx="6"/><rect x="358" y="322" width="26" height="22" rx="6"/></g><path {K} d="M256 186c6 42 28 64 70 70-42 6-64 28-70 70-6-42-28-64-70-70 42-6 64-28 70-70z"/>',
 # photo / edit
 "wand": f'<path {W} d="M148 370l170-170" stroke-width="40"/><path {F} d="{star(352, 168, 64, 26, 4, -90)}"/><g {F}><circle cx="208" cy="148" r="14"/><circle cx="372" cy="292" r="14"/></g>',
 "brush": f'<path {F} d="M372 108c18-10 38 10 28 28L296 296l-42-40z"/><path {F} d="M228 280c-40 0-70 30-70 70 0 20-14 34-34 40 64 20 150 0 150-62z"/>',
 "scissors": f'<g {F}><circle cx="170" cy="330" r="56"/><circle cx="342" cy="330" r="56"/></g><g {K}><circle cx="170" cy="330" r="28"/><circle cx="342" cy="330" r="28"/></g><path {W} d="M206 290L340 112M306 290L172 112" stroke-width="30"/>',
 "lens": f'<circle cx="256" cy="256" r="140" {F}/><circle cx="256" cy="256" r="98" {K}/><circle cx="256" cy="256" r="70" {F}/><circle cx="230" cy="230" r="20" {K}/>',
 # games
 "cube": f'<path {F} d="M256 104l136 72v160l-136 72-136-72V176z"/><path {H} d="M256 248v152M256 248L128 180M256 248l128-68" stroke-width="16"/>',
 "burst": f'<path {F} d="{star(256, 256, 146, 72, 9)}"/><circle cx="256" cy="256" r="40" {K}/>',
 "pricetag": f'<path {F} d="M120 156c0-20 16-36 36-36h104l136 136c14 14 14 36 0 50l-90 90c-14 14-36 14-50 0L120 260z"/><circle cx="190" cy="190" r="24" {K}/>',
 "palm": f'<path {W} d="M262 392c-6-80 0-150 14-200" stroke-width="30"/><path {F} d="M276 196c-40-60-110-70-160-40 50 0 100 20 160 40zM276 196c20-66 84-100 144-86-48 14-96 46-144 86zM276 196c-60-10-110 20-130 70 40-30 86-50 130-70zM276 196c60-4 106 34 118 86-34-36-74-62-118-86z"/><rect x="164" y="384" width="200" height="30" rx="15" {F}/>',
 "claws": f'<path {F} d="M150 120c20 80 54 170 120 270-90-70-140-160-148-262zM230 112c24 86 56 170 116 272-82-74-130-160-136-266zM312 110c24 82 50 162 98 254-70-68-110-150-116-248z"/>',
 "sword": f'<path {F} d="M372 104l36 0 0 36-170 170-36-36z"/><path {W} d="M168 268l76 76" stroke-width="30"/><path {W} d="M200 312l-70 70" stroke-width="34"/>',
 "trophy": f'<path {F} d="M170 112h172v86c0 50-38 92-86 92s-86-42-86-92z"/><path {W} d="M170 146h-36c0 46 18 72 46 78M342 146h36c0 46-18 72-46 78" stroke-width="22"/><path {F} d="M232 284h48v46h-48z"/><rect x="180" y="330" width="152" height="60" rx="18" {F}/>',
 # video
 "clapper": f'<path {F} d="M112 216h288v140c0 22-18 40-40 40H152c-22 0-40-18-40-40z"/><path {F} d="M112 196l280-64 8 44-280 64z" transform="rotate(-4 256 180)"/><path {H} d="M176 152l30 44M250 136l30 44M324 120l30 44" stroke-width="16" transform="rotate(-4 256 180)"/>',
 "antennatv": f'<rect x="104" y="186" width="304" height="204" rx="40" {F}/><path {W} d="M196 108l60 70 60-70" stroke-width="24"/><rect x="140" y="220" width="176" height="136" rx="22" {K}/><g {K}><circle cx="358" cy="246" r="16"/><circle cx="358" cy="300" r="16"/></g>',
 "popcorn": f'<path {F} d="M156 214h200l-30 178H186z"/><path {H} d="M220 230l10 150M292 230l-10 150" stroke-width="14"/><g {F}><circle cx="180" cy="196" r="38"/><circle cx="232" cy="166" r="42"/><circle cx="290" cy="170" r="40"/><circle cx="336" cy="200" r="36"/></g>',
 "filmreel": f'<circle cx="256" cy="244" r="138" {F}/><g {K}><circle cx="256" cy="176" r="30"/><circle cx="256" cy="312" r="30"/><circle cx="188" cy="244" r="30"/><circle cx="324" cy="244" r="30"/><circle cx="256" cy="244" r="12"/></g><path {W} d="M256 382h140" stroke-width="26"/>',
 "barchart": f'<g {F}><rect x="120" y="264" width="64" height="124" rx="18"/><rect x="224" y="186" width="64" height="202" rx="18"/><rect x="328" y="122" width="64" height="266" rx="18"/></g>',
 # food
 "fries": f'<g {F}><rect x="168" y="112" width="30" height="140" rx="15" transform="rotate(-8 183 182)"/><rect x="214" y="96" width="30" height="156" rx="15"/><rect x="262" y="100" width="30" height="152" rx="15"/><rect x="310" y="116" width="30" height="136" rx="15" transform="rotate(8 325 184)"/></g><path {F} d="M144 222h224l-28 170H172z"/><path {H} d="M182 262c20 20 46 30 74 30s54-10 74-30" stroke-width="16"/>',
 "drumstick": f'<path {F} d="M316 112c54 0 96 42 96 96 0 46-30 82-72 94l-60 60-44-44 60-60c-14-10-26-26-30-44-14-58 26-102 50-102z" transform="rotate(10 300 250)"/><g {F}><circle cx="170" cy="372" r="30"/><circle cx="140" cy="342" r="30"/></g><path {W} d="M168 344l70-70" stroke-width="30"/>',
 # shopping
 "parcel": f'<path {F} d="M256 104l144 66v172l-144 66-144-66V170z"/><path {H} d="M112 170l144 66 144-66M256 236v172" stroke-width="16"/><path {H} d="M186 138l142 66" stroke-width="16"/>',
 "loyalty": f'<rect x="96" y="150" width="320" height="212" rx="40" {F}/><path {K} d="{star(196, 256, 54, 22, 5)}"/><path {H} d="M276 226h96M276 280h64" stroke-width="20"/>',
 "coupon": f'<path {F} d="M96 176c0-14 12-26 26-26h268c14 0 26 12 26 26v40c-22 0-40 18-40 40s18 40 40 40v40c0 14-12 26-26 26H122c-14 0-26-12-26-26v-40c22 0 40-18 40-40s-18-40-40-40z"/><path {H} d="M216 306l80-100" stroke-width="20"/><g {K}><circle cx="212" cy="214" r="18"/><circle cx="300" cy="298" r="18"/></g>',
 "truck": f'<rect x="80" y="148" width="216" height="170" rx="26" {F}/><path {F} d="M300 196h62c12 0 22 6 28 16l38 56v50H300z"/><path {K} d="M322 218h40l28 46h-68z"/><g {F}><circle cx="158" cy="344" r="40"/><circle cx="364" cy="344" r="40"/></g><g {K}><circle cx="158" cy="344" r="16"/><circle cx="364" cy="344" r="16"/></g>',
 "bottle": f'<rect x="222" y="96" width="68" height="46" rx="12" {F}/><path {F} d="M212 156h88c30 0 54 24 54 54v152c0 22-18 40-40 40H198c-22 0-40-18-40-40V210c0-30 24-54 54-54z"/><path {K} d="M256 238c20 28 36 46 36 66 0 20-16 36-36 36s-36-16-36-36c0-20 16-38 36-66z"/>',
 "cart": f'<path {W} d="M92 132h46l44 182h176l40-132H160" stroke-width="30"/><path {F} d="M170 182h228l-40 132H198z"/><g {F}><circle cx="206" cy="376" r="30"/><circle cx="344" cy="376" r="30"/></g>',
 "smartphone": f'<rect x="162" y="96" width="188" height="320" rx="40" {F}/><rect x="226" y="120" width="60" height="16" rx="8" {K}/><path {K} d="M206 250h100l-8 96c-1 10-9 18-20 18h-44c-11 0-19-8-20-18z"/><path {H} d="M228 252v-16c0-16 12-28 28-28s28 12 28 28v16" stroke-width="14"/>',
 "droplet": f'<path {F} d="M256 100c60 84 120 152 120 214 0 66-54 102-120 102s-120-36-120-102c0-62 60-130 120-214z"/><path {H} d="M206 312c0 30 20 50 50 54" stroke-width="18"/>',
 "bankbuilding": f'<path {F} d="M256 100l156 82v26H100v-26z"/><g {F}><rect x="132" y="226" width="40" height="124" rx="10"/><rect x="204" y="226" width="40" height="124" rx="10"/><rect x="268" y="226" width="40" height="124" rx="10"/><rect x="340" y="226" width="40" height="124" rx="10"/></g><rect x="100" y="364" width="312" height="36" rx="14" {F}/>',
 "textscan": f'<path {W} d="M136 196v-26c0-20 14-34 34-34h26M316 136h26c20 0 34 14 34 34v26M376 316v26c0 20-14 34-34 34h-26M196 376h-26c-20 0-34-14-34-34v-26"/><path {W} d="M196 196h120M256 196v128" stroke-width="34"/>',
 # health / input
 "dumbbell": f'<g {F}><rect x="96" y="186" width="54" height="140" rx="20"/><rect x="152" y="150" width="54" height="212" rx="20"/><rect x="306" y="150" width="54" height="212" rx="20"/><rect x="362" y="186" width="54" height="140" rx="20"/></g><rect x="200" y="236" width="112" height="40" rx="12" {F}/>',
 "keycap": f'<rect x="120" y="120" width="272" height="272" rx="56" {F}/><rect x="152" y="140" width="208" height="196" rx="38" {K} opacity=".3"/><path {H} d="M206 300l50-128 50 128M224 254h64" stroke-width="26"/>',
 "cursor": f'<rect x="104" y="140" width="304" height="232" rx="40" {F}/><path {H} d="M226 186h60M226 326h60M256 186v140" stroke-width="22"/><path {H} d="M140 256h56M316 256h56" stroke-width="18" opacity=".6"/>',
 # music
 "waveform": f'<g {F}><rect x="104" y="226" width="32" height="60" rx="16"/><rect x="160" y="176" width="32" height="160" rx="16"/><rect x="216" y="124" width="32" height="264" rx="16"/><rect x="272" y="160" width="32" height="192" rx="16"/><rect x="328" y="204" width="32" height="104" rx="16"/><rect x="384" y="236" width="24" height="40" rx="12"/></g>',
 "musiccard": f'<rect x="132" y="104" width="248" height="304" rx="40" {F}/><path {K} d="M234 188l78-18c6-2 12 4 12 10v116c0 22-20 38-42 38s-36-14-36-30 16-30 38-30c4 0 8 0 10 2v-62l-48 12v94c0 22-20 38-42 38s-36-14-36-30 16-30 38-30c4 0 8 0 10 2V200c0-6 4-10 10-12z"/>',
 "equalizer": f'<g {W} stroke-width="26"><path d="M160 120v272M256 120v272M352 120v272"/></g><g {F}><rect x="124" y="260" width="72" height="46" rx="20"/><rect x="220" y="160" width="72" height="46" rx="20"/><rect x="316" y="300" width="72" height="46" rx="20"/></g>',
 # wallpaper / misc
 "infinity": f'<path {W} d="M256 256c-34-44-62-70-100-70-40 0-70 32-70 70s30 70 70 70c38 0 66-26 100-70s62-70 100-70c40 0 70 32 70 70s-30 70-70 70c-38 0-66-26-100-70z" stroke-width="40"/>',
 "layers": f'<path {F} d="M256 112l156 78-156 78-156-78z"/><path {W} d="M118 262l138 70 138-70M118 330l138 70 138-70" stroke-width="28"/>',
 "snowflake": f'<path {W} d="{snow(256, 256, 140)}" stroke-width="26"/>',
 "puzzle": f'<path {F} d="M140 168h70c-10-34 12-62 46-62s56 28 46 62h70v70c34-10 62 12 62 46s-28 56-62 46v70h-74c10-32-12-58-42-58s-52 26-42 58h-74z"/>',
 # social & communication
 "people": f'<g {F}><circle cx="206" cy="196" r="56"/><path d="M96 380c0-58 48-98 110-98s110 40 110 98c0 10-8 16-18 16H114c-10 0-18-6-18-16z"/><circle cx="334" cy="210" r="46" opacity=".75"/><path d="M332 270c50 0 92 34 92 84 0 8-6 14-14 14h-64c0-36-12-68-36-92 6-4 14-6 22-6z" opacity=".75"/></g>',
 "photoheart": f'<rect x="112" y="112" width="288" height="288" rx="72" {F}/><path {K} d="M256 344c-58-36-84-68-84-104 0-28 20-48 46-48 16 0 30 8 38 22 8-14 22-22 38-22 26 0 46 20 46 48 0 36-26 68-84 104z"/>',
 "bubbleheart": f'<path {F} d="{BUBBLE}"/><path {K} d="M256 318c-50-30-72-58-72-88 0-24 18-42 40-42 14 0 26 6 32 18 6-12 18-18 32-18 22 0 40 18 40 42 0 30-22 58-72 88z"/>',
 "bellslash": f'<path {F} d="M256 104c-60 0-102 46-102 104v64l-34 52c-6 10 0 20 12 20h248c12 0 18-10 12-20l-34-52v-64c0-58-42-104-102-104z"/><path {F} d="M216 362h80c0 22-18 40-40 40s-40-18-40-40z"/><path stroke="#000" stroke-width="44" stroke-linecap="round" d="M138 128l236 256"/><path stroke="#fff" stroke-width="22" stroke-linecap="round" d="M130 120l252 272"/>',
 "megaphone": f'<path {F} d="M120 220c0-14 12-26 26-26h70l140-74c10-6 22 2 22 14v244c0 12-12 20-22 14l-140-74h-70c-14 0-26-12-26-26z"/><path {F} d="M190 314h56l26 72c4 12-4 24-18 24h-20c-10 0-18-6-22-16z"/><path {W} d="M410 224c14 18 14 46 0 64" stroke-width="24"/>',
 "upvote": f'<path {F} d="{BUBBLE}"/><path {K} d="M256 166l74 82h-44v72h-60v-72h-44z"/>',
 "bubbles2": f'<path {F} d="M212 112c-66 0-118 42-118 96 0 26 12 50 34 66l-10 40c-2 6 4 10 10 8l46-24c12 4 24 6 38 6 66 0 118-42 118-96s-52-96-118-96z"/><path {F} d="M318 214c56 0 100 36 100 82 0 22-10 42-28 56l8 34c2 6-4 10-8 6l-40-20c-10 2-20 4-32 4-56 0-100-36-100-80 0-46 44-82 100-82z" opacity=".7"/>',
 "pushpin": f'<path {F} d="M196 104h120c10 0 16 10 12 18l-26 48 46 90c4 8-2 18-12 18H176c-10 0-16-10-12-18l46-90-26-48c-4-8 2-18 12-18z"/><path {W} d="M256 282v128" stroke-width="26"/>',
 "headset": f'<path {W} d="M118 300v-46c0-76 62-138 138-138s138 62 138 138v46" stroke-width="30"/><rect x="100" y="270" width="80" height="128" rx="34" {F}/><rect x="332" y="270" width="80" height="128" rx="34" {F}/>',
 "receipt": f'<path {F} d="M148 104h216v304l-36-24-36 24-36-24-36 24-36-24-36 24z"/><path {H} d="M196 178h120M196 230h120M196 282h72" stroke-width="20"/>',
 "balloon": f'<ellipse cx="256" cy="214" rx="108" ry="122" {F}/><path {F} d="M236 334h40l-8 22h-24z"/><path {W} d="M256 358c-20 20 20 34 0 56" stroke-width="16"/><path {H} d="M208 160c14-18 30-26 46-28" stroke-width="18"/>',
 "dotcircle": "".join(
     f'<circle cx="{256 + r * math.cos(math.radians(a)):.1f}" cy="{256 + r * math.sin(math.radians(a)):.1f}" r="{s}" {F}/>'
     for r, n, s in ((0, 1, 26), (66, 8, 20), (128, 14, 18)) for a in [360 * i / n for i in range(n)]),
}
