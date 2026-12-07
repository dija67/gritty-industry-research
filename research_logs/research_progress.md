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
| 2026-11-29 19:45 | 1b | Received 6 further Studio exports (audience, new/returning, traffic, geography, age, gender); preserved with checksums | Stage 1b complete |
| 2026-11-29 19:50 | 2 | Collected public metadata + thumbnails for all 40 own videos (`data/raw/cache/video`, `input/thumbnails/`) | OK |
| 2026-11-29 20:00 | 2-3 | Title taxonomy, group stats, decay curves, thumbnail inspection (contact sheets) | `data/own_video_analytics.json`, `data/channel_profile.json` |
| 2026-11-29 20:10 | 2-3 | Wrote `reports/channel_diagnosis.md` | Stage 2-3 complete (narration analysis pending transcripts) |
| 2026-11-29 20:10 | 4 | Search sweep running: 75 queries × 3 filters (none / this year / long+this year) | in progress |
| 2026-11-29 20:35 | 12 | Wrote schemas/, scripts/validate_json.py (passes), MASTER_RESEARCH_RULES.json draft, scripts/fetch_transcripts.py (for a home machine) | OK |
| 2026-11-29 20:05 | 4 | Search sweep complete: 218 pages, 2,098 videos, 1,279 channels → `data/raw/search_aggregate.json`, `competitor_candidates.json` | OK |
| 2026-11-29 20:15 | 8 | Regex title-pattern mining over sweep (`scripts/mine_title_patterns.py` → `data/raw/title_pattern_stats.json`); 60 recent top thumbnails inspected (`research_logs/thumbnail_observations.md`) | OK |
| 2026-11-29 20:20 | 5 | Channel listing collection restarted with 300-video cap (news channel with thousands of videos stalled it) | in progress |
| 2026-11-29 21:10 | 5 | Channel listings complete: 79 channels (300-video cap); 1,450 videos selected, reprioritised, first pass of 500 collecting | in progress |
| 2026-11-29 21:30 | 4 | `data/competitor_database.json` (78 channels, 77 annotated) + `reports/competitor_landscape.md` | OK |
| 2026-11-29 21:50 | 9-11 | `reports/competitive_gaps.md`, `reports/production_feasibility.md`, `data/title_patterns.json`, `data/thumbnail_patterns.json`, `reports/packaging_intelligence.md` | OK |
| 2026-11-29 22:10 | 10-11 | `data/content_opportunities.json` (32 scored; recalibrated to 6/18/8 tiers), `reports/content_opportunities.md` (generated), `reports/90_day_strategy.md`, README | OK |
| 2026-11-29 22:15 | 6-7 | Waiting on first-pass video metadata (500) → outliers, reverse-engineering, winning patterns, executive summary | pending |
| 2026-11-29 23:00 | 5-6 | First-pass metadata complete (500/500, 0 errors) → `data/video_database.json/.csv`, `data/outlier_video_database.json`, `reports/outlier_analysis.md` (generated) | OK |
| 2026-11-29 23:20 | 7-8 | 90 videos reverse-engineered (57 in depth, thumbnails inspected) → `data/video_reverse_engineering.json`, `reports/winning_video_patterns.md`; pattern DBs rebuilt with exact-view section | OK |
| 2026-11-29 23:30 | 12-13 | `reports/executive_summary.md`, README, limitations, research history; validation run | **Stages 1-13 first pass complete** |
| 2026-11-30 04:20 | 5 | Owner approved second pass; collection of remaining 950 queued videos started (`YT_PACE=3`) | in progress |
| 2026-11-30 06:30 | 5-11 | Second pass complete: 1,450/1,450 exact (0 errors). Rebuilt outliers (827 flagged), pattern DBs, reverse-engineering skeleton (120), opportunities (totals unchanged: 6/18/8), reports; validation passed; pushed | **Second pass complete** |
| 2026-11-30 06:40 | 6 | Review of second-pass additions: all 32 opportunities' comparables upgraded to `measured_exact`; noise detected (kids-cartoon, broadcast catalogues, non-English, off-niche channels) | flagged for owner decision |
| 2026-11-30 07:10 | 5-11 | Owner approved exclusion of out-of-niche channels: `data/raw/excluded_channels.json` (33 channels, 182 videos) applied at assemble time; Spanish-language finds parked in `data/raw/spanish_channel_leads.json`; competitor DB 78 → 67, video DB 1,450 → 1,268; outliers, patterns, reverse-engineering, opportunities (unchanged 6/18/8) and reports rebuilt; validation passed | OK |
| 2026-12-02 21:50 | 14 | First weekly freshness sweep (73 queries × this-week filters, 1,330 videos) → `reports/weekly/2026-12-02_what_moved.md`; scheduled task "Weekly niche refresh" created (Mondays 03:41 UTC, fresh session, pushes to this branch) | OK |
| 2026-12-02 21:55 | — | Owner handed content decisions to the research session; protocol written in `production/DECISION_PROTOCOL.md` | OK |

- 2026-12-07: Weekly niche refresh run manually (scheduled task failed to start without the repo). 1,330 distinct videos, 828 long-form, 70 new channels ≥50K. Price-gap demand live (video 4 confirmed); I-bought wins on camera only; teardown structure noted. Backlog unchanged. Report: reports/weekly/2026-12-07_what_moved.md
