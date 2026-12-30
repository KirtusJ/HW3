"""Ordinary loopback HTTP clients, requiring no test-only server routes."""
from network import Passenger,host,port
import socket,time,threading
from concurrent.futures import ThreadPoolExecutor
def response(f,head=False):
    first=f.readline()
    assert first==b'HTTP/1.1 200 OK\r\n',first
    h={}
    for row in iter(f.readline,b'\r\n'):
        assert row
        key,value=row.decode().strip().split(': ',1)
        h[key.lower()]=value
    n=int(h['content-length'])
    body=b'' if head else f.read(n)
    if not head:assert len(body)==n and body.endswith(b'</html>')
    return h,body
def pipeline():
    with socket.create_connection((host,port),timeout=10) as s:
        f=s.makefile('rb')
        s.sendall(b'GET / HTTP/1.1\r\nHost: localhost\r\n\r')
        time.sleep(.075)
        s.sendall(b'\nHEAD / HTTP/1.1\r\nHost: localhost\r\n\r\nGET / HTTP/1.1\r\nHost: localhost\r\nConnection: close\r\n\r\n')
        replies=[response(f,i==1) for i in range(3)]
        assert len({h['x-wren-connection'] for h,_ in replies})==1
        assert [h['x-wren-request'] for h,_ in replies]==['1','2','3']
        assert len({h['content-length'] for h,_ in replies})==1
        assert replies[0][1]==replies[-1][1] and replies[-1][0]['connection']=='close' and f.read(1)==b''
        print('PASS fragmented GET, pipelined HEAD and GET on one socket, ordered 1..3, matching lengths, explicit close')
def simultaneous():
    barrier=threading.Barrier(8,timeout=12)
    def person(i):
        p=Passenger('mira' if i%2==0 else 'kai')
        p.login()
        p.fetch('/save','at=0%d01'%(i+1),303)
        barrier.wait()
        for _ in range(3):
            body=p.fetch()
            assert ("href='/next/0%d01'>Saved"%(i+1)) in body and p.user.title() in body
        barrier.wait()
        p.logout()
        return p.rows[0][1]
    with ThreadPoolExecutor(8) as pool:
        clients=list(pool.map(person,range(8)))
    assert len(set(clients))==8
    print('PASS eight simultaneous sessions, eight distinct saved arrivals on two demo names, connections',clients)
def idle():
    with socket.create_connection((host,port),timeout=12) as s:
        f=s.makefile('rb')
        s.sendall(b'GET / HTTP/1.1\r\nHost: localhost\r\n\r\n')
        h,body=response(f)
        assert 'connection' not in h
        start=time.monotonic()
        assert not f.read(1)
        elapsed=time.monotonic()-start
        print('Idle close observed after %.3f host seconds'%elapsed)
    p=Passenger('kai');p.login();p.check(540);p.logout()
    print('PASS response on fresh connection after idle close')
pipeline()
simultaneous()
idle()
