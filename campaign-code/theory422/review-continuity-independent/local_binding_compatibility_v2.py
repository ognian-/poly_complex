"""Append an explicit metadata adapter for the existing independent zero-closure review."""
import json,pathlib,hashlib,sys
ROOT=pathlib.Path('.').resolve();D=pathlib.Path('campaign-code/theory422/review-continuity-independent')
def pin(p):
 p=str(p);b=pathlib.Path(p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def read(p):return json.loads(pathlib.Path(p).read_text())
def write(p,x):
 b=(json.dumps(x,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode()
 if p.exists():assert p.read_bytes()==b,('immutable',str(p))
 else:p.write_bytes(b)
oldpath=D/'local-binding-review-v1.json';old=read(oldpath);struct=read(D/'local-binding-structural-checks-v1.json');assembly=read(D/'assembly-review-v1.json');scope=read('campaign-code/theory422/root/execution-scope-v1.json');opening=scope['operative_binding_view']
assert pin(opening['path'])==opening
assert old['selected_records']==assembly['selected_records']==pin('campaign-code/theory422/root/selected-records-input-v2.json')
assert old['accepted_bindings']==[] and old['whole_binding_closures']==0 and old['whole_parent_closures']==0
assert struct['counts']['pending_bindings']==2272 and struct['counts']['completed_inputs']==158
assert assembly['all_exact_original_predicates_preserved']and assembly['all_pending_context_memberships_preserved']and assembly['completed_bindings_and_partial_history_exact']
receipt=dict(schema='Theory422IndependentExactBindingReview-v1',status='PASS-ADVISORY',automatic_promotions=0,opening_operative_view=opening,selected_records=old['selected_records'],current_producer_precedence=old['current_producer_precedence'],recommendation='RETAIN-ALL-COMPOUND-BINDINGS-WITH-COMPLETED-SUBCLAUSE-INPUTS',new_whole_binding_closures=0,broad_parent_closures=0,accepted_bindings=[],bindings=[],record_ids=[],new_producers=[],independent_of_primary=True,completed_prefix_exactly_preserved=True,do_not_rewrite_historical_record_or_contexts=True,preserve_completed_binding_as_input_and_reopen_after_dependency_change=True,pending_bindings=2272,old_completed_inputs=158,total_completed_inputs=158,literal_decision_pending=False,final_review=True,root_adjudicated=False,root_adoption_required=True,previous_independent_mathematical_review=pin(oldpath),exact_structural_review=pin(D/'local-binding-structural-checks-v1.json'),exact_assembly_review=pin(D/'assembly-review-v1.json'),independent_advisory_packet=pin(D/'advisory-packet-v1.json'),compatibility_scope='This append-only receipt expresses the already reviewed zero-whole-binding decision in the exact metadata schema required by review_count_view_v2.py. It adds no proof, closure, producer, source execution or authority. The empty new_producers list means producers for newly closed whole bindings; current scoped construction operands remain admitted separately.',historical_continuity_role_qualification='The frozen continuity advisory v2 pins local-binding-review-v1 as its original independent mathematical decision. This receipt pins that unchanged review and supplies the publication-compatible metadata role. Root may select this receipt explicitly for current closure without rewriting the frozen continuity packet; both roles retain the same selected records, exact opening partition and zero closures.',mathematical_research_credit=0,source_execution_credit=0)
newpath=D/'local-binding-review-v2.json';write(newpath,receipt)
sys.path.insert(0,str(ROOT/'campaign-code/theory422/publication-engineering'))
from review_count_view_v2 import review_count_view
view,projection=review_count_view(receipt,pin(newpath),opening,old['selected_records'],read,pin)
assert view['recommendation']=='PRESERVE-EXACT-COMPLETED-PREFIX' and view['new_whole_binding_closures']==0 and view['total_completed_inputs']==158
validation=dict(schema='Theory422IndependentBindingCompatibilityValidation-v1',status='PASS',read_only_checker=True,review=pin(newpath),prior_review=pin(oldpath),checker=pin('campaign-code/theory422/publication-engineering/review_count_view_v2.py'),derived_projection=projection,mathematical_claims_unchanged=True,opening_completed_count=158,pending_binding_count=2272,new_whole_binding_closures=0,automatic_promotions=0,mathematical_research_credit=0,source_execution_credit=0)
write(D/'local-binding-compatibility-validation-v1.json',validation)
print(json.dumps(dict(receipt=pin(newpath),validation=pin(D/'local-binding-compatibility-validation-v1.json'),status='PASS'),indent=2))
