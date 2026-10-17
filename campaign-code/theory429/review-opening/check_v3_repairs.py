"""Independent changed-boundary checks; no429 projection or opening."""
from pathlib import Path
from hashlib import sha256
from unittest.mock import patch
import importlib.util,json
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;O=D.parent/'opening-engineering'
# Reuse only construction of the small mock input documents, not previous controls.
ns={"__file__":str(D/'check_v2_boundaries.py')}
exec((D/'check_v2_boundaries.py').read_text().split('results=[]')[0],ns)
a,old,contract,freeze,docs,BoundaryStore=[ns[k]for k in ['a','old','contract','freeze','docs','BoundaryStore']]
s=importlib.util.spec_from_file_location('opening429_v3_independent',O/'opening_v3.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
ref=ns['ref'];a['implementation']=m.pin(m.SELF);docs['synthetic-helper_review']['implementation']=m.pin(m.SELF);docs['synthetic-projection_coverage']['implementation']=m.pin(m.SELF)
expected='campaign-code/theory429/root/preopening-frontier-pointer-v1.json';a['predecessor_pointer']=ref(expected)
freeze['dependency_comparison']=ref('synthetic-dependency-comparison');freeze['artifacts']=[freeze['dependency_comparison']]
results=[]
# Only the future snapshot existence is simulated; location() and every actual predicate execute.
real_is_file=Path.is_file
def is_file(p):return True if p==R/expected else real_is_file(p)
with patch.object(m,'scope_inputs',return_value=(old,{},[])),patch.object(Path,'is_file',is_file):
 m.admission(BoundaryStore(),'synthetic-admission');results.append(dict(case='valid-canonical-frozen-snapshot',accepted=True,actual_snapshot_created=False))
 for label,path in [('literal-live','research-frontier-current.json'),('absolute-live',str(R/'research-frontier-current.json')),('other-snapshot','campaign-code/theory429/root/other.json')]:
  a['predecessor_pointer']=ref(path)
  try:m.admission(BoundaryStore(),'synthetic-admission')
  except ValueError as e:results.append(dict(case=label,rejected=True,reason=str(e)))
  else:raise AssertionError(label)
 a['predecessor_pointer']=ref(expected)
 for label,updates in [('empty-rebase-artifacts',dict(artifacts=[])),('comparison-not-in-artifacts',dict(artifacts=[ref('unrelated')])),('wrong-original-epoch',dict(original_exposure_commit='false-epoch')),('wrong-original-advisory',dict(original_blind_advisory=ref('wrong-advisory')))]:
  saved={k:freeze[k]for k in updates};freeze.update(updates)
  try:m.admission(BoundaryStore(),'synthetic-admission')
  except ValueError as e:results.append(dict(case=label,rejected=True,reason=str(e)))
  else:raise AssertionError(label)
  finally:freeze.update(saved)
old.update(opening_event_count=999,carried_commitment_ids=['original-parent'])
class EventStore(BoundaryStore):
 def finish(self):pass
with patch.object(m,'Store',EventStore):
 e=m.opening_event(a,old,{'original-parent':{'lines':['original-line']}})
 assert e['event']=='change'and e['sequence']==1000 and e['changes']['commitment_ids']==['original-parent']
 assert 'conditioned dependency rebasing'in e['reason']and 'fresh blind freeze'not in e['reason']
 results.append(dict(case='one-event-with-honest-rebase-chronology',accepted=True,reason=e['reason']))
try:m.install('unused','unused',False)
except ValueError as e:results.append(dict(case='install-without-root-flag',rejected=True,reason=str(e)))
else:raise AssertionError('root-only flag bypass')
for name in ['helper-review','opening-admission','installation-admission']:
 j=json.loads((O/(name+'-template-v3.json')).read_text());assert j['implementation']==pin(O/'opening_v3.py')and j['configuration']==pin(O/'configuration-v1.json')
report=dict(schema='Theory429IndependentOpeningHelperReview-v3',status='PASS-WITH-EXPLICIT-GUARDS',independent_of_implementation_author=True,root_adjudicated=False,automatic_promotions=0,implementation=pin(O/'opening_v3.py'),configuration=pin(O/'configuration-v1.json'),checker=pin(O/'check_v3.py'),documentation=pin(O/'README-v3.md'),rejected_v2=pin(D/'boundary-review-v1.json'),reviewer_failure='Initial repaired-control fixture retained the v2 projection implementation pin; corrected fixture pin, no author defect.',review_evidence=pin(Path(__file__)),controls=results,review_depth='Complete v2 implementation/checker/config/template/README read, then entirev3 diff and repaired-boundary checks. Existing8hostile/full89 materialization receipt inspected, not replayed.',findings=['Full original test dictionaries recursively materialized; all unoverridden fields and exact source pointers retained, current handoff and guard/completed-input equality checked.','Full role union preserves2272bindings/557facets/601variants/5353contexts,228sources1801pairs,1389questions8202pairs,54discussionpairs and89test partition.','Single opening change event is reconstructed from admitted inputs; install requires explicit root flag plus exact root stage admission, unchanged base manifest, canonical preview and exact ledger plan.','Actual native/atlas/grammar/frontier/search aliases are not mutated by these helpers.','Original blind exposure and optional later conditioned dependency rebase remain distinct; nonempty pinned comparison and original advisory/commit checks are required.','Only canonical exact root-owned preopening snapshot name is admitted; live alias absolute/relative forms refuse.'],limitations=['Mocked documents and future snapshot-existence check isolate boundary predicates; no actual429 successor projection, baseline, blind admission, opening or ledger installation performed.','Source/guard validity is carried by pinned root-admitted inputs, not proved by scheduling counts.','Actual clean428 baseline/remote receipt, original blind/rebase comparison, exact role projection reconstruction and stage/install checks remain necessary before429 opens.','A root-only flag and root-admission schema are repository workflow boundaries, not OS user authentication.'],effort=dict(campaign=429,prospective_engineering_only=True,total_substantive_review_minutes_estimate=5,includes_prior_v2_minutes=3,protected_paper_execution_minutes=0,count_in_428=False,uncertainty='50percent, uninstrumented'))
(D/'helper-review-v3.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(pin(D/'helper-review-v3.json')))
