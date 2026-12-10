#!/usr/bin/env python3
"""Generates the transparent liquid glass icons (SVG + PNG).
Usage: python3 tools/make_icons.py <out_dir>
Glyphs are drawn in a 512x512 box: white = symbol, black (#000) = hole cut into the symbol."""
import os, re, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gear import gear, aperture, squircle

S = 512

def play(cx, cy, h, color="#000"):
    """Play triangle whose centroid sits exactly on (cx, cy), with rounded corners."""
    w = h * 0.87
    x0, x1 = cx - w / 3, cx + 2 * w / 3
    return (f'<path fill="{color}" stroke="{color}" stroke-width="16" stroke-linejoin="round" '
            f'd="M{x0:.1f} {cy - h / 2:.1f}L{x1:.1f} {cy:.1f}L{x0:.1f} {cy + h / 2:.1f}Z"/>')

W = 'fill="none" stroke="#fff" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"'
W22 = W.replace('width="30"', 'width="22"')
H = 'fill="none" stroke="#000" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"'
F = 'fill="#fff"'
K = 'fill="#000"'

G = {
 # ---------- system ----------
 "phone": f'<path {F} d="M200 148c-12-6-28-4-38 6l-18 18c-16 16-20 40-10 62 34 76 94 136 170 170 22 10 46 6 62-10l18-18c10-10 12-26 6-38l-20-34c-6-10-20-14-30-8l-38 20c-8 4-18 2-24-4-22-20-42-40-62-62-6-6-8-16-4-24l20-38c6-10 2-24-8-30z"/>',
 "messages": f'<path {F} d="M256 136c-84 0-152 54-152 120 0 34 18 64 46 86l-12 50c-2 8 6 14 14 10l58-30c14 4 30 6 46 6 84 0 152-54 152-122S340 136 256 136z"/><g {K}><circle cx="196" cy="258" r="18"/><circle cx="256" cy="258" r="18"/><circle cx="316" cy="258" r="18"/></g>',
 "contacts": f'<g {F}><circle cx="256" cy="200" r="64"/><path d="M136 372c0-62 54-104 120-104s120 42 120 104c0 10-8 18-18 18H154c-10 0-18-8-18-18z"/></g>',
 "camera": f'<path {F} d="M150 186h36l22-34h96l22 34h36c20 0 36 16 36 36v128c0 20-16 36-36 36H150c-20 0-36-16-36-36V222c0-20 16-36 36-36z"/><circle cx="256" cy="284" r="68" {K}/><circle cx="256" cy="284" r="40" {F}/>',
 "gallery": f'<rect x="120" y="140" width="272" height="232" rx="44" {F}/><path {K} d="M150 346l76-86 56 60 34-34 62 60z"/><circle cx="318" cy="206" r="26" {K}/>',
 "settings": f'<path fill="#fff" fill-rule="evenodd" d="{gear(256,256,132,104,10,48)}"/>',
 "clock": f'<circle cx="256" cy="256" r="132" {F}/><path {H} d="M256 178v84l54 34" stroke-width="26"/>',
 "calendar": f'<rect x="124" y="150" width="264" height="232" rx="44" {F}/><path {H} d="M124 222h264"/><g {F}><rect x="182" y="118" width="28" height="64" rx="14"/><rect x="302" y="118" width="28" height="64" rx="14"/></g><g {K}><circle cx="196" cy="282" r="16"/><circle cx="256" cy="282" r="16"/><circle cx="316" cy="282" r="16"/><circle cx="196" cy="334" r="16"/><circle cx="256" cy="334" r="16"/></g>',
 "calculator": f'<rect x="150" y="118" width="212" height="276" rx="44" {F}/><rect x="184" y="152" width="144" height="54" rx="16" {K}/><g {K}><circle cx="204" cy="252" r="17"/><circle cx="256" cy="252" r="17"/><circle cx="308" cy="252" r="17"/><circle cx="204" cy="304" r="17"/><circle cx="256" cy="304" r="17"/><circle cx="308" cy="304" r="17"/><circle cx="204" cy="352" r="17"/><circle cx="256" cy="352" r="17"/><circle cx="308" cy="352" r="17"/></g>',
 "weather": f'<circle cx="206" cy="196" r="60" {F}/><path {K} d="M180 368c-44 0-80-32-80-72s36-72 80-72c6 0 10 0 14 2 18-38 58-62 102-62 62 0 112 48 112 106v6c24 10 40 32 40 56 0 34-28 62-64 62z" transform="translate(4 -6) scale(1.02)"/><path {F} d="M196 372c-38 0-68-28-68-62s30-62 68-62c4 0 8 0 12 2 16-34 50-56 90-56 54 0 98 42 98 94v4c22 8 36 28 36 50 0 30-26 56-58 56z" transform="translate(0,-12)"/>',
 "files": f'<path {F} d="M124 172c0-20 16-36 36-36h66c12 0 22 4 30 14l18 22h78c20 0 36 16 36 36v134c0 20-16 36-36 36H160c-20 0-36-16-36-36z"/><path {K} d="M124 224h264v14H124z"/>',
 "notes": f'<rect x="146" y="118" width="220" height="276" rx="40" {F}/><path {H} d="M192 192h128M192 250h128M192 308h76"/>',
 "music": f'<path {F} d="M216 168l144-34c10-2 18 6 18 16v190c0 30-28 52-60 52s-52-20-52-42 24-44 56-44c6 0 12 0 16 2V214l-104 24v134c0 30-28 52-60 52s-52-20-52-42 24-44 56-44c6 0 12 0 16 2V186c0-8 6-16 14-18z"/>',
 "browser": f'<circle cx="256" cy="256" r="134" {F}/><path {K} d="M322 190l-38 94-94 38 38-94z"/><circle cx="256" cy="256" r="16" {F}/>',
 "mail": f'<rect x="112" y="156" width="288" height="204" rx="40" {F}/><path {H} d="M140 190l116 86 116-86"/>',
 "maps": f'<path {F} d="M116 172l92-34 96 32 92-34v206l-92 34-96-32-92 34z"/><path {H} d="M208 150v196M304 182v196" stroke-width="16"/>',
 "store": f'<path {F} d="M150 190h212l-14 170c-2 18-16 30-34 30H198c-18 0-32-12-34-30z"/><path {W} d="M206 214v-40c0-28 22-50 50-50s50 22 50 50v40"/>{play(256, 298, 78)}',
 "shopping": f'<path {F} d="M150 190h212l-14 170c-2 18-16 30-34 30H198c-18 0-32-12-34-30z"/><path {W} d="M206 214v-40c0-28 22-50 50-50s50 22 50 50v40"/>',
 "recorder": f'<rect x="208" y="116" width="96" height="180" rx="48" {F}/><path {W} d="M160 254c0 54 42 96 96 96s96-42 96-96M256 350v42"/>',
 "video": f'<rect x="112" y="150" width="288" height="212" rx="48" {F}/>{play(256, 256, 96)}',
 "themes": f'<path {F} d="M256 120c-76 0-138 58-138 132 0 68 54 140 122 140 30 0 36-24 26-42-8-16 0-36 22-36h40c46 0 78-32 78-72 0-68-66-122-150-122z"/><g {K}><circle cx="188" cy="238" r="21"/><circle cx="234" cy="182" r="21"/><circle cx="304" cy="188" r="21"/></g>',
 "wallet": f'<rect x="116" y="156" width="280" height="208" rx="42" {F}/><path {H} d="M116 214h280"/><rect x="300" y="258" width="72" height="46" rx="23" {K}/>',
 "security": f'<path {F} d="M256 114l124 44v90c0 80-52 134-124 154-72-20-124-74-124-154v-90z"/><path {H} d="M204 256l38 38 68-72" stroke-width="28"/>',
 # ---------- categories ----------
 "cloud": f'<path {F} d="M178 370c-46 0-82-34-82-78 0-40 30-72 70-76 12-50 56-86 108-86 60 0 108 46 112 104 34 6 60 34 60 68 0 38-32 68-72 68z"/>',
 "translate": f'<rect x="104" y="124" width="200" height="200" rx="40" {F}/><path {H} d="M162 286l42-112 42 112M176 250h56"/><rect x="232" y="212" width="176" height="176" rx="40" {F}/><path {H} d="M268 262h104M320 246v16M352 262c-10 40-36 70-72 86M290 290c16 26 40 44 66 54" stroke-width="18"/>',
 "keyboard": f'<rect x="100" y="160" width="312" height="192" rx="40" {F}/><g {K}><circle cx="160" cy="216" r="15"/><circle cx="210" cy="216" r="15"/><circle cx="260" cy="216" r="15"/><circle cx="310" cy="216" r="15"/><circle cx="356" cy="216" r="15"/><circle cx="184" cy="262" r="15"/><circle cx="234" cy="262" r="15"/><circle cx="284" cy="262" r="15"/><circle cx="334" cy="262" r="15"/><rect x="186" y="294" width="140" height="28" rx="14"/></g>',
 "videocall": f'<rect x="96" y="166" width="228" height="180" rx="44" {F}/><path {F} d="M340 232l64-40c8-4 16 2 16 10v108c0 8-8 14-16 10l-64-40z"/>',
 "gamepad": f'<path {F} d="M168 170h176c48 0 84 36 92 82l14 82c6 36-34 60-60 36l-46-44H168l-46 44c-26 24-66 0-60-36l14-82c8-46 44-82 92-82z"/><path {H} d="M176 232v56M148 260h56"/><g {K}><circle cx="328" cy="236" r="16"/><circle cx="364" cy="272" r="16"/></g>',
 "tv": f'<rect x="96" y="140" width="320" height="210" rx="40" {F}/><path {W} d="M196 392h120"/>{play(256, 245, 88)}',
 "food": f'<path {F} d="M128 236c0-62 58-104 128-104s128 42 128 104z"/><rect x="116" y="256" width="280" height="36" rx="18" {F}/><path {F} d="M128 312h256v12c0 34-28 60-62 60H190c-34 0-62-26-62-60z"/><g {K}><circle cx="208" cy="186" r="9"/><circle cx="256" cy="172" r="9"/><circle cx="304" cy="186" r="9"/></g>',
 "bank": f'<rect x="100" y="152" width="312" height="208" rx="40" {F}/><path {H} d="M100 212h312" stroke-width="30"/><rect x="140" y="282" width="92" height="30" rx="15" {K}/>',
 "fuel": f'<path {F} d="M150 150c0-20 16-36 36-36h104c20 0 36 16 36 36v240H150z"/><rect x="182" y="148" width="112" height="76" rx="16" {K}/><path {W} d="M326 210l40 34v108c0 16 14 26 26 22 10-4 14-12 14-22V230l-30-40" stroke-width="24"/><rect x="128" y="372" width="220" height="30" rx="15" {F}/>',
 "speed": f'<path {W} d="M128 330a128 128 0 1 1 256 0" stroke-width="34"/><path {W} d="M256 324l64-90" stroke-width="28"/><circle cx="256" cy="326" r="30" {F}/>',
 "scanner": f'<path {W} d="M136 196v-26c0-20 14-34 34-34h26M316 136h26c20 0 34 14 34 34v26M376 316v26c0 20-14 34-34 34h-26M196 376h-26c-20 0-34-14-34-34v-26"/><rect x="196" y="176" width="120" height="160" rx="18" {F}/><path {W} d="M128 256h256" stroke-width="22"/>',
 "health": f'<path {F} d="M256 392C150 324 104 268 104 208c0-50 38-86 84-86 30 0 54 16 68 40 14-24 38-40 68-40 46 0 84 36 84 86 0 60-46 116-152 184z"/><path {H} d="M150 246h48l24-42 34 84 26-56 24 14h56" stroke-width="18"/>',
 "sleep": f'<path {F} d="M300 120c-92 8-164 84-164 176 0 98 80 176 178 176 60 0 112-28 146-72-108 8-190-78-180-178 2-38 8-70 20-102z" transform="translate(-24 -36)"/><path {F} d="M356 156l10 26 26 10-26 10-10 26-10-26-26-10 26-10z"/>',
 "wallpaper": f'<rect x="160" y="104" width="192" height="304" rx="40" {F}/><path {K} d="M182 348l58-74 40 46 28-30 44 58z"/><circle cx="296" cy="190" r="22" {K}/>',
 "ai": f'<path {F} d="M228 112c10 62 46 98 108 108-62 10-98 46-108 108-10-62-46-98-108-108 62-10 98-46 108-108z"/><path {F} d="M340 268c6 36 26 56 62 62-36 6-56 26-62 62-6-36-26-56-62-62 36-6 56-26 62-62z"/>',
 "photoedit": f'<g {W}><path d="M140 176h232M140 256h232M140 336h232"/></g><g {F}><circle cx="320" cy="176" r="30"/><circle cx="200" cy="256" r="30"/><circle cx="292" cy="336" r="30"/></g>',
 "share": f'<path {W} d="M146 220l210 0M300 160l60 60-60 60" stroke-width="32"/><path {W} d="M366 292l-210 0M212 352l-60-60 60-60" stroke-width="32"/>',
 "watch": f'<rect x="164" y="160" width="184" height="192" rx="52" {F}/><path {F} d="M196 166l10-52h100l10 52zM196 346l10 52h100l10-52z"/><path {H} d="M256 206v54l30 22"/>',
 "earbuds": f'<path {F} d="M170 140c40 0 70 30 70 70 0 26-14 48-34 60v104c0 14-12 24-24 24s-24-10-24-24V280c-30-8-54-36-54-70 0-40 30-70 66-70zM342 140c-40 0-70 30-70 70 0 26 14 48 34 60v104c0 14 12 24 24 24s24-10 24-24V280c30-8 54-36 54-70 0-40-30-70-66-70z"/><g {K}><circle cx="172" cy="210" r="22"/><circle cx="340" cy="210" r="22"/></g>',
 "remote": f'<rect x="190" y="100" width="132" height="312" rx="48" {F}/><g {K}><circle cx="256" cy="172" r="30"/><circle cx="228" cy="258" r="14"/><circle cx="284" cy="258" r="14"/><circle cx="228" cy="306" r="14"/><circle cx="284" cy="306" r="14"/></g>',
 "smarthome": f'<path {F} d="M256 112L104 236c-10 8-4 24 8 24h24v108c0 14 12 26 26 26h188c14 0 26-12 26-26V260h24c12 0 18-16 8-24z"/><path {H} d="M206 298c28-28 72-28 100 0M228 330c16-14 40-14 56 0" stroke-width="18"/>',
 "password": f'<circle cx="190" cy="256" r="82" {F}/><circle cx="170" cy="256" r="26" {K}/><path {W} d="M262 256h142M356 256v52M400 256v36" stroke-width="34"/>',
 "radio": f'<rect x="100" y="188" width="312" height="200" rx="40" {F}/><path {W} d="M156 186l170-62" stroke-width="22"/><path fill="none" stroke="#000" stroke-width="26" stroke-linecap="round" stroke-linejoin="round" d="M306 262l26-20v100"/><path {H} d="M144 248h94M144 290h94M144 332h94" stroke-width="16"/>',
 "compass": f'<circle cx="256" cy="256" r="134" {F}/><path {K} d="M256 140l38 116h-76z"/><path fill="#000" opacity=".45" d="M256 372l-38-116h76z"/>',
 "car": f'<path {F} d="M170 158h172c16 0 30 10 36 24l28 70c20 8 34 28 34 50v54c0 14-12 26-26 26h-18v20c0 12-10 22-22 22h-20c-12 0-22-10-22-22v-20H180v20c0 12-10 22-22 22h-20c-12 0-22-10-22-22v-20H98c-14 0-26-12-26-26v-54c0-22 14-42 34-50l28-70c6-14 20-24 36-24z" transform="translate(28 0) scale(.9 1)"/><path {K} d="M176 194h160l20 54H156z" transform="translate(28 0) scale(.9 1)"/><g {K}><circle cx="174" cy="304" r="20"/><circle cx="338" cy="304" r="20"/></g>',
 "simcard": f'<path {F} d="M196 104h116l64 64v200c0 22-18 40-40 40H196c-22 0-40-18-40-40V144c0-22 18-40 40-40z"/><rect x="200" y="236" width="112" height="120" rx="20" {K}/><path {F} d="M216 262h80M216 296h80M216 330h80M256 250v94" stroke="#fff" stroke-width="12"/>',
 "tips": f'<path {F} d="M256 104c-70 0-124 54-124 120 0 42 22 76 52 98 10 8 16 18 16 30v10h112v-10c0-12 6-22 16-30 30-22 52-56 52-98 0-66-54-120-124-120z"/><rect x="204" y="380" width="104" height="30" rx="15" {F}/>',
 "feedback": f'<path {F} d="M256 124c-84 0-152 56-152 124 0 34 18 66 46 88l-12 52c-2 8 6 14 14 10l58-30c14 4 30 6 46 6 84 0 152-56 152-126S340 124 256 124z"/><path {H} d="M222 214c0-20 16-34 34-34s34 14 34 34c0 30-34 30-34 56" stroke-width="22"/><circle cx="256" cy="314" r="15" {K}/>',
 "alert": f'<path {F} d="M228 128c12-22 44-22 56 0l128 226c12 22-4 46-28 46H128c-24 0-40-24-28-46z"/><path {H} d="M256 220v76" stroke-width="30"/><circle cx="256" cy="344" r="17" {K}/>',
 "download": f'<path {W} d="M256 114v176M184 222l72 72 72-72" stroke-width="34"/><path {W} d="M128 310v42c0 22 18 40 40 40h176c22 0 40-18 40-40v-42" stroke-width="34"/>',
 "news": f'<rect x="104" y="128" width="304" height="256" rx="40" {F}/><rect x="140" y="166" width="104" height="90" rx="14" {K}/><path {H} d="M276 174h96M276 214h96M276 254h96M140 298h232M140 338h160" stroke-width="18"/>',
 "briefcase": f'<path {W} d="M202 164v-14c0-16 12-28 28-28h52c16 0 28 12 28 28v14"/><rect x="104" y="164" width="304" height="224" rx="40" {F}/><path {H} d="M104 260h304" stroke-width="18"/><rect x="232" y="242" width="48" height="40" rx="12" {F}/>',
 "code": f'<path {W} d="M196 166l-90 90 90 90M316 166l90 90-90 90" stroke-width="36"/><path {W} d="M284 140l-56 232" stroke-width="30"/>',
 "search": f'<circle cx="230" cy="230" r="104" {F}/><circle cx="230" cy="230" r="62" {K}/><path {W} d="M310 310l86 86" stroke-width="44"/>',
 "monitor": f'<rect x="92" y="122" width="328" height="220" rx="36" {F}/><path {W} d="M256 342v46M188 392h136"/>{play(256, 232, 70)}',
 "compare": f'<rect x="96" y="140" width="320" height="232" rx="40" {F}/><rect x="256" y="160" width="140" height="192" rx="24" {K}/><path {W} d="M256 116v280" stroke-width="22"/>',
 "hourglass": f'<path {F} d="M160 112h192v30c0 52-30 88-66 114 36 26 66 62 66 114v30H160v-30c0-52 30-88 66-114-36-26-66-62-66-114z"/><path {K} d="M196 150h120c-4 34-26 58-60 78-34-20-56-44-60-78zM206 362c6-30 26-50 50-64 24 14 44 34 50 64z"/>',
 "battery": f'<rect x="160" y="132" width="192" height="276" rx="40" {F}/><rect x="216" y="100" width="80" height="44" rx="14" {F}/><path {K} d="M272 168l-64 100h46l-14 100 70-112h-48z"/>',
 "subtitles": f'<rect x="96" y="140" width="320" height="232" rx="44" {F}/><path {H} d="M144 280h90M262 280h106M144 328h150M322 328h46" stroke-width="26"/>',
 "walkie": f'<path {W} d="M196 100v80" stroke-width="22"/><rect x="164" y="168" width="184" height="244" rx="40" {F}/><path {H} d="M206 220h100M206 256h100" stroke-width="16"/><circle cx="256" cy="330" r="36" {K}/>',
 "signal": f'<g {F}><rect x="116" y="304" width="52" height="88" rx="18"/><rect x="196" y="244" width="52" height="148" rx="18"/><rect x="276" y="184" width="52" height="208" rx="18"/><rect x="356" y="120" width="52" height="272" rx="18" opacity=".55"/></g>',
 "assistant": f'<circle cx="256" cy="256" r="134" {F}/><path {H} d="M176 270c20 46 52 62 80 62s60-16 80-62" stroke-width="26"/><g {K}><circle cx="206" cy="210" r="18"/><circle cx="306" cy="210" r="18"/></g>',
 "disc": f'<circle cx="256" cy="256" r="136" {F}/><circle cx="256" cy="256" r="40" {K}/><path {H} d="M190 196a90 90 0 0 1 50-34" stroke-width="16"/>',
 "frame": f'<rect x="168" y="96" width="176" height="320" rx="42" {F}/><rect x="190" y="138" width="132" height="236" rx="18" {K}/><path {W} d="M122 160v-20c0-22 18-40 40-40M390 352v20c0 22-18 40-40 40" stroke-width="18"/>',
 "cast": f'<rect x="112" y="152" width="288" height="212" rx="40" {F}/><path {H} d="M150 316c22 0 40 18 40 40M150 270c48 0 86 38 86 86" stroke-width="20"/><circle cx="156" cy="350" r="12" {K}/>',
 # ---------- own apps ----------
 "lucent": f'<circle cx="256" cy="256" r="136" {F}/>{play(256, 256, 118)}',
 "lyra": f'<path {F} d="M232 144l70-16c10-2 18 6 18 14v40c0 8-6 14-12 16l-50 12v138c0 34-30 58-64 58-30 0-54-20-54-48s28-50 62-50c6 0 12 0 16 2V162c0-8 6-16 14-18z"/><path {W22} d="M318 266c18 18 18 50 0 68M356 236c34 34 34 94 0 128"/>',
 "vitra": f'<rect x="100" y="160" width="312" height="192" rx="40" {F}/><g {K}><rect x="140" y="200" width="36" height="32" rx="10"/><rect x="190" y="200" width="36" height="32" rx="10"/><rect x="240" y="200" width="36" height="32" rx="10"/><rect x="290" y="200" width="36" height="32" rx="10"/><rect x="340" y="200" width="36" height="32" rx="10"/><rect x="164" y="246" width="36" height="32" rx="10"/><rect x="214" y="246" width="36" height="32" rx="10"/><rect x="264" y="246" width="36" height="32" rx="10"/><rect x="314" y="246" width="36" height="32" rx="10"/><rect x="190" y="292" width="132" height="30" rx="12"/></g>',
 "iris": f'<circle cx="256" cy="256" r="136" {F}/><g fill="none" stroke="#000" stroke-width="18" stroke-linecap="round">{aperture(256,256,104)}</g><circle cx="256" cy="256" r="104" fill="none" stroke="#000" stroke-width="14"/>',
 "glassbrowser": f'<circle cx="256" cy="256" r="136" {F}/><g {H} stroke-width="16"><ellipse cx="256" cy="256" rx="54" ry="122"/><path d="M138 216h236M138 296h236M256 134v244"/></g>',
}

