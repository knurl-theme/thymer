# Knurl for Thymer

Mid-century modernism for the working desk. A theme for [Thymer](https://thymer.com), in light and dark.

[![Thymer in Knurl Poster, light and dark](https://knurl-theme.github.io/thymer/readme.webp)](https://knurl-theme.github.io/#thymer)

[See all four themes](https://knurl-theme.github.io/#thymer)

## Install

In Thymer, go to **Settings → Theme → Add theme → Install from URL…** and paste:

```
https://github.com/knurl-theme/thymer
```

Choose a light and a dark theme. To follow your system, set **Appearance** to **Auto**.

## Details

- **Color.** Gray for surfaces and text. One color for links, selection and focus: Poster, Brass, Enamel or Patina. The colors come from the [Knurl palette](https://github.com/knurl-theme/palette).
- **Type.** Geist for text and Geist Mono for code. Headings stay lighter than bold. Italics and extended Latin letters load from this repository when a note needs them.
- **Updates.** Knurl sets only the variables in Thymer's [theme documentation](https://github.com/thymerapp/thymer-plugin-sdk/tree/main/examples/themes), so it should hold up as the app changes.

## Develop

Edit the files in `src` and run `python3 build.py`. The colors come from the [Knurl palette](https://github.com/knurl-theme/palette), so change them there. GitHub rebuilds the theme from the palette, raises the version and publishes the release.

## License

[MIT](LICENSE). Geist and Geist Mono are by Vercel, under the [SIL Open Font License](fonts/OFL-Geist.txt).
