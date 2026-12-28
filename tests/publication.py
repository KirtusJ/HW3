"""Challenge synchronized publication with distinct source versions and failing workers."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess as sp,shutil,hashlib,time,os
from concurrent.futures import ThreadPoolExecutor
from collections import Counter
cwd=Path.cwd()
with TemporaryDirectory(dir=cwd,prefix='apps with spaces ') as t:
    t=Path(t)
    work=t/'temp work';work.mkdir()
    dest=t/'the output.html'
    for name in ('Alpha','Beta','Broken'):
        (t/name).mkdir()
        for f in ('Build.mk','wh'):shutil.copy2(cwd/f,t/name/f)
        shutil.copytree(cwd/'src',t/name/'src')
    score=t/'Beta'/'src'/'Ride.wh'
    score.write_text(score.read_text().replace('12000','11999'))
    bad=t/'Broken'/'src'/'Ride.wh'
    bad.write_text(bad.read_text()+'\nturn damaged -1 0 0 0\n')
    def pub(name,i):
        cmd=[str(t/name/'wh'),'build',str(dest)]
        q=sp.run(cmd,capture_output=True,env=dict(os.environ,WH_JOBS=str(i),TMPDIR=str(work)),timeout=20)
        assert (q.returncode==0)==(name!='Broken'),(q.stderr[:200],name)
        return name
    h=lambda:hashlib.sha256(dest.read_bytes()).hexdigest()
    ok={}
    for n in ('Alpha','Beta'):
        pub(n,1);ok[h()]=n
    assert len(ok)==2
    incumbent=h();pub('Broken',4);assert h()==incumbent
    names=('Alpha','Beta','Broken','Beta','Alpha','Broken')*3
    obs=Counter()
    with ThreadPoolExecutor(max_workers=4) as pool:
        jobs=[pool.submit(pub,n,i%8+1) for i,n in enumerate(names)]
        while not all(j.done() for j in jobs):
            result=h()
            assert result in ok,result
            obs[ok[result]]+=1
        for j in jobs:j.result()
    assert not list(work.iterdir()) and not list(t.glob('.wh.*'))
    print('Prior output after failed build preserved. 18 publication attempts in 4 clients, 12 valid, 6 failing. No residual temp output. Counts:',dict(obs),'distinct checksums:',ok)
