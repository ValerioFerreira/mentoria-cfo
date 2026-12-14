"""Recalibra o selo !cai dos cartões: no máximo ~1/3 por tema, pelos cartões que mais responderam questões no leitor-teste."""
import json, re, sys, math
from pathlib import Path
BASE = Path('content/revisao-semanal/cbmpe-oficial'); L = Path('pipeline/.cache/revisao/leitor')
apply = '--aplicar' in sys.argv
def fix(s):
    try: return s.encode('latin1').decode('utf8')
    except Exception: return s
tot_b = tot_a = tot_n = 0; rel = []
for md in sorted(BASE.glob('*/*.md')):
    if md.parent.name.startswith('_'): continue
    tid = f'{md.parent.name}/{md.stem}'
    rp = L / f'{md.parent.name}__{md.stem}.respostas.json'
    hits = {}
    if rp.exists():
        for r in json.loads(rp.read_text(encoding='utf-8'))['respostas']:
            if str(r.get('respondivel')) not in ('True', 'true'): continue
            o = fix(str(r.get('onde', '')))
            for m in re.finditer(r'cart(?:ão|ões)\s+([\d ,e–-]+)', o):
                for n in re.findall(r'\d+', m.group(1)): hits[int(n)] = hits.get(int(n), 0) + 1
    lines = md.read_text(encoding='utf-8').split('\n')
    titles = {}
    k = 0
    for ln in lines:
        if ln.startswith('### '):
            t = re.sub(r'\s*!\w+', '', ln[4:]).strip()
            if t.lower().startswith('quadro:') or t.lower() == 'não confunda': continue
            k += 1; titles[k] = t.lower()
    def tok(x): return {w for w in re.findall(r'\w{3,}', x.lower())}
    if rp.exists() and not hits:
        for r in json.loads(rp.read_text(encoding='utf-8'))['respostas']:
            if str(r.get('respondivel')) not in ('True', 'true'): continue
            for seg in fix(str(r.get('onde', ''))).split(';'):
                seg = re.sub(r'\(.*?\)', '', seg).strip().lower()
                if not seg: continue
                best, bs = None, 0.0
                for kk, t in titles.items():
                    if seg in t or t in seg: sc = 1.0
                    else:
                        a_, b_ = tok(seg), tok(t)
                        sc = len(a_ & b_) / max(1, len(a_)) if a_ else 0
                    if sc > bs: best, bs = kk, sc
                if best and bs >= 0.5: hits[best] = hits.get(best, 0) + 1
    cards = []  # (line_idx, n, was_cai)
    n = 0
    for i, ln in enumerate(lines):
        if ln.startswith('### '):
            t = ln[4:].strip()
            if t.lower().startswith('quadro:') or re.sub(r'\s*!\w+', '', t).strip().lower() == 'não confunda': continue
            n += 1; cards.append((i, n, ' !cai' in ln))
    if not cards: continue
    cap = max(1, round(len(cards) / 3))
    order = sorted(cards, key=lambda c: (-hits.get(c[1], 0), not c[2], c[1]))
    keep = {c[1] for c in order if hits.get(c[1], 0) > 0 or c[2]}
    keep = [c[1] for c in order if c[1] in keep][:cap]
    before = sum(c[2] for c in cards)
    tot_b += before; tot_a += len(keep); tot_n += len(cards)
    rel.append((tid, len(cards), before, len(keep), bool(hits)))
    if apply:
        for i, k, was in cards:
            ln = lines[i].replace(' !cai', '')
            if k in keep:
                ln = re.sub(r'^(### .*?)((?: !\w+)*)$', lambda m: m.group(1) + ' !cai' + m.group(2), ln)
            lines[i] = ln
        md.write_text('\n'.join(lines), encoding='utf-8')
for r in rel:
    if not r[4]: print('SEM LEITOR', r)
print('cartões', tot_n, 'selo antes', tot_b, 'depois', tot_a)
