"""Execute only the sealed six blind nonliterature interface requests."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import contextlib
import io
import json
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
FREEZE_SHA='791d4f60ba105a0708f2df1349e0acdb0ee8ff5b0dcfbd63c7773f5a84c751d4'
raw=(OUT/'query-freeze.json').read_bytes()
assert sha256(raw).hexdigest()==FREEZE_SHA, 'changed query freeze'
freeze=json.loads(raw)
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()==freeze['repository_commit']
for ref in list(freeze['baseline_operational_pins'].values())+freeze['implementation_and_policy_pins']:
    assert sha256((ROOT/ref['path']).read_bytes()).hexdigest()==ref['sha256'],ref['path']
assert len(freeze['queries'])==6
assert not (OUT/'execution-index.json').exists(), 'append-only execution already exists'
sys.path.insert(0,str(ROOT/'apoly'))
# No verifier monkeypatching: use the current CLI's normal config loading,
# AtlasObjectBoundSearch initialization, service verification and dispatch.
import theory361_search
records=[]
for request in freeze['queries']:
    assert sha256((ROOT/request['given_path']).read_bytes()).hexdigest()==request['given_pin']['sha256']
    stdout=io.StringIO();stderr=io.StringIO()
    begun=datetime.now(timezone.utc).isoformat()
    print('Executing frozen interface request: '+request['id'],flush=True)
    with contextlib.redirect_stdout(stdout),contextlib.redirect_stderr(stderr):
        code=theory361_search.main(request['argv'])
    ended=datetime.now(timezone.utc).isoformat()
    stdout_path=OUT/(request['id']+'.stdout.json')
    stderr_path=OUT/(request['id']+'.stderr.txt')
    stdout_path.write_text(stdout.getvalue());stderr_path.write_text(stderr.getvalue())
    output=json.loads(stdout.getvalue()) if stdout.getvalue().strip() else None
    records.append(dict(id=request['id'],argv=request['argv'],begin_utc=begun,end_utc=ended,exit_code=code,
        stdout=dict(path=str(stdout_path.relative_to(ROOT)),sha256=sha256(stdout_path.read_bytes()).hexdigest(),bytes=stdout_path.stat().st_size),
        stderr=dict(path=str(stderr_path.relative_to(ROOT)),sha256=sha256(stderr_path.read_bytes()).hexdigest(),bytes=stderr_path.stat().st_size)))
    if code==0:
        result=output['result']
        assert output['automatic_promotions']==0 and output['atlas_mutated'] is False
        assert result['checker_calls']==0 and result['automatic_promotions']==0
        assert all(x['payload_guards_checked'] is False for x in result['requests'])
        assert all(x['requires_independent_goal_and_explicit_execution'] is True for x in result['requests'])
    print(json.dumps({'id':request['id'],'exit_code':code,
        'requests':len(output['result']['requests']) if code==0 else None,
        'holes':len(output['result']['holes']) if code==0 else None}),flush=True)
index=dict(schema='Theory362BlindOrthogonalExecutionIndex-v1',query_freeze_sha256=FREEZE_SHA,
    repository_commit=freeze['repository_commit'],normal_initialization=True,verifier_bypassed=False,
    wrapper='./campaign-code/theory361/run-python.sh',cli='apoly/theory361_search.py',
    portfolio_queries=len(records),native_checker_calls=0,source_or_corpus_advisory_queries=0,
    automatic_promotions=0,records=records)
(OUT/'execution-index.json').write_text(json.dumps(index,sort_keys=True,indent=2)+'\n')
print('Frozen blind orthogonal portfolio executed.',flush=True)
