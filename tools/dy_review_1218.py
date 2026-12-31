# -*- coding: utf-8 -*-
"""Read-only creator-center work list, including cursor pagination; no evaluation."""
import json, os, sys, datetime as dt
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROFILE = os.path.join(ROOT, '.auth-edge')
URL = 'https://creator.douyin.com/creator-micro/content/manage'
EDGE = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
batches = []
def on_response(resp):
    if '/janus/douyin/creator/pc/work_list' in resp.url:
        try:
            d = resp.json()
            if isinstance(d, dict): batches.append(d)
        except Exception:
            pass
with sync_playwright() as p:
    ctx = p.chromium.launch_persistent_context(PROFILE, executable_path=EDGE, headless=True, viewport={'width':1600,'height':1000})
    try:
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        page.on('response', on_response)
        page.goto(URL, wait_until='domcontentloaded', timeout=60000)
        page.wait_for_timeout(5500)
        for _ in range(40):
            page.mouse.move(800, 600)
            page.mouse.wheel(0, 2600)
            page.wait_for_timeout(1500)
            if batches and ((batches[-1].get('has_more') is False) or len({str(i.get('aweme_id')) for b in batches for i in (b.get('aweme_list') or [])}) >= 45):
                break
        # Deduplicate, retaining freshest data for repeated IDs.
        byid = {}
        for b in batches:
            for it in b.get('aweme_list') or []:
                if isinstance(it, dict):
                    byid[str(it.get('aweme_id') or '')] = it
        rows = []
        for aid, it in byid.items():
            st = it.get('statistics') or {}
            ts = it.get('create_time') or 0
            rows.append({'title': (it.get('desc') or '').strip(), 'aweme_id': aid, 'date': dt.datetime.fromtimestamp(ts).strftime('%Y-%m-%d') if ts else '', 'is_video': not bool(it.get('images')), 'play': st.get('play_count',0), 'like': st.get('digg_count',0), 'comment': st.get('comment_count',0), 'share': st.get('share_count',0), 'collect': st.get('collect_count',0)})
        out = os.path.join(ROOT, 'data', 'douyin', 'dy_works_2026-12-18.json')
        with open(out, 'w', encoding='utf-8') as f: json.dump(rows, f, ensure_ascii=False, indent=1)
        print('API batches', len(batches), 'total', (batches[0].get('total') if batches else None), 'runs', len(rows), 'pages', [len(b.get('aweme_list') or []) for b in batches], 'last_cursor', batches[-1].get('cursor') if batches else None)
    finally:
        ctx.close()


