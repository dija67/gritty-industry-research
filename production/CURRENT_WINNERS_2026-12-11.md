# What is winning right now in our niche, and how we blend it in — 2026-12-11

Owner's instruction (2026-12-11): do not pick the next video from Caterpillar-subject winners alone; reverse-engineer what is working this month and last month for channels in this niche and sub-niche, leave no stone unturned, then blend it into our topic. This memo is that sweep. Every figure marked [measured] comes from the files named in §1; anything else is my judgement and says so.

## 1. How this was measured [measured]
- **Search sweep, 2026-12-11:** the 73-query research list plus 40 new queries (tariffs, Chinese cars, made-in-America, teardowns, prices, brand names), each with YouTube's *this month* and *long + this month* filters: 226 searches, 3,605 results, 2,230 distinct videos. After removing excluded channels, keeping ≥8 min, ≤35 days old and a niche keyword in the title: **1,719 videos**. Of those, 352 are at or above 20K views and in our lane after removing cars, phones, military, food and kids' content.
- **Channel pass:** 66 channels that produced those winners or that we track, each with its full video list (up to 300) and subscriber count from yt-dlp, plus its uploads from the last 31 days. File: `data/raw/cache/channel/` (refreshed today); summary in this memo.
- **Exact metadata** (upload date, likes, subscribers on the day) for 25 comparables via yt-dlp.
- **Thumbnails** of the 50 strongest in-lane winners on a contact sheet, read by me.
- **Own channel:** `data/own_video_analytics.json` (40 uploads with Studio CTR and retention) and `data/research_history.json` (the five December uploads).
- Views are the numbers on the day. Search-page views are approximate; metadata views are exact.

## 2. The scoreboard: formats that are winning in the last 35 days [measured]
Faceless, narrated, in our lane, small or mid channels. Ratio = views ÷ subscribers on the day.

| Format | Examples (views, upload date, subs, ratio) | Read |
|---|---|---|
| **A. "Why [American brand] quit / refuses / lost" (a decision story)** | Heavymatic "Why Caterpillar Quit Farming" 77.6K (30 Nov, 60K subs, ×1.3); Heavymatic "Why Ford Quit the Trucking Industry" 95.4K (16 Nov); Truck Tropia "Why Caterpillar Refuses To Sell Trucks Again?" 106.8K (15 Nov, 161K subs); Stalled Giants "John Deere Is Losing Everything: The $5 Billion Mistake" 75.9K (25 Nov, 6K subs, ×12.6) | **The strongest in-lane signal this month.** Same channel, same month: Heavymatic's "The ENTIRE History of Caterpillar (1883–Today)" got 4.2K on 8 Nov while its two "why they quit" videos got 78K and 95K. A plain brand history is not what is working; a brand *decision* with a why is. |
| **B. "Why America can't build X anymore / who destroyed it"** | CaspianReport "Why America can't build ships anymore" 146K in 1 day (10 Dec, 1.85M subs); Not What You Think "Why US Aircraft Carriers Now Take 16 Years to Build" 365K (6 days); Sound as a Dollar "Who Destroyed American Manufacturing?" 260K (14 Nov, **2.5K subs, ×104**); Bricks Market "Why Can't You Build a Brownstone in New York Anymore?" 115K (29 Nov, 3.2K subs, ×36); Owned Planet "Why It's Impossible to Make Shipping Containers Outside China" 88K (24 Nov, **84 subs**) | The macro version of our lane. Four of five are faceless. Three of five are channels under 3.5K subs. |
| **C. "Why everyone is suddenly buying a Chinese [machine]"** | Molten Nation, 2.3K subs, 28 uploads: UV printer 225K (28 Nov, ×98), CNC machine 85K (1 Dec), 3D printer 78K (22 Nov), laser welder 10K; its "China Just Made…" uploads 64K–132K; its channel median before November was about 1K | A channel that found its formula in the last three weeks. The device: the buyer's side ("everyone is buying"), a price-to-capability twist, no fear. Thumbnail "PRINTS ON ANYTHING": a capability claim, not a threat. |
| **D. Then-vs-now and price-per-horsepower comparisons** | Hillside Ag "50 Years of 125 HP Compared: John Deere 1975 4430 vs 2026 6M 125" 135K (5 Dec, 2.9K subs, ×47, **9 min**); P.X. Farms "A 300hp Tractor for £65,000? The Chinese Machinery Changing the Game in Australia" 119K (6 Dec, on camera); It's icy Customs "Rippa R18 Pro 4 Months Later" 85K (14 Nov, 7.8K subs) | One number on the thumbnail ("1975 vs 2026", "£32,000 For 110BHP?!", "$6300 BROKEN"). |
| **E. Industrial empire histories** | Money History, 2.9K subs, 9 uploads: Koch $125B 148K (11 Nov, ×50), Cargill $164B 261K, land empires 99K | Private industrial dynasties, told as money. 4 of 9 uploads above 50K on a channel that is weeks old. |
| **F. Teardown / discovery with a national frame** | Australia Orbit "Australian Engineers Tore Apart a Chinese EV" 261K (4 Dec, 34.5K subs); 7 of its last 10 uploads ≥50K | Works for Australia Orbit because the whole channel is "Australia's new X". The same template run daily on Pruitt Engineered is dead (see §3). |
| **G. On-camera "I bought the cheapest Chinese / Cat machine"** | Diesel Creek 1.1M; Kevin Builds $5,000 crusher 2 years later 374K (5 Dec); BradenBuildz 295K; Calamity Kim 368K | Live, but on camera. The faceless cousin is format C or D. |

