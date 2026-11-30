# Gritty Industry — Production Playbook (instructions for the worker chat)

**Written by the research session, 2026-11-30.** This is the standing brief for any Claude Code session that scripts, edits or packages a Gritty Industry video. It is derived from the research database in this repo (`reports/`, `data/`). Where a rule comes from measured data it says so; where it is standard practice it says so. Read `MASTER_RESEARCH_RULES.json` first, then this file, then the video brief in `production/VIDEO_xx/BRIEF.md`.

## 1. Who we are making this for [measured]
Men, 45 and over (61% of views; 65+ is the largest bracket at 25.8% and watches longest), in the US, Canada, Australia and the UK, watching on the home feed. They recognise Caterpillar, Deere, Cummins, Peterbilt, Komatsu on sight, they distrust hype and dealers, and they leave the moment a video over-promises. Write for a retired equipment operator who knows more than the narrator about the machine and less about China.

## 2. Length and the retention facts [measured on our own 40 videos]
- Average percentage viewed does **not** change with length (correlation −0.02). Average view duration **rises** with length (+0.45): a 25-minute video earns more minutes than a 19-minute one at the same percentage.
- Our viewers leave at roughly the quarter mark whatever the topic: the five biggest videos all sit at 26–29% viewed with a view duration of 5:35–5:57 on 19–22-minute videos.
- The best-retained videos (33–36%) were narrative histories and direct comparisons ("How China Went From Copying Cars…", "China Launches a New Ship Before America Finishes Painting One"). The worst (12–16%) were hype titles with no concrete promise ("Will Leave You Speechless", "This Video Will Change the Way You See Caterpillar Forever", the 14,000-ton crane).
- Peer documentary winners in the database run a median of about 20 minutes (interquartile 16–27).
**Target: 16–20 minutes.** Long enough for mid-roll ads and for watch time, short enough that a 30%-viewed result is six full minutes. Do not pad; if the script runs 14 minutes, ship 14.

## 3. What determines average view duration (in order)
1. **The promise matches the payoff.** The title and thumbnail state one concrete claim; the first 20 seconds restate it with the number; the body delivers it. Over-promising is the measured cause of our worst retention.
2. **The number is in the first sentence.** Every top-five video's description opens with the stat ("one costs $140,000, the other $75,000"; "54% of China's market in a single month"). The narration must do the same.
3. **A question is always open.** Each chapter ends by raising the next one ("so where does the other $90,000 go?"). The strongest peer videos use a six-chapter spine with one open question per chapter.
4. **Visual change every 3–6 seconds, a new idea every 20–30 seconds.** Standard practice; our videos that lean on one static render for a minute are the ones that bleed at the quarter mark.
5. **Specifics over adjectives.** "406 horsepower, 104,700 pounds" beats "monster". The audience knows the specs; being wrong or vague loses them.
6. **No preamble.** No "in this video we will…", no channel intro, no sponsor read before minute 8. Cold open on the claim.

