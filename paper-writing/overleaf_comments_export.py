"""Export an Overleaf project's review comments and tracked changes, and compare two exports.

Python version of overleaf_comments_export.js, so it runs from a terminal instead of the
browser console. Same read-only endpoints the Overleaf editor uses:
/project/<id>/threads, /project/<id>/ranges and /Project/<id>/doc/<doc>/download.

Export (writes <name>_review_<YYYY-MM-DD_HHMM>.md and .json into --out):

    python -X utf8 paper-writing/overleaf_comments_export.py https://www.overleaf.com/project/<id>

    --author steinme   keep only one reviewer (fragment of first name, last name or email);
                       default '' keeps everyone. The .json always keeps everyone.
    --name Closedloop_edit   name used in the file names and the title.
    --out paper/_overleaf_exports   output folder (gitignored: the exports hold co-authors' comments).

Sign-in: the script needs your Overleaf session cookie. In the browser, on overleaf.com:
F12 -> Application (Chrome/Edge) or Storage (Firefox) -> Cookies -> https://www.overleaf.com
-> copy the value of `overleaf_session2`. Either set it first
(PowerShell: $env:OVERLEAF_SESSION = "<value>") or paste it at the hidden prompt.
The cookie is sent only to the Overleaf host and is never written to disk or printed.

Compare a before and an after export (e.g. around a GitHub -> Overleaf pull):

    python -X utf8 paper-writing/overleaf_comments_export.py --compare OLD.json NEW.json

It lists comment threads and tracked changes that disappeared, appeared, or whose anchor
text, file or line moved. Line numbers are in Overleaf's current text, with tracked
insertions present and tracked deletions absent.
"""
import argparse
import datetime as dt
import getpass
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request


def _get(host, path, cookie):
    req = urllib.request.Request(
        host + path,
        headers={
            'Cookie': f'overleaf_session2={cookie}',
            'Accept': 'application/json, text/plain, */*',
            'User-Agent': 'Mozilla/5.0 (overleaf-comments-export)',
        },
    )
    try:
        r = urllib.request.urlopen(req, timeout=60)
    except urllib.error.HTTPError as e:
        hint = ' (session cookie missing or expired?)' if e.code in (401, 403) else ''
        sys.exit(f'{path} -> HTTP {e.code}{hint}')
    if '/login' in r.geturl():
        sys.exit('Overleaf redirected to the login page: the session cookie is missing or expired.')
    return r


def _name(u):
    if not u:
        return '?'
    n = f"{u.get('first_name') or ''} {u.get('last_name') or ''}".strip()
    return n or u.get('email') or '?'


def _matches(u, author):
    if not author:
        return True
    u = u or {}
    return author.lower() in ' '.join(str(u.get(k) or '') for k in ('first_name', 'last_name', 'email')).lower()


def _stamp(ts):
    if isinstance(ts, (int, float)):
        t = dt.datetime.fromtimestamp(ts / 1000, dt.timezone.utc)
    else:
        t = dt.datetime.fromisoformat(str(ts).replace('Z', '+00:00'))
    return t.strftime('%Y-%m-%d %H:%M UTC')


def _quote(s):
    return '\n'.join('> ' + l for l in (s or '').split('\n'))


def _line_of(text_u16, p):
    # Overleaf positions count UTF-16 code units, as JavaScript strings do.
    return text_u16[: 2 * p].decode('utf-16-le', errors='ignore').count('\n') + 1


def fetch(host, pid, cookie):
    """Return the raw export: every comment thread and tracked change, all reviewers."""
    threads = json.load(_get(host, f'/project/{pid}/threads', cookie))
    ranges = json.load(_get(host, f'/project/{pid}/ranges', cookie))

    users = {}  # tracked changes carry only a user id; names come from the threads
    for th in threads.values():
        for m in th.get('messages') or []:
            if m.get('user'):
                users[m.get('user_id') or m['user'].get('id')] = m['user']

    comments, changes = [], []
    for d in ranges:
        rc = d.get('ranges') or {}
        if not rc.get('comments') and not rc.get('changes'):
            continue
        r = _get(host, f"/Project/{pid}/doc/{d['id']}/download", cookie)
        m = re.search(r'filename\*?=(?:UTF-8\'\')?"?([^";]+)"?', r.headers.get('content-disposition') or '', re.I)
        fname = urllib.parse.unquote(m.group(1)) if m else d['id']
        text = r.read().decode('utf-8')
        u16 = text.encode('utf-16-le')
        lines = text.split('\n')

        for c in rc.get('comments') or []:
            th = threads.get(c['op']['t'])
            if not th or not th.get('messages'):
                continue
            comments.append({
                'id': c['op']['t'], 'file': fname, 'line': _line_of(u16, c['op']['p']),
                'anchor': c['op'].get('c', ''), 'resolved': bool(th.get('resolved')),
                'msgs': [{'user': m.get('user'), 'content': m.get('content', ''), 'timestamp': m.get('timestamp')}
                         for m in th['messages']],
            })
        for ch in rc.get('changes') or []:
            md_ = ch.get('metadata') or {}
            line = _line_of(u16, ch['op']['p'])
            ins = 'i' in ch['op']
            changes.append({
                'id': ch.get('id'), 'file': fname, 'line': line,
                'now': lines[line - 1] if line - 1 < len(lines) else '',
                'user': users.get(md_.get('user_id')), 'ts': md_.get('ts'),
                'kind': 'inserted' if ins else 'deleted', 'text': ch['op']['i'] if ins else ch['op'].get('d', ''),
            })

    key = lambda x: (x['file'], x['line'])
    comments.sort(key=key)
    changes.sort(key=key)
    return {'project_id': pid, 'host': host, 'exported': dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds'),
            'comments': comments, 'changes': changes}