from glyphs_more import MORE
G.update(MORE)

def dedupe(glyph):
    """A later stroke-width on the same tag overrides the preset one."""
    def fix(m):
        tag = m.group(0)
        widths = re.findall(r' stroke-width="[^"]*"', tag)
        for w in widths[:-1]:
            tag = tag.replace(w, "", 1)
        return tag
    return re.sub(r"<[^>]+>", fix, glyph)

def shade(hexc, f):
    r, g, b = (int(hexc[i:i + 2], 16) for i in (1, 3, 5))
    if f > 0:
        r, g, b = (round(c + (255 - c) * f) for c in (r, g, b))
    else:
        r, g, b = (round(c * (1 + f)) for c in (r, g, b))
    return f"#{r:02X}{g:02X}{b:02X}"

GLASS = {
    # name: (top colour, top opacity, bottom colour, bottom opacity, grain)
    "clear": ("#C9CED8", .34, "#5A606C", .30, 0),
}

# Pack variants: (glass, veil on the top of the tile, glow strength around the symbol)
VARIANTS = {
    "clear": ("clear", False, 0.0),
    "glow":  ("clear", True, 0.55),
}

def svg(glyph, color=None, glass="clear", veil=False, glow=0.0):
    t1, o1, t2, o2, grain = GLASS[glass]
    VEIL = (f'<rect width="{S}" height="{S}" fill="url(#veil)"/><rect width="{S}" height="{S}" fill="url(#base)"/>') if veil else ""
    GLOW = (f'<g filter="url(#glow)" opacity="{glow}"><rect width="{S}" height="{S}" fill="url(#glyph)" mask="url(#m)"/></g>') if glow else ""
    glyph = dedupe(glyph)
    if color:
        stops = (f'<stop offset="0" stop-color="{shade(color, .35)}"/><stop offset=".55" stop-color="{color}"/>'
                 f'<stop offset="1" stop-color="{shade(color, -.22)}"/>')
    else:
        stops = '<stop offset="0" stop-color="#FFFFFF"/><stop offset=".55" stop-color="#F1F3F6"/><stop offset="1" stop-color="#C4C9D2"/>'
    outer = squircle(S, 10)
    inner = squircle(S, 24)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}">
