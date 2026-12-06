# VIDEO 03 — Script prompt for the Claude Project

## Set-up (2 minutes)
1. Open the **Gritty Industry scripts** Project. Model: **Opus**, extended thinking **on**.
2. Project knowledge:
   - **Delete Video 2's `BRIEF_v2.md`.**
   - Upload **`BRIEF_v2.md` from `production/VIDEO_03_BAUMA_CHINA_2026/`**. Use this corrected brief, not `BRIEF.md`.
   - Keep `SCRIPT_STYLE_GUIDE.md` and `PRODUCTION_PLAYBOOK.md`.
3. Start a **new chat** in the Project and paste message 1.

**Deadline:** the video should be live by **11 December**. Aim to have the script back here by 8 December.

## Message 1 (paste)
```
You are writing the script for Gritty Industry Video 03: "7 Chinese Machines Just Shown in Shanghai Are Coming for Caterpillar's Customers".

Use BRIEF_v2.md as the only source of facts, the outline and the source tags. Follow SCRIPT_STYLE_GUIDE.md exactly. Where BRIEF_v2.md §4 (retention engineering) is stricter than the style guide, BRIEF_v2.md wins. Use PRODUCTION_PLAYBOOK.md §4 for the format.

Hard requirements:
1. Output a two-column Markdown table per section: | Narration | On screen |. Seven sections with the timestamps in BRIEF_v2.md §5: cold open, then six chapters. Keep the On-screen column: the editor needs it.
2. 2,500–2,700 words of narration. Pace 150–160 words per minute. Give the word count per section and the total at the end.
3. Sentences under 20 words. One number per sentence. Name Caterpillar or a Cat machine at least once every five minutes (BRIEF_v2.md §4 rule 8).
4. Cold open: the first line is exactly "This is a hundred-tonne-class mining truck. It has no cab, because it has no driver." Then the three show numbers, then the sorting promise in §4 rule 2.
5. The countdown runs #7 to #1, in the order of the table in BRIEF_v2.md §3. Every one of the seven gets the same four beats, in the same order, in 80–100 seconds: what it is (one spec card), what it goes up against (the Cat or Komatsu machine in the table), the verdict (say the stamp word for word), one surprise fact. The On-screen column shows the verdict stamp each time.
6. #3 (the SANY SKT165Ei) pays off the cold open ("Remember the truck with no cab?"), then turns to Arizona: Caterpillar already runs a driverless fleet of 33 Cat 793s at Freeport's Bagdad mine. The point: driverless trucks are already in America and they are Caterpillar's; the Chinese one has no cab at all, and it goes after Cat's mining customers abroad first.
7. Say "Asia's biggest construction machinery show". Never "China's biggest" or "world's biggest".
8. Never give a payload, battery size, machine weight or price that is not in BRIEF_v2.md §3. Write "tonne-class" where the brief does. Never say LiuGong's 9400F is its "first". Never name an XCMG electric loader. Never say the 100 cabless trucks are SANY's (they are XCMG's). Never use the "17,000 units" figure.
9. Wirtgen and John Deere get one sentence in chapter 1 only. They are not one of the seven.
10. The three theatre items: under 50 seconds each, with respect. The "why not in America" part is judgement: say it as judgement ("our read is..."). Never say the machines are illegal in the US.
11. Tariff chapter: open with the re-hook line in §4 rule 7. The total is "at least twenty-five percent, and roughly fifty percent once the steel tariff is counted, as of December 2026". Give no tariff number for dump trucks. Say the extra tariff is "proposed", never "coming". Troy Tate's line may be quoted. The LiuGong line is a paraphrase: never put it in quotation marks.
12. Every number carries its [S#] tag in the On-screen column. If you need a fact that is not in BRIEF_v2.md, write [NEEDS SOURCE: what] and keep going. Never invent it. List them all at the end under "Facts needed from research".
13. Each chapter ends on an open question that the next chapter answers.
14. One soft subscribe line, after #4 (around 8:00). Nowhere else before the verdict.
15. Banned words: style guide rule 13, plus "insane", "crazy", "mind-blowing", "game-changer", "copied", "clone", "knock-off". "Here is the part the brochure leaves out" may be used once. Do not reuse lines from Videos 1 and 2 ("same job", "side by side, line by line", "and that was Cummins' decision").
16. Verdict: the three buyers in §5 (a US contractor, a US mine, a fleet buyer abroad). One sentence of honest uncertainty. The comment question in §6. One sentence to the next video. Closing line: "The show was about machines with no drivers. The ones that reach you first still come with a dealer, and a tariff."
17. Write the Narration column for reading aloud. Say "Sany", "X-C-M-G", "Lyoo-gong" for LiuGong, "L-G-M-G", "Zoom-lion", "Shang-hai". Round numbers in speech; put the exact figures in the On-screen column.

Before writing, show me a 9-line beat outline: one line per section with its closing question, one line listing the seven with their stamps, and one line naming where Caterpillar appears and at what minute. Wait for my OK.
```

## Message 2 (after you approve the outline and it writes the script)
```
Now audit your script against SCRIPT_STYLE_GUIDE.md rules 1–14, BRIEF_v2.md §4 rules 1–9, the "Do not use" list in BRIEF_v2.md §3, and hard requirements 5–11 above. Output a table: rule | pass/fail | failing line | fix. Then output the corrected full script, both columns.
```

## Message 3 (when the corrected script is out)
```
Save the full corrected script, both columns, as a single Markdown file named VIDEO_03_SCRIPT_v1.md that I can download.
```

## Then bring it here
Upload the `.md` file to this chat. **Keep both columns.** From it I'll make:
- `SCRIPT_TTS_v1.md`: plain narration, with every number and name spelt out for Minimax;
- `EDIT_SCRIPT_v1.md`: the beat-by-beat cue sheet for Claude Code;
- `DESCRIPTION.md`: the final description, with chapter times from the word count.
