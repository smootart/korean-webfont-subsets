# korean-webfont-subsets

Small WOFF2 subsets of open-licensed Korean display fonts, for headlines on the web.

Each weight is split in two. Browsers download only the part a page needs.

- `core`: Latin, digits, symbols and the most common Hangul
- `extended`: less common Hangul

## Fonts

| Folder | CSS family | Weights | License |
| --- | --- | --- | --- |
| `fonts/a2z` | `A2Z Subset` | 700, 800 | [OFL 1.1](fonts/a2z/OFL.txt) |

## Usage

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/smootart/korean-webfont-subsets@1.0.0/fonts/a2z/a2z.css">
```

```css
h1 { font-family: "A2Z Subset", sans-serif; font-weight: 800; }
```

Always pin a version. Released files never change; updates get a new tag.

## Adding a font

```sh
pip install fonttools brotli
python tools/build.py <slug> "<CSS family>" 700=Bold.ttf 800=ExtraBold.ttf
```

Add the font's license file to its folder. If the license reserves the font name, use a different family name.
