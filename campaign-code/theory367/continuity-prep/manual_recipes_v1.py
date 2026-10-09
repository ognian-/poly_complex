"""Actual seven non-native CLI recipes; native receipts are collected separately."""
import concurrent.futures
import json
import shlex
import subprocess
import sys
import time
from pathlib import Path
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'recurrent'))
from common_v1 import ROOT,pin,read,canonical

def write_new(path,value):
    with path.open('xb')as f:f.write(canonical(value)+b'\n')
    return pin(path)

OWN=ROOT/'campaign-code/theory367/postchange/manual-recipes-v1'
manual=(ROOT/'theory367-search-manual-v2.md').read_text()
commands=[x for x in manual.splitlines() if x.startswith('./campaign-code/theory361/run-python.sh') and ' native ' not in x]
assert len(commands)==7
OWN.mkdir(exist_ok=True)
for i in range(len(commands)):
    for suffix in ('stdout.json','stderr.txt'):
        path=OWN/f'{i:02d}.{suffix}'
        if path.exists():assert path.stat().st_size==0
        else:path.touch(exist_ok=False)
write_new(OWN/'freeze.json',dict(schema='Theory367ManualRecipeFreeze-v1',automatic_promotions=0,
    manual=pin('theory367-search-manual-v2.md'),config=pin('theory367-search-current-v2.json'),
    commands=commands,native_recipes_executed_by='independent runtime operator role; separate actual CLI receipts',
    scheduling='Three independent actual CLI processes; all paths precreated before initialization.',
    constructors_selected=False))

def one(item):
    i,command=item;t=time.monotonic()
    with (OWN/f'{i:02d}.stdout.json').open('wb')as out,(OWN/f'{i:02d}.stderr.txt').open('wb')as err:
        p=subprocess.run(shlex.split(command),cwd=ROOT,stdout=out,stderr=err)
    output=read(OWN/f'{i:02d}.stdout.json')
    assert p.returncode==0,(i,p.returncode)
    assert isinstance(output,dict)
    row=dict(index=i,command=command,status='PASS',returncode=p.returncode,
        stdout=pin(OWN/f'{i:02d}.stdout.json'),stderr=pin(OWN/f'{i:02d}.stderr.txt'),
        wall_seconds=round(time.monotonic()-t,3),actual_cli=True,automatic_promotions=0)
    print('ACTUAL MANUAL',i,'PASS',row['wall_seconds'],flush=True)
    return row

rows=[];errors=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=3)as pool:
    pending={pool.submit(one,(i,c)):i for i,c in enumerate(commands)}
    for future in concurrent.futures.as_completed(pending):
        try:rows.append(future.result())
        except BaseException as e:errors.append(dict(index=pending[future],exception=type(e).__name__,reason=str(e)))
write_new(OWN/'receipt.json',dict(schema='Theory367ActualManualRecipeReceipt-v1',status='PASS'if len(rows)==7 and not errors else'FAIL',
    automatic_promotions=0,rows=sorted(rows,key=lambda r:r['index']),errors=errors,all_cli_processes_closed=True,
    actual_default_config=pin('search-current.json'),native_recipes_separate=True))
if errors:raise SystemExit(1)
