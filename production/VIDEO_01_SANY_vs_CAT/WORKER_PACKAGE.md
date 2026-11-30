# VIDEO 01 — Worker package (script prompt, thumbnail, description, tags, checklist)

**Written by the worker session, 2026-11-30.** Built from `BRIEF.md`, `../SCRIPT_STYLE_GUIDE.md` and `../PRODUCTION_PLAYBOOK.md`. Nothing here overrides those files; where this file adds a fact, the source is given.

## 0. Blocker: the two prices are not verified, and the first check does not support them

The brief says $175,000 (SY215C) and $280,000 (Cat 320) must be verified before the script is locked. A marketplace search on 2026-11-30 (search-result summaries, not opened listings) returned:

| Machine | What the search returned | Source |
|---|---|---|
| New 2026 SANY SY215C / SY215C-9LC | most asking prices about $70,000–77,000; one at $210,000; one at $27,800 (probably an error) | https://www.machinerytrader.com/listings/for-sale/sany/sy215c-9lc/construction-equipment · https://www.machinerytrader.com/listings/for-sale/sany/sy215c/construction-equipment |
| New 2026 Cat 320 / 320GX | about $105,000–118,000 (TractorHouse, MachineryTrader); a 2025 Cat 320 with 979 h at $219,000; a cost blog says $230,000–270,000 new | https://www.tractorhouse.com/listings/new-caterpillar-320-excavators-for-sale/?Category=1031&Manufacturer=CATERPILLAR&ModelGroup=320&Condition=NEW · https://www.machinerytrader.com/listings/for-sale/caterpillar/320gx/excavators/1031 · https://thecostguys.com/business/cat-excavator |

**Judgement:** many low listings appear to be export or broker units (some sellers are in China), and the 320GX and 320GC are cheaper versions than the standard 320. Neither $175,000 nor $280,000 is confirmed. The gap may be close to $100,000, or it may be much smaller.

**What the owner does (most reliable, and good content):**
1. Request a quote on a standard-spec new machine from two US SANY dealers and two US Cat dealers (phone or email): standard 320 (not GX/GC), SY215C, similar bucket, delivered price. "We asked four dealers" is itself a strong on-screen beat.
2. Screenshot two US-dealer listings for each machine with the price and the dealer name visible.
3. Put the four numbers in the brief. Then replace the tokens in the script (see §1) and in the title, thumbnail and description.
4. If the real gap is under about $40,000, tell the research session before recording. The title and the "where does the other $100,000 go" spine need rewriting.

**Cat warranty (fills [S6]):** Caterpillar's standard limited warranty for new earthmoving machines is 12 months, unlimited hours, from delivery to the first user. Minis, skid steers and CTLs get 24 months/2,000 h in the US and Canada; the 320 is not in that group. Sources: Caterpillar limited warranty SELF5754 (via a dealer) https://www.albahar.com/wp-content/uploads/2022/03/Warranty-Machines-SELF5754-00.pdf · Carter Machinery (Cat dealer) https://cartermachinery.com/?p=37029 · compact 24-month exception https://www.cat.com/en_US/news/machine-press-releases/caterpillar-extends-full-machine-warranty-to-24-months-for-compact-equipment.html. Confirm the US 320 terms with the dealer when you request the quote.

## 1. Which model and which instructions to use for the script

- **Model:** Opus (the newest Opus in the claude.ai model picker), with extended thinking on. The job is long-form, rule-dense and source-strict; that is where Opus is stronger. Use Sonnet for quick revisions afterwards (shortening a chapter, rewriting lines for Minimax).
- **Set-up:** create a claude.ai Project named "Gritty Industry scripts". Add as project knowledge `SCRIPT_STYLE_GUIDE.md`, `PRODUCTION_PLAYBOOK.md` and this video's `BRIEF.md`. For each new video, replace only the brief.
- **Do not upload the old teardown JSON.** The style guide replaces it and says so. The teardown's core rules (withhold the subject, spec avalanche, fear and civilisational stakes) are what the electric-motor script followed, and that video held 13.9% viewed, the channel's second-worst. If both files are loaded, the model blends conflicting rules. Everything worth keeping from the teardown (open loops, short hammer lines, the mid-video catch, the next-video foreshadow) is already in the style guide.

### Prompt to paste (first message in the project)

