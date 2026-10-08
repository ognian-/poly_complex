"""Final ten-port unactivated review; activation remains root-only."""
from pathlib import Path
from hashlib import sha256
from types import SimpleNamespace
from copy import deepcopy
import json,sys
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
sys.path[:0]=[str(ROOT),str(ROOT/'apoly')]
paths=['apoly/theory358_services.py','apoly/theory358_interfaces.py',
       'apoly/theory358_live_search_current.py','apoly/theory358_search.py',
       'apoly/theory358_adjudication.py','apoly/theory358_periods.py']
pins={p:sha256((ROOT/p).read_bytes()).hexdigest() for p in paths}
for p in paths:
 target=OUT/('final-integration-snapshot-'+Path(p).name)
 if target.exists():raise RuntimeError('Final snapshot exists')
 target.write_bytes((ROOT/p).read_bytes())
import theory358_services as service
import theory358_interfaces as interface
import theory358_periods as periods
assert service.DEPENDENCY_SHA=='PENDING'
try:
 service.verify();raise AssertionError('Unexpected activation')
except ValueError as e:pending_reason=str(e)
assert pending_reason=='unreviewed dependency boundary'
specs={f.__name__:{'interface':name,'input_sort':ins,'output_sort':out} for name,ins,out,f in interface.SPECS}
assert len(specs)==10 and set(specs)==set(service.MODULES)==set(service.OUTPUTS)
assert all(specs[k]['output_sort']==v for k,v in service.OUTPUTS.items())
assert specs['periods']['input_sort']==periods.INPUT_SORT and specs['periods']['output_sort']==periods.OUTPUT_SORT
initial=json.loads((OUT/'integration-draft-review.json').read_text())['actual_declarations']
assert {k:v for k,v in specs.items() if k!='periods'}==initial
unchanged={}
for name in ['theory358_live_search_current.py','theory358_search.py','theory358_adjudication.py']:
 unchanged[name]=(ROOT/'apoly'/name).read_bytes()==(OUT/('integration-draft-snapshot-'+name)).read_bytes()
assert all(unchanged.values())
old_verify=service.verify
try:
 service.verify=lambda:None  # Explicit isolated unactivated ingress/envelope check.
 packet=periods.fixture();packet['radius']='1/5';packet['turns']=['1/6','1/3','5/6'];packet['sheet']=2
 actual=service.periods(packet)
 result=actual['analysis']['result']
 assert result['output_sort']==periods.OUTPUT_SORT and type(result['automatic_promotions']) is int and result['automatic_promotions']==0
 assert result['analysis']['actual_equation_exact_zero'] is True
 assert result['analysis']['all84_period_basis'] is False
 assert result['analysis']['original_C4_added']==0
 (OUT/'final-integration-period-native-output.json').write_text(json.dumps(actual,indent=2,sort_keys=True)+'\n')
 old_load=service._load
 bad=deepcopy(actual);bad['analysis']['result']['output_sort']='GlobalAlgebraicCycleRealization'
 try:
  service._load=lambda family:SimpleNamespace(receive_packet=lambda p:deepcopy(bad))
  try:service.periods(packet);raise AssertionError('Target cast accepted')
  except ValueError as error:wrong_sort_reason=str(error)
 finally:service._load=old_load
finally:service.verify=old_verify
assert service.DEPENDENCY_SHA=='PENDING'
assert all(sha256((ROOT/p).read_bytes()).hexdigest()==h for p,h in pins.items())
review={'schema':'Theory358FinalTenPortUnactivatedReview-v1','conclusion':'PASS final ten-port draft; activation and published manifest tests remain root-only',
 'draft_code_pins':pins,'service_reviewed_unactivated_sha256':pins['apoly/theory358_services.py'],
 'exact_native_specs':specs,'initial_nine_declarations_preserved':True,
 'other_inspected_draft_code_unchanged':unchanged,'physical_pending_rejection':pending_reason,
 'new_period_constructor_actual_harness':'Changed radius1/5,turns1/6,1/3,5/6,sheet2 executed through unchanged normalization with in-memory verification override only; no runtime activation claim',
 'period_target_cast_rejected':wrong_sort_reason,
 'sole_activation_boundary':'Only root replacement of DEPENDENCY_SHA is allowed; verify() reconstructs PENDING draft and requires this exact reviewed hash in frozen runtime manifest',
 'inherited_policy_bridge':'Unchanged; separately verified physically in initial nine-port review',
 'pending':['Root freeze dependencies and activate exact service literal','Actual current native/CLI/query/grammar/coordinate/property tests','Published358 registry must preserve inherited27 bindings'],
 'automatic_promotions':0,'no_atlas_or_ledger_changes':True}
(OUT/'final-integration-review.json').write_text(json.dumps(review,indent=2,sort_keys=True)+'\n')
print(json.dumps({'conclusion':review['conclusion'],'ports':10,'service_draft_sha256':pins['apoly/theory358_services.py']},indent=2))
