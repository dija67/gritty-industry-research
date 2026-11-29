# Channel Diagnosis — Gritty Industry

**Date:** 2026-11-29 · **Evidence:** YouTube Studio exports (Content, Traffic source, Geography, Age, Gender, New/Returning, Watch behaviour), public metadata and thumbnails for all 40 videos (`data/own_video_analytics.json`, `data/channel_profile.json`, `input/thumbnails/`).
**Convention:** statements marked **[measured]** come from first-party or public data; **[judgement]** is analyst interpretation; **[hypothesis]** needs more evidence.

---

## 1. The short version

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

## 2. What was working (evidence)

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

## 3. Why the channel declined (ranked causes)

### Cause 1 — Loss of Browse click-through on post-September uploads **[measured]**
Impressions are the output of the recommender; CTR is the main input it reacts to. Across the 40 videos the correlation between CTR and log(impressions) is 0.44; between retention and impressions it is 0.05.

CTR of uploads by month (median): Aug 6.4% → Sep 6.1% → Oct 3.8% → Nov 4.5% (n=1).
October's twelve uploads earned 2,847–42,670 impressions each; only one (Inside China's Excavator Factory, 5.65% CTR) converted them into meaningful views (7,592). Eight of twelve October uploads had CTR below 4.1%. The recommender tested them on the existing audience, the audience did not click, distribution stopped.

### Cause 2 — Topic drift away from what the audience was recruited for **[measured]**
The audience was recruited almost entirely by four videos about Chinese heavy machinery and trucks threatening Caterpillar, Deere, Cummins and school-bus makers. From 6 September onward the channel published: Whirlpool, Apple phones, Dyson, traffic lights, construction robots, a 14,000-ton crane, an electric-motor factory, a fire truck, Deere layoffs, BYD trucks "INSANE/SHOCKED". Only four of the last fifteen uploads named a rival heavy-equipment brand, and two of those (Bobcat, Trailer) were weak rivals.

### Cause 3 — Format fatigue in the winning template **[measured by inspection]**
Between 20 September and 23 October five thumbnails reused the red-SANY-vs-yellow-CAT composition with "CAT IN TROUBLE?", "CAT NEXT?", "DEERE IN TROUBLE?", "BOBCAT'S IN TROUBLE" text. Views: 3,023 → 828 → 755 → 674 → 1,354. The same audience was shown the same picture five times. This is also the pattern YouTube's July 2026 "inauthentic content" clarification describes (mass-produced, near-identical videos) — see §6.

### Cause 4 — Upload collapse in November **[measured]**
Twelve uploads in October, one in November, none since 14 November. A Browse-dependent channel with no subscriber base receives almost no impressions when it stops publishing. November's 5,707 views are long-tail from August/September videos.

### Cause 5 — No retention engine, no subscriber engine **[measured]**
- Average view duration 5:37 on a median 21-minute video (26% viewed). Viewers leave at roughly the quarter mark regardless of topic.
- 1,492 subscribers from 375K views (0.4% conversion). Returning viewers delivered 24% of views but 0 "regular" viewers.
- Suggested-video CTR is 4.55% against Browse 7.44%: the videos do not win when placed next to competitors' videos, only when pushed cold to the home feed.
These did not cause the decline but they mean there is no floor: when Browse stops, everything stops.

### Causes considered and rejected
- **Seasonality:** no evidence; the niche's competitor uploads from Oct–Nov 2026 are performing (see competitor data). 
- **Audience mismatch by geography:** rejected as a cause of decline; US share actually rose from 28% (Aug) to 42% (Oct). The viral video pulled in more non-US viewers (IN, MY, PH, ZA), not fewer.
- **Thumbnail craft:** rejected; legibility, contrast and composition are at competitor standard.
- **Video length:** unproven either way; all videos are 14–26 min, so length cannot be isolated within this channel. Competitor data in `reports/outlier_analysis.md` addresses it.

---

## 4. Is the positioning too broad? **[judgement, grounded in measured groupings]**
Yes. The channel description promises "machines, factories, trucks, engines, technologies"; the uploads span pharma supply chains, nuclear reactors, smartphones, washing machines, chips, traffic lights, robots and ships. The audience that YouTube found for the channel wants one thing: **Chinese heavy equipment and commercial vehicles versus the American brands they know.** Everything outside that cluster has a median of ~600 views.

The channel does have a clear audience identity — the audience defined it — but the upload schedule did not honour it.

---

## 5. Has the successful format been abandoned?
Partly. The last upload that fits the proven pattern with a strong rival was *Mack Truck Killer* (24 Sep, 4,168 views). After that the pattern was applied to weak rivals or dropped. But note: simply resuming "X Killer" is not the answer either — the format's own CTR was decaying (Cause 3). The pattern to keep is *iconic American machine brand + concrete Chinese threat + numeric consequence*; the packaging must rotate. See `reports/packaging_intelligence.md` and `reports/90_day_strategy.md`.

---

## 6. The "X Killer" repetition risk (owner's question)
**Policy [sourced]:** YouTube's July 2026 update renamed "repetitious content" to "inauthentic content"; it demonetises channels that mass-produce near-identical videos with minimal original input, and explicitly says AI tools for scripting, voice, thumbnails or editing are allowed when the output is original and varied ([Tubefilter](https://www.tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update/), [TechCrunch](https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/)).
**Risk assessment [judgement]:** twelve "China Built a ___ Killer" titles with near-identical AI thumbnails, AI voice and the same structure in ten weeks is the kind of pattern that policy describes. The data says the audience also stopped clicking it. The recommendation (detailed in `reports/90_day_strategy.md`) is to keep the *mechanism* (named American rival, concrete threat, number) and retire the *literal template* (the word "Killer", the red-vs-yellow split, the "IN TROUBLE?" text) in favour of rotating structures drawn from competitor outliers.

---

## 7. What the audience data says to build for
- **Who:** men, 45–65+, US/Canada/Australia/UK, who recognise CAT, Deere, Cummins, Peterbilt, Kenworth, Mack, Freightliner, Bobcat, Komatsu on sight. 65+ viewers watch longest (29.3% viewed) and are the largest single bracket (25.8%).
- **Where they find you:** home feed. Browse CTR 7.4% is the number to protect; every upload must be built to earn a click from that specific audience.
- **What converts them:** a threat to something they know, stated with a number.
- **What loses them:** consumer electronics, politics-forward framing (Xi's face), abstract scale without a rival, and seeing the same thumbnail twice.

---

## 8. Open questions the owner can answer
1. Date the channel was accepted into the YouTube Partner Program (to confirm the monetisation hypothesis in §2).
2. Why uploads stopped after 14 November.
3. What footage sources are used (needed for feasibility scoring; see `reports/production_feasibility.md`).
