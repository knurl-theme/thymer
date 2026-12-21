#!/usr/bin/env python3
"""Fill src/*.css with each accent from palette.json, add the fonts, and write the variants and their manifest entries."""
import base64
import json
import re
from pathlib import Path

ROOT = Path(__file__).parent
TOTAL_LIMIT = 512 * 1024  # Thymer's cap across all variants

# Thymer asks for 700 in titles, headings and bold. Knurl Sans stops at 525, which reads calmer. It is
# declared as 600 because browsers fake a bold for any font that claims to stop below that.
MAX_WEIGHT = 600

LATIN = "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD"
LATIN_EXT = "U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF"

# Knurl Sans is IBM Plex Sans, cut to Latin and to weights 400-525. Its license reserves the name "Plex", so the copy is renamed.
# Knurl Mono is Geist Mono 1.900 (Regular, SemiBold and Italic), unhinted and cut to the same ranges, keeping
# stylistic sets ss02, ss03 and ss08 for src/*.css to turn on:
#   pyftsubset GeistMono-Regular.ttf --unicodes=<LATIN> --layout-features+=ss02,ss03,ss08 --no-hinting --flavor=woff2
# Eight variants leave room to embed only upright text and code. The other fonts load from this repository, at a fixed commit.
FONTS_URL = "https://cdn.jsdelivr.net/gh/knurl-theme/thymer@a2e73f51a7afc32dcb8868c3e6677dcf3f658fab/fonts"
EMBEDDED = {"knurl-sans-latin", "knurl-mono-latin"}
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
    if file in EMBEDDED:
        data = base64.b64encode((ROOT / "fonts" / f"{file}.woff2").read_bytes()).decode()
        url = f"data:font/woff2;base64,{data}"
    else:
        url = f"{FONTS_URL}/{file}.woff2"
    return (
        f'@font-face {{\n\tfont-family: "{family}";\n\tfont-style: {style};\n\tfont-weight: {weight};\n'
        f"\tfont-display: swap;\n\tunicode-range: {unicode_range};\n"
        f'\tsrc: url("{url}") format("woff2");\n}}\n'
    )


palette = json.loads((ROOT / "palette.json").read_text())
grays = {f"gray-{step}": color["hex"] for step, color in palette["gray"].items()}
faces = "\n".join(font_face(*face) for face in FACES)
variants, total = [], 0
for accent, modes in palette["accent"].items():
    for mode, roles in modes.items():
        colors = grays | {role: color["hex"] for role, color in roles.items()}
        css = re.sub(r"\{([a-z0-9-]+)\}", lambda match: colors[match[1]], (ROOT / "src" / f"{mode}.css").read_text())
        css += "\n" + faces
        # Poster takes the ids and files from before there were accents, so installed themes carry on.
        suffix = mode if accent == "poster" else f"{accent}-{mode}"
        (ROOT / f"{suffix}.css").write_text(css)
        total += len(css.encode())
        variants.append(
            {"id": f"knurl-{suffix}", "name": f"Knurl {accent.title()} {mode.title()}", "appearance": mode, "css": f"{suffix}.css"}
        )
if total > TOTAL_LIMIT:
    raise SystemExit(f"{total} bytes is over Thymer's {TOTAL_LIMIT} limit")

manifest_path = ROOT / "thymer-theme.json"
manifest = json.loads(manifest_path.read_text()) | {"variants": variants}
manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
print(f"{len(variants)} variants, {total / 1024:.0f} of {TOTAL_LIMIT // 1024} KiB")
