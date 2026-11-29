# Known Limitations (living document)

Updated 2026-11-29.

1. **Transcripts unavailable from the cloud container.** YouTube blocks caption and watch-page requests from this IP range. See `environment_readiness_report.md` for the three workable options. Until resolved, narrative-structure findings are description- and comment-based and are labelled as such.
2. **No browser playback.** Watch pages hit reCAPTCHA. "Watched the video" is never claimed; inspection means title + thumbnail + description + metadata + comments (+ transcript if supplied).
3. **No YouTube Data API.** Blocked by network policy. Public view counts from listings are rounded above 10K (e.g. "157K"); exact counts come from the per-video metadata route, which is used for every video that enters the database.
4. **Competitor subscriber counts and views are public snapshots** at collection time; private metrics (CTR, retention, revenue) of competitors are unknowable and will never be stated.
5. **Own-channel analytics cover only the Content tab**, 2026-07-20 to 2026-11-27. No traffic-source, geography, audience or revenue tabs supplied. Several per-video columns are empty in the export.
6. **Daily data per video exists only for the top 5 videos** (`Chart data.csv`). Decay curves for the other 35 videos cannot be reconstructed.
7. **Channel age is ~4 months.** "Historical median" and "recent median" for Gritty Industry are nearly the same population; outlier maths on the own channel uses the full set.
8. **Footage licensing** cannot be verified from this environment beyond what source pages state. Every footage lead will carry an access status of `unverified` unless a licence page was read.
