# Packaging Intelligence — Titles and Thumbnails

**Date:** 2026-11-29 · **Data:** `data/title_patterns.json` (24 regex-defined structures with niche medians and own-channel medians), `data/thumbnail_patterns.json` (10 patterns), `research_logs/thumbnail_observations.md`, `data/own_video_analytics.json`. Niche medians are approximate public views over 1,694 recent long-form videos from the search sweep; own-channel numbers are measured.

## 1. What the niche rewards (titles)

| Structure | Recent niche median | ≥100K / n | Own-channel evidence | Verdict for Gritty Industry |
|---|---|---|---|---|
| "I bought it from China — this arrived" | 85.8K | 7/14 | not applicable (faceless) | Document the phenomenon, don't imitate the person |
| "China built the impossible X" | 54.7K | 14/32 | crane/bridge attempts 427–1,420 | Only when X is a machine with a US rival |
| Listicle (Top N) | 45.6K | 30/87 | "7 Chinese Electric Trucks" 4.4K | Sparingly; verdict-led |
| World's biggest / most powerful | 33.7K | 35/98 | "14,000-Ton Crane" 1.4K | Attach a brand contest |
| Inside the factory | 28.2K | 40/108 | "Inside China's Excavator Factory" 7.6K (best Oct video) | Yes, with a US reference (Georgia, Texas) |
| China shocks / terrifies America | 17.9K | 13/50 | not used | No: burnt on small channels, clickbait to 45+ |
| "X years later / here's what happened" | 16.1K | 6/36 | not used | Yes for case studies |
| "How China built/builds X" | 7.4K | 12/40 | "How China Went From Copying Cars" 542 | Only with a price |
| X Killer / rival / out of business | 6.5K | 6/47 | 12 videos, median 6.2K, top 157K, last two 315/828 | Retire the word; keep the mechanism |
| Named US brand (ingredient) | 3.8K | 31/193 | **8× median views with a brand (4,665 vs 566)** | Mandatory ingredient |
| Dollar price (ingredient) | 3.2K | 14/88 | 157K video led with prices in description | Use two prices in contrast |
| "Costs half as much" | 2.9K | 2/11 | 157K (once) | Replace with actual prices |
| Question-mark title | 2.6K | 12/76 | thumbnails only | Drop from titles |

**Finding 1 [measured]:** Gritty Industry's winning titles were assembled from three of the *lowest-median* ingredients in the niche (killer, brand, half-price). They worked because the channel's specific audience recognises CAT/Deere/Cummins on sight (8× effect), not because the structure is strong. That is why copying the structure onto Dyson, Bobcat or a trailer collapsed, and why clones (Digforge, Scale & Steel) sit at 3–9K.

**Finding 2 [measured]:** Declarative titles with one concrete number characterise the high-floor channels (Inside China Business median 89K: "Chinese factories build fire trucks for $400,000 in six weeks. In the US it's $2 million"; BuildWitt median 96K: "Why Is Colorado Building a 22 MILLION TON Rock Wall"; Heavymatic median 71K: "Mack Maxidyne: The Engine That Killed the Twin Stick"). None uses question marks or "shocked".

**Finding 3 [measured]:** Phrase burnout within 3–6 uses is universal for small faceless channels (`reports/competitor_landscape.md` §4). A rotation is required, not a replacement phrase.

## 2. Title rules for Gritty Industry (derived)
1. **Always one American reference the audience knows on sight** — a brand, a model, a place (Georgia, Texas, Iowa), or an institution (fire departments, school districts).
2. **Always one concrete number** after the dash or colon: a price pair, a tonnage, a year count, a percentage with a source.
3. **Declarative, not interrogative.** State the claim; let the thumbnail ask the question if needed.
4. **Rotate among six structures**, never the same structure on consecutive uploads:
   - *Showdown*: "SANY SY500H vs CAT 349 — every number side by side"
   - *Verdict*: "The catch with $5,000 Chinese excavators — what owners report after 2 years"
   - *Place*: "Inside the Georgia plant where SANY builds excavators for America"
   - *History*: "The Cummins 5.9 built America's pickups. China now builds more of them."
   - *Case study*: "Brazil let Chinese tractors in. Two years later, here is what happened to Deere."
   - *Price gap*: "Where the other $65,000 goes: why a SANY costs $75K and a CAT $140K"
5. **Banned words** (data and policy): killer, shocked, shocking, insane, terrify, "America can't believe", "will change everything/forever", destroy/destroying an empire.
6. **Length**: 60–80 characters; front-load the brand or the price so it survives truncation on mobile.

## 3. Thumbnails — what the top of the niche looks like
From the 60 largest recent niche videos (`research_logs/thumbnail_observations.md`): photoreal single scenes dominate; text is absent or 2–4 declarative words; one object fills the frame; workers for scale; split-screens are rare above 1M; politician faces appear only on talking-head/news brands.

From Gritty Industry's 40 (measured CTR): top-5 CTR 6.0–8.7% all with an iconic American object and a stake question; bottom-12 include five Xi-face thumbnails and abstract text; the "IN TROUBLE?" template reused five times decayed from 3,023 to 674 views.

## 4. Thumbnail rules for Gritty Industry
- **One iconic American object** whenever the story touches America (CAT yellow, Deere green, Peterbilt red, school-bus yellow, a dealer lot).
- **Photoreal single-machine framing by default** (TH-02); split-screen only for showdowns (TH-07); crate/driveway for import stories (TH-05); hi-vis worker for scale on mining/loader videos (TH-06).
- **2–4 words, declarative preferred** (TH-03): "CAT CAN'T MATCH THIS", "BUILT IN GEORGIA", "$75K vs $140K", "NO COMPUTER". Question marks only when the stake is concrete ("END OF CAT?" worked; "WHO OWNS THESE?" did not).
- **Numbers in pairs** (TH-04): a lone "14,000 TONS" failed; "$75K vs $140K" carries the story.
- **No politician faces** (TH-08). Flags small or absent (TH-10).
- **Rotation**: no two consecutive uploads with the same layout, colour scheme or text style. Keep a layout log.
- **Reduce the AI-composite look** in favour of photoreal manufacturer/press imagery where licensing permits; keep AI generation for mock-ups and when no still exists.
- **"FULL PROCESS" badge** (TH-09) on factory tours and rebuilds.

## 5. Do patterns behave differently by category? [measured, approximate]
- *Compact equipment / imports*: price-anchored and purchase-reveal structures dominate (JEFFSCAVATOR, HappilyEverHanks, Frengen).
- *Heavy machinery*: brand + model + superlative or showdown (Mega Machines, Massive Machina, Earthmovers).
- *Trucks and engines*: brand history and "coming for Kenworth/Peterbilt" (Heavymatic, Elliot Harrow).
- *Farm equipment*: nostalgia, simplicity, dealer-distrust, overstock (Jack Callahan, Hank Mercer, Roy Harwick, True Machines).
- *Megaprojects*: "how X built the impossible Y" (NextGen, Military Factory) — strong in general, weak on Gritty Industry's audience.
- *Consumer tech*: "could make X obsolete" (The China Reporter, Prime Insights) — strong there, failed on Gritty Industry four times.

## 6. A/B tests worth running in the first 30 days
1. Declarative vs question thumbnail text on the same video (YouTube's Test & Compare).
2. Photoreal press image vs AI composite for a showdown video.
3. Price-pair title vs brand-first title for OPP-001.
Record results in `data/research_history.json`.
