import subprocess

out_imrad = subprocess.check_output('gdocs readonly read 1OVzE85ook9CMgne6iopdJ-B1Ul29gn3V85_Xstzefy0', shell=True, encoding='utf-8')
out_prop = subprocess.check_output('gdocs readonly read 11XKLBM4P1tibi2YNl7oEayvISYKzzzWnY10lYrGxSa0 --tab t.0', shell=True, encoding='utf-8')

imrad_paras = [p.strip() for p in out_imrad.split('\n\n') if len(p.strip()) > 50]
prop_paras = [p.strip() for p in out_prop.split('\n\n') if len(p.strip()) > 50]

print(f"IMRAD paras: {len(imrad_paras)}")
print(f"Proposal paras: {len(prop_paras)}")

# Check overlap
overlaps = []
for ip in imrad_paras:
    for pp in prop_paras:
        if ip == pp:
            overlaps.append(ip)

print(f"Exact matching paragraphs between Proposal and IMRAD: {len(overlaps)}")
for o in overlaps[:5]:
    print("Overlap:", o[:100])
