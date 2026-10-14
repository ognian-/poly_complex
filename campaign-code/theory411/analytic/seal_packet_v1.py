"""Seal only this advisory lane; do not mutate global campaign records."""
from pathlib import Path
import hashlib, json

D = Path(__file__).resolve().parent
ROOT = D.parents[2]
def pin(path):
    data = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(data), sha256=hashlib.sha256(data).hexdigest())

validation = json.loads((D/'packet-validation-v1.json').read_text())
assert validation['status'] == 'PASS'
packet = json.loads((D/'advisory-packet-v1.json').read_text())
packet['validation'] = pin(D/'packet-validation-v1.json')
packet['authority'] = 'Advisory written arguments, exact algebra, interval certificates and source-mechanism probes. Root adjudication and independent mathematical review are required.'
packet['qualification_status'] = dict(historical_qualifications_retained=38, changed_scoped_proposals_only=True, broad_parent_closures=0, native_composition=False, public_registration=False, separately_callable_candidate=True)
(D/'advisory-packet-v1.json').write_text(json.dumps(packet, indent=2, sort_keys=True)+'\n')
files = [pin(path) for path in sorted(D.iterdir()) if path.is_file() and path.name != 'seal-v1.json']
seal = dict(schema='Theory411AnalyticAdvisorySeal-v1', baseline_commit='a5ae3ea7523f20d86274eebd76cefad3e62d6563', files=files,
            manifest_sha256=hashlib.sha256(json.dumps(files, sort_keys=True, separators=(',',':')).encode()).hexdigest(),
            file_count=len(files), status='SEALED_ADVISORY', automatic_promotions=0,
            note='The seal freezes evidence and references, not mathematical approval. No atlas, ledger, current, commit or push mutation is performed.')
(D/'seal-v1.json').write_text(json.dumps(seal, indent=2)+'\n')
print(json.dumps({key:seal[key] for key in ['status','file_count','manifest_sha256']}, indent=2))
