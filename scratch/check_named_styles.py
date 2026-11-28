import subprocess, json

out = subprocess.check_output('gdocs readonly dump-body 1OVzE85ook9CMgne6iopdJ-B1Ul29gn3V85_Xstzefy0', shell=True, encoding='utf-8')
data = json.loads(out)
ns = data.get('namedStyles', {}).get('styles', [])
for s in ns:
    st = s.get('namedStyleType')
    ts = s.get('textStyle', {})
    ps = s.get('paragraphStyle', {})
    f = ts.get('fontFamily')
    sz = ts.get('fontSize')
    ls = ps.get('lineSpacing')
    sb = ps.get('spaceBelow')
    sa = ps.get('spaceAbove')
    print(f"{st}: font={f} size={sz} lineSpacing={ls} spaceBelow={sb} spaceAbove={sa}")
