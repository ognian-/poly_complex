"""Execute the predeclared root discovery inquiries; retrieval grants no authority."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import time

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent / 'search'
LEDGER = Path(__file__).resolve().parent / 'prospective-inquiries-v1.json'

def pin(path):
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw), sha256=sha256(raw).hexdigest())

def execute(row):
    start = datetime.now(timezone.utc).isoformat()
    clock = time.monotonic()
    proc = subprocess.run(row['argv'], cwd=ROOT, capture_output=True, text=True, timeout=180)
    stdout = OUT / (row['id'] + '.stdout.json')
    stderr = OUT / (row['id'] + '.stderr.txt')
    stdout.write_text(proc.stdout)
    stderr.write_text(proc.stderr)
    receipt = dict(question_id=row['id'], argv=row['argv'], started_utc=start,
                   elapsed_seconds=time.monotonic()-clock, returncode=proc.returncode,
                   stdout=pin(stdout), stderr=pin(stderr), automatic_promotions=0)
    (OUT / (row['id'] + '.receipt.json')).write_text(json.dumps(receipt, indent=2, sort_keys=True)+'\n')
    return receipt

if __name__ == '__main__':
    opening = json.loads((ROOT/'campaign-code/theory420/root/opening-validation-v1.json').read_text())
    assert opening['status'] == 'PASS'
    OUT.mkdir(exist_ok=True)
    assert not list(OUT.iterdir()), 'Preserve prior executed inquiry evidence'
    ledger = json.loads(LEDGER.read_text())
    with ThreadPoolExecutor(max_workers=2) as pool:
        rows = list(pool.map(execute, ledger['questions']))
    result = dict(schema='Theory420RootInquiryExecution-v1', ledger=pin(LEDGER),
                  receipts=rows, automatic_promotions=0,
                  status='PASS' if all(r['returncode']==0 for r in rows) else 'INSPECT-FAILURES')
    (OUT/'execution-v1.json').write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
    print(json.dumps(dict(status=result['status'], queries=len(rows), receipt=pin(OUT/'execution-v1.json'))))
