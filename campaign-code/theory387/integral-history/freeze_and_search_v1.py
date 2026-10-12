from pathlib import Path
import sys,json,gzip,hashlib,subprocess,datetime
D=Path(__file__).resolve().parent
A=json.load(open('campaign-code/theory387/continuity-prep/assignment-integral-history-v1.json'))
def pin(p):
 b=Path(p).read_bytes();return {'path':str(p),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
freeze={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'baseline':'41e7f581721a6115b1001485f7c8d9141022e03d','assignment':pin('campaign-code/theory387/continuity-prep/assignment-integral-history-v1.json'),'blind':pin('campaign-code/theory387/blind/seal-v1.json'),'search':pin('search-current.json'),'questions':[{k:r['original_test'][k] for k in ('id','experiment','exact_current_guard','cheapest_falsifier','missing_producer_and_reopening_trigger','source_action_ordinals')}|{'ordinal':r['original_ordinal']} for r in A['tests']],'literal_actions':A['original_literal_source_action_assignments'],'constructors_not_selected':True,'authority':'prospective research questions only','automatic_promotions':0}
(D/'before-construction-questions-v1.json').write_text(json.dumps(freeze,indent=2))
rows=[]
for q in freeze['questions']:
 query=q['id'].replace('-',' ')
 for kind,argv in [('atlas',['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_qualified.py','query',query,'--reviewed-only','--limit','5']),('corpus',['./campaign-code/theory361/run-python.sh','apoly/corpus_card_search.py',query,'--limit','4'])]:
  p=subprocess.run(argv,text=True,capture_output=True,timeout=90)
  rows.append({'id':q['id'],'kind':kind,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'argv':argv,'exit':p.returncode,'stdout':p.stdout,'stderr':p.stderr})
  print(q['ordinal'],kind,p.returncode,flush=True)
(D/'prospective-searches-v1.json').write_text(json.dumps(rows,indent=2))
sys.path.insert(0,'campaign-code/theory387/continuity-prep')
from read_inventory_v1 import Adapter
ad=Adapter('campaign-code/theory387/continuity-prep/adapter-input-v2.json')
a=ad.assignment('integral-history');bindings=[]
for i in a['owned_incidence_indices']:
 e=ad.inventory['incidences'][i];p=ad.binding_payload(e['commitment_id'],e['facet_id'],all_contexts=True)
 # Preserve exact complete payload; do not equate contextual tests with applications.
 bindings.append(p)
(D/'all750-literal-bindings-v1.json.gz').write_bytes(gzip.compress(json.dumps(bindings,sort_keys=True).encode(),mtime=0))
(D/'literal-actions-v1.json').write_text(json.dumps([{'ordinal':i,**ad.actions[i]} for i in a['owned_source_action_indices']],indent=2))
print('bindings',len(bindings),'actions',len(a['owned_source_action_indices']),flush=True)
