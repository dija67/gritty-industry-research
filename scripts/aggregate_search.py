#!/usr/bin/env python3
"""Aggregate cached search results -> candidate channels and candidate videos (data/raw/search_aggregate.json)."""
import json, glob, os, re, collections, datetime
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
files=glob.glob(os.path.join(ROOT,'data','raw','cache','search','*.json'))
vids={}; chans=collections.defaultdict(lambda:{'name':None,'handle_url':None,'hits':0,'queries':set(),'videos':set(),'views_sum':0})
def age_days(t):
    if not t: return None
    m=re.search(r'(\d+)\s*(second|minute|hour|day|week|month|year|mo|y|w|d|h|m|s)\b',t)
    if not m: return None
    n=int(m.group(1)); u=m.group(2); return n*{'second':0,'s':0,'minute':0,'m':0,'hour':0,'h':0,'day':1,'d':1,'week':7,'w':7,'month':30,'mo':30,'year':365,'y':365}[u]
def dur_s(t):
    if not t: return None
    p=[int(x) for x in t.split(':')]; return sum(x*60**i for i,x in enumerate(reversed(p)))
for f in files:
    d=json.load(open(f)); q=d['query']
    for r in d['results']:
        vid=r['video_id']
        if not vid or not r.get('channel_id'): continue
        v=vids.setdefault(vid,{**r,'queries':set(),'age_days':age_days(r.get('published_text')),'duration_s':dur_s(r.get('duration_text'))})
        v['queries'].add(q)
        c=chans[r['channel_id']]; c['name']=r['channel_name']; c['handle_url']=r.get('channel_handle_url'); c['hits']+=1; c['queries'].add(q); c['videos'].add(vid)
for v in vids.values(): v['queries']=sorted(v['queries'])
for cid,c in chans.items():
    c['queries']=sorted(c['queries']); c['videos']=sorted(c['videos']); c['distinct_videos']=len(c['videos'])
    c['max_views_approx']=max((vids[x]['view_count_approx'] or 0) for x in c['videos'])
    c['recent_videos_lt_365d']=sum(1 for x in c['videos'] if (vids[x]['age_days'] or 9999)<365)
out={'generated_at':datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'search_files':len(files),'videos':vids,'channels':chans}
json.dump(out,open(os.path.join(ROOT,'data','raw','search_aggregate.json'),'w'),indent=1,ensure_ascii=False,default=list)
print('searches:',len(files),'| distinct videos:',len(vids),'| distinct channels:',len(chans))
print('\nTop channels by distinct videos surfaced (name | distinct vids | hits | max views | recent<1y | handle)')
for cid,c in sorted(chans.items(),key=lambda kv:(-kv[1]['distinct_videos'],-kv[1]['hits']))[:60]:
    print(f"  {str(c['name'])[:34]:34} {c['distinct_videos']:>3} {c['hits']:>3} {c['max_views_approx']:>10,} {c['recent_videos_lt_365d']:>3}  {c['handle_url']}")
print('\nTop videos <1y old by approx views')
for v in sorted([v for v in vids.values() if (v['age_days'] or 9999)<365 and v['view_count_approx']],key=lambda v:-v['view_count_approx'])[:40]:
    print(f"  {v['view_count_approx']:>10,} {str(v['published_text'] or ''):13} {str(v['duration_text'] or ''):>6}  {str(v['channel_name'])[:22]:22} | {v['title'][:70]}")
