#!/usr/bin/env python3
"""Weekly freshness sweep: re-run the query list with YouTube's "this week" filters and report what moved.
Usage: python3 -I scripts/weekly_refresh.py collect|report [YYYY-MM-DD]
Outputs: data/raw/weekly/<date>/search_this_week.json (raw), data/weekly/<date>_what_moved.json, reports/weekly/<date>_what_moved.md
Approximate views only (search-page figures); exact metadata is not fetched here."""
import json, os, sys, re, datetime, collections, statistics
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT,'scripts'))
import collect_youtube_data as c
from mine_title_patterns import tag
SP_WEEK={'this_week':'EgIIAw%3D%3D','long_this_week':'EgQIAxgC'}
DATE=sys.argv[2] if len(sys.argv)>2 else datetime.date.today().isoformat()
RAW=os.path.join(ROOT,'data','raw','weekly',DATE); os.makedirs(RAW,exist_ok=True)
def queries():
    return [l.split('|',1)[1].strip() for l in open(os.path.join(ROOT,'data','raw','search_queries.txt')) if '|' in l]
def age_days(t):
    m=re.search(r'(\d+)\s*(second|minute|hour|day|week|month|year|mo|y|w|d|h|m|s)\b',t or '')
    if not m: return None
    return int(m.group(1))*{'second':0,'s':0,'minute':0,'m':0,'hour':0,'h':0,'day':1,'d':1,'week':7,'w':7,'month':30,'mo':30,'year':365,'y':365}[m.group(2)]
def dur_s(t):
    if not t: return None
    p=[int(x) for x in t.split(':')]; return sum(x*60**i for i,x in enumerate(reversed(p)))
def collect():
    out=[]; qs=queries(); n=0
    for q in qs:
        for name,sp in SP_WEEK.items():
            try: d=c.search(q,sp,refresh=True)
            except Exception as e: print('ERR',q,name,e); continue
            for r in d['results']: out.append({**r,'query':q,'filter':name})
            n+=1; print(f'{n}/{len(qs)*2} {q} [{name}] {len(d["results"])}',flush=True)
    json.dump({'date':DATE,'collected_at':datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'results':out},open(os.path.join(RAW,'search_this_week.json'),'w'),indent=0,ensure_ascii=False)
    print('WEEKLY COLLECT DONE',len(out))
