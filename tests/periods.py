"""QA of generated timing lookups, without simulating a Chrome event."""
from pathlib import Path
from math import lcm
from subprocess import check_output
import re,sys,hashlib
def check(doc,d):
 css=doc.split(b'<style>',1)[1].split(b'</style>',1)[0].decode()
 slots={}
 for k,v,r,w in re.findall(r'@container wh-clock style\(--(\w+):(\d+)\)\{main\{--([abcd]):(\d+)\}\}',css):
  assert k==dict(a='seconds',b='tenths',c='hundredths',d='minutes')[r]
  group=slots.setdefault(k,{})
  assert int(v) not in group
  group[int(v)]=int(w)
 if d>600000:
  assert not slots and b"id='seek'" not in doc
  return 0
 assert d%10==0
 assert int(re.search(r'--tick:calc\(var\(--fraction\) \* (\d+)\)',css)[1])==d//10
 assert int(re.search(r'--offset:max\(-(\d+)ms',css)[1])==d-1
 for i in range(d//10+1):
  mins=slots.get('minutes',{0:0})[i//6000]
  value=mins+slots['seconds'][(i//100)%60]+slots['tenths'][(i//10)%10]+slots['hundredths'][i%10]
  assert value==10*i,(d,i,value)
 return d//10+1
for file in sys.argv[1:]:
 payload=Path(file).read_bytes()
 print(file,hashlib.sha256(payload).hexdigest(),check(payload,12000),'all 0–12000 ms ticks decoded; last clamps at 11999 ms')
for periods in [[50],[51],[1000,750,800,12000],[59990],[60000],[60010],[600000],[600000,300000],[59999],[60001],[99991,99989],[103,107,109],[400000,300000]]:
 d=lcm(10,*periods)
 score=' '.join('turn t%s %s 0 0 3600'%(i,k) for i,k in enumerate(periods))
 xml='<svg>'+''.join("<g id='t%s'/>"%i for i in range(len(periods)))+'</svg>'
 html=check_output(['./wh','page','='+score,'='+xml])
 n=check(html,d)
 print(periods,'LCM',d,'checked ticks',n if n else 'pause/restart fallback')
