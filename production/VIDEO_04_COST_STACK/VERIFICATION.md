# VIDEO 04 — Verification of BRIEF.md (v2), worker, 2026-12-13

Every row of `BRIEF.md` §3 was checked on 2026-12-13 against primary sources where they exist. Equipment World, MachineryTrader, TractorHouse, SCMP and ForConstructionPros refused automated reads (HTTP 403). Construction Briefing is paywalled. For those, the text was taken from search-engine excerpts of the exact URLs and is marked "excerpt". Equipbook, the NBS table, the SANY and Cat PDFs, the 10-K and the HKEX filing were read directly. No access control was bypassed.

## Result in one paragraph
Most of the brief holds, but two things would have been caught in the comments.
- **The Cat 320 is not built in Victoria, Texas.** Victoria built the 320 E-series from 2012 and now builds the 336, 349 and 352. No source names the plant for current US 320s. Caterpillar Japan calls Akashi its excavator "mother plant".
- **The $105,000 gap and the $280,000 Cat price are not supported.** The one source that prices both machines the same way, Equipbook's MSRP model, gives **$175,000 and $265,000: a $90,000 gap**.

Other corrections:
- The steel prices are right, but they come from the October GMK article, not the September one.
- The Hengli figures need narrowing: the 308,300 cylinders were the first half of 2025, and its "half" is of China-made excavators.
- The CMBI 32.7% excavator margin is not in the note. SANY's own filing gives about 34%.
- SANY's showcase automated plants build pile drivers and concrete pumps. Its excavator plant with 500 robots and about 100 workers is in Indonesia.
- The CEO's "we didn't raise our price" is about aftermarket parts.
- The tariff is no longer a range: it is about 50%, settled for video 7.

