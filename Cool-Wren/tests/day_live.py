import os,http.client as http,csv,re
c=http.HTTPConnection('127.0.0.1',int(os.environ.get('PORT','18957')),timeout=8)
def clock(t):return '%02d:%02d'%((t//60)%24,t%60)
with open('evidence/minutes.csv','w') as f:
 w=csv.writer(f)
 w.writerow(['arrival','departure','wait','day','bytes','target'])
 for t in range(1440):
    code=clock(t).replace(':','')
    path=('/next/' if t%2==0 else '/next?at=')+code
    c.request('GET',path)
    r=c.getresponse()
    b=r.read()
    d=next(i for i in [*range(360,1381,20),1800] if i>=t)
    day='Tomorrow' if d>1380 else 'Today'
    assert r.status==200 and len(b)==int(r.getheader('Content-Length')) and b'Revision 0' in b
    assert 'Arriving at '+clock(t) in b.decode() and '<h1>'+clock(d)+'</h1>' in b.decode() and day in b.decode()
    assert int(re.search(rb'&nbsp; <b> *(\d+)</b>',b)[1])==d-t
    w.writerow([clock(t),clock(d),d-t,day,len(b),path])
    if t%240==239: print(t+1,flush=True)
print('PASS all minutes, alternating target forms')
