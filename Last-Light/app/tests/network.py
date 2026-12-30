"""Functional client for Last Light. Uses only the guest's local demo forms."""
import csv,os,http.client as http,socket,threading,time,sys,statistics
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
host='127.0.0.1'
port=int(os.getenv('PORT','18089'))
class Passenger:
    def __init__(self,user):
        self.c=http.HTTPConnection(host,port,timeout=12)
        self.user=user
        self.cookie=''
        self.rows=[]
    def fetch(self,path='/',data=None,expected=200,method=None):
        method=method or ('GET' if data is None else 'POST')
        headers={'Content-Type':'application/x-www-form-urlencoded'}
        if self.cookie:headers['Cookie']=self.cookie
        start=time.monotonic()
        self.c.request(method,path,body=data,headers=headers)
        local=self.c.sock.getsockname()[1]
        r=self.c.getresponse()
        body=r.read()
        elapsed=round(1000*(time.monotonic()-start),2)
        seq=int(r.getheader('X-Wren-Request'))
        ident=int(r.getheader('X-Wren-Connection'))
        assert r.status==expected,(path,r.status,expected)
        assert r.version==11 and r.getheader('Server')=='Wren/0.1'
        assert r.getheader('Cache-Control')=='no-store'
        d=int(r.getheader('Content-Length'))
        if method=='HEAD':assert not body and d>0
        else: assert len(body)==d
        if expected==200 and method=='GET':
            assert body.endswith(b'</html>') and d>10000
            if b'Your crossing' in body: assert ('TCP %d · Request %d/16'%(ident,seq)).encode() in body
        if expected==303:assert r.getheader('Location')=='/'
        if r.getheader('Set-Cookie'):
            self.cookie=r.getheader('Set-Cookie').split(';')[0]
            if self.cookie=='ll_pass=': self.cookie=''
        assert (self.c.sock is None)==(seq==16),(path,seq)
        if self.rows:
            prior=self.rows[-1]
            if prior[2]==16: assert seq==1 and ident!=prior[1]
            else: assert prior[0]==local and ident==prior[1] and seq==prior[2]+1
        self.rows.append((local,ident,seq,method,path,r.status,len(body),elapsed))
        return body.decode()
    def login(self):
        self.fetch('/login','user='+self.user+'&pin=0620',303)
        assert self.cookie
    def logout(self):
        self.fetch('/logout','',303)
        assert not self.cookie
        self.c.close()
    def check(self,at,use_form=False):
        t=at//60*100+at%60
        path='/next?at=%02d%%3A%02d'%(at//60,at%60) if use_form else '/next/%04d'%t
        body=self.fetch(path)
        d=next(x for x in schedule if x>=at)
        clock='%02d:%02d'%divmod(d%1440,60)
        day='Tomorrow' if d>=1440 else 'Today'
        expected=['Hello, '+self.user.title()+'<','<h2>'+clock+'</h2>',"class='pill'>"+day+'<',"value='%02d:%02d'"%divmod(at,60)]
        wait=d-at
        expected+=['Right on time' if not wait else ('Wait %d hr %d min'%divmod(wait,60) if wait>=60 else 'Wait %d minute'%wait)]
        assert all(v in body for v in expected),(at,expected,body[-1000:])
schedule=list(range(360,1381,20))+[1800]
def write(name,streams):
    with (out/(name+'.csv')).open('w') as f:
        w=csv.writer(f)
        w.writerow(['client','local_port','guest_connection','sequence','method','path','status','body_bytes','elapsed_ms'])
        for i,p in enumerate(streams):
            for row in p.rows:w.writerow([i,*row])
def run(count,rounds,name):
    barrier=threading.Barrier(count,timeout=15)
    sessions=[Passenger(['mira','kai'][i%2]) for i in range(count)]
    def worker(i):
        p=sessions[i]
        barrier.wait()
        p.login()
        barrier.wait()
        for j in range(rounds):
            at=(i*157+j*23)%1440 if count>1 else j
            p.check(at,j%2==1)
        p.logout()
    start=time.monotonic()
    try:
        with ThreadPoolExecutor(count) as pool:list(pool.map(worker,range(count)))
    finally:write(name,sessions)
    rows=[r for p in sessions for r in p.rows]
    assert len({p.rows[0][1] for p in sessions})==count
    assert all(len(p.rows)==rounds+2 for p in sessions)
    ms=sorted(r[-1] for r in rows if r[3]=='GET')
    print('PASS',name,'clients',count,'complete GETs',len(ms),'all replies',len(rows),'connections',len(set(r[1] for r in rows)),'elapsed s',round(time.monotonic()-start,3),'GET median / p95 / max ms',round(statistics.median(ms),2),ms[(95*len(ms)-1)//100],ms[-1],flush=True)
def controls():
    p=Passenger('mira')
    assert 'Welcome aboard' in p.fetch()
    p.fetch('/next/0907',expected=303)
    p.fetch('/login',expected=405)
    p.login()
    for at in [0,359,360,547,1379,1380,1381,1439]:p.check(at)
    p.fetch('/next/0907',method='HEAD')
    p.fetch('/next/0907?',expected=404)
    p.fetch('/next/0960',expected=422)
    p.fetch('/next/907',expected=404)
    p.check(547)
    p.logout()
    write('controls',[p])
    print('PASS public entry, redirect, method, time boundaries, HEAD, raw query and recovery')
def slow():
    with socket.create_connection((host,port),timeout=10) as slow:
        slow.sendall(b'GET / HTTP/1.1\r\nHost: localhost\r\nConnection: close\r\n')
        time.sleep(.12)
        p=Passenger('kai')
        p.login();p.check(1381);p.logout()
        slow.sendall(b'\r\n')
        r=http.HTTPResponse(slow);r.begin()
        assert r.status==200 and b'Welcome aboard' in r.read()
        print('PASS one partial request held while another client signed in, loaded a complete page and signed out')
if __name__=='__main__':
    out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
    controls()
    slow()
    run(8,int(os.getenv('ROUNDS','48')),'eight')
    if '--day' in sys.argv:run(1,1440,'day')

