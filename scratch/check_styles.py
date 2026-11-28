import subprocess, json

out = subprocess.check_output('gdocs readonly dump-body 1OVzE85ook9CMgne6iopdJ-B1Ul29gn3V85_Xstzefy0', shell=True, encoding='utf-8')
data = json.loads(out)
elements = data.get('content', [])

for i, el in enumerate(elements[:10]):
    p = el.get('paragraph')
    if p:
        ps = p.get('paragraphStyle', {})
        for tr in p.get('elements', []):
            ts = tr.get('textRun', {}).get('textStyle', {})
            content = tr.get('textRun', {}).get('content', '').strip()
            if content:
                print(f"Text: '{content[:40]}' | fontSize: {ts.get('fontSize')} | lineSpacing: {ps.get('lineSpacing')} | spaceAbove: {ps.get('spaceAbove')} | spaceBelow: {ps.get('spaceBelow')}")
                break
