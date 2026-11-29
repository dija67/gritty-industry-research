#!/usr/bin/env python3
"""Rank candidate competitor channels from data/raw/search_aggregate.json and emit a list for channel-listing collection.
Scoring is transparent: surfaced_videos*2 + hits + log10(max_views) + recency bonus. Manufacturer/news/official channels are kept but tagged."""
import json, os, math, re, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
agg=json.load(open(os.path.join(ROOT,'data','raw','search_aggregate.json')))
OWN='UCf9nkGJTkRJyl7oEJPi3Mmw'
MANUF=re.compile(r'sany|xcmg|zoomlion|liugong|lovol|shantui|sunward|komatsu|caterpillar|\bcat\b|john deere|deere|volvo|hitachi|doosan|develon|kubota|bobcat|weichai|sinotruk|byd|cummins|made-in-china|alibaba|liebherr|hyundai|jcb|kobelco|takeuchi|yanmar|foton|shacman',re.I)
NEWS=re.compile(r'news|cgtn|cnbc|bloomberg|reuters|bbc|wsj|global news|dw |al jazeera|cna|xinhua|china daily|scmp|wion|firstpost|times',re.I)
rows=[]
for cid,c in agg['channels'].items():
    if cid==OWN: continue
    vids=[agg['videos'][v] for v in c['videos']]
    recent=[v for v in vids if (v.get('age_days') or 9999)<=365]
    long_=[v for v in vids if (v.get('duration_s') or 0)>=480]
    score=c['distinct_videos']*2+c['hits']+math.log10(max(c['max_views_approx'],1))+ (2 if recent else 0) + (1 if long_ else 0)
    kind='manufacturer_official' if MANUF.search(c['name'] or '') else 'news_media' if NEWS.search(c['name'] or '') else 'creator'
    rows.append({'channel_id':cid,'name':c['name'],'handle_url':c['handle_url'],'kind':kind,'score':round(score,2),'surfaced_videos':c['distinct_videos'],'hits':c['hits'],
                 'max_views_approx':c['max_views_approx'],'recent_videos':len(recent),'long_videos':len(long_),'queries':c['queries'][:6],
                 'sample_titles':[v['title'] for v in sorted(vids,key=lambda v:-(v['view_count_approx'] or 0))[:3]]})
rows.sort(key=lambda r:-r['score'])
json.dump(rows,open(os.path.join(ROOT,'data','raw','competitor_candidates.json'),'w'),indent=1,ensure_ascii=False)
n=int(sys.argv[1]) if len(sys.argv)>1 else 60
print(f"{len(rows)} candidate channels; top {n}:")
for r in rows[:n]:
    print(f"  {r['score']:>5} {r['kind'][:5]:5} {str(r['name'])[:30]:30} vids={r['surfaced_videos']:<2} max={r['max_views_approx']:>9,} rec={r['recent_videos']} | {r['sample_titles'][0][:60] if r['sample_titles'] else ''}")
