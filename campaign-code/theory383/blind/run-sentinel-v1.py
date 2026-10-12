"""Run exactly the four already-frozen read-only reviewed queries."""
from pathlib import Path
import concurrent.futures, datetime, hashlib, json, os, subprocess, time

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
def pin(p):
    raw=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
prospective=OUT/'prospective-questions-v1.json'
frozen=json.loads(prospective.read_text())
assert pin(prospective)['sha256']=='69a56b66be2ab755c2e3b3eef8e70a22746251480e81c44485b39a5ea1c236cf'
for p in json.loads((OUT/'input-pins-v1.json').read_text())['files']:
    assert pin(ROOT/p['path'])==p,p['path']

def run(client):
    command=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search.py',
        '--config','theory382-search-current-v1.json','query',client['question'],'--reviewed-only','--limit','6']
    started=datetime.datetime.now(datetime.timezone.utc).isoformat()
    t=time.monotonic()
    p=subprocess.run(command,cwd=ROOT,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'),capture_output=True,timeout=90)
    path=OUT/(client['client_id']+'-query-v1.json')
    with path.open('xb') as f:f.write(p.stdout)
    err=OUT/(client['client_id']+'-stderr-v1.txt')
    with err.open('xb') as f:f.write(p.stderr)
    assert p.returncode==0,(client['client_id'],p.stderr)
    result=json.loads(p.stdout)['result']['reviewed_frontier']
    assert result['native_checker_calls']==result['Source_instances']==result['automatic_promotions']==result['atlas_mutations']==0
    return dict(client_id=client['client_id'],command=command,started_at_utc=started,
        elapsed_seconds=round(time.monotonic()-t,6),exit_code=p.returncode,output=pin(path),stderr=pin(err),
        library_records=result['library_records'],eligible_records=result['eligible_records'],
        top_ids=[m['id'] for m in result['matches']],
        query_authority='read-only reviewed retrieval; no proof or new producer')

with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
    receipts=list(pool.map(run,frozen['clients']))
for p in json.loads((OUT/'input-pins-v1.json').read_text())['files']:
    assert pin(ROOT/p['path'])==p,p['path']
receipt=dict(schema='Theory383BlindActualQueries-v1',prospective_questions=pin(prospective),
    queries=receipts,query_count=4,automatic_promotions=0,all_pins_unchanged=True,
    native_Source_instances=0,mathematical_service_executions=0)
with (OUT/'actual-queries-v1.json').open('x') as f:json.dump(receipt,f,sort_keys=True,indent=2);f.write('\n')
print(json.dumps(receipt,indent=2))