## 4. Script format (what the writer delivers)
A two-column script: left = narration (Minimax voice), right = what is on screen for that line. Target 2,300–2,900 words for 16–20 minutes at ~145 words per minute.
Mandatory structure (six chapters, YouTube chapter timestamps in the description):
1. **Cold open (0:00–0:35).** The claim with the number, the two machines named, one line of stakes, one line of what we will show. No music swell, no logo.
2. **The contest / the question (to ~3:00).** Set the two sides. For a showdown: who buys each machine, what it costs, what everyone assumes.
3. **The breakdown (to ~9:00).** The core evidence, in order from most concrete (price, specs) to least (support, resale). Each item on an on-screen card.
4. **The twist or the catch (to ~12:30).** The thing the viewer did not expect: where the cheap machine wins, where it loses, what the owner reports say.
5. **The bigger picture (to ~16:00).** One industry-level section only (e.g., SANY led global excavator units in 2020; CAT's record quarter). Keep it to facts with sources.
6. **The verdict (last 60–90 seconds).** A direct answer to the title's question for three buyer types, then one sentence pointing to the next video. End screen 20 seconds over the verdict, not after it.
Every number in the script carries an inline source tag [S1], [S2]… that maps to the source list in the brief and the description. If a fact cannot be sourced, it is cut, not softened.

## 5. Footage and visuals (what the editor uses)
Licensing status per source is in `reports/production_feasibility.md`. Priority order:
1. **Manufacturer footage** (SANY Group / SANY America, Caterpillar, XCMG, Zoomlion, LiuGong YouTube channels and press rooms) for machine beauty shots and factory interiors. Standard YouTube licence: use short excerpts with on-screen credit, or obtain written permission (request template in §9). Never run more than ~10 seconds of one manufacturer clip uninterrupted.
2. **Free stock (verified licences):** Pexels (~4.6K excavator clips, no attribution required), Pixabay (107+ excavator clips; no commercial use of clips showing logos), Mixkit. Use for generic digging, quarry, port and highway B-roll.
3. **Paid stock** (Storyblocks or similar) for the specific American-brand shots the story needs (a CAT 320 on a US jobsite, a Peterbilt on an interstate).
4. **Stills with motion** (press photos, spec-sheet renders, listing screenshots with the price visible) animated with slow push/parallax. Listing screenshots are the evidence for price claims; show them.
5. **AI-generated images** only for thumbnail composites and for a concept no footage exists for (e.g., an exploded cost-stack view). Never as the main B-roll of a real machine; the audience knows what a real CAT 320 looks like.
6. **Owner-channel clips**: do not lift. Use a still with on-screen attribution and a spoken "according to…" if an owner report is cited.
Rules: cut on action; match the narration's machine (never show a 349 while talking about a 320); keep the camera on the machine, not on flags or politicians; one wide establishing shot per chapter.

## 6. Graphics, text, sound
- **Chapter title cards** (2 seconds, lower-third style, white text on a dark band) at each of the six chapters, matching the YouTube chapter names.
- **Spec and price cards**: two-column side-by-side (SANY left, CAT right), one row revealed at a time as the narration reaches it. Keep the card up for the whole row list; dim rows already covered.
- **Numbers on screen** every time a number is spoken: large, one per screen, with the unit, sourced by a small footnote tag [S3].
- **Lower-third source stamps** for every screenshot or press image (outlet, date).
- **Maps** only when geography is the point (Peachtree City, Georgia; Changsha; Katy, Texas), 4–6 seconds, animated marker.
- **On-screen key phrases**: 3–5 words max, never full sentences, never the whole narration as captions (YouTube auto-captions exist).
- **Sound**: one continuous low-energy bed under narration (industrial/ambient, not cinematic trailer), ducked 12 dB under voice; machine natural sound from the clip under B-roll at −18 dB; a short riser (0.5 s) into each chapter card; a soft click/whoosh on each table row reveal; no horror stingers, no bass drops, no "dun-dun" on the word China.
- **Voice (Minimax)**: measured, slightly dry, American or neutral English; no shouting, no rising "shock" intonation; pauses of 0.6–0.8 s between ideas. Generate per paragraph so re-takes are cheap.
- **Pacing**: shots 3–6 s during explanation, 1.5–3 s during fast comparison runs, up to 8 s for one hero shot per chapter.

## 7. Packaging rules (final, from `reports/packaging_intelligence.md`)
- **Title**: declarative, one American brand or place, one number, 60–80 characters, number or brand in the first 40 characters. No question marks. Banned: killer, shocked, shocking, insane, terrify, "can't believe", "will change everything", destroy/destroying an empire.
- **Thumbnail**: photoreal single machine filling the frame (split only for showdowns); the American object in frame; 2–4 declarative words in white with one highlight colour; numbers in pairs; no politician faces; flags small or absent; no two consecutive uploads with the same layout. Test & Compare with two variants on every upload for the first 30 days.
- **Description**: first line = the claim with both numbers (it is the hook YouTube shows under the title); 4–6 bullet promises; chapter timestamps; full source list with URLs; one comment prompt; no hashtags spam.
- **Tags/keywords**: the two brand names and model numbers, "vs", "excavator", "Chinese excavator", "SANY America"; the channel's current uploads have zero tags [measured], add 10–15.

## 8. Quality gate before upload (the worker ticks every line)
- [ ] Every number in the script has a source tag and the source is in the description.
- [ ] Title and thumbnail claim appears verbatim in the first 20 seconds.
- [ ] Six chapters with timestamps; each chapter ends on an open question.
- [ ] No banned words in title, thumbnail or first line of description.
- [ ] Thumbnail layout differs from the previous upload's layout (check the rotation log).
- [ ] Machine shown matches machine named, throughout.
- [ ] No politician imagery; no owner-channel video lifted.
- [ ] Length 14–20 minutes; no intro sequence; end screen over the verdict.
- [ ] Minimax voice checked for mispronounced model numbers (read "three-twenty", "S-Y-two-fifteen-C").
- [ ] Test & Compare set with two thumbnails.

## 9. Permission request template (send to manufacturer press offices in week 1)
Subject: Footage use request — Gritty Industry (YouTube documentary channel)
Body: We produce 15–20 minute documentaries on heavy equipment for a North American audience (link). We would like permission to use short excerpts of your published product and factory footage, with on-screen credit, in an upcoming comparison of [models]. Please confirm whether your published material may be used this way or whether a B-roll package is available. [Name, channel link, contact].

## 10. After publishing (feeds the research loop)
Record in `data/research_history.json`: upload date, title, thumbnail variant that won, 7-day impressions, Browse CTR, average view duration, average % viewed, and the retention graph's first big drop timestamp. The research session re-scores the backlog on that data.
