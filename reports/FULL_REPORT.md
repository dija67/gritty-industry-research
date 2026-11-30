# Gritty Industry — Full YouTube Intelligence Report

**Compiled:** 2026-11-30 from the research database in this repository (first pass completed 2026-11-29). Scores in the opportunity sections are out of 100 on the rubric defined in `data/content_opportunities.json`; they are evidence-constrained analyst judgement, not view predictions. Conventions: [measured] = Studio export or public YouTube count; [judgement] = analyst interpretation; [hypothesis] = needs confirmation.

## Contents

1. Executive Summary
2. Channel Diagnosis
3. Competitor Landscape
4. Outlier Analysis
5. Winning Video Patterns
6. Packaging Intelligence (Titles and Thumbnails)
7. Competitive Gaps
8. Content Opportunities (32 scored)
9. Production Feasibility
10. 90-Day Strategy
11. Limitations
12. Environment Readiness and Method

## The first 10 videos (publishing order, score out of 100)

| Order | ID | Score | Title |
|---|---|---|---|
| 1 | OPP-001 | 88 | SANY vs Caterpillar: We Compared the $75,000 Excavator to the $140,000 One |
| 2 | OPP-032 | 80 | Where the Other $65,000 Goes: Why a SANY Costs $75K and a CAT Costs $140K |
| 3 | OPP-004 | 83 | The Cummins 5.9 Built America's Pickups. China Now Builds More of Them Than Cummins Does. |
| 4 | OPP-030 | 80 | Thousands of Americans Are Buying $5,000 Chinese Excavators. Here Is What Actually Arrives. |
| 5 | OPP-012 | 82 | SANY Took the Excavator Crown From Caterpillar in 2020. CAT Just Had Its Best Quarter Ever. Here Is Why. |
| 6 | OPP-003 | 80 | How China Sells a $4,000 Excavator — the Real Cost Breakdown vs a $36,000 Kubota |
| 7 | OPP-002 | 77 | Inside the Georgia Plant Where China's SANY Builds Excavators for America |
| 8 | OPP-007 | 72 | The Catch With $5,000 Chinese Excavators — What Owners Report After 2 Years |
| 9 | OPP-005 | 76 | Brazil Let Chinese Tractors In. Two Years Later, Here Is What Happened to John Deere. |
| 10 | OPP-015 | 73 | Kenworth Is Retiring the W900. China's 660-HP Road-Train Truck Wants Its Buyers. |

CSV versions: `reports/first_10_videos.csv` (these ten, with all score components, alternative titles, thumbnail, hook, comparables) and `reports/content_opportunities_all_32.csv` (all 32).



---

# 1. Executive Summary

## Executive Summary — Gritty Industry YouTube Intelligence Project

**Date:** 2026-11-29 · **Scope completed:** Stages 1–13 (first pass). **Evidence base:** 8 YouTube Studio exports; all 40 own videos with public metadata and thumbnails; 218 YouTube search pages (2,098 videos, 1,279 channels); 79 competitor channel listings (78 in the database, 15 priority-A); 500 videos with exact public metrics in the video database (1,450 selected; 950 queued for a second pass); 90 videos reverse-engineered (57 in depth); 24 title structures and 10 thumbnail patterns quantified; 32 scored opportunities; 90-day plan. **What was not possible:** transcripts and in-player viewing (IP-blocked from the cloud container); competitor private metrics (never estimated). Conventions: [measured] / [judgement] / [hypothesis].

---

### 1. Why has Gritty Industry declined?
[measured] The channel is four months old. One video (Caterpillar Killer, 6 Aug 2026) took it from zero to 157K views and recruited an audience; three more "X Killer" videos (Deere, Diesel, School Bus) rode the same Browse wave at 30–42K. From mid-September the uploads drifted to consumer tech, civic projects, abstract megamachines and weak rivals (Dyson, Bobcat, trailers), Browse CTR fell from 6–8.7% to 2–4%, impressions followed, and in November uploads stopped (one video). Monthly views: Aug 204K → Sep 138K → Oct 27K → Nov 5.7K. 77.5% of all views came from the home feed; search is 2.4%; "regular viewers" are zero. There was no floor to fall back on.
[judgement] Ranked causes: (1) loss of Browse click-through on off-audience uploads; (2) topic drift away from what the audience was recruited for; (3) fatigue of the one template (five "IN TROUBLE?" thumbnails in five weeks: 3,023 → 674 views); (4) upload collapse; (5) no retention or subscriber engine (26% average viewed; 0.4% subscriber conversion). Not causes: seasonality, geography, thumbnail craft, video length.
[hypothesis] The 157K video's low RPM ($0.82) reflects monetisation switching on mid-spike; the channel's true RPM is nearer $3–5.

### 2. What was previously working?
[measured] Videos naming an iconic American machine brand had 8× the median views (4,665 vs 566) and 4× the impressions of videos without one. The five top videos share one package: an American object the audience recognises on sight + a concrete Chinese challenger + one number ("Costs Half as Much", "Every 4 Minutes", "Already in America"). The audience that produced this is 94% male, 61% aged 45+, from the US, Canada, Australia and the UK. "Killer" was the vehicle, not the engine: the same word on Dyson, Bobcat and a trailer produced 315–828 views.

### 3. What is working in the niche now?
[measured] Across 1,694 recent long-form niche videos, the structures with the highest medians are first-person purchase reveals (86K), "China built the impossible X" (55K), listicles (46K), superlatives (34K) and factory access (28K). The "killer/rival" group medians 6.5K; question-mark titles 2.6K. High-floor channels for Gritty Industry's exact audience use declarative titles with one number and no question marks: Inside China Business (median 89K), BuildWitt (96K), Earthmovers Media (82K), Heavymatic (71K).
[measured] The topic cluster is alive this month: Elliot Harrow (2,560 subs) posted five Cummins/Peterbilt/Kenworth-vs-China videos at 70–158K in ~2 months; Laura Farms' Chinese mini-tractor video hit 1.7M in November; Fortescue, LiuGong North America, Windrose and bauma CHINA 2026 supplied fresh machine news.
[measured] Template burnout within 3–6 uses is universal for small faceless channels (Hidden World Docs, China Next, Technology Future, Machine Eye, TodayMachine, Military Factory — and Gritty Industry).

### 4. Which competitors should be studied most closely?
Priority A (15 channels in `data/competitor_database.json`): **Elliot Harrow** (near-clone, growing now), **Hank Mercer** (dealer-lot and CAT-China stories), **Heavymatic** (brand/engine histories, median 71K), **Earthmovers Media** (single-machine deep dives), **Massive Machina** (showdowns, 568K on 5.5K subs), **Inside China Business** (fact-led, median 89K), **NextGen Manufacturing** and **Military Factory** (impossible-build grammar), **Hidden World Docs** (burnout case), **Snap Shift**, **Tech In Check**, **JEFFSCAVATOR**, **Jack Callahan**, **Roy Harwick**, **Frengen Engineering**.

### 5. Which content categories offer the strongest opportunities?
[judgement from measured groupings] Heavy machinery and commercial vehicles only, always with an American reference point, in six rotating structures: showdowns (Chinese machine vs CAT/Komatsu/Deere), price-gap economics, made/sold-in-America stories, brand history with a China epilogue, natural-experiment case studies, and skeptical verdicts ("the catch"). Ten gaps with evidence and no faceless owner are listed in `reports/competitive_gaps.md`.

### 6. Which subjects should the channel stop pursuing?
Phones, appliances, chips, nuclear, pharma, ships without a machine story, civic "smart city" pieces, politics-forward framing (Xi imagery), generic megaprojects without a US rival, and the literal "X Killer / IN TROUBLE?" template. Each has measured failures on the channel (median 566–1,027 views) and, for the template, both decay and policy exposure (YouTube's July 2026 inauthentic-content rules).

### 7. Which ten videos first?
1. SANY vs Caterpillar: the $75,000 excavator vs the $140,000 one (OPP-001, score 88)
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

### 8. What title and thumbnail strategy should the channel adopt?
Titles: declarative, one American reference, one number, 60–80 characters, no question marks, no "killer/shocked/insane/can't believe"; rotate six structures. Thumbnails: photoreal single machine filling the frame (split only for showdowns), American object present, 2–4 declarative words, numbers in pairs, workers for scale, no politician faces, no repeated layout on consecutive uploads, "FULL PROCESS" badge on factory tours. Details and A/B tests: `reports/packaging_intelligence.md`.

### 9. What should the next 30 days look like?
Eight uploads at two per week, alternating heavy and compact subjects, starting with the SANY-vs-CAT showdown and its cost-stack sequel, then the Cummins history, the import-wave documentary, the CAT-lost-and-won story, the $4,000 cost breakdown, the SANY Georgia plant and the first skeptical verdict. Test & Compare on uploads 1, 3 and 5. Day-30 markers: Browse CTR above 6% on four uploads, one upload above 25K first-week impressions, average viewed ≥ 28%. Full 30/60/90 in `reports/90_day_strategy.md`.

### 10. Open items
Owner's transcript batch (`scripts/fetch_transcripts.py`); YPP acceptance date (to confirm the RPM hypothesis); footage sources and permissions; second-pass collection of the 950 queued videos; re-run of the pipeline at day 45 and 90.



---

# 2. Channel Diagnosis

## Channel Diagnosis — Gritty Industry

**Date:** 2026-11-29 · **Evidence:** YouTube Studio exports (Content, Traffic source, Geography, Age, Gender, New/Returning, Watch behaviour), public metadata and thumbnails for all 40 videos (`data/own_video_analytics.json`, `data/channel_profile.json`, `input/thumbnails/`).
**Convention:** statements marked **[measured]** come from first-party or public data; **[judgement]** is analyst interpretation; **[hypothesis]** needs more evidence.

---

### 1. The short version

Gritty Industry is not an old channel that faded. It is a four-month-old channel that had one algorithmic break-out (6 August 2026), rode it for six weeks, and then lost Browse distribution when its subsequent uploads stopped earning clicks from the audience that break-out had defined. In November the owner also stopped uploading (one video). Both things happened together.

| Month | Uploads | Views | Browse views | Suggested views |
|---|---|---|---|---|
| Jul 2026 | 5 | 304 | 60 | 211 |
| Aug 2026 | 10 | 203,843 | 148,341 | 46,393 |
| Sep 2026 | 12 | 138,004 | 118,249 | 12,601 |
| Oct 2026 | 12 | 27,385 | 20,719 | 3,032 |
| Nov 2026 (to 27th) | 1 | 5,707 | 3,348 | 261 |

**[measured]** 77.5% of lifetime views came from Browse (home feed), 16.7% from Suggested, 2.4% from Search. The channel lives or dies on the home-feed recommender. It has essentially no search business and no subscriber base to fall back on (1,490 subscribers; "regular viewers" = 0; 96% of views from new viewers).

---

### 2. What was working (evidence)

**[measured]** Five videos account for 300,783 of 374,827 views (80%). Four of the five are "China Built a ___ Killer" videos naming an iconic American machine brand or vehicle; the fifth is "China Built a City That Doesn't Need Garbage Trucks".

| Rank | Video | Views | Impressions | CTR | AVD | % viewed |
|---|---|---|---|---|---|---|
| 1 | Caterpillar Killer — Costs Half as Much | 157,100 | 1,396,381 | 6.01% | 5:55 | 27.8% |
| 2 | Diesel Killer — Already Going Global | 42,253 | 273,053 | 7.19% | 5:34 | 29.3% |
| 3 | John Deere Killer — One Rolls Out Every 4 Minutes | 40,906 | 291,941 | 7.17% | 5:50 | 26.5% |
| 4 | School Bus Killer — Already in America | 30,490 | 149,626 | 8.40% | 5:57 | 27.1% |
| 5 | City That Doesn't Need Garbage Trucks | 30,034 | 136,721 | 6.85% | 4:05 | 17.8% |

**Which of the owner's candidate explanations does the data support?**

| Candidate cause of success | Verdict | Evidence |
|---|---|---|
| The subject itself (heavy machinery / vehicles) | **Supported** | Heavy machinery & vehicle titles (n=25): median 3,023 views, CTR 5.65%. Consumer tech (n=4): median 639, CTR 3.58%. Industry-macro (n=5): median 566. **[measured]** |
| A named rival brand / "perceived threat to established manufacturers" | **Strongly supported** | Titles naming a rival brand (n=19): median 4,665 views, median impressions 20,747. No brand (n=21): median 566 views, 5,734 impressions. 8× difference in median views. **[measured]** |
| The competitive angle ("Killer") | **Supported, but brand matters more than the word** | "X Killer" format (n=12) median 6,168 views. But Dyson Killer (641), Bobcat Killer (828) and Trailer Killer (315) failed. The word "Killer" attached to a weak or unknown rival does nothing. **[measured]** |
| The title | Supported as a component | Winning titles share a structure: *China Built a [iconic US brand] Killer — And [concrete consequence with a number or place]*. "Costs Half as Much", "Every 4 Minutes", "Already in America". **[judgement]** |
| The thumbnail | Supported as a component | All top-5 thumbnails show an instantly recognisable American object plus a 2-4 word question naming the stake. Five of the bottom-12 thumbnails feature Xi Jinping's face; none of the top 12 do. **[measured by inspection]** |
| The curiosity gap | Supported | Every winner withholds the answer to a stake question ("End of CAT?"). Losers often state a fact with no stake ("Made in China", "Hidden Power"). **[judgement]** |
| Country-of-origin narrative (China vs America) | **Necessary but not sufficient** | All 40 videos are China-framed; 35 of them failed. China-framing alone explains nothing within this channel. **[measured]** |
| Visually impressive machinery | Partially supported | Giant crane (1,420), 1,500-ton machine (427), bridge builder, mining trucks all failed despite being visually impressive. Visual scale without a rival did not get clicks. **[measured]** |
| Audience's existing interests | **Supported** | Audience is 94% male, 61% aged 45+, 30% US + 21% CA/AU/GB. This is the demographic of people who work with or around trucks, tractors and heavy equipment and recognise Caterpillar, Deere, Cummins, Peterbilt, Mack on sight. **[measured]** |
| Storytelling / video structure | **Cannot be confirmed** | Retention is flat across winners and losers: average % viewed 26.4% overall; top-5 range 17.8–29.3%; some of the worst-performing videos retained better (35.7%, 34.8%). Correlation between % viewed and impressions is 0.05. Retention did not decide which videos got distributed. Transcripts not yet available to assess narration. **[measured; narration not inspected]** |

**Monetisation note [measured + hypothesis]:** the Caterpillar Killer video has an RPM of $0.82 against a channel average of $2.12, and only 7.8% of its views were monetised playbacks versus 17–22% for videos published two weeks later. The July videos show the same low monetisation rate. The most likely explanation is that the channel crossed the Partner Program threshold during the Caterpillar spike (790 of its 1,492 lifetime subscribers came from that one video), so most of its 157K views were served before ads were enabled. **[hypothesis — owner can confirm the YPP acceptance date]**. If correct, the channel's true monetised RPM is $3–5, not $2.

---

### 3. Why the channel declined (ranked causes)

#### Cause 1 — Loss of Browse click-through on post-September uploads **[measured]**
Impressions are the output of the recommender; CTR is the main input it reacts to. Across the 40 videos the correlation between CTR and log(impressions) is 0.44; between retention and impressions it is 0.05.

CTR of uploads by month (median): Aug 6.4% → Sep 6.1% → Oct 3.8% → Nov 4.5% (n=1).
October's twelve uploads earned 2,847–42,670 impressions each; only one (Inside China's Excavator Factory, 5.65% CTR) converted them into meaningful views (7,592). Eight of twelve October uploads had CTR below 4.1%. The recommender tested them on the existing audience, the audience did not click, distribution stopped.

#### Cause 2 — Topic drift away from what the audience was recruited for **[measured]**
The audience was recruited almost entirely by four videos about Chinese heavy machinery and trucks threatening Caterpillar, Deere, Cummins and school-bus makers. From 6 September onward the channel published: Whirlpool, Apple phones, Dyson, traffic lights, construction robots, a 14,000-ton crane, an electric-motor factory, a fire truck, Deere layoffs, BYD trucks "INSANE/SHOCKED". Only four of the last fifteen uploads named a rival heavy-equipment brand, and two of those (Bobcat, Trailer) were weak rivals.

#### Cause 3 — Format fatigue in the winning template **[measured by inspection]**
Between 20 September and 23 October five thumbnails reused the red-SANY-vs-yellow-CAT composition with "CAT IN TROUBLE?", "CAT NEXT?", "DEERE IN TROUBLE?", "BOBCAT'S IN TROUBLE" text. Views: 3,023 → 828 → 755 → 674 → 1,354. The same audience was shown the same picture five times. This is also the pattern YouTube's July 2026 "inauthentic content" clarification describes (mass-produced, near-identical videos) — see §6.

#### Cause 4 — Upload collapse in November **[measured]**
Twelve uploads in October, one in November, none since 14 November. A Browse-dependent channel with no subscriber base receives almost no impressions when it stops publishing. November's 5,707 views are long-tail from August/September videos.

#### Cause 5 — No retention engine, no subscriber engine **[measured]**
- Average view duration 5:37 on a median 21-minute video (26% viewed). Viewers leave at roughly the quarter mark regardless of topic.
- 1,492 subscribers from 375K views (0.4% conversion). Returning viewers delivered 24% of views but 0 "regular" viewers.
- Suggested-video CTR is 4.55% against Browse 7.44%: the videos do not win when placed next to competitors' videos, only when pushed cold to the home feed.
These did not cause the decline but they mean there is no floor: when Browse stops, everything stops.

#### Causes considered and rejected
- **Seasonality:** no evidence; the niche's competitor uploads from Oct–Nov 2026 are performing (see competitor data). 
- **Audience mismatch by geography:** rejected as a cause of decline; US share actually rose from 28% (Aug) to 42% (Oct). The viral video pulled in more non-US viewers (IN, MY, PH, ZA), not fewer.
- **Thumbnail craft:** rejected; legibility, contrast and composition are at competitor standard.
- **Video length:** unproven either way; all videos are 14–26 min, so length cannot be isolated within this channel. Competitor data in `reports/outlier_analysis.md` addresses it.

---

### 4. Is the positioning too broad? **[judgement, grounded in measured groupings]**
Yes. The channel description promises "machines, factories, trucks, engines, technologies"; the uploads span pharma supply chains, nuclear reactors, smartphones, washing machines, chips, traffic lights, robots and ships. The audience that YouTube found for the channel wants one thing: **Chinese heavy equipment and commercial vehicles versus the American brands they know.** Everything outside that cluster has a median of ~600 views.

The channel does have a clear audience identity — the audience defined it — but the upload schedule did not honour it.

---

### 5. Has the successful format been abandoned?
Partly. The last upload that fits the proven pattern with a strong rival was *Mack Truck Killer* (24 Sep, 4,168 views). After that the pattern was applied to weak rivals or dropped. But note: simply resuming "X Killer" is not the answer either — the format's own CTR was decaying (Cause 3). The pattern to keep is *iconic American machine brand + concrete Chinese threat + numeric consequence*; the packaging must rotate. See `reports/packaging_intelligence.md` and `reports/90_day_strategy.md`.

---

### 6. The "X Killer" repetition risk (owner's question)
**Policy [sourced]:** YouTube's July 2026 update renamed "repetitious content" to "inauthentic content"; it demonetises channels that mass-produce near-identical videos with minimal original input, and explicitly says AI tools for scripting, voice, thumbnails or editing are allowed when the output is original and varied ([Tubefilter](https://www.tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update/), [TechCrunch](https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/)).
**Risk assessment [judgement]:** twelve "China Built a ___ Killer" titles with near-identical AI thumbnails, AI voice and the same structure in ten weeks is the kind of pattern that policy describes. The data says the audience also stopped clicking it. The recommendation (detailed in `reports/90_day_strategy.md`) is to keep the *mechanism* (named American rival, concrete threat, number) and retire the *literal template* (the word "Killer", the red-vs-yellow split, the "IN TROUBLE?" text) in favour of rotating structures drawn from competitor outliers.

---

### 7. What the audience data says to build for
- **Who:** men, 45–65+, US/Canada/Australia/UK, who recognise CAT, Deere, Cummins, Peterbilt, Kenworth, Mack, Freightliner, Bobcat, Komatsu on sight. 65+ viewers watch longest (29.3% viewed) and are the largest single bracket (25.8%).
- **Where they find you:** home feed. Browse CTR 7.4% is the number to protect; every upload must be built to earn a click from that specific audience.
- **What converts them:** a threat to something they know, stated with a number.
- **What loses them:** consumer electronics, politics-forward framing (Xi's face), abstract scale without a rival, and seeing the same thumbnail twice.

---

### 8. Open questions the owner can answer
1. Date the channel was accepted into the YouTube Partner Program (to confirm the monetisation hypothesis in §2).
2. Why uploads stopped after 14 November.
3. What footage sources are used (needed for feasibility scoring; see `reports/production_feasibility.md`).



---

# 3. Competitor Landscape

## Competitor Landscape — Gritty Industry

**Date:** 2026-11-29 · **Data:** `data/competitor_database.json` (78 channels with full public listings, capped at 300 most-recent videos each), `data/raw/search_aggregate.json` (218 search pages, 2,098 videos, 1,279 channels). Subscriber and view numbers are public snapshots on the collection date. No competitor's private metrics are known or stated.

### 1. How competitors were found
75 queries across the Part 5 categories A–O plus the owner's own topics, each run with no filter, "this year", and "this year + over 20 minutes". Channels were ranked by how many distinct videos they surfaced, how recent those were, and their peak views; the top 55 plus 24 hand-picked peers (found inside the results) had their full listings pulled. 26 of the 78 are false positives or non-competitors (children's cartoons, food factories, state media, raw-footage channels) and are tagged `D` so later stages ignore them.

### 2. The niche has four distinct businesses. Gritty Industry is in the smallest one.

| Segment | What it is | Typical scale | Examples | Relevance |
|---|---|---|---|---|
| **A. Ambient process / compilations** | No story; factory floors, crushers, "30 minutes of machines" | median 100K–1M+, 10–40M peaks | Miracle Process, D.Machinery, SatisFactory Process, Tech Vibe, Mighty Builds | Not a format peer. Proves the raw demand for *inside Chinese factory* footage. Most of these channels' *recent* uploads are collapsing (Tech Vibe 1.6–4.3K, Mighty Builds 1–11K). |
| **B. First-person "I bought it from China"** | On-camera owners importing Chinese machines | 1–10M peaks | Frengen Engineering, EbikeSchool, HAXMAN, HappilyEverHanks, Laura Farms, Mike festiva, Our Life In Trees | Not replicable faceless, but it defines what the North American audience wants to know: price, what arrives, does it last. The *topic* can be documented faceless. |
| **C. Faceless megaproject / "how X built the impossible Y" documentaries** | Narrated 15–22 min, country-framed engineering feats | median 20–180K, 1–6M peaks | NextGen Manufacturing, Military Factory, Hidden World Docs, Machine Eye, Snap Shift, Mandarin Tech, Civil Mentors | Closest *format* peers. Several show template burnout in their newest uploads (see §4). |
| **D. Faceless China-vs-American-brand machinery commentary** | Narrated 20–30 min, Cummins/CAT/Deere/Peterbilt threatened by Chinese machines | median 1–9K, 50–320K peaks | **Elliot Harrow, Hank Mercer, Roy Harwick, Jack Callahan, China Next, JEFFSCAVATOR, Digforge, Farm Iron Report, Frank Dalton, Scale & Steel, HarvestEngineered** — and Gritty Industry | Gritty Industry's actual segment. Crowded with sub-5K-subscriber channels publishing the same grammar; a handful break out to 100–320K, most sit under 1K. |

**Reading [judgement]:** Segment D is where Gritty Industry's audience and evidence are, but it is a micro-niche with many clones and a low floor. The channels with a *high floor* for the same audience sit just outside it: Heavymatic (brand histories, median 71K), Earthmovers Media (single-machine deep dives, median 82K), Inside China Business (fact-led China-industry commentary, median 89K), BuildWitt (US site documentaries, median 96K). None of them relies on the word "Killer", a question mark, or "shocked".

### 3. Channels to study most closely (priority A)

