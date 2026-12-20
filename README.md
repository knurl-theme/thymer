# Knurl for Thymer

Mid-century modernism for the working desk. A theme for [Thymer](https://thymer.com), in light and dark.

<a href="https://knurl-theme.github.io">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/cobalt-dark.webp">
    <img src="docs/screenshots/cobalt-light.webp" alt="Thymer in Knurl Cobalt">
  </picture>
</a>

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

Edit the files in `src` and run `python3 build.py`. The colors come from the [Knurl palette](https://github.com/knurl-theme/palette), so change them there. GitHub rebuilds the theme from the palette, raises the version and publishes the release.

## License

[MIT](LICENSE). IBM Plex is by IBM, under the [SIL Open Font License](fonts/OFL.txt).
