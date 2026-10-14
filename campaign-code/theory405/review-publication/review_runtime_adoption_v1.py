"""Check exact adopted runtime/trajectory roles and their authority boundary."""
from pathlib import Path
from hashlib import sha256
import json,gzip
R=Path(__file__).resolve().parents[3];D='campaign-code/theory405/'
def read(p):
    b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def pin(p):
    b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def refs(x):
    if isinstance(x,dict):
        if set(('path','bytes','sha256'))<=set(x):yield x
        for y in x.values():yield from refs(y)
    elif isinstance(x,list):
        for y in x:yield from refs(y)
def check(ref):
    b=(R/ref['path']).read_bytes();assert len(b)==ref['bytes']and sha256(b).hexdigest()==ref['sha256'],ref

A=read(D+'root/publication-evidence-adoption-v1.json');roles=A['roles']
assert A['root_adjudicated']and not A['new_mathematical_authority']and A['automatic_promotions']==0
checked=set()
for p in [D+'root/publication-evidence-adoption-v1.json',D+'review-runtime/seal-runtime-v1.json']:
    for ref in refs(read(p)):
        if (ref['path'],ref['sha256'])not in checked:check(ref);checked.add((ref['path'],ref['sha256']))
root=read(roles['root_contracts']['path']);reviewed=read(roles['reviewed_contracts']['path'])
assert root['services']==reviewed['services']and len(root['services'])==5
runtime=read(roles['runtime']['path']);assert runtime['new_services']==5 and runtime['inherited_service_count']==220 and runtime['total_services']==225
assert runtime['public_admission_performed']is False and runtime['admitted_native_ports']==0
card=read(roles['model_card']['path']);canonical=read(roles['canonical']['path'])
assert len(canonical['records'])==canonical['raw_records']==card['raw_records']==88
state_hashes=set()
for row in canonical['records']:
    trace=read(row['trace']['path']);trace.pop('trajectory_id')
    state_hashes.add(sha256(json.dumps(trace,sort_keys=True,separators=(',',':')).encode()).hexdigest())
assert len(state_hashes)==canonical['canonical_typed_states']==card['canonical_records']==44
assert canonical['executed_families']==card['executed_mathematical_families']==4
assert card['training_effective_sample_size']==0 and not card['training_performed']and not card['ranking_gain_claimed']and not card['readiness_gate']
for ref in refs(canonical):check(ref)
halo=read(D+'root/conditioned-halo-v1.json');assert len(halo['clients'])==4
assert all(c['native_additions']==c['hard_gates_closed']==0 for c in halo['clients'])
out=dict(schema='Theory405IndependentAdoptedRuntimeRoleReview-v1',status='PASS-ADVISORY',independent_of_primary=True,automatic_promotions=0,
 adoption=pin(D+'root/publication-evidence-adoption-v1.json'),runtime=roles['runtime'],native=roles['native'],reviewed_contracts=roles['reviewed_contracts'],root_contracts=roles['root_contracts'],
 exact_contract_payloads_unchanged=True,checked_pin_occurrences=len(checked),inherited_service_count=220,new_services=5,proposed_service_count=225,
 canonical_records=44,raw_records=88,actual_trace_index_rows=88,canonical_quotient_verified='44 exact payloads after removing only trajectory_id from88 indexed forward/reverse traces.',executed_mathematical_families=4,training_effective_sample_size=0,trained_model=False,ranking_gain_claimed=False,training_readiness=False,
 qualifications=['Two original-Pham interfaces share one mathematical family.', 'Temporal checks are action-availability holdouts, not blinded new-research generalization.', 'Whole-family filtering uses declared lineage fields, not a hidden-ancestry completeness theorem.', 'Equal checker calls do not equal Bessel, rational-bit, tape or algebra primitive costs.', 'Five callable contracts do not add native rules or close fifteen full benchmark gates.', 'Hostile machine label2 is rejected under its frozen two-block partition and is not a heldout success.'],
 conditioned_halo=pin(D+'root/conditioned-halo-v1.json'),
 limitation='Evidence routing and count/authority review only. The runtime agent executed the detailed guards; this review does not replay those as independent mathematics. Public postactivation recipes and final repository state remain separate.')
p=R/D/'review-publication/adopted-runtime-review-v1.json';b=(json.dumps(out,indent=2,sort_keys=True)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b)
print(json.dumps(dict(status=out['status'],pins=len(checked),contracts=5,canonical_records=44)))
