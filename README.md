# GlassIcons

Átlátszó liquid glass ikoncsomag Androidra (Vivo X300 Ultra, OriginOS gyári launcher), szabványos `appfilter.xml` formátumban — Nova, Lawnchair és más launcherek is felismerik.

**Verzió:** 1.11.0 · 133 ikon, minden appnak saját

Amelyik apphoz nincs saját ikon (pl. Facebook, Instagram, YouTube), annak az eredeti ikonja kerül egy üveg lapra — ha a launcher ezt támogatja.

## Nyolc változat
| | Üveg | Üveg + fátyol + glow |
|---|---|---|
| Fehér | GlassIcons | GlassIcons-Glow |
| Színes | GlassIcons-Color | GlassIcons-Color-Glow |

Plusz:
- **GlassIcons-Color-iOS** – iOS Liquid Glass stílus (színes lap, üveg szimbólum)
- **GlassIcons-Color-iOS26** – iOS 26 stílus: rétegzett, matt üveg illusztrációk
- **GlassIcons-Color-iOS26-Dark** – ugyanez sötét módban: grafit lap, füstüveg
- **GlassIcons-Color-iOS26-Dark-Clear** – a füstüveges, 85%-ban átlátszatlan lappal (a háttérkép kicsit átsejlik)

Bármelyik egyszerre telepíthető a többivel, a launcherben választasz közülük.

## Telepítés
1. Az APK a GitHub **Actions** fül → legutóbbi „Build APK” futás → *GlassIcons-apk* alól tölthető le.
2. Telepítés után: Kezdőképernyő beállítások → Ikonstílus / Ikoncsomag → **Glass Icons**.

## Hiányzó appok hozzáadása
1. Nyisd meg a Glass Icons appot → **Hiányzó appok másolása**.
2. Az ismert appoknál az ikon neve már ki van töltve; a sorokat másold be a `tools/mapping.txt`-be (a `?`-eseknél írd be az ikon nevét, ha kell).
3. Futtasd: `python3 tools/build_appfilter.py` (ez újraírja az appfilter.xml-t és a drawable.xml-t).

## Új ikon
Az ikonok a `tools/make_icons.py`-ban vannak SVG-ként (átlátszó üveg lap + fehér szimbólum).
Új ikonhoz adj egy sort a `G` listához; az új appnevet a `tools/hints.txt`-be írd, majd:
```
python3 tools/make_icons.py /tmp/out
cp /tmp/out/png/*.png app/src/main/res/drawable-nodpi/
cp /tmp/out/svg/*.svg icons-svg/
python3 tools/build_appfilter.py
```
(Kell hozzá: `rsvg-convert`.)