def report():
    raw=json.load(open(os.path.join(RAW,'search_this_week.json')))['results']
    vids={}
    for r in raw:
        if not r.get('video_id'): continue
        v=vids.setdefault(r['video_id'],{**r,'queries':set(),'age_days':age_days(r.get('published_text')),'duration_s':dur_s(r.get('duration_text'))})
        v['queries'].add(r['query'])
    for v in vids.values(): v['queries']=sorted(v['queries']); v['patterns']=tag(v['title'])
    comp={x['channel_name'] for x in json.load(open(os.path.join(ROOT,'data','competitor_database.json')))['channels']}
    excl={x['channel_name'] for x in json.load(open(os.path.join(ROOT,'data','raw','excluded_channels.json')))['channels']}
    base={p['pattern_id'].replace('TP-',''):p['evidence']['search_sweep_recent_1y_approx_views'] for p in json.load(open(os.path.join(ROOT,'data','title_patterns.json')))['patterns']}
    ops=json.load(open(os.path.join(ROOT,'data','content_opportunities.json')))['opportunities']
    clusters=collections.OrderedDict()
    for o in ops: clusters.setdefault(o['cluster'],[]).append(o)
    CL={'1 Showdowns':r'\bvs\.?\b|versus|compar|showdown','2 Made/sold in America':r'america|\bus\b|usa|georgia|texas|canada|landed|arriv','3 Price-gap economics':r'\$|price|cost|cheap|expensive','4 Brand history + China epilogue':r'cummins|caterpillar|\bcat\b|deere|kenworth|peterbilt|mack|komatsu|history|story','5 Natural experiments':r'brazil|chile|indonesia|africa|australia|russia|mexico','6 Dealer lots and auctions':r'auction|dealer|unsold|lot\b','7 Simple machines':r'no computer|mechanical|simple|old school','8 Electric mining transition':r'electric|battery|mining|haul','9 The catch':r'catch|problem|broke|fail|truth|real','10 Show round-ups':r'bauma|expo|show\b'}
    NICHE=re.compile(r'china|chinese|excavator|bulldozer|loader|crane|tractor|combine|harvest|truck|pickup|semi\b|diesel|engine|cummins|caterpillar|\bcat\b|deere|komatsu|kenworth|peterbilt|mack\b|sany|xcmg|zoomlion|liugong|shantui|byd|factory|manufactur|machine|machinery|mining|heavy equipment|construction equipment|steel|shipyard|forklift|dump|haul|industr|bauma|robot|ev\b|electric',re.I)
    lst=[v for v in vids.values() if v['channel_name'] not in excl and NICHE.search(v['title'] or '')]
    longf=[v for v in lst if (v['duration_s'] or 0)>=480]
    def top(vs,n): return sorted(vs,key=lambda v:-(v['view_count_approx'] or 0))[:n]
    pat=collections.defaultdict(list)
    for v in longf:
        for p in v['patterns']: pat[p].append(v['view_count_approx'] or 0)
    pat_rows=[]
    for p,xs in pat.items():
        b=base.get(p) or {}
        pat_rows.append({'pattern_id':p,'n_this_week':len(xs),'median_this_week':int(statistics.median(xs)),'max_this_week':max(xs),'median_1y_baseline':b.get('median_views'),'n_1y_baseline':b.get('n')})
    pat_rows.sort(key=lambda r:-r['median_this_week'])
    newch=collections.defaultdict(lambda:{'videos':0,'max':0,'top':None})
    for v in longf:
        if v['channel_name'] in comp: continue
        d=newch[v['channel_name']]; d['videos']+=1
        if (v['view_count_approx'] or 0)>d['max']: d['max']=v['view_count_approx'] or 0; d['top']=v['title']; d['url']=v.get('channel_handle_url')
    newch=[{'channel':k,**d} for k,d in newch.items() if d['max']>=50000]; newch.sort(key=lambda r:-r['max'])
    clmatch={}
    for cl,rx in CL.items():
        m=[v for v in longf if re.search(rx,v['title'],re.I)]
        clmatch[cl]={'n':len(m),'ge_100k':sum((v['view_count_approx'] or 0)>=100000 for v in m),'top':[{'title':v['title'],'channel':v['channel_name'],'views_approx':v['view_count_approx'],'age_days':v['age_days'],'url':f"https://www.youtube.com/watch?v={v['video_id']}"} for v in top(m,3)]}
    compweek=[v for v in longf if v['channel_name'] in comp]
    out={'_schema':'weekly_what_moved v1','date':DATE,'queries':len(set(r['query'] for r in raw)),'distinct_videos':len(vids),'longform_ge_8min':len(longf),
         'top_longform':[{'title':v['title'],'channel':v['channel_name'],'views_approx':v['view_count_approx'],'age_days':v['age_days'],'duration_s':v['duration_s'],'patterns':v['patterns'],'url':f"https://www.youtube.com/watch?v={v['video_id']}"} for v in top(longf,30)],
         'top_competitor_uploads':[{'title':v['title'],'channel':v['channel_name'],'views_approx':v['view_count_approx'],'age_days':v['age_days'],'url':f"https://www.youtube.com/watch?v={v['video_id']}"} for v in top(compweek,20)],
         'pattern_medians':pat_rows,'new_channels_ge_50k':newch[:20],'backlog_cluster_matches':clmatch}
    os.makedirs(os.path.join(ROOT,'data','weekly'),exist_ok=True); os.makedirs(os.path.join(ROOT,'reports','weekly'),exist_ok=True)
    json.dump(out,open(os.path.join(ROOT,'data','weekly',f'{DATE}_what_moved.json'),'w'),indent=1,ensure_ascii=False)
    L=[f"# What moved this week — {DATE}\n",f"Search sweep with YouTube's *this week* and *long + this week* filters over {out['queries']} queries. {out['distinct_videos']} distinct videos, {out['longform_ge_8min']} long-form (≥8 min) after excluding off-niche channels and titles with no niche keyword (machines, brands, China, factory, diesel, mining, EV). Views are approximate search-page figures. Baseline medians are from the 1-year sweep of 29 Nov 2026.\n",
       "## Top long-form uploads this week\n| Views | Age | Channel | Title | Patterns |\n|---|---|---|---|---|"]
    for v in out['top_longform']: L.append(f"| {v['views_approx']:,} | {v['age_days']}d | {v['channel']} | [{v['title'][:90]}]({v['url']}) | {', '.join(v['patterns']) or '—'} |")
    L+=["\n## Title structures this week vs 1-year baseline\n| Pattern | n this week | Median this week | Max | Median 1y baseline |\n|---|---|---|---|---|"]
    for r in out['pattern_medians']: L.append(f"| {r['pattern_id']} | {r['n_this_week']} | {r['median_this_week']:,} | {r['max_this_week']:,} | {r['median_1y_baseline'] or '—'} |")
    L+=["\n## Tracked competitors' uploads this week\n| Views | Age | Channel | Title |\n|---|---|---|---|"]
    for v in out['top_competitor_uploads']: L.append(f"| {v['views_approx']:,} | {v['age_days']}d | {v['channel']} | [{v['title'][:90]}]({v['url']}) |")
    L+=["\n## Channels not in the competitor DB with a ≥50K long-form video this week\n| Max views | Videos | Channel | Top title |\n|---|---|---|---|"]
    for r in out['new_channels_ge_50k']: L.append(f"| {r['max']:,} | {r['videos']} | {r['channel']} | {r['top'][:90]} |")
    L+=["\n## Backlog clusters: what the week says\n| Cluster | Long-form this week | ≥100K | Best this week |\n|---|---|---|---|"]
    for cl,m in out['backlog_cluster_matches'].items():
        t=m['top'][0] if m['top'] else None
        L.append(f"| {cl} | {m['n']} | {m['ge_100k']} | {('['+t['title'][:70]+']('+t['url']+') — '+f'{t['views_approx']:,}') if t else '—'} |")
    L.append("\n## Analyst read\n_(filled in by the research session after reviewing the tables)_\n")
    open(os.path.join(ROOT,'reports','weekly',f'{DATE}_what_moved.md'),'w').write('\n'.join(L))
    print('report written:',len(longf),'long-form;',len(newch),'new channels ≥50K')
if __name__=='__main__': {'collect':collect,'report':report}[sys.argv[1]]()
