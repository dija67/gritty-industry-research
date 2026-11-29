#!/usr/bin/env python3
"""Build the skeleton of data/video_reverse_engineering.json from the outlier DB (top N by outlier score, niche-relevant, is_outlier or >=100K),
joining description, duration, thumbnail file, title-pattern tags. Analyst annotations are merged from data/raw/reverse_engineering_annotations.json
(keyed by video_id) — fields: topic_psychology, title_psychology, thumbnail_psychology, structure_notes, repeatability, inspection_level.
inspection_level ∈ {'transcript','description_and_thumbnail','title_and_thumbnail_only'} — never claim 'watched'."""
import json, os, sys, re, datetime
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT,'scripts'))
from mine_title_patterns import tag
N=int(sys.argv[1]) if len(sys.argv)>1 else 80
odb=json.load(open(os.path.join(ROOT,'data','outlier_video_database.json')))
vdb={v['video_id']:v for v in json.load(open(os.path.join(ROOT,'data','video_database.json')))['videos']}
ann_p=os.path.join(ROOT,'data','raw','reverse_engineering_annotations.json'); ann=json.load(open(ann_p)) if os.path.exists(ann_p) else {}
EXCL=re.compile(r"blaze|paw patrol|nursery|kids|toddler|prom|mayonnaise|fries|nugget|papaya|biryani|noodle|art supplies|padlock|dyatlov|hitman|film",re.I)
rows=[]
for r in odb['videos']:
    if EXCL.search(r['title']): continue
    if not (r['is_outlier'] or r['measurements']['views']>=100000): continue
    v=vdb[r['video_id']]; a=ann.get(r['video_id'],{})
    desc=v['content']['description'] or ''
    first=desc.strip().split('\n')[0][:300] if desc else None
    rows.append({'video_id':r['video_id'],'url':r['url'],'title':r['title'],'channel_name':r['channel_name'],'channel_kind':r['channel_kind'],
      'measured':{'views':r['measurements']['views'],'upload_date':r['upload_date'],'duration_s':r['duration_s'],'views_to_channel_median':r['measurements']['views_to_channel_median'],
                  'views_to_subs':r['measurements']['views_to_subs'],'outlier_score':r['outlier_score'],'likes':v['performance']['likes'],'comments':v['performance']['comments'],'like_rate_per_1k':v['performance']['like_rate_per_1k']},
      'title_pattern_tags':tag(r['title']),'description_first_line':first,'chapters':v['content'].get('chapters'),'thumbnail_file':v['packaging']['thumbnail_file'],
      'transcript_available':v['content']['transcript_available'],
      'analysis':{'_source':'analyst judgement 2026-11-29' if a else 'not_yet_analysed','inspection_level':a.get('inspection_level','title_and_thumbnail_only' if not first else 'description_and_thumbnail'),
        'topic_psychology':a.get('topic_psychology'),'title_psychology':a.get('title_psychology'),'thumbnail_psychology':a.get('thumbnail_psychology'),
        'structure_notes':a.get('structure_notes','narration not inspected (no transcript)'),'repeatability':a.get('repeatability'),'relevance_to_gritty_industry':a.get('relevance'),'cluster':a.get('cluster')}})
    if len(rows)>=N: break
out={'_schema':'video_reverse_engineering v1','generated_at':datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'count':len(rows),
     'note':'inspection_level states exactly what was examined; no video was watched end-to-end; transcripts pending (research_logs/limitations.md)','videos':rows}
json.dump(out,open(os.path.join(ROOT,'data','video_reverse_engineering.json'),'w'),indent=1,ensure_ascii=False)
print('reverse-engineering skeleton:',len(rows),'videos; annotated:',sum(1 for r in rows if r['analysis']['_source']!='not_yet_analysed'))
