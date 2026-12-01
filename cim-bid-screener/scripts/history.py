#!/usr/bin/env python3
"""Past bids: win rates and context for new invites.

Context only: this never changes a screening suggestion. screen.py adds a
"History" line to each invite when it's given --history.

Usage:
  python3 history.py summary bid-history.csv [--by gc|segment|state|award|size|year] [--gcs gc-list.csv]

The history file is a .csv or .xlsx with one row per past bid. Columns (only GC and Outcome are required):
  Project, GC, Segment, State, Award basis, Bid date, Our price, Outcome, Why
Outcome is Won, Lost, Declined or Pending ("Status" works as the column name too, and
"Not bid" counts as Declined), so estimates-index.csv can be used as a history file.
"""
import argparse, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from screen import norm, read_table, load_gcs, match_gc, state_of  # noqa: E402

MIN_SAMPLE = 3   # fewer decided bids than this is called a small sample


def size_band(v):
    """Same bands as the Bid Screener's calculator."""
    if not v:
        return ''
    if v >= 1e6:
        return 'Mega ($1M+)'
    if v > 750e3:
        return '$750K-$1M'
    if v >= 500e3:
        return 'Large ($500K-$750K)'
    if v >= 250e3:
        return 'Medium ($250K-$500K)'
    if v >= 100e3:
        return 'Small ($100K-$250K)'
    return 'Mini (under $100K)'


def num(v):
    try:
        return float(re.sub(r'[$,\s]', '', str(v or '')) or 0)
    except ValueError:
        return 0.0


def outcome_of(v):
    t = str(v or '').strip().lower()
    if t.startswith('won') or t == 'win' or t == 'awarded':
        return 'Won'
    if t.startswith('lost') or t == 'loss':
        return 'Lost'
    if t in ('declined', 'decline', 'not bid', 'no bid', 'passed', 'did not bid'):
        return 'Declined'
    return 'Pending'


def load_history(path):
    rows = read_table(path)
    h = next((i for i, r in enumerate(rows) if any(re.match(r'^(gc|gc name|general contractor)$', c.strip(), re.I) for c in r)), -1)
    if h < 0:
        sys.exit('Bid history: no "GC" column found. Use the bid history template.')
    hdr = [c.strip().lower() for c in rows[h]]

    def col(rx):
        return next((i for i, c in enumerate(hdr) if re.search(rx, c)), -1)

    ix = {'project': col(r'^project'), 'gc': col(r'^(gc|gc name|general contractor)$'), 'segment': col(r'segment'),
          'state': col(r'^state$'), 'location': col(r'location|address'), 'award': col(r'award'),
          'date': col(r'date'), 'price': col(r'our price|price|amount|total'), 'outcome': col(r'outcome|status|result'),
          'why': col(r'why|reason|note')}
    out = []
    for r in rows[h + 1:]:
        get = lambda k: str(r[ix[k]]).strip() if 0 <= ix[k] < len(r) and r[ix[k]] is not None else ''
        if not get('gc'):
            continue
        st = get('state').upper()[:2] or state_of(get('location'))
        out.append({'project': get('project'), 'gc': get('gc'), 'segment': get('segment'), 'state': st,
                    'award': get('award'), 'year': get('date')[:4], 'size': size_band(num(get('price'))),
                    'outcome': outcome_of(get('outcome')), 'why': get('why')})
    return out


def tally(rows):
    won = sum(r['outcome'] == 'Won' for r in rows)
    lost = sum(r['outcome'] == 'Lost' for r in rows)
    declined = sum(r['outcome'] == 'Declined' for r in rows)
    decided = won + lost
    return {'bids': len(rows), 'won': won, 'lost': lost, 'declined': declined,
            'win_rate': round(won / decided * 100) if decided else None,
            'small_sample': decided < MIN_SAMPLE}


