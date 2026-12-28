"""Analytic proxy for screen-space acceleration at the authored hinge and bill."""
from pathlib import Path
from math import pi,cos,sin
from bisect import bisect_right
from statistics import median,quantiles,mean
from hashlib import sha256
p=Path('probe/full.flat')
old=Path(__file__).parent.parent/'reference'/'ride01.wh'
def read(f):
    tr={}
    for line in f.read_text().splitlines():
        v=line.split()
        if not v or v[0].startswith('#'):continue
        if v[0] in ('track','fine'):
            name=v[1];d=int(v[2]);pivot=complex(int(v[3]),int(v[4]));knots=[]
            divisor=1 if v[0]=='track' else 100
            tr[name]=(d,pivot,knots)
        if v[0]=='key':
            t,x,y,a,sx,sy,opacity=map(int,v[1:])
            knots.append((t,x/divisor,y/divisor,a*pi/1800,sx/1000,sy/1000))
    return tr
def place(tr,name,t,z):
    d,pivot,knots=tr[name]
    u=t%d*1000/d
    i=bisect_right([k[0] for k in knots],u)-1
    a,b=knots[i:i+2]
    f=(u-a[0])/(b[0]-a[0])
    _,x,y,angle,sx,sy=[v+f*(w-v) for v,w in zip(a,b)]
    z-=pivot
    return pivot+complex(x,y)+complex(z.real*sx,z.imag*sy)*complex(cos(angle),sin(angle))
def project(tr,t,kind):
    if kind=='hinge':z=place(tr,'carrier',t,complex(1227,433))
    elif kind=='grip':z=place(tr,'steering-wing',t,complex(1227,433))
    elif kind=='bill':z=complex(1613,304)
    elif kind=='camera':return place(tr,'camera',t,complex(1613,304))
    return place(tr,'camera',t,place(tr,'rider-tuck',t,z))
for kind in ['camera','grip','hinge','bill']:
    for source in [old,p]:
        tr=read(source)
        x=[project(tr,i*1000/60,kind) for i in range(720)]
        acc=[abs(x[(i+1)%720]-2*x[i]+x[i-1]) for i in range(720)]
        print('%7s %9s max %6.3f at %4d   RMS %6.3f   p95 %6.3f   p99 %6.3f'%(kind,source.name,max(acc),acc.index(max(acc)),mean(a*a for a in acc)**.5,quantiles(acc,n=100)[94],quantiles(acc,n=100)[98]))
print("Angular second differences in degrees/frame^2 at 60 Hz")
for name in ('steering-wing','carrier','sunglasses'):
    for source in (old,p):
        d,_,keys=read(source)[name]
        def angle(i):
            u=i*1000/60%d*1000/d
            j=bisect_right([k[0] for k in keys],u)-1
            a,b=keys[j:j+2]
            return (a[3]+(b[3]-a[3])*(u-a[0])/(b[0]-a[0]))*180/pi
        angles=[angle(i) for i in range(720)]
        acc=[abs(angles[(i+1)%720]-2*angles[i]+angles[i-1]) for i in range(720)]
        print(name,source.name,'peak %.6f RMS %.6f'%(max(acc),mean(a*a for a in acc)**.5))
