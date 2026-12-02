# Gritty Industry — YouTube Content Intelligence Database

A permanent, evidence-linked research database for the YouTube channel **Gritty Industry** (@BizUpscaling, channel ID UCf9nkGJTkRJyl7oEJPi3Mmw). Built 2026-11-29 so that any future AI session (Claude Opus or another model) can produce video recommendations from measured evidence without repeating the investigation.

## How a future Claude Opus session should use this
1. Read `MASTER_RESEARCH_RULES.json` first. It lists the reading order, the hard rules (never invent metrics, cite video_ids, label measured vs judgement, retire the "Killer" template, check freshness) and the step-by-step recipe for generating a video idea.
2. Then read, in order: `data/channel_profile.json` → `reports/channel_diagnosis.md` → `data/content_opportunities.json` → `reports/90_day_strategy.md`. Everything else is supporting evidence.
3. To propose a new video: pick an opportunity or cluster, pull its comparables from `data/video_database.json`, apply a title structure from `data/title_patterns.json` that differs from the last two uploads, design the thumbnail from `data/thumbnail_patterns.json`, and cite the video_ids you used.
4. If `data/research_history.json` shows the last collection is more than 60 days old, say so and run the refresh procedure before relying on competitor numbers.

## What is in here
| Path | Contents |
|---|---|
| `input/analytics/` | Owner's YouTube Studio exports (originals, never modified; SHA-256 in `CHECKSUMS.sha256`) |
| `input/thumbnails/` | All 40 own thumbnails |
| `data/channel_profile.json` | Identity, production constraints, measured performance, audience, content-history judgements, thumbnail audit |
| `data/own_video_analytics.json` | All 40 uploads: Studio metrics + public metadata + taxonomy |
| `data/competitor_database.json` | 78 channels with full listings, measured stats, analyst annotations, study priority A–D |
| `data/video_database.json` / `.csv` | Niche-relevant videos with exact public metrics (first pass 500; full selection of 1,450 in `data/raw/video_selection_full.json`) |
| `data/outlier_video_database.json` | Transparent outlier scores with all underlying measurements |
| `data/video_reverse_engineering.json` | Top outliers with title tags, hooks (description-based), thumbnail files, analyst notes; `inspection_level` states what was examined |
| `data/title_patterns.json` / `data/thumbnail_patterns.json` | 24 title structures and 10 thumbnail patterns with niche medians, own-channel medians, strengths/weaknesses/saturation/adaptation |
| `data/content_opportunities.json` | 32 scored opportunities (100-point rubric), each with comparables, packaging, production notes, risks, sources |
| `data/research_history.json`, `research_logs/source_register.json` | Session history and every source consulted |
| `data/raw/` | Raw evidence: search sweep cache, channel listings, video metadata cache, thumbnails, aggregates |
| `reports/` | Human-readable findings: diagnosis, competitor landscape, outlier analysis, winning patterns, packaging intelligence, competitive gaps, opportunities, production feasibility, 90-day strategy, executive summary |
| `research_logs/` | Environment audit, readiness report, progress log, limitations, web research notes, thumbnail observations |
| `schemas/` + `scripts/validate_json.py` | JSON Schemas and validator (run before every commit) |
| `scripts/` | Collection and analysis pipeline (see below) |

## Pipeline (reproducible)
```
python3 scripts/collect_youtube_data.py channel @bizupscaling      # own listing
python3 scripts/analyze_own_analytics.py && python3 scripts/own_title_taxonomy.py
python3 scripts/aggregate_search.py && python3 scripts/select_competitors.py 60
python3 scripts/collect_channels.py 55 extra_handles.txt
python3 scripts/build_video_database.py select|collect|assemble
python3 scripts/calculate_outliers.py
python3 scripts/mine_title_patterns.py && python3 scripts/build_pattern_dbs.py
python3 scripts/build_competitor_database.py && python3 scripts/build_reverse_engineering.py 90
python3 scripts/build_opportunities.py && python3 scripts/generate_reports.py
python3 scripts/validate_json.py
```
Transcripts cannot be fetched from cloud containers (YouTube blocks caption requests from datacenter IPs); run `scripts/fetch_transcripts.py` on a home computer and commit `data/raw/transcripts/`.

## Evidence conventions
- **[measured]** = Studio export or public YouTube count on the stated date. **[judgement]** = analyst interpretation. **[hypothesis]** = needs more evidence.
- Competitor CTR, retention, revenue and impressions are private and are never stated.
- Scores in `content_opportunities.json` are rubric-constrained judgement, not predictions.

## Status
Stages 1–13 complete for the first pass (2026-11-29). Known limitations in `research_logs/limitations.md`. Open items: owner's transcript batch, footage permissions, Pexels/Pixabay/DVIDS check, second-pass collection of the remaining 950 selected videos.

## Weekly freshness refresh
`python3 -I scripts/weekly_refresh.py collect` then `report` (optionally with a date) re-runs the 73 queries with YouTube's *this week* filters and writes `reports/weekly/<date>_what_moved.md` and `data/weekly/<date>_what_moved.json`. Approximate views only; the analyst read is appended by the research session. First run: 2026-12-02.
