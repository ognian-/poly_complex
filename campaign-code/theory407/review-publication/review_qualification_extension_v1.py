"""Independent bounded review of current qualification extension and closure adapter."""
from audit_support_v1 import *
import copy,importlib.util,sys
E=D+'review-runtime/qualification-extension-v1/'
sys.path.insert(0,str(ROOT/E))
def module(name,path):
 spec=importlib.util.spec_from_file_location(name,ROOT/path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
h=module('t407_independent_extension',E+'extend_qualifications_v1.py');rec=read(H+'current-qualification-extension-v1.json');admission=rec['admission']['path']
for ref in refs(rec):
 if isinstance(ref.get('bytes'),int):check(ref)
outputs=h.build(admission)
for path,b in outputs.items():assert (ROOT/path).read_bytes()==b
h.verify_installed(require_live=True)
old=read(rec['previous_configuration']);new=read(rec['current_configuration']);oldq=read(rec['previous_qualifications']);newq=read(rec['current_qualifications']);correction=read(rec['correction']);ad=read(admission)
assert len(oldq['qualifications'])==18 and len(newq['qualifications'])==24
assert newq['qualifications'][:18]==oldq['qualifications']
for got,want in zip(newq['qualifications'][18:],correction['qualifications']):
 for k,v in want.items():assert got[k]==v,(k,got['record_id'])
assert new['checked_source_services']==old['checked_source_services'] and new['checked_source_services']['services']==233
assert new['runtime_revision']==old['runtime_revision'] and new['data']==old['data']
assert {k:v for k,v in new['reviewed_frontier'].items()if k not in ['current_receiver_qualifications','required_qualification_record_ids']}=={k:v for k,v in old['reviewed_frontier'].items()if k not in ['current_receiver_qualifications','required_qualification_record_ids']}
assert len(set(new['reviewed_frontier']['required_qualification_record_ids']))==24
reader=h.read;hostiles=[]
def reject(name,mutate):
 bad=copy.deepcopy(ad);mutate(bad);h.read=lambda p:bad if p==admission else reader(p)
 try:h.build(admission)
 except (ValueError,AssertionError,KeyError)as e:hostiles.append(dict(case=name,rejected=True,reason=str(e)))
 else:raise AssertionError('Accepted hostile '+name)
 finally:h.read=reader
reject('boolean-automatic-promotions',lambda a:a.update(automatic_promotions=False))
reject('missing-root-admission',lambda a:a.update(root_adjudicated=False))
reject('changed-independent-source',lambda a:a['independent_review'].update(sha256='0'*64))
reject('dropped-consumer',lambda a:a['qualifications'].pop())
reject('unreviewed-statement',lambda a:a['qualifications'][0].update(current_statement='Every finite observer set is injective.'))
reject('native-cast',lambda a:a['qualifications'][0].update(native_execution=True))
f=module('t407_independent_finish',E+'finish_with_qualification_v2.py');original,adapted=f.reviewed_source()
expected=original.replace('theory407-search-current-v1.json','theory407-search-current-v2.json').replace('theory407-search-manual-v1.md','theory407-search-manual-v2.md')
needle=" for key in ['current_scope_qualification','current_search_deployment_repair']:"
assert expected.count(needle)==1
expected=expected.replace(needle," refs.update(current_qualification_extension='"+h.RECEIPT+"',current_qualified_record_manifest='"+h.NEW_Q+"')\n"+needle)
assert adapted==expected and original.count('theory407-search-current-v1.json')==6 and original.count('theory407-search-manual-v1.md')==5
out=dict(schema='Theory407IndependentCurrentQualificationExtensionReview-v1',status='PASS-ADVISORY',independent_of_primary=True,automatic_promotions=0,current_extension=pin(H+'current-qualification-extension-v1.json'),root_admission=rec['admission'],independent_semantic_correction=rec['correction'],implementation=pin(E+'extend_qualifications_v1.py'),finish_adapter=pin(E+'finish_with_qualification_v2.py'),positive_exact_outputs_verified=True,live_aliases_equal_v2=True,old18_qualification_prefix_preserved=True,new6_exact_semantics_preserved=True,total_mandatory_qualifications=24,service_registry_and233_contracts_unchanged=True,frontier_records_and_native_runtime_unchanged=True,hostile_controls=hostiles,original_finish_sha256=sha256(original.encode()).hexdigest(),adapted_finish_sha256=sha256(adapted.encode()).hexdigest(),closure_adapter_changes=dict(snapshot_filename_occurrences=11,new_frontier_pointer_keys=['current_qualification_extension','current_qualified_record_manifest'],all_other_source_bytes_preserved=True),authority='Six mandatory current-view precision guards narrow ambiguous shorthand to its already proved epsilon/fixed-window scope. No source mathematics, native capability, or closure criterion is broadened.',public_execution_review_separate=True)
freeze('qualification-extension-review-v1.json',out)
print(json.dumps(dict(status='PASS-ADVISORY',qualified=24,hostiles=len(hostiles),exact_closure_source_scope=True)))
