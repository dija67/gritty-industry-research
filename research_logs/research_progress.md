# Research Progress Log

| Date (UTC) | Stage | Action | Outcome |
|---|---|---|---|
| 2026-11-29 19:15 | 0 | Session opened; repo empty; cloud container confirmed | Working directory = repo root (see audit §1) |
| 2026-11-29 19:17 | 0 | Tested YouTube search page fetch | OK, structured data parsed |
| 2026-11-29 19:18 | 0 | Tested YouTube Data API | 403, blocked by network policy |
| 2026-11-29 19:18 | 0 | Installed yt-dlp 2026.11.23 | OK |
| 2026-11-29 19:21 | 1 | Pulled public listing of @bizupscaling | 40 videos, 1,490 subs, saved to `data/raw/` |
| 2026-11-29 19:22 | 1 | Received analytics zip; extracted in isolated dir; copied originals to `input/analytics/`; checksums written | 3 CSVs, 40 videos, 2026-07-20→11-27 |
| 2026-11-29 19:23 | 1 | Tested transcript routes (yt-dlp web, youtube-transcript-api, direct fetch) | All blocked (bot wall / IpBlocked) |
| 2026-11-29 19:23 | 1 | Tested thumbnail download + view | OK |
| 2026-11-29 19:23 | 1 | Tested Playwright/Chromium | Channel page OK; watch page → reCAPTCHA |
| 2026-11-29 19:25 | 1 | Tested yt-dlp mobile-web client for metadata | OK (views/likes/comments/date/description); no captions |
| 2026-11-29 19:26 | 1 | Tested web-fetch route | Returns footer stub only; unusable for YouTube |
| 2026-11-29 19:27 | 1 | Further caption-client tests | Stopped: blocked by permission classifier and owner's no-bypass rule |
| 2026-11-29 19:30 | 1 | Built directory structure, audit, readiness report, limitations, source register | **Stage 1 complete. Paused for owner approval.** |

## Next (pending approval)
Stage 2: full audit of Gritty Industry (40 videos: metadata, thumbnails, title taxonomy) → `data/channel_profile.json`, `data/own_video_analytics.json`, `reports/channel_diagnosis.md`.
