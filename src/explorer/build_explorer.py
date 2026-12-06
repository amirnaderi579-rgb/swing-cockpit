import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from data_setups import SETUPS
CSS = open(os.path.join(HERE, '..', 'base.css')).read()
JS = open(os.path.join(HERE, 'explorer.js')).read()
TPL = open(os.path.join(HERE, 'template.html')).read()
OUT = os.path.join(HERE, '..', '..', 'build')
# validate quality arrays: vh=4, h=3, m=2, l<=1
exp = dict(vh=lambda n: n == 4, h=lambda n: n == 3, m=lambda n: n == 2, l=lambda n: n <= 1)
for s in SETUPS:
    for m, d in s['methods'].items():
        for q, arr in d['q'].items():
            assert exp[q](sum(arr)), (s['id'], m, q, arr)
btns = ''.join('<button data-g="s" data-v="%d">%s</button>' % (i, s['no']) for i, s in enumerate(SETUPS))
data = json.dumps(SETUPS, ensure_ascii=False, separators=(',', ':'))
for i, s in enumerate(SETUPS):
    html = TPL.replace('%%CSS%%', CSS).replace('%%SETUPBTNS%%', btns).replace('%%DATA%%', data).replace('%%DEF%%', str(i)).replace('%%JS%%', JS)
    fn = os.path.join(OUT, 'explorer-%s.html' % s['id'])
    open(fn, 'w').write(html)
    print(fn, len(html.encode()))
