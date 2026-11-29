#!/usr/bin/env python3
"""
collect_youtube_data.py — public YouTube data collection for the Gritty Industry research DB.

Routes (all public, no API key, no login):
  search(query, sp=None)        -> parses ytInitialData from a results page (titles, views, age, channel, duration)
  channel_listing(url_or_handle)-> yt-dlp flat playlist (all videos: id, title, views, duration) + channel subs/description
  video_metadata(video_id)      -> yt-dlp mobile-web client (exact views, likes, comments, upload_date, description, tags)
  thumbnail(video_id, out_dir)  -> downloads maxresdefault.jpg (falls back to hqdefault)

Every response is cached under data/raw/cache/ so re-runs never re-hit YouTube.
Requests are paced (PACE seconds) to stay well under YouTube's anti-bot thresholds.
Known limit: captions/transcripts are NOT retrievable from the cloud container (IP-blocked); see research_logs/limitations.md.

Usage examples:
  python3 scripts/collect_youtube_data.py search "china excavator factory" --sp EgIIBQ%3D%3D
  python3 scripts/collect_youtube_data.py channel @bizupscaling
  python3 scripts/collect_youtube_data.py video 2jTOpL00puc
  python3 scripts/collect_youtube_data.py videos ids.txt          # one id per line
  python3 scripts/collect_youtube_data.py thumbs ids.txt input/thumbnails/
"""
import argparse, json, os, re, sys, time, subprocess, hashlib, datetime, urllib.request, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, 'data', 'raw', 'cache')
PACE = float(os.environ.get('YT_PACE', '2.5'))
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
_last = [0.0]

# YouTube search filter params (sp=) observed to work: upload date / duration
SP = {
    'this_year': 'EgIIBQ%3D%3D', 'this_month': 'EgIIBA%3D%3D', 'this_week': 'EgIIAw%3D%3D',
    'long_this_year': 'EgQIBRgC', 'long_this_month': 'EgQIBBgC', 'long': 'EgIYAg%3D%3D',
    'views_this_year': 'CAMSBAgFEAI%3D',
}

def _pace():
    wait = PACE - (time.time() - _last[0])
    if wait > 0: time.sleep(wait)
    _last[0] = time.time()

def _cache_path(kind, key):
    os.makedirs(os.path.join(CACHE, kind), exist_ok=True)
    safe = re.sub(r'[^A-Za-z0-9_.-]', '_', key)[:120]
    return os.path.join(CACHE, kind, f'{safe}_{hashlib.sha1(key.encode()).hexdigest()[:8]}.json')

def _get(url):
    _pace()
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept-Language': 'en-US,en;q=0.9'})
    return urllib.request.urlopen(req, timeout=40).read().decode('utf-8', 'replace')

def _walk(o, key):
    if isinstance(o, dict):
        if key in o: yield o[key]
        for v in o.values(): yield from _walk(v, key)
    elif isinstance(o, list):
        for v in o: yield from _walk(v, key)

def _text(o):
    if not o: return None
    if 'simpleText' in o: return o['simpleText']
    if 'runs' in o: return ''.join(r.get('text', '') for r in o['runs'])
    return None

def _views_int(s):
    if not s: return None
    m = re.search(r'([\d,\.]+)\s*([KMB]?)', s.replace(',', ''))
    if not m: return None
    n = float(m.group(1)); mult = {'K': 1e3, 'M': 1e6, 'B': 1e9}.get(m.group(2), 1)
    return int(n * mult)

def search(query, sp=None, refresh=False):
    key = f'{query}|{sp or ""}'
    cp = _cache_path('search', key)
    if os.path.exists(cp) and not refresh: return json.load(open(cp))
    url = 'https://www.youtube.com/results?search_query=' + urllib.parse.quote(query) + (f'&sp={sp}' if sp else '') + '&hl=en&gl=US'
    html = _get(url)
    m = re.search(r'var ytInitialData = ({.*?});</script>', html, re.S)
    if not m: raise RuntimeError('ytInitialData not found (blocked?)')
    data = json.loads(m.group(1))
    out = []
    for v in _walk(data, 'videoRenderer'):
        owner = v.get('ownerText', {}).get('runs', [{}])[0]
        nav = owner.get('navigationEndpoint', {}).get('browseEndpoint', {})
        out.append({
            'video_id': v.get('videoId'), 'title': _text(v.get('title')),
            'channel_name': owner.get('text'), 'channel_id': nav.get('browseId'),
            'channel_handle_url': nav.get('canonicalBaseUrl'),
            'view_count_text': _text(v.get('viewCountText')), 'view_count_approx': _views_int(_text(v.get('viewCountText'))),
            'published_text': _text(v.get('publishedTimeText')), 'duration_text': _text(v.get('lengthText')),
            'description_snippet': ' '.join(_text(s) or '' for s in v.get('detailedMetadataSnippets', [{}])[0].get('snippetText', {}).get('runs', []) and [v['detailedMetadataSnippets'][0]['snippetText']] or []),
        })
    rec = {'query': query, 'sp': sp, 'url': url, 'collected_at': datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), 'results': out}
    json.dump(rec, open(cp, 'w'), indent=1)
    return rec

