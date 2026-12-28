"""Read-only test of the generated bike layers and local projection geometry."""
from math import hypot,pi
from pathlib import Path
from xml.etree.ElementTree import parse
from svgpathtools import parse_path
import sys

base=Path(sys.argv[1]) if len(sys.argv)>1 else Path('out')
els=list(parse(base/'stage.svg').getroot().iter())
ids=[el.get('id') for el in els]
def byid(name):
    assert ids.count(name)==1
    return els[ids.index(name)]
def globalgroup(idslist):
    ix=[ids.index(name) for name in idslist]
    assert ix==sorted(ix)
globalgroup('back-thigh back-shin back-shoe rear-arm rear-rim front-rim machine chain rear-cog front-arm rear-brake front-brake near-thigh near-shin near-shoe'.split())
print('Far foot < both wheels < chain < cranks and brakes < near foot.')
for side,hub in [('rear',596),('front',1280)]:
    brake=byid(side+'-brake')
    pad=next(el for el in brake if el.get('r')=='6')
    radius=hypot(float(pad.get('cx'))-hub,float(pad.get('cy'))-790)
    rim=next(el for el in byid(side+'-rim') if el.get('r')=='174')
    assert abs(radius-174)<1
    barrel=next(el for el in brake if el.get('stroke-width')=='12')
    housing=next(el for el in byid(side+'-cable') if el.get('stroke-width')=='5')
    z=parse_path(housing.get('d')).end; seg=parse_path(barrel.get('d'))[0]; alpha=max(0,min(1,((z-seg.start)/(seg.end-seg.start)).real)); overlap=abs(z-seg.point(alpha))
    assert overlap < 6+2.5
    print(f'{side} pad centre at radius {radius:.4f}, nominal rim {rim.get("r")}, cable end {overlap:.3f} units from axis of 6-unit radius barrel.')
chain=byid('chain')
curve=parse_path(chain.get('d'))
pitch=sum(map(float,chain.get('stroke-dasharray').split()))
assert abs(curve.length()-80*pitch)<.01
assert abs(curve[1].radius.real/curve[-1].radius.real - 2)<1e-5
print(f'Chain {curve.length():.5f}, 80 pitches {80*pitch:.5f}, pitch mismatch {curve.length()-80*pitch:+.5f}.')
print('Sprocket ratio',curve[1].radius.real/curve[-1].radius.real)
assert abs(36*pitch-402)<.0001
print('Drive travel minus nominal circumference %.6f units per second' % (402-128*pi))
keys={}
for row in (base/'pedal.wh').read_text().splitlines():
    v=row.split()
    if not v: continue
    if v[0] in ('fine','smoothfine'): name=v[1]
    if v[0]=='key' and name.endswith('-shoe'):
        keys.setdefault(name,[]).append(tuple(map(int,v[1:4])))
for name,x,y,edge in [('near-shoe',780+(912-792)*.77,871-127,5),('back-shoe',948+(1054-933)*.775,733+127,4.5)]:
    gaps=[]
    for a,b in zip(keys[name],keys[name][1:]):
        for t in range(a[0],b[0]):
            q=(t-a[0])/(b[0]-a[0]); xx=x+(a[1]+(b[1]-a[1])*q)/100; yy=y+(a[2]+(b[2]-a[2])*q)/100
            gaps.append(hypot(xx-1280,yy-790)-211-edge)
    assert len(gaps)==1000
    assert min(gaps)>4
    print(f'{name} nominal tip clearance {min(gaps):.5f} at {gaps.index(min(gaps))} ms, piecewise-linear fine keys.')
