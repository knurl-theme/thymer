#!/usr/bin/env python3
"""Embed the fonts in src/*.css and write the theme's light.css and dark.css."""
import base64
from pathlib import Path

ROOT = Path(__file__).parent
VARIANT_LIMIT = 256 * 1024  # Thymer's cap per variant; 512 KiB across both

# Thymer asks for 700 in titles, headings and bold. Knurl Sans stops at 525, which reads calmer. It is
# declared as 600 because browsers fake a bold for any font that claims to stop below that.
MAX_WEIGHT = 600

LATIN = "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD"
LATIN_EXT = "U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF"

# IBM Plex Sans and Mono, cut to Latin and to weights 400-525. Their license reserves the name "Plex", so the copies are renamed.
FACES = [
    ("Knurl Sans", "normal", f"100 {MAX_WEIGHT}", "knurl-sans-latin", LATIN),
    ("Knurl Sans", "normal", f"100 {MAX_WEIGHT}", "knurl-sans-latin-ext", LATIN_EXT),
    ("Knurl Sans", "italic", f"100 {MAX_WEIGHT}", "knurl-sans-italic-latin", LATIN),
    ("Knurl Sans", "italic", f"100 {MAX_WEIGHT}", "knurl-sans-italic-latin-ext", LATIN_EXT),
    ("Knurl Mono", "normal", "400", "knurl-mono-latin", LATIN),
    ("Knurl Mono", "normal", "400", "knurl-mono-latin-ext", LATIN_EXT),
    ("Knurl Mono", "normal", f"{MAX_WEIGHT}", "knurl-mono-semibold-latin", LATIN),
    ("Knurl Mono", "italic", "400", "knurl-mono-italic-latin", LATIN),
]


def font_face(family, style, weight, file, unicode_range):
    data = base64.b64encode((ROOT / "fonts" / f"{file}.woff2").read_bytes()).decode()
    return (
        f'@font-face {{\n\tfont-family: "{family}";\n\tfont-style: {style};\n\tfont-weight: {weight};\n'
        f"\tfont-display: swap;\n\tunicode-range: {unicode_range};\n"
        f'\tsrc: url("data:font/woff2;base64,{data}") format("woff2");\n}}\n'
    )


faces = "\n".join(font_face(*face) for face in FACES)
for name in ("light.css", "dark.css"):
    css = (ROOT / "src" / name).read_text() + "\n" + faces
    size = len(css.encode())
    if size > VARIANT_LIMIT:
        raise SystemExit(f"{name} is {size} bytes, over Thymer's {VARIANT_LIMIT} limit")
    (ROOT / name).write_text(css)
    print(f"{name}: {size / 1024:.0f} KiB")
