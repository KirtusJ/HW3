import concurrent.futures as futures, http.client as http,os,threading,json
port=int(os.environ.get('PORT','18957'))
def call(method,path):
    c=http.HTTPConnection('127.0.0.1',port,timeout=12)
    c.request(method,path)
    r=c.getresponse()
    b=r.read()
    c.close()
    return r.status,b
def stream(k):
    gate.wait(timeout=6)
    s,b=call('GET','/pulse')
    assert s==200 and b.count(b'data: ')==6 and b.count(b'id: 6\n')==1
    return len(b)
def move(k):
    gate.wait(timeout=6)
    return call('POST','/flip/'+str(rev*10+k))[0]
with futures.ThreadPoolExecutor(8) as pool:
 for j in range(3):
    gate=threading.Barrier(8)
    print('batch',j+1,'eight full response lengths',list(pool.map(stream,range(8))),flush=True)
 for trial in range(25):
    a,b=divmod(trial,5)
    rev=trial*2
    gate=threading.Barrier(2)
    codes=sorted(pool.map(move,[a,b]))
    s,state=call('GET','/state')
    state=json.loads(state)
    assert codes==[303,409] and s==200 and state['revision']==rev+1 and state['moves']==1
    assert state['lit'] in [((7<<i)>>1)&31 for i in (a,b)]
    assert call('POST','/reset/'+str(rev+1))[0]==303
    print('slots',a,b,'statuses',codes,'mask',state['lit'],flush=True)
print('PASS 24 complete streams and 25 paired submissions')
