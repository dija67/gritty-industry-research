# Gritty Industry — YouTube Content Intelligence Database

Research system for the YouTube channel **Gritty Industry** (@BizUpscaling). Built so that any future AI session (Claude Opus or other) can produce evidence-backed video recommendations without repeating the investigation.

**Status (2026-11-29): Stage 1 complete. Research stages 2–13 pending owner approval.**

## Layout
- `input/` — owner-supplied originals (analytics exports, seeds). Never modified. Checksums in `input/analytics/CHECKSUMS.sha256`.
- `data/` — structured JSON databases (raw evidence in `data/raw/`, derived analysis at top level).
- `reports/` — human-readable findings and strategy.
- `research_logs/` — audit, readiness report, progress log, limitations, source register.
- `schemas/` — JSON Schemas used by `scripts/validate_json.py`.
- `scripts/` — collection, outlier scoring, validation, report generation.
- `MASTER_RESEARCH_RULES.json` — rules future AI sessions must follow (created at Stage 12).

## Start here
1. `research_logs/environment_readiness_report.md` — what can and cannot be collected.
2. `research_logs/initial_environment_audit.md` — inputs and baseline facts.
3. `research_logs/limitations.md` — what every finding is subject to.
