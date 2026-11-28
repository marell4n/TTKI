import subprocess, json

out = subprocess.check_output('gdocs readonly dump-body 1OVzE85ook9CMgne6iopdJ-B1Ul29gn3V85_Xstzefy0', shell=True, encoding='utf-8')
data = json.loads(out)
elements = data.get('content', [])
print('Total body elements:', len(elements))
for i, el in enumerate(elements[:25]):
    p = el.get('paragraph', {})
    if p:
        text = ''.join([e.get('textRun', {}).get('content', '') for e in p.get('elements', [])])
        style = p.get('paragraphStyle', {})
        st = style.get('namedStyleType')
        print(f"{i}: style={st} | len={len(text)} | text={text[:70].strip()}")
    t = el.get('table', {})
    if t:
        print(f"{i}: TABLE rows={t.get('rows')} cols={t.get('columns')}")
