from pathlib import Path
from decimal import Decimal as D
import re,sys,subprocess as sp,xml.etree.ElementTree as ET
from bisect import bisect_right
import collections
p=Path("probe")
css=(p/'motion.css').read_text(); one=(p/'single.css').read_text()
assert ''.join(l for l in css.splitlines(True) if not l.startswith(('@keyframes re-','#reset:')))==one
def style(text):
    return dict(kv.split(':',1) for kv in text.split(';') if kv)
def values(dct):
    def parse(v):
        return [D(a) for a in re.findall(r'-?(?:[0-9]*\.)?[0-9]+',v)]
    def elt(v,unit):
        n=v*unit;assert n==int(n)
        return int(n)
    xy=parse(dct.get('translate','0'))
    aa=parse(dct.get('transform',dct.get('rotate','0')))
    ss=parse(dct.get('scale','1'))
    alpha=D(dct.get('opacity','1'))
    return (elt(xy[0],100),elt(xy[1] if len(xy)>1 else 0,100),elt(aa[0],10),elt(ss[0],1000),elt(ss[-1],1000),elt(alpha,1000))
aliases={}
tracks={}
for line in (p/'full.flat').read_text().splitlines():
    v=line.split()
    if v[0]=='follow': aliases[v[1]]=v[2];continue
    if v[0]=='dash': tracks[v[1]]=(v[0],int(v[2]),list(map(int,v[3:5])),int(v[5]));continue
    if v[0]=='fine':
        name=v[1]
        tracks[name]=(v[0],int(v[2]),list(map(int,v[3:])),{})
        continue
    assert v[0]=='key',line
    tracks[name][-1][int(v[1])]=tuple(map(int,v[2:]))
norm=dict(re.findall(r'^@keyframes wh-([a-z0-9-]+)\{(.+)\}$',css,re.M))
again=dict(re.findall(r'^@keyframes re-([a-z0-9-]+)\{(.+)\}$',css,re.M))
styles=dict(re.findall(r'^#([a-z0-9-]+)\{(.+)\}$',css,re.M))
assert norm==again and set(norm)==set(tracks) and set(styles)==set(tracks)|set(aliases)
count=0
for name in styles:
    s=style(styles[name]); target=aliases.get(name,name)
    op,ms,oxoy,keys=tracks[target]
    assert s['animation']==f'wh-{target} {ms}ms linear infinite both'
    assert '#reset:checked~main #'+name+'{animation-name:re-'+target+'}' in css
    if op=='dash':
        assert norm[target]=='0%{stroke-dashoffset:0}100%{stroke-dashoffset:'+str(keys)+'}'
        continue
    assert [int(v.replace('px','')) for v in s['transform-origin'].split()]==oxoy
    sparse={int(D(t)*10):style(props) for t,props in re.findall(r'([0-9.]+)%\{([^}]*)\}',norm[target])}
    assert set(sparse)<=set(keys)
    for idx,prop in enumerate(('translate','translate','rotate','scale','scale','opacity')):
        samples={t:values(d)[idx] for t,d in sparse.items() if prop in d or (prop=='rotate' and 'transform' in d)}
        if not samples: samples={0:values(s)[idx],1000:values(s)[idx]}
        assert 0 in samples and 1000 in samples
        times=list(samples)
        for t,expected in keys.items():
            i=min(len(times)-2,bisect_right(times,t)-1); a,b=times[i:i+2]
            assert samples[a]*(b-t)+samples[b]*(t-a)==expected[idx]*(b-a),(name,prop,t,expected[idx],samples[a],samples[b])
    count+=len(keys)
print('Parsed CSS and flat equivalence checked',len(tracks),'principals',len(aliases),'followers',count,'pose uses (including aliases).')
print('CSS sizes',len(css),len(one),'bytes, stripped restart leaves byte-identical single output.')
print('Aliases',aliases)
assert aliases['pinch']=='steering-wing'
def angle(name,t):
    op,ms,oxoy,keys=tracks[aliases.get(name,name)]
    assert ms==12000 and oxoy==[741,417]
    kts=list(keys); i=bisect_right(kts,t/12)-1
    a,b=kts[i:i+2]
    return keys[a][2]+(keys[b][2]-keys[a][2])*(t-12*a)/(12*(b-a))
residuals=[]
for t in range(12000):
    assert angle('pinch',t)==angle('steering-wing',t)
    if t<=398*12 or t>=895*12: residuals.append(abs(angle('carrier',t)-angle('pinch',t)))
print('Contact samples',len(residuals),'max angle discrepancy (tenths deg)',max(residuals)); assert max(residuals)==0
for n in (0,1,499,999,1400,2057,2763,3223,3386,3670,4023,4592,4729,4776,4856,5164,5536,6048,6277,7742,8225,9352,9974,10207,10740,10987,11644,11999,12000,86400000):
    out=lambda f:sp.check_output(['humboldt','run',str(Path(sys.argv[1])/'src/Web.hn'),str(p/f),'='+str(n),str(p/'stage.svg'),str(p/'motion.wasm')])
    scene=out('full.wh')
    assert scene==out('full.flat'),n
    elems={e.get('id'):e for e in ET.fromstring(scene).iter() if e.get('id')}
    assert elems['pinch'].attrib['transform']==elems['steering-wing'].attrib['transform']
print('30 fixed raw/flat poses match byte-for-byte, including 24-hour endpoint. All named aliases track.')
a=tracks['blink'][-1]
b=tracks['lower-lid'][-1]
assert a.keys()==b.keys()
assert all(a[t][1]==-b[t][1] and a[t][0]==b[t][0]==0 for t in a)
assert [t for t in a if a[t][1]==5400]==[110,112,323,326,935,937]
assert all(v[2]==0 for v in tracks['rider-tuck'][-1].values())
for label in ('rear-rim','front-rim'):
    assert tracks[label][1]==500 and tracks[label][-1][1000][2]==3600
    assert any(e.get('fill')=='#ffb52f' and e.get('d')=='M-5 -127L37 -122L31 -103L-5 -107Z' for e in elems[label].iter())
assert tracks['rear-cog'][1]==500 and tracks['front-arm'][1]==tracks['rear-arm'][1]==1000
assert tracks['chain'][-1]==-402
print('Paired lids at +/-54 for three closure intervals. No rider tuck rotation. Each rotating rim carries its own amber reflector. Cog and crank periods agree with 2:1 gearing.')