```
You are writing the narration script for Gritty Industry Video 01 (SANY SY215C vs Cat 320).

Follow SCRIPT_STYLE_GUIDE.md exactly; it overrides any other habit you have. Use BRIEF.md for facts, outline, and source tags, and PRODUCTION_PLAYBOOK.md §4 for the format.

Hard requirements:
1. Output a two-column Markdown table per chapter: | Narration (Minimax) | On screen |. Six chapters with the target timestamps from the brief's §4 outline.
2. 2,300–2,900 words of narration in total (about 16–20 min at 145 wpm). Give the word count per chapter and the total at the end.
3. The prices are NOT verified yet. Never write a dollar figure for a new-machine price. Use these tokens everywhere, including the cold open: {SANY_NEW}, {CAT_NEW}, {GAP} (the difference), {SANY_USED_3YR}, {CAT_USED_3YR}. Write sentences that work whatever the final numbers are.
4. Cat standard warranty = 12 months / unlimited hours [S6]. SANY = 5 years / 5,000 hours [S5].
5. Every number carries its [S#] tag from the brief. If you need a fact that is not in the brief (for example bucket capacity, hydraulic flow, fuel burn, SY215C engine), write [NEEDS SOURCE: what] and keep going. Do not invent it. List all of these at the end under "Facts needed from research".
6. Sentence one names both machines and both price tokens. The title claim must be stated in the first 20 seconds and proven on screen (listing screenshots, the spec card) before 3:00.
7. Each chapter ends on an open question that the next chapter answers.
8. Chapter 4 ("the catch") must say plainly where the SANY loses and include one fair paragraph on Caterpillar's real strengths (dealer density, resale, financing, uptime). Attribute the "60% cheaper parts" line to the dealer who made it, or leave it out.
9. Chapter 5 is the only history chapter and gets no more than 3.5 minutes. Do not say "SANY overtook Caterpillar". Say "SANY sold more excavators than Caterpillar worldwide in 2020" [S9].
10. Soft subscribe ask: one sentence, right after the first proof (around 3:00), and nowhere else before the verdict.
11. Banned words and phrases are in style guide rule 13. "Here is the part the brochure leaves out" may be used once.
12. Read-aloud spellings in the narration column: "S-Y two-fifteen-C", "Cat three-twenty", numbers rounded in speech and exact in the On screen column.
13. Verdict: three buyers (large contractor with a Cat fleet, rental house or owner-operator, buyer who sells at 3 years), one sentence of honest uncertainty, one binary comment question, one sentence pointing to the next video.

Before writing, show me a 6-line beat outline (one line per chapter, with its closing question) and wait for my OK.
```

After the draft, paste this follow-up:

```
Now audit your own script against style guide rules 1–14 and playbook §8. Output a table: rule | pass/fail | line that fails | fix. Then output the corrected script.
```

## 2. Title (pick after prices are verified)

Rotation note: the brief puts this video on structure 1 (showdown). Keep the two-price structure; swap in the real figures.
- **Main:** SANY vs Caterpillar: We Compared the {SANY_NEW} Excavator to the {CAT_NEW} One
- **Test & Compare alt:** The SANY SY215C vs the CAT 320 — Every Number, Side by Side
- **Alt B:** What a {SANY_NEW} SANY Gives Up Against a {CAT_NEW} Caterpillar

Check: 60–80 characters, a number or brand in the first 40, no question mark, no banned words.

## 3. Thumbnail

Layout TH-07 (split screen). `data/thumbnail_patterns.json` marks TH-07 as "high saturation within GI; reserve for explicit showdown videos". This is an explicit showdown, so it is allowed, but **Video 02 must use a different layout**. Start a rotation log: `production/THUMBNAIL_LOG.md`, one line per upload.

**Build it with real photos (brief requirement), not AI renders of the machines.** The audience knows what a real Cat 320 looks like; an AI excavator with the wrong boom, cab or counterweight will be called out in the comments.

