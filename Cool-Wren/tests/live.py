"""QA client only. Run against a fresh, disposable guest."""
import os,http.client as http,json,threading,re,concurrent.futures as futures
port=int(os.environ.get("PORT","18957"))
def conn(): return http.HTTPConnection("127.0.0.1",port,timeout=8)
c=conn()
def req(path,code=200,method="GET",client=c,body=None):
    client.request(method,path,body)
    r=client.getresponse()
    b=r.read()
    assert r.version==11 and r.status==code and r.getheader('Server')=='Wren/0.1',(path,r.status,b[:100])
    if method=="HEAD": assert not b
    elif code!=204: assert int(r.getheader('Content-Length'))==len(b)
    if code==303: assert r.getheader('Location')=='/'
    if code==204: assert not b and not r.getheader('Content-Length')
    if code in (405,204): assert r.getheader('Allow')=='POST, OPTIONS'
    print(method,path,r.status,r.reason,len(b),b.decode().strip() if len(b)<105 else '',flush=True)
    return b
assert b'connection=1 request=1 ' in req('/who')
sock=c.sock
assert b'Cool Wren' in req('/')
assert b'Last <i>Light' in req('/ferry')
a=req('/next/0907')
assert a==req('/next?at=0907') and b'09:20' in a and b'Revision 0' in a
req('/flip/0',303,'POST')
req('/flip/0',409,'POST')
req('/flip/13',303,'POST')
assert b'All lights on' in req('/next/0907')
assert json.loads(req('/state'))==dict(lit=31,moves=2,revision=2,solution=0)
req('/flip/20',204,'OPTIONS')
req('/flip/20',405)
req('/next/0907',200,'HEAD')
req('/next/0907?',404)
req('/next/2360',422)
assert b'connection=1 request=16 ' in req('/who')
assert sock and c.sock is None
print('PASS persistent connection through all 16 responses and bounded close')
assert b'Tomorrow' in req('/next/2301')
req('/flip/20',415,'POST',body=b'abc')
req('/reset/2',303,'POST')
stream=conn()
stream.request('GET','/pulse')
r=stream.getresponse()
assert r.chunked
def event():
    a=r.readline()
    line=r.readline()
    assert r.readline()==b'\n'
    print(a.strip(),line.strip())
    return json.loads(line[6:])['revision']
v=[event()]
assert v==[3]
gate=threading.Barrier(2)
def post(slot):
    x=conn()
    gate.wait(timeout=6)
    x.request('POST','/flip/3'+str(slot))
    y=x.getresponse()
    b=y.read()
    x.close()
    return y.status
with futures.ThreadPoolExecutor(2) as ex: codes=sorted(ex.map(post,[0,3]))
assert codes==[303,409],codes
assert b'Revision 4' in req('/next/0000')
v.extend(event() for _ in range(5))
assert r.read()==b'' and v[-1]==4
s=json.loads(req('/state'))
assert s['revision']==4 and s['moves']==1 and s['lit'] in (3,28)
print('PASS two clients, same revision',codes,'stream',v,'and final chunk')
req('/reset/4',303,'POST')
