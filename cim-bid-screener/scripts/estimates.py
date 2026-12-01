#!/usr/bin/env python3
"""Answer questions from past Innergy estimate exports.

Same logic as the "Ask a question" tools in the Bid Screener web app
(list_estimates, summarize_estimate_lines, room_costs).

Usage:
  python3 estimates.py list      PATHS... [--index estimates-index.csv]
  python3 estimates.py summarize PATHS... [filters] [--group-by FIELD]
  python3 estimates.py rooms     PATHS... [filters]

PATHS are Innergy estimate exports (.xlsx or .csv) or folders of them.
--index is an optional .csv with columns: File, Project, Segment, Status, Date, GC, Notes
(Status is one of Budget, Bid submitted, Won, Lost, Not bid; Date is YYYY-MM-DD).
Without it, the project name is the file name and the other fields are blank.

Filters: --estimate NAME (repeatable, part of the project name), --segment, --status,
--date-from, --date-to, --text WORD (repeatable, all must be in the item name),
--family (Plastic laminate, Solid surface, Quartz, Metal, Wood, Wood veneer, Glass),
--category, --uom (LF, SF, EA), --room-type (e.g. EXAM, NURSE STATION), --section.
group-by: material_family, category, uom, room_type, name, estimate, location, section.
"""
import argparse, csv, json, os, re, statistics, sys

COLS = ['section', 'location', 'name', 'count', 'qty', 'uom', 'draftHrs', 'fabHrs', 'installHrs',
        'draftCost', 'materialCost', 'fabCost', 'installCost', 'totalCost', 'margin',
        'draftPrice', 'fabPrice', 'installPrice', 'totalPrice']
FAMILY = {'PL': 'Plastic laminate', 'SS': 'Solid surface', 'QZ': 'Quartz', 'MB': 'Metal', 'WD': 'Wood',
          'WV': 'Wood veneer', 'SSM': 'Solid surface', 'GL': 'Glass'}


def cat_of(name):
    n = str(name or '').lower()
    rules = [
        (r'countertop|counter top|backsplash|splash', 'Countertops'),
        (r'window sill|\bsill\b', 'Window sills'),
        (r'panelsupport|panel support', 'Hardware and accessories'),
        (r'diewall|die wall', 'Die walls'),
        (r'soffit|panel|3form|textura|cladding|surround|wall cap', 'Panels, cladding and soffits'),
        (r'cabinet|casework|locker|shelving', 'Cabinets and casework'),
        (r'cut & add|cut and add|release time|allowance|contingency|escalation', 'Adjustments and allowances'),
        (r'bracket|lock|grommet|release|support|\bbase\b|hinge|pull', 'Hardware and accessories'),
    ]
    return next((c for rx, c in rules if re.search(rx, n)), 'Other')


def code_of(name):
    m = re.match(r'^([A-Z]{1,3})-\d+', str(name or ''))
    return m.group(0) if m else ''


def family_of(name):
    m = re.match(r'^([A-Z]{1,3})-\d+', str(name or ''))
    return FAMILY.get(m.group(1), m.group(1)) if m else ''


def room_type_of(loc):
    return re.sub(r'\s+', ' ', re.sub(r'^\s*\d+[A-Z]?\s+', '', str(loc or ''))).strip()


def read_table(path):
    if path.lower().endswith(('.xlsx', '.xlsm')):
        import openpyxl
        wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
        for ws in wb.worksheets:          # first sheet that looks like an estimate export
            rows = [list(r) for r in ws.iter_rows(values_only=True)]
            if find_header(rows) >= 0:
                return rows
        return []
    with open(path, newline='', encoding='utf-8-sig') as f:
        return list(csv.reader(f))


def find_header(rows):
    for i, r in enumerate(rows):
        cells = [str(c or '').strip() for c in (r or [])]
        if any(re.match(r'^name$', c, re.I) for c in cells) and any(re.search(r'grand total price', c, re.I) for c in cells):
            return i
    return -1


def num(v):
    try:
        return float(re.sub(r'[$,%\s]', '', str(v if v is not None else '')) or 0)
    except ValueError:
        return 0.0


