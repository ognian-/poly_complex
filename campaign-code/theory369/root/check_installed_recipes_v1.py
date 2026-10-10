"""Actual installed recipes for the new wrapper and its authority boundary."""
from pathlib import Path
from hashlib import sha256
import json
import subprocess
import time

ROOT=Path(__file__).resolve().parents[3]
OUT=ROOT/'campaign-code/theory369/root/installed-recipes-v1'
OUT.mkdir(parents=True,exist_ok=True)


def pin(path):
    raw=path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)),bytes=len(raw),sha256=sha256(raw).hexdigest())


ids=['369-geometry-pure-primitive-CM11-four-kernel-cycle',
     '369-geometry-literal-cubic329-modular-plane-seeds',
     't369-actual-full-group-von-Neumann-relative-Gamma',
     't369-actual-spin-fibre-square-full-jet-ramification-defect',
     't369-algebraic-real-operation-DAG-equality-fragment']
commands=[['info']]+[['query',i,'--reviewed-only','--limit','4'] for i in ids]
commands.append(['query',ids[2],'--limit','4'])
rows=[]
for i,args in enumerate(commands):
    cmd=['./campaign-code/theory361/run-python.sh','apoly/atlas_search.py',*args]
    started=time.perf_counter()
    result=subprocess.run(cmd,cwd=ROOT,capture_output=True,timeout=420)
    stdout=OUT/f'{i:02d}-stdout.json';stderr=OUT/f'{i:02d}-stderr.txt'
    stdout.write_bytes(result.stdout);stderr.write_bytes(result.stderr)
    assert result.returncode==0,(cmd,result.returncode,result.stderr[:1000])
    packet=json.loads(result.stdout);reviewed=packet['result']['reviewed_frontier']
    assert packet['automatic_promotions']==0 and packet['atlas_mutated'] is False
    if args[0]=='query':
        assert reviewed['matches'][0]['id']==args[1]
        assert reviewed['matches'][0]['exact_address'] is True
        assert all(r['record']['semantic_executable'] is False and r['record']['full_parent_closed'] is False
                   for r in reviewed['matches'])
        assert reviewed['native_checker_calls']==0 and reviewed['automatic_promotions']==0
        if '--reviewed-only' in args:
            assert set(packet['result'])=={'reviewed_frontier'}
            assert reviewed['Source_instances']==0
        else:
            assert len(packet['result'])>1,'Inherited Source output lost'
    else:
        assert reviewed['records']==45
    rows.append(dict(command=cmd,returncode=result.returncode,elapsed_seconds=time.perf_counter()-started,
                     stdout=pin(stdout),stderr=pin(stderr),status='PASS'))
    print(json.dumps(dict(recipe=i,status='PASS',elapsed=rows[-1]['elapsed_seconds'])),flush=True)

receipt=dict(schema='Theory369ActualInstalledRecipes-v1',status='PASS',rows=rows,
             actual_subprocesses=len(rows),reviewed_only_queries=5,full_Source_wrapper_queries=1,
             Source_backend_and_native_data_unchanged=True,automatic_promotions=0,
             native_execution_requested=False,
             configuration=pin(ROOT/'theory369-search-current-v1.json'),
             manual=pin(ROOT/'theory369-search-manual-v1.md'))
(OUT/'receipt.json').write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status='PASS',recipes=len(rows),receipt=pin(OUT/'receipt.json')),indent=2))
