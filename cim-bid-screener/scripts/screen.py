#!/usr/bin/env python3
"""Screen bid invites against the CIM GC list.

Same rules as screen() and flagsFor() in the Bid Screener web app (index.html).

Usage:
  python3 screen.py invites.json --gcs gc-list.csv [--history bid-history.csv] [--settings settings.json] [--today YYYY-MM-DD] [--json]

invites.json is a list of invite objects (see SKILL.md for the fields).
The GC list is a .csv or .xlsx with columns: GC name, Tier, Other names, Email domains, Notes
(optional: Why, Trend, Open question). Other names are separated by ";".
"""
import argparse, csv, json, os, re, sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_SETTINGS_PATH = os.path.join(HERE, '..', 'reference', 'settings.json')
DEFAULT_GCS_PATH = os.path.join(HERE, '..', 'reference', 'gc-list.csv')

REC = {
    'decline': 'Suggest decline',
    'review': 'Suggest bid review',
    'look': 'You decide',
    'not': 'Not a bid invite',
}

# ---------- GC matching: full names only, punctuation and endings ignored ----------
ENDINGS = {'inc', 'llc', 'co', 'company', 'companies', 'construction', 'constructors', 'corp',
           'corporation', 'the', 'ltd', 'group', 'general', 'contractors', 'builders'}


def norm(s):
    s = str(s or '').lower()
    s = re.sub(r'\(.*?\)', ' ', s)
    s = s.replace('&', ' and ')
    s = re.sub(r'[^a-z0-9 ]+', ' ', s)
    words = [w for w in s.split() if w]
    out, run = [], False
    for w in words:
        if len(w) == 1 and run:
            out[-1] += w          # "B. W. Smith" -> "bw smith"
        else:
            out.append(w)
        run = len(w) == 1
    while len(out) > 1 and out[-1] in ENDINGS:
        out.pop()
    while len(out) > 1 and out[0] == 'the':
        out.pop(0)
    return ' '.join(out)


def norm_tier(v):
    t = re.sub(r'[^a-z ]', '', str(v or '').strip().lower())
    if not t:
        return ''
    if re.match(r'^(do not bid|dnb|no bid|dont bid|do not)', t):
        return 'Do Not Bid'
    for x in ('Top', 'Mid', 'Low', 'Watch'):
        if t.startswith(x.lower()):
            return x
    if re.match(r'^(high|a|tier 1|1)$', t):
        return 'Top'
    if re.match(r'^(medium|b|tier 2|2)$', t):
        return 'Mid'
    if re.match(r'^(c|tier 3|3)$', t):
        return 'Low'
    return None


def read_table(path):
    """Rows of a .csv or .xlsx file as lists of strings."""
    if path.lower().endswith(('.xlsx', '.xlsm')):
        import openpyxl
        wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
        ws = wb.worksheets[0]
        return [['' if c is None else str(c) for c in r] for r in ws.iter_rows(values_only=True)]
    with open(path, newline='', encoding='utf-8-sig') as f:
        return list(csv.reader(f))


def load_gcs(path):
    rows = read_table(path)
    name_re = re.compile(r'^(gc|gc name|name|general contractor|contractor|company)$', re.I)
    h = next((i for i, r in enumerate(rows) if any(name_re.match(c.strip()) for c in r)), -1)
    if h < 0:
        sys.exit('GC list: no column called "GC name". Use the GC list template.')
    hdr = [c.strip().lower() for c in rows[h]]

    def col(rx):
        return next((i for i, c in enumerate(hdr) if re.search(rx, c)), -1)

    ix = {'name': next(i for i, c in enumerate(hdr) if name_re.match(c)),
          'tier': col(r'tier|rank|status'), 'aka': col(r'other name|aka|also|alias'),
          'domains': col(r'domain|email'), 'notes': col(r'note'), 'why': col(r'why|reason'),
          'trend': col(r'trend'), 'check': col(r'question|check')}
    gcs, bad = [], []
    for r in rows[h + 1:]:
        get = lambda k: r[ix[k]].strip() if ix[k] >= 0 and ix[k] < len(r) else ''
        name = get('name')
        if not name:
            continue
        tier = norm_tier(get('tier'))
        if tier is None:
            bad.append(f'{name} ("{get("tier")}")')
            tier = ''
        gcs.append({'name': name, 'tier': tier, 'aka': get('aka'), 'domains': get('domains'),
                    'notes': get('notes'), 'why': get('why'), 'trend': get('trend'), 'check': get('check')})
    return gcs, bad


