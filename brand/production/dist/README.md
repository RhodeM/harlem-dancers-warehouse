# HDW logo files: top 5, production set (Dec 5, 2026)

Five candidate logos, each in two colourways:
- **Look A:** near-black, cream and wood.
- **Look B:** ink and stage light.

Rhoden has not picked one yet. Ms. Faye sees a logo only after he picks.

| Folder | Logo | Rank (rubric) |
|---|---|---|
| `spotlight/` | The Spotlight Stage | 1 |
| `gatea/` | The Gate A | 2 |
| `stencil/` | The Stencil | 3 |
| `barre/` | Barre H | 4 |
| `gatesup/` | Gates Up with Ms. Faye | 5 |

## Files in each `<logo>/<A|B>/` folder

| File | Use |
|---|---|
| `hdw-<logo>-<look>-primary.svg` / `.png` | Stacked lockup: THE / HARLEM / DANCER'S WAREHOUSE. Default on light backgrounds. |
| `...-primary-reversed.svg` | The same lockup for dark backgrounds, such as Look A's header and footer or dark stage bands. |
| `...-horizontal.svg` / `.png` | One-line lockup for site headers and email signatures. |
| `...-horizontal-reversed.svg` | One-line lockup for dark headers. |
| `...-wordmark.svg` | HARLEM alone. Never use it without the full name nearby. |
| `...-icon.svg`, `-icon-512.png`, `-icon-180.png`, `-icon-32.png` | Square social avatar, app icon, Apple touch icon and favicon. Platforms crop it to a circle. |
| `...-one-colour.svg` | Ink on paper for embroidery, stamps, screen print and fax. |

## Notes

- **File format.**
  - Text is converted to outlines, so no fonts are needed.
  - Backgrounds are transparent, except the icon, which carries its own tile.
- **Colour rules.**
  - In Look B, yellow is only ever stage light.
  - The barre is wood in both looks.
  - Look A's red stays bright and never goes to crimson.
- **Ms. Faye's silhouette.** It is dark in every version, including reversed and one-colour. This needs Ms. Faye's consent before public use, including the redrawn arm.
- **Small sizes.** At 16 px the figure is not legible in any of the five logos. The 32 px favicon is the smallest size to rely on.
- **Rebuild.** Run `python3 build.py && python3 lockup.py && python3 raster.py` in `brand/production/`.
