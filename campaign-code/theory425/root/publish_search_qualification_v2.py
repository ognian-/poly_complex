from pathlib import Path
from hashlib import sha256
import json,copy
ROOT=Path(__file__).resolve().parents[3];D=ROOT/'campaign-code/theory425/root'
def pin(p):
 p=ROOT/p if isinstance(p,str)else p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def write(p,v):
 p=ROOT/p if isinstance(p,str)else p;assert not p.exists();p.write_text(v if isinstance(v,str)else json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False)+'\n');return pin(p)
oldq=D/'reviewed-record-receiver-qualifications-v2.json';q=json.loads(oldq.read_text());changed=[]
old='They do not produce the132 missing K3 supports or resolve the remaining principal conic phases.'
new='The132 supports already have proved existence and uniqueness; their explicit equations, places and moving transport remain open, as do the remaining principal conic phases.'
for r in q['qualifications']:
 if old in r.get('current_statement',''):
  r['previous_current_statement']=r['current_statement'];r['current_statement']=r['current_statement'].replace(old,new);r['current_statement_precedence']='Theory425 final semantic review: support existence/uniqueness is a completed input; equations and moving transport remain.';changed.append(r['record_id'])
assert len(changed)==8 and len(q['qualifications'])==814
q['previous_qualifications']=pin(oldq)
q['final_semantic_correction']=dict(root_adjudicated=True,automatic_promotions=0,changed_record_ids=changed,scope='Only the support-existence wording in current statements; all historical bytes, current guards and remaining operands preserved.')
qr=write(D/'reviewed-record-receiver-qualifications-v3.json',q)
policy=dict(schema='Theory425ReturnedReceiverMetadataQualification-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,current_receiver_field='current_receiver_qualification.current_actual_receiver when present; otherwise actual_receiver of the unprojected current record',historical_top_level_metadata=['actual_receiver','original_receiver'],guard='Historical projected records retain these top-level metadata fields even when statement/guards/residual/next test are current. Do not treat a historical top-level receiver as a new original comparison.',new425_records='Their actual_receiver is current; qualified corrections remain mandatory.',new_pending_question=dict(id='t425-current-view-receiver-projection',parent='search-prospective-cross-lineage',question='Can the current qualified frontend expose current receiver fields unambiguously while retaining exact historical metadata?',completion_test='Versioned adapter validates nonempty current receiver fields, returns them as current with historical fields preserved, passes old projected P2/octic and unchanged-record controls, preserves authority and exact original record pins.',watchers=['qualified-record-schema','receiver-qualifications','new-current-producers'],next_test='Implement receiver-field overlay in a versioned view and compare actual current qualification with top-level receiver; test missing-field fallback and invalid guard rejection.'),source_ingredient_guard=pin(D/'gram-quotient-adapter-output-v1.json'),current_qualifications=qr)
pr=write(D/'search-receiver-field-policy-v1.json',policy)
cfg=json.loads((ROOT/'theory425-search-current-v1.json').read_text())
cfg.update(immutable_configuration='theory425-search-current-v2.json',immutable_manual='theory425-search-manual-v2.md',manual='theory425-search-manual-v2.md',documentation_revision='theory425-v2',previous_documentation_configuration=pin('theory425-search-current-v1.json'),documentation_change='Append precise historical receiver metadata policy and correct support-existence wording in8current qualification statements; same3999records/314services/native436rules443interfaces.',current_receiver_field_policy=pr)
cfg['reviewed_frontier']['current_receiver_qualifications']=qr
cfg['policy_bound_native_search']['prepare']=cfg['policy_bound_native_search']['prepare'].replace('theory425-search-current-v1.json','theory425-search-current-v2.json')
cr=write('theory425-search-current-v2.json',cfg)
manual=(ROOT/'theory425-search-manual-v1.md').read_text().replace('theory425-search-current-v1.json','theory425-search-current-v2.json').replace('theory425-search-manual-v1.md','theory425-search-manual-v2.md')
anchor='Use literal receivers and inspect current qualifications.'
manual=manual.replace(anchor,anchor+' For projected historical records, top-level `actual_receiver`/`original_receiver` remain historical metadata: use `current_receiver_qualification.current_actual_receiver` when present. The frontend already rewrites statements, guards, residuals and next tests, but does not yet rewrite those two receiver fields. New425records have their current receiver directly. The [operative field policy](campaign-code/theory425/root/search-receiver-field-policy-v1.json) retains a concrete successor test for a versioned receiver overlay. The132 K3 supports already have existence and uniqueness; their equations and moving transport remain open.')
manual=manual.replace('[current qualifications](campaign-code/theory425/root/receiver-qualifications-v2.json)','[current qualifications](campaign-code/theory425/root/reviewed-record-receiver-qualifications-v3.json)')
mr=write('theory425-search-manual-v2.md',manual)
ad=write(D/'search-qualification-admission-v2.json',dict(schema='Theory425SearchQualificationAdmission-v2',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,previous_configuration=pin('theory425-search-current-v1.json'),previous_manual=pin('theory425-search-manual-v1.md'),configuration=cr,manual=mr,receiver_qualifications=qr,field_policy=pr,changed_current_statements=changed,new_records=0,new_services=0,native_changes=0,meaning='Append-only current view correction; no historical evidence or completion predicate rewritten. Actual public review and separate alias activation required.'))
print(json.dumps({'admission':ad,'configuration':cr,'manual':mr,'qualifications':qr,'field_policy':pr}))
