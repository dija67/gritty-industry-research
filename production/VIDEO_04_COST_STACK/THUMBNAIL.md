# VIDEO 04 — Thumbnail concepts (three ideas, Test & Compare)

**Title:** Why America Can't Build a $175,000 Excavator
**Built from:**
- `BRIEF_v2.md` §2 (research brief, verified);
- `THUMBNAIL_STYLE_GUIDE.md` rules 1–8;
- the video 7 lesson: the rendered tile ran at 2.7% while placed next to real-footage channels.

**The one rule for this video: both machines are photographs.** ChatGPT may extend the background, relight, and add the text. It may **not** draw, redraw or "improve" either machine. If the output changes the machine in any way (cab shape, boom, decals, counterweight, colour), throw it away and do the text in Canva instead (spec under each variant).
**Format:** 1280 × 720, JPG or PNG under 2 MB. Bottom-right corner empty on all three (duration stamp).
**Prices on the tiles** come from one valuation model (Equipbook: SY215C $175,000, Cat 320 $265,000; `VERIFICATION.md` row 1). If you get dated dealer quotes, replace the numbers on B and C with the quotes.

## Step 1: get the photographs (10 minutes)
Save each photograph into `production/VIDEO_04_COST_STACK/thumbnail/` and write where it came from in `thumbnail/SOURCES.md` (page URL + date downloaded).

| File | Where | What to pick |
|---|---|---|
| `SOURCE_cat_320.jpg` | cat.com → Products → Excavators → Medium Excavators → **320** (the standard 320, not 320 GC or 320 GX) → image gallery; or Cat's media/newsroom images for the Next Generation 320 | A daylight jobsite shot, three-quarter front, boom raised or bucket in the dirt, whole machine in frame, largest size available. A hi-vis worker in frame is a bonus (scale) |
| `SOURCE_sany_sy215c.jpg` | sanyamerica.com → Excavators → **SY215C** → gallery; or SANY America's news/media images | Same kind of shot: daylight, three-quarter front, whole machine, largest size |
| (fallback) | A clean frame from video 1's b-roll of either machine | Only if the press image is too small (under 1600 px wide) |

Ideally both photos are in similar light (both sunny, or both overcast), with the camera at a similar height. That matters most for Variant B.

---

## Variant A — negation on one hero (set live first)

### Scene
- **The photograph:** the Cat 320 photo, used as is. The machine fills the **right two-thirds** of the frame, three-quarter front, facing left (flip horizontally only if the photo has no readable text on the machine; Cat lettering must never be mirrored).
- **Background:** whatever the photo has. If the photo is too tight for 16:9, extend the sky and ground to the left only.
- **Light:** bright daylight; lift the shadows slightly. No dramatic grading, no vignette heavier than 10%.

### All text
| Line | Text | Position | Colour | Size | Font | Effects |
|---|---|---|---|---|---|---|
| 1 | CAN'T BUILD IT | top band, left-aligned 4% from the left edge, top at 5% | white #FFFFFF | 21% of frame height | Anton (or Impact), all caps | 6 px black #000000 stroke, soft black drop shadow (offset 4 px, blur 8 px, 60%) |
| 2 | FOR $175K | directly under line 1, left-aligned with it | yellow #FFD400 | 21% of frame height | Anton, all caps | same stroke and shadow |

Both lines sit over sky or background, not over the Cat's yellow paint. If line 2 touches the boom, move both lines down-left or make them 19%. Nothing else on the tile: no arrow, no logo, no flag.

### ChatGPT prompt — Variant A (attach `SOURCE_cat_320.jpg`)
```
Use the attached photograph as the image. This is a real photograph of a Caterpillar 320 excavator. Do not redraw, regenerate, restyle or change the excavator in any way: keep its exact shape, cab, boom, arm, bucket, counterweight, decals, lettering and paint exactly as photographed.

Make it a 16:9 YouTube thumbnail, 1280x720. Place the excavator so it fills the right two-thirds of the frame. If more width is needed, extend only the sky and ground on the left side, matching the photo's light. Make it bright daylight with slightly lifted shadows and high clarity. No vignette.

Add exactly this text, nothing else:
Line 1, top-left, left-aligned about 4% from the left edge, starting about 5% from the top: "CAN'T BUILD IT" in white, ultra-heavy condensed sans (Anton or Impact), all caps, letters about 21% of the image height, thick black outline (6 px) and a soft black drop shadow.
Line 2, directly under line 1, left-aligned: "FOR $175K" in bright yellow (#FFD400), same font, same size, same outline and shadow.
The text sits over the sky/background, not over the machine's yellow paint.

Keep the bottom-right corner free of text and important detail. No other text, no logos added, no arrows, no circles, no flags, no people added, no watermark.
```

