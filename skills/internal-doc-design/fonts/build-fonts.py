#!/usr/bin/env python3
"""Rebuild the site's fonts.

heros.woff2, the sans of the shop figure only (holding/fonts/): TeX Gyre Heros regular, trimmed, and
renamed "MMM Heros" because its licence asks that changed copies not keep the name. Source:
texgyreheros-regular.otf (2.004) from https://ctan.org/pkg/tex-gyre-heros (GUST Font License)

pagella.woff2 and pagella-italic.woff2, the serif of the text people read: TeX Gyre Pagella (2.501), a
free Palatino, trimmed and renamed "MMM Pagella" in the same way. Sources: texgyrepagella-regular.otf
and -italic.otf from https://ctan.org/pkg/tex-gyre-pagella (GUST Font License)

sans.woff2, the sans of navigation, labels, dates, topics and part numbers: Gillius ADF regular
(1.009, Arkandis Digital Foundry), a free Gill Sans, trimmed and named "MMM Sans" like the others.
Source: GilliusADF-Regular.otf from https://ctan.org/pkg/gillius (GNU GPL v2 or later, with font
exception)

wordmark.woff, the landing's wordmark, which holding/index.html inlines as base64: the same Gillius ADF,
trimmed to the wordmark's capitals, comma and space. Base64 the result into the landing's @font-face
"Wordmark".

The rest are trimmed to the characters below, keeping kerning and ligatures. Whichever source is in
the download folder gets built. Needs fontTools and brotli (built with 4.69.1 and 1.2.1). Run from
outside the download folder:

    python -I tools/build-fonts.py <download folder> <out folder>
"""
import sys
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

UNICODES = ("U+0020-007E,U+00A0-017F,U+0391-03A1,U+03A3-03C9,U+2010-2011,U+2013-2015,"
            "U+2017-201E,U+2020-2022,U+2025-2027,U+2030,U+2032-2033,U+2039-203A,U+20AC,U+20B9,"
            "U+2190-2193,U+2212,U+2248,U+2260,U+2264-2265")

source, out = Path(sys.argv[1]), Path(sys.argv[2])


def trim(font, name, flavor, features=(), unicodes=UNICODES):
    options = subset.Options()
    options.layout_features = ["kern", "liga", "ccmp", "locl", "mark", "mkmk", *features]
    options.name_IDs = ["*"]
    options.flavor = flavor
    trimmer = subset.Subsetter(options)
    trimmer.populate(unicodes=subset.parse_unicodes(unicodes))
    trimmer.subset(font)
    subset.save_font(font, str(out / name), options)
    print(name)


def renamed(font, family, style=""):
    """A font under our own name, as the TeX Gyre licence asks of changed copies."""
    full = f"{family} {style}".strip()
    postscript = f"{family.replace(' ', '')}-{style or 'Regular'}"
    names = {1: family, 3: postscript, 4: full, 6: postscript, 16: family}
    for record in font["name"].names:
        if record.nameID in names:
            record.string = names[record.nameID]
    if "CFF " in font:
        cff = font["CFF "].cff
        cff.fontNames = [postscript]
        cff.topDictIndex[0].FamilyName = family
        cff.topDictIndex[0].FullName = full
    return font


for file, out_name, family, style in (
    ("texgyreheros-regular.otf", "heros.woff2", "MMM Heros", ""),
    ("texgyrepagella-regular.otf", "pagella.woff2", "MMM Pagella", ""),
    ("texgyrepagella-italic.otf", "pagella-italic.woff2", "MMM Pagella", "Italic"),
    ("GilliusADF-Regular.otf", "sans.woff2", "MMM Sans", ""),
):
    if (source / file).exists():
        # Pagella's dates are set in tabular figures (Gillius has none, and keeps its own)
        trim(renamed(TTFont(source / file), family, style), out_name, "woff2", ["tnum", "lnum"])

gillius = source / "GilliusADF-Regular.otf"
if gillius.exists():
    trim(renamed(TTFont(gillius), "MMM Sans"), "wordmark.woff", "woff", unicodes="U+0020,U+002C,U+0041-005A")