def rate_text(t):
    if not t['won'] + t['lost']:
        return f"{t['bids']} past bid{'s' if t['bids'] != 1 else ''}, none won or lost yet" + (f" ({t['declined']} declined)" if t['declined'] else '')
    s = f"won {t['won']} of {t['won'] + t['lost']} ({t['win_rate']}%)"
    if t['declined']:
        s += f", declined {t['declined']}"
    if t['small_sample']:
        s += ', small sample'
    return s


def gc_key(name, gcs):
    """The GC list's name when the GC is on it, so 'FRC' and 'Front Range Constructors' count together."""
    m = match_gc({'gcText': name}, gcs) if gcs else None
    return norm(m['name'] if m else name)


def context_for(inv, history, gcs, gc_name):
    """Short history line for one invite. Returns '' when there's nothing to say."""
    parts = []
    key = gc_key(gc_name or inv.get('gcText'), gcs)
    same_gc = [r for r in history if gc_key(r['gc'], gcs) == key] if key else []
    if same_gc:
        last = next((r for r in reversed(same_gc) if r['why']), None)
        parts.append(f"With {gc_name or inv.get('gcText')}: {rate_text(tally(same_gc))}" + (f" (last note: \"{last['why']}\")" if last else ''))
    else:
        parts.append(f"No past bids with {gc_name or inv.get('gcText') or 'this GC'}")
    for label, field, val in (('segment', 'segment', inv.get('segment')), ('award', 'award', inv.get('award')),
                              ('state', 'state', state_of(inv.get('location')))):
        if not val:
            continue
        rows = [r for r in history if r[field].lower() == str(val).lower()]
        t = tally(rows)
        if t['won'] + t['lost']:
            parts.append(f"{val}: {rate_text(t)}")
    return '; '.join(parts)


def tier_hints(history, gcs):
    """GCs whose results don't fit their tier. Suggestions for a person to review, never applied."""
    hints = []
    groups = {}
    for r in history:
        groups.setdefault(gc_key(r['gc'], gcs), []).append(r)
    for key, rows in groups.items():
        t = tally(rows)
        if t['small_sample']:
            continue
        m = match_gc({'gcText': rows[0]['gc']}, gcs) if gcs else None
        tier = (m['tier'] or 'No tier') if m else 'Not on GC list'
        name = m['name'] if m else rows[0]['gc']
        if t['win_rate'] >= 60 and tier in ('Low', 'Watch', 'No tier', 'Not on GC list'):
            hints.append(f"{name} is {tier} but CIM {rate_text(t)}: consider a higher tier.")
        elif t['win_rate'] <= 20 and tier in ('Top', 'Mid'):
            hints.append(f"{name} is {tier} but CIM {rate_text(t)}: worth asking why.")
    return hints


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('command', choices=['summary'])
    ap.add_argument('history')
    ap.add_argument('--by', choices=['gc', 'segment', 'state', 'award', 'size', 'year'], default='gc')
    ap.add_argument('--gcs', help='GC list, to group other names together and check tiers')
    a = ap.parse_args()
    history = load_history(a.history)
    gcs = load_gcs(a.gcs)[0] if a.gcs and os.path.exists(a.gcs) else []
    groups = {}
    for r in history:
        k = gc_key(r['gc'], gcs) if a.by == 'gc' else (r[a.by] or '(blank)')
        groups.setdefault(k, []).append(r)
    rows = []
    for k, rs in groups.items():
        label = rs[0]['gc'] if a.by == 'gc' else k
        if a.by == 'gc' and gcs:
            m = match_gc({'gcText': rs[0]['gc']}, gcs)
            label = m['name'] if m else label
        rows.append(dict(group=label, **tally(rs), why_notes=[r['why'] for r in rs if r['why']][-5:]))
    rows.sort(key=lambda x: (-x['bids'], x['group']))
    print(json.dumps({'total': tally(history), 'by': a.by, 'groups': rows,
                      'tier_hints': tier_hints(history, gcs) if gcs else [],
                      'note': f'Win rate is won / (won + lost). Groups with fewer than {MIN_SAMPLE} won-or-lost bids are marked small_sample.'},
                     indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
