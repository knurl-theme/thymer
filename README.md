# Knurl

A theme for [Thymer](https://thymer.com), in light and dark. Neutral grays, Geist, and a single blue.

![The same Thymer note in Knurl Light and Knurl Dark](screenshot.png)

Named for the fine grip cut into a metal dial.

## Install

In Thymer, go to **Settings → Theme → Add theme → Install from URL…** and paste:

```
https://github.com/campfireshuffle/thymer-knurl
```

To follow your system, choose Knurl Light and Knurl Dark, then set **Appearance** to **Auto**.

## Details

- **Color.** Gray for surfaces and text. Blue for links, selection and focus.
- **Type.** Geist and Geist Mono, embedded. Headings stop at semibold.
- **Updates.** Knurl sets only the variables in Thymer's [theme documentation](https://github.com/thymerapp/thymer-plugin-sdk/tree/main/examples/themes), so it should hold up as the app changes.

## Develop

Edit the files in `src`, run `python3 build.py`, and raise `version` in `thymer-theme.json`.

## License

[MIT](LICENSE). Geist is by Vercel, under the [SIL Open Font License](fonts/OFL.txt).
