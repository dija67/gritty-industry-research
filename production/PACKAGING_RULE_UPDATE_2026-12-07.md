# Packaging rule update, 2026-12-07: the click gate, measured on the channel's own 40 uploads

Owner asked, after video 3's first 16 hours, why there is no breakout after three videos built to the research rules. This note is the arithmetic. Source: `data/own_video_analytics.json` (Studio exports, 40 long-form uploads, 23 Jul to 14 Nov 2026) plus the owner's Studio screenshots for videos 1 to 3.

## 1. What separates the channel's winners from its losers [measured]
Split the 40 uploads by first-batch click-through rate (CTR) and average percentage viewed:

| Group | n | Median views | Median impressions | Uploads ≥30K views |
|---|---|---|---|---|
| CTR ≥5% and ≥27% viewed | 6 | 15,541 | 77,680 | 3 |
| CTR ≥5% only | 14 | 4,541 | 23,784 | 2 |
| ≥27% viewed only | 5 | 531 | 6,758 | 0 |
| Neither | 15 | 808 | 5,487 | 0 |

Correlations across the 40 uploads: CTR against log views 0.58; CTR against log impressions 0.44; percentage viewed against log views −0.07; duration against percentage viewed −0.02.

Every upload that passed 30K views had a CTR of 6.0% or more. No upload with a CTR under 5% passed 2,000 views. Retention on its own moved nothing: the five uploads with good retention and weak CTR medianed 531 views.

**Reading [judgement]:** on this channel, at this size, CTR on the first Browse batch is the gate. Retention decides how far a video goes once it is through the gate; it does not open the gate. The research rules put retention first and packaging second. For this channel that order is wrong, and the three new uploads show it:

| Video | First-batch impressions | Blended CTR | Viewed | Views |
|---|---|---|---|---|
| 1 SANY vs Cat (1 Dec) | ~3.4K by 16h | 2.0–2.5% (11% at 3h on ~100 impressions; 5.7% daily on day 3) | 27% | 581 at 6 days |
| 2 Cummins (3 Dec) | 5.0K by 10.5h | 8.0% → 1.8% as the batch widened | 33–43% (best on channel) | 651 at 4 days |
| 3 bauma (6/7 Dec) | 2.3K by 16h | 3.4% | 18% (3:33) | 245 at 16h |

Video 2 had the best retention the channel has ever recorded and the worst CTR. It got 651 views. That is the retention-only row of the table above, reproduced live.

## 2. What the winning thumbnails have in common [measured, contact sheet in scratchpad `own_thumbs_winners_losers.png`]
The eight uploads with CTR 6.0–8.7% (6 Aug to 16 Sep) all contain: a Chinese flag or red-China cue; the American brand's own machine, recognisable (yellow Cat, green Deere, an F-150, a Peterbilt, a yellow school bus); the Chinese machine facing it; and a two-to-four-word verdict with tension ("END OF CAT?", "IT'S HERE?", "DIESEL IS DONE?"). The October uploads with CTR 2.1–3.2% dropped one or more of those: a farmer and a tractor with no brand, a motor with no brand, a Bobcat nobody fears.

The three new thumbnails: video 1 kept the split but led with prices ("SAME JOB. $175K / $280K"); video 2 was a lone red engine ("AMERICA'S ENGINE", then "BUILT IN CHINA"); video 3 was a lone grey truck ("NO CAB. NO DRIVER."). None shows the American brand's machine. Video 2 is the clean test: the Cummins Killer thumbnail (two engines, flag, "KILLER") got 6.73% CTR on 2 Sep; the lone-engine thumbnail got 1.8% on 3 Dec, same brand, same audience, three months apart.

## 3. Why the October collapse was not the thumbnail formula [measured]
CTR on the same formula fell from 6–8% (Aug–Sep) to 2.7–4.4% (Oct) when (a) the rival brand was weak (Bobcat, trailer, Whirlpool, Dyson, Apple: 2.7–4.4%) and (b) the identical red-vs-yellow composition was reused five times in a month. The formula did not fail; weak brands and repetition did. The 2 Sep Cummins Killer, a strong brand, still got 6.73% in the middle of that run.

## 4. The rule, corrected
Every thumbnail from video 4 on contains all four: (1) the American brand's machine, recognisable at 168 px; (2) the Chinese machine facing or replacing it; (3) a flag or an unmistakable China cue; (4) a two-to-four-word verdict with tension, no "killer / shocked / insane", a question mark allowed on the thumbnail only. Composition rotates so no two consecutive uploads share a layout (left-right, over-under, inset, before-after). Single-machine "clean" thumbnails are retired until the channel has a measured 6%+ CTR on one.

Titles keep the research rules (declarative, one American brand, one number, no question mark): titles were not the problem; the title rules produced the channel's best search and retention outcomes.

## 5. Odds, stated plainly [measured]
- Uploads with CTR ≥6%: 13 of 40; 5 of those 13 passed 30K (38%).
- Uploads with CTR <5%: 20 of 40; 0 passed 2,000.
- Share of all uploads ≥100K: 1 of 40.
Judgement: with the corrected packaging the channel is back to the 1-in-3 chance per upload of a 30K video that it had in August, and roughly the same 1-in-10 to 1-in-20 chance of a 100K one. Without it, the measured chance is zero at any volume.

## 6. Actions
1. Video 3, now: set the worker's Variant B2 ("COMING FOR CAT.", SANY cabless truck and a yellow Cat haul truck on one road) live. Keep A1 and C1 in Test & Compare. If B2 is missing the flag cue, add it before upload.
2. Video 4: Variant C (red SANY and yellow Cat 320 side by side, flag cue, price tags, verdict "$105K MORE") goes live first; the "huge number" and "cutaway" variants run in Test & Compare.
3. Back catalogue: the five strongest subjects get re-thumbnailed to the rule (list to follow).
4. Day-30 review on real CTR per upload; the rule is replaced the moment a single-machine thumbnail measures 6%.