<defs>
 <linearGradient id="tile" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t1}" stop-opacity="{o1}"/><stop offset="1" stop-color="{t2}" stop-opacity="{o2}"/></linearGradient>
 <filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="7"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 {grain} 0"/></filter>
 <radialGradient id="sheen" cx=".28" cy=".08" r=".9"><stop offset="0" stop-color="#fff" stop-opacity=".30"/><stop offset=".5" stop-color="#fff" stop-opacity=".05"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
 <linearGradient id="rim" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".30"/><stop offset="1" stop-color="#fff" stop-opacity=".22"/></linearGradient>
 <linearGradient id="rimIn" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".35"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity=".25"/></linearGradient>
 <linearGradient id="glyph" x1="0" y1="100" x2="0" y2="412" gradientUnits="userSpaceOnUse">{stops}</linearGradient>
 <mask id="m" maskUnits="userSpaceOnUse" x="0" y="0" width="{S}" height="{S}"><rect width="{S}" height="{S}" fill="#000"/>{glyph}</mask>
 <filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur in="SourceAlpha" stdDeviation="10"/><feOffset dy="10" result="b"/><feFlood flood-color="#000" flood-opacity=".35"/><feComposite in2="b" operator="in"/><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>
 <linearGradient id="veil" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".20"/><stop offset=".24" stop-color="#fff" stop-opacity=".09"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/></linearGradient>
 <linearGradient id="base" x1="0" y1="0" x2="0" y2="1"><stop offset=".72" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".16"/></linearGradient>
 <filter id="glow" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur in="SourceGraphic" stdDeviation="22"/></filter>
 <clipPath id="cl"><path d="{outer}"/></clipPath>