Steps (Canva or Photoshop, 1280×720):
1. Get a press photo of a red SANY SY215C and one of a yellow Cat 320 (current generation), both three-quarter view with the bucket toward camera. Sources: sanyamerica.com media, cat.com product page or Cat press room.
2. Remove both backgrounds. Flip one if needed so both face the centre.
3. Background: one neutral dirt jobsite (Pexels photo, or generate it with the prompt below). Diagonal split, SANY across the left two-thirds, CAT on the right third.
4. Text: "{SANY_NEW short, e.g. $175K}" in white over the SANY; "{CAT_NEW short}" in CAT yellow (#FFCD11) over the CAT. Each 20–25% of frame height, heavy condensed font (Anton / Bebas Neue / Impact), 6–8 px dark stroke or drop shadow. Nothing else: no flags, no faces, no question mark.
5. Mobile check: shrink to 160 px wide; both prices must be readable.
6. Variant B (Test & Compare): same image, "SAME JOB." top-left in white; the two prices smaller, bottom-left and bottom-right.

**AI prompt, background only** (Midjourney / Higgsfield / ChatGPT image):
```
Photoreal wide shot of an empty American construction site, flat compacted brown dirt pad in the foreground, a shallow trench running left to right, overcast soft daylight, low dust in the air, distant tree line, no machines, no people, no text, no logos, neutral muted colours, slight vignette, 16:9, shot at 35mm eye level, high detail.
```

**AI prompt, full composite** (fallback only, if press photos cannot be cleared; check the machine details by eye before use and do not use it if the boom, cab or counterweight look wrong):
```
Photoreal YouTube thumbnail, 16:9. Diagonal split composition. Left two-thirds: a red-and-black SANY SY215C 20-ton crawler excavator, three-quarter front view, bucket raised toward camera, clean factory paint. Right third: a yellow Caterpillar 320 20-ton crawler excavator, same three-quarter angle, bucket toward camera. Both on the same flat brown dirt jobsite, overcast daylight, matching lighting and scale. Sharp focus, high contrast, slight vignette. Leave clear empty space above each machine for large text. No text, no people, no flags.
```
Add the price text yourself in Canva; image models misspell numbers.

## 4. Description (paste after the prices are in; fix the chapter times to the final edit)

```
Same 20-ton class, same bucket, same jobsite. The SANY SY215C lists at about {SANY_NEW}. The Cat 320 lists at about {CAT_NEW}. This is every number side by side — power, weight, dig depth, warranty, dealer support, parts, resale — and where the other {GAP} actually goes.

What we compare:
• Engine, horsepower and operating weight (spec sheets) [S1][S2]
• Dealer prices, new and used [S3][S4]
• Warranty: SANY's 5 years/5,000 hours vs Cat's standard 12 months/unlimited hours [S5][S6]
• Dealer network, parts pricing claims and service response [S7]
• Resale after 3 years [S8]
• Who should buy which — contractor, rental fleet, owner-operator

Chapters
0:00 Two machines, one job
0:35 Who buys a 20-ton excavator
3:00 The numbers: engine, weight, reach, price
9:00 The catch: parts, support, resale
12:30 How SANY got here
16:00 Verdict

Sources
[S1] SANY SY215C specs — https://www.forconstructionpros.com/equipment/fleet-maintenance/hybrid-engines/product/22905731/sany-america-inc-sy215c
[S2] Cat 320 specs — {ADD the cat.com 320 page used for the spec card; the brief's link is the 349 page}
[S3] SY215C dealer listings/quotes — {ADD 2 URLs}
[S4] Cat 320 dealer listings/quotes — {ADD 2 URLs}; EDA sales rank: https://www.equipmentworld.com/construction-equipment/heavy-equipment/excavators/article/15834344/excavator-buyers-guide-2026
[S5] SANY warranty — https://sanyamerica.com/warranty
[S6] Caterpillar limited warranty, new machines — https://cartermachinery.com/?p=37029
[S7] SANY America support — https://sanyamerica.com/support/
[S8] Used listings, hour-matched — {ADD 2 per machine}
[S9] SANY led global excavator unit sales in 2020 — https://www.chinadaily.com.cn/a/202106/03/WS60b833caa31024ad0bac3529.html
[S10] Yellow Table 2026 — https://www.equipmentworld.com/market-pulse/article/15827092/worlds-largest-construction-equipment-manufacturers-in-2025
[S11] Caterpillar Q3 2026 results — https://www.caterpillar.com/en/news/corporate-press-releases/h/3q26-results-caterpillar-inc.html

What colour is the excavator on your nearest jobsite — and would you run the other one?
```

Note: the brief's [S2] link (`.../large-excavators/127120.html`) is the **Cat 349** page. The 320 is listed under medium excavators on cat.com (for example https://www.cat.com/en_US/products/new/equipment/excavators/medium-excavators/126532.html — confirm it is the current 320 before citing).

## 5. Tags (15)
SANY SY215C, Cat 320, Caterpillar 320, SANY vs Caterpillar, SANY vs CAT, Chinese excavator, SANY America, excavator comparison, 20 ton excavator, excavator price, new excavator cost, Caterpillar excavator, heavy equipment, construction equipment 2026, excavator review

## 6. Order of work
1. Dealer quotes and listings (§0). Fill the brief's price rows and [S3][S4][S8].
2. Script in the claude.ai Project (§1), then the self-audit prompt.
3. Send the "Facts needed from research" list back to the research session; cut anything that cannot be sourced.
4. Replace the tokens with the real numbers. Generate Minimax voice per paragraph; check "S-Y two-fifteen-C" and "Cat three-twenty".
5. Edit per playbook §5–6 and brief §5–6 (spec card on screen for the whole of chapter 3; never show a 349 or 336 while saying "320").
6. Thumbnail A and B (§3), title, description, tags. Run playbook §8.
7. After 7 days, log the numbers in `data/research_history.json` (playbook §10).

## 7. What to expect on retention (honest)
No script guarantees retention. What the data supports: the channel's best videos held 26–29% viewed, and the best-retained formats were direct comparisons and narrative histories. The style guide is built from those measurements. The failure modes it removes (withholding, hype, no stakes) are the measured causes of the 12–16% videos. A realistic target for this video is 25%+ viewed, with the first big drop after the 3:00 proof rather than before it. Packaging carries equal weight: the fire-truck script retained 24.6% and still got only 822 impressions.
