"""Bygger site/index.html fra mal og samlede tall.

    python3 build.py [--privat STI] [--fasit STI]

Leser arbeidsrepoet og fasiten lokalt (på koordinatorens maskin) og skriver bare
samlede tall til nettsiden. Ingen artikkelnavn, forfatternavn eller enkeltfunn
fra saker som ikke er avsluttet havner her.
"""
import argparse
import datetime
import glob
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def stats(privat, fasit_path):
    sys.path.insert(0, str(privat))
    from compare import parse, family
    fasit = json.loads(Path(fasit_path).read_text()) if fasit_path else {}
    reports = []
    for f in glob.glob(f'{privat}/reviews/*/*.md'):
        fields, errs = parse(Path(f).read_text())
        if not errs:
            reports.append(fields)
    tasks = {r['oppgave'] for r in reports}
    articles = {t.split('-')[0] for t in tasks if t.startswith('PMC')}
    scored = [r for r in reports if r['oppgave'] in fasit]
    right = sum(r['vurdering'] in fasit[r['oppgave']]['godta'] for r in scored)
    decoys = [r for r in scored if r['oppgave'].startswith('V') and fasit[r['oppgave']].get('feil') is None]
    decoys_ok = sum(r['vurdering'] in fasit[r['oppgave']]['godta'] for r in decoys)
    cases = {'sendt': 0, 'bekreftet': 0, 'venter': 0}
    for f in glob.glob(f'{Path(fasit_path).parent}/sak-[0-9][0-9][0-9].md' if fasit_path else ''):
        status = re.search(r'^Status:(.*)$', Path(f).read_text(), re.M).group(1)
        if 'sendt' in status or 'stadium 7' in status:
            cases['sendt'] += 1
        if 'bekreftet' in status:
            cases['bekreftet'] += 1
        elif 'stadium 6' in status:
            cases['venter'] += 1
    return {
        'artikler': len(articles),
        'oppgaver': len(tasks),
        'rapporter': len(reports),
        'familier': len({family(r) for r in reports}),
        'kontroll_riktig': right,
        'kontroll_totalt': len(scored),
        'lokkefunn_avvist': decoys_ok,
        'lokkefunn_totalt': len(decoys),
        'saker_sendt': cases['sendt'],
        'saker_bekreftet': cases['bekreftet'],
        'saker_venter': cases['venter'],
        'oppdatert': datetime.date.today().strftime('%d.%m.%Y'),
    }


def render(template, data):
    out = template
    for key, value in data.items():
        out = out.replace('{{' + key + '}}', str(value))
    missing = re.findall(r'\{\{(\w+)\}\}', out)
    if missing:
        sys.exit(f'Mangler tall for: {", ".join(sorted(set(missing)))}')
    return out


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    here = ROOT.parent
    ap.add_argument('--privat', default=here / 'etterprov')
    ap.add_argument('--fasit', default=here / 'etterprov-fasit' / 'fasit.json')
    a = ap.parse_args()
    data = stats(Path(a.privat), a.fasit)
    (ROOT / 'site' / 'tall.json').write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    html = render((ROOT / 'mal.html').read_text(), data)
    (ROOT / 'site' / 'index.html').write_text(html)
    print(json.dumps(data, ensure_ascii=False))
