"""Validate every frozen local analytic artifact; no writes or promotion."""
from pathlib import Path
import hashlib, json

D = Path(__file__).resolve().parent
ROOT = D.parents[2]
seal = json.loads((D / 'seal-v1.json').read_text())
for row in seal['files']:
    p = ROOT / row['path']
    b = p.read_bytes()
    assert len(b) == row['bytes'] and hashlib.sha256(b).hexdigest() == row['sha256'], str(p)
assert seal['automatic_promotions'] == 0
print(json.dumps({'status':'PASS','files':len(seal['files']),'automatic_promotions':0}))
