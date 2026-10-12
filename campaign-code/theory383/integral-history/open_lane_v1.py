from pathlib import Path
import sys,json,gzip,hashlib,datetime
sys.path.insert(0,'campaign-code/theory381-385/continuation-prep')
from read_inventory_v1 import Adapter
D=Path('campaign-code/theory383/integral-history');A=Adapter('campaign-code/theory383/continuity-prep/adapter-input-v1.json');p=A.compact_lane_payload('integral-history');A.verify()
(D/'full-input-v1.json.gz').write_bytes(gzip.compress(json.dumps(p,sort_keys=True).encode(),mtime=0))
s=dict(counts=A.counts('integral-history'),parents=[{k:r[k] for k in ('commitment_id','question','completion_test','next_action')}for r in p['questions']],source_actions=p['source_actions'],tests=p['newest_root_successor_tests'])
(D/'input-summary-v1.json').write_text(json.dumps(s,indent=2))
questions=[('work2','Classify actual remaining negative half-square integer sectors, then inspect anisotropic walls rather than extrapolate zero sector.'),('coherence','Construct fifth ordered integral A-infinity comparison and identify actual relative puncture DGA transfer.'),('minimizer','Compute degree-two two-edge complete fibres and geometric cellular stabilizers.'),('lie','Compute full weight9 integer kernel and boundary lattice before weight10.'),('exterior','Construct full second syzygy and power comparison for nonprincipal integral exterior module.'),('recorder','Test rational initialized encoder extension of polynomial obstruction and actual length/history extra register.'),('eml','Test scaled products or explicit changed receiver retaining actual source register updates; original inverse obstruction is consumed.'),('building','Construct seven-coset integral chain correspondence and coefficient cocycle on Q2 building.'),('contact','Construct graph-contact actual cellular maps, coherent based homotopies and top-degree transport for t1 to Z quotient.'),('history','Apply source mechanisms and changed guards to all inherited literal bindings and actions, retaining original event and coefficient data.')]
freeze=dict(schema='Theory383IntegralProspectiveQuestions-v1',frozen_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),before_constructor_choice=True,baseline='520e1d881b154f6eb9346ecc8641a5f84261555d',questions=[dict(id='t383-i-'+k,question=q,search_terms=k+' integral actual receiver obstruction')for k,q in questions],source_choice_not_yet_made=True,counts=A.counts('integral-history'),automatic_promotions=0)
(D/'before-construction-question-freeze-v1.json').write_text(json.dumps(freeze,indent=2))
print(json.dumps(A.counts('integral-history')))
for q in s['parents']:print(q['commitment_id'],q['question'][:220])
print('actions')
for a in p['source_actions']:print(a['inventory_ordinal'],str(a)[:420])
print('test keys',p['newest_root_successor_tests'][0].keys())
