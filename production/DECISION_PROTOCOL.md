# Decision protocol — who decides what (agreed 2026-12-02)

The owner has asked the research session to make the content decisions: topics, order, titles, thumbnails, descriptions, structure, and when to change packaging. The owner executes through the worker and script chats and reports numbers back. This file records how that works so every session follows it.

## What the research session decides, without asking
- Which backlog idea is produced next, and in what order (recorded in the brief's §0 with the reason).
- Final title, alternates, thumbnail spec, description, chapters, tags, structure, length (in `production/VIDEO_NN_*/BRIEF.md`).
- When a published video's title or thumbnail should be changed, and to what (stated with the threshold that triggered it).
- Which measured number means what, and whether a result is a sample or a signal.
- Score changes to the backlog, each with the evidence that caused it.

## What the owner still does, every time
- Verifies any figure marked MUST VERIFY in a brief before it goes in a title or thumbnail.
- Uploads from a desktop browser, enters chapters and tags, sets Test & Compare with the two thumbnail variants.
- Sends back: 48-hour retention graph and per-source CTR; 7-day impressions, CTR, AVD, subscribers; which thumbnail won.
- Says yes or no to anything in the next list.

## What the research session never does without an explicit yes
- Spend money, buy services, or incur API charges.
- Touch the YouTube channel or account settings.
- Delete or overwrite collected evidence.
- Start a collection larger than the weekly refresh.
- Create pull requests or scheduled tasks beyond the weekly refresh.

## Honesty rules the owner should hold the research session to
1. Every claim carries [measured], [judgement] or [hypothesis]. A number without a source is a mistake; report it.
2. A result from fewer than 100 views or 1,000 impressions is called a sample, never a conclusion.
3. "Verified" means the research session read the source. "Secondary" means one site repeating another. "Must verify" means the owner checks before use.
4. When the research session changes its mind, it says what changed it.
5. No guarantee of views is ever given. What is guaranteed: decisions tied to evidence, mistakes reported the moment they are found, and the reasoning written down where the owner can check it.

## Cadence
- Weekly niche refresh: scheduled task, Mondays 03:41 UTC, writes `reports/weekly/<date>_what_moved.md` and pushes.
- Per upload: brief before production; 48-hour and 7-day reviews after.
- Day 30, 60, 90: re-score the backlog on real channel data (`reports/90_day_strategy.md`).
