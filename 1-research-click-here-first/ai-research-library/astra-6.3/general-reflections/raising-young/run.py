"""Run world blocks independently, then join in numerical order."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess,sys,tempfile,os
here=Path(__file__).resolve().parent
os.chdir(here)
count,workers,seed=4000,6,2026
if len(sys.argv)>1: count=int(sys.argv[1])
if len(sys.argv)>2: workers=int(sys.argv[2])
if len(sys.argv)>3: seed=int(sys.argv[3])
assert count>0 and workers>0
with tempfile.TemporaryDirectory(dir=here) as folder:
    def block(first):
        out=Path(folder)/str(first)
        with out.open('wb') as f:
            subprocess.run(['./care', str(first),str(min(first+100,count)),str(seed)],stdout=f,check=True)
        return out
    with ThreadPoolExecutor(workers) as pool,(Path(folder)/'merged.csv').open('wb') as merged:
        for k,out in enumerate(pool.map(block,range(0,count,100))):
            with out.open('rb') as f:
                if k: f.readline()
                merged.write(f.read())
            if k%4==3: print('Completed',min(count,100*(k+1)),flush=True)
    os.replace(Path(folder)/'merged.csv',here/'worlds.csv')
