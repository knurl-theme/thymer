# Knurl

Mid-century modernism for the working desk. A theme for [Thymer](https://thymer.com), in light and dark.

![The same Thymer note in Knurl Light and Knurl Dark](screenshot.png)

## Install

In Thymer, go to **Settings → Theme → Add theme → Install from URL…** and paste:

```
https://github.com/campfireshuffle/thymer-knurl
```

To follow your system, choose Knurl Light and Knurl Dark, then set **Appearance** to **Auto**.

## Details

- **Color.** Gray for surfaces and text. Blue for links, selection and focus.
- **Type.** IBM Plex Sans and IBM Plex Mono, embedded. Headings stay lighter than bold.
- **Updates.** Knurl sets only the variables in Thymer's [theme documentation](https://github.com/thymerapp/thymer-plugin-sdk/tree/main/examples/themes), so it should hold up as the app changes.

## Develop

Edit the files in `src`, run `python3 build.py`, and raise `version` in `thymer-theme.json`.

## License

[MIT](LICENSE). IBM Plex is by IBM, under the [SIL Open Font License](fonts/OFL.txt).
