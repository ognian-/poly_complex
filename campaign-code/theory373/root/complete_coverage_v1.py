"""Root adjudication of actual bounded receiver/source passes, not scope counts."""
from pathlib import Path
from hashlib import sha256
import json,gzip
R=Path(__file__).resolve().parents[3]
def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b) if b[:2]==b'\x1f\x8b' else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def ref(p,pointer):return dict(manifest=pin(p),json_pointer=pointer,full_record_preserved=True)
def freeze(p,x):
 b=(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
H='campaign-code/theory373/review-publication/source-role-helper/'
seal=read(H+'seal-v1.json')
assert seal.get('automatic_promotions',0)==0
rows=[]
ap='campaign-code/theory373/analytic/receiver-passes-v1.json.gz'
ac='campaign-code/theory373/review-analytic/receiver-routing-corrections-v1.json'
cor={tuple(r['binding'].values()):i for i,r in enumerate(read(ac)['corrections'])}
for i,r in enumerate(read(ap)['receivers']):
 b=r['binding'];pair=(b['commitment_id'],b['facet_id'])
 corrections=[ref(ac,'/corrections/'+str(j)) for j,c in enumerate(read(ac)['corrections']) if (c['binding']['commitment_id'],c['binding']['facet_id'])==pair]
 rows.append(dict(**b,lane='analytic',actual_prospective_and_feedback_pass=ref(ap,'/receivers/'+str(i)),full_original_and_current_guard_refs=[r['full_assignment_ref'],r['full_current_context_ref']],root_literal_role_corrections=corrections,root_verdict='Bounded actual changed-producer/source-premise probe; corrected receiver role and all literal guards remain operative. No original completion inferred.',substantive_new_probe=True,full_parent_closed=False,native_execution=False,automatic_promotions=0))
gp='campaign-code/theory373/geometry/complete-receiver-passes-v1.json.gz'
gc='campaign-code/theory373/review-geometry/binding-role-corrections-v1.json.gz'
groups={}
for j,g in enumerate(read(gc)['groups']):
 for b in g['bindings']:groups[b['binding_index']]=j
assert len(groups)==496
for i,r in enumerate(read(gp)['passes']):
 rows.append(dict(commitment_id=r['parent'],facet_id=r['facet_id'],lane='geometry',actual_prospective_and_feedback_pass=ref(gp,'/passes/'+str(i)),root_literal_role_corrections=[ref(gc,'/groups/'+str(groups[r['binding_index']]))],root_verdict='Exact literal question/guard grouped source-role comparison. Admit only the six declared scoped geometry outputs; source applicability and original missing targets stay pending.',substantive_new_probe=True,full_parent_closed=False,native_execution=False,automatic_promotions=0))
ip=H+'all642-substantive-correction-crosswalk-v1.json'
for i,r in enumerate(read(ip)['rows']):
 rows.append(dict(commitment_id=r['commitment_id'],facet_id=r['facet_id'],lane='integral-history',actual_corrective_pass=ref(ip,'/rows/'+str(i)),receiver_assessment=r['substantive_assessment_ref'],full_original_and_current_guard_refs=[r['full_original_binding_ref'],r['full_current_context_and_guards_ref']],root_verdict='Individually authored literal facet test with distinct parent/coefficient/operand guards; prior14 exact controls plus newly assessed628. This supersedes the sufficiency of repeated parent probes and does not rewrite their frozen evidence.',substantive_new_probe=True,full_parent_closed=False,native_execution=False,automatic_promotions=0))
assert len(rows)==1734 and len({(r['commitment_id'],r['facet_id']) for r in rows})==1734
view=read('campaign-code/theory372/root/operative-successor-view-v1.json')
assert {(r['commitment_id'],r['facet_id']) for r in rows}=={tuple(p) for p in view['operative_pairs']}
action_files=[('campaign-code/theory373/review-analytic/source-action-adjudication-v1.json','source_action_verdicts','analytic'),('campaign-code/theory373/review-geometry/literal-action-corrections-v1.json','rows','geometry'),('campaign-code/theory373/review-integral/corrective-literal-actions-v1.json','actions','integral-history')]
actions=[]
for path,key,lane in action_files:
 for i,a in enumerate(read(path)[key]):actions.append(dict(lane=lane,actual_literal_source_test=ref(path,'/'+key+'/'+str(i)),original_action_closed=False,source_theorem_globally_verified=False,automatic_promotions=0))
assert len(actions)==46
coverage=freeze('campaign-code/theory373/root/complete-receiver-coverage-v1.json',dict(schema='RootAdjudicatedActualReceiverCoverage-v1',root_adjudicated=True,bindings=len(rows),source_actions=len(actions),rows=rows,actions=actions,fresh_corrective_seal=pin(H+'seal-v1.json'),scope_closure_authorized=True,claim_boundary='Substantive bounded probes and exact-source/receiver comparisons. Counts and preserved question references alone are not research; all broad endpoints and unspecified guards remain pending.',source_exposure_qualification=pin(H+'all2919-postfeedback-request-source-qualifications-v1.json.gz'),all_original_contexts_preserved=True,automatic_promotions=0))
prior=read('theory373-source-context-manifest-v1.json')
freeze('theory373-source-context-manifest-v2.json',dict(schema='Theory373SourceContext-v2',parent=pin('theory373-source-context-manifest-v1.json'),original_source_before_constructor=prior['source_before_constructor'],actual_substantive_completion=coverage,later_selected_primary_spans=pin(H+'later-selected-primary-reading-index-v1.json'),later_selected_request_source_qualifications=pin(H+'all2919-postfeedback-request-source-qualifications-v1.json.gz'),qualification='28 genuinely read operative primary spans qualify2919 later-selected pairs. Exposure is not applicability; no whole-source or imported proof certification. Initial parent-only packet is insufficient for628 facets and remains frozen; this append supplies individual receiver-local tests.',late_source_qualification=pin('campaign-code/theory373/root/sinc-source-qualification-v1.md'),mirrors_read_only=True,automatic_promotions=0))
print(json.dumps(dict(status='ROOT-ADJUDICATED',bindings=len(rows),source_actions=len(actions),coverage=coverage)))
