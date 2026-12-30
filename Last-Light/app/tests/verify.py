"""Replay each native Lattice lock, verify receipts and match the cited bytes."""
from pathlib import Path
import tempfile,hashlib,json,subprocess,sys,os
root=Path(__file__).resolve().parents[1]
folder=root/'lattice'
cli=root/'tools/lattice/lattice'
os.environ['PYTHONDONTWRITEBYTECODE']='1'
def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def read(p):return json.loads(p.read_bytes())
def require(value,detail):
    if not value:raise ValueError(detail)
def source(point,name):
    alternate={
        ('point0','review/Pair.iso'):'Comparison.iso',
        ('point0','review/src/service.txt'):'evidence/paired-service.txt',
        ('point0','review/tests/live.py'):'tests/live.py',
        ('point2','final/src/views.txt'):'evidence/earlyview.txt',
        ('point2','final/src/session.txt'):'evidence/alpha/session.txt',
        ('point3','final/tests/network.py'):'evidence/alpha/network.py'}
    path=root/alternate.get((point,name),name.removeprefix('final/'))
    require(path.resolve().is_relative_to(root),'outside archive')
    return path
live=read(folder/'live.json')
checked=0
with tempfile.TemporaryDirectory() as d:
    for i,lock in enumerate(live['locks']):
        name='B'+str(i)
        directory=folder/name
        db=Path(d)/(name+'.json')
        def call(*args):
            return json.loads(subprocess.check_output([sys.executable,'-B',cli,'--db',db,*args]))
        saved=directory/'workspace.json'
        doc=read(saved)
        require(doc['locks']==live['locks'][:i+1] and lock['name']==name and doc['heads']==lock['heads'],name+' history')
        require(doc['revisions']==live['revisions'][:len(doc['revisions'])],name+' revisions')
        require(call('import',saved)['ok'],name+' import')
        receipt=read(directory/'receipt.json')
        require(call('verify')==receipt[0],name+' verify')
        packet=directory/'packet.json'
        require(call('check-packet',packet,'--against','--sha256',receipt[1]['sha256'])==receipt[1],name+' packet')
        point='point'+str(i)
        rev=next(r for r in doc['revisions'] if r['id']==point)
        files=rev['payload']['sha256']
        for path,digest in files.items():
            require(sha(source(point,path))==digest,path)
        print(name,'PASS',len(files),'citations',rev['title'])
        checked+=len(files)
require(live==doc,'latest')
print('PASS',len(live['locks']),'Lattice baselines and',checked,'file references')