### Canva fallback (if ChatGPT changes the machine)
1280 × 720 canvas. Photo as background, cropped so the machine fills the right two-thirds. Two text boxes with the exact specs in the table above (Anton, 150 px each line, white / #FFD400, outline 6 px black, shadow on).

### Check the output
- [ ] The Cat is the photograph: cab, boom, counterweight and "CAT" lettering identical to the source. Lettering not mirrored.
- [ ] Exactly two text lines, spelled exactly "CAN'T BUILD IT" / "FOR $175K".
- [ ] At 168 px wide, both lines are readable and the machine reads as an excavator.
- [ ] Bottom-right corner clear.

---

## Variant B — pair on one ground

### Scene
- **Left:** the SANY SY215C photograph, three-quarter front, facing right, filling the left 45% of the frame.
- **Right:** the Cat 320 photograph, three-quarter front, facing left, filling the right 45%.
- **One ground, no split line:** both machines stand on one continuous jobsite with one ground line, the same size and the same light. This is the "two machines on one ground" device (style guide rule 7). No diagonal, no "VS", no flags.
- **How:** composite in Canva or Photopea (cut each machine out with Background Remover, place both on one jobsite background at the same track height). Then, optionally, ask ChatGPT only to blend the shadows and light (prompt below).

### All text
| Text | Position | Colour | Size | Font | Effects |
|---|---|---|---|---|---|
| $175K | top band, centred over the SANY | white #FFFFFF | 22% of frame height | Anton | 6 px black stroke, drop shadow |
| $265K | top band, centred over the Cat | yellow #FFD400 | 22% of frame height | Anton | same |

**If you'd rather not put model estimates on the tile:** replace both prices with one line, "SAME JOB.", white, centred across the top, 24% of frame height, Anton, 6 px black stroke.

### ChatGPT prompt — Variant B (attach your composite as one image)
```
Use the attached image as the base. It is a composite of two real photographs: a SANY SY215C excavator on the left and a Caterpillar 320 excavator on the right. Do not redraw, regenerate or change either machine in any way: keep their exact shapes, cabs, booms, decals, lettering and paint exactly as in the image.

Only do this: make the ground under both machines one continuous jobsite of compacted brown dirt with a single shared ground line, add matching soft contact shadows under both tracks, and match the light so both machines look like they were photographed together in the same bright daylight. 16:9, 1280x720.

Add exactly this text, nothing else:
Top band, centred over the left machine: "$175K" in white, ultra-heavy condensed sans (Anton or Impact), letters about 22% of the image height, thick black outline (6 px), soft drop shadow.
Top band, centred over the right machine: "$265K" in bright yellow (#FFD400), same font, size, outline and shadow.

No split line, no "VS", no flags, no logos added, no people, no arrows. Keep the bottom-right corner free of text.
```

### Check the output
- [ ] Both machines identical to their photographs; the SANY is on the left under "$175K", the Cat on the right under "$265K".
- [ ] One ground line, same size, same light; no visible seam.
- [ ] At 168 px, both prices are readable.

---

## Variant C — the huge number

### Scene
- **The photograph:** the Cat 320 photo, filling the frame from the centre to the right edge, three-quarter front.
- **Inset:** the SANY SY215C photograph, cut out, small, bottom-left: about 28% of frame width, with a 4 px white border around a rounded rectangle. It is a photo inset, not a drawing.

### All text
| Line | Text | Position | Colour | Size | Font | Effects |
|---|---|---|---|---|---|---|
| 1 | $90,000 | top band, left-aligned 4% from the left, top at 5% | yellow #FFD400 | 24% of frame height | Anton | 6 px black stroke, drop shadow |
| 2 | MORE | directly under line 1, left-aligned | white #FFFFFF | 18% of frame height | Anton | same |

The inset sits under the text on the left, and nothing sits in the bottom-right.

### ChatGPT prompt — Variant C (attach `SOURCE_cat_320.jpg` and `SOURCE_sany_sy215c.jpg`)
```
Use the first attached photograph (a real Caterpillar 320 excavator) as the main image. Do not redraw, regenerate or change the excavator: keep its exact shape, cab, boom, decals, lettering and paint as photographed. Place it so it fills the frame from the centre to the right edge. Extend sky and ground on the left if needed, matching the light. 16:9, 1280x720, bright daylight.

Take the second attached photograph (a real SANY SY215C excavator) unchanged and place it as a small photo inset in the bottom-left: about 28% of the image width, inside a rounded rectangle with a 4 px white border. Do not redraw this machine either.

Add exactly this text, nothing else:
Line 1, top-left, left-aligned about 4% from the left edge, starting about 5% from the top: "$90,000" in bright yellow (#FFD400), ultra-heavy condensed sans (Anton or Impact), letters about 24% of the image height, thick black outline (6 px), soft drop shadow.
Line 2, directly under it, left-aligned: "MORE" in white, same font, letters about 18% of the image height, same outline and shadow.

Keep the bottom-right corner free of text and important detail. No arrows, no circles, no flags, no logos added, no people added.
```

### Check the output
- [ ] Both machines are the photographs, unchanged.
- [ ] "$90,000" and "MORE" exactly; the number is yellow, "MORE" white.
- [ ] At 168 px, "$90,000" reads at a glance.

---

## Test plan
1. **Test & Compare:** A, B, C. If Test & Compare is not available, set A live first.
2. Record impressions and CTR at 4, 12 and 24 hours (`BRIEF.md` §9). Note the exact impressions and CTR at the moment of any swap.
3. Swap only at 24 h, and only if under 4%.
4. Save the final files as `thumbnail/V04_thumb_A_CANT_BUILD.jpg`, `V04_thumb_B_PAIR.jpg` and `V04_thumb_C_90000.jpg`, each with a `_168px.png` check copy. Log the result in `production/THUMBNAIL_LOG.md`.
