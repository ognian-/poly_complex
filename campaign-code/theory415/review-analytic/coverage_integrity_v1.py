"""Independent set and identity audit, without mathematical promotion."""
from pathlib import Path
import json,gzip,hashlib
D=Path(__file__).resolve().parent;A=Path('campaign-code/theory415/analytic');cache={}
def read(path):
    if path not in cache:
        p=Path(path);b=p.read_bytes();cache[path]=json.loads(gzip.decompress(b) if str(p).endswith('.gz') else b)
    return cache[path]
def resolve(ref):
    x=read(ref['manifest']['path'])
    for k in ref['json_pointer'].split('/')[1:]:x=x[int(k)] if type(x) is list else x[k.replace('~1','/').replace('~0','~')]
    return x
role=read('campaign-code/theory415/root/opening/analytic-portfolio-v1.json')
records=read(str(A/'proposed-records-v1.json'))['records']
assert {r['ordinal'] for r in records}==set(role['ordinal_list'])
expected_sources=set()
for n,ref in zip(role['ordinal_list'],role['tests']):
    for r in resolve(ref)['source_specific_consumer_followups']:expected_sources.add((r['source_kind'],str(r['source_id']),n))
source_rows=read(str(A/'source-action-results-v1.json'))['rows']
assert {(r['source_kind'],str(r['source_id']),r['consumer_test_ordinal']) for r in source_rows}==expected_sources
expected_disc={(r['discovery_id'],r['consumer_test_ordinal']) for r in role['complete_current_discovery_consumers']}
disc_rows=read(str(A/'discovery-consumer-results-v1.json.gz'))['rows']
assert {(r['discovery_id'],r['consumer_test_ordinal']) for r in disc_rows}==expected_disc
owned=read(str(A/'literal-results-v1.json.gz'))['rows'];watched=read(str(A/'watched-producer-results-v1.json.gz'))['rows']
obl=role['literal_binding_obligations']
assert {r['current_array_index'] for r in owned}==set(obl['owned_literal_binding_indices'])
assert {r['current_array_index'] for r in watched}==set(obl['watched_literal_binding_indices'])
for r in owned+watched:
    original=resolve(r['inherited_exact_binding'])
    for field in ['binding_index','commitment_id','facet_id','all_context_indices','original_question','original_completion_test','original_parent_question','original_parent_completion_test','registered_required_producer']:assert r[field]==original[field]
    assert r['literal_closed'] is False and r['whole_binding_closed'] is False
    assert r['independent_experiment_credit']==0
out={'schema':'Theory415IndependentAnalyticCoverage-v1','status':'PASS','test_ordinals':sorted(role['ordinal_list']),'source_consumer_pairs':len(expected_sources),'discovery_consumer_pairs':len(expected_disc),'owned_literal_rows':len(owned),'watched_literal_rows':len(watched),'owned_unique_receiver_arguments':len({r['receiver_local_argument'] for r in owned}),'all_unique_receiver_arguments':len({r['receiver_local_argument'] for r in owned+watched}),'original_literal_identity_payloads_match':True,'literal_completions':0,'mathematical_pass_per_literal_certified_by_this_set_audit':False,'automatic_promotions':0}
(D/'coverage-integrity-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS coverage identities; no mathematical completion inference')
