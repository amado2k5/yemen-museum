"""Cuts the sign after the Prophet's name (U+FDFA), and nothing else, from Scheherazade New 400 into site/fonts/.

    uv run --with fonttools==4.69.1 --with brotli==1.2.1 python3 tools/cut-sign.py

The source and its licence stand in site/fonts/src/scheherazade-new/. The same source gives the same bytes. After it,
`node tools/fonts-manifest.ts` writes the manifest and the styles.
"""
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

FONTS = Path(__file__).resolve().parents[1] / "site" / "fonts"
SIGN = 0xFDFA

font = TTFont(FONTS / "src" / "scheherazade-new" / "scheherazade-new-arabic-400-normal.woff2", recalcTimestamp=False)
options = subset.Options()
# The sign is one drawing: it joins to nothing, so it needs no rule of the script.
options.layout_features = []
options.hinting = False
options.name_IDs = [0, 1, 2, 3, 4, 5, 6, 13, 14]
options.drop_tables += ["DSIG", "FFTM"]
cutter = subset.Subsetter(options)
cutter.populate(unicodes=[SIGN])
cutter.subset(font)
assert set(font.getBestCmap()) == {SIGN}, "the source does not hold the sign"
font.flavor = "woff2"
out = FONTS / "scheherazade-new-sign-400-normal.woff2"
font.save(out)
print(out.name, out.stat().st_size, "bytes")
