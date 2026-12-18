import os
import sys
import subprocess


def test_process_reproduction():
    code = """
import json
from tools.contrasts import contrasts,w
c=dict(w.config('WAVE_DEVELOPMENT'),family='A',matrix=2)
splits=list(w.splits(c))
a={s:i for i,r,y in splits for s in r if r[s]=='test'}
rows={}
for m in ['MFCC','MFCC-full']:
 for j,d in enumerate(w.wav.conditions(c)):
    if d!='aug':
        rows[m+'/42/'+d+'/A0']={s:dict(fold=i,p=((int(s,16)+j)%17)/17) for s,i in a.items()}
# Also reverse every input table to check order independence directly.
out=contrasts(rows,c)
assert len(out)==57 and out==contrasts({k:dict(reversed(v.items())) for k,v in rows.items()},c)
print(json.dumps([out,list(a.items()),[w.fingerprint(r) for _,r,_ in splits]],sort_keys=True))
"""
    assert (
        len(
            {
                subprocess.check_output(
                    [sys.executable, "-c", code],
                    env=dict(os.environ, PYTHONHASHSEED=str(seed)),
                )
                for seed in (1, 2, 73)
            }
        )
        == 1
    )
