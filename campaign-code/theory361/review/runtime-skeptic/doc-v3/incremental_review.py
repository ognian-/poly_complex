"""After root doc3 installation: actual info and one bounded query only."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess

ROOT=Path(__file__).resolve().parents[5]
OWN=Path(__file__).resolve().parent
OUT=OWN/'active-v1'
def digest(p):return sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_bytes())
config=read(ROOT/'search-current.json');snapshot=read(ROOT/'theory361-search-current-v3.json')
assert config==snapshot and config['documentation_revision']['version']==3
assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory361-search-manual-v3.md').read_bytes()
reviews=[read(p) for p in OWN.glob('static-receipt-v*.json')]
approved=next((r for r in reviews if r['approval'] and
    r['configuration']['sha256']==digest(ROOT/'theory361-search-current-v3.json') and
    r['manual']['sha256']==digest(ROOT/'theory361-search-manual-v3.md')),None)
assert approved is not None,'current V3 bytes require exact static approval'
previous=ROOT/'campaign-code/theory361/review/runtime-skeptic/active-v1/actual-runtime-review-final.json'
assert digest(previous)=='4c1b8a6f5e6ab93d31bf65d619ebb91a61aec9af67e5115fc0a11d1ebb178f08'
assert not OUT.exists();OUT.mkdir()
commands=[]
for label,argv in [('info',['info']),('bounded-query',['query','actual root curve graph cycle','--limit','1'])]:
    cmd=['./campaign-code/theory361/run-python.sh','apoly/theory361_search.py',*argv]
    result=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,timeout=300)
    (OUT/(label+'.stdout.json')).write_text(result.stdout)
    (OUT/(label+'.stderr.txt')).write_text(result.stderr)
    assert result.returncode==0,(label,result.stderr)
    packet=json.loads(result.stdout)
    assert type(packet['automatic_promotions']) is int and packet['automatic_promotions']==0 and packet['atlas_mutated'] is False
    assert packet['backend']==config['backend']
    assert packet['configuration']['sha256']==digest(ROOT/'search-current.json')
    if label=='info':assert packet['result']['data']==config['data']
    else:
        found=packet['result'];binding=found['current_manual_receiver_bindings']
        assert binding['native_checker_calls']==0 and binding['query_executes_constructors'] is False
        assert found['retained_question_context']['rows']==[]
        assert found['current_root_adjudication']==config['current_root_adjudication']
        assert found['literature_candidates']['native_checker_calls']==0 and found['literature_candidates']['composable'] is False
    commands.append({'argv':argv,'exit_code':0,'stdout_sha256':digest(OUT/(label+'.stdout.json')),
        'stderr_sha256':digest(OUT/(label+'.stderr.txt')),'backend':packet['backend'],'automatic_promotions':0,
        'atlas_mutated':False,'native_checker_calls':0 if label=='bounded-query' else None})
    print(json.dumps({'label':label,'exit_code':0,'backend':packet['backend']},sort_keys=True),flush=True)
assert digest(previous)=='4c1b8a6f5e6ab93d31bf65d619ebb91a61aec9af67e5115fc0a11d1ebb178f08'
receipt={'schema':'Theory361DocumentationIncrementalActual-v1','authority':'actual doc-only compatibility check; no admission or old constructor replay',
    'automatic_promotions':0,'all_passed':True,'commands':commands,
    'current_config':{'path':'search-current.json','sha256':digest(ROOT/'search-current.json')},
    'snapshot_config':{'path':'theory361-search-current-v3.json','sha256':digest(ROOT/'theory361-search-current-v3.json')},
    'snapshot_manual':{'path':'theory361-search-manual-v3.md','sha256':digest(ROOT/'theory361-search-manual-v3.md')},
    'runtime_manifest':{'path':'theory361-runtime-dependencies.json','sha256':digest(ROOT/'theory361-runtime-dependencies.json')},
    'previous_full_actual_receipt':{'path':str(previous.relative_to(ROOT)),'sha256':digest(previous)},
    'prior_seven_manual_recipes_reused_on_identical_operational_inputs':True,'native_closure_refrozen':False,
    'bounds':['Two new actual commands only; all eleven constructions and seven unchanged recipe receipts remain preserved.',
        'Backend/data/native guards and immutable V2 snapshots unchanged; V3 documentation pointer and bounded advisory query observed.']}
p=OUT/'receipt.json';p.write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
print(json.dumps({'all_passed':True,'commands':2,'receipt':str(p.relative_to(ROOT)),'sha256':digest(p)},sort_keys=True))
