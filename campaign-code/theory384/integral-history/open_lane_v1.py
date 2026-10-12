from pathlib import Path
import sys,json,gzip,hashlib,datetime
sys.path.insert(0,'campaign-code/theory381-385/continuation-prep')
from read_inventory_v1 import Adapter
D=Path('campaign-code/theory384/integral-history');A=Adapter('campaign-code/theory384/continuity-prep/adapter-input-v1.json');p=A.compact_lane_payload('integral-history');A.verify()
(D/'full-input-v1.json.gz').write_bytes(gzip.compress(json.dumps(p,sort_keys=True).encode(),mtime=0))
s=dict(counts=A.counts('integral-history'),parents=[{k:r[k] for k in ('commitment_id','question','completion_test','next_action')}for r in p['questions']],source_actions=p['source_actions'],tests=p['newest_root_successor_tests'])
(D/'input-summary-v1.json').write_text(json.dumps(s,indent=2))
portfolio=json.load(open('campaign-code/theory383/root/successor-test-portfolio-v1.json'))
questions=[(str(i+1),portfolio['tests'][i]['experiment']) for i in list(range(9))+[27,30]]
freeze=dict(schema='Theory383IntegralProspectiveQuestions-v1',frozen_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),before_constructor_choice=True,baseline='918eebaeb7f1dac3f7d63c2eb8b85b85b600ddef',questions=[dict(id='t383-i-'+k,question=q,search_terms=q[:180])for k,q in questions],source_choice_not_yet_made=True,counts=A.counts('integral-history'),automatic_promotions=0)
(D/'before-construction-question-freeze-v1.json').write_text(json.dumps(freeze,indent=2))
print(json.dumps(A.counts('integral-history')))
for q in s['parents']:print(q['commitment_id'],q['question'][:220])
print('actions')
for a in p['source_actions']:print(a['inventory_ordinal'],str(a)[:420])
print('test keys',p['newest_root_successor_tests'][0].keys())
