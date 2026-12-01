# Executive Summary — Gritty Industry YouTube Intelligence Project

**Date:** 2026-11-29, updated 2026-12-01 after the second collection pass and owner-approved noise exclusion · **Scope completed:** Stages 1–13, both collection passes. **Evidence base:** 8 YouTube Studio exports; all 40 own videos with public metadata and thumbnails; 218 YouTube search pages (2,098 videos, 1,279 channels); 79 competitor channel listings (67 in the database after excluding 33 out-of-niche channels, 15 priority-A); 1,268 videos with exact public metrics in the video database (1,450 collected, 182 from children's, non-English, broadcast-catalogue and off-niche channels excluded by owner decision, see `data/raw/excluded_channels.json`); 120 videos reverse-engineered (55 in depth); 24 title structures and 10 thumbnail patterns quantified; 32 scored opportunities; 90-day plan. **What was not possible:** transcripts and in-player viewing (IP-blocked from the cloud container); competitor private metrics (never estimated). Conventions: [measured] / [judgement] / [hypothesis].

---

## 1. Why has Gritty Industry declined?
[measured] The channel is four months old. One video (Caterpillar Killer, 6 Aug 2026) took it from zero to 157K views and recruited an audience; three more "X Killer" videos (Deere, Diesel, School Bus) rode the same Browse wave at 30–42K. From mid-September the uploads drifted to consumer tech, civic projects, abstract megamachines and weak rivals (Dyson, Bobcat, trailers), Browse CTR fell from 6–8.7% to 2–4%, impressions followed, and in November uploads stopped (one video). Monthly views: Aug 204K → Sep 138K → Oct 27K → Nov 5.7K. 77.5% of all views came from the home feed; search is 2.4%; "regular viewers" are zero. There was no floor to fall back on.
[judgement] Ranked causes: (1) loss of Browse click-through on off-audience uploads; (2) topic drift away from what the audience was recruited for; (3) fatigue of the one template (five "IN TROUBLE?" thumbnails in five weeks: 3,023 → 674 views); (4) upload collapse; (5) no retention or subscriber engine (26% average viewed; 0.4% subscriber conversion). Not causes: seasonality, geography, thumbnail craft, video length.
[hypothesis] The 157K video's low RPM ($0.82) reflects monetisation switching on mid-spike; the channel's true RPM is nearer $3–5.

## 2. What was previously working?
[measured] Videos naming an iconic American machine brand had 8× the median views (4,665 vs 566) and 4× the impressions of videos without one. The five top videos share one package: an American object the audience recognises on sight + a concrete Chinese challenger + one number ("Costs Half as Much", "Every 4 Minutes", "Already in America"). The audience that produced this is 94% male, 61% aged 45+, from the US, Canada, Australia and the UK. "Killer" was the vehicle, not the engine: the same word on Dyson, Bobcat and a trailer produced 315–828 views.

## 3. What is working in the niche now?
[measured] Across 1,694 recent long-form niche videos, the structures with the highest medians are first-person purchase reveals (86K), "China built the impossible X" (55K), listicles (46K), superlatives (34K) and factory access (28K). The "killer/rival" group medians 6.5K; question-mark titles 2.6K. High-floor channels for Gritty Industry's exact audience use declarative titles with one number and no question marks: Inside China Business (median 89K), BuildWitt (96K), Earthmovers Media (82K), Heavymatic (71K).
[measured] The topic cluster is alive this month: Elliot Harrow (2,560 subs) posted five Cummins/Peterbilt/Kenworth-vs-China videos at 70–158K in ~2 months; Laura Farms' Chinese mini-tractor video hit 1.7M in November; Fortescue, LiuGong North America, Windrose and bauma CHINA 2026 supplied fresh machine news.
[measured] Template burnout within 3–6 uses is universal for small faceless channels (Hidden World Docs, China Next, Technology Future, Machine Eye, TodayMachine, Military Factory — and Gritty Industry).

## 4. Which competitors should be studied most closely?
Priority A (15 channels in `data/competitor_database.json`): **Elliot Harrow** (near-clone, growing now), **Hank Mercer** (dealer-lot and CAT-China stories), **Heavymatic** (brand/engine histories, median 71K), **Earthmovers Media** (single-machine deep dives), **Massive Machina** (showdowns, 568K on 5.5K subs), **Inside China Business** (fact-led, median 89K), **NextGen Manufacturing** and **Military Factory** (impossible-build grammar), **Hidden World Docs** (burnout case), **Snap Shift**, **Tech In Check**, **JEFFSCAVATOR**, **Jack Callahan**, **Roy Harwick**, **Frengen Engineering**.

## 5. Which content categories offer the strongest opportunities?
[judgement from measured groupings] Heavy machinery and commercial vehicles only, always with an American reference point, in six rotating structures: showdowns (Chinese machine vs CAT/Komatsu/Deere), price-gap economics, made/sold-in-America stories, brand history with a China epilogue, natural-experiment case studies, and skeptical verdicts ("the catch"). Ten gaps with evidence and no faceless owner are listed in `reports/competitive_gaps.md`.

## 6. Which subjects should the channel stop pursuing?
Phones, appliances, chips, nuclear, pharma, ships without a machine story, civic "smart city" pieces, politics-forward framing (Xi imagery), generic megaprojects without a US rival, and the literal "X Killer / IN TROUBLE?" template. Each has measured failures on the channel (median 566–1,027 views) and, for the template, both decay and policy exposure (YouTube's July 2026 inauthentic-content rules).

## 7. Which ten videos first?
1. SANY vs Caterpillar excavator showdown (OPP-001, score 88). Production brief uses SANY SY215C vs CAT 320 with prices to be verified before publishing; see `production/VIDEO_01_SANY_vs_CAT/BRIEF.md`
2. Where the other $65,000 goes — the cost stack (OPP-032, 80)
3. The Cummins 5.9 and the licensed Chinese factory that builds more of them (OPP-004, 83)
4. Thousands of Americans are buying $5,000 Chinese excavators — what arrives (OPP-030, 80)
5. SANY took the excavator crown in 2020; CAT just had its best quarter — why both are true (OPP-012, 82)
6. How China sells a $4,000 excavator vs a $36,000 Kubota (OPP-003, 80)
7. Inside the Georgia plant where SANY builds excavators for America (OPP-002, 77)
8. The catch with $5,000 Chinese excavators — what owners report after two years (OPP-007, 72)
9. Brazil let Chinese tractors in — two years later, what happened to Deere (OPP-005, 76)
10. Kenworth is retiring the W900; China's 660-hp road-train truck wants its buyers (OPP-015, 73)
Full packaging, hooks, footage and risks for each are in `reports/content_opportunities.md`.

## 8. What title and thumbnail strategy should the channel adopt?
Titles: declarative, one American reference, one number, 60–80 characters, no question marks, no "killer/shocked/insane/can't believe"; rotate six structures. Thumbnails: photoreal single machine filling the frame (split only for showdowns), American object present, 2–4 declarative words, numbers in pairs, workers for scale, no politician faces, no repeated layout on consecutive uploads, "FULL PROCESS" badge on factory tours. Details and A/B tests: `reports/packaging_intelligence.md`.

## 9. What should the next 30 days look like?
Eight uploads at two per week, alternating heavy and compact subjects, starting with the SANY-vs-CAT showdown and its cost-stack sequel, then the Cummins history, the import-wave documentary, the CAT-lost-and-won story, the $4,000 cost breakdown, the SANY Georgia plant and the first skeptical verdict. Test & Compare on uploads 1, 3 and 5. Day-30 markers: Browse CTR above 6% on four uploads, one upload above 25K first-week impressions, average viewed ≥ 28%. Full 30/60/90 in `reports/90_day_strategy.md`.

## 10. Open items
Owner's transcript batch (`scripts/fetch_transcripts.py`); YPP acceptance date (to confirm the RPM hypothesis); footage sources and permissions; re-score of the backlog against real CTR/impressions after the first new upload; re-run of the pipeline at day 45 and 90.
