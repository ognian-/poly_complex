#!/usr/bin/env python3
"""Execute pre-frozen literal benchmark queries against the current reviewed backend."""
from pathlib import Path
import concurrent.futures, datetime, hashlib, json, subprocess, time
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent

def pin(p):
    raw=p.read_bytes()
    return {'path':str(p.relative_to(ROOT)), 'sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw)}


def run(row):
    argv=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search.py','--config',str(OUT/'frozen/search-current.json'),'query',row['literal_query'],'--reviewed-only','--limit',str(row['display_limit'])]
    started=datetime.datetime.now(datetime.timezone.utc).isoformat(); then=time.monotonic()
    result=subprocess.run(argv,cwd=ROOT,capture_output=True,text=True,timeout=120)
    stem=OUT/'results'/row['client_id']; stem.parent.mkdir(exist_ok=True)
    stdout=stem.with_suffix('.json'); stderr=stem.with_suffix('.stderr.txt')
    stdout.write_text(result.stdout); stderr.write_text(result.stderr)
    return {'client_id':row['client_id'],'argv':argv,'cwd':str(ROOT),'started_at':started,'elapsed_seconds':round(time.monotonic()-then,6),'returncode':result.returncode,'stdout':pin(stdout),'stderr':pin(stderr)}

if __name__=='__main__':
    q=OUT/'questions-v1.json'; rows=json.loads(q.read_text())['queries']
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool: receipts=list(pool.map(run,rows))
    record={'schema':'Theory386BlindExecutionReceipts-v1','questions':pin(q),'script':pin(Path(__file__)),'receipts':receipts,'automatic_promotions':0,'source_exposure':False}
    output=OUT/'execution-receipts-v1.json'; output.write_text(json.dumps(record,indent=2,sort_keys=True)+'\n')
    print(json.dumps(record,indent=2,sort_keys=True))
