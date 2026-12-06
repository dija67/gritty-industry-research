# VIDEO 03 — Script review (writer's v1 → final)

**Verdict: strong script. Ready to voice after the fixes below.**

What works:
- The structure, cold open and #3 payoff follow the brief exactly.
- Every verdict is spoken and stamped.
- The theatre and tariff wording is careful. Caterpillar appears every 2–3 minutes.
- The fixes are small: two facts were stronger than the sources, a few lines repeated, and some wording needed tightening. No re-write was needed.

**Final:** 2,667 words, ends ≈ 17:32 at 152 wpm. Each countdown item runs 81–90 s (the brief requires 80–100 s). No sentence has 20 or more words.

Files built from it:
- `SCRIPT_TTS_v1.md`: for Minimax.
- `EDIT_SCRIPT_v1.md`: for Claude Code.
- `DESCRIPTION.md`: 4,914 characters, under YouTube's 5,000 limit.

## Facts checked against sources (new this round)
| Claim in the script | Finding | Action |
|---|---|---|
| "Sany's American website does not list it" (SY4000E) | **True.** sanyamerica.com lists 22 excavators, the largest the SY750H (173,063 lb, about 78 t). It has no SY4000E and no mining category. | Kept. The second line now says something new: "The biggest excavator Sany lists in America is a fraction of its size." New source **[S27]**. |
| SKT165Ei "marked sold" on the stand | Hunan Daily (New Hunan), 24 Nov 2026: the stand prototype carried an "已售" (sold) tag. Secondary source. SANY's own releases don't mention it. | Attributed: "according to Chinese press". New source **[S26]**. |
| "Mass production … by mid-2027" | The same article quotes **stand staff** saying "the first half of next year", i.e. H1 2027. It is not a SANY statement. | Changed to "Staff on the stand told the paper mass production could start in the first half of 2027." [S26] |
| MSHA rule covers autonomous vehicles ([NEEDS SOURCE]) | MSHA's surface-mobile-equipment FAQ says the rule applies to autonomous vehicles. | Filled with **[S25]**. Wording: "Federal mine-safety rules for mobile equipment already cover autonomous vehicles." |
| Section 232 "came in June 2026" | Excavators and loaders came under Section 232 in **August 2025** (Federal Register 2025-15819). **June 2026** made it 25% of the full value. | Split into two lines: "Since August 2025…" and "Since June 2026, it adds another twenty-five percent…" [S22] |
| "The rate has moved four times" + "every one came since early 2025" | Counting Aug 2025, there were at least five moves. | "This rate has changed at least four times since early 2025." The second line is cut. |
| #1 rival "a Cat nine-fifty-class loader" | LiuGong has not published the 8128TE's size or rated load, so a 950-class match is our guess. | "Buyers will hold it up against Cat's wheel loaders." On-screen: "Cat wheel loaders (no spec comparison)". |
| "Selling electric loaders here for three years" | First sale 2023, US line launched Aug 2026. "Three years" reads as continuous selling. | "since 2023". |
| XCMG "already runs" 100 driverless trucks | The source says ~100 XCMG trucks work at Yimin. It does not say XCMG operates them. | "about a hundred X-C-M-G driverless trucks already work at a single mine" (theatre chapter); "what X-C-M-G trucks already do at home" (#2). |
| XCMG "already on American dealer lots" | The source says dealer **orders** at CONEXPO 2026, not machines seen on lots. | "already selling to North American dealers, in a small way". |
| Cold open "Second SANY still, front three-quarter" | Only one official SKT165Ei photo exists (side view). | On-screen: a second crop of the same press photo. Never AI-render it. |

## Repeats cut, and sourced facts added to keep each item ≥ 80 s
| Item | Cut (repeat) | Added (sourced) |
|---|---|---|
| #7 LGMG | "With no published payload, there is no spec…" and "Until L-G-M-G publishes the numbers… We will not make one." (the third and fourth times "no payload" was said) | "Built for heavy work in open-pit mines" · ME200 ~193 t · RTH186: LGMG claims more than 40% lower ownership cost (said as LGMG's claim) [S10] |
| #6 LiuGong DE100CE | "That is a big claim for a truck with no published payload." (it repeats the next line) | "Built for large open-pit mines" [S9] |
| #5 LiuGong 9400F | "Komatsu's weight range brackets…" (the card already shows it) · "So the first buyers will be mines willing to take that bet, outside the US." (near-duplicate of the next line) | Fully electronically controlled hydraulics · one of 39 machines on LiuGong's stand · more than 60% of them new products [S9] |
| #4 SANY SY4000E | "Sany has not published enough to go further." | none needed (90 s) |
| Tariffs | "That warranty, plus the tariff, is what a Cat dealer's quote is now up against." (it implied a Cat price comparison we don't have) | "So a buyer now weighs a longer warranty against a tariff on the price." |

## TTS conversions (in `SCRIPT_TTS_v1.md` only)
- **Years:** written as words.
- **Spelling:** metres → meters. "Shang-hai" → Shanghai.
- **Phonetics:**
  - bauma → "bow-mah";
  - Wujiang → "Woo-jyahng";
  - Jiangsu → "Jyahng-soo";
  - Yimin → "Yee-min";
  - Alamtri → "Ah-lahm-tree";
  - CONEXPO → "Con-Expo".
- **Letters:** US / U.S. → "U-S". AI → "A-I". E-i → "E-I".
- **Check:** the build fails if any digit is left in the TTS file. None is.

## Notes for the owner
- **Packaging section of the writer's file is out of date.** Thumbnails are now A1 / B2 / C1 (`THUMBNAIL.md`), not the old A/B photo versions.
- **The "sold" photo:** show the tag only if a credited stand photo actually shows it. Otherwise use the SANY press photo. The narration works either way.
- **Re-time the chapters** from the final audio before publishing. The live deadline is **11 December**.
