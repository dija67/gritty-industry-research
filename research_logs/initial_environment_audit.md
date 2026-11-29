# Initial Environment Audit — Gritty Industry YouTube Intelligence Project

**Audit date:** 2026-11-29
**Stage:** 1 (Inspect project environment and available inputs)
**Status:** Complete. Awaiting owner approval before Stage 2+.

## 1. Working directory

- Requested working directory: `~/YouTube-Intelligence/Gritty-Industry/`
- **Actual working directory:** `/home/user/gritty-industry-research` (git repository `dija67/gritty-industry-research`, branch `claude/youtube-channel-strategy-m38uxn`).
- Reason: this session runs in an ephemeral cloud container. `~/YouTube-Intelligence/` does not exist here and would not survive the session. The git repository is the only persistent location, so the full Part 15 directory structure is built at the repository root. The structure is identical; only the parent path differs.
- Repository state at start: empty (no commits).

## 2. Supplied input files (inventory)

| File | Type | Size | Rows | Preserved at |
|---|---|---|---|---|
| `Content_2026-07-20_2026-11-27_Gritty_Industry.zip` | YouTube Studio export (Content tab) | 2 KB zip | — | `input/analytics/raw/` (byte-for-byte original) |
| `Table data.csv` | Per-video summary, 40 videos + Total row | 8.1 KB | 41 | `input/analytics/Content_2026-07-20_2026-11-27/` |
| `Chart data.csv` | Daily engaged views, **only the top 5 videos** | 70 KB | 650 | same |
| `Totals.csv` | Daily channel-wide engaged views | 2 KB | 130 | same |

SHA-256 checksums of all originals: `input/analytics/CHECKSUMS.sha256`. Originals are never modified; all processing reads copies.

**Columns available in `Table data.csv`:** Content (video ID), Video title, Video publish time, Duration, Engaged views, Average percentage viewed (%), Unique viewers, Stayed to watch (%), Unique reach, Views (co-viewed), Average views per viewer, New/Returning/Casual/Regular viewers, Ad impressions, Playback-based CPM, CPM, Estimated monetized playbacks, RPM, Views, Watch time (hours), Subscribers, Average view duration, Thumbnail impressions, Thumbnail click-through rate (%).

Several per-video columns (Unique viewers, Stayed to watch, New/Returning viewers) are empty or zero in the export and must be treated as **not supplied**, not as zero.

**Date range:** 2026-07-20 to 2026-11-27. The channel's first upload is 2026-07-23, so this export covers the channel's entire public lifetime.

## 3. Other supplied inputs

| Category | Supplied? | Notes |
|---|---|---|
| Analytics — Content tab | Yes | See above |
| Analytics — Traffic sources | **No** | Needed to separate browse / suggested / search / external |
| Analytics — Audience (geography, age, gender, "other channels your audience watches") | **No** | Needed to explain the RPM gap (0.82 on the 157K video vs 2.12 channel average) |
| Analytics — Revenue tab (revenue by video, by country, monthly) | **No** | Only RPM/CPM per video is present; no absolute revenue column |
| Analytics — Retention curves per video | **No** | Only average view duration / average % viewed |
| Analytics — Impressions by traffic source | **No** | |
| Screenshots | No | Not required; public data collected directly |
| Thumbnail images | No | Collected directly from YouTube (one sample stored, all 40 can be pulled) |
| Competitor list | No | By design: competitors to be discovered independently |
| Previous research | No | |
| Production constraints (tools, hours per video, footage sources, voice) | **No** | Needed for Part 14 feasibility scoring |

## 4. Baseline facts established from supplied data and public channel page (measured, not estimated)

| Metric | Value | Source |
|---|---|---|
| Channel handle / ID | @BizUpscaling / UCf9nkGJTkRJyl7oEJPi3Mmw | public channel page |
| Channel name | Gritty Industry (formerly Biz Upscaling) | public page + owner |
| Subscribers | 1,490 (public) / 1,492 net gained in period (analytics) | both |
| Public videos | 40 | yt-dlp channel listing, matches analytics |
| First / last upload | 2026-07-23 / 2026-11-14 | Table data |
| Upload cadence | 2.46 videos/week average; by month: Jul 5, Aug 10, Sep 12, Oct 12, **Nov 1** | Table data |
| Video length | min 14.0 / median 21.1 / max 25.9 minutes | Table data |
| Total views in period | 374,827 | Table data (Total row) |
| Total impressions / CTR | 2,745,746 / 6.24% | Table data |
| Average view duration / % viewed | 5:37 / 26.4% | Table data |
| Channel RPM / CPM | $2.12 / $7.40 | Table data |
| Median views per video | 927 | Table data |
| Videos ≥10K views / <1K views | 5 / 21 | Table data |
| Engaged views, last 28 days of export | 2,976 | Totals.csv |
| Top video | "China Built a Caterpillar Killer — And It Costs Half as Much" (2jTOpL00puc), 157,100 views, 6.01% CTR, RPM $0.82 | Table data |

These are facts for Stage 2. No diagnosis is drawn here.

## 5. Discrepancies noted

- Owner stated "approximately 10,000 views/month". Totals.csv shows ~3,000 *engaged* views in the final 28 days; the "Views" metric for the last 28 days is not in the export (Totals.csv contains engaged views only). The 10K figure is plausible but unverified. A 28-day Content export would settle it.
- Owner stated "$80/month" revenue. No revenue column exists in the export; only RPM. Cannot verify.
- One video ID appears in the analytics with a leading space (` -uLE03vGx3o`), a CSV quoting artefact. It is the same public video `-uLE03vGx3o`. The collection script must strip whitespace from IDs.

## 6. Missing items that would improve the research (project continues without them)

1. Traffic sources export (Content tab → "How viewers find your videos", and per-video traffic source table).
2. Audience export: geography, age/gender, returning vs new viewers, "Other channels your audience watches", "Other videos your audience watched".
3. Revenue export by month and by country.
4. A 28-day Content export to verify the current baseline.
5. Production constraints: footage sources used, voiceover method, editing tools, hours per video, maximum sustainable uploads per week, budget.
6. Whether the "X Killer" series branding should be kept, evolved, or retired (owner preference, not a data question).
