"""Read-only typed-boundary review; no freeze or activation is called."""
from copy import deepcopy
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[4]
OWN=Path(__file__).resolve().parent
HELPER='campaign-code/theory361/search-prep/freeze_staging_v6.py'
AUDIT='campaign-code/theory361/search-prep/typed-dependency-audit-v6-final.json'
spec=importlib.util.spec_from_file_location('skeptic_typed_v6',ROOT/HELPER)
h=importlib.util.module_from_spec(spec);spec.loader.exec_module(h)
audit=json.loads((ROOT/AUDIT).read_bytes())
inventory={r['path']:r['sha256'] for r in audit['pins_with_roles']}
checks={};negatives={}
def check(label,value):
    assert value,label
    checks[label]=True
def reject(label,call):
    try:call()
    except (ValueError,FileNotFoundError) as error:
        negatives[label]={'rejected':True,'reason':str(error)}
    else:raise AssertionError('control accepted: '+label)
def data(name):return json.loads((ROOT/name).read_bytes())
def digest(name):return sha256((ROOT/name).read_bytes()).hexdigest()
def covered(name,expected=None):
    assert name in inventory,('missing actual reader file',name)
    if expected is not None:assert inventory[name]==expected,('inventory disagrees with actual reader declaration',name)

check('exact_helper',digest(HELPER)=='31c0f733650edc7b8a8cc148fac9622342dfbd5cb1308fc324b7f52e3abebf91')
check('exact_delivered_inventory',digest(AUDIT)=='a6d8ea0cc1ac37d17d76fa70f94f3b3579f5e97a24aab0714ffb5098f778359f')
check('audit_no_manifest_or_unresolved_claims',audit['manifest_created'] is False and audit['unresolved_current_claims']==0)
check('strict_typed_boundary_without_resolver',not hasattr(h,'HistoricalExcerptResolver') and audit['draft_manifest']['dependency_authority_boundary']['arbitrary_historical_documentary_nested_references_interpreted'] is False)
check('every_typed_claim_has_same_inventory_hash',all(inventory[r['path']]==r['sha256'] for r in audit['current_declared_pin_claims']))
parents={}
for name,expected in h.PARENT_SHAS.items():
    check('exact_parent_'+name,digest(name)==expected)
    for row in data(name)['pins']:
        if row['path'] in parents:assert parents[row['path']]==row['sha256']
        parents[row['path']]=row['sha256']
check('all_parent_pins_preserved',all(inventory.get(name)==value for name,value in parents.items()))
check('parent_union_count',len(parents)==4375)
config=data(h.CONFIG)
optional=data('theory361-search-projector-candidate.json')
doc2=data('theory361-search-current-v2.json')
allowed={'data','status','projector_successor_candidate'}
check('optional_view_exact_existing_backend_and_profiles',all(config.get(k)==optional.get(k) for k in config.keys()|optional.keys() if k not in allowed))
check('optional_view_auxiliary_data_unchanged',all(config['data'][k]==optional['data'][k] for k in ('grammar','coordinates','registry')))
check('default_doc2_only_view_and_documentation',all(config.get(k)==doc2.get(k) for k in config.keys()|doc2.keys() if k not in {'documentation_revision','additional_guarded_search_views'}))
atlas_counts={}
for latest in (config['data']['atlas'],optional['data']['atlas']):
    name=latest;seen=set()
    while True:
        assert name not in seen;seen.add(name);covered(name)
        d=data(name)
        for col,row in d['deltas'].items():covered(row['path'],row['file_sha256'])
        if 'parent_manifest' not in d:
            covered(d['parent'],d['parent_file_sha256']);break
        covered(d['parent_manifest'],d['parent_manifest_sha256']);name=d['parent_manifest']
    atlas_counts[latest]=len(seen)
check('all_actual_atlas_reader_headers_and_segments',sorted(atlas_counts.values())==[275,276])
name=config['data']['grammar'];seen=set()
while True:
    assert name not in seen;seen.add(name);covered(name);d=data(name)
    covered(d['delta_path'],d['delta_sha256'])
    if 'parent_manifest' not in d:
        covered(d['parent']);break
    covered(d['parent_manifest'],d['parent_manifest_sha256']);name=d['parent_manifest']