**Format medians across all 1,719 videos** (title keyword classes, median views, share ≥50K): "I bought" n=8 median 271K (75% ≥50K); history n=28 median 3.5K (25%); factory n=368 median 2.9K (16%); listicle n=101 median 2.5K (9%); price n=119 median 1.0K (17%); rivalry/"vs" n=91 median 951 (13%); teardown n=16 median 717 (6%); fear hook ("shocked/terrify/nobody saw") n=101 median 668 (9%). Title patterns from the pattern library: "named US brand" n=213 median 3.0K with 46 videos ≥50K, the most ≥50K of any pattern; "China built X" n=74 median 1.3K; "X killer" n=17 median 1.1K; "already here/landed" n=7 median 146; "could replace / end of" n=8 median 1.1K.

**Length:** 16–20 min n=110 median 3.6K, p75 34.5K (best of the under-30-minute buckets); 20–30 min n=739 median 1.2K. Our 17–19 min target holds.

## 3. What is dying right now [measured]
The channels that run the daily "BREAKING NEWS / China just built / what they found should terrify" template:

| Channel | Subs | Last 10 uploads, median views | Last 30 days |
|---|---|---|---|
| Pruitt Engineered | 10.1K | 945 | 18 uploads, median **978**, one at 27K; the "$9,000 Chinese excavator teardown" (121K in Oct) was not repeatable |
| China Engineered Docs | 5.5K | 1,900 | 18 uploads, median 2.1K, one at 93K |
| Hank Mercer | 4.4K | 387 | — |
| Highway Iron | 2.1K | **26** | one 187K hit in Oct, then 5–61 views per upload |
| Elliot Harrow | 2.6K | 8,300 | after the 170K Cummins hit |
| States 2050 | 126K | 18,500 | 7 uploads, median 21K: a 126K-sub channel at ×0.15 |
| Ann Sine | 22.8K | 38,500 | 5 uploads, median 54K, one at 305K: the Elon-attached "impossible machine" clones |

Judgement: the mass-produced fear template still throws a hit every 20–40 uploads, and then the channel's median collapses because the audience learns the thumbnail is a bluff. Our 14 uploads from 5 Oct to 14 Nov were in that register (14 consecutive under 5% CTR [measured]). Not copying it is the right call, and the data this month is stronger than it was on 4 December.