def _ytdlp(args, timeout=300):
    cmd = [sys.executable, '-m', 'yt_dlp', '--no-warnings', '--quiet'] + args
    _pace()
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    if r.returncode != 0 and not r.stdout.strip():
        raise RuntimeError(r.stderr.strip()[-400:])
    return r.stdout

def channel_listing(handle_or_url, refresh=False):
    url = handle_or_url if handle_or_url.startswith('http') else f'https://www.youtube.com/{handle_or_url}'
    if not url.rstrip('/').endswith('/videos'): url = url.rstrip('/') + '/videos'
    cp = _cache_path('channel', url)
    if os.path.exists(cp) and not refresh: return json.load(open(cp))
    out = _ytdlp(['--flat-playlist', '--playlist-items', '1:300', '--dump-single-json', url], timeout=600)
    d = json.loads(out)
    rec = {
        'channel_name': d.get('channel') or d.get('uploader'), 'channel_id': d.get('channel_id'),
        'channel_url': d.get('channel_url') or url, 'handle_url': url,
        'subscriber_count': d.get('channel_follower_count'), 'description': d.get('description'),
        'video_count_listed': len(d.get('entries', [])), 'listing_cap': 300,
        'collected_at': datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        'videos': [{'video_id': e.get('id'), 'title': e.get('title'), 'view_count': e.get('view_count'),
                    'duration_s': e.get('duration'), 'url': f"https://www.youtube.com/watch?v={e.get('id')}"} for e in d.get('entries', [])],
    }
    json.dump(rec, open(cp, 'w'), indent=1)
    return rec

def video_metadata(video_id, refresh=False):
    cp = _cache_path('video', video_id)
    if os.path.exists(cp) and not refresh: return json.load(open(cp))
    out = _ytdlp(['--skip-download', '--ignore-no-formats-error', '--dump-single-json',
                  '--extractor-args', 'youtube:player_client=mweb', f'https://www.youtube.com/watch?v={video_id}'])
    d = json.loads(out)
    rec = {
        'video_id': video_id, 'url': f'https://www.youtube.com/watch?v={video_id}', 'title': d.get('title'),
        'channel_name': d.get('channel') or d.get('uploader'), 'channel_id': d.get('channel_id'), 'channel_url': d.get('channel_url'),
        'channel_subscribers_at_collection': d.get('channel_follower_count'),
        'view_count': d.get('view_count'), 'like_count': d.get('like_count'), 'comment_count': d.get('comment_count'),
        'upload_date': d.get('upload_date'), 'duration_s': d.get('duration'), 'description': d.get('description'),
        'tags': d.get('tags') or [], 'categories': d.get('categories') or [], 'chapters': d.get('chapters'),
        'thumbnail_url': d.get('thumbnail'), 'collected_at': datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        'source': 'yt-dlp mweb player client (public)',
    }
    json.dump(rec, open(cp, 'w'), indent=1)
    return rec

def thumbnail(video_id, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, f'{video_id}.jpg')
    if os.path.exists(path): return path
    for name in ('maxresdefault', 'hqdefault'):
        try:
            _pace()
            req = urllib.request.Request(f'https://i.ytimg.com/vi/{video_id}/{name}.jpg', headers={'User-Agent': UA})
            data = urllib.request.urlopen(req, timeout=30).read()
            if len(data) > 2000:
                open(path, 'wb').write(data); return path
        except Exception: pass
    return None

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('cmd'); ap.add_argument('arg'); ap.add_argument('extra', nargs='?'); ap.add_argument('--sp'); ap.add_argument('--refresh', action='store_true')
    a = ap.parse_args()
    if a.cmd == 'search': print(json.dumps(search(a.arg, SP.get(a.sp, a.sp), a.refresh), indent=1))
    elif a.cmd == 'channel': r = channel_listing(a.arg, a.refresh); print(json.dumps({k: v for k, v in r.items() if k != 'videos'}, indent=1)); print(len(r['videos']), 'videos')
    elif a.cmd == 'video': print(json.dumps(video_metadata(a.arg, a.refresh), indent=1)[:3000])
    elif a.cmd == 'videos':
        ids = [l.strip() for l in open(a.arg) if l.strip()]
        for i, vid in enumerate(ids):
            try: r = video_metadata(vid, a.refresh); print(f'{i+1}/{len(ids)} {vid} views={r["view_count"]} likes={r["like_count"]} {r["title"][:60]}', flush=True)
            except Exception as e: print(f'{i+1}/{len(ids)} {vid} ERROR {e}', flush=True)
    elif a.cmd == 'thumbs':
        ids = [l.strip() for l in open(a.arg) if l.strip()]
        for vid in ids: print(vid, thumbnail(vid, a.extra), flush=True)
