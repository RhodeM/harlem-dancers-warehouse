# Brand: the “This way up” logo

## The idea
Every crate in a warehouse is stamped with the packing symbol ISO 780 “This way up”: two arrows over a line. We turned it into an **H for Harlem**: two dancers rising from **one floor**.
- It names the place (Warehouse).
- It shows the promise: kids come in and go up, together.
- It echoes the Look A headline: “Seven styles. One floor. Every Saturday.”

The tagline is kept from the current logo: **Where Harlem Meets Dance**.

## Two dialects, one geometry
| | Look A, “The Warehouse” | Look B, “Every Saturday” |
|---|---|---|
| Mark | Hard-edged arrow-H, ink #141414; floor line red #DA2A2F | Rounded pill stems, purple #5A3FB8; arrow tips orange #F2994A and yellow #FFD24A; purple floor |
| Wordmark | HARLEM / DANCER’S / WAREHOUSE in Big Shoulders Display 900. The red floor line runs under both mark and words. | harlem dancer’s / warehouse in Bricolage Grotesque 800, lowercase, tracking -22 |
| Tagline | WHERE HARLEM MEETS DANCE, JetBrains Mono 500, letter-spaced | Where Harlem meets dance, Figtree 700 |
| Reverse | Cream mark on ink. Red floor; gold floor when the background is red. | White mark on purple, with peach and yellow tips |

## Files
Everything is in `brand/`. All SVG text is outlined, so the files don't depend on fonts.

`brand/look-a/`:
- `hdw-a-mark.svg`, `-reverse.svg`, `-on-red.svg`, `-1c.svg`
- `hdw-a-lockup-stacked(.svg|-reverse.svg)`, `hdw-a-lockup-horizontal(.svg|-reverse.svg)`
- `favicon.svg`
- `png/`: favicon-32, apple-touch-icon-180, icon-512, social-avatar-1080 (plus a red version) and 2400px lockups

`brand/look-b/` has the same set.

`brand/work/` holds the generators:
- `mark.py` draws the geometry.
- `build_brand.py` writes the SVG masters.
- `export.py` writes the PNGs.
- `explore*.py` holds the rounds that were rejected.

## Rules
- **Clear space:** keep at least one stem width (20 units on the 120-unit grid) clear on all sides of the mark.
- **Minimum size:**
  - Mark: 16 px, which is the favicon size and has been tested.
  - Horizontal lockup: 160 px wide.
  - Stacked lockup: 120 px wide.
- **Don'ts:**
  - Don't rotate the mark. It has to point up; that's the whole idea.
  - Don't add outlines or shadows.
  - Don't recolor the arrows in Look A.
  - Don't put the B mark on photos without a solid backing.
- **Before filing a trademark:** run a USPTO search. Arrow-H marks exist in other industries.

## Explored and rejected (see `brand/explored-and-rejected.png`)
- **Arched H:** read as a person in a doorway.
- **Hand in hand:** read as restroom or family-services signage.
- **High-five stick figures:** looked like clip art, like the current logo.
- **Crate stencil:** hard to read and felt like a nightclub.
- **Dotted leap:** read as a rainbow or a loading spinner.