| Channel | Subs | Median views | Max | Why it matters | What to copy / avoid |
|---|---|---|---|---|---|
| **Elliot Harrow** | 2,560 | 8.2K | 158K | Near-clone of Gritty Industry, publishing now; five videos 70–158K in ~2 months on Cummins/Kenworth/Peterbilt vs Chinese trucks, including the literal phrase "Diesel Killer". | Copy: case-study variant "[Country] let Chinese trucks in — here's what happened"; "China copied the legendary X — then made it better". Avoid: policy-only titles (its tariff video: 1.2K). |
| **Hank Mercer** | 4,410 | 887 | 91K | Same audience; wins on dealer-lot overstock ("12 Brand New Combines Nobody Wants… Rotting on Dealer Lots" 91K) and "Caterpillar's China Problem" (79K). | Copy: inventory/overstock exposé; CAT-China framed as *CAT's* problem. |
| **Heavymatic** | 60,100 | 71K | 1.4M | Brand and engine histories (CAT 1.4M, Peterbilt 501K, Mack Maxidyne 317K). High floor, no China angle needed. | Copy: "The engine that killed X", "Why [brand] quit [industry]". |
| **Earthmovers Media** | 40,800 | 82K | 999K | Single iconic machine deep dives (D11 rebuild 999K, draglines 636K, PC9000 461K). | Copy: one machine, full depth; brand + model in title. |
| **Massive Machina** | 5,460 | 2.1K | 568K | Head-to-head showdowns (D11 vs D475 568K; CAT vs Komatsu/Deere 55–105K) from a tiny channel. | Copy: showdown format with a Chinese contender vs CAT/Komatsu. |
| **Inside China Business** | 184,000 | 89K | 519K | Fact-led declarative titles with a number; recent uploads 112–152K. Its fire-truck video (293K) is the same subject as Gritty Industry's (124 views). | Copy: declarative + number; no question marks, no "shocked". |
| **NextGen Manufacturing** | 176,000 | 178K | 6.6M | "How [country] built the impossible $[n]B X" — the strongest repeatable narrative grammar found. Recent uploads 1.4–16K suggest even this is cooling. | Copy the grammar for machines: "How China built the impossible 1,500-ton X". |
| **Military Factory** | 65,800 | 24K | 5.1M | "(Full Process)" badge; newest three uploads are 65–74 min compilations at 174–2,900 views. | Copy: "(Full Process)". Avoid: long compilations. |
| **Hidden World Docs** | 33,000 | 1.45K | 1.2M | Five hits with "Even Americans Can't Believe"; newest three with the same phrase: 128–285 views. | Avoid the phrase; it is burnt. |
| **Snap Shift** | 130,000 | 39K | 758K | Faceless China-industry; the BYD 2027 lineup title Gritty Industry copied in October (808 views vs 758K/109K). | Lesson: a title transplant without the audience fails. |
| **Tech In Check** | 38,900 | 3.75K | 530K | 487 videos of the exact Gritty Industry format; hits are hotels/stadiums/BYD factory; CATL battery uploads 300–4K. | Floor/ceiling reference; consumer/energy tech fails here too. |
| **JEFFSCAVATOR** | 10,800 | 4.2K | 321K | Economics of the $4,000 Chinese excavator (321K, 229K, 159K). | Topic: cheap-Chinese-excavator economics, faceless-documentable. |
| **Jack Callahan** | 12,200 | 7.4K | 317K | Old-tractor / brand listicles for 55+ farmers (simplicity, durability, "who really builds it", "going out of business"). | Audience values: anti-complexity, durability, dealer distrust. |
| **Roy Harwick** | 1,060 | 3.1K | 165K | "Tractor with no computer" right-to-repair grievance. | Topic: simple Chinese tractors as the no-computer alternative. |
| **Frengen Engineering** | 100,000 | 40K | 5.6M | Mini-excavator imports; "Inside one of China's largest mini excavator factories" 1.2M. | Topic + footage source (OEM factory visit). |

### 4. Template burnout is the dominant pattern in this niche [measured]
Every small channel in segment C/D with a breakout shows the same curve: a phrase works 3–6 times, then the newest uploads with that phrase fall below the channel median.

| Channel | Phrase | Hits | Newest uploads using it |
|---|---|---|---|
| Hidden World Docs | "Even Americans Can't Believe" | 256K–1.2M ×5 | 128, 251, 285 |
| China Next | "Destroyed X's Monopoly / Could Replace X Forever" | 235–329K | 8, 61, 331 |
| Technology Future | "Will Change X Forever" | 523K–1.5M | 160, 181, 230 |
| Machine Eye | "Shocked American President/Engineers" | 4–12M | 2.9K, 3.0K, 3.6K |
| TodayMachine | "How Do They X?" | 268–834K | 368, 421, 567 |
| Military Factory | long "(Full Process)" compilations | 1.3–5.1M | 174, 820, 2.9K |
| **Gritty Industry** | "China Built a X Killer" + "IN TROUBLE?" thumbnail | 30–157K ×4 | 315, 828 |

**Implication [judgement]:** the opportunity is not a better phrase; it is a *rotation system* (several proven structures used in sequence) plus subjects with their own pull (iconic machines, real numbers, real events).

### 5. Where the audience overlap is strongest
Gritty Industry's measured audience (94% male, 61% aged 45+, US/CA/AU/GB) matches: Heavymatic, Earthmovers Media, Massive Machina, Jack Callahan, Hank Mercer, Roy Harwick, True Machines, BuildWitt, Mega Machines Channel, Dirt Monkey. These are the channels whose viewers YouTube will test Gritty Industry's uploads against. Consumer-electronics peers (The China Reporter, Prime Insights) reach a different, younger audience; their grammar is borrowable, their subjects are not.

### 6. Manufacturer and footage-adjacent channels (not competitors)
XCMG Group, SANY Group, Zoomlion Global / Mobile Crane, LiuGong Global / North America, Newman Tractor (SANY dealer, 183K on a SANY Georgia plant tour). These publish the machine footage the niche runs on; licence status is unverified (see `reports/production_feasibility.md`).

### 7. Gaps visible from the landscape (expanded in `reports/competitive_gaps.md`)
- No faceless channel owns the **Chinese-machine-vs-CAT/Komatsu showdown** format (Massive Machina does CAT vs Komatsu only).
- No channel is doing **"inside SANY America / LiuGong North America"**: Chinese machines built or sold *in* the US, which fits the "already here" curiosity without a politics frame.
- **Brand-history + China epilogue** ("The engine that built Cummins — and the Chinese copy that outsells it") combines Heavymatic's proven format with Gritty Industry's proven subject.
- **Economics explainers with a price in the title** (JEFFSCAVATOR's $4,000 excavator, Inside China Business's $400K fire truck) have no faceless documentary owner.
- **Dealer-lot / overstock / auction** stories (Hank Mercer 91K, Our Life In Trees auctions) are under-served and fit the audience's distrust of dealers.



---

# 4. Outlier Analysis

## Outlier Analysis

**Generated:** 2026-11-29T20:57:24Z from `data/outlier_video_database.json` (500 scored videos; 468 niche-relevant after excluding false positives; 327 flagged outliers). Method and score components are stored with every record.

### Method (verbatim from the scoring script)
```
Transparent outlier scoring over data/video_database.json -> data/outlier_video_database.json
Every record stores the underlying measurements; the score is a documented combination, not a probability.

Measurements (null when not computable):
  views_to_subs            = views / channel_subscribers_at_collection          (needs subs >= 1000)
  views_to_channel_median  = views / median views of ALL listed channel videos  (needs >= 8 listed videos)
  views_per_day            = views / age_days
  vpd_percentile           = percentile of views_per_day within this database
  channel_outlier_rate     = share of the channel's listed videos with views >= 3x channel median (repeatability)
Score (0-100):
  absolute_reach   0-30 : log10 scale, 10K views -> 0, 1M views -> 30 (capped)
  channel_multiple 0-30 : log10 scale, 1x median -> 0, 10x -> 30 (capped)   [15 if median unavailable and views>=100K, else 0]
  subs_ratio       0-20 : log10 scale, 0.5x subs -> 0, 5x subs -> 20 (capped)  [0 if unavailable]
  recency          0-10 : <=90d 10, <=180d 7, <=365d 4, else 0
  velocity         0-10 : vpd_percentile/10
Tier: 1M+, 500K+, 250K+, 100K+, <100K
Flag outlier=True when score >= 55, or (views >= 100K and channel_multiple >= 3x), or (views >= 50K and subs_ratio >= 3x and age <= 365d).
Caveat: a high views/subs ratio on a channel with < 1,000 subs or < 8 videos is NOT treated as evidence.
```

### View tiers (all scored videos)

| Tier | Count |
|---|---|
| 1M+ | 121 |
| 500K+ | 85 |
| 250K+ | 94 |
| 100K+ | 169 |
| <100K | 31 |

### Top 60 niche-relevant videos by outlier score

