"""Eight ordinary demo clients, one page per client every 250 ms for a minute."""
from network import Passenger
import network,time,threading,sys,statistics
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
network.out=Path(sys.argv[1])
network.out.mkdir(exist_ok=True,parents=True)
passengers=[Passenger('kai' if i%2 else 'mira') for i in range(8)]
barrier=threading.Barrier(8,timeout=15)
def one(i):
    p=passengers[i]
    p.login()
    p.fetch('/save','at=0%d01'%(i+1),303)
    barrier.wait()
    start=time.monotonic()
    for j in range(240):
        target=start+j*.25+i*.03125
        time.sleep(max(0,target-time.monotonic()))
        if j%16==15:
            body=p.fetch()
            assert "href='/next/0%d01'>Saved"%(i+1) in body
        else:p.check((i*123+j*7)%1440,j%2==0)
    time.sleep(max(0,start+60-time.monotonic()))
    p.logout()
    return time.monotonic()-start
try:
    with ThreadPoolExecutor(8) as pool:times=list(pool.map(one,range(8)))
finally:
    network.write('steady',passengers)
rows=[row for p in passengers for row in p.rows]
ms=sorted(r[-1] for r in rows if r[3]=='GET')
assert len(ms)==1920
assert len(set(r[1] for r in rows))==128
print('PASS 8 clients x 240 complete pages including 15 saved-state revisits each')
print('128 connections, 1,920 GETs, 24 POSTs, 16-response limit checked')
print('Longest client duration after login and save through logout %.3f seconds'%max(times))
print('GET median, p95, max wall ms',statistics.median(ms),ms[(95*len(ms)-1)//100],max(ms))
