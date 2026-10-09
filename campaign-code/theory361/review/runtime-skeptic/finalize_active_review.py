"""Append final coverage/candidate receipts to completed actual CLI evidence."""
from hashlib import sha256
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[4]
OWN=Path(__file__).resolve().parent
OUT=OWN/'active-v1'
def read(p):return json.loads(p.read_bytes())
def digest(p):return sha256(p.read_bytes()).hexdigest()
def pair(name):return {'path':name,'sha256':digest(ROOT/name)}
def write_new(name,value):
    path=OUT/name
    assert not path.exists(),str(path)
    path.write_text(json.dumps(value,indent=2,sort_keys=True)+'\n')
    return {'path':str(path.relative_to(ROOT)),'sha256':digest(path)}

original=read(OUT/'receipt.json')
assert len(original['commands'])==22,('incomplete actual commands',len(original['commands']))
assert all(original['checks'].values()),original['checks']
assert original.get('failure',{}).get('type')=='AssertionError'
assert original.get('failure',{}).get('message','').startswith("('actual canonical opened files missing runtime pins'")
assert len(original['documented_recipes'])==7
inventory=read(OUT/'backend-pin-inventory.json')
backend=inventory['combined_backend_pins']
assert inventory['source_materialized'] is False and inventory['backend_pins']==7222
mutables={'search-current.json','search-manual.md','research-frontier-current.json',
          'discovery-frontier/commitments-v1.jsonl','global-relation-complex-roadmap.md'}
opened=set();derived={}
for path in OUT.glob('*.read-trace.json'):
    trace=read(path);opened.update(trace['paths'])
    for row in trace['derived_bytecode_cache_reads']:derived[row['path']]=row
missing=sorted(opened-set(backend)-mutables)
corpus=read(OUT/'advisory-corpus-coverage-v1.json')
advisory={r['path']:r['observed_raw_sha256'] for r in corpus['advisory_guards']}
operators={r['path']:r['observed_raw_sha256'] for r in corpus['explicit_operator_state_inputs']}
uncovered=sorted(set(missing)-set(advisory)-set(operators))
assert not uncovered,uncovered
unmapped=sorted(r['canonical_python_source'] for r in derived.values() if r['canonical_python_source'] not in backend)
assert not unmapped,unmapped
assert all(digest(ROOT/name)==backend[name] for name in opened&set(backend))
assert all(digest(ROOT/name)=={**advisory,**operators}[name] for name in set(missing))
final=dict(original)
final.pop('failure',None)
final['schema']='Theory361ActualRuntimeSkepticCorrected-v2'
final['all_passed']=True
final['harness_denominator_correction']={
    'original_diagnostic':pair(str((OUT/'receipt.json').relative_to(ROOT))),
    'verified_backend_inventory':pair(str((OUT/'backend-pin-inventory.json').relative_to(ROOT))),
    'advisory_corpus_guard_receipt':pair(str((OUT/'advisory-corpus-coverage-v1.json').relative_to(ROOT))),
    'reason':'Actual inherited backend guards include pins beyond the service manifest union; advisory corpus files have separate inherited intake guards and zero native calls.',
    'successful_constructors_replayed':False,'active_implementation_changed':False}
final['canonical_opened_file_coverage']={
    'opened_paths':len(opened),'declared_service_pins':inventory['service_pins'],
    'complete_verified_backend_pins':len(backend),'mutable_operator_selection_paths':sorted(opened&mutables),
    'backend_guarded_open_paths':len(opened&set(backend)),
    'advisory_corpus_open_paths':len(set(missing)&set(advisory)),
    'advisory_corpus_guard_paths':sorted(set(missing)&set(advisory)),
    'explicit_operator_state_inputs':corpus['explicit_operator_state_inputs'],
    'uncovered_observed_paths':uncovered,'actual_backend_guarded_immutable_bytes_match_hashes':True,
    'derived_bytecode_caches':[derived[n] for n in sorted(derived)],'unmapped_derived_python_sources':unmapped}
