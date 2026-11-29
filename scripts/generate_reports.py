#!/usr/bin/env python3
"""Render data-driven report sections from the JSON databases:
  reports/content_opportunities.md  <- data/content_opportunities.json
  reports/outlier_analysis.md       <- data/outlier_video_database.json (+ method text)
Hand-written analysis lives in the other reports; these two are regenerated whenever the data changes."""
import json, os, datetime, statistics
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def fmt(n): return f"{n:,}" if isinstance(n,(int,float)) and n is not None else "n/a"
# --- opportunities
d=json.load(open(os.path.join(ROOT,'data','content_opportunities.json')))
L=[f"# Content Opportunities — Gritty Industry\n\n**Generated:** {d['generated_at']} from `data/content_opportunities.json` ({d['count']} opportunities). Scores follow the 100-point rubric in that file; they are analyst judgement constrained by evidence, not view predictions. Tiers: {d['tier_counts']}.\n",
   "## Ranked backlog\n\n| Rank | ID | Score | Tier | Cluster | Main title | Best comparable (views) | Difficulty |\n|---|---|---|---|---|---|---|---|"]
for i,o in enumerate(d['opportunities'],1):
    comps=[c for c in o['evidence']['comparable_videos'] if c['views']]
    best=max(comps,key=lambda c:c['views']) if comps else None
    L.append(f"| {i} | {o['opportunity_id']} | {o['scoring']['total']} | {o['scoring']['tier']} | {o['cluster']} | {o['packaging']['title_main']} | {(best['channel'] or '')[:22]+' — '+fmt(best['views']) if best else 'n/a'} | {o['production']['difficulty']} |")
L.append("\n## Opportunity details\n")
for o in d['opportunities']:
    L.append(f"### {o['opportunity_id']} — {o['topic']}\n**Score {o['scoring']['total']} ({o['scoring']['tier']}, confidence {o['scoring']['confidence']})** · cluster: {o['cluster']} · difficulty {o['production']['difficulty']} · competition {o['production']['competition_level']}\n")
    L.append(f"**Why:** {o['why_interesting']}\n\n**Demand evidence:** {o['evidence']['audience_demand']}\n")
    L.append("**Comparable videos:**\n")
    for c in o['evidence']['comparable_videos']:
        L.append(f"- [{(c['title'] or c['video_id'])[:90]}]({c['url']}) — {c['channel'] or '?'} — {fmt(c['views'])} views ({c['evidence_quality']})")
    if o['evidence'].get('own_channel_evidence'): L.append(f"\n**Own-channel evidence:** {o['evidence']['own_channel_evidence']}")
    if o['evidence'].get('news_hooks'): L.append("\n**News hooks:** "+"; ".join(o['evidence']['news_hooks']))
    p=o['packaging']
    L.append(f"\n**Title:** {p['title_main']}\n- Alt 1: {p['title_alternatives'][0]}\n- Alt 2: {p['title_alternatives'][1]}\n\n**Thumbnail:** {p['thumbnail_direction']}\n\n**Hook:** {p['opening_hook']}\n\n**Story:** {p['storytelling_approach']}\n")
    pr=o['production']
    L.append(f"**Footage:** {pr['footage_availability']}\n\n**Risks:** "+"; ".join(pr['risks'])+f"\n\n**Score rationale:** {o['scoring']['rationale']}\n\n**Sources:** "+" · ".join(o['research']['source_urls'])+"\n\n---\n")
