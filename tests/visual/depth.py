"""Measurements at 1 ms across the shared 1500 ms pair of cycles."""
from pathlib import Path
from bisect import bisect_right
from math import log2
import statistics
d={}
for line in Path('probe/full.flat').read_text().splitlines():
    v=line.split()
    if v[0]=='fine':
        name=v[1]; d[name]=(int(v[2]),{})
    if v[0]=='key':d[name][1][int(v[1])]=int(v[5])/1000
def get(name,t):
    ms,keys=d[name]
    ts=list(keys)
    u=t%ms*1000/ms
    i=bisect_right(ts,u)-1
    a,b=ts[i:i+2]
    return keys[a]+(keys[b]-keys[a])*(u-a)/(b-a)
worst=[]
for n in range(1500):
    lamp=get('lamp-run',n)
    board=get('deck-run',n)*(1 if n<750 else 2)
    exact=2**(n/750)
    worst.append((100*abs(lamp/board-1),100*abs(lamp/exact-1),100*abs(board/exact-1),abs(lamp-board)*32))
for label,values in zip(('lamp-v-deck relative %','lamp-v-exponential relative %','deck-v-exponential relative %','lamp-v-deck base at radius 32 (local units)'),zip(*worst)):
    print(label,'max',round(max(values),6),'median',round(statistics.median(values),6),'at ms',values.index(max(values)))