def to_markdown(raw, name, author):
    """Same layout as the console snippet's export."""
    comments = [c for c in raw['comments'] if _matches(c['msgs'][0]['user'], author)]
    changes = [c for c in raw['changes'] if _matches(c['user'], author)] if author else raw['changes']
    filt = ', reviewer filter "%s"' % author if author else ''
    md = [f'# Overleaf review export: {name}', '',
          f"Exported {raw['exported'][:10]}{filt}. "
          f'{len(comments)} comment threads, {len(changes)} tracked changes.', '', '## Comments', '']
    for k, c in enumerate(comments, 1):
        md += [f"### C{k} · {c['file']}:{c['line']}{' · RESOLVED' if c['resolved'] else ''}", '', _quote(c['anchor']), '']
        md += [f"- **{_name(m['user'])}** ({_stamp(m['timestamp'])}): {m['content']}" for m in c['msgs']]
        md.append('')
    md += ['## Tracked changes, grouped by line', '']
    key = ''
    for ch in changes:
        k = f"{ch['file']}:{ch['line']}"
        if k != key:
            key = k
            md += ['', f'### {k}', '', 'Line now (insertions applied, deletions removed):', '', _quote(ch['now']), '']
        md.append(f"- {ch['kind']} by {_name(ch['user'])}: `{ch['text'].replace('`', chr(39))}`")
    return '\n'.join(md) + '\n', len(comments), len(changes)


def compare(old_path, new_path):
    old = json.load(open(old_path, encoding='utf-8'))
    new = json.load(open(new_path, encoding='utf-8'))
    out = [f"Compare {old_path} ({old['exported']}) -> {new_path} ({new['exported']})", '']

    for kind in ('comments', 'changes'):
        o = {x['id']: x for x in old[kind]}
        n = {x['id']: x for x in new[kind]}
        gone = [o[i] for i in o if i not in n]
        added = [n[i] for i in n if i not in o]
        moved = []
        for i in o.keys() & n.keys():
            a, b = o[i], n[i]
            f = 'anchor' if kind == 'comments' else 'text'
            if a[f] != b[f] or a['file'] != b['file']:
                moved.append((a, b, 'text changed'))
            elif a['line'] != b['line']:
                moved.append((a, b, 'line moved'))
        out.append(f'{kind}: {len(o)} before, {len(n)} after; {len(gone)} gone, {len(added)} new, '
                   f'{len(moved)} changed or moved')
        for x in gone:
            who = _name(x['msgs'][0]['user']) if kind == 'comments' else _name(x['user'])
            what = x['anchor'] if kind == 'comments' else f"{x['kind']} {x['text']!r}"
            out.append(f"  GONE  {x['file']}:{x['line']}  {who}: {what[:100]!r}")
        for a, b, why in sorted(moved, key=lambda t: (t[0]['file'], t[0]['line'])):
            f = 'anchor' if kind == 'comments' else 'text'
            out.append(f"  {why.upper():12s} {a['file']}:{a['line']} -> {b['file']}:{b['line']}"
                       + (f"  {a[f][:60]!r} -> {b[f][:60]!r}" if why == 'text changed' else ''))
        for x in added:
            out.append(f"  NEW   {x['file']}:{x['line']}")
        out.append('')
    ores = sum(c['resolved'] for c in old['comments'])
    nres = sum(c['resolved'] for c in new['comments'])
    out.append(f'resolved threads: {ores} before, {nres} after')
    print('\n'.join(out))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('project', nargs='?', help='Overleaf project URL or 24-character project id')
    ap.add_argument('--author', default='', help="reviewer filter for the .md, e.g. 'steinme' for Nick")
    ap.add_argument('--name', default='Closedloop_edit')
    ap.add_argument('--out', default=os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'paper', '_overleaf_exports'))
    ap.add_argument('--host', default='https://www.overleaf.com')
    ap.add_argument('--compare', nargs=2, metavar=('OLD.json', 'NEW.json'))
    a = ap.parse_args()

    if a.compare:
        return compare(*a.compare)
    if not a.project:
        ap.error('give the Overleaf project URL (or id), or --compare OLD.json NEW.json')
    m = re.search(r'([0-9a-f]{24})', a.project)
    if not m:
        ap.error('no 24-character project id in ' + a.project)
    pid = m.group(1)

    cookie = os.environ.get('OVERLEAF_SESSION') or getpass.getpass('overleaf_session2 cookie (hidden): ')
    cookie = cookie.strip()
    if not cookie:
        sys.exit('no cookie given')

    raw = fetch(a.host.rstrip('/'), pid, cookie)
    md, nc, nch = to_markdown(raw, a.name, a.author)
    os.makedirs(a.out, exist_ok=True)
    stem = os.path.join(os.path.abspath(a.out), f"{a.name}_review_{dt.datetime.now().strftime('%Y-%m-%d_%H%M')}")
    open(stem + '.md', 'w', encoding='utf-8').write(md)
    json.dump(raw, open(stem + '.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f"{nc} comment threads, {nch} tracked changes{f' by {a.author!r}' if a.author else ''} "
          f"(all reviewers: {len(raw['comments'])} threads, {len(raw['changes'])} changes)")
    print('wrote', stem + '.md')
    print('wrote', stem + '.json')


if __name__ == '__main__':
    main()
