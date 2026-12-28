"""Host QA only. Run from the project root on Linux, with Humboldt 0.6 on PATH."""
import gzip
import hashlib
import os
import random
import statistics
import subprocess
import tempfile
import time
from pathlib import Path

H = os.environ.get('HUMBOLDT', 'humboldt')
rng = random.Random(306)
def launch(cmd, jobs=1):
    start = time.perf_counter_ns()
    output = subprocess.check_output(cmd, env=dict(os.environ, WH_JOBS=str(jobs)))
    return (time.perf_counter_ns()-start)/1e6, output

def bench(cases, repeats, file=None):
    samples = {k: [] for k in cases}
    digest = {}
    for i in range(repeats+1):
        order = list(cases)
        rng.shuffle(order)
        for k in order:
            ms, data = launch(*cases[k])
            if file:
                data = file.read_bytes()
            h = hashlib.sha256(data).hexdigest()
            if not i:
                digest[k] = h
                print(k, len(data), len(gzip.compress(data, compresslevel=9, mtime=0)), h[:16])
            else:
                assert digest[k] == h
                samples[k].append(ms)
    if file:
        assert set(digest.values()) == {hashlib.sha256(Path('index.html').read_bytes()).hexdigest()}
    for name, values in samples.items():
        lo, mid, hi = statistics.quantiles(values, n=4, method='inclusive')
        print(f'{name} n={repeats} wall ms {lo:.3f} / {mid:.3f} / {hi:.3f}')

print('Raw bytes, gzip9 bytes and SHA-256 prefix. Wall ms p25 / median / p75.')
print('One warm-up per case excluded. Randomized order within each block. Includes process start.')
old = [H, 'run', 'tests/reference/Web01.hn', 'tests/reference/ride01.wh']
new = [H, 'run', 'src/Web.hn', old[-1]]
bench({'0.1': (old,), '0.2': (new,), '0.2-single': (new+['=single'],)}, 25)
with tempfile.TemporaryDirectory() as root:
    file = Path(root)/'example.html'
    bench({f'build-{n}': (['./wh','build',file],n) for n in (1,2,4,8)}, 9, file)
