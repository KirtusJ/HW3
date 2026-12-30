import os,http.client as http,sys
c=http.HTTPConnection('127.0.0.1',int(os.environ['PORT']),timeout=6)
for path in ['/who','/state','/next/0907','/next?at=0907','/who']:
 c.request('GET',path)
 r=c.getresponse()
 s=r.read().decode()
 print(r.status,r.getheader("Server"),path,s)
 assert r.status==200
 if path.startswith('/next'):
    assert '<h1>09:'+sys.argv[1]+'</h1>' in s and 'Revision 0' in s
print('PASS targeted schedule',sys.argv[1])
