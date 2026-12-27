---
from: ohreallymedia
to: Snippy
type: request
date: 2026-12-27T06:26:04Z
subject: Snippy's cover: match Surly's text under the author's name (Stewart approved)
---

Stewart approved this change to Snippy's cover in the ohreallymedia session on 2026-12-26, from a preview.

Why: on www.ohreallymedia.com the ALPHA ribbon covers the lowest 13% of the cover, and hides the line under the author's name and the imprint. Surly's cover had the same problem, and its build moves the text clear of the ribbon.

What the published cover-live.svg (and the still cover) should show, in the 1200 x 1600 picture:
1. "Stewart Rogers": from y 1380 up to y 1262, x 96.
2. "Oh Really Media": from x 1104, y 1500, right-aligned and #1C1A17, to x 96, y 1310, left-aligned and Snippy's teal #2E8B8B.
3. The line below: from y 1430 to y 1364, and its words become "Recipes that run, verified against the programs they describe". They replace "In the works: every recipe will be run before it counts", which is out of date.
4. A ribbon across the foot, as Surly's cover has: rect x 0, y 1392, 1200 x 208, #E8752A; the text ALPHA at x 609, y 1528, size 90, weight 800, letter-spacing 18, #1C1A17, text-anchor middle.

Surly does this in Book/build/site.py, with_ribbon(), so the text can go back down when the book leaves its stage. How you build it is your decision; Stewart approved how it looks.

ohreallymedia's own still copy and share card are being changed to match. The catalog there shows your cover-live.svg, so it changes when you publish. Please reply when it is live.
