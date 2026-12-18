#!/usr/bin/env python3
"""Collect publicly indexed news metadata; no full text or social profiles."""
import datetime as dt
import email.utils
import hashlib
import json
import os
import pathlib
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUTPUT = ROOT / 'data' / 'news.json'
QUERIES = ['"龍華科技大學"', '"龍華科大"']
TERMS = ('龍華科技大學', '龍華科大')
ALERT = ('事故', '意外', '爭議', '詐騙', '霸凌', '性騷', '火警', '受傷', '死亡', '停課', '申訴', '抗議', '調查', '違法')

def parse_feed(payload):
    tree = ET.fromstring(payload)
    results = []
    for item in tree.findall('./channel/item'):
        title = (item.findtext('title') or '').strip()
        if not title or not any(term in title for term in TERMS):
            continue
        link = (item.findtext('link') or '').strip()
        if urllib.parse.urlparse(link).scheme not in ('http', 'https'):
            continue
        date = item.findtext('pubDate') or ''
        try:
            date = email.utils.parsedate_to_datetime(date).isoformat()
        except (TypeError, ValueError, OverflowError):
            date = ''
        source = (item.findtext('source') or '').strip()
        hits = [word for word in ALERT if word in title]
        results.append({'id': hashlib.sha256(link.encode()).hexdigest()[:20], 'title': title,
                        'url': link, 'source': source or 'Google 新聞索引', 'published_at': date,
                        'flag': '待人工確認' if hits else '一般', 'matched_terms': hits})
    return results

def collect():
    results, failures = {}, []
    for query in QUERIES:
        url = 'https://news.google.com/rss/search?' + urllib.parse.urlencode({'q': query, 'hl': 'zh-TW', 'gl': 'TW', 'ceid': 'TW:zh-Hant'})
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'LHUObserve/1.0 (public news RSS reader)'})
            with urllib.request.urlopen(req, timeout=25) as response:
                data = response.read(2_000_001)
            if len(data) > 2_000_000:
                raise ValueError('RSS response too large')
            for item in parse_feed(data):
                results[item['id']] = item
        except urllib.error.HTTPError as exc:
            failures.append(f'{query}: HTTP {exc.code} {exc.reason}')
        except Exception as exc:
            failures.append(f'{query}: {type(exc).__name__}: {exc}')
    if failures:
        # Never replace the previous successful snapshot with incomplete results.
        raise RuntimeError('; '.join(failures))
    return sorted(results.values(), key=lambda x: x['published_at'], reverse=True)

def main():
    items = collect()
    document = {'updated_at': dt.datetime.now(dt.timezone.utc).isoformat(), 'source': 'Google 新聞 RSS 搜尋',
                'queries': QUERIES, 'items': items}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    temp = OUTPUT.with_suffix('.tmp')
    temp.write_text(json.dumps(document, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    os.replace(temp, OUTPUT)
    print(f'Updated {len(items)} articles')

if __name__ == '__main__':
    try:
        main()
    except Exception as exc:
        print(f'更新失敗，保留舊資料：{exc}', file=sys.stderr)
        sys.exit(1)
