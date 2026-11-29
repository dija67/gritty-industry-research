#!/usr/bin/env python3
"""Validate every JSON file in data/ and research_logs/ (parse) and the main databases against schemas/. Exit 1 on any failure.
Also checks: no duplicate video_id in video_database / outlier DB; opportunity scores sum to total; every opportunity cites >=1 source URL."""
import json, os, sys, glob
from jsonschema import Draft202012Validator
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
fail=0
def load(p):
    try: return json.load(open(p))
    except Exception as e: print('INVALID JSON',p,e); return None
for p in sorted(glob.glob(os.path.join(ROOT,'data','*.json'))+glob.glob(os.path.join(ROOT,'research_logs','*.json'))+[os.path.join(ROOT,'MASTER_RESEARCH_RULES.json')]):
    if not os.path.exists(p): continue
    d=load(p)
    if d is None: fail+=1; continue
    print('ok   ',os.path.relpath(p,ROOT))
def check(path, schema_file, key):
    global fail
    p=os.path.join(ROOT,'data',path)
    if not os.path.exists(p): print('skip ',path,'(missing)'); return
    d=load(p); s=json.load(open(os.path.join(ROOT,'schemas',schema_file))); v=Draft202012Validator(s)
    items=d[key] if key else d
    errs=0
    for i,it in enumerate(items if isinstance(items,list) else [items]):
        for e in v.iter_errors(it):
            errs+=1
            if errs<=5: print(f'  SCHEMA {path}[{i}] {list(e.path)}: {e.message[:120]}')
    if errs: fail+=1; print(f'FAIL {path}: {errs} schema errors')
    else: print(f'valid {path}: {len(items) if isinstance(items,list) else 1} records vs {schema_file}')
    return d
vdb=check('video_database.json','video_schema.json','videos')
if vdb:
    ids=[v['video_id'] for v in vdb['videos']]
    if len(ids)!=len(set(ids)): fail+=1; print('FAIL duplicate video_ids in video_database')
check('competitor_database.json','competitor_schema.json','channels')
opp=check('content_opportunities.json','opportunity_schema.json','opportunities')
if opp:
    for o in opp['opportunities']:
        c=o['scoring']['components']; tot=round(sum(c.values()),1)
        if abs(tot-o['scoring']['total'])>0.11: fail+=1; print(f"FAIL {o['opportunity_id']} components sum {tot} != total {o['scoring']['total']}")
        if not o['research']['source_urls']: fail+=1; print(f"FAIL {o['opportunity_id']} has no source urls")
for f in ['outlier_video_database.json','video_reverse_engineering.json','title_patterns.json','thumbnail_patterns.json','research_history.json']:
    check(f,'research_schema.json',None)
odb=os.path.join(ROOT,'data','outlier_video_database.json')
if os.path.exists(odb):
    ids=[v['video_id'] for v in json.load(open(odb))['videos']]
    if len(ids)!=len(set(ids)): fail+=1; print('FAIL duplicate video_ids in outlier DB')
print('\nRESULT:', 'ALL CHECKS PASSED' if not fail else f'{fail} FAILURE(S)')
sys.exit(1 if fail else 0)
