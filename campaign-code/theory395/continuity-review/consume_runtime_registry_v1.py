"""Pin reviewed proposed service boundaries without changing public authority."""
from common_v1 import *

path='campaign-code/theory395/review-runtime/proposed-service-registry-v1.json'
registry=read(path)
previous=read(registry['previous_registry'])
services=registry['services']
assert services[:190]==previous['services'] and len(services)==192
new=services[190:]
assert [x['id']for x in new]==['t395-beta-ratio-exact-checker','t395-concurrent-square-integral-transfer']
assert all(x['native_composable'] is False and x['native_source_port'] is False and x['automatic_promotions']==0 for x in new)
selected=read('campaign-code/theory395/root/selected-records-input-v1.json')['records']
save('runtime-service-boundaries-v1.json',dict(
 schema='Theory395ContinuityRuntimeBoundaryPass-v1',
 proposed_registry=pin(path),inherited_service_prefix_exact=True,
 inherited_services=190,proposed_total_services=192,new_separately_callable_services=2,new_native_ports=0,
 actual_trajectory=pin('campaign-code/theory395/review-runtime/trajectory/evaluation-v1.json'),
 service_passes=[
  dict(id=new[0]['id'],full_contract=dict(manifest=pin(path),json_pointer='/services/190'),
       substantive_comparison='The shared A+B denominator and independent common-rate Gamma primitives supply exact Beta monomial moments; the current finite event encoder still loses the diffuse residual R. A finite encoder or matching moments cannot supply the missing original physical primitive map, independence, or rate equality.',
       next_action='Give the original receiver an explicit independent common-rate Gamma primitive map retaining its total, or return an exact failed guard; continue the diffuse-residual and finite-ancilla comparison separately.'),
  dict(id=new[1]['id'],full_contract=dict(manifest=pin(path),json_pointer='/services/191'),
       substantive_comparison='The actual concurrent product square retains an integral loop and signed degree-m face. At even m its mod2 cup detector survives, so a rational contraction cannot substitute for integral word-power transfer. The m=1 original square and changed m attachments do not provide a single-recorder2cell or the full85/95 global diagram.',
       next_action='Compare the next actual recorder square or higher coherence face with its signed attachment, preserving the integral word and cup detector, and require an explicit original-carrier map for global promotion.')],
 public_admission_pending=not registry['root_adjudicated'],
 native_composition_inferred=False,source_context_counted_as_execution=False,
 trajectory_interpretation='The frozen suite has two executed service families and at most one eligible action per input schema: no ranking improvement, learned generalization, or automatic atlas promotion follows.',
 validation=dict(prefix_checked=True,new_contracts_checked=True,guard_comparisons_written=2),
 automatic_promotions=0,root_adoption_required=True))
print('PASS: exact190-service prefix, two guarded checked-instance additions, zero new native ports.')
