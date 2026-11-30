#!/usr/bin/env python3
"""Select niche-relevant videos from channel listings + search results, pull public metadata, write data/video_database.json (+csv).
Stage A (select): python3 scripts/build_video_database.py select  -> data/raw/video_selection.json
Stage B (collect): python3 scripts/build_video_database.py collect -> metadata into cache
Stage C (assemble): python3 scripts/build_video_database.py assemble -> data/video_database.json + .csv
Selection rules (transparent):
  per competitor channel: top TOP_N by views + RECENT_N most recent (listing order) ; plus any search-surfaced video <=365d old with >=MIN_SEARCH_VIEWS views
  relevance: title must match NICHE regex OR channel kind in CORE_KINDS; off-niche (food, cosmetics, etc.) excluded by OFFNICHE regex
"""
import collections, json, os, sys, re, glob, csv, datetime, time
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT,'scripts'))
TOP_N, RECENT_N, MIN_SEARCH_VIEWS = 7, 4, 30000
NICHE=re.compile(r"china|chinese|sany|xcmg|zoomlion|liugong|lovol|yto|shantui|byd|weichai|sinotruk|shacman|excavator|digger|loader|bulldozer|dozer|crane|tractor|harvester|combine|mining|mine\b|truck|semi\b|caterpillar|\bcat\b|deere|komatsu|cummins|bobcat|kubota|volvo|liebherr|factory|factories|manufactur|machine|machinery|engine|diesel|electric|megaproject|mega|bridge|tunnel|ship|shipyard|port\b|industrial|industry|steel|forging|forge|robot|construction|infrastructure|equipment|hydraulic|dragline|haul|dump|rail|locomotive|turbine|reactor|battery|motor",re.I)
OFFNICHE=re.compile(r"mcdonald|fries|nugget|coca|candy|chocolate|m&m|cosmetic|lipstick|toy|shoe|sneaker|clothing|textile|cake|bread|noodle|pizza|art supplies|pencil|crayon|soap|plastic bottle|paper",re.I)
CORE_KINDS={'creator','extra'}
def load_listings():
    out={}
    for f in glob.glob(os.path.join(ROOT,'data','raw','cache','channel','*.json')):
        d=json.load(open(f)); 
        if d.get('channel_id'): out[d['channel_id']]=d
    return out
def select():
    idx=json.load(open(os.path.join(ROOT,'data','raw','channel_listings_index.json')))
    lst=load_listings(); agg=json.load(open(os.path.join(ROOT,'data','raw','search_aggregate.json')))
    sel={}
    def add(vid,title,cid,cname,reason):
        if not vid or vid in sel: 
            if vid in sel: sel[vid]['reasons'].append(reason)
            return
        if OFFNICHE.search(title or ''): return
        kind=idx.get(cid,{}).get('kind','search_only')
        if not NICHE.search(title or '') and kind not in CORE_KINDS: return
        sel[vid]={'video_id':vid,'title':title,'channel_id':cid,'channel_name':cname,'reasons':[reason]}
    for cid,d in lst.items():
        if cid=='UCf9nkGJTkRJyl7oEJPi3Mmw': continue
        vids=[v for v in d['videos'] if v.get('view_count') is not None]
        for v in sorted(vids,key=lambda v:-v['view_count'])[:TOP_N]: add(v['video_id'],v['title'],cid,d['channel_name'],'channel_top_by_views')
        for v in d['videos'][:RECENT_N]: add(v['video_id'],v['title'],cid,d['channel_name'],'channel_most_recent')
    for vid,v in agg['videos'].items():
        if (v.get('age_days') or 9999)<=365 and (v.get('view_count_approx') or 0)>=MIN_SEARCH_VIEWS:
            add(vid,v['title'],v['channel_id'],v['channel_name'],'search_recent_high_views')
    json.dump(list(sel.values()),open(os.path.join(ROOT,'data','raw','video_selection.json'),'w'),indent=1,ensure_ascii=False)
    print('selected',len(sel),'videos from',len({s['channel_id'] for s in sel.values()}),'channels')