final['checks']=dict(original['checks'],every_actual_native_or_core_source_open_has_declared_backend_runtime_pin=True,
                     every_opened_backend_guarded_immutable_file_matches_actual_backend_hash=True,
                     advisory_corpus_observed_files_covered_by_existing_intake_guards=True,
                     advisory_corpus_queries_have_zero_native_calls_and_are_noncomposable=True,
                     derived_python_bytecode_source_mapping_complete=True)
final_ref=write_new('actual-runtime-review-final.json',final)

raw=OUT/'documented-projector-view.stdout.json'
packet=read(raw);found=packet['result'];binding=found['current_manual_receiver_bindings']
assert type(binding['native_checker_calls']) is int and binding['native_checker_calls']==0
assert binding['query_executes_constructors'] is False
candidate_id='t361-cm-rational-projector-successor'
hits=[]
def walk(value,pointer=()):
    if isinstance(value,dict):
        if value.get('id')==candidate_id:hits.append({'pointer':list(pointer),'record':value})
        for key,item in value.items():walk(item,pointer+(key,))
    elif isinstance(value,list):
        for n,item in enumerate(value):walk(item,pointer+(n,))
walk(found)
assert hits,'actual optional query did not return candidate ID'
config=read(ROOT/'theory361-search-projector-candidate.json')
parsed=pair(str((OUT/'projector-query-parsed-v1.json').relative_to(ROOT)))
candidate=read(ROOT/'theory361-projector-successor-candidate.json')
assert candidate['status']=='candidate' and candidate['semantic_executable'] is False and candidate['automatic_promotions']==0
query_receipt={
    'schema':'Theory361ActualOptionalCandidateQuery-v1','authority':'bounded actual advisory query receipt; candidate conclusions unpromoted',
    'automatic_promotions':0,'status':binding['status'],'status_evidence_pointer':['result','current_manual_receiver_bindings','status'],
    'exit_code':0,'checker_calls':binding['native_checker_calls'],
    'checker_calls_evidence_pointer':['result','current_manual_receiver_bindings','native_checker_calls'],
    'query_executes_constructors':binding['query_executes_constructors'],'atlas_mutated':packet['atlas_mutated'],
    'backend':packet['backend'],'argv':next(c['argv'] for c in original['commands'] if c['label']=='documented-projector-view'),
    'config':pair('theory361-search-projector-candidate.json'),
    'data':{key:pair(name) for key,name in config['data'].items()},
    'manual_registry':pair(config['manual_receiver_bindings']['manifest']),
    'candidate_packet':pair('theory361-projector-successor-candidate.json'),
    'candidate_id':candidate_id,'candidate_hits':hits,'candidate_status':candidate['status'],
    'candidate_semantic_executable':candidate['semantic_executable'],'candidate_guards':candidate['guards'],
    'raw_output':pair(str(raw.relative_to(ROOT))),'parsed_output':parsed,
    'read_trace':pair(str((OUT/'documented-projector-view.read-trace.json').relative_to(ROOT))),
    'same_actual_source_owned_cache_and_strict_pin_subset':final['checks']['optional_view_uses_same_source_cache_and_strict_pin_subset'],
    'parent_commitments':candidate['parents'],'no_receiver_or_standing_target_adapter_inferred':True}
query_receipt['previous_actual_query_receipt']=pair(str((OUT/'projector-query-receipt-v1.json').relative_to(ROOT)))
query_receipt['advisory_corpus_guard_receipt']=pair(str((OUT/'advisory-corpus-coverage-v1.json').relative_to(ROOT)))
candidate_ref=write_new('projector-query-receipt-v2.json',query_receipt)
print(json.dumps({'all_passed':True,'checks':len(final['checks']),'commands':len(final['commands']),
    'coverage':len(opened),'derived_bytecode':len(derived),'final_receipt':final_ref,'candidate_receipt':candidate_ref},sort_keys=True))
