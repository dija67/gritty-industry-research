#!/usr/bin/env python3
"""Pull full public video listings for a set of channels (from data/raw/competitor_candidates.json top-N plus an optional extra handle file).
Writes data/raw/channel_listings_index.json. Paced; cached; safe to re-run."""
import json, os, sys, time, datetime
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT,'scripts'))
import collect_youtube_data as c
n=int(sys.argv[1]) if len(sys.argv)>1 else 45
extra=[l.strip() for l in open(sys.argv[2])] if len(sys.argv)>2 and os.path.exists(sys.argv[2]) else []
cands=json.load(open(os.path.join(ROOT,'data','raw','competitor_candidates.json')))
targets=[(r['channel_id'],r['name'],r['handle_url'] or f"/channel/{r['channel_id']}",r['kind']) for r in cands[:n]]
for h in extra:
    if h and not any(h.lower()==t[2].lower() for t in targets): targets.append((None,h,h,'extra'))
idx_path=os.path.join(ROOT,'data','raw','channel_listings_index.json')
idx=json.load(open(idx_path)) if os.path.exists(idx_path) else {}
for i,(cid,name,handle,kind) in enumerate(targets):
    url='https://www.youtube.com'+handle if handle.startswith('/') else handle
    try:
        r=c.channel_listing(url)
        vids=[v for v in r['videos'] if v.get('view_count') is not None]
        views=sorted((v['view_count'] for v in vids),reverse=True)
        med=views[len(views)//2] if views else None
        idx[r['channel_id'] or cid]={'name':r['channel_name'] or name,'handle_url':handle,'kind':kind,'subscribers':r['subscriber_count'],'videos_listed':len(r['videos']),
            'median_views':med,'max_views':views[0] if views else None,'top10_mean':round(sum(views[:10])/max(1,len(views[:10]))) if views else None,'collected_at':r['collected_at']}
        print(f"{i+1}/{len(targets)} {name[:30]:30} subs={r['subscriber_count']} videos={len(r['videos'])} median={med} max={views[0] if views else None}",flush=True)
    except Exception as e:
        print(f"{i+1}/{len(targets)} {name[:30]:30} ERROR {str(e)[:120]}",flush=True); time.sleep(10)
    json.dump(idx,open(idx_path,'w'),indent=1,ensure_ascii=False)
print('CHANNELS DONE')
