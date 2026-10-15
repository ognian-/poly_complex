"""Append-only retrieval amendment after measured full-query budget stops."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from hashlib import sha256
import json
import os
from pathlib import Path
import signal
import subprocess
import time

ROOT = Path(__file__).resolve().parents[3]
D = Path(__file__).resolve().parent
OUT = D/'search-reviewed-v2'

def pin(path):
    b=path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())

def execute(row):
    start=time.monotonic()
    p=subprocess.Popen(row['argv'],cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.PIPE,
                       text=True,start_new_session=True)
    stopped=False
    try:
        stdout,stderr=p.communicate(timeout=120)
    except subprocess.TimeoutExpired:
        stopped=True
        os.killpg(p.pid,signal.SIGTERM)
        stdout,stderr=p.communicate()
    a=OUT/(row['id']+'.stdout.json');b=OUT/(row['id']+'.stderr.txt')
    a.write_text(stdout);b.write_text(stderr)
    return dict(question_id=row['id'],argv=row['argv'],returncode=p.returncode,
                stopped_at_budget=stopped,elapsed_seconds=time.monotonic()-start,
                stdout=pin(a),stderr=pin(b),automatic_promotions=0)

if __name__=='__main__':
    original=json.loads((D/'prospective-inquiries-v1.json').read_text())
    questions=[]
    for row in original['questions']:
        q=dict(row);q['argv']=row['argv']+['--reviewed-only'];questions.append(q)
    OUT.mkdir(exist_ok=True)
    assert not list(OUT.iterdir())
    amendment=dict(schema='Theory420RootRetrievalBudgetAmendment-v1',
        frozen_utc=datetime.now(timezone.utc).isoformat(),original=pin(D/'prospective-inquiries-v1.json'),
        original_stop=pin(D/'search/budget-stop-v1.json'),runner=pin(Path(__file__)),
        questions=questions,per_query_timeout_seconds=120,parallel_queries=2,
        reason='Full-query Source backend exceeded180s; use explicit reviewed-library scope and process-group bounds. This narrows visibility and supplies no claim about absent literature or native routes.',
        candidate_chronology='The NS radical candidate was derived from inherited equations while full queries were pending; it is not a discovery credited to these later query outputs.',
        automatic_promotions=0)
    (OUT/'prospective-amendment-v1.json').write_text(json.dumps(amendment,sort_keys=True,indent=2)+'\n')
    with ThreadPoolExecutor(max_workers=2) as pool:
        rows=list(pool.map(execute,questions))
    result=dict(schema='Theory420RootNarrowInquiryExecution-v1',
                amendment=pin(OUT/'prospective-amendment-v1.json'),receipts=rows,
                status='PASS' if all(r['returncode']==0 for r in rows) else 'INSPECT-FAILURES',
                automatic_promotions=0)
    (OUT/'execution-v1.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
    print(json.dumps(dict(status=result['status'],queries=len(rows),receipt=pin(OUT/'execution-v1.json'))))