def collect():
    import collect_youtube_data as c
    sel=json.load(open(os.path.join(ROOT,'data','raw','video_selection.json')))
    own=json.load(open(os.path.join(ROOT,'data','own_video_analytics.json')))
    ids=[s['video_id'] for s in sel]
    for i,vid in enumerate(ids):
        try:
            r=c.video_metadata(vid); print(f"{i+1}/{len(ids)} {vid} views={r['view_count']} {str(r['title'])[:55]}",flush=True)
        except Exception as e:
            print(f"{i+1}/{len(ids)} {vid} ERROR {str(e)[:100]}",flush=True); time.sleep(8)
        if i%10==0: c.thumbnail(vid, os.path.join(ROOT,'data','raw','thumbnails'))
    for vid in ids: c.thumbnail(vid, os.path.join(ROOT,'data','raw','thumbnails'))
    print('COLLECT DONE')
def assemble():
    sel={s['video_id']:s for s in json.load(open(os.path.join(ROOT,'data','raw','video_selection.json')))}
    idx=json.load(open(os.path.join(ROOT,'data','raw','channel_listings_index.json')))
    exp=os.path.join(ROOT,'data','raw','excluded_channels.json')
    excluded={c['channel_name']:c['reason'] for c in json.load(open(exp))['channels']} if os.path.exists(exp) else {}
    today=datetime.date(2026,11,29); rows=[]; dropped=collections.Counter()
    for vid,s in sel.items():
        p=os.path.join(ROOT,'data','raw','cache','video',f"{vid}_*.json"); fs=glob.glob(p)
        if not fs: continue
        m=json.load(open(fs[0]))
        ud=m.get('upload_date'); age=(today-datetime.date(int(ud[:4]),int(ud[4:6]),int(ud[6:]))).days if ud else None
        if m['channel_name'] in excluded: dropped[excluded[m['channel_name']]]+=1; continue
        ch=idx.get(m.get('channel_id'),{})
        rows.append({'video_id':vid,'url':m['url'],'title':m['title'],'channel_name':m['channel_name'],'channel_id':m['channel_id'],'channel_url':m.get('channel_url'),
          'channel_kind':ch.get('kind','search_only'),
          'performance':{'views':m['view_count'],'likes':m['like_count'],'comments':m['comment_count'],'upload_date':f"{ud[:4]}-{ud[4:6]}-{ud[6:]}" if ud else None,'age_days':age,'duration_s':m['duration_s'],
                         'channel_subscribers_at_collection':m.get('channel_subscribers_at_collection'),'channel_median_views_listing':ch.get('median_views'),'channel_videos_listed':ch.get('videos_listed'),
                         'views_per_day':round(m['view_count']/max(age,1),1) if m.get('view_count') and age is not None else None,
                         'like_rate_per_1k':round(m['like_count']/m['view_count']*1000,2) if m.get('like_count') and m.get('view_count') else None},
          'content':{'description':(m.get('description') or '')[:1500],'tags':m.get('tags'),'chapters':[c.get('title') for c in (m.get('chapters') or [])] or None,'transcript_available':False},
          'packaging':{'title':m['title'],'thumbnail_url':m.get('thumbnail_url'),'thumbnail_file':f"data/raw/thumbnails/{vid}.jpg" if os.path.exists(os.path.join(ROOT,'data','raw','thumbnails',f'{vid}.jpg')) else None},
          'research':{'collected_at':m['collected_at'],'source':m['source'],'selection_reasons':s['reasons'],'evidence_quality':'measured_public','confidence':'high','missing':['transcript','retention','ctr']}})
    rows.sort(key=lambda r:-(r['performance']['views'] or 0))
    out={'_schema':'video_database v1','generated_at':datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'count':len(rows),'selection_rules':__doc__.split('Selection rules')[1].strip(),'videos':rows}
    json.dump(out,open(os.path.join(ROOT,'data','video_database.json'),'w'),indent=1,ensure_ascii=False)
    with open(os.path.join(ROOT,'data','video_database.csv'),'w',newline='') as f:
        w=csv.writer(f); w.writerow(['video_id','url','title','channel','kind','views','likes','comments','upload_date','age_days','duration_s','subs','channel_median','views_per_day','like_rate_1k'])
        for r in rows:
            p=r['performance']; w.writerow([r['video_id'],r['url'],r['title'],r['channel_name'],r['channel_kind'],p['views'],p['likes'],p['comments'],p['upload_date'],p['age_days'],p['duration_s'],p['channel_subscribers_at_collection'],p['channel_median_views_listing'],p['views_per_day'],p['like_rate_per_1k']])
    print('assembled',len(rows),'videos; excluded',sum(dropped.values()),dict(dropped))
if __name__=='__main__': {'select':select,'collect':collect,'assemble':assemble}[sys.argv[1]]()
