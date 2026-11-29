#!/usr/bin/env python3
"""
fetch_transcripts.py — run this on a normal home computer (NOT in a cloud container; YouTube blocks caption requests from datacenter IPs).

What it does: for every video id in the list, downloads the English transcript (manual captions if present, else auto-generated)
and saves plain text + timed JSON into data/raw/transcripts/<video_id>.txt and .json. Nothing else is downloaded.

Setup (once):   pip install yt-dlp
Run:            python3 scripts/fetch_transcripts.py data/raw/transcript_targets.txt
                (the targets file is one video id per line; it is produced by the research pipeline)
Then commit data/raw/transcripts/ to the repository (or zip the folder and send it).
If a video has no captions at all the script writes <video_id>.missing and moves on.
"""
import sys, os, json, subprocess, glob, time
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(ROOT,'data','raw','transcripts'); os.makedirs(OUT,exist_ok=True)
ids=[l.strip() for l in open(sys.argv[1]) if l.strip() and not l.startswith('#')]
for i,vid in enumerate(ids):
    if os.path.exists(os.path.join(OUT,f'{vid}.txt')) or os.path.exists(os.path.join(OUT,f'{vid}.missing')):
        print(f'{i+1}/{len(ids)} {vid} already done'); continue
    tmp=os.path.join(OUT,'_tmp'); os.makedirs(tmp,exist_ok=True)
    cmd=[sys.executable,'-m','yt_dlp','--skip-download','--write-subs','--write-auto-subs','--sub-langs','en.*,en','--sub-format','json3','--no-warnings','-o',os.path.join(tmp,'%(id)s'),f'https://www.youtube.com/watch?v={vid}']
    r=subprocess.run(cmd,capture_output=True,text=True)
    files=glob.glob(os.path.join(tmp,f'{vid}*.json3'))
    if not files:
        open(os.path.join(OUT,f'{vid}.missing'),'w').write(r.stderr[-500:]); print(f'{i+1}/{len(ids)} {vid} NO CAPTIONS'); time.sleep(2); continue
    d=json.load(open(files[0],encoding='utf-8'))
    events=[{'t':round(e.get('tStartMs',0)/1000,1),'text':''.join(s.get('utf8','') for s in e.get('segs',[])).strip()} for e in d.get('events',[]) if e.get('segs')]
    events=[e for e in events if e['text'] and e['text']!='\n']
    json.dump({'video_id':vid,'source_file':os.path.basename(files[0]),'events':events},open(os.path.join(OUT,f'{vid}.json'),'w'),ensure_ascii=False)
    open(os.path.join(OUT,f'{vid}.txt'),'w',encoding='utf-8').write(' '.join(e['text'] for e in events))
    for f in files: os.remove(f)
    print(f'{i+1}/{len(ids)} {vid} ok ({len(events)} lines)'); time.sleep(2)
print('done ->',OUT)
