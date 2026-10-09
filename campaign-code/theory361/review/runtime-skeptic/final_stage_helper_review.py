"""Final bounded staging/resolver review without writing dependency manifests."""
from copy import deepcopy
from hashlib import sha256
import importlib.util
import json
from pathlib import Path

R=Path(__file__).resolve().parents[4]
OWN=Path(__file__).resolve().parent
S=R/'campaign-code/theory361/search-prep/staged-v3'
P=R/'campaign-code/theory361/search-prep/staged-v2'
HELPER=R/'campaign-code/theory361/search-prep/freeze_staging_v3.py'

def digest(path):return sha256(path.read_bytes()).hexdigest()
def read(path):return json.loads(path.read_text())

checks={}
receipt=read(S/'campaign-code/theory361/search-staging-receipt.json')
checks['every_final_staged_v3_digest_exact']=all(digest(S/ref['path'])==ref['sha256'] for ref in receipt['files'])
checks['every_installed_unactivated_root_digest_equals_stage']=all(digest(R/ref['path'])==ref['sha256'] for ref in receipt['files'])
manifest=read(S/'adjudication/theory361/manifest.json')
raw=(S/'adjudication/theory361/records.jsonl').read_bytes()
parent=(R/'adjudication/theory360/records.jsonl').read_bytes()
checks['registry_80_rows_exact_69_row_102108_byte_prefix']=len(raw.splitlines())==80 and len(parent.splitlines())==69 and len(parent)==102108 and raw.startswith(parent)
checks['all_final_registry_pins_exact']=all(digest(S/ref['path'] if (S/ref['path']).is_file() else R/ref['path'])==ref['sha256'] for ref in manifest['pins'])
for name in ['theory361_services.py','theory361_interfaces.py','theory361_search.py']:
    checks['unchanged_from_v2_'+name]=(S/'apoly'/name).read_bytes()==(P/'apoly'/name).read_bytes()
old=(P/'apoly/theory361_adjudication.py').read_text()
new=(S/'apoly/theory361_adjudication.py').read_text()
expected=old.replace("    result=algorithm().query(question, limit=limit, **intent)",
                     "    from theory361_services import verify\n    verify()\n    result=algorithm().query(question, limit=limit, **intent)\n    verify()",1)
checks['standalone_query_adds_only_before_after_runtime_verification']=new==expected
live=(S/'apoly/theory361_live_search_current.py').read_text();config=read(S/'theory361-search-current.json')
checks['active_v3_root_question_source_pointers']=config['current_root_adjudication']=='theory361-commitment-adjudication-v3.json' and config['source_context_manifest']=='theory361-source-context-manifest-v3.json' and config['retained_question_context']['manifest']=='theory361-question-context-v3.json' and 'theory361-question-context-v3.json' in live and 'theory361-commitment-adjudication-v3.json' in live
checks['additive_compact_guard_refinement_exposed_and_pinned_by_helper']=config['compact_guard_refinement']=='theory361-compact-guard-refinement.json' and "result['compact_guard_refinement']" in live and "config['compact_guard_refinement']" in HELPER.read_text()
checks['corrected_excerpt_refinement_exposed_and_pinned_by_helper']=config['source_excerpt_pin_refinement']=='theory361-source-excerpt-pin-refinement.json' and "result['source_excerpt_pin_refinement']" in live and "config['source_excerpt_pin_refinement']" in HELPER.read_text()

spec=importlib.util.spec_from_file_location('_t361_independent_freeze_helper_review',HELPER)
helper=importlib.util.module_from_spec(spec);spec.loader.exec_module(helper)
resolver=helper.ExcerptDiagnosticResolver()
audit=read(R/helper.OCCURRENCE_AUDIT)
checks['exact_occurrence_audit_hash_verified']=digest(R/helper.OCCURRENCE_AUDIT)==helper.OCCURRENCE_AUDIT_SHA
occurrences=[]
for container in audit['occurrences']:
    value=read(R/container['path'])
    for pointer in container['json_pointers']:
        node=value
        for key in pointer:node=node[key]
        assert (node['path'],node['sha256'])==(helper.BAD_PATH,helper.BAD_SHA)
        assert resolver.exclude(container['path'],node['path'],node['sha256'],tuple(pointer))
        occurrences.append({'container':container['path'],'pointer':pointer})
