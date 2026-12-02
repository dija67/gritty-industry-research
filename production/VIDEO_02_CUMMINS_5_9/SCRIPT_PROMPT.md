# VIDEO 02 — Script prompt for the Claude Project

## Set-up (2 minutes)
1. Open the **Gritty Industry scripts** Project. Model: **Opus**, extended thinking **on**.
2. Project knowledge: **delete Video 1's `BRIEF.md`**. Upload **`BRIEF_v2.md`** from `production/VIDEO_02_CUMMINS_5_9/` (the corrected brief, **not** `BRIEF.md`). Keep `SCRIPT_STYLE_GUIDE.md` and `PRODUCTION_PLAYBOOK.md`.
3. Start a **new chat** in the Project and paste message 1.

## Message 1 (paste)
```
You are writing the script for Gritty Industry Video 02: "The Cummins 5.9 Built America's Pickups. China Has Built 4.2 Million Cummins Engines."

Use BRIEF_v2.md as the only source of facts, the outline and the source tags. Follow SCRIPT_STYLE_GUIDE.md exactly. Where BRIEF_v2.md §4 (retention engineering) is stricter than the style guide, BRIEF_v2.md wins. Use PRODUCTION_PLAYBOOK.md §4 for the format.

Hard requirements:
1. Output a two-column Markdown table per chapter: | Narration | On screen |. Seven sections with the timestamps in BRIEF_v2.md §5: cold open, then six chapters. Keep the On-screen column: the editor needs it.
2. 2,500–2,700 words of narration. Pace 150–160 words per minute. Give the word count per chapter and the total at the end.
3. Sentences under 20 words. One number per sentence. Say "Cummins" at least once a minute of narration.
4. Cold open (0:00–0:30): follow the BRIEF_v2.md §5 cold-open text and §4 rules 1–2. "4.2 million" must be spoken before the end of the first ~5 seconds of narration. End the cold open on: the plant is not a knock-off.
5. Never say or imply that the Xiangyang plant has built "the most" Cummins engines, or that the most-built Cummins is Chinese. It is false: Cummins' Rocky Mount plant in North Carolina passed 5 million engines in 2023 [S6]. Use that fact in chapter 5 as the "both true at once" beat.
6. Never call Dongfeng Cummins engines "copies", "clones" or "knock-offs". Say "licensed", "joint venture", "Cummins' own partner". Say "Dongfeng Cummins" in narration, never "DCEC".
7. The US long-block listings: never say a new 12-valve costs $3,000, and never say any listed engine is Dongfeng Cummins-built. Say "listings" and "the seller says". Generic or rebuilt blocks that name no maker: about $4,500 to $8,000. One seller says "OEM DCEC": about $12,000 [S9]. This is the setup for chapter 4's three tiers (Dongfeng Cummins / genuine export outside the US network / no-name block).
8. Do not use "dealers stopped taking orders". It is not in the source.
9. Chapter 3 (Texas engine) is a two-minute mini-documentary per BRIEF_v2.md §4 rule 8: who found it, what was odd about it, what the CM2880 control module means. Credit Diesel Army on screen.
10. The 7 billion yuan is Cummins' investment in China since 2022, not Dongfeng Cummins'. The "over 20 percent" is the Wuhan R&D centre's 2025 workload. Wuhan is the R&D centre; Xiangyang is the engine plant.
11. Every number carries its [S#] tag in the On-screen column. If you need a fact that is not in BRIEF_v2.md, write [NEEDS SOURCE: what] and keep going. Never invent it. List them all at the end under "Facts needed from research".
12. Each chapter ends on the open question in the outline (or a sharper one that the next chapter answers).
13. One soft subscribe line, right after the first proof, around 3:00. Nowhere else before the verdict.
14. Banned words: style guide rule 13. "Here is the part the brochure leaves out" may be used once. Do not reuse Video 1's lines ("same job", "side by side, line by line").
15. Verdict: the three viewers in the outline (Ram owner, swap builder, fleet buyer). One sentence of honest uncertainty. One binary comment question (the one in BRIEF_v2.md's description). One sentence to the next video. Closing line: "Four point two million Cummins engines were built in China, and that was Cummins' decision."
16. Read-aloud forms in the Narration column: "six-B-T", "twelve-valve", "five-point-nine", "Shyang-yang" for Xiangyang. Numbers rounded in speech, exact in the On-screen column.

Before writing, show me an 8-line beat outline (one line per section with its closing question, plus a line naming the 10 reveals from §4 rule 4 and the minute each lands). Wait for my OK.
```

## Message 2 (after you approve the outline and it writes the script)
```
Now audit your script against SCRIPT_STYLE_GUIDE.md rules 1–14, BRIEF_v2.md §4 rules 1–8 and the "Do not use" list in BRIEF_v2.md §3. Output a table: rule | pass/fail | failing line | fix. Then output the corrected full script, both columns.
```

## Message 3 (when the corrected script is out)
```
Save the full corrected script, both columns, as a single Markdown file named VIDEO_02_SCRIPT_v1.md that I can download.
```

## Then bring it here
Upload the `.md` file to this chat or put it in `production/VIDEO_02_CUMMINS_5_9/`. **Keep both columns** (narration + on screen). From it I'll make:
- `SCRIPT_TTS_v1.md`: plain narration with every number and name spelt for Minimax;
- `EDIT_SCRIPT_v1.md`: the beat-by-beat cue sheet for Claude Code;
- the final `DESCRIPTION.md` with chapter times and tags.
