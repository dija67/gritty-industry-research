#!/usr/bin/env python3
"""Merge YouTube Studio exports + public metadata into data/own_video_analytics.json (measured values only)."""
import csv, json, os, glob, datetime, statistics, re
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A=os.path.join(ROOT,'input','analytics')
EXPORT_END=datetime.date(2026,11,27)
def num(x):
    if x is None or x=='' : return None
    try: return float(x) if '.' in str(x) else int(x)
    except: return None
def dur(s):
    if not s: return None
    p=[int(x) for x in s.split(':')]; return p[0]*3600+p[1]*60+p[2] if len(p)==3 else p[0]*60+p[1]
rows=list(csv.DictReader(open(f'{A}/Content_2026-07-20_2026-11-27/Table data.csv')))
total=rows[0]; vids=rows[1:]
# daily engaged views for top-5 videos
chart={}
for r in csv.DictReader(open(f'{A}/Content_2026-07-20_2026-11-27/Chart data.csv')):
    chart.setdefault(r['Content'].strip(),[]).append((r['Date'],int(r['Engaged views'])))
cache=os.path.join(ROOT,'data','raw','cache','video')
pub={}
for f in glob.glob(cache+'/*.json'):
    d=json.load(open(f)); pub[d['video_id']]=d
out=[]
for r in vids:
    vid=r['Content'].strip(); pd_=datetime.datetime.strptime(r['Video publish time'],'%b %d, %Y').date()
    age=(EXPORT_END-pd_).days
    views=num(r['Views']); imp=num(r['Thumbnail impressions']); ctr=num(r['Thumbnail click-through rate (%)'])
    p=pub.get(vid,{})
    rec={
      'video_id':vid,'url':f'https://www.youtube.com/watch?v={vid}','title':r['Video title'],'publish_date':pd_.isoformat(),
      'age_days_at_export':age,'duration_s':num(r['Duration']),
      'studio_metrics':{'_source':'YouTube Studio Content export 2026-07-20..2026-11-27 (measured)',
        'views':views,'engaged_views':num(r['Engaged views']),'impressions':imp,'ctr_pct':ctr,
        'avg_view_duration_s':dur(r['Average view duration']),'avg_pct_viewed':num(r['Average percentage viewed (%)']),
        'watch_time_hours':num(r['Watch time (hours)']),'subscribers_gained':num(r['Subscribers']),
        'rpm_usd':num(r['RPM (USD)']),'cpm_usd':num(r['CPM (USD)']),'playback_cpm_usd':num(r['Playback-based CPM (USD)']),
        'ad_impressions':num(r['Ad impressions']),'monetized_playbacks':num(r['Estimated monetized playbacks']),
        'unique_reach':num(r['Unique reach'])},
      'derived':{'views_per_day':round(views/max(age,1),1) if views is not None else None,
        'impressions_per_day':round(imp/max(age,1),1) if imp else None,
        'est_revenue_usd':round(views*num(r['RPM (USD)'])/1000,2) if views and num(r['RPM (USD)']) else None,
        '_note':'est_revenue = views*RPM/1000 (derived, approximate)'},
      'public_metrics':{'_source':p.get('source'),'collected_at':p.get('collected_at'),'view_count':p.get('view_count'),
        'like_count':p.get('like_count'),'comment_count':p.get('comment_count'),
        'like_rate_per_1k_views':round(p['like_count']/p['view_count']*1000,2) if p.get('like_count') and p.get('view_count') else None},
      'description':p.get('description'),'tags':p.get('tags'),
      'daily_engaged_views':chart.get(vid),
      'thumbnail_file':f'input/thumbnails/{vid}.jpg' if os.path.exists(os.path.join(ROOT,'input','thumbnails',f'{vid}.jpg')) else None,
    }
    out.append(rec)
out.sort(key=lambda x:x['publish_date'])
views=[v['studio_metrics']['views'] for v in out]
summary={'channel':'Gritty Industry','channel_id':'UCf9nkGJTkRJyl7oEJPi3Mmw','export_window':'2026-07-20..2026-11-27','video_count':len(out),
  'totals':{'views':num(total['Views']),'impressions':num(total['Thumbnail impressions']),'ctr_pct':num(total['Thumbnail click-through rate (%)']),
    'avg_view_duration_s':dur(total['Average view duration']),'avg_pct_viewed':num(total['Average percentage viewed (%)']),
    'watch_time_hours':num(total['Watch time (hours)']),'subscribers_gained':num(total['Subscribers']),'rpm_usd':num(total['RPM (USD)']),'cpm_usd':num(total['CPM (USD)'])},
  'median_views':statistics.median(views),'mean_views':round(statistics.mean(views)),
  'generated_at':datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}
json.dump({'_schema':'own_video_analytics v1','summary':summary,'videos':out},open(os.path.join(ROOT,'data','own_video_analytics.json'),'w'),indent=1,ensure_ascii=False)
print('wrote',len(out),'videos; public metadata present for',sum(1 for v in out if v['public_metrics']['view_count']))
