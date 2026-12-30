#!/usr/bin/env python3
"""Only a loopback client. No server or response generation."""
import http.client as http, socket, time, sys, hashlib, csv, os
from pathlib import Path
log=Path(sys.argv[1])
log.mkdir(exist_ok=True)
a,b = int(os.getenv("PORT",18088)),int(os.getenv("PAIR_PORT",18089))
def client(port):
    return http.HTTPConnection('127.0.0.1',port,timeout=7)
def get(c,path,method="GET",version=11):
    c._http_vsn=version
    c._http_vsn_str='HTTP/1.0' if version==10 else 'HTTP/1.1'
    c.request(method,path)
    r=c.getresponse()
    body=r.read()
    if method=='HEAD': assert not body
    else: assert len(body)==int(r.getheader('Content-Length'))
    return (r.status,body,r.version,r.getheader("Server"),r.getheader("Allow"),int(r.getheader('Content-Length')),r.reason)
def single(p,*args):
    c=client(p)
    try: return get(c,*args)
    finally: c.close()
def digest(body):return hashlib.sha256(body).hexdigest()
def matrix():
    with (log/'matrix.csv').open('w') as f:
        w=csv.writer(f)
        w.writerow(['method','target','request_version','Robin','joint','same_body','Robin_bytes','joint_bytes','Robin_HTTP','joint_HTTP','joint_reason','Robin_SHA256','joint_SHA256'])
        for method,path,ver,status,paired in [
           ('GET','/',11,200,200),('GET','/next/0907',11,200,200),('GET','/next?at=0907',11,200,200),
           ('GET','/next/2301',11,200,200),('GET','/next/0960',11,422,422),('GET','/next/907',11,404,404),
           ('GET','/next/0907?',11,404,404),('GET','/?',11,404,404),('GET','/other',11,404,404),
           ('GET','/'+'x'*255,11,414,414),('POST','/next/0907',11,405,405),('POST','/other',11,405,405),
           ('HEAD','/next/0907',11,200,200),('HEAD','/next/2460',11,422,422),
           ('GET','/next/0907',10,200,505)]:
            x,y=[single(p,path,method,ver) for p in (a,b)]
            print(method,path[:32],ver,x[0],y[0],x[1]==y[1],y[6],flush=True)
            w.writerow([method,path,ver,x[0],y[0],x[1]==y[1],x[5],y[5],x[2],y[2],y[6],digest(x[1]),digest(y[1])])
            assert (x[0],y[0])==(status,paired)
            assert x[2]==10 and y[2]==11 and y[3]=='Wren/0.1'
            if method=='POST': assert x[4]==y[4]=='GET, HEAD'
            elif ver==11: assert x[1]==y[1] and x[5]==y[5]
            if path=='/next/0907' and method=='GET' and ver==11:
                assert b'09:20' in x[1]
                (log/'result.html').write_bytes(y[1])
def reuse():
    for port in [a,b]:
        c=client(port)
        seen=[]
        for i in range(17):
            v=get(c,'/next/0907' if i%2==0 else '/next/2301')
            assert v[0]==200 and (b'09:20' if i%2==0 else b'06:00') in v[1]
            seen.append(int(c.sock is not None))
        c.close()
        print('socket still open after replies',port,seen,flush=True)
        assert seen==([0]*17 if port==a else [1]*15+[0,1])
def overlap():
    for port in [a,b]:
        with socket.create_connection(('127.0.0.1',port),timeout=6) as s:
            s.sendall(b'GET /next/0907 HTTP/1.1\r\nHost: localhost\r\nConnection: close\r\n')
            time.sleep(.15)
            with socket.create_connection(('127.0.0.1',port),timeout=6) as t:
                t.sendall(b'GET /next/2301 HTTP/1.1\r\nHost: localhost\r\nConnection: close\r\n\r\n')
                t.settimeout(.45)
                try: before=t.recv(4096)
                except socket.timeout: before=b''
                s.sendall(b'\r\n')
                t.settimeout(6)
                first=s.makefile('rb').read()
                second=before+t.makefile('rb').read()
                print('second reply started before first request completed',port,bool(before),len(first),len(second),flush=True)
                assert b'09:20' in first and b'06:00' in second and b'Tomorrow' in second
def day():
    ref=[i for i in range(360,1381,20)]+[1800]
    with (log/'day.csv').open('w') as f:
        w=csv.writer(f);w.writerow(['arrival','departure','wait','day','sha256_both','wren_seq'])
        c=client(b)
        for i in range(1440):
            at='%02d%02d'%divmod(i,60)
            d=next(j for j in ref if j>=i)
            dep='%02d:%02d'%divmod(d%1440,60)
            day='Tomorrow' if d==1800 else 'Today'
            x=single(a,'/next/'+at)
            y=get(c,('/next/' if i%2 else '/next?at=')+at)
            assert x[0]==y[0]==200 and x[1]==y[1] and len(y[1])==831
            assert all(t.encode() in y[1] for t in (at[:2]+':'+at[2:],'<h1>'+dep+'</h1>',day,'<b>%3d</b>'%(d-i)))
            assert (c.sock is None)==(i%16==15)
            w.writerow([at,dep,d-i,day,digest(y[1]),1+i%16])
            if i%120==119: print(i+1,'pairs OK',flush=True)
        c.close()
if __name__=='__main__':
    matrix();reuse();overlap()
    if '--day' in sys.argv:day()
    print("PASS")

