from pathlib import Path
import sys,json,hashlib,time
P=Path(__file__).resolve().parent;ROOT=P.parents[2];sys.path.insert(0,str(ROOT/'campaign-code/theory387/continuity-prep'))
from read_inventory_v1 import Adapter
a=Adapter(ROOT/'campaign-code/theory387/continuity-prep/adapter-input-v2.json');assignment=json.load(open(ROOT/'campaign-code/theory387/continuity-prep/assignment-analytic-v1.json'));rows=[]
for i,b in enumerate(assignment['original_binding_assignments']):
 z=a.binding_payload(b['commitment_id'],b['facet_id'],all_contexts=True);r=z['latest_receiver'];old=r['latest_primary_binding_pass'];context=z['original_registered_context'];literal_question=context.get('explicit_prospective_request')or context.get('question')or z['literal_historical_question'];residual=r['latest_root_current_residual'];q=(b['facet_id']+' '+b['commitment_id']+' '+str(literal_question)+' '+str(residual)+' Does the current atlas supply the marked map, core, coefficient and domain required by this exact receiver?')[:4096]
 rows.append(dict(binding_index=i,commitment_id=b['commitment_id'],facet_id=b['facet_id'],original_question=literal_question,parent_question=z['literal_historical_question'],current_residual=residual,current_family=old.get('family_index'),current_receiver_ref=r['latest_coverage_ref'],original_operative_row=z['original_operative_row'],original_context=context,all_context_refs=z['all_context_refs'],review_qualifications=r['latest_root_review_qualifications'],additive_qualifications=r['latest_authoritative_application_qualification'],query=q,question_frozen_before_binding_proposal=True,automatic_promotions=0))
 if i%100==0:print(i,flush=True)
(P/'literal-binding-questions-v1.json').write_text(json.dumps(dict(schema='Theory387AnalyticLiteralQuestions-v1',frozen_time=time.time(),rows=rows,configuration_sha256=hashlib.sha256((ROOT/'search-current.json').read_bytes()).hexdigest()),indent=2))
print('frozen',len(rows))
