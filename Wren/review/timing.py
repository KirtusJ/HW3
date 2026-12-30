"""Offline timings of our own QEMU synthetic Pulse traffic only."""
import struct,sys,re
d=open(sys.argv[1],'rb').read()
offset=24
flows={}
allflows=[]
while offset+16<=len(d):
    t,u,n,_=struct.unpack_from('<IIII',d,offset)
    p=d[offset+16:offset+16+n]
    offset+=16+n
    if len(p)<54 or p[12:14]!=b'\x08\x00' or p[23]!=6: continue
    q=p[14+4*(p[14]&15):]
    src,dst=struct.unpack_from('>HH',q)
    if 8000 not in (src,dst): continue
    keyport=dst if src==8000 else src
    if keyport not in flows or (q[13]&2 and dst==8000 and "response" in flows[keyport]):
        flows[keyport]={}
        allflows.append(flows[keyport])
    f=flows[keyport]
    ts=t*1000000+u
    flags=q[13]
    data=q[(q[12]>>4)*4:]
    if flags&2:
        key='synack' if src==8000 else 'syn'
        f.setdefault(key,[]).append(ts)
    if flags&16 and dst==8000: f.setdefault('ack',ts)
    if data.startswith(b'GET /pulse?round='):
        f['id']=int(data.split(b'=')[1].split()[0])
        f.setdefault('get',ts)
    if data.startswith(b'HTTP/'): f.setdefault('response',ts)
origin=min(f["syn"][0] for f in allflows if "syn" in f)
print('round syn_count synack_count syn_to_synack_us synack_to_ack_us ack_to_get_us get_to_header_us syn_to_header_us syn_relative_us')
for f in sorted(allflows,key=lambda x:x.get('id',0)):
    if 'id' not in f or 'response' not in f: continue
    a,b,c,g,z=f['syn'][0],f['synack'][0],f['ack'],f['get'],f['response']
    print(f['id'],len(f['syn']),len(f['synack']),b-a,c-b,g-c,z-g,z-a,a-origin)
