# Worker session — standing instructions from the owner

Any worker session producing Gritty Industry videos must follow these. They were added by the owner and take priority over format habits.

1. **Scripts are always delivered as `.md` files** in `production/VIDEO_xx_.../` (e.g. `SCRIPT_NARRATION_v2.md`) and sent to the owner as a file, not only pasted in chat.
2. **Thumbnails are always delivered as a complete concept in `production/VIDEO_xx_.../THUMBNAIL.md`**, ready to generate in ChatGPT with no further design work by the owner:
   - every text element written out exactly (top text, bottom text, labels, prices), with position, colour (hex), size (% of frame height), font style and outline;
   - the full scene: machines, angle, background, lighting, composition, colours;
   - one complete copy-paste ChatGPT image prompt per variant (main + Test & Compare variant), including the text;
   - a check-the-output list (what must be right on each machine, mobile legibility).
   Never say "add the text yourself" or leave a part of the thumbnail undefined.
   If a number in the thumbnail is still unverified, write the current figure into the prompt and flag it in one line; do not leave a blank.
3. **Every script comes as two files:**
   - `SCRIPT_TTS_vX.md`: plain narration only, for Minimax. No headings, cues, tags or brackets (except an unavoidable `[FILL …]` slot). Every number, year, model code and hard name is spelt out as it should be spoken: years as words ("twenty twenty-six", "two thousand six"), money and units in words, "S-Y two-fifteen-C", "Cat three-twenty", "Q S B", "C four point four", "X C M G", "two-D", "Sany" (not SANY), phonetic spellings for foreign names ("Chahng-shah", "Putz-my-ster").
   - `EDIT_SCRIPT_vX.md`: for the Claude Code editing session, with beat-by-beat on-screen cues, text cards, source tags and sound notes, matched to the TTS file by each beat's opening words.
4. **Thumbnail concepts follow what is winning now (owner, 2026-12-06).** Ideate every concept from the current `production/THUMBNAIL_STYLE_GUIDE.md`, the study of new channels with outlier views. Apply its devices to the video's topic. Give 2–3 variants that test different ideas (Test & Compare takes up to 3). Deliver the **concept only**: full scene, every text element, one ChatGPT prompt per variant, and a checklist. The owner generates the images in ChatGPT. Re-run the outlier sweep and refresh the guide once a month, or when the owner asks.
