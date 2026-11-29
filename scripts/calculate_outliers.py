#!/usr/bin/env python3
"""Transparent outlier scoring over data/video_database.json -> data/outlier_video_database.json
Every record stores the underlying measurements; the score is a documented combination, not a probability.

Measurements (null when not computable):
  views_to_subs            = views / channel_subscribers_at_collection          (needs subs >= 1000)
  views_to_channel_median  = views / median views of ALL listed channel videos  (needs >= 8 listed videos)
  views_per_day            = views / age_days
  vpd_percentile           = percentile of views_per_day within this database
  channel_outlier_rate     = share of the channel's listed videos with views >= 3x channel median (repeatability)
Score (0-100):
  absolute_reach   0-30 : log10 scale, 10K views -> 0, 1M views -> 30 (capped)
  channel_multiple 0-30 : log10 scale, 1x median -> 0, 10x -> 30 (capped)   [15 if median unavailable and views>=100K, else 0]
  subs_ratio       0-20 : log10 scale, 0.5x subs -> 0, 5x subs -> 20 (capped)  [0 if unavailable]
  recency          0-10 : <=90d 10, <=180d 7, <=365d 4, else 0
  velocity         0-10 : vpd_percentile/10
Tier: 1M+, 500K+, 250K+, 100K+, <100K
Flag outlier=True when score >= 55, or (views >= 100K and channel_multiple >= 3x), or (views >= 50K and subs_ratio >= 3x and age <= 365d).
Caveat: a high views/subs ratio on a channel with < 1,000 subs or < 8 videos is NOT treated as evidence.
"""
import json, os, math, statistics, datetime, glob
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
db=json.load(open(os.path.join(ROOT,'data','video_database.json')))
listings={}
for f in glob.glob(os.path.join(ROOT,'data','raw','cache','channel','*.json')):
    d=json.load(open(f))
    if d.get('channel_id'): listings[d['channel_id']]=d
def chan_stats(cid):
    d=listings.get(cid); 
    if not d: return None
    vs=[v['view_count'] for v in d['videos'] if v.get('view_count') is not None]
    if len(vs)<8: return {'n':len(vs),'median':None,'outlier_rate':None,'recent_median':None}
    med=statistics.median(vs); rec=[v['view_count'] for v in d['videos'][:20] if v.get('view_count') is not None]
    return {'n':len(vs),'median':med,'recent_median':statistics.median(rec) if rec else None,'outlier_rate':round(sum(1 for x in vs if x>=3*med)/len(vs),3),'outlier_count':sum(1 for x in vs if x>=3*med)}
vpds=sorted(v['performance']['views_per_day'] for v in db['videos'] if v['performance']['views_per_day'])
def pct(x):
    if x is None or not vpds: return None
    return round(100*sum(1 for y in vpds if y<=x)/len(vpds),1)
def clamp(x,lo,hi): return max(lo,min(hi,x))
out=[]
for v in db['videos']:
    p=v['performance']; views=p['views'] or 0; subs=p['channel_subscribers_at_collection']; age=p['age_days']
    cs=chan_stats(v['channel_id']) or {'n':0,'median':None,'recent_median':None,'outlier_rate':None}
    m={'views':views,'subs':subs,'age_days':age,'channel_videos_listed':cs['n'],'channel_median_views':cs['median'],'channel_recent_median_views':cs.get('recent_median'),
       'views_to_subs':round(views/subs,2) if subs and subs>=1000 else None,
       'views_to_channel_median':round(views/cs['median'],2) if cs['median'] else None,
       'views_to_channel_recent_median':round(views/cs['recent_median'],2) if cs.get('recent_median') else None,
       'views_per_day':p['views_per_day'],'vpd_percentile':pct(p['views_per_day']),'channel_outlier_rate':cs['outlier_rate']}
    s={}
    s['absolute_reach']=round(clamp(30*(math.log10(max(views,1))-4)/2,0,30),1)
    if m['views_to_channel_median']: s['channel_multiple']=round(clamp(30*math.log10(max(m['views_to_channel_median'],0.01)),0,30),1)
    else: s['channel_multiple']=15.0 if views>=100000 else 0.0
    s['subs_ratio']=round(clamp(20*math.log10(max(m['views_to_subs'],0.01)/0.5),0,20),1) if m['views_to_subs'] else 0.0
    s['recency']=10 if age is not None and age<=90 else 7 if age is not None and age<=180 else 4 if age is not None and age<=365 else 0
    s['velocity']=round((m['vpd_percentile'] or 0)/10,1)
    score=round(sum(s.values()),1)
    tier='1M+' if views>=1e6 else '500K+' if views>=5e5 else '250K+' if views>=2.5e5 else '100K+' if views>=1e5 else '<100K'
    flag=score>=55 or (views>=100000 and (m['views_to_channel_median'] or 0)>=3) or (views>=50000 and (m['views_to_subs'] or 0)>=3 and (age or 9999)<=365)
    out.append({'video_id':v['video_id'],'url':v['url'],'title':v['title'],'channel_name':v['channel_name'],'channel_id':v['channel_id'],'channel_kind':v['channel_kind'],
                'upload_date':p['upload_date'],'duration_s':p['duration_s'],'measurements':m,'score_components':s,'outlier_score':score,'view_tier':tier,'is_outlier':flag,
                'small_channel_caveat': bool(subs and subs<1000) or cs['n']<8})
out.sort(key=lambda r:-r['outlier_score'])
res={'_schema':'outlier_video_database v1','generated_at':datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'method':__doc__,'count':len(out),
     'tier_counts':{t:sum(1 for r in out if r['view_tier']==t) for t in ['1M+','500K+','250K+','100K+','<100K']},'outlier_count':sum(1 for r in out if r['is_outlier']),'videos':out}
json.dump(res,open(os.path.join(ROOT,'data','outlier_video_database.json'),'w'),indent=1,ensure_ascii=False)
print('scored',len(out),'| tiers',res['tier_counts'],'| flagged outliers',res['outlier_count'])
for r in out[:40]:
    m=r['measurements']; print(f"  {r['outlier_score']:>5} {m['views']:>10,} x{m['views_to_channel_median'] or 0:>6} subs×{m['views_to_subs'] or 0:>5} {str(r['upload_date']):10} {r['channel_name'][:20]:20} | {r['title'][:60]}")