check('actual_grammar_reader_headers_and_segments',len(seen)==254)
name=config['data']['coordinates'];seen=set()
while True:
    assert name not in seen;seen.add(name);covered(name);d=data(name)
    covered(d['jsonl'],d['jsonl_sha256'])
    if not d.get('parent_delta'):break
    name=d['parent_delta'].replace('.jsonl','.json')
check('actual_coordinate_chain',len(seen)==137)
base=data('theory196-coordinate-registry.json');covered('theory196-coordinate-registry.json');covered(base['jsonl'],base['jsonl_sha256'])
first=int(Path(name).stem.split('-')[0].removeprefix('theory'))
for n in range(196,first):
    old=f'theory{n}-coordinate-delta.json';covered(old);d=data(old);covered(d['jsonl'],d['jsonl_sha256'])
check('legacy_coordinate_reader_bootstrap',first==202)
profiles=data(config['literal_profiles'])['profiles']
for p in profiles:
    for k in ('input_path','request_path','goal_path'):covered(p['native_binding'][k])
    covered(p['expected_output_path'])
    for r in p['evidence']:covered(r['path'],r['sha256'])
check('all_literal_profiles_fixture_goal_expected_output_and_evidence',len(profiles)==11)
registry=data(config['manual_receiver_bindings']['manifest'])
for ref in registry['pins']:covered(ref['path'],ref['sha256'])
for ref in (registry['records'],registry['parent_manifest']):covered(ref['path'],ref['sha256'])
covered(data(registry['parent_manifest']['path'])['records']['path'])
check('registry_declared_pins_records_and_parent',len(registry['pins'])==338 and registry['record_count']==80)
source=data(config['source_context_manifest']);physical=set();spans=set()
for row in source['sources']:
    r=row['physical_source'];covered(r['path'],r['sha256']);physical.add(r['path'])
    for r in row['selected_passages']:covered(r['path'],r['sha256']);spans.add(r['path'])
check('all_current_source_primary_and_selected_passage_pairs',len(source['sources'])==86 and len(physical)==67 and len(spans)==154)
for name in physical|spans:assert digest(name)==inventory[name],('actual source changed',name)
check('physical_source_and_selected_span_bytes_independently_match',True)
for row in data('theory257-techniques-v2.json')['contracts']:
    r=row['source'];covered(r['path'],r['sha256']);assert r['anchor'] in (ROOT/r['path']).read_text()
for name in h.DYNAMIC_CODE+h.READ_DATA:covered(name)
check('dynamic_receiver_drivers_and_runtime_read_data_covered',len(h.DYNAMIC_CODE)==4 and len(h.READ_DATA)==19)
code=[r['path'] for r in audit['pins_with_roles'] if 'static local import closure' in r['roles']]
check('local_code_bytes_match_inventory',len(code)==605 and all(digest(n)==inventory[n] for n in code))

known=h.EXCERPT
reject('wrong_current_digest',lambda:h.TypedDependencies().add(known,'hostile','0'*64))
reject('missing_current_file',lambda:h.TypedDependencies().add('campaign-code/theory361/review/runtime-skeptic/nonexistent-current-pin','hostile'))
reject('malformed_current_digest',lambda:h.TypedDependencies().add(known,'hostile',False))
g=h.TypedDependencies();g.inherited[known]='0'*64
reject('conflicting_inherited_current_digest',lambda:g.add(known,'hostile'))
reject('mutable_selection_as_frozen_data',lambda:h.TypedDependencies().add('search-current.json','hostile'))
reject('bad_current_metadata_pair',lambda:h.TypedDependencies().current_metadata('synthetic current atlas',{'current_root':{'path':known,'sha256':'0'*64}}))
g=h.TypedDependencies();g.current_metadata('historical documentary',{'old_proposal':{'path':known,'sha256':'0'*64}})
check('noncurrent_documentary_pair_not_interpreted',g.pins=={})
g=h.TypedDependencies();g.add(known,'current')
with patch.object(h,'file_sha',return_value='0'*64):reject('change_after_initial_pin_read',g.final_recheck)
bad=deepcopy(source);bad['sources'][0]['selected_passages'][0]['sha256']='0'*64
old_read=h.read
with patch.object(h,'read',side_effect=lambda n:bad if n==config['source_context_manifest'] else old_read(n)):
    reject('current_source_span_wrong_digest',lambda:h.TypedDependencies().sources(config['source_context_manifest']))