| # | Score | Views | ×channel median | ×subs | Age (d) | Len | Channel | Title |
|---|---|---|---|---|---|---|---|---|
| 1 | 100.0 | 19,722,587 | 17.93 | 26.44 | 35 | 137m | Lifeder | [CHINESE MEGASTRUCTURES | Wonders of Engineering](https://www.youtube.com/watch?v=7wLhJ7q7By4) |
| 2 | 99.9 | 1,589,866 | 51.29 | 14.2 | 3 | 27m | Prime Insights | [China's New TV Technology Could Make Traditional Televisions Obsolete](https://www.youtube.com/watch?v=qTgOK9NrYjg) |
| 3 | 99.8 | 3,203,275 | 460.9 | 8.7 | 29 | 158m | Machines TV | [WOW!! 😱 EXTREME LAND FILLING SUCCESS! KOMATSU Bulldozer & Heavy Dump T](https://www.youtube.com/watch?v=HS51IziSUwY) |
| 4 | 99.6 | 3,487,785 | 20.4 | 9.91 | 47 | 21m | Miracle Process | [Inside a Chinese PC Power Supply Factory How It's Made](https://www.youtube.com/watch?v=vU8Xr4NVeww) |
| 5 | 96.2 | 2,827,725 | 16.54 | 8.03 | 100 | 86m | Miracle Process | [4 Incredible Chinese Mega Factories You Must See](https://www.youtube.com/watch?v=hk3S71ViRJo) |
| 6 | 96.0 | 2,884,196 | 72.1 | 28.84 | 113 | 32m | Frengen Engineering | [I Bought 20 Tons of Mini Excavators from China, and THIS Arrived!](https://www.youtube.com/watch?v=MhABdAVExhA) |
| 7 | 95.9 | 556,832 | 17.96 | 4.97 | 5 | 29m | Prime Insights | [China's New Humanoid Robot Is Shocking The Entire World!](https://www.youtube.com/watch?v=5iFsRHIfTUQ) |
| 8 | 95.2 | 520,083 | 107.23 | 21.31 | 10 | 22m | The China Reporter | [China's New TV Technology Could Make Traditional Televisions Obsolete](https://www.youtube.com/watch?v=31DGbn2w7zo) |
| 9 | 95.1 | 1,268,586 | 874.89 | 38.44 | 134 | 31m | Hidden World Docs | [China Built an Underwater Tunnel So Insane Even Americans Can't Believ](https://www.youtube.com/watch?v=y7GFrNHSZ4E) |
| 10 | 93.7 | 497,116 | 26.16 | 17.5 | 50 | 139m | Industrial Nexus | [Idiots with Fast Trucks: Heavy Equipment Fails | Extreme Oversized Tru](https://www.youtube.com/watch?v=gvo1jA-buxc) |
| 11 | 93.4 | 12,085,783 | 1738.96 | 32.84 | 269 | 71m | Machines TV | [WOW!! Amazingly Excavator Clearing Forest Hit Big Snake, Excavator KOB](https://www.youtube.com/watch?v=lxDNrvxNWe8) |
| 12 | 91.8 | 1,006,177 | 5.64 | 5.72 | 33 | 15m | NextGen Manufacturin | [How China Built the Impossible Underwater Hotel that Goes 88 Metres Un](https://www.youtube.com/watch?v=X75zy6j-p4w) |
| 13 | 91.7 | 2,057,713 | 108.3 | 72.45 | 286 | 31m | Industrial Nexus | [Idiots with Fast Trucks: Heavy Equipment Fails | Extreme Oversized Tru](https://www.youtube.com/watch?v=xmoce97yH88) |
| 14 | 91.3 | 1,730,343 | 9.69 | 9.83 | 236 | 14m | NextGen Manufacturin | [How China Built an Impossible Bridge Above the Clouds](https://www.youtube.com/watch?v=OojAbcSArJU) |
| 15 | 91.0 | 1,597,686 | 50.72 | 23.43 | 317 | 23m | Extreme Machines | [The BIGGEST INDUSTRIAL MACHINES ever built by mankind — MUST-SEE!](https://www.youtube.com/watch?v=iVjEOVhxE1Q) |
| 16 | 90.9 | 613,775 | 423.29 | 18.6 | 121 | 34m | Hidden World Docs | [China Built a Highway That Disappears Into the Sea Even Americans Can'](https://www.youtube.com/watch?v=-0j6EVvAzHg) |
| 17 | 90.6 | 1,402,945 | 8.2 | 3.99 | 145 | 19m | Miracle Process | [Inside China's Giant Electric Motor Factory](https://www.youtube.com/watch?v=TVEPni8WJOg) |
| 18 | 90.4 | 1,109,924 | 11.87 | 21.51 | 276 | 68m | Tech Vibe | [Heavy Machinery At Another Level | Extreme Logging Operations](https://www.youtube.com/watch?v=HZ3qElALX-E) |
| 19 | 90.2 | 1,004,984 | 41.87 | 15.27 | 265 | 19m | Military Factory | [How China Built an Impossible Highway Along Vertical Cliffs (Full Proc](https://www.youtube.com/watch?v=_HuxxJmgwl0) |
| 20 | 90.0 | 1,201,729 | 30.04 | 12.02 | 331 | 30m | Frengen Engineering | [Inside One of China’s Largest Mini Excavator Factories – How They Do I](https://www.youtube.com/watch?v=uzPrIa75Ga4) |
| 21 | 89.7 | 1,075,997 | 11.51 | 20.85 | 336 | 44m | Tech Vibe | [100 Most Dangerous And Biggest Heavy Equipment Machines Working At Ano](https://www.youtube.com/watch?v=G3PRr4v9s4U) |
| 22 | 89.6 | 933,284 | 5.23 | 5.3 | 79 | 17m | NextGen Manufacturin | [How Elon Musk is Building the World’s Most Impossible Chip Factory](https://www.youtube.com/watch?v=4JLHUHkOC5s) |
| 23 | 89.3 | 852,000 | 39.63 | 6.98 | 218 | 11m | History Expoxed | [China’s Mega Machines Are Redefining Modern Engineering](https://www.youtube.com/watch?v=vyrp03YGrdA) |
| 24 | 89.2 | 11,178,474 | 10.16 | 14.98 | 394 | 70m | Lifeder | [CHINESE FUTURISTIC ENGINEERING: The most amazing wonders](https://www.youtube.com/watch?v=e0gzOU6O-jI) |
| 25 | 88.6 | 5,613,948 | 140.35 | 56.14 | 401 | 18m | Frengen Engineering | [I Bought a Mini Excavator From China and THIS Arrived!](https://www.youtube.com/watch?v=mJ8kgZoNGjg) |
| 26 | 88.5 | 523,873 | 361.29 | 15.87 | 169 | 35m | Hidden World Docs | [China Built the World's Best Ideas So Big Even Americans Can't Believe](https://www.youtube.com/watch?v=YSyyHL2WQlI) |
| 27 | 88.4 | 8,238,910 | 48.18 | 23.41 | 724 | 19m | Miracle Process | [Inside the Chinese Factory The Fascinating Mass Production Journey of ](https://www.youtube.com/watch?v=RIk2X0GPnqI) |
| 28 | 88.3 | 3,389,909 | 10.97 | 2.09 | 139 | 28m | Megaprojects | [3D-Printed Houses Are Already Failing](https://www.youtube.com/watch?v=nRLqld_jD_g) |
| 29 | 88.0 | 6,065,224 | 42.71 | 10.57 | 723 | 50m | Free Documentary - E | [Caterpillar Manufacturing: Inside the Factories Building Behemoths | F](https://www.youtube.com/watch?v=6I6D3TT5Vmk) |
| 30 | 88.0 | 4,686,296 | 33.0 | 8.16 | 546 | 50m | Free Documentary - E | [Construction of the Largest Container Ship Ever Built | Mega Projects ](https://www.youtube.com/watch?v=xTr39yYKFu0) |
| 31 | 87.3 | 373,937 | 9.35 | 3.74 | 71 | 25m | Frengen Engineering | [Another 20 Tons From China! This 3-Ton Excavator Is Seriously Impressi](https://www.youtube.com/watch?v=QERQMVpLHuI) |
| 32 | 87.2 | 3,860,617 | 12.22 | 10.58 | 696 | 151m | SatisFactory Process | [Made in China 2.0: Top 10 Factory Processes You Must See](https://www.youtube.com/watch?v=RKMaXcA0ISk) |
| 33 | 86.8 | 235,739 | 347.95 | 43.66 | 61 | 19m | China Next | [China's $15,000 Smart Tractor Just Destroyed John Deere's Monopoly](https://www.youtube.com/watch?v=eM3SygETyyg) |
| 34 | 86.6 | 4,782,622 | 93.78 | 4.16 | 484 | 17m | FRAME | [Inside Factory Producing World's Largest European Aircraft](https://www.youtube.com/watch?v=EWbEXCrdRYk) |
| 35 | 86.5 | 3,040,619 | 21.41 | 5.3 | 707 | 53m | Free Documentary - E | [Inside Liebherr: Creating the Largest Mobile Cranes in the World | FD ](https://www.youtube.com/watch?v=fxm9NCe4anc) |
| 36 | 86.4 | 754,320 | 8.77 | 1.73 | 29 | 25m | EbikeSchool.com | [What 5 Years Did to My $2,000 Chinese Electric Truck](https://www.youtube.com/watch?v=JIPXsvWPcGI) |
| 37 | 86.2 | 229,743 | 54.7 | 21.27 | 69 | 10m | JEFFSCAVATOR | [The Real Reason China Can Sell a $4,000 Excavator](https://www.youtube.com/watch?v=s8ZxURYGaUo) |
| 38 | 85.9 | 486,169 | 12.47 | 3.74 | 131 | 24m | Snap Shift | [China Is Printing Entire Buildings Like Lego — Then Stacking Them In 2](https://www.youtube.com/watch?v=cyh2UimDWjw) |
| 39 | 85.8 | 504,460 | 12.93 | 3.88 | 169 | 20m | Snap Shift | [China Built The World's Largest Building — And Put A Beach Inside It](https://www.youtube.com/watch?v=XVywvmCp4Ng) |
| 40 | 85.7 | 2,193,688 | 23.46 | 42.51 | 707 | 40m | Tech Vibe | [70 Most Expensive Heavy Equipment Machines Working At Another Level ▶4](https://www.youtube.com/watch?v=u0WD6ApD7fI) |
| 41 | 85.4 | 1,142,275 | 6.4 | 6.49 | 204 | 16m | NextGen Manufacturin | [How China Built the World’s Biggest Train Station on Top of a Mountain](https://www.youtube.com/watch?v=F9e5RlfHfbw) |
| 42 | 85.2 | 321,692 | 76.59 | 29.79 | 104 | 8m | JEFFSCAVATOR | [How a $4,000 Chinese Excavator Changed an Entire Industry](https://www.youtube.com/watch?v=lm4UVGU6qBY) |
| 43 | 85.0 | 6,866,893 | 5.49 | 6.8 | 313 | 24m | D.Machinery | [30 Minutes Of Amazing Continuous Production Machinery & Most Admirable](https://www.youtube.com/watch?v=seS7xDj9fq4) |
| 44 | 84.7 | 7,433,203 | n/a | 8.64 | 79 | 27m | Maxinomics | [China Found Something Better Than Oil](https://www.youtube.com/watch?v=BXLGV0Sj0n8) |
| 45 | 84.7 | 2,555,424 | n/a | 104.73 | 32 | 24m | Dentro del Mecanismo | [Las 5 Máquinas Más Gigantes de China que No Existen en Ningún Otro Lug](https://www.youtube.com/watch?v=ZW2sv8qJAzE) |
| 46 | 84.6 | 158,794 | 19.37 | 62.03 | 35 | 28m | Elliot Harrow | [China Copied the Legendary 12-Valve Cummins — Then Made It BETTER](https://www.youtube.com/watch?v=BnIKrcU2yOQ) |
| 47 | 84.5 | 6,337,861 | 5.07 | 6.28 | 201 | 29m | D.Machinery | [30 Minutes Satisfying Video Working & Exciting Factory Machines, Ingen](https://www.youtube.com/watch?v=pKK2IFTRNpA) |
| 48 | 84.4 | 1,071,026 | n/a | 7.99 | 26 | 49m | the JaYoe Nation | [I Saw the Future of 3D Printing in Shenzhen, China](https://www.youtube.com/watch?v=3mgCDEhX_B4) |
| 49 | 84.1 | 253,056 | 28.12 | 3.32 | 54 | 16m | Mandarin Tech | [This Automated 3D House-Printing Machine Could Put Millions of Constru](https://www.youtube.com/watch?v=bVxwCGai5nM) |
| 50 | 84.0 | 1,447,024 | 18.09 | 4.67 | 688 | 20m | Mike festiva | [Chinese mini Excavator 1 Year 50 Hour Review Rippa R319 #miniexcavator](https://www.youtube.com/watch?v=Z_yJ6gCdSPQ) |
| 51 | 83.6 | 864,791 | n/a | 35.3 | 15 | 44m | Machine Activities | [Heavy SANY spreading crusher run gravel to build a road through the fi](https://www.youtube.com/watch?v=niuYHMegWdU) |
| 52 | 83.1 | 457,927 | 286.2 | 8.36 | 243 | 23m | Engineering & Machin | [🔥 20 MACHINES that NOBODY imports from CHINA because they do NOT know ](https://www.youtube.com/watch?v=Dz-vUGHWUtM) |
| 53 | 83.1 | 127,017 | 14.11 | 27.43 | 30 | 19m | China's Biggest Mach | [China’s New Railway Construction Method Is Shocking Everyone](https://www.youtube.com/watch?v=7gKCVbalcT4) |
| 54 | 83.0 | 515,102 | 24.53 | 1.56 | 85 | 28m | TESLA CAR WORLD | [$119B Elon Musk's Terafab Inside Is Impossible!](https://www.youtube.com/watch?v=JVFhi5nQRNM) |
| 55 | 82.7 | 887,220 | n/a | 37.44 | 71 | 91m | The Asian Works | [Top 6 INSANE Giant Hot Steel Rolling Factory Processes | Extreme Manuf](https://www.youtube.com/watch?v=GZpJYX9wqsY) |
| 56 | 81.2 | 368,775 | 98.34 | 9.48 | 240 | 25m | Tech In Check | [Inside BYD’s Megafactory — The World’s Most Advanced Car Factory](https://www.youtube.com/watch?v=CSgPYcwYD-w) |
| 57 | 81.1 | 783,505 | 4.39 | 4.45 | 131 | 17m | NextGen Manufacturin | [How China Is Building the Impossible $167B Dams that Triples Three Gor](https://www.youtube.com/watch?v=wjL7r4NglPA) |
| 58 | 81.0 | 2,392,604 | n/a | 6.09 | 94 | 31m | HappilyEverHanks | [You Can Buy a $535 Mini Excavator from China...](https://www.youtube.com/watch?v=gW8foxXtMNo) |
| 59 | 80.8 | 1,954,388 | n/a | 78.81 | 98 | 62m | Amazing Business Ski | [TOP 5 Mind-Blowing Recycling & Manufacturing Processes You Won't Belie](https://www.youtube.com/watch?v=78LAu6wsdgk) |
| 60 | 80.8 | 926,970 | 5.42 | 2.63 | 118 | 24m | Miracle Process | [How Concrete Houses Are Built In Just 10 Days](https://www.youtube.com/watch?v=t0TlZVIWY0M) |

### Small-channel outliers (1K–50K subs, views ≥ 3× subs, uploaded ≤ 365 days)

| Views | ×subs | Subs | Age (d) | Channel | Title |
|---|---|---|---|---|---|
| 554,166 | 290.14 | 1,910 | 17 | Mastodonte | [La Cosechadora Más Grande Del Mundo: Cómo Cosecha 100 Hectáreas En Un ](https://www.youtube.com/watch?v=UqZzRT02kg4) |
| 957,299 | 268.9 | 3,560 | 256 | Jahomes | [Life Inside The World's LARGEST Fish Factory Ship](https://www.youtube.com/watch?v=_mp_wD-2b1A) |
| 1,278,279 | 241.18 | 5,300 | 233 | ZOOMLION Mobile Cran | [🚀Witness ZOOMLION's 4,000-ton giant crane in action!](https://www.youtube.com/watch?v=5F-uXBzIepA) |
| 406,007 | 221.86 | 1,830 | 351 | Hominid Dawn | [Inside the Gold Mining Factory: How Raw Gold Is Extracted from Stone (](https://www.youtube.com/watch?v=DDAHj9XjGtU) |
| 351,649 | 184.11 | 1,910 | 14 | Mastodonte | [El Bulldozer Chino Más Grande Del Mundo. ¿De Qué Es Capaz Este Monstru](https://www.youtube.com/watch?v=9LcGy6tEKtA) |
| 318,429 | 142.16 | 2,240 | 78 | Titan Span | [China Built an Impossible 1,860-Meter Mega Bridge With 4 Main Cables](https://www.youtube.com/watch?v=kXP5JthW4Is) |
| 157,242 | 105.53 | 1,490 | 115 | Gritty Industry | [China Built a Caterpillar Killer — And It Costs Half as Much](https://www.youtube.com/watch?v=2jTOpL00puc) |
| 2,555,424 | 104.73 | 24,400 | 32 | Dentro del Mecanismo | [Las 5 Máquinas Más Gigantes de China que No Existen en Ningún Otro Lug](https://www.youtube.com/watch?v=ZW2sv8qJAzE) |
| 319,492 | 91.28 | 3,500 | 348 | NovaProcess Hub | [Inside the World’s Largest Ri Chicken Factory: Full Industrial Process](https://www.youtube.com/watch?v=sGTEtzVITME) |
| 172,691 | 90.89 | 1,900 | 20 | CarReports | [Australian Engineers Tore Down the BYD Shark 6 and Found What Nobody E](https://www.youtube.com/watch?v=cXA1ZZi5mME) |
| 179,382 | 90.14 | 1,990 | 29 | Work Time | [China is building GIANT ROBOTS that are Shocking the World!](https://www.youtube.com/watch?v=uOLWQ9d0YYg) |
| 187,450 | 87.59 | 2,140 | 79 | Highway Iron | [China Just Became the World's Largest Truck Maker — America Never Saw ](https://www.youtube.com/watch?v=ew0qTWCSlsI) |
| 972,437 | 83.11 | 11,700 | 320 | FactoryFlow | [Inside the Largest High-Tech Banana Factory: How Banana Leaves and Blo](https://www.youtube.com/watch?v=RaOzCeXKBEo) |
| 1,954,388 | 78.81 | 24,800 | 98 | Amazing Business Ski | [TOP 5 Mind-Blowing Recycling & Manufacturing Processes You Won't Belie](https://www.youtube.com/watch?v=78LAu6wsdgk) |
| 109,593 | 75.06 | 1,460 | 52 | Shift Atlas | [Nobody Saw China's XCMG Coming — Now It Outsells Mercedes, Volvo & Sca](https://www.youtube.com/watch?v=nZpeFq_nr-w) |
| 2,057,713 | 72.45 | 28,400 | 286 | Industrial Nexus | [Idiots with Fast Trucks: Heavy Equipment Fails | Extreme Oversized Tru](https://www.youtube.com/watch?v=xmoce97yH88) |
| 742,314 | 65.69 | 11,300 | 360 | 5.0 Industry | [Inside The World’s BIGGEST Copper Factory! How Raw Rock Becomes 99.99%](https://www.youtube.com/watch?v=V-duzy6vZyU) |
| 246,818 | 63.45 | 3,890 | 296 | Amped Up | [BYD Shark After 30,000KM... Was This a Mistake?](https://www.youtube.com/watch?v=PfoYEY5fuJc) |
| 104,413 | 62.15 | 1,680 | 26 | Jay's Truck Life | [I'm 30, I Live in My Truck in China — I Finally Paid Off My Loan](https://www.youtube.com/watch?v=OSTqDyvblTQ) |
| 158,794 | 62.03 | 2,560 | 35 | Elliot Harrow | [China Copied the Legendary 12-Valve Cummins — Then Made It BETTER](https://www.youtube.com/watch?v=BnIKrcU2yOQ) |
| 291,493 | 62.02 | 4,700 | 148 | Haraldssons Gård | [Köpt hjullastare! Import från Kina! Bought a wheel loader! Import from](https://www.youtube.com/watch?v=jpa17E41VVo) |
| 394,301 | 54.24 | 7,270 | 234 | Zoomlion Global | [Chinese-Manufactured 4,000-Ton Monster Crane: Conquering the Gobi Dese](https://www.youtube.com/watch?v=RWFHGwjzPXw) |
| 89,690 | 52.76 | 1,700 | 171 | eTechvolution | [What the World’s Largest Electric Truck Charging Site Looks Like - 100](https://www.youtube.com/watch?v=oJdm4y80u-g) |
| 1,057,093 | 49.63 | 21,300 | 257 | Overscaled | [The Biggest Machines Ever Built Explained](https://www.youtube.com/watch?v=42ys7tqwdEM) |
| 235,739 | 43.66 | 5,400 | 61 | China Next | [China's $15,000 Smart Tractor Just Destroyed John Deere's Monopoly](https://www.youtube.com/watch?v=eM3SygETyyg) |
| 300,572 | 41.34 | 7,270 | 4 | Zoomlion Global | [Momentum keeps rising! ZOOMLION shines at bauma CHINA 2026](https://www.youtube.com/watch?v=jCsC8OWIEM8) |
| 102,249 | 39.94 | 2,560 | 34 | Elliot Harrow | [China's “Diesel Killer” Just Arrived in Texas — And America Can't Stop](https://www.youtube.com/watch?v=BKr3E9hjUOc) |
| 1,268,586 | 38.44 | 33,000 | 134 | Hidden World Docs | [China Built an Underwater Tunnel So Insane Even Americans Can't Believ](https://www.youtube.com/watch?v=y7GFrNHSZ4E) |
| 166,860 | 38.18 | 4,370 | 62 | Arthur Bennett | [British Engineers Stripped Down a Chinese Tractor (What They Found Ins](https://www.youtube.com/watch?v=AdA4C15kKd8) |
| 887,220 | 37.44 | 23,700 | 71 | The Asian Works | [Top 6 INSANE Giant Hot Steel Rolling Factory Processes | Extreme Manuf](https://www.youtube.com/watch?v=GZpJYX9wqsY) |
| 864,791 | 35.3 | 24,500 | 15 | Machine Activities | [Heavy SANY spreading crusher run gravel to build a road through the fi](https://www.youtube.com/watch?v=niuYHMegWdU) |
| 150,818 | 31.75 | 4,750 | 127 | Builds Stuff Out Of  | [I´ve transformed my Chinese excavator to High and Wide : Episode 1](https://www.youtube.com/watch?v=zw0EpcBtk5A) |
| 321,692 | 29.79 | 10,800 | 104 | JEFFSCAVATOR | [How a $4,000 Chinese Excavator Changed an Entire Industry](https://www.youtube.com/watch?v=lm4UVGU6qBY) |
| 535,942 | 28.21 | 19,000 | 330 | Inside Factories | [Inside Ducati Factory in Italy🏍️Production line of Record-Breaking Mot](https://www.youtube.com/watch?v=pg503gZLuto) |
| 127,017 | 27.43 | 4,630 | 30 | China's Biggest Mach | [China’s New Railway Construction Method Is Shocking Everyone](https://www.youtube.com/watch?v=7gKCVbalcT4) |
| 659,640 | 27.03 | 24,400 | 131 | Green Modern Making  | [4K led tv manufacturing in China Factory | Led tv making idea | tv man](https://www.youtube.com/watch?v=KogYWY4Ycw4) |
| 912,142 | 26.99 | 33,800 | 262 | Pure Engine | [Inside Caterpillar’s Mega Factories: Manufacturing a Monster](https://www.youtube.com/watch?v=RC0Iu2X7_uo) |
| 387,190 | 25.47 | 15,200 | 35 | LS Skills | [Amazing Old but Gold Factory Processes You Won’t Believe | Incredible ](https://www.youtube.com/watch?v=N4BZCTCYdsE) |
| 117,904 | 23.44 | 5,030 | 214 | China Expo And Sourc | [China CNC Machine And Tool Expo 2026 Walkthrough | +100 Suppliers and ](https://www.youtube.com/watch?v=h9RutWf9kWM) |
| 85,012 | 23.16 | 3,670 | 137 | Unseen Earth  | [Impossible China | Inside China's Ultra-Scale Engineering Future That'](https://www.youtube.com/watch?v=AjcRTXFrlGA) |

### Recently published with strong early velocity (≤ 45 days, ≥ 2,000 views/day)

| Views/day | Views | Age (d) | Channel | Title |
|---|---|---|---|---|
| 2,664,964.5 | 10,659,858 | 4 | Joe HaTTab | [الصين تصدم أمريكا من جديد: روبوتات بشرية ومصانع ذكية وسيارات خارقة! 🇨🇳](https://www.youtube.com/watch?v=A2VEnUUEB8c) |
| 1,770,536.5 | 21,246,438 | 12 | Mrwhosetheboss | [The Dark Side of China’s Perfect Cars](https://www.youtube.com/watch?v=awjlMCCdqXw) |
| 563,502.5 | 19,722,587 | 35 | Lifeder | [CHINESE MEGASTRUCTURES | Wonders of Engineering](https://www.youtube.com/watch?v=7wLhJ7q7By4) |
| 529,955.3 | 1,589,866 | 3 | Prime Insights | [China's New TV Technology Could Make Traditional Televisions Obsolete](https://www.youtube.com/watch?v=qTgOK9NrYjg) |
| 292,545.1 | 7,606,173 | 26 | MR. INDIAN HACKER | [Finally...Our Tractor Is Modified 😍 | हमारे John Deere का New Look](https://www.youtube.com/watch?v=xvlFGRv-Pxw) |
| 211,518.5 | 423,037 | 2 | Money & Macro | [Is China becoming the next Japan after all?](https://www.youtube.com/watch?v=VMRX0lGeSTQ) |
| 186,570.4 | 2,052,274 | 11 | Joe Bartolozzi | [The Life Of A Chinese Factory Worker](https://www.youtube.com/watch?v=u427OvG0REk) |
| 135,026.0 | 135,026 | 1 | Enes Yilmazer | [Inside a Castle like MEGA MANSION in Phuket, Thailand](https://www.youtube.com/watch?v=0qMZ5dJzWys) |
| 115,779.0 | 115,779 | 1 | BradenBuildz | [I BOUGHT A CHEAP Chinese Excavator To Help An Old Lady, It Didn’t Go W](https://www.youtube.com/watch?v=h-2sNMfyzgI) |
| 111,366.4 | 556,832 | 5 | Prime Insights | [China's New Humanoid Robot Is Shocking The Entire World!](https://www.youtube.com/watch?v=5iFsRHIfTUQ) |
| 110,457.8 | 3,203,275 | 29 | Machines TV | [WOW!! 😱 EXTREME LAND FILLING SUCCESS! KOMATSU Bulldozer & Heavy Dump T](https://www.youtube.com/watch?v=HS51IziSUwY) |
| 103,110.8 | 927,997 | 9 | Bloomberg Originals | [How China’s Export Machine Is Beating Tariffs](https://www.youtube.com/watch?v=C4-e_p8SRZo) |
| 95,580.0 | 95,580 | 1 | Harvey on China | [China’s new fighter jet doesn’t make any sense.. until you look closel](https://www.youtube.com/watch?v=s2QWHpP3LbQ) |
| 87,899.0 | 1,670,081 | 19 | Lifeder | [CHINESE TECHNOLOGIES | Wonders of the Future](https://www.youtube.com/watch?v=sJWoyYrT6Kw) |
| 79,857.0 | 2,555,424 | 32 | Dentro del Mecanismo | [Las 5 Máquinas Más Gigantes de China que No Existen en Ningún Otro Lug](https://www.youtube.com/watch?v=ZW2sv8qJAzE) |
| 75,143.0 | 300,572 | 4 | Zoomlion Global | [Momentum keeps rising! ZOOMLION shines at bauma CHINA 2026](https://www.youtube.com/watch?v=jCsC8OWIEM8) |
| 73,371.4 | 1,687,543 | 23 | Laura Farms | [I Bought A MINI Tractor From China And THIS Arrived](https://www.youtube.com/watch?v=e98yVF7nFUQ) |
| 67,845.5 | 135,691 | 2 | Unique vision skills | [How High-Quality PCP Air Rifles Are Made | Inside a Modern Factory](https://www.youtube.com/watch?v=Q65quY1k7hI) |
| 62,979.3 | 818,731 | 13 | Bloomberg Originals | [The Technology Transforming China’s Factories | Bloomberg Primer](https://www.youtube.com/watch?v=iDJGz9NHZP4) |
| 57,652.7 | 864,791 | 15 | Machine Activities | [Heavy SANY spreading crusher run gravel to build a road through the fi](https://www.youtube.com/watch?v=niuYHMegWdU) |
| 52,008.3 | 520,083 | 10 | The China Reporter | [China's New TV Technology Could Make Traditional Televisions Obsolete](https://www.youtube.com/watch?v=31DGbn2w7zo) |
| 46,186.3 | 138,559 | 3 | Science Channel | [GIVING THANKS That These Products Were Made! | How it's Made | Science](https://www.youtube.com/watch?v=ySDpjzXY7_I) |
| 41,193.3 | 1,071,026 | 26 | the JaYoe Nation | [I Saw the Future of 3D Printing in Shenzhen, China](https://www.youtube.com/watch?v=3mgCDEhX_B4) |
| 40,675.0 | 976,199 | 24 | Ludwin | [The Reality of a Chinese Factory Worker is Crazy](https://www.youtube.com/watch?v=fdo4tkeg_ZM) |
| 32,598.0 | 554,166 | 17 | Mastodonte | [La Cosechadora Más Grande Del Mundo: Cómo Cosecha 100 Hectáreas En Un ](https://www.youtube.com/watch?v=UqZzRT02kg4) |

### Channels by repeatability (share of all listed videos ≥ 3× the channel's median)

| Channel | Subs | Outlier rate (listing) | DB videos | DB outliers |
|---|---|---|---|---|
| WELT Documentary | 1,270,000 | 0.381 | 1 | 1 |
| Military Factory | 65,800 | 0.366 | 4 | 4 |
| Machine Eye | 335,000 | 0.361 | 4 | 3 |
| Lifeder | 746,000 | 0.349 | 3 | 3 |
| Tech Vibe | 51,600 | 0.333 | 3 | 3 |
| History Expoxed | 122,000 | 0.33 | 1 | 1 |
| The China Reporter | 24,400 | 0.321 | 1 | 1 |
| Civil Mentors | 213,000 | 0.314 | 3 | 3 |
| Mandarin Tech | 76,300 | 0.313 | 3 | 3 |
| Miracle Process | 352,000 | 0.31 | 14 | 8 |
| Elliot Harrow | 2,560 | 0.308 | 2 | 2 |
| Hidden World Docs | 33,000 | 0.306 | 3 | 3 |
| Amazing Technology | 559,000 | 0.302 | 2 | 0 |
| Agriculture Insight | 264,000 | 0.297 | 3 | 3 |
| SatisFactory Process | 365,000 | 0.296 | 3 | 2 |
| Prime Insights | 112,000 | 0.295 | 3 | 3 |
| WheelFactor | 62,400 | 0.29 | 5 | 4 |
| Andresito | 288,000 | 0.29 | 3 | 3 |
| Free Documentary - Engin | 574,000 | 0.283 | 11 | 9 |
| D.Machinery | 1,010,000 | 0.278 | 6 | 4 |
| Frengen Engineering | 100,000 | 0.275 | 4 | 4 |
| NextGen Manufacturing | 176,000 | 0.271 | 7 | 5 |
| Extreme Machines | 68,200 | 0.262 | 2 | 2 |
| How To Make Things | 128,000 | 0.255 | 5 | 4 |
| BuildWitt | 678,000 | 0.251 | 6 | 4 |
| YouCanDo TV | 261,000 | 0.248 | 8 | 1 |
| EbikeSchool.com | 437,000 | 0.247 | 3 | 2 |
| Tech In Check | 38,900 | 0.242 | 2 | 2 |
| Industrial Nexus | 28,400 | 0.238 | 3 | 3 |
| Science Channel | 5,380,000 | 0.233 | 4 | 4 |

### Reading the table
- `×channel median` is the strongest single signal: it asks whether the *channel's own audience* over-responded to this video.
- `×subs` is only reported for channels with ≥ 1,000 subscribers; a huge ratio on a 100-sub channel is noise.
- Age-adjusted velocity (views/day) favours recent uploads; cross-check with `×channel median` before treating velocity as an outlier.
- Compilations, fails and children's content were excluded from this table but remain in the JSON with their scores.



---

# 5. Winning Video Patterns

## Winning Video Patterns — Reverse-Engineering the Strongest Videos

**Date:** 2026-11-29 · **Data:** `data/video_reverse_engineering.json` (90 top outlier-scored, niche-relevant videos; 57 annotated in depth), `data/outlier_video_database.json`, thumbnails in `data/raw/thumbnails/`.
**Inspection level, stated honestly:** no video was watched end-to-end. For 78 of 90 the title, thumbnail, description and chapter list were examined; for 12 only title and metadata. Narration, pacing and retention structure could not be inspected because transcripts are blocked from this environment (`research_logs/limitations.md`). Hooks below are taken from descriptions' first lines and chapter lists, which on these channels mirror the narration's opening claims. Everything here is **[judgement]** unless a number is cited.

### A. Topic psychology — what makes the winners interesting
| Mechanism | Examples (views, ×channel median) | How often it appears in the top 90 |
|---|---|---|
| **Price shock** — a number so low it seems impossible | $4,000 excavator (322K, ×77; 230K, ×55); $535 excavator (2.4M); $2,000 truck 5 years later (754K); $15,000 tractor vs Deere (236K, ×348) | 8 |
| **Paradox of place/scale** — a thing where it cannot be | hotel 88 m underground (1.0M); bridge above the clouds (1.7M); highway into the sea (614K, ×423); station on a mountain (1.1M) | 12 |
| **Outcome withheld** — "THIS arrived", "here's what happened" | Frengen (5.6M, ×140; 2.9M, ×72); Tom's Brook tractors (353K) | 6 |
| **Access** — inside a place you cannot enter | CAT factories (6.1M, ×43); Liebherr (3.0M); BYD megafactory (369K, ×98); mini-excavator factory (1.2M, ×30) | 14 |
| **Incumbent threatened** — a brand the viewer knows | Cummins "copied… then made it better" (159K, ×19); Deere monopoly (236K); Windrose in Texas (102K) | 6 |
| **Contrarian verdict** — "already failing", "they suck", "the catch" | 3D-printed houses (3.4M, ×11); long-term reviews (1.4M, ×18) | 4 |
| **Surprising result after time** | 1 year/50 hours; 5 years later; 4 years later | 3 |
| **Pure spectacle** (raw footage, fails, compilations) | CAT 395 in a pit (4.1M, ×123); fails (2.1M, ×108) | 20 — a different business; excluded from recommendations |

**Reading:** every winner in the documentary group answers one question the viewer already has (how can it be that cheap / that big / in that place / what did they find). None of the 57 annotated documentary winners is a generic "China is amazing" piece; the ones that read that way (History Expoxed, Lifeder compilations) are generalist-channel or compilation outliers.

### B. Title psychology — exact structures that recur
1. **How [actor] Built the Impossible [object] (+ number)** — NextGen Manufacturing ×7 in the top 90, Military Factory, Hidden World Docs. Number usually in the description's first line, not the title.
2. **$[price] + verb of consequence** — "$4,000 excavator changed an entire industry", "$15,000 tractor just destroyed Deere's monopoly", "$535 mini excavator…". Price first, consequence second.
3. **Inside [brand/place] + superlative** — "Inside BYD's Megafactory — the world's most advanced…", "Inside Liebherr: creating the largest…", "Caterpillar Manufacturing: inside the factories building behemoths".
4. **[Brand] copied/killed/lost + twist** — "China copied the legendary 12-valve Cummins — then made it BETTER"; "Mack Maxidyne: the engine that killed the twin stick"; "SANY took the excavator crown…".
5. **[Country] let/did X — [time] later, here's what happened** — Elliot Harrow ×2, EbikeSchool, Mike festiva.
6. **Declarative verdict** — "3D-printed houses are already failing", "China's factories are in another world".
Structures that appear in the top 90 only on channels with a pre-existing audience: "shocking the entire world", "America can't believe", question-mark titles (12 of 383 recent DB videos, none over 1M).

### C. Thumbnail psychology (from the sheets)
- **Photoreal single object fills the frame; text absent or 2–4 words** — CAT 395, CAT 797 tyres, Liebherr crane, chainsaw line, grader on gravel, Beipanjiang bridge.
- **Price or time overlay in contrast** — "$4,000 CHANGED EVERYTHING", "$2,000 / FIVE YEARS LATER", "DAY 1 | DAY 2".
- **Declarative provocation beats question** — "THE 'FAKE' IS BETTER", "THEY SUCK", "IT NEVER RUNS OUT", "FACTORY BUILT", "CHINA IS UNREAL". Question text ("END OF TV?", "TSMC IS TERRIFIED?") appears only on consumer-tech and celebrity pieces.
- **"FULL DOCUMENTARY / FULL FACTORY TOUR / (Full Process)" badges** on the factory and megaproject winners.
- **Crate / container** as the universal "cheap Chinese machine" cue (Frengen ×3, HappilyEverHanks, Laura Farms).
- **Workers for scale** on every mining and heavy-machine winner.
- **Politician faces** only on channels serving South-Asian or consumer-tech audiences (History Expoxed, Prime Insights, The China Reporter, Tech In Check); never on the machinery winners.

### D. Video structure (from chapter lists; narration not inspected)
- **Build chronology** (overview → site → foundations → structure → test) for megaprojects: NextGen, Military Factory, FD Engineering.
- **Problem → price → alternative** spine for brand-threat stories: China Next's "$404,000 trap → $12 sensor → permission fees → lawsuit → Weifang factory → $15,000 alternative" is the best-documented example; grievance first, machine second.
- **Hype → how it works → why it fails → case** for contrarian verdicts (Megaprojects).
- **Arrival → unboxing → start → first test** for purchase reveals.
- **Six-chapter structure** is near-universal (YouTube chapter UI); winners state the key number in the first description line (e.g., "565 metres", "$30,000–$60,000", "every 30 seconds").
- Lengths: documentary winners cluster at 14–31 minutes; the 50-min TV docs and 60–150-min compilations are a different audience.

### E. Repeatability — what is a format and what was a one-off
| Repeatable (works across channels and uploads) | One-off / burnt / not transferable |
|---|---|
| How-built-impossible build chronology (NextGen 70 videos, median 178K) | "Even Americans can't believe" phrase (Hidden World Docs: 5 hits then <300) |
| Inside-the-factory with a number (FD, Miracle Process, Tech In Check's 98× outlier) | Xi/politician thumbnails for the US machinery audience |
| Price-led economics ($4,000 series on JEFFSCAVATOR; two hits) | "Shocking the entire world" (Prime Insights, Technology Future decay) |
| Single-machine deep dive (Earthmovers median 82K) | Animal-shock raw footage (Machines TV ×1,739 — bait) |
| Brand/engine history (Heavymatic median 71K) | Celebrity (Musk) megaprojects |
| Head-to-head showdown (Massive Machina 568K on 5.5K subs) | Question-mark titles |
| Verdict after time ("1 year / 5 years later") | 60–150-min compilations (collapsing on their own channels) |
| Case study "[country] let X in — here's what happened" (Harrow ×2) | News spikes (XCMG fraud, excavator attack) — usable once, quickly |

### F. What Gritty Industry should take from this
1. Lead with the viewer's existing question (price, place, brand) and answer it in the first line of the description and the first ten seconds.
2. Use the six-chapter spine; put the number in chapter 1.
3. Rotate the seven repeatable formats; never two of the same in a row.
4. Photoreal single-object thumbnails with declarative text; keep the American object in frame; no politicians.
5. Keep 15–22 minutes; do not drift into compilations.
6. When transcripts arrive, verify the hook claims above against the actual first 30 seconds of the top 20 and update `data/video_reverse_engineering.json` (`inspection_level: transcript`).



---

# 6. Packaging Intelligence (Titles and Thumbnails)

## Packaging Intelligence — Titles and Thumbnails

**Date:** 2026-11-29 · **Data:** `data/title_patterns.json` (24 regex-defined structures with niche medians and own-channel medians), `data/thumbnail_patterns.json` (10 patterns), `research_logs/thumbnail_observations.md`, `data/own_video_analytics.json`. Niche medians are approximate public views over 1,694 recent long-form videos from the search sweep; own-channel numbers are measured.

### 1. What the niche rewards (titles)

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

### 2. Title rules for Gritty Industry (derived)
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

### 3. Thumbnails — what the top of the niche looks like
From the 60 largest recent niche videos (`research_logs/thumbnail_observations.md`): photoreal single scenes dominate; text is absent or 2–4 declarative words; one object fills the frame; workers for scale; split-screens are rare above 1M; politician faces appear only on talking-head/news brands.

From Gritty Industry's 40 (measured CTR): top-5 CTR 6.0–8.7% all with an iconic American object and a stake question; bottom-12 include five Xi-face thumbnails and abstract text; the "IN TROUBLE?" template reused five times decayed from 3,023 to 674 views.

### 4. Thumbnail rules for Gritty Industry
- **One iconic American object** whenever the story touches America (CAT yellow, Deere green, Peterbilt red, school-bus yellow, a dealer lot).
- **Photoreal single-machine framing by default** (TH-02); split-screen only for showdowns (TH-07); crate/driveway for import stories (TH-05); hi-vis worker for scale on mining/loader videos (TH-06).
- **2–4 words, declarative preferred** (TH-03): "CAT CAN'T MATCH THIS", "BUILT IN GEORGIA", "$75K vs $140K", "NO COMPUTER". Question marks only when the stake is concrete ("END OF CAT?" worked; "WHO OWNS THESE?" did not).
- **Numbers in pairs** (TH-04): a lone "14,000 TONS" failed; "$75K vs $140K" carries the story.
- **No politician faces** (TH-08). Flags small or absent (TH-10).
- **Rotation**: no two consecutive uploads with the same layout, colour scheme or text style. Keep a layout log.
- **Reduce the AI-composite look** in favour of photoreal manufacturer/press imagery where licensing permits; keep AI generation for mock-ups and when no still exists.
- **"FULL PROCESS" badge** (TH-09) on factory tours and rebuilds.

### 5. Do patterns behave differently by category? [measured, approximate]
- *Compact equipment / imports*: price-anchored and purchase-reveal structures dominate (JEFFSCAVATOR, HappilyEverHanks, Frengen).
- *Heavy machinery*: brand + model + superlative or showdown (Mega Machines, Massive Machina, Earthmovers).
- *Trucks and engines*: brand history and "coming for Kenworth/Peterbilt" (Heavymatic, Elliot Harrow).
- *Farm equipment*: nostalgia, simplicity, dealer-distrust, overstock (Jack Callahan, Hank Mercer, Roy Harwick, True Machines).
- *Megaprojects*: "how X built the impossible Y" (NextGen, Military Factory) — strong in general, weak on Gritty Industry's audience.
- *Consumer tech*: "could make X obsolete" (The China Reporter, Prime Insights) — strong there, failed on Gritty Industry four times.

### 6. A/B tests worth running in the first 30 days
1. Declarative vs question thumbnail text on the same video (YouTube's Test & Compare).
2. Photoreal press image vs AI composite for a showdown video.
3. Price-pair title vs brand-first title for OPP-001.
Record results in `data/research_history.json`.



---

# 7. Competitive Gaps

## Competitive Gaps and Untapped Opportunities

**Date:** 2026-11-29 · **Inputs:** `reports/competitor_landscape.md`, `reports/channel_diagnosis.md`, `data/raw/title_pattern_stats.json`, `research_logs/web_research_notes.md`. Gap claims are **[judgement]** grounded in the listed measurements; demand numbers are public view counts.

### 1. What the niche over-serves (do not add to the pile)
- **"China shocks America / Americans can't believe"** megaproject narration — dozens of channels, phrase burnout documented on Hidden World Docs, Machine Eye, Technology Future, China Next (`competitor_landscape.md` §4).
- **"X Killer / Destroyed X's Empire / Could Replace X Forever"** — Gritty Industry, Elliot Harrow, China Next, Digforge, Scale & Steel, Farm Iron Report; across 1,694 recent long-form niche videos the "killer/rival" group has a median of ~6.5K views and only 6 of 47 passed 100K (`data/raw/title_pattern_stats.json`).
- **Ambient process compilations** — saturated by channels with 10M+ catalogues; newest uploads collapsing.
- **Consumer electronics vs Western brands** — owned by The China Reporter / Prime Insights with a younger audience; Gritty Industry's four attempts medianed 639 views.

### 2. Gaps with evidence of demand and no faceless owner

| # | Gap | Evidence of demand | Who half-covers it | Why Gritty Industry fits |
|---|---|---|---|---|
| G1 | **Chinese machine vs CAT/Komatsu/Deere head-to-head showdown** (specs, price, test results, teardown findings) | Massive Machina: D11 vs D475 568K, CAT vs Komatsu/Deere 55–105K on a 5.5K-sub channel; Newman Tractor SANY vs Bobcat 162K; Rockhill "We Tested 6 Excavators" 82K | Massive Machina (Western-only), dealers (on camera) | Audience already proved it clicks CAT/Deere; the showdown replaces the burnt "Killer" with a verdict format |
| G2 | **Chinese machines built or sold *in* America** (SANY Peachtree City GA, LiuGong Katy TX electric lineup Jul 2026, BYD/RIDE Lancaster CA buses, Windrose California plant) | Newman Tractor's 2-min SANY GA plant tour 183K; GI's own "already in America" titles were its best CTRs (8.4–8.7%) | Nobody faceless; news snippets only | "Already here" without a politics frame; US footage available from dealers/press |
| G3 | **Economics explainers with a price in the title** ($4,000 excavator, $400K vs $2M fire truck, $75K vs $140K excavator) | JEFFSCAVATOR 321K/229K; Inside China Business fire truck 293K; GI's own 157K video led with "$140,000 vs $75,000" in its description | JEFFSCAVATOR (on camera, 5–10 min) | A 15–20 min faceless breakdown of *why* the price gap exists is unowned |
| G4 | **Brand history with a China epilogue** ("the engine that built Cummins — and the licensed Chinese version", "how CAT lost excavators to SANY in 2020") | Heavymatic CAT history 1.4M, Peterbilt 501K, Mack Maxidyne 317K; Hank Mercer "Caterpillar's China Problem" 79K | Heavymatic (no China angle) | Combines a proven high-floor format with GI's proven subject |
| G5 | **"This country let Chinese machines in — here's what happened" case studies** (Brazil tractors: 67% of imports Chinese in H1 2026; Chile/Indonesia electric mining fleets; Fortescue's 150–200 XCMG trucks) | Elliot Harrow "This Country Let Chinese Trucks In With ZERO Tariffs" 101K, "Traded Volvo for Chinese Trucks — 4 Years Later" 21K on 2.5K subs | Elliot Harrow (trucks only) | Natural-experiment framing; avoids the US-tariff dead end (Harrow's tariff-only video: 1.2K) |
| G6 | **Dealer-lot, overstock and auction stories** (unsold combines, Chinese equipment auction prices, government surplus) | Hank Mercer 91K; JEFFSCAVATOR auction results 83K; Our Life In Trees auctions 12K | Hank Mercer (farm only) | Audience distrust of dealers is a core value (Jack Callahan 317K/73K) |
| G7 | **The no-computer / no-DEF simple machine** (right-to-repair grievance; Chinese simple tractors and engines as the "old-school" alternative) | Roy Harwick 165K on 1,060 subs; Farm Iron Report 17K on 124 subs; Jack Callahan "6 Old Tractors Nobody Wants" 317K | Tiny farm channels | Fits 55+ audience; links Chinese simplicity to a Western grievance rather than a threat |
| G8 | **Electric mining fleet transition** (Fortescue/XCMG 240-t trucks 2028–30, world's biggest electric loader, Huaneng Yimin 100 autonomous electric trucks, Chuquicamata trials) | GI's own "100 Driverless Mining Trucks" got 479 views with a 2.0% CTR — *topic* unproven on GI; Earthmovers Media mining deep dives 461–636K; BuildWitt 210-tonne truck 1.9M | News sites; no documentary owner | Strong 2026 news flow + manufacturer footage; must be packaged as a machine story, not a policy story |
| G9 | **Contrarian / skeptical angle on Chinese machinery** ("the catch", failures, warranty, parts, resale) | Megaprojects "3D-Printed Houses Are Already Failing" 3.3M; JEFFSCAVATOR "DON'T Buy a Chinese Mini Excavator Until You Watch This" 159K; Dirt Monkey "Shocking Truth Behind Chinese Equipment" 365K; China's Biggest Machines "$1,500 Chevy 350 — Then Comes the Catch" 83K | Owner-review channels | Differentiates from the uniform "China wins" chorus; credible with a 45+ audience; also the policy-safe direction |
| G10 | **bauma CHINA 2026 / ConExpo 2026 machine round-ups** (show just ended 27 Nov 2026) | Our Life In Trees bauma tour 7.5K (small on-camera); XCMG live stream 37K; trade-show titles in the sweep median 7.5K | Manufacturer channels | Time-limited; useful as a quick-turn upload while the footage is fresh, not as a pillar |

### 3. Should Gritty Industry specialise further? [judgement from measured groupings]
Yes — in one direction and with one rule.
- **Direction:** *heavy machinery and commercial vehicles* (excavators, loaders, dozers, mining trucks, semis, tractors, engines). This is the only macro-subject with a median above 3K views on the channel (25 videos, median 3,023; everything else 566–1,027), and it is where the high-floor peers live (Heavymatic, Earthmovers Media, Massive Machina, BuildWitt).
- **Rule:** every video needs an *American reference point the audience recognises on sight* (CAT, Deere, Cummins, Peterbilt, Kenworth, Mack, Bobcat, Komatsu, a yellow school bus, a dealer lot) — the named-rival effect was 8× in median views on the channel — but the reference point should be a *comparison, history or verdict*, not a "Killer" threat.
- **Drop:** consumer tech, chips, nuclear, pharma, politics-led framing, generic "China built the impossible X" megaprojects without a machine at the centre (the channel's crane/bridge-builder videos got 427–1,420 views despite the format's strength elsewhere — GI's audience is machine people, not megaproject people).

### 4. New content clusters proposed (feed `data/content_opportunities.json`)
1. **Showdowns** (G1) — "SANY SY500H vs CAT 349: the numbers", "LiuGong 856HE vs CAT 966 electric".
2. **Made/sold in America** (G2) — SANY Georgia, LiuGong Texas, RIDE/BYD Lancaster, Windrose California.
3. **Price-gap economics** (G3) — the $4,000 excavator, the $400K fire truck, the $75K SY-series.
4. **Brand history + China epilogue** (G4) — Cummins 5.9/DCEC, CAT vs SANY 2020, Komatsu's China retreat.
5. **Natural experiments** (G5) — Brazil tractors, Chile copper mines, Fortescue.
6. **Dealer lots and auctions** (G6).
7. **Simple machines** (G7) — no-computer tractors, mechanical diesels.
8. **Electric mining transition** (G8).
9. **The catch** (G9) — skeptical verdicts.
10. **Show round-ups** (G10) — bauma CHINA 2026, timed.



---

# 8. Content Opportunities (32 scored)

## Content Opportunities — Gritty Industry

**Generated:** 2026-11-29T20:21:24Z from `data/content_opportunities.json` (32 opportunities). Scores follow the 100-point rubric in that file; they are analyst judgement constrained by evidence, not view predictions. Tiers: {'highest_priority': 6, 'strong': 18, 'experimental': 8}.

### Ranked backlog

| Rank | ID | Score | Tier | Cluster | Main title | Best comparable (views) | Difficulty |
|---|---|---|---|---|---|---|---|
| 1 | OPP-001 | 88 | highest_priority | 1 Showdowns | SANY vs Caterpillar: We Compared the $75,000 Excavator to the $140,000 One | Massive Machina — 568,000 | low |
| 2 | OPP-004 | 83 | highest_priority | 4 Brand history + China epilogue | The Cummins 5.9 Built America's Pickups. China Now Builds More of Them Than Cummins Does. | Heavymatic — 1,400,000 | low |
| 3 | OPP-012 | 82 | highest_priority | 4 Brand history + China epilogue | SANY Took the Excavator Crown From Caterpillar in 2020. CAT Just Had Its Best Quarter Ever. Here Is Why. | Heavymatic — 1,400,000 | low |
| 4 | OPP-003 | 80 | highest_priority | 3 Price-gap economics | How China Sells a $4,000 Excavator — the Real Cost Breakdown vs a $36,000 Kubota | HAXMAN — 3,101,589 | low |
| 5 | OPP-030 | 80 | highest_priority | 2 Made/sold in America | Thousands of Americans Are Buying $5,000 Chinese Excavators. Here Is What Actually Arrives. | Frengen Engineering — 5,613,929 | medium |
| 6 | OPP-032 | 80 | highest_priority | 3 Price-gap economics | Where the Other $65,000 Goes: Why a SANY Costs $75K and a CAT Costs $140K | JEFFSCAVATOR — 229,734 | low |
| 7 | OPP-002 | 77 | strong | 2 Made/sold in America | Inside the Georgia Plant Where China's SANY Builds Excavators for America | Newman Tractor — 183,000 | medium |
| 8 | OPP-005 | 76 | strong | 5 Natural experiments | Brazil Let Chinese Tractors In. Two Years Later, Here Is What Happened to John Deere. | Jack Callahan — 317,000 | medium |
| 9 | OPP-006 | 75 | strong | 8 Electric mining transition | Fortescue Is Replacing Its Caterpillar Fleet With 200 Chinese Electric Trucks — Here Is the Machine | BuildWitt — 1,900,000 | medium |
| 10 | OPP-015 | 73 | strong | 4 Brand history + China epilogue | Kenworth Is Retiring the W900. China's 660-HP Road-Train Truck Wants Its Buyers. | Heavymatic — 501,000 | low |
| 11 | OPP-025 | 73 | strong | 2 Made/sold in America | A Chinese Electric Semi Just Delivered in Texas Despite a 100% Tariff — Here Is How | WheelFactor — 249,073 | low |
| 12 | OPP-007 | 72 | strong | 9 The catch | The Catch With $5,000 Chinese Excavators — What Owners Report After 2 Years | Megaprojects — 3,389,863 | low |
| 13 | OPP-016 | 72 | strong | 2 Made/sold in America | The Chinese School Bus Factory in California — and Why Blue Bird Wants It Gone | Tech In Check — 368,742 | low |
| 14 | OPP-008 | 70 | strong | 2 Made/sold in America | A Chinese Company Is Now Selling Electric Loaders From Texas — Inside LiuGong North America | SaskDutch Kid — 53,173 | low |
| 15 | OPP-018 | 70 | strong | 1 Showdowns | SANY vs Bobcat vs a $7,000 No-Name: Three Mini Excavators, One Job, Three Prices | Newman Tractor — 162,441 | low |
| 16 | OPP-010 | 69 | strong | 7 Simple machines | Farmers Want a Tractor With No Computer. China Still Builds One. | Jack Callahan — 317,000 | medium |
| 17 | OPP-011 | 68 | strong | 3 Price-gap economics | A Fire Truck Costs $2 Million and Takes 4 Years in America. China Builds One for $400,000 in Six Weeks. | Inside China Business — 293,000 | low |
| 18 | OPP-013 | 68 | strong | 1 Showdowns | The Electric Chinese Loader vs the Diesel CAT: Cost Per Hour, Side by Side | Massive Machina — 568,000 | low |
| 19 | OPP-021 | 68 | strong | 4 Brand history + China epilogue | Komatsu Spent 50 Years Catching Caterpillar. Then China Arrived. | Earthmovers Media — 461,012 | low |
| 20 | OPP-029 | 68 | strong | 1 Showdowns | Shantui vs Caterpillar D8T: the World's Best-Selling Bulldozer Isn't a CAT | Massive Machina — 568,000 | low |
| 21 | OPP-023 | 67 | strong | 6 Dealer lots and auctions | New $1 Million Combines Are Rotting on Dealer Lots. A Chinese One Costs $300,000. | Jack Callahan — 317,000 | medium |
| 22 | OPP-026 | 67 | strong | 1 Showdowns | China's 4,000-Ton Crane vs Germany's Liebherr LR 13000 — Who Can Lift More? | Free Documentary - Eng — 3,040,559 | low |
| 23 | OPP-014 | 65 | strong | 5 Natural experiments | The World's Biggest Copper Mine Tested Chinese Electric Trucks on a 200 km Haul — Here Is What Happened | BuildWitt — 1,900,000 | medium |
| 24 | OPP-031 | 65 | strong | 9 The catch | Mechanics Took Apart a Chinese Excavator. Here Is What They Found Inside. | Earthmovers Media — 999,000 | high |
| 25 | OPP-009 | 64 | experimental | 6 Dealer lots and auctions | Chinese Excavators Are Flooding US Auctions — Here Is What They Actually Sell For | Hank Mercer — 91,000 | medium |
| 26 | OPP-024 | 64 | experimental | 4 Brand history + China epilogue | The Biggest Diesel Engine Maker on Earth Isn't Cummins. It's a Company You've Never Heard Of. | Heavymatic — 317,000 | low |
| 27 | OPP-027 | 64 | experimental | 7 Simple machines | America's Most Wanted Engine Has No Computer. China Still Builds It New. | Jack Callahan — 317,000 | low |
| 28 | OPP-017 | 63 | experimental | 10 Show round-ups | bauma CHINA 2026: the 7 Machines That Will Actually Reach American Job Sites | Zoomlion Global — 300,534 | low |
| 29 | OPP-020 | 63 | experimental | 9 The catch | XCMG Is the World's #3 Equipment Maker. In Canada It Is Facing Fraud Charges. | Global News — 300,160 | medium |
| 30 | OPP-019 | 61 | experimental | 8 Electric mining transition | China Replaced 100 Caterpillar Drivers With Nobody — a Year of Driverless Electric Mining Trucks | BuildWitt — 1,900,000 | low |
| 31 | OPP-022 | 61 | experimental | 3 Price-gap economics | China Is Selling Brand-New Chevy 350 V8s for $1,500 — Here Is the Catch | Elliot Harrow — 158,751 | medium |
| 32 | OPP-028 | 58 | experimental | 5 Natural experiments | Indonesia Just Bought 200 Chinese Electric Dump Trucks for Its Coal Mines — Here Is the Machine | BuildWitt — 1,900,000 | low |

### Opportunity details

#### OPP-001 — SANY SY500H vs Caterpillar 349: spec-by-spec, price, dealer support, resale — the verdict
**Score 88 (highest_priority, confidence high)** · cluster: 1 Showdowns · difficulty low · competition medium

**Why:** The audience's proven click (CAT vs SANY) delivered as a comparison with a verdict instead of a "killer" threat; the showdown format carries 55–568K on a 5.5K-sub channel.

**Demand evidence:** Massive Machina D11 vs D475 568K and CAT vs Komatsu/Deere 55–105K; Newman Tractor SANY vs Bobcat 162K; Rockhill 6-excavator test 81K; GI's own CAT-vs-SANY video 157K.

**Comparable videos:**

- [MONSTER Bulldozer Showdown D-11 vs D-475 Who Wins?](https://www.youtube.com/watch?v=y4qqegwXclc) — Massive Machina — 568,000 views (approximate_listing)
- [Caterpillar D11 vs Komatsu D575A Who Is the King of Bulldozers?](https://www.youtube.com/watch?v=PKiU4az6fv8) — Massive Machina — 105,000 views (approximate_listing)
- [Mini EXCAVATOR Showdown! SANY Vs New Holland Vs Bobcat](https://www.youtube.com/watch?v=azD-J7xK-BE) — Newman Tractor — 162,441 views (approximate_public)
- [We Tested 6 Excavators for 2 Days — Here is the Winner](https://www.youtube.com/watch?v=1tuYJ6zcSzw) — Rockhill farm  — 81,734 views (approximate_public)
- [China Built a Caterpillar Killer — And It Costs Half as Much](https://www.youtube.com/watch?v=2jTOpL00puc) — Gritty Industry — 157,100 views (measured_studio)

**Own-channel evidence:** 2jTOpL00puc 157,100 views / 6.0% CTR; dMcTEWngyGk ("$200K Excavator Is Destroying CAT") 3,023 — the threat phrasing decayed, the subject did not.

**News hooks:** SANY 2025 net profit +41% (Apr 2026); Caterpillar Q3 2026 sales +17%, record backlog; Chinese OEMs raised excavator prices May 2026

**Title:** SANY vs Caterpillar: We Compared the $75,000 Excavator to the $140,000 One
- Alt 1: The SANY SY500H vs the CAT 349 — Every Number, Side by Side
- Alt 2: What a $75,000 SANY Excavator Actually Gives Up Against a $140,000 CAT

**Thumbnail:** Photoreal split: red SANY left, yellow CAT right, both filling frame; text "$75K vs $140K"; no flags needed (TH-07/TH-04).

**Hook:** "Same 50-ton class, same job. One costs $140,000, the other $75,000. By the end of this video you will know exactly where the $65,000 went."

**Story:** Spec table → price breakdown → dealer/parts reality (SANY America Georgia) → resale data → verdict. 15–18 min.

**Footage:** manufacturer films (SANY Group, Caterpillar), SANY America press, dealer walkarounds, stock quarry footage

**Risks:** must be factually careful on specs/prices (cite SANY America list prices); CAT fans in comments if the verdict is one-sided

**Score rationale:** Demand 18/20: the exact subject produced GI's 157K and the showdown format has outliers at tiny scale. Outlier 13/15: 568K on 5.5K subs. Relevance 15/15: heavy machinery + CAT. Competition 8/10: no faceless Chinese-vs-CAT showdown exists. Packaging 9/10: two-price thumbnail. Freshness 7/10: evergreen plus 2026 price-hike hook. Feasibility 9/10: abundant footage. Retention 4/5: comparison structure holds. Monetisation 5/5: US/CA/AU heavy-equipment audience RPM.

**Sources:** https://www.youtube.com/watch?v=y4qqegwXclc · https://www.youtube.com/watch?v=azD-J7xK-BE · https://www.sanyamerica.com/2026/03/03/20-years/ · https://www.caixinglobal.com/2026-05-12/chinas-machinery-giants-hike-excavator-prices-to-offset-rising-costs-102443317.html

---

#### OPP-004 — The Cummins 5.9: the engine that built America's pickups — and the licensed Chinese version (DCEC) that outsells it
**Score 83 (highest_priority, confidence high)** · cluster: 4 Brand history + China epilogue · difficulty low · competition low

**Why:** Heavymatic proves engine/brand history carries 300K–1.4M for this audience; Elliot Harrow's "China copied the 12-valve Cummins" hit 158K on 2.5K subs; GI's own Cummins video (9.3K) was its 6th best. A documented, accurate version (Dongfeng Cummins is a 30-year licensed JV) beats the clone myth.

**Demand evidence:** Heavymatic Mack Maxidyne 317K, CAT history 1.4M, Peterbilt 501K; Elliot Harrow Cummins 158K; GI Cummins Killer 9.3K.

**Comparable videos:**

- [Mack Maxidyne: The Engine That Killed the Twin Stick](https://www.youtube.com/watch?v=9TPfQWHGajU) — Heavymatic — 317,000 views (approximate_listing)
- [The Entire History of Caterpillar Inc.](https://www.youtube.com/watch?v=46_EC6teOqg) — Heavymatic — 1,400,000 views (approximate_listing)
- [China Copied the Legendary 12-Valve Cummins — Then Made It BETTER](https://www.youtube.com/watch?v=BnIKrcU2yOQ) — Elliot Harrow — 158,751 views (approximate_public)
- [China Built a Cummins Killer — And It Uses Less Fuel](https://www.youtube.com/watch?v=EnwI4U8WQRk) — Gritty Industry — 9,292 views (measured_studio)
- [The ENTIRE History of Peterbilt](https://www.youtube.com/watch?v=f5Wzvyd7lPk) — Heavymatic — 501,000 views (approximate_listing)

**Own-channel evidence:** EnwI4U8WQRk 9,292 views / 6.73% CTR.

**News hooks:** Cummins 50-year China partnership (People's Daily, May 2026); DCEC B-series 5.9 L long blocks on export sites/eBay; Locally made Cummins engine to hit market 2027 (Jamestown NY)

**Title:** The Cummins 5.9 Built America's Pickups. China Now Builds More of Them Than Cummins Does.
- Alt 1: The Engine That Made Cummins — and the Chinese Factory That Makes It Now
- Alt 2: Dongfeng Cummins: How a Licensed Copy of the 12-Valve Became the World's Most-Built Diesel

**Thumbnail:** Photoreal 12-valve Cummins block, red "CUMMINS" vs red "东风康明斯" badge, text "WHO BUILDS IT NOW?" or declarative "MADE IN WUHAN" (TH-02/TH-03).

**Hook:** "The 12-valve Cummins is the most loved diesel in America. The factory that builds the most of them is in Wuhan, and it has Cummins' permission."

**Story:** 1989 Dodge Ram deal → why the 12-valve is legendary → 1995 Dongfeng JV → volumes today → the grey-market blocks → what it means for the next Cummins. 18 min.

**Footage:** Cummins archival/press, DCEC corporate films, Dodge Ram archival (fair-use stills), engine stock, eBay/listing screenshots

**Risks:** keep "copy" claims accurate (licensed JV, not theft)

**Score rationale:** Demand 15. Outlier 12. Relevance 14. Competition 8. Packaging 9. Freshness 6. Feasibility 9. Retention 5. Monetisation 5.

**Sources:** https://www.youtube.com/watch?v=9TPfQWHGajU · https://www.youtube.com/watch?v=BnIKrcU2yOQ · https://en.people.cn/n3/2026/0522/c90000-20459262.html

---

#### OPP-012 — How Caterpillar lost the excavator crown to SANY in 2020 — and why CAT is still bigger than ever (Q3 2026: +17%)
**Score 82 (highest_priority, confidence high)** · cluster: 4 Brand history + China epilogue · difficulty low · competition medium

**Why:** Heavymatic's CAT history did 1.4M; Hank Mercer's "CAT's China problem" 79K; the twist (CAT lost excavator volume yet posted record results) is a contrarian, accurate story that respects the CAT-loyal audience.

**Demand evidence:** Heavymatic CAT history 1.4M; Hank Mercer 79K; Heavymatic XCMG vs CAT/Komatsu 93K; GI 157K.

**Comparable videos:**

- [The Entire History of Caterpillar Inc.](https://www.youtube.com/watch?v=46_EC6teOqg) — Heavymatic — 1,400,000 views (approximate_listing)
- [Caterpillar’s China Problem: It’s Worse Than You Think!](https://www.youtube.com/watch?v=gwFr9ACo8O8) — Hank Mercer — 79,892 views (approximate_public)
- [XCMG: China’s Answer to Caterpillar and Komatsu](https://www.youtube.com/watch?v=r-b7kJc5GAA) — Heavymatic — 93,670 views (approximate_public)
- [China Built a Caterpillar Killer — And It Costs Half as Much](https://www.youtube.com/watch?v=2jTOpL00puc) — Gritty Industry — 157,100 views (measured_studio)

**Own-channel evidence:** 2jTOpL00puc 157K; Z_miulWocjg ("This Video Will Change the Way You See Caterpillar Forever") 755 — vague framing failed.

**News hooks:** Yellow Table 2026: CAT #1 $37.5B, XCMG #3, SANY #6; SANY led global excavator units 2020 (Off-Highway Research); CAT Q3 2026 sales +17%, record backlog

**Title:** SANY Took the Excavator Crown From Caterpillar in 2020. CAT Just Had Its Best Quarter Ever. Here Is Why.
- Alt 1: How Caterpillar Lost Excavators to China — and Won Anyway
- Alt 2: Caterpillar vs SANY: the Real Scoreboard (2020–2026)

**Thumbnail:** Yellow CAT 395 and red SANY side by side, scoreboard overlay "2020: SANY / 2026: CAT $37.5B" (TH-07/TH-04).

**Hook:** "In 2020 a company most Americans had never heard of sold more excavators than Caterpillar. Six years later Caterpillar reported its best quarter in history. Both things are true."

**Story:** CAT history → China's rise (SANY/XCMG) → 2020 crossover → where CAT retreated (China) and where it won (mining, energy, data-centre gensets) → what the next decade looks like. 18 min.

**Footage:** CAT press/investor material, SANY Group films, Yellow Table data screens, stock

**Risks:** must get the Yellow Table and 2020 excavator claims right

**Score rationale:** Demand 14. Outlier 11. Relevance 15. Competition 7. Packaging 8. Freshness 8. Feasibility 9. Retention 5. Monetisation 5.

**Sources:** https://www.caterpillar.com/en/news/corporate-press-releases/h/3q26-results-caterpillar-inc.html · https://www.youtube.com/watch?v=46_EC6teOqg

---

#### OPP-003 — Why a Chinese mini excavator costs $4,000: the full cost stack vs a $36,000 Kubota
**Score 80 (highest_priority, confidence high)** · cluster: 3 Price-gap economics · difficulty low · competition medium

**Why:** The single most-watched *explainer* topic in the segment (321K + 229K on a 10.8K-sub owner channel) has no faceless documentary owner; the 55+ buyer audience wants the economics, not the hype.

**Demand evidence:** JEFFSCAVATOR 321K/229K; HappilyEverHanks $535 excavator 2.4M; Frengen "what it REALLY costs to import" 446K; HAXMAN Walmart excavator 3.1M.

**Comparable videos:**

- [How a $4,000 Chinese Excavator Changed an Entire Industry](https://www.youtube.com/watch?v=lm4UVGU6qBY) — JEFFSCAVATOR — 321,690 views (approximate_public)
- [The Real Reason China Can Sell a $4,000 Excavator](https://www.youtube.com/watch?v=s8ZxURYGaUo) — JEFFSCAVATOR — 229,734 views (approximate_public)
- [You Can Buy a $535 Mini Excavator from China...](https://www.youtube.com/watch?v=gW8foxXtMNo) — HappilyEverHanks — 2,392,211 views (approximate_public)
- [What it REALLY costs to import an excavator from China — and what you actually get](https://www.youtube.com/watch?v=Rt6rWz5mcxw) — Frengen Engineering — 446,000 views (approximate_listing)
- [I Bought A Walmart Excavator (Cheaper Than A Lawnmower!)](https://www.youtube.com/watch?v=cMbFhF3q-LM) — HAXMAN — 3,101,589 views (approximate_public)

**Own-channel evidence:** GI has not covered mini excavators; its $-led CAT title (157K) shows price works for this audience.

**News hooks:** US tariff stack on Chinese construction equipment (Section 301 + 15%); UK anti-dumping 18.8–40%; Chinese OEM excavator exports +33% H1 2026

**Title:** How China Sells a $4,000 Excavator — the Real Cost Breakdown vs a $36,000 Kubota
- Alt 1: The $4,000 Chinese Excavator: Where the Money Goes (and Where It Doesn't)
- Alt 2: A Mini Excavator for the Price of a Lawnmower — Here Is How It's Possible

**Thumbnail:** Crate on a US driveway with a mini excavator half-visible, "$4,000" large, small "vs $36,000" (TH-05/TH-04).

**Hook:** "Four thousand dollars. That is the delivered price of a working excavator from China. A Kubota that does the same job is thirty-six thousand. This is where the thirty-two thousand goes."

**Story:** Cost stack (steel, engine, labour, no dealer margin) → shipping and tariffs → what you give up (parts, warranty, resale) → auction data → verdict. 15 min.

**Footage:** OEM factory films (Rippa-type OEMs, Frengen's factory visit as reference), stock, owner footage citations, auction listings (screens)

**Risks:** owner channels dominate on-camera; faceless must add real cost data; tariff figures must be dated

**Score rationale:** Demand 17. Outlier 13. Relevance 12. Competition 6. Packaging 9. Freshness 7. Feasibility 8. Retention 4. Monetisation 4.

**Sources:** https://www.youtube.com/watch?v=lm4UVGU6qBY · https://www.youtube.com/watch?v=gW8foxXtMNo · https://www.youtube.com/watch?v=Rt6rWz5mcxw

---

#### OPP-030 — Americans are buying $5,000 Chinese excavators by the thousand — the import wave documented (faceless version of the crate videos)
**Score 80 (highest_priority, confidence high)** · cluster: 2 Made/sold in America · difficulty medium · competition medium

**Why:** The single largest demand pool in the niche (Frengen 5.6M, HAXMAN 3.1M, HappilyEverHanks 2.4M, Laura Farms 1.7M in Nov 2026) has no faceless documentary; GI can own the *phenomenon* story.

**Demand evidence:** Frengen 5.6M/2.9M; HAXMAN 3.1M; HappilyEverHanks 2.4M; Laura Farms 1.7M; Mike festiva 1.4M.

**Comparable videos:**

- [I Bought a Mini Excavator From China and THIS Arrived!](https://www.youtube.com/watch?v=mJ8kgZoNGjg) — Frengen Engineering — 5,613,929 views (approximate_public)
- [I Bought A Walmart Excavator (Cheaper Than A Lawnmower!)](https://www.youtube.com/watch?v=cMbFhF3q-LM) — HAXMAN — 3,101,589 views (approximate_public)
- [You Can Buy a $535 Mini Excavator from China...](https://www.youtube.com/watch?v=gW8foxXtMNo) — HappilyEverHanks — 2,392,211 views (approximate_public)
- [I Bought A MINI Tractor From China And THIS Arrived](https://www.youtube.com/watch?v=e98yVF7nFUQ) — Laura Farms — 1,687,269 views (approximate_public)
- [Chinese mini Excavator 1 Year 50 Hour Review Rippa R319 #miniexcavator #review #excavator](https://www.youtube.com/watch?v=Z_yJ6gCdSPQ) — Mike festiva — 1,447,015 views (approximate_public)

**Own-channel evidence:** None; GI has not covered compact imports.

**News hooks:** Laura Farms Chinese mini tractor video 1.7M (Nov 2026) = wave still rising

**Title:** Thousands of Americans Are Buying $5,000 Chinese Excavators. Here Is What Actually Arrives.
- Alt 1: The Chinese Mini Excavator Wave: What's in the Crate, What Breaks, Who Profits
- Alt 2: How a $5,000 Excavator From Alibaba Became America's Most Bought Machine

**Thumbnail:** Wooden crate on a US driveway, mini excavator half out, no person, "WHAT ARRIVES" (TH-05/TH-03).

**Hook:** "Every week hundreds of wooden crates land at American ports with the same stencil: a small excavator. This is what is inside, who sends it, and what happens next."

**Story:** Scale of the wave (import data, owner-channel citations) → the OEM towns (Shandong) → what arrives (OEM factory footage) → first-year reports → tariffs → verdict. 17 min.

**Footage:** OEM factory films, owner-channel citations (stills/attribution), port stock, marketplace screens

**Risks:** owner channels own the first-person format; faceless must bring data

**Score rationale:** Demand 18. Outlier 13. Relevance 12: compact. Competition 6: owners dominate on camera. Packaging 9. Freshness 8. Feasibility 6. Retention 4. Monetisation 4.

**Sources:** https://www.youtube.com/watch?v=mJ8kgZoNGjg · https://www.youtube.com/watch?v=e98yVF7nFUQ

---

#### OPP-032 — Why a Chinese 50-ton excavator costs $75,000 to build — the cost stack (steel, labour, Kawasaki pumps, Cummins engines) vs CAT's
**Score 80 (highest_priority, confidence high)** · cluster: 3 Price-gap economics · difficulty low · competition low

**Why:** Direct follow-up to the 157K video: the audience asked (370 comments) where the price gap comes from; GI's description already led with the two prices.

**Demand evidence:** GI 157K; JEFFSCAVATOR "real reason" 229K.

**Comparable videos:**

- [China Built a Caterpillar Killer — And It Costs Half as Much](https://www.youtube.com/watch?v=2jTOpL00puc) — Gritty Industry — 157,100 views (measured_studio)
- [The Real Reason China Can Sell a $4,000 Excavator](https://www.youtube.com/watch?v=s8ZxURYGaUo) — JEFFSCAVATOR — 229,734 views (approximate_public)

**Own-channel evidence:** 2jTOpL00puc 157,100; 370 comments.

**News hooks:** Chinese OEM price hikes May 2026 (costs rising)

**Title:** Where the Other $65,000 Goes: Why a SANY Costs $75K and a CAT Costs $140K
- Alt 1: The Cost Stack of a Chinese Excavator vs an American One
- Alt 2: $75,000 vs $140,000: the Real Bill of Materials

**Thumbnail:** Exploded-view excavator with cost labels, "$75K vs $140K" (TH-04).

**Hook:** "Same steel, same Kawasaki pump, often the same Cummins engine. So where does the other sixty-five thousand dollars go?"

**Story:** BOM walkthrough → labour/scale → dealer margin and support → R&D/warranty → tariffs → what the buyer actually pays over 10 years. 15 min.

**Footage:** SANY/CAT films, supplier footage (Kawasaki/Cummins), stock

**Risks:** cost estimates must be labelled as estimates

**Score rationale:** Demand 14. Outlier 11. Relevance 15. Competition 8. Packaging 8. Freshness 6. Feasibility 9. Retention 4. Monetisation 5.

**Sources:** https://www.youtube.com/watch?v=2jTOpL00puc · https://www.youtube.com/watch?v=s8ZxURYGaUo

---

#### OPP-002 — Inside SANY America: the Georgia plant that has built Chinese excavators for US buyers for 20 years
**Score 77 (strong, confidence high)** · cluster: 2 Made/sold in America · difficulty medium · competition low

**Why:** "Already in America" was GI's highest-CTR framing (8.4–8.7%); a 2-minute dealer clip of this plant drew 183K; SANY America's 20th anniversary (2026) gives a factual hook with no politics.

**Demand evidence:** Newman Tractor SANY GA plant 183K; GI "Just Landed in America" CTRs 8.4–8.7%; inside_factory pattern median 28K / 40 videos ≥100K.

**Comparable videos:**

- [Inside one of the USAs LARGEST Excavator Factories - SANY, GA](https://www.youtube.com/watch?v=voZlxbFT0mc) — Newman Tractor — 183,000 views (approximate_listing)
- [China Just Built a School Bus Killer - And It's Already in America](https://www.youtube.com/watch?v=cGVCTBYi8RI) — Gritty Industry — 30,490 views (measured_studio)
- [China Built a Peterbilt Killer — And It Just Landed in America](https://www.youtube.com/watch?v=MEhjNrhgEKo) — Gritty Industry — 7,480 views (measured_studio)
- [Inside China's Excavator Factory — Building Machines That Challenge Caterpillar](https://www.youtube.com/watch?v=3WgBhrafeFU) — Gritty Industry — 7,592 views (measured_studio)

**Own-channel evidence:** cGVCTBYi8RI 30,490 / 8.4% CTR; MEhjNrhgEKo 7,480 / 8.71% CTR; 3WgBhrafeFU 7,592 (inside-factory, best Oct video).

**News hooks:** SANY America 20th anniversary, ConExpo Mar 2026: new excavators, CPO programme late 2026; Peachtree City 230-acre campus

**Title:** Inside the Georgia Plant Where China's SANY Builds Excavators for America
- Alt 1: SANY Has Built Excavators in Georgia for 20 Years — Here Is What That Plant Actually Does
- Alt 2: The Chinese Excavator Factory in Peachtree City, Georgia (Full Process)

**Thumbnail:** Photoreal red SANY excavator on a US plant floor, US flag on the wall, "BUILT IN GEORGIA" (TH-02/TH-03/TH-09 badge).

**Hook:** "Forty miles south of Atlanta there is a 230-acre campus with a Chinese name on the gate. It has been there since 2006."

**Story:** History (2006 campus) → what is assembled vs imported → dealer network → CPO programme → what it means for CAT's home turf. 15 min.

**Footage:** SANY America press photos/videos, dealer tour (Newman, permission), SANY Group films, Georgia aerials (stock)

**Risks:** plant-interior footage limited to press/dealer material; avoid implying US-made if assembly scope is unclear

**Score rationale:** Demand 13. Outlier 10. Relevance 14. Competition 9. Packaging 8. Freshness 8. Feasibility 6: interior footage thin. Retention 4. Monetisation 5.

**Sources:** https://www.sanyamerica.com/2026/03/03/20-years/ · https://www.youtube.com/watch?v=voZlxbFT0mc

---

#### OPP-005 — Brazil let Chinese tractors in: two years later, 67% of its tractor imports are Chinese — what happened to Deere, Case and the farmers
**Score 76 (strong, confidence medium)** · cluster: 5 Natural experiments · difficulty medium · competition low

**Why:** Elliot Harrow's "This country let Chinese trucks in with zero tariffs — here's what happened" (101K on 2.5K subs) is the proven case-study structure; Brazil is the biggest live example for tractors (Deere/Case/New Holland all build there).

**Demand evidence:** Elliot Harrow country case studies 101K and 21K; GI John Deere Killer 40.9K; China Next $15,000 tractor vs Deere 235K; Jack Callahan tractor listicles 317K.

**Comparable videos:**

- [This Country Let Chinese Trucks In With ZERO Tariffs — Here's What Happened](https://www.youtube.com/watch?v=OTHhX774TBc) — Elliot Harrow — 101,000 views (approximate_listing)
- [This Country Traded Volvo for Chinese Trucks — 4 Years Later, Here's What Happened](https://www.youtube.com/watch?v=TmIQXYpGfRo) — Elliot Harrow — 21,982 views (approximate_public)
- [China Built a John Deere Killer — One Rolls Out Every 4 Minutes](https://www.youtube.com/watch?v=Ic5shpd1wEE) — Gritty Industry — 40,906 views (measured_studio)
- [China's $15,000 Smart Tractor Just Destroyed John Deere's Monopoly](https://www.youtube.com/watch?v=eM3SygETyyg) — China Next — 235,713 views (approximate_public)
- [6 Old Tractors Nobody Wants — But They’re Dirt-Cheap, Simple & Built to Last](https://www.youtube.com/watch?v=P4__lwSWE4E) — Jack Callahan — 317,000 views (approximate_listing)

**Own-channel evidence:** Ic5shpd1wEE 40,906 / 7.17% CTR; 3sASRqQW53I ("Why Chinese Tractors Are So Much Cheaper") 911 / 2.14% CTR — farmer-portrait thumbnail, no machine.

**News hooks:** Brazil: Chinese tractors 30–40% cheaper; 67% of tractor imports Jan–Jun 2026 from China (Money Times, Aug 2026); Deere forecasts NA ag market −15–20% in 2026; rehiring 300+ in 2026

**Title:** Brazil Let Chinese Tractors In. Two Years Later, Here Is What Happened to John Deere.
- Alt 1: This Country Replaced John Deere With Chinese Tractors — Here Is the Result
- Alt 2: 67% of Brazil's Tractor Imports Are Now Chinese — What It Did to Deere, Case and Farmers

**Thumbnail:** Green Deere tractor and a red Chinese tractor on Brazilian soil, "67%" large; small Brazil flag (TH-01/TH-04).

**Hook:** "In 2024 Brazil opened the door. By mid-2026, two out of every three imported tractors were Chinese. This is what it did to the farmers who bought them and the dealers who didn't."

**Story:** Set-up (Deere/Case/NH all build in Brazil) → the price gap → who bought → reliability/parts reports → Deere's response → the lesson for US farmers under tariffs. 17 min.

**Footage:** YTO/Lovol/Zoomlion Brazil launch films, Agrishow footage, Deere Brazil press, Brazilian ag news stills

**Risks:** Portuguese sources; verify import-share figure against ABIMAQ/ANFAVEA data; avoid implying US dealer availability

**Score rationale:** Demand 13. Outlier 11. Relevance 13. Competition 8. Packaging 8. Freshness 8. Feasibility 6: Brazil-specific footage thinner. Retention 4. Monetisation 5.

**Sources:** https://www.youtube.com/watch?v=OTHhX774TBc · https://www.moneytimes.com.br/tratores-chineses-ate-40-mais-baratos-elevam-pressao-sobre-industria-nacional-de-maquinas-agricolas-pads/

---

#### OPP-006 — Fortescue ordered up to 200 Chinese 240-ton electric haul trucks: inside the XCMG machines replacing Caterpillar and Komatsu diesels in the Pilbara
**Score 75 (strong, confidence medium)** · cluster: 8 Electric mining transition · difficulty medium · competition low

**Why:** The biggest live Chinese-vs-Western mining story of 2026 with a US/AU audience (AU is GI's #3 country) and manufacturer footage; mining deep dives carry 461K–1.9M for peers.

**Demand evidence:** BuildWitt 210-tonne truck 1.9M; Earthmovers Media PC9000 461K, draglines 636K; GI's own mining-truck videos 1,354 and 479 (packaging failed: "0 DRIVERS" text, no rival).

**Comparable videos:**

- [The 210 Tonne Truck Driving 24/7/365 Across Australia](https://www.youtube.com/watch?v=mTtAl5uINtU) — BuildWitt — 1,900,000 views (approximate_listing)
- [Inside the PC9000 - Komatsu's Largest Mining Shovel Ever](https://www.youtube.com/watch?v=o_CmpQJCvus) — Earthmovers Media — 461,012 views (approximate_public)
- [How Draglines Work (Inside One of the World's Largest Machines)](https://www.youtube.com/watch?v=qHRkfSo3Skg) — Earthmovers Media — 636,761 views (approximate_public)
- [Inside China's Mining Truck Factory — Building 400-Ton Giants to Take On Caterpillar](https://www.youtube.com/watch?v=Xss7aMVLFIU) — Gritty Industry — 1,354 views (measured_studio)
- [100 Driverless Mining Trucks Have Run for a Year — Here’s What Happened](https://www.youtube.com/watch?v=hLziKN3tpWM) — Gritty Industry — 479 views (measured_studio)

**Own-channel evidence:** Xss7aMVLFIU 1,354 / 4.05% CTR; hLziKN3tpWM 479 / 2.0% CTR — the topic has not yet been packaged with a rival or a number on GI.

**News hooks:** Fortescue/XCMG 150–200 × 240-t battery trucks, deliveries 2028–30; first prototypes + world's biggest electric loader shipped 2026; Electric wheel loaders/dozers/graders sailed for the Pilbara Oct 2026

**Title:** Fortescue Is Replacing Its Caterpillar Fleet With 200 Chinese Electric Trucks — Here Is the Machine
- Alt 1: The 240-Ton Chinese Electric Truck Australia's Biggest Miner Chose Over CAT and Komatsu
- Alt 2: Inside the XCMG Electric Haul Truck That Won a $400 Million Mining Order

**Thumbnail:** Photoreal XCMG electric haul truck with a hi-vis worker beside the tyre, small CAT 793 in the background, "200 TRUCKS. ZERO DIESEL." (TH-06/TH-03).

**Hook:** "Australia's third-biggest iron-ore miner runs more than 300 haul trucks. By 2030 it wants every one of them electric, and up to 200 of the replacements will be Chinese."

**Story:** Fortescue's Real Zero target → why CAT/Komatsu could not deliver in time → the XCMG truck (battery, charging, prototypes 2026) → Liebherr's share → what it signals for US mines. 18 min.

**Footage:** XCMG Group films, Fortescue media (press videos), The Driven/IM-Mining stills, Pilbara stock aerials

**Risks:** GI's mining-truck videos underperformed; packaging must carry CAT reference and a number; figures differ between sources (150–200 vs up to half of 300–400)

**Score rationale:** Demand 12: strong for peers, unproven on GI. Outlier 11. Relevance 13. Competition 8. Packaging 7. Freshness 9. Feasibility 6. Retention 4. Monetisation 5.

**Sources:** https://thedriven.io/2026/02/04/fortescue-to-take-delivery-of-first-massive-battery-electric-trucks-from-china-supplier/ · https://www.youtube.com/watch?v=mTtAl5uINtU

---

#### OPP-015 — The W900 never lost — so why is Kenworth killing it, and what is the Chinese road-train truck coming for its market?
**Score 73 (strong, confidence medium)** · cluster: 4 Brand history + China epilogue · difficulty low · competition low

**Why:** Heavymatic's Kenworth/Ford trucking stories (75K, 6.4K) and Elliot Harrow's "660HP road train coming for Kenworth" (74K) show truck-brand history + China threat works for the Peterbilt/Kenworth audience that gave GI an 8.7% CTR.

**Demand evidence:** Elliot Harrow 74K/68K/22K; Heavymatic Peterbilt 501K; GI Peterbilt Killer 7.5K / 8.71% CTR.

**Comparable videos:**

- [China's 660HP Road Train Truck Is Coming for Kenworth](https://www.youtube.com/watch?v=Lo1G026i0Wg) — Elliot Harrow — 74,000 views (approximate_listing)
- [The ENTIRE History of Peterbilt](https://www.youtube.com/watch?v=f5Wzvyd7lPk) — Heavymatic — 501,000 views (approximate_listing)
- [China Built a Peterbilt Killer — And It Just Landed in America](https://www.youtube.com/watch?v=MEhjNrhgEKo) — Gritty Industry — 7,480 views (measured_studio)
- [China's INSANE 840HP Super Truck — More Power Than Any Peterbilt](https://www.youtube.com/watch?v=Mw-RYibF0wA) — Elliot Harrow — 68,010 views (approximate_public)

**Own-channel evidence:** MEhjNrhgEKo 8.71% CTR (highest on channel).

**News hooks:** Section 232 truck tariffs (25%, Nov 2025); PACCAR drops surcharges 2026; Windrose R700 US deliveries despite 70–100% tariffs

**Title:** Kenworth Is Retiring the W900. China's 660-HP Road-Train Truck Wants Its Buyers.
- Alt 1: The End of the W900 — and the Chinese Truck Built for the Same Job
- Alt 2: Why Kenworth Killed Its Most Loved Truck (and Who Is Waiting)

**Thumbnail:** Classic W900 long-nose vs a Chinese road-train tractor, "W900: RETIRED" (TH-07/TH-03).

**Hook:** "The W900 has been in production since 1961. Kenworth is ending it. In Australia a Chinese 660-horsepower road-train truck is already hauling the loads it was built for."

**Story:** W900 history → why it ends (emissions/aero) → the Chinese heavy-haul trucks (Sinotruk/Shacman/FAW in AU/Africa) → US tariff wall → verdict. 17 min.

**Footage:** Kenworth/PACCAR press, Heavymatic-style archival stills, Sinotruk/Shacman films, AU road-train footage (stock)

**Risks:** verify W900 discontinuation details

**Score rationale:** Demand 11. Outlier 10. Relevance 13. Competition 7. Packaging 8. Freshness 6. Feasibility 8. Retention 5. Monetisation 5.

**Sources:** https://www.youtube.com/watch?v=Lo1G026i0Wg · https://www.youtube.com/watch?v=f5Wzvyd7lPk

---

#### OPP-025 — Windrose: the Chinese electric semi that paid a 70% tariff to deliver in Texas — and is refurbishing a California plant to dodge it
**Score 73 (strong, confidence medium)** · cluster: 2 Made/sold in America · difficulty low · competition medium

**Why:** Elliot Harrow's "Diesel Killer just arrived in Texas" (102K) is literally this story; GI's Peterbilt/Mack titles had 6.6–8.7% CTRs; the California plant (Jul 2026) is a fresh "built in America" twist.

**Demand evidence:** Elliot Harrow 102K/47K; GI Peterbilt Killer 7.5K / 8.71% CTR; WheelFactor trucks 249K.

**Comparable videos:**

- [China's “Diesel Killer” Just Arrived in Texas — And America Can't Stop It](https://www.youtube.com/watch?v=BKr3E9hjUOc) — Elliot Harrow — 102,213 views (approximate_public)
- [China Built a Peterbilt Killer — And It Just Landed in America](https://www.youtube.com/watch?v=MEhjNrhgEKo) — Gritty Industry — 7,480 views (measured_studio)
- [TOP 5 Chinese Trucks Just Broke the Truck Industry (Ford Should Be Worried)](https://www.youtube.com/watch?v=KMoHe5Ib9TI) — WheelFactor — 249,073 views (approximate_public)

**Own-channel evidence:** MEhjNrhgEKo 8.71% CTR; J-gy681zfJA 6.59%.

**News hooks:** Windrose R700 first US delivery (Texas, via Xos); 2,000 trucks planned 2026; California plant refurb due July; $285K price with 100% duty baked in

**Title:** A Chinese Electric Semi Just Delivered in Texas Despite a 100% Tariff — Here Is How
- Alt 1: Windrose Paid the Tariff and Shipped Anyway: the Chinese Semi Now Running in Texas
- Alt 2: The $285,000 Chinese Truck That Beat the Tariff Wall

**Thumbnail:** Windrose R700 cab on a Texas highway, Peterbilt in the mirror, "100% TARIFF. STILL HERE." (TH-01/TH-03).

**Hook:** "The tariff on a Chinese heavy truck is one hundred percent. One company paid it, shipped a truck to a Texas logistics firm, and is now rebuilding a California plant so it never has to pay it again."

**Story:** Windrose → the R700 vs Tesla Semi/Peterbilt 579EV → the tariff math → the California plant → who buys → verdict. 15 min.

**Footage:** Windrose press films, Xos, Automotive World/KrAsia stills, stock

**Risks:** Harrow covered it; differentiate with the plant and tariff math

**Score rationale:** Demand 11. Outlier 10. Relevance 13. Competition 6: Harrow owns it. Packaging 8. Freshness 8. Feasibility 8. Retention 4. Monetisation 5.

**Sources:** https://www.youtube.com/watch?v=BKr3E9hjUOc · https://www.automotiveworld.com/news/chinas-windrose-breaks-into-us-electric-heavy-truck-segment/

---

#### OPP-007 — The catch: what breaks first on a $5,000 Chinese excavator (parts, hydraulics, resale) — a skeptical teardown of the evidence
**Score 72 (strong, confidence medium)** · cluster: 9 The catch · difficulty low · competition medium

**Why:** The contrarian angle (Megaprojects "already failing" 3.3M; JEFFSCAVATOR "DON'T buy" 159K; Dirt Monkey "Shocking Truth" 365K) differentiates GI from the "China wins" chorus and is the policy-safe, credibility-building direction for a 45+ audience.

**Demand evidence:** Megaprojects 3.3M; JEFFSCAVATOR 159K; Dirt Monkey 365K and 707K ("2 years later"); Mike festiva long-term 66K/1.4M; China's Biggest Machines "$1,500 Chevy 350 — then comes the catch" 83K.

**Comparable videos:**

- [3D-Printed Houses Are Already Failing](https://www.youtube.com/watch?v=nRLqld_jD_g) — Megaprojects — 3,389,863 views (approximate_public)
- [DON’T Buy a Chinese Mini Excavator Until You Watch This!](https://www.youtube.com/watch?v=-klljnlqcRA) — JEFFSCAVATOR — 159,000 views (approximate_listing)
- [The Shocking Truth Behind Chinese Equipment](https://www.youtube.com/watch?v=cQqBk1sFkFI) — Stanley "Dirt Monkey" Genadek — 365,318 views (approximate_public)
- [The Cheap Chinese Loader-2 years later...](https://www.youtube.com/watch?v=JC466BFW4ZY) — Stanley "Dirt Monkey" Genadek — 707,398 views (approximate_public)
- [China Is Building Brand-New Chevy 350 V8 Engines for $1,500. Then Comes the Catch](https://www.youtube.com/watch?v=_HY_yCBh1Vs) — China's Biggest Machines — 83,000 views (approximate_listing)

**Own-channel evidence:** None yet; GI has never published a skeptical verdict.

**News hooks:** Chinese equipment auction prices dropping (JEFFSCAVATOR Nov 2026); XCMG Canada dealer fraud case Nov 2026

**Title:** The Catch With $5,000 Chinese Excavators — What Owners Report After 2 Years
- Alt 1: Cheap Chinese Excavators: The Problems Owners Found After 200 Hours
- Alt 2: Before You Buy a Chinese Mini Excavator: the 2-Year Evidence

**Thumbnail:** Mini excavator with a cracked/leaking component circled, "THE CATCH" declarative (TH-03).

**Hook:** "Everybody shows the crate arriving. Almost nobody shows year two. We went through 40 owner reports to find out what actually fails."

**Story:** Aggregate owner-reported failures (cite channels) → parts availability → hydraulics/engines → resale/auction data → what the price really buys → honest verdict. 16 min.

**Footage:** owner-channel citations (with permission/fair-use stills), auction data screens, OEM footage, stock

**Risks:** must not fabricate failure rates; cite each report; owner channels may object to clip use — use stills and attribution

**Score rationale:** Demand 13. Outlier 11. Relevance 12. Competition 7. Packaging 8. Freshness 6. Feasibility 7: requires careful sourcing of owner reports. Retention 4. Monetisation 4.

**Sources:** https://www.youtube.com/watch?v=nRLqld_jD_g · https://www.youtube.com/watch?v=-klljnlqcRA · https://www.youtube.com/watch?v=cQqBk1sFkFI

---

#### OPP-016 — The Chinese electric school bus built in Lancaster, California: inside RIDE (BYD) and the fight with Blue Bird
**Score 72 (strong, confidence medium)** · cluster: 2 Made/sold in America · difficulty low · competition low

**Why:** GI's School Bus Killer was its 4th-best video (30.5K, 8.4% CTR) — a sequel with the factory and the US politics of subsidies is the natural follow-up.

**Demand evidence:** GI cGVCTBYi8RI 30,490; BYD factory docs (Tech In Check 368K).

**Comparable videos:**

- [China Just Built a School Bus Killer - And It's Already in America](https://www.youtube.com/watch?v=cGVCTBYi8RI) — Gritty Industry — 30,490 views (measured_studio)
- [Inside BYD’s Megafactory — The World’s Most Advanced Car Factory](https://www.youtube.com/watch?v=CSgPYcwYD-w) — Tech In Check — 368,742 views (approximate_public)

**Own-channel evidence:** cGVCTBYi8RI 30,490 / 8.4% CTR.

**News hooks:** BYD US bus arm rebranded RIDE; Lancaster CA plant; California DGS contract; lawmakers call BYD/CRRC subsidised threats

**Title:** The Chinese School Bus Factory in California — and Why Blue Bird Wants It Gone
- Alt 1: Inside RIDE: BYD's California Plant Building Electric School Buses for US Districts
- Alt 2: A Chinese Company Builds School Buses in California. Congress Is Not Happy.

**Thumbnail:** Yellow electric school bus on a California plant floor, "BUILT IN CALIFORNIA" (TH-01/TH-03).

**Hook:** "Every yellow school bus looks the same. Some of them, in California, are built by a Chinese company in a 450,000-square-foot plant the state helped pay for."

**Story:** Lancaster plant → the buses (Type A/C/D) → district contracts → Blue Bird/Lion/Thomas response → the subsidy fight → verdict. 15 min.

**Footage:** RIDE/BYD NA press videos, School Bus Fleet stills, district footage, stock

**Risks:** keep politics secondary to the machine and the plant

**Score rationale:** Demand 12: own 30K comparable, no other direct. Outlier 9. Relevance 12. Competition 8. Packaging 8. Freshness 6. Feasibility 8. Retention 4. Monetisation 5.

**Sources:** https://www.youtube.com/watch?v=cGVCTBYi8RI · https://www.schoolbusfleet.com/10178121/california-school-district-partners-with-byd-for-electric-buses

---

#### OPP-008 — LiuGong just launched electric loaders and excavators in America from Katy, Texas — the lineup, the dealers, the prices
**Score 70 (strong, confidence medium)** · cluster: 2 Made/sold in America · difficulty low · competition low

**Why:** Fresh (Jul 2026) and literally "already here"; GI's electric-excavator-in-America title had a 6.55% CTR; nobody has documented LiuGong North America.

**Demand evidence:** GI 0lwaxsGlmJQ 4,094 / 6.55% CTR; SaskDutch LiuGong demo 53K; Electrek coverage; LiuGong NA official clips 6.5K.

**Comparable videos:**

- [China’s Electric Excavators Just Landed in America — And They’re 40% Cheaper to Run](https://www.youtube.com/watch?v=0lwaxsGlmJQ) — Gritty Industry — 4,094 views (measured_studio)
- [Demoing New LiuGong 848T Wheel Loader!](https://www.youtube.com/watch?v=lJPAVYAKZSs) — SaskDutch Kid — 53,173 views (approximate_public)
- [Electric vs Diesel large LiuGong 922F excavators go head to head](https://www.youtube.com/watch?v=d8gAofrJBjg) — Content With Media — 3,995 views (approximate_public)

**Own-channel evidence:** 0lwaxsGlmJQ 4,094 / 6.55% CTR (Sept 2026).

**News hooks:** LiuGong NA electric lineup: 856HE, 820TE, 924FE, reach stacker (Jul 2026); 60,000+ electric machines globally; ConExpo 2026 dealer conference

**Title:** A Chinese Company Is Now Selling Electric Loaders From Texas — Inside LiuGong North America
- Alt 1: LiuGong's Electric Lineup Just Landed in Texas: 856HE vs the CAT 966
- Alt 2: The Chinese Loader Company Headquartered in Katy, Texas

**Thumbnail:** Photoreal green/yellow LiuGong 856HE on a Texas lot with a dealer sign, "KATY, TEXAS" (TH-02/TH-03).

**Hook:** "Twenty-five miles west of Houston, a Chinese loader company has just started selling machines with no diesel engine at all."

**Story:** History (Katy since 2008) → the electric lineup → vs CAT 966/Deere 644 → dealer map → early customers (waste industry) → the tariff math. 15 min.

**Footage:** LiuGong NA/Global films, Electrek/Construction Equipment stills, dealer videos, stock

**Risks:** LiuGong NA is small (0.2–1% share) — avoid overstating

**Score rationale:** Demand 9: moderate (53K demo, 4K GI). Outlier 6. Relevance 13. Competition 8. Packaging 7. Freshness 9. Feasibility 9. Retention 4. Monetisation 5.

**Sources:** https://electrek.co/2026/07/18/liugong-brings-electric-heavy-equipment-options-to-north-america-video/ · https://www.youtube.com/watch?v=lJPAVYAKZSs

---

#### OPP-018 — Mini excavator showdown: SANY SY35U vs Bobcat E35 vs the $7,000 no-name — same job, three prices
**Score 70 (strong, confidence medium)** · cluster: 1 Showdowns · difficulty low · competition medium

**Why:** Newman Tractor's SANY vs New Holland vs Bobcat (162K) and Rockhill's 6-excavator test (81K) show three-way compact showdowns work; GI's Bobcat Killer (828) failed on packaging ("BOBCAT'S IN TROUBLE" text).

**Demand evidence:** Newman 162K; Rockhill 81K; Digforge Kubota U17 vs $7,000 (6.4K on 61 subs).

**Comparable videos:**

- [Mini EXCAVATOR Showdown! SANY Vs New Holland Vs Bobcat](https://www.youtube.com/watch?v=azD-J7xK-BE) — Newman Tractor — 162,441 views (approximate_public)
- [We Tested 6 Excavators for 2 Days — Here is the Winner](https://www.youtube.com/watch?v=1tuYJ6zcSzw) — Rockhill farm  — 81,734 views (approximate_public)
- [China Built a Bobcat Killer - And It's Already on American Job Sites](https://www.youtube.com/watch?v=-9ilQEypkVE) — Gritty Industry — 828 views (measured_studio)

**Own-channel evidence:** -9ilQEypkVE 828 / 2.67% CTR — subject OK, packaging failed.

**News hooks:** Chinese OEM mini-excavator price hikes May 2026

**Title:** SANY vs Bobcat vs a $7,000 No-Name: Three Mini Excavators, One Job, Three Prices
- Alt 1: The $7,000 Chinese Mini Excavator vs the $36,000 Bobcat — What You Actually Get
- Alt 2: Three Mini Excavators Compared: Bobcat, SANY and the Cheapest One on Alibaba

**Thumbnail:** Three machines in a row small-to-large with price tags "$7K / $19K / $36K" (TH-04).

**Hook:** "Three machines that dig the same trench. One costs seven thousand dollars, one nineteen, one thirty-six. By the end you'll know which one you'd buy."

**Story:** Three-way spec/price → dealer support → owner evidence → resale → verdict per buyer type. 15 min.

**Footage:** SANY/Bobcat films, OEM footage, dealer videos (permission), stock

**Risks:** GI already failed once on Bobcat — packaging must change

**Score rationale:** Demand 12. Outlier 10. Relevance 12. Competition 6: dealers/owners strong. Packaging 8. Freshness 5. Feasibility 9. Retention 4. Monetisation 4.

**Sources:** https://www.youtube.com/watch?v=azD-J7xK-BE · https://www.youtube.com/watch?v=1tuYJ6zcSzw

---

#### OPP-010 — The tractor with no computer: why farmers are hunting mechanical diesels — and the Chinese factories still building them
**Score 69 (strong, confidence medium)** · cluster: 7 Simple machines · difficulty medium · competition low

**Why:** Roy Harwick's no-computer tractor video (165K on 1,060 subs) and Jack Callahan's "old tractors nobody wants" (317K) reveal a right-to-repair grievance; Chinese simple tractors are the only new ones that fit it.

**Demand evidence:** Roy Harwick 165K; Jack Callahan 317K/73K; Farm Iron Report 17K on 124 subs; GI Deere Killer 40.9K.

**Comparable videos:**

- [CANADA JUST DROPPED A BOMBSHELL: A TRACTOR WITH NO COMPUTER WILL SHAKE THE ENTIRE FARM IND](https://www.youtube.com/watch?v=Ym2eba3XD9Y) — Roy Harwick — 165,000 views (approximate_listing)
- [6 Old Tractors Nobody Wants — But They’re Dirt-Cheap, Simple & Built to Last](https://www.youtube.com/watch?v=P4__lwSWE4E) — Jack Callahan — 317,000 views (approximate_listing)
- [The Tractor John Deere Doesn't Want You to Have — No Computer, Just Cummins Power](https://www.youtube.com/watch?v=OfIxPGjOvz8) — Farm Iron Report — 17,000 views (approximate_listing)
- [China Built a John Deere Killer — One Rolls Out Every 4 Minutes](https://www.youtube.com/watch?v=Ic5shpd1wEE) — Gritty Industry — 40,906 views (measured_studio)

**Own-channel evidence:** Ic5shpd1wEE 40,906 (Deere framing works on GI).

**News hooks:** Deere right-to-repair litigation (ongoing); Chinese ag-machinery exports +28.9% Q1 2026

**Title:** Farmers Want a Tractor With No Computer. China Still Builds One.
- Alt 1: The No-DEF, No-Screen Tractor Farmers Are Begging For — and Who Still Makes It
- Alt 2: Why a $25,000 Chinese Tractor Has Become the "Old John Deere" Farmers Miss

**Thumbnail:** Green Deere cab full of screens vs a bare red Chinese tractor cab, "NO COMPUTER" (TH-01/TH-03).

**Hook:** "The most requested tractor in America does not exist in any Deere or Case showroom. It has no DEF tank, no screen and no software lock. It is built in Shandong."

**Story:** Grievance (repair locks, DEF) → what farmers actually ask for → which Chinese makers build mechanical diesels (YTO/Lovol/Jinma) → availability/dealers reality → the catch (support, parts) → verdict. 16 min.

**Footage:** YTO/Lovol/Jinma films, Deere archival, right-to-repair news stills, stock farm footage

**Risks:** US availability of Chinese tractors is limited — be explicit; emissions compliance (Tier 4) caveats

**Score rationale:** Demand 11. Outlier 11. Relevance 12. Competition 7. Packaging 8. Freshness 5. Feasibility 6: US availability thin. Retention 4. Monetisation 5.

**Sources:** https://www.youtube.com/watch?v=Ym2eba3XD9Y · https://www.youtube.com/watch?v=P4__lwSWE4E

---

#### OPP-011 — $400,000 vs $2,000,000: how China builds a fire truck in six weeks while US departments wait four years
**Score 68 (strong, confidence medium)** · cluster: 3 Price-gap economics · difficulty low · competition low

**Why:** Inside China Business got 293K on this exact subject; GI's version got 124 views with a "4 YEAR WAIT" thumbnail and no price — a controlled test of packaging on the same topic.

**Demand evidence:** Inside China Business 293K; GI 16inwmDECAI 124.

**Comparable videos:**

- [Chinese factories build fire trucks for $400,000 in six weeks.  In the US it's $2 million ](https://www.youtube.com/watch?v=78nZ-JJNmzQ) — Inside China Business — 293,000 views (approximate_listing)
- [America Waits 4 Years for a $1 Million Fire Truck — Here's Who's Behind It ](https://www.youtube.com/watch?v=16inwmDECAI) — Gritty Industry — 124 views (measured_studio)

**Own-channel evidence:** 16inwmDECAI 124 views / 4.5% CTR / 822 impressions (Nov 14, channel already cold).

**News hooks:** US fire-truck backlog/price inflation coverage 2025–26

**Title:** A Fire Truck Costs $2 Million and Takes 4 Years in America. China Builds One for $400,000 in Six Weeks.
- Alt 1: $400,000 vs $2,000,000: the Fire Truck Price Gap Explained
- Alt 2: Why American Fire Trucks Cost 5× More Than Chinese Ones

**Thumbnail:** Red American pumper vs red Chinese pumper, "$400K vs $2M" (TH-07/TH-04).

**Hook:** "The average American fire department now waits four years for a $2 million truck. In Jiangsu the same class of truck ships in six weeks for $400,000."

**Story:** Consolidation (REV/Oshkosh) → backlog → the Chinese build (Zoomlion/XCMG fire division) → what's different (chassis, certification) → whether US departments could ever buy one. 15 min.

**Footage:** Zoomlion/XCMG fire-apparatus films, US fire-department news stills, stock

**Risks:** re-using a failed GI topic — justify with the ICB comparable and new packaging

**Score rationale:** Demand 10: one strong comparable on a bigger channel; GI's attempt failed at 124 views. Outlier 10. Relevance 11. Competition 7. Packaging 8. Freshness 5. Feasibility 8. Retention 4. Monetisation 5.

**Sources:** https://www.youtube.com/watch?v=78nZ-JJNmzQ

---

#### OPP-013 — Electric loader showdown: LiuGong 856HE vs CAT 950 GC — hours, charge time, cost per hour
**Score 68 (strong, confidence medium)** · cluster: 1 Showdowns · difficulty low · competition low

**Why:** Electric construction equipment is a 2026 news cluster with Chinese first-movers; the showdown format converts it from policy to machines.

**Demand evidence:** Massive Machina showdowns 55–568K; Content With Media LiuGong electric vs diesel 4K (weak packaging); GI electric excavator 4.1K/6.55% CTR.

**Comparable videos:**

- [MONSTER Bulldozer Showdown D-11 vs D-475 Who Wins?](https://www.youtube.com/watch?v=y4qqegwXclc) — Massive Machina — 568,000 views (approximate_listing)
- [Electric vs Diesel large LiuGong 922F excavators go head to head](https://www.youtube.com/watch?v=d8gAofrJBjg) — Content With Media — 3,995 views (approximate_public)
- [China’s Electric Excavators Just Landed in America — And They’re 40% Cheaper to Run](https://www.youtube.com/watch?v=0lwaxsGlmJQ) — Gritty Industry — 4,094 views (measured_studio)

**Own-channel evidence:** 0lwaxsGlmJQ 6.55% CTR.

**News hooks:** LiuGong NA electric lineup Jul 2026; XCMG world's biggest electric loader (Feb 2026)

**Title:** The Electric Chinese Loader vs the Diesel CAT: Cost Per Hour, Side by Side
- Alt 1: LiuGong 856HE vs CAT 950: What an Electric Loader Really Costs to Run
- Alt 2: Chinese Electric vs American Diesel — the Loader Numbers

**Thumbnail:** Split: LiuGong electric loader at a charger vs CAT at a fuel pump, "$/HOUR" (TH-07/TH-04).

**Hook:** "Same bucket, same ten-hour shift. One fills up with diesel, one plugs in. Here is what each shift costs."

**Story:** Spec → energy cost → maintenance → battery life/resale unknowns → fleet cases (waste, ports) → verdict. 15 min.

**Footage:** LiuGong/XCMG films, CAT films, stock

**Risks:** cost-per-hour needs stated assumptions

**Score rationale:** Demand 8: electric-loader comparables are weak (4K) — showdown format borrowed from dozers. Outlier 6. Relevance 13. Competition 8. Packaging 7. Freshness 8. Feasibility 9. Retention 4. Monetisation 5.

**Sources:** https://www.youtube.com/watch?v=d8gAofrJBjg

---

#### OPP-021 — Komatsu, the company that fought CAT for 50 years, is now losing its own home market to Chinese excavators
**Score 68 (strong, confidence medium)** · cluster: 4 Brand history + China epilogue · difficulty low · competition low

**Why:** Komatsu vs CAT is a classic story (Massive Machina 105K on 5.5K subs) and the China twist is fresh; AU/CA mining audience knows Komatsu.

**Demand evidence:** Massive Machina CAT vs Komatsu 105K; Heavymatic XCMG vs CAT/Komatsu 93K; Earthmovers PC9000 461K.

**Comparable videos:**

- [Caterpillar D11 vs Komatsu D575A Who Is the King of Bulldozers?](https://www.youtube.com/watch?v=PKiU4az6fv8) — Massive Machina — 105,000 views (approximate_listing)
- [XCMG: China’s Answer to Caterpillar and Komatsu](https://www.youtube.com/watch?v=r-b7kJc5GAA) — Heavymatic — 93,670 views (approximate_public)
- [Inside the PC9000 - Komatsu's Largest Mining Shovel Ever](https://www.youtube.com/watch?v=o_CmpQJCvus) — Earthmovers Media — 461,012 views (approximate_public)

**Own-channel evidence:** None direct.

**News hooks:** Yellow Table 2026: Komatsu #2; Chinese excavator exports +33% H1 2026

**Title:** Komatsu Spent 50 Years Catching Caterpillar. Then China Arrived.
- Alt 1: The Company That Chased CAT Is Now Being Chased — Komatsu vs SANY and XCMG
- Alt 2: How Komatsu Lost Asia's Excavator Market in Ten Years

**Thumbnail:** Komatsu PC and a red SANY side by side, "50 YEARS. THEN CHINA." (TH-07/TH-03).

**Hook:** "In 1981 Komatsu's internal slogan was two words: Encircle Caterpillar. Forty years later the company being encircled is Komatsu."

**Story:** Komatsu-CAT rivalry → Komatsu's China joint ventures → the 2010s collapse of Japanese share in China → export battle in Asia/Africa → where Komatsu still wins (mining autonomy). 17 min.

**Footage:** Komatsu press, SANY/XCMG films, Yellow Table screens, stock

**Risks:** Japanese market data needs sourcing

**Score rationale:** Demand 10. Outlier 8. Relevance 13. Competition 7. Packaging 7. Freshness 5. Feasibility 8. Retention 5. Monetisation 5.

**Sources:** https://www.youtube.com/watch?v=PKiU4az6fv8 · https://www.youtube.com/watch?v=r-b7kJc5GAA

---

#### OPP-029 — Bulldozer showdown: Shantui SD32 vs Caterpillar D8T — the world's best-selling dozer you've never heard of
**Score 68 (strong, confidence medium)** · cluster: 1 Showdowns · difficulty low · competition low

**Why:** Massive Machina's dozer showdowns (568K/105K/69K) prove the format; Shantui is the volume leader in dozers; CAT D8 is iconic.

**Demand evidence:** Massive Machina 568K/105K/69K; Mighty Builds top 10 bulldozers 2.7M.

**Comparable videos:**

- [MONSTER Bulldozer Showdown D-11 vs D-475 Who Wins?](https://www.youtube.com/watch?v=y4qqegwXclc) — Massive Machina — 568,000 views (approximate_listing)
- [Cat D8T versus John Deere 1050K | The Results Shock Everyone](https://www.youtube.com/watch?v=-h4Be8bSCDQ) — Massive Machina — 69,000 views (approximate_listing)
- [Caterpillar D11 vs Komatsu D575A Who Is the King of Bulldozers?](https://www.youtube.com/watch?v=PKiU4az6fv8) — Massive Machina — 105,000 views (approximate_listing)

**Own-channel evidence:** None direct; CAT framing proven.

**News hooks:** Shantui dozer volumes (Yellow Table)

**Title:** Shantui vs Caterpillar D8T: the World's Best-Selling Bulldozer Isn't a CAT
- Alt 1: The Chinese Bulldozer That Outsells the CAT D8 — Head to Head
- Alt 2: Shantui SD32 vs CAT D8T: Price, Power, Blade, Verdict

**Thumbnail:** Yellow CAT D8 vs yellow Shantui, "BEST-SELLING DOZER?" (TH-07/TH-03).

**Hook:** "The best-selling bulldozer on Earth is not yellow with a CAT badge. It is yellow with a badge most Americans can't pronounce."

**Story:** Shantui story → spec vs D8T → price → where each wins → the US question → verdict. 15 min.

**Footage:** Shantui films, CAT films, stock

**Risks:** sales-volume claim must be sourced

**Score rationale:** Demand 10. Outlier 9. Relevance 13. Competition 7. Packaging 8. Freshness 4: no 2026 hook. Feasibility 8. Retention 4. Monetisation 5.

**Sources:** https://www.youtube.com/watch?v=y4qqegwXclc

---

#### OPP-023 — 12 new combines rotting on dealer lots: the $1 million machines nobody is buying — and the Chinese harvester priced at a third
**Score 67 (strong, confidence medium)** · cluster: 6 Dealer lots and auctions · difficulty medium · competition low

**Why:** Hank Mercer's 91K proves the overstock exposé; adding the Chinese harvester price point ties it to GI's subject.

**Demand evidence:** Hank Mercer 91K and 23K; Jack Callahan 73K; True Machines farm giants 516K.

**Comparable videos:**

- [12 Brand New Combines Nobody Wants in 2026 — Rotting on Dealer Lots](https://www.youtube.com/watch?v=Ldqzm6938JI) — Hank Mercer — 91,000 views (approximate_listing)
- [6 Old Tractors Nobody Wants — But They’re Dirt-Cheap, Simple & Built to Last](https://www.youtube.com/watch?v=P4__lwSWE4E) — Jack Callahan — 317,000 views (approximate_listing)

**Own-channel evidence:** Ic5shpd1wEE (Deere) 40.9K.

**News hooks:** Deere forecasts NA ag equipment −15–20% in 2026; Chinese ag-machinery exports +28.9% Q1 2026

**Title:** New $1 Million Combines Are Rotting on Dealer Lots. A Chinese One Costs $300,000.
- Alt 1: The Combine Glut: Why Dealers Can't Sell $1M Harvesters (and What China Is Selling Instead)
- Alt 2: Nobody Is Buying the $1,000,000 Combine — Here Is What's on the Lot

**Thumbnail:** Rows of green combines on a lot with price stickers, one red Chinese combine, "$1M vs $300K" (TH-04).

**Hook:** "On one dealer lot in Iowa there are twelve brand-new combines with a combined sticker price of eleven million dollars. None has sold this year."

**Story:** Inventory data → farm economics 2026 → dealer floorplan pain → the Chinese harvester option (Lovol/World/Zoomlion) and its limits → outlook. 16 min.

**Footage:** dealer-lot stock/aerials, Deere/Case press, Lovol/Zoomlion harvester films, ag-news stills

**Risks:** inventory numbers must be sourced

**Score rationale:** Demand 10. Outlier 9. Relevance 11: farm equipment. Competition 8. Packaging 8. Freshness 7. Feasibility 5: inventory data gathering. Retention 4. Monetisation 5.

**Sources:** https://www.youtube.com/watch?v=Ldqzm6938JI

---

#### OPP-026 — Zoomlion's 4,000-ton crane vs Liebherr's LR 13000: who really holds the world lifting record
**Score 67 (strong, confidence medium)** · cluster: 1 Showdowns · difficulty low · competition low

**Why:** Crane content: Zoomlion's own clip 1.3M; FD Liebherr doc 3M; GI's 14,000-ton crane got 1.4K with "14,000 TONS" text and no rival — the showdown fixes the missing contest.

**Demand evidence:** Zoomlion 4,000-t 1.3M/394K; FD Liebherr 3M; GI 268nS51TlTk 1,420 / 2.58% CTR.

**Comparable videos:**

- [🚀Witness ZOOMLION's 4,000-ton giant crane in action!](https://www.youtube.com/watch?v=5F-uXBzIepA) — ZOOMLION Mobile Crane — 1,278,271 views (approximate_public)
- [Chinese-Manufactured 4,000-Ton Monster Crane: Conquering the Gobi Desert in One Epic Lift!](https://www.youtube.com/watch?v=RWFHGwjzPXw) — Zoomlion Global — 394,246 views (approximate_public)
- [Inside Liebherr: Creating the Largest Mobile Cranes in the World | FD Engineering](https://www.youtube.com/watch?v=fxm9NCe4anc) — Free Documentary - Engineering — 3,040,559 views (approximate_public)
- [China Just Built a 14,000-Ton Crane — Here's What It Can Actually Lift](https://www.youtube.com/watch?v=268nS51TlTk) — Gritty Industry — 1,420 views (measured_studio)

**Own-channel evidence:** 268nS51TlTk 1,420 / 2.58% CTR.

**News hooks:** bauma CHINA 2026 crane launches (XCA4000 successor, Zoomlion)

**Title:** China's 4,000-Ton Crane vs Germany's Liebherr LR 13000 — Who Can Lift More?
- Alt 1: The Biggest Crane in the World Is Chinese. Or German. It Depends How You Measure.
- Alt 2: Zoomlion vs Liebherr: the World Crane Record Explained

**Thumbnail:** Two crawler cranes lifting, red vs yellow, "4,000 T vs 3,000 T" (TH-07/TH-04).

**Hook:** "Ask a German engineer who builds the strongest crane on Earth and you will get one answer. Ask one in Changsha and you will get another. Both can prove it."

**Story:** What "capacity" means (load moment vs tonnes) → Liebherr LR 13000 → Zoomlion ZCC32000 → the Gobi wind-turbine lift → XCMG XCA4000 → verdict. 15 min.

**Footage:** Zoomlion/XCMG films, Liebherr films, FD stills, stock

**Risks:** GI crane video failed; use the contest framing

**Score rationale:** Demand 9: crane comparables are manufacturer clips and a TV doc; GI's crane video failed. Outlier 8. Relevance 12. Competition 7. Packaging 7. Freshness 6. Feasibility 9. Retention 4. Monetisation 5.

**Sources:** https://www.youtube.com/watch?v=5F-uXBzIepA · https://www.youtube.com/watch?v=fxm9NCe4anc

---

#### OPP-014 — Chile's copper mines ran Chinese electric trucks from Chuquicamata to the port — the trial results
**Score 65 (strong, confidence medium)** · cluster: 5 Natural experiments · difficulty medium · competition low

**Why:** A dated 2026 natural experiment with the world's biggest copper mine as the stage; mining audience overlap (AU/CA) is strong.

**Demand evidence:** BuildWitt 210-tonne 1.9M; Earthmovers mining 461–636K; Elliot Harrow case studies 101K.

**Comparable videos:**

- [The 210 Tonne Truck Driving 24/7/365 Across Australia](https://www.youtube.com/watch?v=mTtAl5uINtU) — BuildWitt — 1,900,000 views (approximate_listing)
- [How Draglines Work (Inside One of the World's Largest Machines)](https://www.youtube.com/watch?v=qHRkfSo3Skg) — Earthmovers Media — 636,761 views (approximate_public)
- [This Country Let Chinese Trucks In With ZERO Tariffs — Here's What Happened](https://www.youtube.com/watch?v=OTHhX774TBc) — Elliot Harrow — 101,000 views (approximate_listing)

**Own-channel evidence:** None; mining topic unproven on GI.

**News hooks:** XCMG electric trucks complete trials Chuquicamata→Mejillones (May 2026)

**Title:** The World's Biggest Copper Mine Tested Chinese Electric Trucks on a 200 km Haul — Here Is What Happened
- Alt 1: Chile Let Chinese Electric Trucks Into Chuquicamata — the Results
- Alt 2: From Chuquicamata to the Port: China's Electric Trucks on Trial

**Thumbnail:** Electric XCMG truck on the Atacama road with a worker for scale, "200 KM. NO DIESEL." (TH-06/TH-03).

**Hook:** "Chuquicamata is the largest open-pit copper mine on Earth. In May it sent Chinese electric trucks down the mountain to the sea and back."

**Story:** Mine → the trial → range/charging → Codelco's fleet decisions → CAT/Komatsu position → implications. 15 min.

**Footage:** XCMG films, Codelco media, IM-Mining stills, stock Atacama

**Risks:** trial data limited to press releases

**Score rationale:** Demand 8: mining comparables are Western-machine stories; no Chile-specific comparable. Outlier 8. Relevance 12. Competition 8. Packaging 7. Freshness 8. Feasibility 5: trial footage limited to press. Retention 4. Monetisation 5.

**Sources:** https://im-mining.com/2026/05/18/xcmg-electric-trucks-complete-trials-from-chuquicamata-to-mejillones-port/

---

#### OPP-031 — Chinese excavator teardown: what American mechanics found inside a SANY (the engineering, not the hype)
**Score 65 (strong, confidence low)** · cluster: 9 The catch · difficulty high · competition low

**Why:** Hank Mercer's "American Engineers Tore Down a Chinese Excavator" is new (238 views, too young to judge); teardown/rebuild content is proven (Earthmovers D11 rebuild 999K); it is the credibility play.

**Demand evidence:** Earthmovers D11 rebuild 999K; Newman Cummins rebuild 268K; Hank Mercer teardown (too new).

**Comparable videos:**

- [How Caterpillar D11 Bulldozers Are Rebuilt | Start to Finish](https://www.youtube.com/watch?v=eSr6dNDSci8) — Earthmovers Media — 999,000 views (approximate_listing)
- [Caterpillar’s China Problem: It’s Worse Than You Think!](https://www.youtube.com/watch?v=gwFr9ACo8O8) — Hank Mercer — 79,892 views (approximate_public)

**Own-channel evidence:** None.

**News hooks:** none required; evergreen

**Title:** Mechanics Took Apart a Chinese Excavator. Here Is What They Found Inside.
- Alt 1: Inside a SANY: Teardown Verdict From American Mechanics
- Alt 2: What a Chinese Excavator Looks Like With the Covers Off

**Thumbnail:** Excavator with covers removed, hydraulic pump exposed, "INSIDE" (TH-02/TH-03).

**Hook:** "Everyone argues about Chinese excavators. Almost nobody has shown you the inside of one with the panels off."

**Story:** Component by component (engine: often Cummins/Isuzu/Yanmar; pumps: Kawasaki/Rexroth vs domestic) → welds/castings → serviceability → verdict. 16 min.

**Footage:** dealer/owner teardown footage (permission), OEM cutaways, stock

**Risks:** footage access is the constraint

**Score rationale:** Demand 10. Outlier 9. Relevance 14. Competition 8. Packaging 7. Freshness 4. Feasibility 3: no verified teardown footage available. Retention 5. Monetisation 5.

**Sources:** https://www.youtube.com/watch?v=eSr6dNDSci8

---

#### OPP-009 — Unsold Chinese equipment is piling up at US auctions: what the hammer prices say about the $5,000 excavator boom
**Score 64 (experimental, confidence medium)** · cluster: 6 Dealer lots and auctions · difficulty medium · competition low

**Why:** Hank Mercer's dealer-lot exposé (91K on 4.4K subs) and JEFFSCAVATOR's auction report (83K) show the audience follows prices; auctions are a visual, data-rich, under-served subject.

**Demand evidence:** Hank Mercer 91K; JEFFSCAVATOR auction 83K; Our Life In Trees auctions 12K.

**Comparable videos:**

- [12 Brand New Combines Nobody Wants in 2026 — Rotting on Dealer Lots](https://www.youtube.com/watch?v=Ldqzm6938JI) — Hank Mercer — 91,000 views (approximate_listing)
- [Are Chinese Equipment Prices CRASHING? Auction Results Are In!](https://www.youtube.com/watch?v=P2l1UGCTOFg) — JEFFSCAVATOR — 83,435 views (approximate_public)
- [Chinese Equipment Auctions Are Dangerous for Your Wallet!](https://www.youtube.com/watch?v=zRJ5Ev4a1aM) — Our Life In Trees — 12,000 views (approximate_listing)

**Own-channel evidence:** None directly; price-led titles proven.

**News hooks:** Chinese equipment prices dropping at auction (Nov 2026 owner reports)

**Title:** Chinese Excavators Are Flooding US Auctions — Here Is What They Actually Sell For
- Alt 1: The Auction Results for Cheap Chinese Equipment Are In — and They Are Brutal
- Alt 2: What a 2-Year-Old Chinese Mini Excavator Is Worth at Auction

**Thumbnail:** Rows of small Chinese excavators on an auction lot, hammer-price overlay "$1,900" (TH-04).

**Hook:** "Two years ago these machines sold for $7,000 new. Last month one went for $1,900 with 90 hours on it. Here is the whole picture."

**Story:** Auction data (cite listings) → new vs used spread → why (parts, brand, buyer trust) → compare to Kubota/Bobcat residuals → implication for buyers. 14 min.

**Footage:** auction-site screenshots (fair use), stock lot footage, owner citations

**Risks:** requires real auction data; risk of thin evidence

**Score rationale:** Demand 10. Outlier 9. Relevance 11. Competition 8. Packaging 7. Freshness 7. Feasibility 5: requires original auction-data collection. Retention 3. Monetisation 4.

**Sources:** https://www.youtube.com/watch?v=Ldqzm6938JI · https://www.youtube.com/watch?v=P2l1UGCTOFg

---

#### OPP-024 — The Mack Maxidyne story told forward: the Chinese engine makers (Weichai) now building more diesels than Cummins, CAT and Volvo combined
**Score 64 (experimental, confidence medium)** · cluster: 4 Brand history + China epilogue · difficulty low · competition low

**Why:** Heavymatic's engine story did 317K; Weichai is the biggest diesel maker most Americans have never heard of; GI's Mack Truck Killer got 4.2K/6.59% CTR.

**Demand evidence:** Heavymatic Maxidyne 317K; GI Mack Truck Killer 4,168.

**Comparable videos:**

- [Mack Maxidyne: The Engine That Killed the Twin Stick](https://www.youtube.com/watch?v=9TPfQWHGajU) — Heavymatic — 317,000 views (approximate_listing)
- [China Built a Mack Truck Killer — And American Fleets Are Already Buying It](https://www.youtube.com/watch?v=J-gy681zfJA) — Gritty Industry — 4,168 views (measured_studio)

**Own-channel evidence:** J-gy681zfJA 4,168 / 6.59% CTR.

**News hooks:** Weichai Lovol expansion; Chinese engine exports

**Title:** The Biggest Diesel Engine Maker on Earth Isn't Cummins. It's a Company You've Never Heard Of.
- Alt 1: Weichai: the Chinese Diesel Giant Bigger Than Cummins, CAT and Volvo
- Alt 2: How a Shandong Engine Plant Became the World's Largest Diesel Maker

**Thumbnail:** Giant Weichai engine on a plant floor beside a Cummins ISX, "BIGGER THAN CUMMINS" (TH-02/TH-03).

**Hook:** "Cummins builds about a million engines a year. Weichai builds more than that in the time it takes to say the company's name — and it owns the German firm that builds Cummins' rivals."

**Story:** Weichai origins → Maxidyne-era Mack to Weichai-era trucks → volumes → ownership of Linde/KION/Deutz stakes → engines in US-bound machines → the catch. 17 min.

**Footage:** Weichai corporate films, Mack archival stills, stock

**Risks:** production-volume claims need sourcing

**Score rationale:** Demand 9: no Weichai comparable; engine-history analogue only. Outlier 7. Relevance 12. Competition 8. Packaging 7. Freshness 5. Feasibility 7. Retention 4. Monetisation 5.

**Sources:** https://www.youtube.com/watch?v=9TPfQWHGajU

---

#### OPP-027 — Why the 12-valve, no-electronics diesel is the most wanted engine in America — and the Chinese factories still casting them
**Score 64 (experimental, confidence medium)** · cluster: 7 Simple machines · difficulty low · competition medium

**Why:** Right-to-repair / simplicity grievance applied to engines; pairs with OPP-004 as a two-part series.

**Demand evidence:** Elliot Harrow 158K; Roy Harwick 165K; Jack Callahan 317K.

**Comparable videos:**

- [China Copied the Legendary 12-Valve Cummins — Then Made It BETTER](https://www.youtube.com/watch?v=BnIKrcU2yOQ) — Elliot Harrow — 158,751 views (approximate_public)
- [CANADA JUST DROPPED A BOMBSHELL: A TRACTOR WITH NO COMPUTER WILL SHAKE THE ENTIRE FARM IND](https://www.youtube.com/watch?v=Ym2eba3XD9Y) — Roy Harwick — 165,000 views (approximate_listing)
- [6 Old Tractors Nobody Wants — But They’re Dirt-Cheap, Simple & Built to Last](https://www.youtube.com/watch?v=P4__lwSWE4E) — Jack Callahan — 317,000 views (approximate_listing)

**Own-channel evidence:** EnwI4U8WQRk 9.3K.

**News hooks:** DCEC B-series exports

**Title:** America's Most Wanted Engine Has No Computer. China Still Builds It New.
- Alt 1: The Mechanical Diesel Is Dead in America — Except at the Factory That Builds It for China
- Alt 2: Why Farmers and Truckers Hunt 12-Valve Diesels (and Where New Ones Come From)

**Thumbnail:** Bare mechanical injection pump close-up, "NO COMPUTER" (TH-02/TH-03).

**Hook:** "A thirty-year-old 12-valve Cummins sells for more than a new one would — if a new one existed in America. In China the line never stopped."

**Story:** Why mechanical diesels are loved → emissions laws → used-market prices → the Chinese lines → import legality → verdict. 15 min.

**Footage:** engine stock, DCEC films, marketplace screens

**Risks:** legality of importing non-compliant engines — do not promote

**Score rationale:** Demand 10. Outlier 9. Relevance 11. Competition 6: overlaps OPP-004 and Harrow. Packaging 7. Freshness 5. Feasibility 7. Retention 4. Monetisation 5.

**Sources:** https://www.youtube.com/watch?v=BnIKrcU2yOQ

---

#### OPP-017 — bauma CHINA 2026: the 7 machines that matter for American buyers (and the 3 that are theatre)
**Score 63 (experimental, confidence medium)** · cluster: 10 Show round-ups · difficulty low · competition medium

**Why:** The show ended 27 Nov 2026; manufacturer footage is being published now; a verdict-led round-up beats the generic "insane machines" lists (median 7.5K) if filtered for US relevance.

**Demand evidence:** Our Life In Trees bauma tour 7.5K; XCMG live 37K; Zoomlion bauma clip 300K (short); Doing Business with China bauma list 7.6K.

**Comparable videos:**

- [Momentum keeps rising! ZOOMLION shines at bauma CHINA 2026](https://www.youtube.com/watch?v=jCsC8OWIEM8) — Zoomlion Global — 300,534 views (approximate_public)

**Own-channel evidence:** uRGscccxZRk ("7 Chinese Electric Trucks That Just Showed Up in Europe") 4,416 / 5.66% CTR.

**News hooks:** bauma CHINA 2026, Shanghai, 23/24–27 Nov: SANY AI agents, Zoomlion 60+ machines, XCMG new generation

**Title:** bauma CHINA 2026: the 7 Machines That Will Actually Reach American Job Sites
- Alt 1: What China Showed at bauma 2026 That Caterpillar Should Worry About (and What It Shouldn't)
- Alt 2: The 7 Real Machines From bauma CHINA 2026 — Theatre Removed

**Thumbnail:** One hero machine from the show (Zoomlion 73 m electric pump or SANY robot excavator), small "bauma 2026" tag, "7 THAT MATTER" (TH-02/TH-03).

**Hook:** "Last week 3,000 companies filled two Shanghai halls with machines. Most of it will never leave China. These seven will."

**Story:** Pick 7 with US relevance (electric loaders, mini excavators, cranes, autonomous mining) → each with the US competitor → the 3 that are stunts. 14 min.

**Footage:** XCMG/SANY/Zoomlion bauma 2026 films (fresh), press releases

**Risks:** time-limited; publish within 2–3 weeks; listicle fatigue risk — use once

**Score rationale:** Demand 7: show-titled videos median 7.5K. Outlier 4. Relevance 12. Competition 6. Packaging 7. Freshness 10. Feasibility 10. Retention 3. Monetisation 4.

**Sources:** https://bauma-china.com/en/trade-fair/press/press-releases/detail/bauma-china-2026-in-full-swing.html

---

#### OPP-020 — XCMG Canada: a $21 million dealer fraud charge, a CBP tariff-evasion finding — the other side of China's equipment push
**Score 63 (experimental, confidence medium)** · cluster: 9 The catch · difficulty medium · competition low

**Why:** News-driven (Nov 2026, Global News video ~300K in a month) and contrarian; fits "the catch" cluster and the dealer-distrust audience.

**Demand evidence:** Global News XCMG video 300K (1 month).

**Comparable videos:**

- [China-based heavy equipment company XCMG accused of defrauding Canadian dealers](https://www.youtube.com/watch?v=DtyJjxSiWVg) — Global News — 300,160 views (approximate_public)

**Own-channel evidence:** None.

**News hooks:** XCMG Canada official charged with fraud, Ontario (Nov 2026); $18–21M dealer dispute; CBP: XCMG evaded scissor-lift antidumping duties

**Title:** XCMG Is the World's #3 Equipment Maker. In Canada It Is Facing Fraud Charges.
- Alt 1: The $21 Million Problem Behind China's Biggest Equipment Export Push
- Alt 2: What Happened to the Canadian Dealers Who Signed With XCMG

**Thumbnail:** XCMG yellow loader behind a court-document overlay, "FRAUD CHARGE" (TH-03).

**Hook:** "XCMG just overtook John Deere to become the third-largest equipment maker on Earth. In Ontario, one of its executives has just been charged with fraud."

**Story:** XCMG's rise (Yellow Table #3) → the Arctic Machinery dispute → the CBP scissor-lift finding → what dealers/buyers should check → verdict. 14 min.

**Footage:** Global News clip (licence), court-document stills, XCMG films, stock

**Risks:** legal accuracy; allegations vs findings; news decay — publish within weeks

**Score rationale:** Demand 7: one news comparable (300K) on a news brand. Outlier 7. Relevance 10: corporate/legal rather than machine. Competition 8. Packaging 7. Freshness 10. Feasibility 6. Retention 3. Monetisation 5.

**Sources:** https://globalnews.ca/news/12106044/chinese-xcmg-lawsuit-defrauding-equipment/

---

#### OPP-019 — 100 driverless electric mining trucks have now run for a year at Huaneng Yimin — the numbers (GI's failed topic, repackaged)
**Score 61 (experimental, confidence low)** · cluster: 8 Electric mining transition · difficulty low · competition low

**Why:** GI's original got 479 views with a 2.0% CTR; the topic is strong for peers; this is a packaging re-test with a rival and a number.

**Demand evidence:** Earthmovers mining 461–636K; BuildWitt 1.9M; GI 479.

**Comparable videos:**

- [How Draglines Work (Inside One of the World's Largest Machines)](https://www.youtube.com/watch?v=qHRkfSo3Skg) — Earthmovers Media — 636,761 views (approximate_public)
- [The 210 Tonne Truck Driving 24/7/365 Across Australia](https://www.youtube.com/watch?v=mTtAl5uINtU) — BuildWitt — 1,900,000 views (approximate_listing)
- [100 Driverless Mining Trucks Have Run for a Year — Here’s What Happened](https://www.youtube.com/watch?v=hLziKN3tpWM) — Gritty Industry — 479 views (measured_studio)

**Own-channel evidence:** hLziKN3tpWM 479 / 2.0% CTR / "0 DRIVERS" thumbnail.

**News hooks:** XCMG 100 autonomous electric trucks began operation 2025; 200+ electric dump orders Indonesia May 2026

**Title:** China Replaced 100 Caterpillar Drivers With Nobody — a Year of Driverless Electric Mining Trucks
- Alt 1: The Mine Where No Truck Has a Driver: 100 Chinese Electric Haulers, One Year In
- Alt 2: What Happened When a Coal Mine Went 100% Driverless and Electric

**Thumbnail:** Line of identical electric haul trucks with empty cabs, one hi-vis worker, "NO DRIVERS. 1 YEAR." (TH-06/TH-03).

**Hook:** "At Yimin there are a hundred haul trucks and not one driver. They have been running for a year. Here is what the mine says it saved — and what it doesn't say."

**Story:** Mine → trucks (XCMG XDE electric) → autonomy stack → claimed results → caveats → CAT/Komatsu autonomy comparison → US relevance. 15 min.

**Footage:** XCMG films, Huaneng/press stills, stock

**Risks:** GI already failed this topic; only proceed with new packaging in a later slot

**Score rationale:** Demand 8: peers prove mining, GI disproved this exact topic (479 views, 2.0% CTR). Outlier 7. Relevance 12. Competition 7. Packaging 5: prior packaging failed and the fix is untested. Freshness 5: 2025 event. Feasibility 9. Retention 3. Monetisation 5.

**Sources:** https://www.youtube.com/watch?v=hLziKN3tpWM · https://www.worktruckonline.com/news/xcmg-delivers-100-all-electric-autonomous-mining-trucks

---

#### OPP-022 — The $1,500 brand-new Chevy 350: China is building small-block V8s — and here is the catch
**Score 61 (experimental, confidence medium)** · cluster: 3 Price-gap economics · difficulty medium · competition medium

**Why:** China's Biggest Machines got 83K on 4.6K subs with this; engines are GI-proven (Cummins 9.3K) and the audience is V8 America.

**Demand evidence:** China's Biggest Machines 83K; Donut "We Bought a 2JZ from China" 2.5M; Elliot Harrow Cummins 158K.

**Comparable videos:**

- [China Is Building Brand-New Chevy 350 V8 Engines for $1,500. Then Comes the Catch](https://www.youtube.com/watch?v=_HY_yCBh1Vs) — China's Biggest Machines — 83,000 views (approximate_listing)
- [China Copied the Legendary 12-Valve Cummins — Then Made It BETTER](https://www.youtube.com/watch?v=BnIKrcU2yOQ) — Elliot Harrow — 158,751 views (approximate_public)

**Own-channel evidence:** EnwI4U8WQRk 9,292.

**News hooks:** Chinese engine clone marketplaces

**Title:** China Is Selling Brand-New Chevy 350 V8s for $1,500 — Here Is the Catch
- Alt 1: The $1,500 Chinese Small-Block: What You Get and What You Don't
- Alt 2: A New Chevy 350 for $1,500? Inside China's Clone Engine Industry

**Thumbnail:** Crate V8 with a "$1,500" tag beside a GM Performance crate "$7,000" (TH-04/TH-05).

**Hook:** "A brand-new small-block Chevy from GM Performance is about seven thousand dollars. From Guangdong it is fifteen hundred — if you can live with the catch."

**Story:** Clone industry (who, where) → castings/tolerances → legal grey (GM IP, EPA) → buyer reports → verdict. 15 min.

**Footage:** marketplace screenshots, Donut/China's Biggest Machines citations, engine stock, GM archival stills

**Risks:** verify availability and legality claims; avoid promoting illegal imports

**Score rationale:** Demand 9: one niche comparable (83K) plus an adjacent 2.5M on-camera purchase. Outlier 8. Relevance 10: automotive engines, not heavy equipment. Competition 6. Packaging 8. Freshness 5. Feasibility 6: legality caveats limit footage/claims. Retention 4. Monetisation 5.

**Sources:** https://www.youtube.com/watch?v=_HY_yCBh1Vs

---

#### OPP-028 — Indonesia ordered 200 Chinese electric dump trucks at one expo — the coal-mine fleet that shows where diesel haulage ends
**Score 58 (experimental, confidence low)** · cluster: 5 Natural experiments · difficulty low · competition low

**Why:** Dated 2026 order; fits electric-mining cluster with a different geography; moderate evidence.

**Demand evidence:** BuildWitt 1.9M; Earthmovers 461K.

**Comparable videos:**

- [The 210 Tonne Truck Driving 24/7/365 Across Australia](https://www.youtube.com/watch?v=mTtAl5uINtU) — BuildWitt — 1,900,000 views (approximate_listing)
- [Inside the PC9000 - Komatsu's Largest Mining Shovel Ever](https://www.youtube.com/watch?v=o_CmpQJCvus) — Earthmovers Media — 461,012 views (approximate_public)

**Own-channel evidence:** None.

**News hooks:** XCMG 200+ electric dump truck orders, Indonesia Coal & Energy Expo (May 2026)

**Title:** Indonesia Just Bought 200 Chinese Electric Dump Trucks for Its Coal Mines — Here Is the Machine
- Alt 1: The Electric Dump Truck Indonesia Chose Over Diesel — 200 at Once
- Alt 2: China's Electric Mining Trucks Are Winning Southeast Asia

**Thumbnail:** Electric dump truck in a coal pit, "200 ORDERED" (TH-06/TH-04).

**Hook:** "At a trade show in Jakarta one company took orders for two hundred electric dump trucks in three days."

**Story:** Order → the truck → economics in coal haulage → Western competitors → implications. 14 min.

**Footage:** XCMG films, expo stills, stock

**Risks:** smaller story; Indonesia less resonant for US audience

**Score rationale:** Demand 6: no direct comparable; Indonesia is a weak hook for a US/AU audience. Outlier 5: none specific. Relevance 11. Competition 7. Packaging 6. Freshness 7. Feasibility 9. Retention 3. Monetisation 4.

**Sources:** https://www.chinatrucks.org/news/2026/0528/article_11525.html

---



---

# 9. Production Feasibility

## Production Feasibility — Footage, Licensing and Constraints

**Date:** 2026-11-29 · **Owner constraints (stated):** faceless; Minimax AI voiceover; Claude-Code-assisted editing; 15–20 min target; footage sources not stated. **Convention:** every footage lead carries an access status; nothing here is legal advice.

### 1. What the niche actually runs on (observed)
Across the 78 competitor listings, faceless channels in segments C and D (see `reports/competitor_landscape.md`) visibly rely on: manufacturer promotional films and show footage (SANY, XCMG, Zoomlion, LiuGong, BYD), news-agency clips (CGTN, Xinhua/New China TV, Bloomberg, Global News), dealer and owner videos, trade-show walkarounds (bauma CHINA, ConExpo), AI-generated stills/renders for thumbnails and B-roll, and stock. Whether each channel holds licences is unknowable from outside; several large channels in the sample are the rights-holders themselves (FD Engineering, WELT, Bloomberg).

### 2. Source register for footage (status as of 2026-11-29)

| Source | What it has | Access status | Notes |
|---|---|---|---|
| **XCMG Group YouTube** (@XCMGgroup) | Product films, crane records (XCA4000), electric mining prototypes, bauma CHINA 2026 live streams and recaps | Public, standard YouTube licence — **reuse unverified** | Press office contact is the route to written permission; no B-roll download page found |
| **SANY Group YouTube** (@SANY_Group) | Excavator/crane films, 40th-anniversary bauma 2026 material | Public, standard licence — **unverified** | SANY America site has press releases, no media kit found |
| **Zoomlion Global / Mobile Crane / Tower Crane** | 4,000-ton crane in action (1.3M views), bauma 2026 AI machines, 73 m electric pump | Public, standard licence — **unverified** | PR via PR Newswire |
| **LiuGong Global / North America** | Wheel loaders, electric 922F, T-series | Public — **unverified** | |
| **Newman Tractor** (SANY dealer, KY) | SANY Georgia plant tour, SANY vs Bobcat showdown | Public, third-party creator — **permission required** | |
| **Manufacturer press rooms** (sanyglobal.com/press_releases, PRNasia SANY room, Zoomlion PR Newswire) | Stills + text; occasionally video links | Press materials are generally supplied for editorial use — **confirm terms per item** | |
| **Licensed news footage** (imagelinkglobal.com XCMG at CONEXPO/KOMATEK) | Event B-roll with soundbites | **Paid licence** | |
| **Free-licence stock**: Pexels (~4.6K excavator videos; free, no attribution, modification allowed; no endorsement implication, no standalone resale), Pixabay (107+ excavator 4K/HD clips; free, no attribution; no commercial use of clips containing recognisable trademarks/logos), Mixkit (60 excavator clips), Coverr | Generic excavators, loaders, dump trucks, cranes, mining, factory | **Verified 2026-11-29**: Pexels and Pixabay licences permit YouTube use without attribution — still check per clip for logos (Pixabay) and identifiable people | Generic, not brand-specific; best for B-roll between manufacturer segments |
| **Paid stock**: Storyblocks, Adobe Stock, Getty, Envato, Depositphotos | Mining trucks, CAT/Komatsu at work, aerials | Royalty-free subscriptions | Needed for Western-brand comparison shots |
| **US government** (DVIDS, USACE, DOE, NASA) | Military/engineering/energy | DVIDS copyright page (checked 2026-11-29): works by US Government employees are not copyright-protected, but third-party rights may apply; commercial use requires the DoW non-endorsement disclaimer and obscuring distinctive military markings; search results could not be retrieved (empty response) — **content coverage unverified** | Useful for US infrastructure/engineering B-roll (USACE), not for Chinese machines |
| **Fortescue / mining-company media** | XCMG electric haul trucks and loaders in the Pilbara (2026) | Corporate media pages — **unverified** | Strong for the electric-mining opportunity |
| **YouTube Creative Commons search** (filter: Creative Commons) | Misc. | CC BY only where the uploader held full rights | Verify the licence field on each video |
| **AI-generated imagery** (current house practice) | Thumbnails, establishing shots | Owner-generated | Keep for thumbnails; limit as primary B-roll (policy and credibility risk) |

### 3. Licensing considerations [sourced, not legal advice]
- YouTube's standard licence grants no reuse right; only videos explicitly marked **CC BY** may be reused (with attribution), and CC BY can only be applied to 100% original uploads ([YouTube licence types](https://support.google.com/youtube/answer/2797468)).
- Manufacturer promotional films are copyrighted works; commentary/documentary use may or may not qualify as fair use in the US. Written permission from the press office removes the risk; several manufacturers are promotion-hungry (XCMG and SANY publish bauma material within days).
- YouTube's July 2026 inauthentic-content policy targets mass-produced, repetitive, low-originality uploads, not AI tools per se ([Tubefilter](https://www.tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update/)). Original research, original narration and varied structure are the protection; Gritty Industry's twelve near-identical "Killer" videos are the pattern to move away from.

### 4. Feasibility ratings used in `data/content_opportunities.json`
- **low difficulty** — subject has abundant manufacturer/show footage plus stock; no exclusive access needed.
- **medium** — needs a specific event's footage (e.g., Fortescue deliveries, a tariff ruling) or a mix of 3+ sources.
- **high** — depends on access/footage that cannot be verified as obtainable (factory interiors with no public film; owner teardown footage).

### 5. Open items
1. Owner to state current footage sources and whether any licences/permissions exist.
2. DVIDS/USACE machinery coverage to be checked in a browser (Pexels and Pixabay verified).
3. Press-office permission requests to XCMG, SANY, Zoomlion, LiuGong (template drafted on request).



---

# 10. 90-Day Strategy

## 90-Day Channel Revival Strategy — Gritty Industry

**Date:** 2026-11-29 · **Inputs:** `reports/channel_diagnosis.md`, `reports/competitor_landscape.md`, `reports/competitive_gaps.md`, `reports/packaging_intelligence.md`, `data/content_opportunities.json`, `reports/production_feasibility.md`.
**Owner constraints:** faceless, Minimax voice, Claude-Code-assisted editing, 15–20 min. **Assumed capacity:** 2 uploads/week (the channel sustained 2.5–3/week Aug–Oct; 2/week leaves time for packaging tests). If capacity is 1/week, keep the order and halve the calendar.

### 0. The thesis in four lines [judgement from measured evidence]
1. The audience YouTube found for this channel is men over 45 in the US, Canada, Australia and the UK who recognise CAT, Deere, Cummins and Peterbilt on sight. Serve them only.
2. Every upload needs an American reference point and a concrete number; the mechanism that worked (iconic rival + Chinese challenger + number) stays, the literal "Killer" template goes.
3. Rotate six title/thumbnail structures so nothing repeats on consecutive uploads; the niche punishes repetition within 3–6 uses and YouTube's July 2026 policy names it.
4. Publish consistently (2/week), because the channel has no search or subscriber floor: Browse is the only engine and it stops when uploads stop.

### 1. Channel identity (what the channel description, banner and playlists should say)
**Gritty Industry — the machines China builds, measured against the ones America knows.** Showdowns, factory access, price breakdowns, brand histories and honest verdicts on heavy equipment, trucks, engines and farm machinery. Playlists: *Showdowns* · *Made in America (by China)* · *Price Gap* · *Brand Histories* · *The Catch* · *Case Studies*.

### 2. Days 1–30: re-establish Browse with proven subjects, new packaging (8 uploads)

| # | Day | OPP | Structure | Title (main) | Thumbnail | Hook | Difficulty | Evidence |
|---|---|---|---|---|---|---|---|---|
| 1 | 2 | OPP-001 | Showdown | SANY vs Caterpillar: We Compared the $75,000 Excavator to the $140,000 One | Split, red SANY / yellow CAT, "$75K vs $140K" | Same 50-ton class, same job; where the $65,000 went | low | GI 157K on this subject; Massive Machina 568K showdown |
| 2 | 5 | OPP-032 | Price gap | Where the Other $65,000 Goes: Why a SANY Costs $75K and a CAT Costs $140K | Exploded view with cost labels | Same steel, same pump, often the same engine | low | Sequel to the 157K video (370 comments asked this) |
| 3 | 9 | OPP-004 | History | The Cummins 5.9 Built America's Pickups. China Now Builds More of Them Than Cummins Does. | 12-valve block, "MADE IN WUHAN" | The most-built 12-valve factory is in Wuhan, with permission | low | Heavymatic 317K–1.4M; Harrow 158K on 2.5K subs |
| 4 | 12 | OPP-030 | Place / import | Thousands of Americans Are Buying $5,000 Chinese Excavators. Here Is What Actually Arrives. | Crate on a driveway, "WHAT ARRIVES" | Hundreds of crates a week with the same stencil | medium | 1.7–5.6M purchase videos, no faceless owner |
| 5 | 16 | OPP-012 | History / verdict | SANY Took the Excavator Crown From Caterpillar in 2020. CAT Just Had Its Best Quarter Ever. | Scoreboard over CAT and SANY | Both things are true | low | Heavymatic CAT history 1.4M; Q3 2026 results |
| 6 | 19 | OPP-003 | Price gap | How China Sells a $4,000 Excavator — the Real Cost Breakdown vs a $36,000 Kubota | "$4,000" large, small "vs $36,000" | Where the $32,000 goes | low | JEFFSCAVATOR 321K/229K |
| 7 | 23 | OPP-002 | Place | Inside the Georgia Plant Where China's SANY Builds Excavators for America | Red SANY on a US plant floor, "BUILT IN GEORGIA" | 230 acres, Chinese name on the gate, since 2006 | medium | 183K dealer clip; GI's best CTRs were "already in America" |
| 8 | 26 | OPP-007 | Verdict | The Catch With $5,000 Chinese Excavators — What Owners Report After 2 Years | Leaking component circled, "THE CATCH" | Everybody shows the crate; nobody shows year two | low | Megaprojects 3.3M contrarian; JEFFSCAVATOR 159K |

**Sequencing logic:** alternate heavy (CAT/SANY) and compact (mini excavator) subjects so the recommender tests both audiences; never two showdowns or two price-gap videos in a row; the two "catch" videos (8 and later 17) bracket the import videos so the channel is not read as a sales pitch for Chinese machines.

**Packaging tests in this window** (`packaging_intelligence.md` §6): run YouTube Test & Compare on uploads 1, 3 and 5 (declarative vs question text; photoreal vs AI composite). Log results in `data/research_history.json`.

**Success markers at day 30 [targets, not predictions]:** Browse CTR back above 6% on at least four uploads; at least one upload above 25K impressions in its first week; average % viewed ≥ 28% (it was 26.4% lifetime).

### 3. Days 31–60: widen to trucks, farm and mining with the same rules (8 uploads)

| # | OPP | Structure | Title (main) | Why here |
|---|---|---|---|---|
| 9 | OPP-005 | Case study | Brazil Let Chinese Tractors In. Two Years Later, Here Is What Happened to John Deere. | Deere audience proven (40.9K); case-study grammar 101K on 2.5K subs |
| 10 | OPP-015 | History | Kenworth Is Retiring the W900. China's 660-HP Road-Train Truck Wants Its Buyers. | Peterbilt/Kenworth titles were GI's highest CTRs (8.7%) |
| 11 | OPP-006 | Place / mining | Fortescue Is Replacing Its Caterpillar Fleet With 200 Chinese Electric Trucks — Here Is the Machine | Australia is GI's #3 market; 2026 deliveries |
| 12 | OPP-018 | Showdown | SANY vs Bobcat vs a $7,000 No-Name: Three Mini Excavators, One Job, Three Prices | Re-test of the failed Bobcat subject with new packaging |
| 13 | OPP-025 | Place | A Chinese Electric Semi Just Delivered in Texas Despite a 100% Tariff — Here Is How | "Already in Texas" + tariff math; Harrow proved 102K |
| 14 | OPP-016 | Place | The Chinese School Bus Factory in California — and Why Blue Bird Wants It Gone | Sequel to GI's 30.5K school-bus video |
| 15 | OPP-010 | Simple machines | Farmers Want a Tractor With No Computer. China Still Builds One. | Right-to-repair grievance, 165K on 1K subs |
| 16 | OPP-021 | History | Komatsu Spent 50 Years Catching Caterpillar. Then China Arrived. | Komatsu known to AU/CA mining viewers |

**Day-60 review:** rank uploads 1–16 by Browse CTR and first-7-day impressions; drop the weakest *cluster* (not the weakest video) from the day-61–90 plan and double the strongest.

### 4. Days 61–90: double down on the two strongest clusters, add timed and experimental slots (8 uploads)
Default assignment (to be revised at the day-60 review): 3 × Showdowns (OPP-013 electric loader, OPP-029 Shantui vs D8T, OPP-026 cranes), 2 × History (OPP-024 Weichai, OPP-027 mechanical diesels), 1 × Place (OPP-008 LiuGong Texas), 1 × Economics (OPP-011 fire truck — a controlled re-test of a failed GI topic with Inside China Business's 293K as the benchmark), 1 × Experimental (OPP-020 XCMG Canada or OPP-009 auctions, whichever has the better news hook in February).

Timed slot: OPP-017 (bauma CHINA 2026 round-up) only if produced within the first two weeks of December; otherwise drop it — show content decays.

### 5. The ten videos to prioritise first (answer to the brief)
1. OPP-001 SANY vs CAT showdown · 2. OPP-032 Where the $65,000 goes · 3. OPP-004 Cummins 5.9 / DCEC · 4. OPP-030 The $5,000 excavator wave · 5. OPP-012 CAT lost the crown and won anyway · 6. OPP-003 $4,000 excavator cost stack · 7. OPP-002 SANY Georgia · 8. OPP-007 The catch · 9. OPP-005 Brazil tractors · 10. OPP-015 W900 vs road train.

### 6. Subjects to stop pursuing (evidence in `channel_diagnosis.md`)
Phones, appliances, chips, nuclear, pharma supply chain, ships without a machine story, traffic-light/garbage "smart city" civic pieces (one hit, no repeat), politics-led framing with Xi imagery, generic "China built the impossible X" without a US rival, and the literal "X Killer / IN TROUBLE?" template.

### 7. Operating rules
- **Cadence:** 2/week, same days; never a gap over 10 days (November's single upload coincided with the collapse).
- **Rotation log:** a one-line record per upload of structure + thumbnail layout; no repeats on consecutive uploads.
- **Accuracy:** every number in a title has a source in the description (protects against the "inauthentic" and "misleading" policy readings and builds trust with a 45+ audience).
- **Footage:** request written permission from SANY America, XCMG, Zoomlion and LiuGong press offices in week 1 (`production_feasibility.md`); until then rely on press material, stock and attributed stills.
- **Transcripts:** when the owner's transcript batch arrives (`scripts/fetch_transcripts.py`), update `data/video_reverse_engineering.json` hooks and structure notes for the top 50 and revise this plan's hooks accordingly.
- **Refresh:** re-run the collection pipeline at day 45 and day 90 (`MASTER_RESEARCH_RULES.json` → refresh_procedure) to re-score the backlog against new competitor data.



---

# 11. Limitations

## Known Limitations (living document)

Updated 2026-11-29.

1. **Transcripts unavailable from the cloud container.** YouTube blocks caption and watch-page requests from this IP range. See `environment_readiness_report.md` for the three workable options. Until resolved, narrative-structure findings are description- and comment-based and are labelled as such.
2. **No browser playback.** Watch pages hit reCAPTCHA. "Watched the video" is never claimed; inspection means title + thumbnail + description + metadata + comments (+ transcript if supplied).
3. **No YouTube Data API.** Blocked by network policy. Public view counts from listings are rounded above 10K (e.g. "157K"); exact counts come from the per-video metadata route, which is used for every video that enters the database.
4. **Competitor subscriber counts and views are public snapshots** at collection time; private metrics (CTR, retention, revenue) of competitors are unknowable and will never be stated.
5. **Own-channel analytics cover only the Content tab**, 2026-07-20 to 2026-11-27. No traffic-source, geography, audience or revenue tabs supplied. Several per-video columns are empty in the export.
6. **Daily data per video exists only for the top 5 videos** (`Chart data.csv`). Decay curves for the other 35 videos cannot be reconstructed.
7. **Channel age is ~4 months.** "Historical median" and "recent median" for Gritty Industry are nearly the same population; outlier maths on the own channel uses the full set.
8. **Footage licensing** cannot be verified from this environment beyond what source pages state. Every footage lead will carry an access status of `unverified` unless a licence page was read.
9. **Video database first pass is top-heavy.** The 500 collected videos were selected by priority (recent high-view search hits and channel tops first), so 469 of 500 exceed 100K views. Pattern medians computed on the DB are survivorship-biased; the search-sweep medians (1,694 recent videos, approximate views) are the right basis for structure comparisons. 950 further selected videos (`data/raw/video_selection_full.json`) remain to be collected in a second pass.
10. **Reverse engineering is description/chapter-based.** No narration was heard; hooks are inferred from first description lines and chapter titles, which on these channels mirror the opening claims. Update when transcripts arrive.
11. **Opportunity scores are judgement.** They follow the rubric and cite evidence but are not calibrated predictions; after 8 uploads, compare realised CTR/impressions with the scores and recalibrate.



---

# 12. Environment Readiness and Method

## Environment Readiness Report

**Date:** 2026-11-29 · **Container:** Linux x86_64, Python 3.13.18, Node 22.23.5, ffmpeg 6.1.1, 60 GB free disk.
**Rule applied:** no capability is listed as available unless it was executed successfully in this session.

### Capability matrix

| Capability | Status | Evidence (tested 2026-11-29) |
|---|---|---|
| Working directory / git persistence | **Available** | Repo at `/home/user/gritty-industry-research`; structure created; commits push to branch `claude/youtube-channel-strategy-m38uxn` |
| YouTube search results (titles, views, upload age, channel, duration, video ID) | **Available** | `results?search_query=…` returns full `ytInitialData`; 36 videos parsed from one query, filter parameters (upload date, duration) accepted |
| Channel video listings (all videos, title, views, duration, ID) | **Available** | yt-dlp flat listing of @bizupscaling returned all 40 videos + subscriber count + description; raw curl of channel page also works |
| Per-video metadata (exact views, likes, comments, upload date, description, tags, channel subs) | **Available** | yt-dlp with mobile-web client returned full metadata for 2jTOpL00puc (157,242 views, 1,996 likes, 370 comments) |
| Thumbnail download + visual inspection | **Available** | `i.ytimg.com/vi/<id>/maxresdefault.jpg` → 1280×720 image, opened and viewed |
| Headless browser (Chromium + Playwright, Node) | **Partially available** | Channel page rendered and screenshotted. Watch pages redirect to a Google reCAPTCHA "unusual traffic" wall from this container's IP. Browser playback of videos is therefore **not available** |
| Video transcripts / captions | **NOT available from this container** | yt-dlp web client: "Sign in to confirm you're not a bot". youtube-transcript-api: `IpBlocked`. Mobile-web client returns metadata but zero caption tracks. Direct watch-page fetch: 302 to captcha. Not attempting further client-spoofing per owner rule "do not bypass website restrictions" |
| YouTube Data API v3 | **NOT available** | `googleapis.com` returns 403 PERMISSION_DENIED from the environment network policy; no API key configured. Not required for the public-data plan |
| Web search (for news, manufacturer footage, press) | **Available** | WebSearch tool present (not yet exercised) |
| CSV processing | **Available** | pandas 3.0.5 read all three exports; stats computed |
| JSON creation + schema validation | **Available** | jsonschema 4.26.0 installed; Python json stdlib |
| Image processing | **Available** | Pillow 13.0 |
| Charts | Not installed | matplotlib missing; installable from PyPI if reports need charts |
| Python packages installed this session | — | `yt-dlp 2026.11.23`, `youtube-transcript-api` (blocked, kept for a possible local run) |

### Request budget / rate-limit observations

- Watch-page requests triggered Google's anti-bot wall after a handful of calls. Search and channel listing endpoints remained open throughout (re-verified after the block).
- Collection scripts will: pace requests (2–4 s gaps), cache every response to `data/raw/`, prefer listing endpoints over watch pages, and use the mobile-web metadata route only for videos that enter the database.

### What the transcript gap means for the assignment

Parts 8 and 10 ask for hook / structure analysis using transcripts. From this container I can analyse: title, thumbnail, description (which often contains the hook sentence), length, publish date, views, likes, comments, and the comment text. I **cannot** read the spoken narration. Options, in order of preference:

1. **Run the transcript step on your own computer.** I write `scripts/fetch_transcripts.py`; you run it locally (residential IP is not blocked) and commit the output to `data/raw/transcripts/`. Takes minutes, costs nothing.
2. **Attach your computer to this session** (Remote Control). Same script, I run it, nothing for you to do except approve the attach.
3. **Proceed without transcripts** and label all structure findings "description/comment-based, narration not inspected". Weaker Part 8.
4. Not recommended: supplying YouTube account cookies to the container. It would work, but it hands your logged-in session to a cloud machine.

### Data collection plan (for approval, not yet executed)

| Stage | Method | Est. requests | Cost |
|---|---|---|---|
| Own channel full audit | listing + 40 metadata calls + 40 thumbnails | ~90 | none |
| Competitor discovery | ~60–80 search queries across Part 5 categories A–O, with date/duration filters | ~80 | none |
| Competitor profiling (30–50 channels) | one listing per channel | ~50 | none |
| Video database (200–400 videos) | metadata per video + thumbnail | ~400–800 | none |
| Transcripts | see above | — | none |
| Web research (news, footage sources) | WebSearch | ~50–100 | included |

No paid APIs or services will be used. The Higgsfield video-analysis tool present in this session consumes credits and will **not** be called without explicit approval.