</defs>
<path d="{outer}" fill="url(#tile)"/>
<g clip-path="url(#cl)"><rect width="{S}" height="{S}" filter="url(#grain)"/>{VEIL}<ellipse cx="190" cy="40" rx="300" ry="190" fill="url(#sheen)"/></g>
<path d="{outer}" fill="none" stroke="url(#rim)" stroke-width="4"/>
{GLOW}<g filter="url(#sh)"><rect width="{S}" height="{S}" fill="url(#glyph)" mask="url(#m)"/></g>
</svg>'''

def back_svg(glass="clear", veil=False):
    """Empty glass tile, used by launchers to frame apps the pack has no icon for."""
    return svg("", glass=glass, veil=veil)

def upon_svg():
    """Only the rim, drawn over the framed original icon."""
    outer = squircle(S, 10)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}">
<defs><linearGradient id="rim" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".30"/><stop offset="1" stop-color="#fff" stop-opacity=".22"/></linearGradient></defs>
<path d="{outer}" fill="none" stroke="url(#rim)" stroke-width="4"/></svg>'''

def render(path_svg, path_png, content, px=256):
    open(path_svg, "w").write(content)
    subprocess.run(["rsvg-convert", "-w", str(px), "-h", str(px), path_svg, "-o", path_png], check=True)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    from colors import C, DEFAULT
    for variant, (glass, veil, glow) in VARIANTS.items():
        for style in ("mono", "color"):
            d = f"{out}/{style}_{variant}"
            os.makedirs(f"{d}/svg", exist_ok=True)
            os.makedirs(f"{d}/png", exist_ok=True)
            for name, g in G.items():
                render(f"{d}/svg/{name}.svg", f"{d}/png/{name}.png",
                       svg(g, C.get(name, DEFAULT) if style == "color" else None, glass, veil, glow))
            render(f"{d}/svg/iconback.svg", f"{d}/png/iconback.png", back_svg(glass, veil))
            render(f"{d}/svg/iconupon.svg", f"{d}/png/iconupon.png", upon_svg())
    # iOS Liquid Glass (colour only)
    import ios_style
    d = f"{out}/color_ios"
    os.makedirs(f"{d}/svg", exist_ok=True)
    os.makedirs(f"{d}/png", exist_ok=True)
    for name in G:
        render(f"{d}/svg/{name}.svg", f"{d}/png/{name}.png", ios_style.ios(name))
    render(f"{d}/svg/iconback.svg", f"{d}/png/iconback.png", ios_style.back())
    render(f"{d}/svg/iconupon.svg", f"{d}/png/iconupon.png", ios_style.upon())
    # iOS 26 (layered frosted glass illustrations, colour only)
    import ios26
    d = f"{out}/color_ios26"
    os.makedirs(f"{d}/svg", exist_ok=True)
    os.makedirs(f"{d}/png", exist_ok=True)
    for name in G:
        render(f"{d}/svg/{name}.svg", f"{d}/png/{name}.png", ios26.icon(name).svg())
    render(f"{d}/svg/iconback.svg", f"{d}/png/iconback.png", ios26.back())
    render(f"{d}/svg/iconupon.svg", f"{d}/png/iconupon.png", ios26.upon())
    # iOS 26 Dark (smoky glass)
    d = f"{out}/color_ios26dark"
    os.makedirs(f"{d}/svg", exist_ok=True)
    os.makedirs(f"{d}/png", exist_ok=True)
    for name in G:
        render(f"{d}/svg/{name}.svg", f"{d}/png/{name}.png", ios26.icon(name, dark=True).svg())
    render(f"{d}/svg/iconback.svg", f"{d}/png/iconback.png", ios26.back(dark=True))
    render(f"{d}/svg/iconupon.svg", f"{d}/png/iconupon.png", ios26.upon())
    # iOS 26 Dark Clear (smoky glass, tile 85 % opaque so the wallpaper shows through a little)
    ios26.TILE_ALPHA = 0.85
    d = f"{out}/color_ios26darkclear"
    os.makedirs(f"{d}/svg", exist_ok=True)
    os.makedirs(f"{d}/png", exist_ok=True)
    for name in G:
        render(f"{d}/svg/{name}.svg", f"{d}/png/{name}.png", ios26.icon(name, dark=True).svg())
    render(f"{d}/svg/iconback.svg", f"{d}/png/iconback.png", ios26.back(dark=True))
    render(f"{d}/svg/iconupon.svg", f"{d}/png/iconupon.png", ios26.upon())
    ios26.TILE_ALPHA = 1.0
    print(len(G), "icons")
