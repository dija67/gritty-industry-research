#!/usr/bin/env python3
"""Tag titles with transparent regex-defined patterns and compute counts / view stats per pattern.
Input: data/raw/search_aggregate.json (approximate public views) and, if present, data/video_database.json (exact).
Output: printed table + data/raw/title_pattern_stats.json. Patterns are documented in PATTERNS (name, regex, mechanism)."""
import json, os, re, statistics, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATTERNS=[
 ('i_bought_from_china', r"\bI (bought|ordered|imported|got)\b.*\b(china|chinese)\b|\bfrom china\b.*\b(arrived|this arrived)\b", 'first-person purchase reveal; outcome withheld'),
 ('china_built_impossible', r"\bchina (built|is building|just built)\b.*\b(impossible|nobody|no one|can't believe|said was)\b", 'achievement framed as defying belief'),
 ('china_built_x', r"^china (built|just built|has built|is building)\b", 'China as builder; object is the curiosity'),
 ('how_china_built', r"^how china (built|builds|is building|makes|became)", 'process/explanation promise'),
 ('why_china', r"^why china\b|^why (chinese|is china)\b", 'causal explanation promise'),
 ('inside_factory', r"\binside\b.*\b(factory|factories|plant|megafactory|mega factory|facility)\b", 'access to hidden place'),
 ('x_killer_rival', r"\bkiller\b|\brival\b|\bputs .* out of business\b|\bout of business\b", 'direct threat to named incumbent'),
 ('named_us_brand', r"\b(caterpillar|\bcat\b|john deere|deere|cummins|peterbilt|kenworth|mack|freightliner|bobcat|ford|tesla|boeing|gm\b|chevy|harley)\b", 'incumbent brand recognition'),
 ('china_shocks_america', r"\b(shock|shocks|shocked|stunned|terrify|terrified|scared|panic|cooked|doesn't know what's coming|america is)\b", 'emotional nationalism trigger'),
 ('america_cant_cant_believe', r"\b(america|americans|the west|us engineers)\b.*\b(can't|cannot|couldn't|refuse|won't|don't)\b", 'West-vs-China comparison with implied failure'),
 ('worlds_biggest', r"\b(world's|worlds|world’s) (biggest|largest|most powerful|deepest|longest|tallest|first)\b|\bbiggest .* (in the world|ever built|of mankind)\b", 'superlative scale'),
 ('number_scale', r"\b\d[\d,\.]*\s*(ton|tons|tonne|hp|horsepower|billion|million|meters|metres|km|miles|feet|ft)\b", 'concrete number'),
 ('dollar_price', r"\$\s?\d[\d,\.]*\s*(k|m|billion|million)?\b", 'price anchor'),
 ('cheaper_half_price', r"\b(cheaper|half (as much|the price)|costs? (half|less)|\d+% (less|cheaper))\b", 'price-gap curiosity'),
 ('listicle_top_n', r"^(top\s?\d+|\d+ (most|biggest|largest|insane|incredible|amazing|chinese|machines))\b|\b\d+ (most|biggest|largest|machines|factories)\b", 'countdown format'),
 ('satisfying_process', r"\b(satisfying|amazing process|manufacturing process|mass production|production process|how it's made|how its made)\b", 'ambient process watching'),
 ('fails_idiots', r"\b(fails?|idiots?|dangerous|crash|crashes)\b", 'disaster/schadenfreude'),
 ('secret_truth_real_reason', r"\b(secret|truth|real reason|dark side|what they don't|nobody talks|hidden)\b", 'revelation promise'),
 ('already_here_landed', r"\b(already (here|in america|arrived)|just (landed|arrived|showed up)|is coming|coming to)\b", 'imminence'),
 ('question_title', r"\?\s*$", 'open question'),
 ('this_machine_that', r"^(this|the) (machine|factory|tractor|truck|excavator|crane)\b.*\b(that|can|will|could)\b", 'object-led mystery'),
 ('could_replace_end_of', r"\b(could replace|will replace|replacing|end of|is done|is over|obsolete|useless)\b", 'obsolescence threat'),
 ('year_later_review', r"\b(\d+ (years?|months?|hours?) later|long[- ]term|review|worth (it|buying|the gamble))\b", 'verdict after use'),
 ('bauma_show', r"\bbauma|conexpo|expo\b", 'trade show'),
]
def tag(t):
    t=t or ''; return [n for n,rx,_ in PATTERNS if re.search(rx,t,re.I)]
def run(videos,label,recent_only=False):
    rows=[]
    for v in videos:
        if recent_only and (v.get('age_days') is None or v['age_days']>365): continue
        if (v.get('duration_s') or 0)<240: continue
        rows.append(v)
    print(f"\n== {label}: {len(rows)} long-form videos ==")
    print(f"{'pattern':30}{'n':>5}{'median':>10}{'p75':>10}{'>=100K':>8}{'>=1M':>6}  mechanism")
    stats={}
    allv=[r['views'] for r in rows if r['views']]
    base=statistics.median(allv) if allv else 0
    print(f"{'(all)':30}{len(rows):>5}{base:>10,.0f}{statistics.quantiles(allv,n=4)[2] if len(allv)>3 else 0:>10,.0f}{sum(1 for x in allv if x>=1e5):>8}{sum(1 for x in allv if x>=1e6):>6}")
    for n,rx,mech in PATTERNS:
        vs=[r['views'] for r in rows if r['views'] and n in r['tags']]
        if len(vs)<3: continue
        q=statistics.quantiles(vs,n=4)[2] if len(vs)>3 else max(vs)
        stats[n]={'n':len(vs),'median_views':statistics.median(vs),'p75_views':q,'ge_100k':sum(1 for x in vs if x>=1e5),'ge_1m':sum(1 for x in vs if x>=1e6),'mechanism':mech,'regex':rx,
                  'examples':[ (r['title'],r['views'],r.get('channel')) for r in sorted([r for r in rows if r['views'] and n in r['tags']],key=lambda r:-r['views'])[:5]]}
        print(f"{n:30}{len(vs):>5}{statistics.median(vs):>10,.0f}{q:>10,.0f}{stats[n]['ge_100k']:>8}{stats[n]['ge_1m']:>6}  {mech}")
    return stats
if __name__=='__main__':
    agg=json.load(open(os.path.join(ROOT,'data','raw','search_aggregate.json')))
    vids=[{'title':v['title'],'views':v.get('view_count_approx'),'age_days':v.get('age_days'),'duration_s':v.get('duration_s'),'channel':v.get('channel_name'),'tags':tag(v['title'])} for v in agg['videos'].values()]
    out={'search_recent_1y':run(vids,'search sweep, uploaded <=365d (approx views)',True),'search_all':run(vids,'search sweep, all ages (approx views)')}
    p=os.path.join(ROOT,'data','video_database.json')
    if os.path.exists(p):
        db=json.load(open(p))
        dv=[{'title':v['title'],'views':v['performance']['views'],'age_days':v['performance']['age_days'],'duration_s':v['performance']['duration_s'],'channel':v['channel_name'],'tags':tag(v['title'])} for v in db['videos']]
        out['video_db_recent_1y']=run(dv,'video database, uploaded <=365d (exact views)',True)
    json.dump({'patterns':[{'name':n,'regex':rx,'mechanism':m} for n,rx,m in PATTERNS],'stats':out},open(os.path.join(ROOT,'data','raw','title_pattern_stats.json'),'w'),indent=1,ensure_ascii=False)
