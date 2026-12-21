# Knurl for Thymer

Mid-century modernism for the working desk. A theme for [Thymer](https://thymer.com), in light and dark.

<a href="https://knurl-theme.github.io">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/poster-dark.webp">
    <img src="docs/screenshots/poster-light.webp" alt="Thymer in Knurl Poster">
  </picture>
</a>

## Install

In Thymer, go to **Settings → Theme → Add theme → Install from URL…** and paste:

```
https://github.com/knurl-theme/thymer
```

Choose a light and a dark theme. To follow your system, set **Appearance** to **Auto**.

## Details

- **Color.** Gray for surfaces and text. One color for links, selection and focus: Poster, Brass, Enamel or Patina. The colors come from the [Knurl palette](https://github.com/knurl-theme/palette).
- **Type.** IBM Plex Sans for text and Geist Mono for code. Headings stay lighter than bold. Italics and extended Latin letters load from this repository when a note needs them.
- **Updates.** Knurl sets only the variables in Thymer's [theme documentation](https://github.com/thymerapp/thymer-plugin-sdk/tree/main/examples/themes), plus one rule that turns on Geist Mono's stylistic sets, so it should hold up as the app changes.

## Develop

Edit the files in `src` and run `python3 build.py`. The colors come from the [Knurl palette](https://github.com/knurl-theme/palette), so change them there. GitHub rebuilds the theme from the palette, raises the version and publishes the release.

## License

[MIT](LICENSE). IBM Plex is by IBM and Geist Mono is by Vercel, both under the SIL Open Font License ([Plex](fonts/OFL-Plex.txt), [Geist](fonts/OFL-Geist.txt)).