## 4. What the winning thumbnails do this month (contact sheet of 50) [measured, read by me]
1. **A verdict in giant type, usually a quote or a judgement:** "IT'S OVER" over a John Deere dealership on fire (Stalled Giants 76K), "WHO GOT RICH?" (Sound as a Dollar 260K), "STILL WORKING" (When America Made Everything 110K), "THEY DID IT" (Anastasi 320K), "BYE BYE DETROIT!" (Xylontech 115K), "NO COMPUTER!" (RPM Geek 55K), "GOODBYE WINDOWS!" (Eastern Engine 67K), "5 LAST FOREVER / 3 BANKRUPT YOU" (Henry Calloway 85K), "WHY ANOTHER?", "JUST A BOX?", "Why Not?" (Truck Tropia 107K).
2. **One number:** "50,000 TONS", "$6300 BROKEN", "£32,000 For 110BHP?!", "NEW $15,000 TRUCK!", "1975 vs 2026", "16.4 LITERS 610 HP".
3. **A big brand logo or badge** as the subject: Cummins, Koch, John Deere, Huawei, Mack.
4. **A flag** (China, USA, Australia, UK) on roughly half.
5. **Two machines in one scene** for comparisons (Hillside Ag's two green tractors, "VS." between).
6. **Red "BREAKING / LIVE / EXCLUSIVE" labels** on about a third, and **politician or CEO faces** on about a third. These are the §3 channels' devices; Australia Orbit uses both and wins, but our own data (5 of our bottom 12 had faces, 0 of our top 12) and the July 2026 inauthentic-content rules keep them off our list.
Our corrected rule from 7 December (American machine + Chinese machine + China cue + 2–4 word verdict) is consistent with 1–5. One addition: **the verdict should read like a judgement or a quote, not a label.** "CAT LOST?" is a label; "IT'S OVER" and "WHO GOT RICH?" are judgements.

## 5. Our own evidence on these same subjects [measured]
| Upload (Oct 2026, cold channel) | Impressions | CTR | Views | What the thumbnail did |
|---|---|---|---|---|
| John Deere Is Losing Everything: Factory Layoffs… (8 Oct) | 4,096 | 4.2% | 674 | "DEERE IN TROUBLE?" label, dealership, red arrow |
| Why Chinese Tractors Are So Much Cheaper… (19 Oct) | **17,145** | **2.1%** | 911 | farmer's face, red tractor, no verdict, no American machine |
| This Video Will Change the Way You See Caterpillar Forever (23 Oct) | 4,103 | 3.6% | 755 | "CAT NEXT?" label, Chinese flag, yellow excavator |
| China Built a Bobcat Killer (15 Oct) | 9,023 | 2.7% | 828 | "BOBCAT'S IN TROUBLE" label |
| Every upload ≥30K (Aug–Sep) | 137K–1.4M | **6.0–8.7%** | 30K–157K | American machine + Chinese machine + flag + verdict ("END OF CAT?") |

The tractor upload is the one to learn from: YouTube gave it the largest test batch of October (17K impressions) because the subject was live, and the thumbnail converted at 2.1%. The subject was right; the packaging was a face and a label. Stalled Giants got 76K on the John Deere decline subject this month with "IT'S OVER" and a burning dealership; we got 674 with "DEERE IN TROUBLE?".

## 6. The blend: what each winning format becomes on Gritty Industry
Our rules stay: faceless, one American brand in the title, one number, declarative, no "killer/shocked/insane", the four-element thumbnail. Each line below is a current winner's mechanism applied to our topic, with the comparables that justify it.

| # | Concept | Winning format it copies | Comparables this month | Status |
|---|---|---|---|---|
| 1 | **Caterpillar let China take excavators. Here is where the money went.** Cat quit farming (Challenger sold to AGCO, 2002), quit truck engines (2008 announcement, EPA 2010), quit trucks (Feb 2016), and let SANY take the excavator crown (2020), then posted a $20.7B quarter with a $78.1B backlog. | A (brand decision story) + the China epilogue | Heavymatic 77.6K and 95.4K; Truck Tropia 106.8K; Stalled Giants 75.9K; our own 157K Cat video | **Video 5, next upload.** Brief re-angled today (`VIDEO_05_CAT_LOST_THE_CROWN/BRIEF.md`). |
| 2 | **Why America can't build a $175,000 excavator (and China can).** The cost stack from the video 4 brief, retitled into format B. | B (why America can't build X) + D (one price) | CaspianReport 146K/day; Sound as a Dollar 260K on 2.5K subs; Bricks Market 115K on 3.2K subs; Owned Planet 88K on 84 subs | **Video 6.** Dealer quotes still MUST VERIFY before the prices go in the title. |
| 3 | **Why everyone is suddenly buying a Chinese mini excavator.** Price per hour, the Rippa/Diesel Creek/BradenBuildz experience, the dealer map, the 3 that break. | C (Molten Nation's device) + D | Molten Nation 225K/85K/78K; It's icy Customs 85K; Henry Calloway 85K; Diesel Creek 1.1M (on camera) | **Video 7**, or sooner as a **re-package of upload 5** (10 Dec, "Nobody Saw China's $4,000 Excavators Coming", 46 views at 3.1% CTR): new title in this form and a "$4,000 / WORTH IT?" thumbnail on the existing video. Zero cost; owner's call. |
| 4 | **John Deere is losing everything, told the way that worked.** Re-package our 8 Oct upload: title "John Deere Lost $X Billion in Sales in Two Years. Here Is Who Is Buying Instead." and a thumbnail with a Deere badge, a red Chinese tractor beside it, "IT'S OVER?" | A + §4 rule 1 | Stalled Giants 75.9K on 6K subs | Re-package candidate, after the Deere sales figure is verified. |
| 5 | **The $X billion private empires that build America's machines** (Caterpillar dealers, Kiewit, Bechtel, Cargill's machinery side, the Koch of heavy equipment) | E | Money History 148K/261K on 2.9K subs | Backlog, needs a research pass; not before video 7. |
| 6 | **1985 vs 2026: a Cat D6 then and a SANY now, dollar for dollar** | D (Hillside Ag's 9-minute then-vs-now, ×47) | Hillside Ag 135K on 2.9K subs | Backlog. Short format (9–12 min) would be a first for the channel. |

**What we do not blend:** the daily "China just built / shocking" template (§3), teardown-with-terror titles (Pruitt's median 978), politician faces, BREAKING labels.

## 7. The maths on the next upload [measured inputs, my arithmetic]
- Comparables for concept 1, faceless, last 35 days: 77.6K, 95.4K, 106.8K, 75.9K. Median 86.7K on channels of 6K–161K subs. Stalled Giants' ×12.6 on 6K subs is the closest size match.
- Our own gate: every upload ≥30K had CTR ≥6.0%; no upload under 5% CTR passed 2,000 views. Current state: five December uploads at 2.0–3.4% CTR on 0.8K–5.0K impressions.
- Expected value, honestly: if the thumbnail converts at ≥6% on the first batch, the subject has shown 30K–157K on this channel (the Caterpillar video) and 76K–107K elsewhere this month. If it converts under 4%, it will do what the last 14 did (under 1,000 views) regardless of the subject. The upload exists to find the CTR, which is why the thumbnail gets three real variants and a 168 px check.

## 8. Rule changes from this sweep
1. **Title forms added to the allowed list:** "Why [American brand] quit / stopped / refuses…", "Why America can't build [X] anymore", "Why everyone is suddenly buying a Chinese [machine]". All three keep the research rules (declarative or why-form, one brand, one number where it fits, no question mark in the title).
2. **Thumbnail verdict reads as a judgement or quote** ("IT'S OVER", "WHO GOT RICH?", "WORTH IT?"), not a label ("IN TROUBLE", "NEXT?").
3. **Brand history alone is retired as a format** until a faceless comparable under 100K subs shows it working again (Heavymatic's 4.2K this month against its own 1.45M in 2024).
4. **Re-packaging is now part of the rotation:** one existing upload gets a new title and thumbnail per week, from the list above, measured at 48 hours.
5. This sweep repeats monthly; the weekly refresh covers the week.

## 9. Files
- This memo; `production/VIDEO_05_CAT_LOST_THE_CROWN/BRIEF.md` (re-angled); `data/research_history.json` (logged).
- Working files (not committed): sweep raw results, channel pass, contact sheets in the session scratchpad.