def match_gc(inv, gcs):
    target = norm(inv.get('gcText'))
    email = str(inv.get('contactEmail') or '')
    dom = email.split('@')[1].lower() if '@' in email else ''
    for g in gcs:
        names = [n for n in (norm(x) for x in [g['name']] + str(g.get('aka') or '').split(';')) if n]
        if target and target in names:
            return g
        if dom and dom in re.split(r'[;,\s]+', str(g.get('domains') or '').lower()):
            return g
    return None


# ---------- Dates and text helpers ----------
def day_num(d):
    try:
        return date.fromisoformat(str(d)[:10]).toordinal()
    except ValueError:
        return None


def state_of(loc):
    m = re.search(r',\s*([A-Z]{2})\b(?:\s*\d{5})?', str(loc or ''))
    return m.group(1) if m else ''


def base_project(p):
    s = str(p or '').split(':')[0]
    s = re.sub(r'^(bid invite|cd bid|invite to bid)\s*[-:]?\s*', '', s, flags=re.I)
    s = re.sub(r'invitation to bid.*$', '', s, flags=re.I)
    s = re.sub(r'\b(project|100% ?cds?|for award)\b.*$', '', s, flags=re.I)
    return norm(s)


def is_new(inv):
    return not inv.get('emailType') or inv.get('emailType') == 'New invite'


# ---------- The rule ----------
def screen(inv, gcs, st):
    m = match_gc(inv, gcs)
    tier = (m['tier'] or 'No tier') if m else 'No match'
    gc_text = inv.get('gcText') or 'Unknown GC'
    if not is_new(inv):
        rec, why = 'not', f"{inv['emailType']}, not a new invitation."
    elif not gcs:
        rec, why = 'look', 'The GC list is empty, so there is nothing to compare this GC to yet.'
    elif tier in ('Top', 'Mid'):
        rec, why = 'review', f"{m['name']} is {tier} tier, so every project goes to bid review."
    elif tier == 'Do Not Bid':
        rec, why = 'decline', f"{m['name']} is on the Do Not Bid list."
    elif tier == 'Low':
        rec, why = 'look', f"{m['name']} is Low tier: add only if scope and schedule align."
    elif tier == 'Watch':
        rec, why = 'look', f"{m['name']} is on the Watch list."
    elif tier == 'No tier':
        rec, why = 'look', f"{m['name']} is on the GC list without a tier."
    elif st.get('unlisted') == 'decline':
        rec, why = 'decline', f'"{gc_text}" is not on the GC list, and the rules say to suggest declining GCs that are not listed.'
    else:
        rec, why = 'look', f'"{gc_text}" is not on the GC list.'
    return {'rec': rec, 'tier': tier, 'gc': m, 'why': why}


def flags_for(inv, m, tier, st, others, gcs, today):
    f, out = st['flags'], []
    add = lambda t, warn=False: out.append({'t': t, 'warn': warn})
    if f.get('watch') and tier == 'Watch':
        add('Watch list')
    if f.get('check') and m and re.search(r'\?\s*$', m.get('check') or ''):
        add('Open question: ' + m['check'], True)
    if f.get('dueSoon') and inv.get('due') and inv.get('received'):
        a, b = day_num(inv['due']), day_num(inv['received'])
        if a is not None and b is not None and 0 <= a - b <= st['dueSoonDays']:
            add(f"Due within {st['dueSoonDays']} days", True)
    s = state_of(inv.get('location'))
    if f.get('outOfArea') and s and s not in st['homeStates']:
        add(f'Out of area ({s})', True)
    if f.get('dd') and re.search(r'\bDD\b', inv.get('stage') or inv.get('project') or ''):
        add('DD set: pricing may be budget-level')
    if f.get('hardBid') and inv.get('award') == 'Hard Bid':
        add('Hard bid (scores 0 on the calculator)')
    if f.get('noLink') and not inv.get('hasRfpLink'):
        add('No RFP or plans link')
    text = ' '.join(str(inv.get(k) or '') for k in ('project', 'package', 'description'))
    if f.get('award') and re.search(r'for award|award round|\bgmp\b|final pricing|\brebid\b', text, re.I):
        add('Award round or final pricing')
    if f.get('offPlatform') and inv.get('platform') == 'Direct email':
        add('Not on a bid platform: reply by email')
    if f.get('pastDue') and inv.get('due') and str(inv['due']) < today:
        add('Bid date has passed')
    if f.get('smallScope'):
        w = next((w for w in st.get('smallScopeWords', []) if w and w.lower() in text.lower()), None)
        if w:
            add(f'Possible small scope ("{w}")', True)
    if f.get('sameProject'):
        base = base_project(inv.get('project'))
        for o in others:
            if not base or base_project(o.get('project')) != base or not is_new(o):
                continue
            om = match_gc(o, gcs)
            add('Same project also invited by ' + (f"{om['name']} ({om['tier'] or 'no tier'})" if om else str(o.get('gcText'))))
    if f.get('busy') and inv.get('due'):
        n, busy_days = 0, st.get('busyDays', 3)
        for o in others:
            if not o.get('due') or not is_new(o):
                continue
            om = match_gc(o, gcs)
            if not om or om['tier'] not in ('Top', 'Mid', 'Low', 'Watch'):
                continue
            a, b = day_num(o['due']), day_num(inv['due'])
            if a is not None and b is not None and abs(a - b) <= busy_days:
                n += 1
        if n >= st.get('busyCount', 4):
            add(f'{n} other bids due within {busy_days} days: check estimating capacity')
    for x in inv.get('extraFlags') or []:
        if not any(o['t'] == x for o in out):
            add(x, bool(re.search('rebid', x, re.I)))
    return out