## Row by row
| Row | Brief said | Finding | Status | Source |
|---|---|---|---|---|
| 1 | SANY ~$175K (Equipbook); Cat $200–280K | Equipbook "MSRP New": 2025 SY215C **$175,000**, 2025 Cat 320 **$265,000** (both read directly, "based on MSRP depreciation model"). No new US SY215C dealer price exists: "call for price" at Company Wrench (OH) and Skid Loaders Plus (WI, lease $2,630/month; excerpt). Cat: Boom & Bucket "$250,500" (undated); a cost guide "$200,000–230,000" base (excerpt); Gregory Poole 320 GC "From $220,311" (older page). The "$250–280K with Grade 3D" figure was not found. New "Cat 320" listings at about $117–118K come from a Shanghai seller; the 320GX at $81–86K are in China. The new SY215C at €69,500 is a Dutch listing | ESTIMATE; gap $90,000 | S16 |
| 2 | Cost split | The page exists and says this (table "Whole-Machine Cost Structure (20t excavator, estimated)", 30 May 2026). The publisher is Beijing Inequality Technology ("Tianxia Gongchang Research"): no author, no sources, an AI-service registration, and it contradicts itself elsewhere. Two broker reports independently put hydraulics first: GF Securities "about 26% of excavator production cost" (2024); Huayuan "about 33%… followed by undercarriage and engine" (2026) | ESTIMATE, weak primary; hydraulics-first corroborated | S1 |
| 3 | China $510 FOB vs US $1,389 EXW | Correct figures, in the 25 Oct 2026 GMK article (period 18 Sep – 16 Oct). The brief's URL is the September article ($515 / $1,328) | VERIFIED, URL fixed | S2 |
| 4 | Steel ceiling | 48,943 lb = 22.2 t × ($1,389 − $510) = about $19,500, as an upper bound | DERIVED | S2, S4 |
| 5 | Hengli 50% global cylinders; 308,300 in 2025; 15% pumps; 10–25% penetration | "50% global" is only in the weak report. Morningstar: over 50% in China, about 30% globally (excerpt). CMBI: 67% in 1H26. **308,300 = 1H 2025** (China Merchants Securities); the full-year 2025 total for all cylinder types is 899,786. 15% in mid/large excavator pumps: CMBI 2023, confirmed. The 10–25% penetration is in the construction-machinery report, not the hydraulics one, which gives >70% under 20 t and 25–30% at 30 t+ | PARTLY; narrowed | S3 |
| 6 | Kawasaki pumps | No primary source | DO NOT STATE | — |
| 7 | SANY specs | Confirmed in the PDF: QSB4.5, 173 hp gross, 48,943 lb, 21'6", 2 × 60 gpm. The sheet labels it "medium excavator" | VERIFIED | S4 |
| 8 | Cat specs | Confirmed in brochure AEXQ4143-02 (12-2026): C4.4, 172 hp net / 174 ISO 14396, 49,800 lb, 22 ft, 113 gpm | VERIFIED | S5 |
| — | "Cat 320 built in Victoria, Texas" | **Contradicted.** Cat's 2018 Victoria brochure: 320 and 336 E-series production began spring 2012; current models "336, 349, 352 F-series", "36 to 52 tons". Heavy Equipment Guide (2018): "builds the 336, 349 and 352". The US 320's plant is not published. Akashi is "the mother plant of the hydraulic excavator", and the 2018 Cat 320/320 GC won a Good Design Award there (Cat Japan brochure, 2025). The 10-K lists Akashi and Xuzhou | CONTRADICTED; hedge as in BRIEF_v2 row 9 | S8, S18 |
| 10 | Labour: no current comparison | Confirmed: there is no official current comparison (BLS China series 2002–2009). For an optional estimate: NBS 2025 manufacturing (urban non-private) ¥113,594 a year, read directly; BLS manufacturing average hourly earnings $37.33, Nov 2026 preliminary (agent-read; BLS refused this session's direct read; re-check before lock) | ESTIMATE (optional) | S21 |
| 11 | SANY automation | Beijing (pile machines): +85% labour productivity, lead time 30 → 7 days (China Daily, WEF). Changsha No. 18 (pump trucks): +98% productivity, −29% unit manufacturing cost (SANY). Indonesia excavator plant: "over 500 robots… only around 100 workers" (SANY official, yidaiyilu.gov.cn); capacity 3,000 a year | VERIFIED; plants relabelled | S6 |
| 12 | SANY 27.7% gross; CMBI 32.7% excavators 1H25 | 27.7% (2025) vs 26.7% (2024), from the HKEX annual results. Revenue RMB 89.70 bn, +14.4%. CMBI 32.7%: **not found** (the note has a 2025E of 32.3%). Filing segment table: excavating machinery gross profit RMB 11.83 bn on RMB 34.54 bn = about 34.2% (2025); about 31.8% (2024) | VERIFIED; excavator % DERIVED from filing | S7 |
| 13 | Cat CI 18.7% (2025), 24.2% (2024) | 10-K states both. Sales $25.060 bn / $25.455 bn; profit $4.675 bn / $6.165 bn. The drop is put down to "unfavorable price realization of $1.136 billion" and manufacturing costs "largely" from tariffs | VERIFIED | S8 |
| 14 | 41 Cat US dealers; SANY 72 / 191 | 10-K: "41 located in the United States and 109 located outside". SANY 72 dealers in 191 locations: Construction Briefing (excerpt). SANY's own releases say "more than 75" / "75+" dealerships | VERIFIED with caveat | S8, S9, S10 |
| 15 | 1,382 vs 149 listings | Same counts in MachineryTrader page titles (excerpt, undated). The crawler-excavator category pages show 1,366 and 171. Re-screenshot on edit day | VERIFIED then | S17 |
| 16 | Tariff "a third to a half" | Settled in video 7 (`VIDEO_07_SUDDENLY_BUYING_MINI/VERIFICATION.md`): HTS 8429.52.10 Free + 25% Section 301 (9903.88.01) + 25% Section 232 on full value from 6 Apr 2026 (Proclamation 11021; 8429 in the 25% derivative tier) ≈ 50%. Proclamation 11032 (effective 8 Jun 2026, to 31 Dec 2027): default 25%, 15% for listed partners, China not named. 9903.05.31 (12.5%, from 24 Jul 2026) is exempted for 232 derivatives under 9903.05.90 (broker to confirm). Proposed Section 301 action FR 2026-24549: 20% general, up to 40%, comments close 5 Jan 2027 | VERIFIED ≈ 50% | S11, S12 |
| 17 | SANY Georgia kit assembly | SANY: first SY215C "completed in July 2019", 100th in June 2020 (The Citizen dates it 24 June), "roughly eight hours" per machine, "fully manufactured right here". SCMP (excerpt): assembled "from broken-down parts". Nothing on 2024–26 output | VERIFIED as of 2020 | S19 |
| 18 | Warranty | Verified in video 1 (SANY 5 yr / 5,000 h; Cat 12 months unlimited hours) | VERIFIED | S13, S14 |
| 19 | May 2026 rises; Cat/Komatsu Q1 | SANY +5% (15 May), LiuGong +5% (20 May), XCMG +3–5% (1 Jun): Caixin plus Everbright (itiger). Cat/Komatsu line: Caixin's own text, but paywalled, and its company profiles are AI-labelled. Cat Q1 2026 results: $356 m favourable price realisation in Construction Industries (excerpt). Komatsu: no primary source | VERIFIED; Komatsu cut | S15, S20 |
| 20 | CEO "we didn't raise our price" | Confirmed (excerpt), but it refers to absorbing tariffs on **aftermarket parts** | VERIFIED, scope narrowed | S9 |
| 21–22 | Resale; comments | Unchanged | — | — |

## Packaging after verification
- **Main title holds:** "$175,000" is the SANY estimate, said as "about".
- **Alt A changed** to "$90,000 More".
- **Thumbnails:**
  - A unchanged;
  - B carries "$175K" and "$265K" (one estimator) and drops to "SAME JOB." if the owner prefers not to put model estimates on the tile;
  - C becomes "$90,000 / MORE".
  
  See `THUMBNAIL.md`.
- **Description:** must not say "the Cat 320 built in Victoria, Texas" (the research draft did).
