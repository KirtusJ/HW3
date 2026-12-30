"""Post-process the three paced client runs. Slow threshold chosen after the first two."""
import csv, pathlib,statistics
root=pathlib.Path(__file__).resolve().parents[1]/'evidence'
print('run,request_position,GETs,median_ms,p95_ms,max_ms,over_200ms')
for run in ('steady','repeat','staggered','offset-repeat'):
    with (root/run/'steady.csv').open() as f:
        rows=[r for r in csv.DictReader(f) if r['method']=='GET']
    assert len(rows)==1920
    for mode in ['all','new','reused']:
        vals=sorted(float(r['elapsed_ms']) for r in rows if mode=='all' or (mode=='new')==(r['sequence']=='1'))
        print(run,mode,len(vals),round(statistics.median(vals),3),vals[(95*len(vals)-1)//100],max(vals),sum(t>200 for t in vals),sep=',')