open(os.path.join(ROOT,'reports','content_opportunities.md'),'w').write("\n".join(L)); print('reports/content_opportunities.md')
# --- outliers
p=os.path.join(ROOT,'data','outlier_video_database.json')
if os.path.exists(p):
    od=json.load(open(p)); vs=od['videos']
    EX=('blaze','paw patrol','nursery','kids','toddler','prom','mayonnaise','fries','nugget','papaya','biryani','noodle','art supplies','padlock','dyatlov','hitman','film')
    rel=[v for v in vs if not any(x in v['title'].lower() for x in EX)]
    out=[v for v in rel if v['is_outlier']]
    L=[f"# Outlier Analysis\n\n**Generated:** {od['generated_at']} from `data/outlier_video_database.json` ({od['count']} scored videos; {len(rel)} niche-relevant after excluding false positives; {len(out)} flagged outliers). Method and score components are stored with every record.\n",
       "## Method (verbatim from the scoring script)\n```\n"+od['method'].strip()+"\n```\n",
       f"## View tiers (all scored videos)\n\n| Tier | Count |\n|---|---|\n"+"\n".join(f"| {k} | {v} |" for k,v in od['tier_counts'].items())+"\n",
       "## Top 60 niche-relevant videos by outlier score\n\n| # | Score | Views | ×channel median | ×subs | Age (d) | Len | Channel | Title |\n|---|---|---|---|---|---|---|---|---|"]
    for i,v in enumerate(rel[:60],1):
        m=v['measurements']; L.append(f"| {i} | {v['outlier_score']} | {fmt(m['views'])} | {m['views_to_channel_median'] or 'n/a'} | {m['views_to_subs'] or 'n/a'} | {m['age_days']} | {round((v['duration_s'] or 0)/60)}m | {v['channel_name'][:20]} | [{v['title'][:70]}]({v['url']}) |")
    # small-channel outliers
    small=[v for v in rel if v['measurements']['subs'] and 1000<=v['measurements']['subs']<=50000 and (v['measurements']['views_to_subs'] or 0)>=3 and (v['measurements']['age_days'] or 9999)<=365]
    small.sort(key=lambda v:-(v['measurements']['views_to_subs'] or 0))
    L.append("\n## Small-channel outliers (1K–50K subs, views ≥ 3× subs, uploaded ≤ 365 days)\n\n| Views | ×subs | Subs | Age (d) | Channel | Title |\n|---|---|---|---|---|---|")
    for v in small[:40]:
        m=v['measurements']; L.append(f"| {fmt(m['views'])} | {m['views_to_subs']} | {fmt(m['subs'])} | {m['age_days']} | {v['channel_name'][:20]} | [{v['title'][:70]}]({v['url']}) |")
    # recent strong early performance
    rec=[v for v in rel if (v['measurements']['age_days'] or 9999)<=45 and (v['measurements']['views_per_day'] or 0)>=2000]
    rec.sort(key=lambda v:-(v['measurements']['views_per_day'] or 0))
    L.append("\n## Recently published with strong early velocity (≤ 45 days, ≥ 2,000 views/day)\n\n| Views/day | Views | Age (d) | Channel | Title |\n|---|---|---|---|---|")
    for v in rec[:25]:
        m=v['measurements']; L.append(f"| {fmt(m['views_per_day'])} | {fmt(m['views'])} | {m['age_days']} | {v['channel_name'][:20]} | [{v['title'][:70]}]({v['url']}) |")
    # repeat-outlier channels
    ch={}
    for v in rel:
        c=ch.setdefault(v['channel_name'],{'n':0,'out':0,'rate':v['measurements']['channel_outlier_rate'],'subs':v['measurements']['subs']}); c['n']+=1; c['out']+=1 if v['is_outlier'] else 0
    L.append("\n## Channels by repeatability (share of all listed videos ≥ 3× the channel's median)\n\n| Channel | Subs | Outlier rate (listing) | DB videos | DB outliers |\n|---|---|---|---|---|")
    for name,c in sorted(ch.items(),key=lambda kv:-(kv[1]['rate'] or 0))[:30]:
        if c['rate'] is None: continue
        L.append(f"| {name[:24]} | {fmt(c['subs'])} | {c['rate']} | {c['n']} | {c['out']} |")
    L.append("\n## Reading the table\n- `×channel median` is the strongest single signal: it asks whether the *channel's own audience* over-responded to this video.\n- `×subs` is only reported for channels with ≥ 1,000 subscribers; a huge ratio on a 100-sub channel is noise.\n- Age-adjusted velocity (views/day) favours recent uploads; cross-check with `×channel median` before treating velocity as an outlier.\n- Compilations, fails and children's content were excluded from this table but remain in the JSON with their scores.\n")
    open(os.path.join(ROOT,'reports','outlier_analysis.md'),'w').write("\n".join(L)); print('reports/outlier_analysis.md')
else: print('outlier DB not yet built; skipped outlier_analysis.md')
