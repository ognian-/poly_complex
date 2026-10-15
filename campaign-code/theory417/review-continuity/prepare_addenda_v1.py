from common_v1 import *
from copy import deepcopy
I,IN,S,B,T,ctx,V,ctxby,op=opening()
# Preserve surprise leads as exact addenda to the already declared receiver identities.
mapping=[('determinant-holonomy-integral-fiber','t417-geometry-moment-successor',[20,33]),('global-cech-same-W-chain-descent','t417-geometry-w-successor',[15,33]),('AS3-newton-frobenius-at-ends','t417-integral-as3-changed-receiver',[42,48]),('compression-memory-versus-dilation','t417-analytic-boundary-original-interface',[58,67])]
feedback=read(D+'source-surprise/advisory-v2.json')['feedback'];questions=[]
for i,(alias,did,ns)in enumerate(mapping):
 f=feedback[i];assert f['id']==alias
 questions.append(dict(id=did,consumer_test_ordinals=ns,question=f['residual'],next_exact_test=f['residual'],original_surprise_lead_identity=alias,full_original_proposal=ref(D+'source-surprise/proposal-freeze-v1.json','/proposals/'+str(i)),actual_probe_and_feedback=ref(D+'source-surprise/advisory-v2.json','/feedback/'+str(i)),exact_probes=pin(D+'source-surprise/exact-probes-v1.json'),guard='Current completed same operands supersede the old missing subclauses: actual integral AS3 basis/gluing and all-forward-power equality are now inputs; use the root-selected receiver residuals. No whole parent closure or duplicated execution.',new_identity_credit=0,automatic_promotions=0))
extra=save('surprise-discovery-addenda-v1',dict(schema='Theory417SurpriseDiscoveryConservation-v1',questions=questions,identity_aliases={x[0]:x[1]for x in mapping},all_original_proposals_and_feedback_preserved=True,source_scope='Local determinant/chain constructions and failed commuting-strict Ando hypotheses. No global trace-fiber, full Cech descent or full group action inferred.',automatic_promotions=0))
blind=read(D+'blind/advisory-v2.json');disp=save('blind-orthogonal-dispositions-v1',dict(schema='Theory417BlindOrthogonalContinuityDispositions-v1',blind=pin(D+'blind/advisory-v2.json'),root_blind_adjudication=pin(D+'root/blind-adjudication-v1.json'),surprise=pin(D+'source-surprise/advisory-v2.json'),surprise_consumer_handoff=extra,all_four_clients_and15_gates_retained=True,unchanged_broad_client_closures=0,benchmark_rows=blind['standing_clients'],later_changed_receiver_join_required=True,propagation_execution_credit=0,automatic_promotions=0))
# Exact-string identities are checked; mathematical family overlap is not erased.
old=read(IN['new_discovery_handoff'])['questions'];new=[]
for tail,key in [('analytic/new-discovery-questions-v1.json','questions'),('integral/new-discovery-candidates-v1.json','questions'),('geometry/new-discoveries-v1.json','discoveries'),('root/marking/new-discoveries-v1.json','discoveries'),('runtime/new-discoveries-v1.json','questions')]:
 for r,rr in rows(D+tail,key):
  ns=r.get('consumer_test_ordinals',r.get('tests',r.get('declared_primary_consumer_test_ordinals')));assert ns
  new.append(dict(id=r['id'],primary=rr,question=r.get('question',r.get('next_exact_test')),consumers=ns))
assert len({r['id']for r in old})==859 and len({r['id']for r in new})==len(new)
oldby={r['id']:r for r in old};reuse=[r['id']for r in new if r['id']in oldby]
def norm(q):return ' '.join(str(q).casefold().split())
oldtext=defaultdict(list)
for r in old:
 for k in ['original_question_preserved','next_exact_test']:
  if k in r:oldtext[norm(r[k])].append(r['id'])
exact=[dict(new_identity=r['id'],old_identities=oldtext[norm(r['question'])])for r in new if norm(r['question'])in oldtext]
save('discovery-identity-audit-v1',dict(schema='Theory417DiscoveryIdentityAudit-v1',inherited_groups=859,current_primary_proposals=len(new),current_exact_id_reuses=reuse,exact_normalized_question_matches=exact,primary_questions=new,surprise_identity_aliases={x[0]:x[1]for x in mapping},runtime_join=ref(D+'runtime/new-discoveries-v1.json','/new_current_consumer_joins'),rule='A new named receiver question is an appended commitment, not an independent mathematical discovery merely because it has a new ID. Exact duplicates/reuses are merged by identity; all original consumer-specific guards remain. Current primary questions materially change operands or explicitly retain a broader interface. Source-surprise leads are linked to their declared current receiver families rather than creating duplicate identities.',automatic_promotions=0))
# Correct the family quotient's analytic consumers from actual record family tags.
q=deepcopy(read(P+'family-quotient-v1.json'));A=read(D+'analytic/proposed-records-v1.json')['records']
for r in q['rows']:
 if r['id'].startswith('analytic:'):
  name=r['id'].split(':')[1];r['declared_consumers']=sorted(x['ordinal']for x in A if name in x.get('semantic_family_ids',[]))
 r.pop('independent_training_family_count',None);r['statistical_independence_not_inferred']=True
q['rows'].append(dict(id='root-runtime:typed-full174-product-application',primary_argument=ref(D+'runtime/new-discoveries-v1.json','/new_current_consumer_joins/0'),declared_consumers=[87],mathematical_family_overlap='root-marking:full174-original312-exact-conic',consumer_propagation_execution_credit=0,statistical_independence_not_inferred=True));q['current_family_count']=len(q['rows']);q['root_runtime_final_family_pending']=False
save('family-quotient-v2',q)
print(dict(surprise_addenda=extra,blind_dispositions=disp,primary_new_question_records=len(new),exact_reuses=reuse,exact_text_matches=exact))
