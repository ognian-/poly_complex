"""Correct self-output sealing issue without rewriting the earlier receipt."""
from pathlib import Path
from hashlib import sha256
import json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
def ref(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def write(n,v):
 p=OUT/n
 if p.exists():raise ValueError('append-only output '+n)
 p.write_text(json.dumps(v,indent=2,sort_keys=True)+'\n');return ref(p)
def main():
 previous=OUT/'seal-manifest-v1.json';data=json.loads(previous.read_text());drift=[]
 for frozen in data['files']:
  actual=ref(frozen['path'])
  if actual!=frozen:drift.append(dict(frozen=frozen,actual=actual))
 if {r['frozen']['path']for r in drift}!={'campaign-code/theory365/recurrent/trajectory/seal-v1.log'}:
  raise ValueError('unclassified prior sealing drift')
 failure=write('seal-v1-self-log-failure.json',dict(schema='Theory365SealSelfLogFailure-v1',
   prior=ref(previous),status='PRESERVED-FAILED-SEAL',drift=drift,
   cause='The v1 seal included its own still-open stdout log before the final print. All mathematical/evaluation inputs remained stable.',
   disposition='Append v2 closure after the log closes. Do not mutate v1.',automatic_promotions=0))
 frozen=[ref(p)for p in sorted(OUT.iterdir())if p.is_file()and p.name!='seal-manifest-v2.json']
 for r in frozen:
  if ref(r['path'])!=r:raise ValueError('v2 closure input drift')
 validation=json.loads((OUT/'validation-v1.json').read_text())
 if validation['status']!='PASS':raise ValueError('structural validation failed')
 seal=write('seal-manifest-v2.json',dict(schema='Theory365TrajectoryAdvisorySeal-v2',status='PASS',
   supersedes_advisory_seal=ref(previous),prior_failure=failure,
   evaluation_manifest=ref(OUT/'manifest-v1.json'),source_provenance=ref(OUT/'source-family-provenance-v1.json'),
   structural_validation=ref(OUT/'validation-v1.json'),files=frozen,
   corpus_mutated=False,atlas_mutated=False,source_backend_initialized=False,automatic_promotions=0))
 print(json.dumps(seal,sort_keys=True))
if __name__=='__main__':main()