def parse_estimate(path):
    rows = read_table(path)
    h = find_header(rows)
    if h < 0:
        raise ValueError(f'{os.path.basename(path)}: not an Innergy estimate export (needs Name and Grand Total Price columns).')
    hdr = [str(c or '').strip().lower() for c in rows[h]]

    def find(rx, not_rx=None):
        return next((i for i, c in enumerate(hdr) if re.search(rx, c) and not (not_rx and re.search(not_rx, c))), -1)

    ix = {'origin': find(r'origin'), 'location': find(r'^location$'), 'name': find(r'^name$'),
          'count': find(r'quant.*count'), 'qty': find(r'quant', r'count'), 'uom': find(r'^uom$|unit of measure'),
          'draftHrs': find(r'drafting hours'), 'fabHrs': find(r'fabrication hours'), 'installHrs': find(r'install hours'),
          'draftCost': find(r'total drafting cost'), 'materialCost': find(r'material cost'),
          'fabCost': find(r'total fabrication cost'), 'installCost': find(r'total install cost'),
          'totalCost': find(r'grand total cost'), 'margin': find(r'margin'),
          'draftPrice': find(r'total drafting price'), 'fabPrice': find(r'total fabrication price'),
          'installPrice': find(r'total install price'), 'totalPrice': find(r'grand total price')}
    cell = lambda r, k: r[ix[k]] if 0 <= ix[k] < len(r) else None
    text = lambda r, k: str(cell(r, k) if cell(r, k) is not None else '').strip()
    section, out = '', []
    for r in rows[h + 1:]:
        if not r:
            continue
        nm, org = text(r, 'name'), text(r, 'origin')
        if org and not nm:            # a section heading row such as "Base Bid" or "Alternate 1"
            section = org
            continue
        if not nm:
            continue
        o = {'section': section, 'location': text(r, 'location'), 'name': nm, 'uom': text(r, 'uom').upper()}
        for k in COLS:
            if k not in o:
                o[k] = round(num(cell(r, k)), 4)
        out.append(o)
    if not out:
        raise ValueError(f'{os.path.basename(path)}: no line items under the header row.')
    return out


def expand(paths):
    files = []
    for p in paths:
        if os.path.isdir(p):
            files += sorted(os.path.join(p, f) for f in os.listdir(p)
                            if f.lower().endswith(('.xlsx', '.xlsm', '.csv')) and not f.lower().startswith('estimates-index'))
        else:
            files.append(p)
    return files


def load_index(path):
    if not path:
        return {}
    with open(path, newline='', encoding='utf-8-sig') as f:
        rows = list(csv.DictReader(f))
    idx = {}
    for r in rows:
        r = {k.strip().lower(): (v or '').strip() for k, v in r.items() if k}
        if r.get('file'):
            idx[os.path.basename(r['file']).lower()] = r
    return idx


def load_all(paths, index_path):
    idx = load_index(index_path)
    ests, problems = [], []
    for p in expand(paths):
        try:
            lines = parse_estimate(p)
        except (ValueError, OSError) as e:
            problems.append(str(e))
            continue
        meta = idx.get(os.path.basename(p).lower(), {})
        ests.append({'id': os.path.basename(p), 'project': meta.get('project') or os.path.splitext(os.path.basename(p))[0],
                     'segment': meta.get('segment', ''), 'status': meta.get('status', ''), 'date': meta.get('date', ''),
                     'gc': meta.get('gc', ''), 'notes': meta.get('notes', ''), 'rows': lines})
    ests.sort(key=lambda e: e['date'], reverse=True)
    return ests, problems


def lines(ests, f):
    res = []
    for e in ests:
        if f.estimate and not any(x.lower() in e['project'].lower() or x.lower() == e['id'].lower() for x in f.estimate):
            continue
        if f.segment and f.segment.lower() not in e['segment'].lower():
            continue
        if f.status and e['status'].lower() != f.status.lower():
            continue
        if f.date_from and e['date'] < f.date_from:
            continue
        if f.date_to and e['date'] > f.date_to:
            continue
        for r in e['rows']:
            o = dict(r, category=cat_of(r['name']), code=code_of(r['name']), family=family_of(r['name']),
                     roomType=room_type_of(r['location']), estimate=e['id'], estimateName=e['project'])
            if any(w.lower() not in o['name'].lower() for w in (f.text or [])):
                continue
            if f.family and o['family'].lower() != f.family.lower():
                continue
            if f.category and o['category'].lower() != f.category.lower():
                continue
            if f.uom and o['uom'] != f.uom.upper():
                continue
            if f.room_type and f.room_type.lower() not in o['roomType'].lower():
                continue
            if f.section and f.section.lower() not in o['section'].lower():
                continue
            res.append(o)
    return res


r2 = lambda n: round(float(n or 0), 2)


def cmd_list(ests, f):
    return [{'id': e['id'], 'project': e['project'], 'segment': e['segment'], 'status': e['status'], 'date': e['date'],
             'gc': e['gc'], 'lines': len(e['rows']), 'total_price': r2(sum(r['totalPrice'] for r in e['rows'])),
             'total_cost': r2(sum(r['totalCost'] for r in e['rows'])), 'notes': e['notes']} for e in ests]