def load_settings(path):
    with open(path, encoding='utf-8') as fh:
        st = json.load(fh)
    return st


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('invites', help='JSON file: a list of invites (or one invite object)')
    ap.add_argument('--gcs', default=DEFAULT_GCS_PATH, help='GC list .csv or .xlsx (default: the one in reference/)')
    ap.add_argument('--settings', default=DEFAULT_SETTINGS_PATH)
    ap.add_argument('--today', default=date.today().isoformat())
    ap.add_argument('--history', help='past bids .csv or .xlsx: adds a History line (context only, never changes the suggestion)')
    ap.add_argument('--json', action='store_true', help='print JSON instead of a readable report')
    a = ap.parse_args()

    with open(a.invites, encoding='utf-8') as fh:
        invites = json.load(fh)
    if isinstance(invites, dict):
        invites = [invites]
    st = load_settings(a.settings)
    gcs, bad = load_gcs(a.gcs) if os.path.exists(a.gcs) else ([], [])
    history = None
    if a.history:
        import history as hist
        history = hist.load_history(a.history)

    results = []
    for i, inv in enumerate(invites):
        sc = screen(inv, gcs, st)
        others = invites[:i] + invites[i + 1:]
        flags = flags_for(inv, sc['gc'], sc['tier'], st, others, gcs, a.today)
        results.append({
            'project': inv.get('project') or '(no project name)',
            'gc': sc['gc']['name'] if sc['gc'] else (inv.get('gcText') or 'Unknown GC'),
            'tier': sc['tier'],
            'suggestion': REC[sc['rec']],
            'why': sc['why'],
            'bid_due': (inv.get('due') or 'Not stated') + (' ' + inv['dueTime'] if inv.get('dueTime') else ''),
            'location': inv.get('location') or '',
            'platform': inv.get('platform') or '',
            'warnings': [x['t'] for x in flags if x['warn']],
            'notes': [x['t'] for x in flags if not x['warn']],
        })
        if history is not None and is_new(inv):
            results[-1]['history'] = hist.context_for(inv, history, gcs, sc['gc']['name'] if sc['gc'] else inv.get('gcText'))

    if a.json:
        print(json.dumps({'gc_list_size': len(gcs), 'gc_list_problems': bad, 'invites': results}, indent=2))
        return
    if not gcs:
        print('NOTE: no GC list found, so every invite is "You decide".\n')
    if bad:
        print('NOTE: these GC list tiers were not understood and were treated as blank: ' + '; '.join(bad) + '\n')
    order = {'Suggest bid review': 0, 'You decide': 1, 'Suggest decline': 2, 'Not a bid invite': 3}
    for r in sorted(results, key=lambda r: (order[r['suggestion']], r['bid_due'])):
        print(f"## {r['project']}")
        print(f"- Suggestion: {r['suggestion']}")
        print(f"- Why: {r['why']}")
        print(f"- GC: {r['gc']} ({r['tier']}) | Bid due: {r['bid_due']} | {r['location']} | {r['platform']}")
        if r['warnings']:
            print('- Warnings: ' + '; '.join(r['warnings']))
        if r['notes']:
            print('- Notes: ' + '; '.join(r['notes']))
        if r.get('history'):
            print('- History (context only): ' + r['history'])
        print()


if __name__ == '__main__':
    main()
