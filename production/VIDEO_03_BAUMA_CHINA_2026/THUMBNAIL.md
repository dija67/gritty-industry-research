# VIDEO 03 — Thumbnail concept (bauma CHINA 2026)

**Layout:** TH-06, a single machine. It must not repeat Video 1's diagonal split or Video 2's lone engine.
**Format:** 1280 × 720 (16:9), JPG, under 2 MB.
**Subject:** SANY's **SKT165Ei**, a cabless, driverless, battery-electric mining truck of the 100-tonne class. It is the cold open of the video and number 3 of the seven.

## Both variants are already made: no ChatGPT needed
The brief says **don't AI-render the truck**, and this audience would notice. So both thumbnails are built from **SANY's real press photo**, with the text set in Anton:

| File | Use |
|---|---|
| `thumbnail/V03_thumb_A_NO_CAB.jpg` | **Variant A: set this as the live thumbnail** |
| `thumbnail/V03_thumb_B_7_MACHINES.jpg` | **Variant B: Test & Compare** |
| `thumbnail/*_168px.png` | What each one looks like at phone/TV-tile size. Both pass the check |
| `thumbnail/SOURCE_sany_press_photo_SKT165Ei.jpg` | The original SANY press photo (PR Newswire, 2699 × 1799). Credit "Image: SANY" in the video and description |
| `thumbnail/make_thumbnail.py` + `Anton-Regular.ttf` | Rebuilds either file: `python3 make_thumbnail.py SOURCE_sany_press_photo_SKT165Ei.jpg out.jpg A` |

**Lessons from Video 2 applied:**
- One read: two short lines that say one idea.
- The hook is the biggest text.
- No coloured text sits on metal of the same colour.
- The machine's own badge ("SANY SKT165Ei") is real, not added.

---

## Variant A — "NO CAB." / "NO DRIVER."

### Scene
- **Subject:** the SKT165Ei from SANY's press photo, side view from the left, as shown at the show.
  - Silver-white body with a black dump body at the back.
  - Ten big wheels with white hubs.
  - The "SANY SKT165Ei" badge on the side.
  - The front (left end) is a smooth silver nose with **no cab and no windows**. That's the whole point.
- **Position:** the truck fills the **right two-thirds** of the frame. Its left end starts about 30% in from the left edge.
- **Background:** the real exhibition hall, darkened. The ceiling and the left side fade to near-black (#0C0C10), so the text sits on dark.
  - A real visitor stands by the back wheels (right side) and gives the scale.
  - SANY's moon-rock props are cropped out.
- **Light:** as photographed. Contrast is lifted slightly.

### All text (nothing else appears)
| # | Text | Position | Colour | Size | Style |
|---|---|---|---|---|---|
| Line 1 | **NO CAB.** | Top-left. Left edge 4% in, top edge 3% down | White **#FFFFFF** | Cap height about 15% of frame height (about 110 px) | Anton (or Bebas Neue / Impact), 5 px black stroke, soft black drop shadow |
| Line 2 | **NO DRIVER.** | Directly under line 1, same left edge, tight line spacing | Yellow **#FFD100** | Same as line 1 | Same |

No logos added, no flags, no faces, no arrows, no question mark. **Bottom-right corner empty** (duration stamp).

## Variant B — "7 MACHINES." / "SHANGHAI, NOV 2026"
Same image, same crop, same darkening.

| # | Text | Position | Colour | Size | Style |
|---|---|---|---|---|---|
| Line 1 | **7 MACHINES.** | Top-left. Left edge 4% in, top edge 3% down | White **#FFFFFF** | Cap height about 15% of frame height | Anton, 5 px black stroke, soft shadow |
| Line 2 | **SHANGHAI, NOV 2026** | Bottom-left. Left edge 4.5% in, bottom about 8% up | Yellow **#FFD100** | Cap height about 6.5% of frame height | Anton, 4 px black stroke |

**One change from the brief:** the brief's "SHANGHAI, LAST WEEK" becomes "SHANGHAI, NOV 2026". The show closed on 27 November, so "last week" would be wrong on the day you publish and every day after.

**What the test measures:** A sells the strangeness of the truck; B sells the number and the place. Whichever wins tells us whether this audience clicks on "what is that?" or on "how many?".

---

## Optional: a version with a hi-vis worker for scale (ChatGPT)
The brief asked for a worker standing at the front wheel. The finished files skip it, because adding a person means AI-editing the photo. If you want to try it, upload `SOURCE_sany_press_photo_SKT165Ei.jpg` to ChatGPT with this prompt:
```
Edit the attached photo. Do not change the truck in any way: keep its exact shape, panels, wheels, colours, the "SANY SKT165Ei" badge and the smooth front end with no cab and no windows. Do not add a cab, windows, mirrors or lights.

1. Crop to 16:9 (1280x720) so the truck fills the right two-thirds of the frame, with its front (the left end) about 30% in from the left edge. Remove the grey moon-rock props.
2. Darken the background: the hall ceiling and the whole left third fade to near-black (#0C0C10). Keep the floor reflection under the truck.
3. Add one construction worker in an orange hi-vis vest, hard hat and work clothes, standing beside the front wheel (the leftmost wheel), facing the truck, seen from the side or from behind so no face shows. Normal adult height, at the correct scale: the real visitor standing near the back wheels in the photo shows how big a person is next to this truck.
4. Text, top-left, over the dark area, in heavy condensed sans-serif capitals (Anton/Impact style), 5 px black outline, soft shadow:
   - "NO CAB." in white, letter height about one-seventh of the image height.
   - Directly below, "NO DRIVER." in yellow (#FFD100), the same size.
Keep the bottom-right corner empty. No other words, logos, flags or arrows.
```
If ChatGPT changes the truck at all (a cab, windows, a different nose, a different number of wheels), **don't use it**. Use the finished file instead.

---

## Check before upload (already done for the finished files)
- [x] The truck is SANY's real photo, not an AI render. Ten wheels, smooth front, no cab, no windows.
- [x] Text is spelt exactly: "NO CAB." and "NO DRIVER." (with the full stops) / "7 MACHINES." and "SHANGHAI, NOV 2026".
- [x] At 168 px wide, "NO CAB. NO DRIVER." and "7 MACHINES." are readable, and the truck still reads as a truck.
- [x] Yellow and white text sit on dark background only; no text touches the silver truck.
- [x] Bottom-right corner is empty.
- [ ] In Studio: set A as the thumbnail, then use Test & Compare with A and B. Log the winner in `THUMBNAIL_LOG.md` at 72 hours.
- [ ] Description and end card: credit "Truck image: SANY".