bad=deepcopy(source);bad['sources'][0]['physical_source']['path']='campaign-code/theory361/review/runtime-skeptic/nonexistent-primary'
with patch.object(h,'read',side_effect=lambda n:bad if n==config['source_context_manifest'] else old_read(n)):
    reject('current_primary_missing',lambda:h.TypedDependencies().sources(config['source_context_manifest']))
bad=deepcopy(source);bad['automatic_promotions']=False
with patch.object(h,'read',side_effect=lambda n:bad if n==config['source_context_manifest'] else old_read(n)):
    reject('current_context_boolean_zero_promotion',lambda:h.TypedDependencies().sources(config['source_context_manifest']))
from theory361_live_search_current import AtlasObjectBoundSearch
import theory361_live_search_current as live
for label,pins in [('missing_source_pin',{}),('changed_source_pin',{known:'0'*64})]:
    closed=[]
    s=SimpleNamespace(pins={known:h.EXCERPT_SHA},close=lambda:closed.append(True))
    owner=SimpleNamespace(_current361_source=None,_eager=None,_pins=pins,config=config['data'],verify=lambda:None)
    with patch.object(live,'DirectQuestionSearch',return_value=s):reject(label,lambda:AtlasObjectBoundSearch.source.fget(owner))
    check(label+'_closes_untrusted_source',closed==[True] and owner._eager is None)

candidate=data('theory361-projector-successor-candidate.json')
m=data(optional['data']['atlas']);counts={}
for col,ref in m['deltas'].items():
    rows=[json.loads(l)['payload'] for l in (ROOT/ref['path']).read_bytes().splitlines()];counts[col]=len(rows)
    assert digest(ref['path'])==ref['file_sha256']
    for row in rows:
        if col=='nodes':assert row['status']=='candidate' and row['semantic_executable'] is False
        assert type(row.get('automatic_promotions')) is int and row['automatic_promotions']==0
check('candidate_delta_only_question_relations_residual',counts=={'edges':7,'higher_cells':0,'nodes':1,'proof_routes':0,'residual_signatures':1})
check('candidate_is_unpromoted_and_nonexecutable',candidate['status']=='candidate' and candidate['semantic_executable'] is False and type(candidate['automatic_promotions']) is int and candidate['automatic_promotions']==0)
check('optional_view_parent_is_exact_current_atlas',m['parent_manifest']==config['data']['atlas'] and m['parent_manifest_sha256']==digest(config['data']['atlas']))
state={'schema':'Theory361TypedFreezeHelperSkeptic-v6','authority':'bounded independent advisory software guard review; root alone freezes and activates',
       'automatic_promotions':0,'helper':{'path':HELPER,'sha256':digest(HELPER)},'inventory':{'path':AUDIT,'sha256':digest(AUDIT)},
       'checks':checks,'negative_controls':negatives,'all_passed':all(checks.values()),'freeze_called':False,'activation_performed':False,
       'atlas_counts':atlas_counts,'candidate_counts':counts,'audited_inventory_counts':{k:audit[k] for k in ['new_pins','inherited_pins','total_physical_files']},
       'bounds':['Typed current reader structure and exact raw documents are frozen; arbitrary historical nested references are not interpreted.',
                 'Parent raw pin union preserved; root separately verifies full inherited runtime services.',
                 'No receiver constructors run in this preactivation review. Actual CLI/source/cache/goal execution follows root activation.']}
target=OWN/'helper-v6-boundary-receipt-v1.json'
assert not target.exists()
target.write_text(json.dumps(state,indent=2,sort_keys=True)+'\n')
print(json.dumps({'all_passed':state['all_passed'],'checks':len(checks),'negative_controls':len(negatives),'receipt':str(target.relative_to(ROOT))},sort_keys=True))
