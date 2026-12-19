# Knurl

A light and dark theme for [Thymer](https://thymer.com), with neutral grays, the Geist typeface and a single blue accent.

It's named after the fine grip pattern on a metal dial.

![The same Thymer note in Knurl Light and Knurl Dark](screenshot.png)

## Install

1. In Thymer, open **Settings → Theme → Add theme → Install from URL…**
2. Paste this address and click **Load Theme**:

   ```
   https://github.com/campfireshuffle/thymer-knurl
   ```

3. Click **Install and Use**.

To follow your system, pick **Knurl Light** and **Knurl Dark** as your light and dark themes, set **Appearance** to **Auto**, and save.

## What it changes

- **Color:** neutral grays for surfaces and text. Blue is the only accent: it marks links, buttons, selections and focus, plus a few note details such as hashtags and the bar beside a quote.
- **Type:** Geist for the interface and notes, Geist Mono for code. Both are embedded, so they work offline with nothing to install.
- **Shape:** corners are 8px on buttons, 6px on most inputs and 14px on dialogs.

Knurl only sets the variables in Thymer's [theme documentation](https://github.com/thymerapp/thymer-plugin-sdk/tree/main/examples/themes). It has no selectors for Thymer's own elements, so app updates shouldn't break it.

## Develop

Edit `src/light.css` and `src/dark.css`, then run `python3 build.py`. It embeds the fonts and writes the `light.css` and `dark.css` that Thymer loads. Raise `version` in `thymer-theme.json` to publish an update.

## License

[MIT](LICENSE). Geist is by Vercel, under the [SIL Open Font License](fonts/OFL.txt).
