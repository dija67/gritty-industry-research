#!/usr/bin/env python3
"""Assemble data/competitor_database.json from: channel listings (measured), search aggregate (measured), video metadata cache (measured),
and analyst annotations in data/raw/competitor_annotations.json (judgement). Channels without annotations get analysis fields = 'not_yet_analysed'."""
import json, os, glob, statistics, datetime, re
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
idx=json.load(open(os.path.join(ROOT,'data','raw','channel_listings_index.json')))
ann_p=os.path.join(ROOT,'data','raw','competitor_annotations_by_handle.json'); ann_h=json.load(open(ann_p)) if os.path.exists(ann_p) else {}
ann={cid:ann_h[c['handle_url']] for cid,c in idx.items() if c.get('handle_url') in ann_h}
agg=json.load(open(os.path.join(ROOT,'data','raw','search_aggregate.json')))
listings={}
for f in glob.glob(os.path.join(ROOT,'data','raw','cache','channel','*.json')):
    d=json.load(open(f)); 
    if d.get('channel_id'): listings[d['channel_id']]=d
meta={}
for f in glob.glob(os.path.join(ROOT,'data','raw','cache','video','*.json')):
    d=json.load(open(f)); meta[d['video_id']]=d
def dur_med(vs):
    ds=[v['duration_s'] for v in vs if v.get('duration_s')]
    return statistics.median(ds) if ds else None
out=[]
exp=os.path.join(ROOT,'data','raw','excluded_channels.json')
excluded={e['channel_name'] for e in json.load(open(exp))['channels']} if os.path.exists(exp) else set()
for cid,c in idx.items():
    if c.get('channel_name') in excluded or c.get('name') in excluded: continue
    L=listings.get(cid); 
    if not L: continue
    vids=[v for v in L['videos'] if v.get('view_count') is not None]
    views=[v['view_count'] for v in vids]; med=statistics.median(views) if views else None
    top=sorted(vids,key=lambda v:-v['view_count'])[:8]
    recent=L['videos'][:10]
    # upload dates for recent videos if metadata cached
    dated=[(meta[v['video_id']]['upload_date'],v['view_count']) for v in L['videos'] if v['video_id'] in meta and meta[v['video_id']].get('upload_date')]
    dated.sort(reverse=True)
    rec_rate=None
    if len(dated)>=3:
        d0=datetime.date(int(dated[0][0][:4]),int(dated[0][0][4:6]),int(dated[0][0][6:])); d1=datetime.date(int(dated[-1][0][:4]),int(dated[-1][0][4:6]),int(dated[-1][0][6:]))
        span=(d0-d1).days; rec_rate=round(len(dated)/max(span,1)*7,2) if span>0 else None
    a=ann.get(cid,{})
    out.append({'channel_id':cid,'channel_name':c['name'],'channel_url':'https://www.youtube.com'+c['handle_url'] if c['handle_url'].startswith('/') else c['handle_url'],'kind':c['kind'],
      'measured':{'subscribers':c['subscribers'],'videos_listed':c['videos_listed'],'median_views':med,'max_views':c['max_views'],'top10_mean':c['top10_mean'],
        'typical_duration_s':dur_med(vids),'recent10_median_views':(lambda xs: statistics.median(xs) if xs else None)([v['view_count'] for v in recent if v.get('view_count') is not None]),
        'outlier_rate_3x':round(sum(1 for x in views if x>=3*med)/len(views),3) if med else None,'uploads_per_week_est':rec_rate,
        'search_surfaced_videos':agg['channels'].get(cid,{}).get('distinct_videos',0),'collected_at':c['collected_at'],'description':(L.get('description') or '')[:400]},
      'strongest_videos':[{'video_id':v['video_id'],'title':v['title'],'views':v['view_count'],'duration_s':v.get('duration_s'),'url':v['url']} for v in top],
      'most_recent_videos':[{'video_id':v['video_id'],'title':v['title'],'views':v.get('view_count'),'url':v['url']} for v in recent[:6]],
      'analysis':{'_source':'analyst judgement 2026-11-29' if a else 'not_yet_analysed','main_category':a.get('main_category','not_yet_analysed'),'content_formats':a.get('content_formats',[]),
        'title_patterns':a.get('title_patterns',[]),'thumbnail_patterns':a.get('thumbnail_patterns'),'recent_growth_evidence':a.get('recent_growth_evidence'),
        'relevance_to_gritty_industry':a.get('relevance','not_yet_analysed'),'study_priority':a.get('study_priority','D'),'notes':a.get('notes')},
      'research':{'collected_at':c['collected_at'],'source_urls':['https://www.youtube.com'+c['handle_url']+'/videos' if c['handle_url'].startswith('/') else c['handle_url']],'evidence_quality':'measured_public_listing'}})
prio={'A':0,'B':1,'C':2,'D':3}
out.sort(key=lambda r:(prio[r['analysis']['study_priority']],-(r['measured']['max_views'] or 0)))
res={'_schema':'competitor_database v1','generated_at':datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'count':len(out),'channels':out}
json.dump(res,open(os.path.join(ROOT,'data','competitor_database.json'),'w'),indent=1,ensure_ascii=False)
print('competitor_database:',len(out),'channels;','annotated:',sum(1 for r in out if r['analysis']['_source']!='not_yet_analysed'))
