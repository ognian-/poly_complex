"""Compare independently derived sets with installed419 pure role selectors."""
import gzip,hashlib,importlib.util,json
from pathlib import Path
R=Path(__file__).resolve().parents[3];O=Path(__file__).resolve().parent
cache={};pins={}
def load(path):
    if path not in cache:
        p=R/path;b=p.read_bytes();cache[path]=json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
    return cache[path]
def pin(path):
    if path not in pins:
        b=(R/path).read_bytes();pins[path]=dict(path=path,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    return pins[path]
def resolve(ref):
    manifest=ref.get('manifest',ref)
    assert pin(manifest['path'])=={k:manifest[k]for k in ('path','bytes','sha256')},manifest['path']
    node=load(manifest['path'])
    if 'json_pointer'in ref:
        for key in ref['json_pointer'].strip('/').split('/'):
            key=key.replace('~1','/').replace('~0','~');node=node[int(key)]if isinstance(node,list)else node[key]
    return node
inventory=load(str((O/'inventory-advisory-v1.json').relative_to(R)))
refs=inventory['complete_inputs'];tests=resolve(refs['successor_test_portfolio'])['tests']
helper='campaign-code/theory419/publication-engineering/opening_completeness_v1.py'
spec=importlib.util.spec_from_file_location('actual419routing',R/helper);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
actual_literal=m.literal_role_views(inventory['role_test_ordinals'],tests,
    resolve(refs['complete_binding_handoff'])['rows'],resolve(refs['complete_receiver_routing'])['rows'],
    refs['complete_binding_handoff'],refs['complete_receiver_routing'],refs['successor_test_portfolio'])
actual_discovery=m.discovery_role_views(inventory['role_test_ordinals'],tests,resolve(refs['new_discovery_handoff']),refs['new_discovery_handoff'])
consumers=resolve(inventory['consumer_routing'])
for role,ref in inventory['roles'].items():
    ours=resolve(ref);actual=actual_literal[role]
    for k in ['owned_literal_binding_indices','watched_literal_binding_indices','mandatory_literal_binding_indices']:
        assert ours[k]==actual[k],(role,k)
    assert ours['peer_only_owned_binding_indices']==[r['current_array_index']for r in actual['peer_only_owned_bindings']]
    own_consumers=[consumers['discovery_rows'][i]for i in ours['discovery_consumer_row_indices']]
    assert {(r['discovery_id'],r['consumer_test_ordinal'])for r in own_consumers}=={(r['discovery_id'],r['consumer_test_ordinal'])for r in actual_discovery[role]}
    for own,other in zip(own_consumers,actual_discovery[role]):
        assert own['exact_receiver_consumer_ref']==other['complete_current_question']

checked_pointers=0;checked_pins=set()
def walk(value):
    global checked_pointers
    if isinstance(value,dict):
        if {'path','bytes','sha256'}<=set(value):
            assert pin(value['path'])=={k:value[k]for k in ('path','bytes','sha256')},value['path'];checked_pins.add(value['path'])
        if 'manifest'in value and 'json_pointer'in value:resolve(value);checked_pointers+=1
        for v in value.values():walk(v)
    elif isinstance(value,list):
        for v in value:walk(v)
for p in O.glob('*.json'):walk(json.loads(p.read_bytes()))
out=dict(schema='Theory419IndependentOperationalRoutingComparison-v1',status='PASS-ADVISORY',automatic_promotions=0,
    mathematical_execution_credit=0,source_execution_credit=0,exact_helper=pin(helper),independent_inventory=pin(str((O/'inventory-advisory-v1.json').relative_to(R))),
    six_role_literal_sets_exact=True,six_role_discovery_sets_and_exact_consumer_pointers_equal=True,
    referenced_pins_checked=len(checked_pins),full_record_json_pointers_resolved=checked_pointers,
    source_and_discussion_sets='Independently verified against complete final manifests and all89-test portfolio during advisory derivation; no source bodies consumed.',
    scope='Administrative routing comparison only; root opening/apply and subsequent research remain separate.')
(O/'operational-routing-comparison-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