def cmd_summarize(ests, f):
    ls = lines(ests, f)
    keys = {'material_family': lambda o: o['family'] or '(no finish code)', 'category': lambda o: o['category'],
            'uom': lambda o: o['uom'] or '(none)', 'room_type': lambda o: o['roomType'] or '(no room)',
            'name': lambda o: o['name'], 'estimate': lambda o: o['estimateName'],
            'location': lambda o: o['estimateName'] + ' · ' + o['location'], 'section': lambda o: o['section'] or '(none)'}
    key = keys.get(f.group_by, lambda o: 'All matching lines')
    g = {}
    for o in ls:
        a = g.setdefault(key(o), {'lines': 0, 'count': 0, 'qty': 0, 'uoms': {}, 'price': 0, 'cost': 0, 'material': 0,
                                  'fab': 0, 'install': 0, 'draft': 0, 'margin': 0, 'ests': set()})
        a['lines'] += 1; a['count'] += o['count']; a['qty'] += o['qty']
        u = o['uom'] or 'none'; a['uoms'][u] = a['uoms'].get(u, 0) + o['qty']
        a['price'] += o['totalPrice']; a['cost'] += o['totalCost']; a['material'] += o['materialCost']
        a['fab'] += o['fabHrs']; a['install'] += o['installHrs']; a['draft'] += o['draftHrs']
        a['margin'] += o['margin']; a['ests'].add(o['estimateName'])
    groups = []
    for k, a in sorted(g.items(), key=lambda kv: -kv[1]['price'])[:40]:
        one = list(a['uoms'])[0] if len(a['uoms']) == 1 else None
        groups.append({'group': k, 'lines': a['lines'], 'item_count': r2(a['count']),
                       'quantity_by_unit': {u: r2(q) for u, q in a['uoms'].items()},
                       'total_price': r2(a['price']), 'total_cost': r2(a['cost']), 'material_cost': r2(a['material']),
                       'drafting_hours': r2(a['draft']), 'fabrication_hours': r2(a['fab']), 'install_hours': r2(a['install']),
                       'price_per_unit': r2(a['price'] / a['qty']) if one and a['qty'] else None,
                       'cost_per_unit': r2(a['cost'] / a['qty']) if one and a['qty'] else None,
                       'unit': one, 'average_margin': r2(a['margin'] / a['lines']) if a['lines'] else None,
                       'estimates': sorted(a['ests'])})
    out = {'matching_lines': len(ls), 'group_count': len(g), 'estimates_searched': len(ests), 'groups': groups}
    if any(not x['unit'] for x in groups):
        out['note'] = 'Some groups mix units (LF, SF, EA); per-unit figures are only given when a group has one unit. Filter with --uom for a per-unit figure.'
    return out


def cmd_rooms(ests, f):
    rooms = {}
    for o in lines(ests, f):
        a = rooms.setdefault((o['estimate'], o['location']), {'estimate': o['estimateName'], 'room': o['location'],
                                                               'room_type': o['roomType'], 'price': 0, 'cost': 0, 'lines': 0})
        a['price'] += o['totalPrice']; a['cost'] += o['totalCost']; a['lines'] += 1
    rs = [dict(a, price=r2(a['price']), cost=r2(a['cost'])) for a in rooms.values()]

    def stat(xs):
        if not xs:
            return None
        return {'average': r2(sum(xs) / len(xs)), 'median': r2(statistics.median(xs)), 'min': r2(min(xs)), 'max': r2(max(xs))}

    return {'rooms_found': len(rs), 'price_per_room': stat([r['price'] for r in rs]),
            'cost_per_room': stat([r['cost'] for r in rs]), 'estimates': sorted({r['estimate'] for r in rs}),
            'rooms': sorted(rs, key=lambda r: -r['price'])[:40]}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('command', choices=['list', 'summarize', 'rooms'])
    ap.add_argument('paths', nargs='+')
    ap.add_argument('--index')
    ap.add_argument('--estimate', action='append')
    ap.add_argument('--segment'); ap.add_argument('--status')
    ap.add_argument('--date-from'); ap.add_argument('--date-to')
    ap.add_argument('--text', action='append')
    ap.add_argument('--family'); ap.add_argument('--category'); ap.add_argument('--uom')
    ap.add_argument('--room-type'); ap.add_argument('--section')
    ap.add_argument('--group-by', choices=['material_family', 'category', 'uom', 'room_type', 'name', 'estimate', 'location', 'section'])
    f = ap.parse_args()
    ests, problems = load_all(f.paths, f.index)
    result = {'list': cmd_list, 'summarize': cmd_summarize, 'rooms': cmd_rooms}[f.command](ests, f)
    if problems:
        result = {'files_skipped': problems, 'result': result}
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
