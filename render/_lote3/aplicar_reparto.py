"""Pone en cada render/l3-*/datos.js las escenas y ganchos de reparto.py (sin tocar las frases grabadas)."""
import json, collections, sys, os
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); from reparto import R
uso = collections.Counter(); lug = collections.Counter(); err = []
for vid, (gan, esc) in R.items():
    p = os.path.join(AQUI, "..", f"l3-{vid}", "datos.js"); s = open(p).read(); d = json.loads(s[s.index('{'):s.rindex('}') + 1])
    fr = [f for f in d['frases'] if f['e'] != 'precio']
    if len(fr) != len(esc): err.append((vid, len(fr), len(esc))); continue
    for f, e in zip(fr, esc):
        if e != '=': f['e'] = e
        if f['e'].startswith('c:'): lug[f['e'][2:].split('/')[0]] += 1
        elif f['e'] not in ('comparativa', 'comparativa_b', 'ab'): uso[f['e']] += 1
    if gan: d['gancho'] = gan
    open(p, 'w').write('window.DATOS = ' + json.dumps(d, ensure_ascii=False, indent=1) + ';\n')
print("errores", err); print("viejas >2:", {k: v for k, v in uso.items() if v > 2}); print("total viejas", sum(uso.values()), "compuestas", sum(lug.values()))
