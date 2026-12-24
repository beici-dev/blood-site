#!/usr/bin/env python3
"""Refresh data/repos.json from GitHub (read-only `gh api`, no credentials read or printed).

Writes the same `repos` schema used by beici-dev.github.io plus explicit
`repo_count` and `latest_push_date` (UTC+8 / Asia-Shanghai calendar date) so the
Blood static site generator can display traceable, current activity numbers.
"""
from __future__ import annotations
import datetime, json, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'data' / 'repos.json'

r = subprocess.run(['gh', 'api', 'user/repos?per_page=100&affiliation=owner'],
                   capture_output=True, text=True, encoding='utf-8')
if r.returncode != 0:
    raise SystemExit('gh api failed: ' + r.stderr.strip()[:300])
items = json.loads(r.stdout)

# Same selection as the original site's sync script: public, non-fork repositories.
repos = {}
for it in items:
    if it.get('visibility') != 'public' or it.get('fork'):
        continue
    name = it['name']
    repos[name] = {
        'full_name': it.get('full_name', f'beici-dev/{name}'),
        'description': it.get('description') or '',
        'html_url': it.get('html_url', ''),
        'language': it.get('language') or '',
        'topics': it.get('topics') or [],
        'stars': it.get('stargazers_count', 0),
        'forks': it.get('forks_count', 0),
        'open_issues': it.get('open_issues_count', 0),
        'license': (it.get('license') or {}).get('spdx_id') or '',
        'pushed_at': it.get('pushed_at') or '',
        'archived': bool(it.get('archived', False)),
    }

pushed = [v['pushed_at'] for v in repos.values() if v['pushed_at']]
latest_utc = max(pushed) if pushed else ''
tz = datetime.timezone(datetime.timedelta(hours=8))
latest_local = datetime.datetime.fromisoformat(latest_utc.replace('Z', '+00:00')).astimezone(tz).date().isoformat() if latest_utc else ''
payload = {
    'synced_at': datetime.datetime.now(tz).isoformat(timespec='seconds'),
    'repo_count': len(repos),
    'latest_push_date': latest_local,
    'repos': dict(sorted(repos.items())),
}
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + '\n', 'utf-8')
print(f'wrote {OUT}: {payload["repo_count"]} public non-fork repos, latest push {latest_local}')
