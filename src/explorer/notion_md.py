import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data_setups import SETUPS
MN = dict(elliott="Elliott Wave", wyckoff="Wyckoff", volume="Volume", structure="Price Structure", fusion="Fusion · Ideal Case")
QN = dict(vh="VERY HIGH", h="HIGH", m="MEDIUM", l="LOW")
ICON = dict(elliott="icons/chart-line_blue", wyckoff="icons/layers_blue", volume="icons/chart-mixed_blue", structure="icons/map_blue", fusion="icons/target_orange")
def md(s):
    out = []
    out.append('#### METHOD QUALITY MATRIX\n')
    out.append('<span color="gray">Wie überzeugend ist das Setup in jeder Methode? Einschätzung, keine Trefferquote. Methoden müssen nicht gleichzeitig passen.</span>\n')
    out.append('<table fit-page-width="true" header-row="true">\n<tr>\n<td>Method</td>\n<td>Quality</td>\n<td>Warum</td>\n</tr>')
    for m in ["elliott", "wyckoff", "volume", "structure"]:
        q = s['rating'][m]; d = s['methods'][m]; st = d['q'][q]
        why = s['ratingWhy'][m]
        col = "orange" if q in ("vh", "h") else "gray"
        out.append('<tr>\n<td>%s</td>\n<td><span color="%s">**%s**</span></td>\n<td>%s</td>\n</tr>' % (MN[m], col, QN[q], why))
    out.append('</table>\n')
    out.append('#### METHOD VIEWS · MOST PROBABLE SCENARIO\n')
    out.append('<tabs>')
    for m in ["elliott", "wyckoff", "volume", "structure", "fusion"]:
        d = s['methods'][m]; a = d['aggr']; c = d['cons']
        t = ['<tab icon="%s">' % ICON[m], MN[m], '']
        if m == 'fusion':
            t.append('<span color="gray">Best-Case-Referenz, kein Pflichtfilter. Jede Methode ist allein gültig.</span>\n')
        t.append('**Ideal Case** · ' + d['ideal'] + '\n')
        t.append('**Aggressive** · Limit in der Buy Zone')
        t.append('- Buy Zone: ' + d['zoneLabel'].replace('BUY ZONE · ', ''))
        t.append('- Limit: ' + a['entry'])
        t.append('- Bereits erfüllt: ' + a['ready'])
        t.append('- Nicht abgewartet: ' + a['skip'])
        t.append('- Stop Loss: ' + a['stop']['l'].replace('STOP · ', '') + '\n')
        t.append('**Conservative** · Entry nach Confirmation')
        t.append('- Level: ' + c['level'])
        t.append('- Daily Close: ' + c['close'])
        t.append('- Entry: ' + c['entry'])
        t.append('- Stop Loss: ' + c['stop']['l'].replace('STOP · ', '') + '\n')
        t.append('**Invalidation** · ' + d['inval']['text'] + ' ' + d['inval']['rule'] + '\n')
        t.append('**Target** · ' + d['target'] + ' (' + ', '.join(x['l'].replace(' · ', ' ') for x in d['targets']) + ')\n')
        t.append('**Trend Reversal Signal**')
        for i, r in enumerate(d['reversal']):
            t.append('%d. %s' % (i + 1, r))
        t.append('')
        t.append('**Quality-Kriterien** (4 = Very High, 3 = High, 2 = Medium, ≤ 1 = Low)')
        for f in d['factors']:
            t.append('- [ ] ' + f)
        if d.get('alt'):
            t.append('\n<span color="gray">' + d['alt'] + '</span>')
        t.append('</tab>')
        out.append('\n'.join(t))
    out.append('</tabs>\n')
    return '\n'.join(out)
for s in SETUPS:
    open('/tmp/md_%s.md' % s['id'], 'w').write(md(s))
print(open('/tmp/md_st1.md').read())
