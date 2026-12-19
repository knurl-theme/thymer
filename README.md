# Knurl

A quiet, precise theme for [Thymer](https://thymer.com), in light and dark. Neutral surfaces, Geist type, and one blue accent.

It's named after the fine grip pattern on a metal dial.

## Install

1. In Thymer, open **Settings → Theme → Add theme → Install from URL…**
2. Paste `https://github.com/campfireshuffle/thymer-knurl` and click **Load Theme**.
3. Click **Install and Use**.

To follow your system, pick **Knurl Light** and **Knurl Dark** as your light and dark themes, set **Appearance** to **Auto**, and save.

## What it changes

- **Color:** neutral grays for every surface and level of text. Blue appears only on things you can act on or have selected.
- **Type:** Geist for the interface and notes, Geist Mono for code. Both are embedded, so they work offline with nothing to install.
- **Shape:** slightly rounder corners on buttons, inputs and dialogs.

Knurl only sets the variables in Thymer's [theme documentation](https://github.com/thymerapp/thymer-plugin-sdk/tree/main/examples/themes). It has no selectors for Thymer's own elements, so app updates shouldn't break it.

## Develop

Edit `src/light.css` and `src/dark.css`, then run `python3 build.py`. It embeds the fonts and writes the `light.css` and `dark.css` that Thymer loads. Raise `version` in `thymer-theme.json` to publish an update.

## License

[MIT](LICENSE). Geist is by Vercel, under the [SIL Open Font License](fonts/OFL.txt).
