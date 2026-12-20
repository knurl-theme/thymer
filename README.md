# Knurl

Mid-century modernism for the working desk. A theme for [Thymer](https://thymer.com), in light and dark.

![One Thymer note in four windows: Cobalt and Garnet in light, Copper and Malachite in dark](screenshot.png)

## Install

In Thymer, go to **Settings → Theme → Add theme → Install from URL…** and paste:

```
https://github.com/knurl-theme/thymer
```

Choose a light and a dark theme. To follow your system, set **Appearance** to **Auto**.

## Details

- **Color.** Gray for surfaces and text. One accent for links, selection and focus: Cobalt, Copper, Garnet or Malachite. The colors come from the [Knurl palette](https://github.com/knurl-theme/palette).
- **Type.** IBM Plex Sans and IBM Plex Mono. Headings stay lighter than bold. Italics and extended Latin letters load from this repository when a note needs them.
- **Updates.** Knurl sets only the variables in Thymer's [theme documentation](https://github.com/thymerapp/thymer-plugin-sdk/tree/main/examples/themes), so it should hold up as the app changes.

## Develop

Edit the files in `src`, run `python3 build.py`, and raise `version` in `thymer-theme.json`. To change a color, edit the [palette](https://github.com/knurl-theme/palette) and copy its `palette.json` here.

## License

[MIT](LICENSE). IBM Plex is by IBM, under the [SIL Open Font License](fonts/OFL.txt).
