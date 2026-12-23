# Rebuilding the brand files

You only need this if the wordmark or the font changes.

## Font subset

```sh
pip install fonttools brotli
curl -LO "https://github.com/google/fonts/raw/main/ofl/overpass/Overpass%5Bwght%5D.ttf"
fonttools varLib.instancer "Overpass[wght].ttf" wght=400:800 -o ovp-400-800.ttf
pyftsubset ovp-400-800.ttf \
  --unicodes="U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+2074,U+20AC,U+2122,U+2190-2193,U+2212,U+2215,U+FEFF,U+FFFD" \
  --layout-features='*' --flavor=woff2 --output-file=overpass-variable-latin.woff2
# Overpass marks the middle dot as a combining mark, so browsers collapse it into the
# following space. Re-class it as a base glyph:
python3 -c "
from fontTools.ttLib import TTFont
f = TTFont('overpass-variable-latin.woff2')
f['GDEF'].table.GlyphClassDef.classDefs['periodcentered'] = 1
f.flavor = 'woff2'; f.save('overpass-variable-latin.woff2')"
```

Copy the result to `/fonts/`.

## Wordmark

```sh
fonttools varLib.instancer "Overpass[wght].ttf" wght=600 -o ovp-600.ttf
python3 make_wordmark.py ovp-600.ttf > wordmark-paths.json
```

The JSON holds the glyph paths and the box size. The SVGs in `/assets/brand/` and the inline `<svg class="wm">` in each page are built from it (outline stroke 8 units, inset 4).