checks['all_exact_71_historical_occurrences_classified_only']=len(occurrences)==71 and len(resolver.exclusions)==71
controls=[]
for container,pointer,target,expected in [
    ('theory361-source-context-manifest-v3.json',('sources',11,'selected_passages',4),helper.BAD_PATH,helper.BAD_SHA),
    (audit['occurrences'][0]['path'],('not_enumerated',),helper.BAD_PATH,helper.BAD_SHA),
]:
    try:resolver.exclude(container,target,expected,pointer)
    except ValueError as error:controls.append({'container':container,'pointer':list(pointer),'rejected':True,'reason':str(error)})
    else:raise AssertionError('unqualified historical pair was ignored')
checks['wrong_current_container_and_wrong_pointer_reject']=len(controls)==2
checks['correct_active_pair_receives_no_exception']=resolver.exclude('theory361-source-context-manifest-v3.json',helper.BAD_PATH,helper.CORRECT_SHA,('sources',11,'selected_passages',4)) is False
checks['other_mismatch_receives_no_exception']=resolver.exclude('theory361-source-context-manifest-v3.json',helper.BAD_PATH,'0'*64,('sources',11,'selected_passages',4)) is False
current_hash=digest(R/audit['occurrences'][0]['path'])
with_changed=deepcopy(audit['occurrences'][0]);with_changed['sha256']='0'*64
resolver.allowed[with_changed['path']]=with_changed
try:resolver.exclude(with_changed['path'],helper.BAD_PATH,helper.BAD_SHA,tuple(with_changed['json_pointers'][0]))
except ValueError as error:
    controls.append({'control':'changed raw container digest','rejected':True,'reason':str(error)})
else:raise AssertionError('changed enumerated raw container was accepted')
checks['changed_raw_container_cannot_use_exception']=True

# Independently inspect the inherited delegation order: every old pin is
# checked before JSON semantic traversal is delegated, and current references
# compare exact target bytes before reaching the inherited skip.
source=HELPER.read_text()
checks['inherited_raw_pins_checked_before_delegation']=source.index("for ref in inherited.values():") < source.index("if name in inherited: continue") and "if pin(ref['path'])['sha256'] != ref['sha256']" in source
checks['current_reference_hash_mismatches_remain_fatal']="if expected is not None and pin(target)['sha256'] != expected:" in source and "raise ValueError('changed referenced evidence: '+target)" in source

packet={'schema':'Theory361FinalStageHelperSkeptic-v1','authority':'advisory software/metadata/resolver review; no dependency freeze or mathematical promotion',
        'automatic_promotions':0,'actual_activation':False,'all_passed':all(checks.values()),'checks':checks,
        'registry_pins_checked':len(manifest['pins']),'staging_files_checked':len(receipt['files']),
        'historical_occurrences_checked':len(occurrences),'negative_controls':controls,
        'pins':[{'path':str(path.relative_to(R)),'sha256':digest(path)} for path in [HELPER,R/helper.OCCURRENCE_AUDIT,S/'campaign-code/theory361/search-staging-receipt.json',R/'campaign-code/theory361/search-prep/delivery-receipt-v3.json']],
        'bounds':['The dependency-freeze helper is imported and its bounded resolver tested; its freeze() is not called here.','Exact installed native activation and current atlas/grammar counts await root publication and activation.','Only the listed 71 exact JSON occurrences, qualified by full raw-container hash and pointer, can exclude the one known historical diagnostic pair.']}
assert packet['all_passed'],checks
target=OWN/'final-stage-helper-receipt-v1.json';assert not target.exists()
target.write_text(json.dumps(packet,indent=2,sort_keys=True)+'\n')
print(json.dumps({'all_passed':True,'checks':len(checks),'historical_occurrences':len(occurrences),'negative_controls':len(controls)},sort_keys=True))
