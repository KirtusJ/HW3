from pathlib import Path
from math import ceil
def stats(tag,rows):
    assert all(r[1]=='200' and r[6]=='0' and int(r[4])>0 for r in rows)
    vals=sorted(float(r[2])*1000 for r in rows)
    print(tag,len(vals),*(f'{vals[ceil(p*len(vals))-1]:.3f}' for p in [.50,.95,.99,1]),sum(v>1000 for v in vals))
print('group N p50_ms p95_ms p99_ms max_ms above_1s')
for name in ['original','wren','uvicorn','burst','spaced']:
    p=Path(name+'.tsv')
    if not p.exists(): continue
    rows=[s.split() for s in p.read_text().splitlines()]
    stats(name,rows)
    if len(rows)==240:
        assert sorted(int(r[5]) for r in rows)==list(range(240))
        stats(name+'-opening',[r for r in rows if int(r[5])<12])
        stats(name+'-later',[r for r in rows if int(r[5])>=12])
