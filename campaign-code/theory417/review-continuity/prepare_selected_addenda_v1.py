from common_v1 import *
from collections import defaultdict,deque
cp=pin(D+'root/selected-records-input-v1.json');C=read(cp)['records'];assert len(C)==89;by={r['ordinal']:r for r in C};pre=pin(D+'root/current-producer-precedence-v1.json')
q=dict(id='t417-normalized-NPT-full1457-gradient',question='Compute the exact trace-normalized objective gradient on the full1457 admissible tangent directions and use it to certify a genuinely new trace-one positive NPT descent step.',consumer_test_ordinals=[9,45],actual_receiver=by[45]['actual_receiver'],completed_scoped_input='The inherited trace excess7200061/7200000 is identified. Exact normalization of retained414–417 endpoints and417 fixed directions preserves positivity,NPT and strict descent; final417 normalized quotient2.619922939816220471833294268807861080899172795853295984. This is completed fixed-direction descent, not a recomputed normalized-objective gradient.',next_exact_test='Derive and independently check all1457 components for the normalized objective with its actual trace-one constraint and declared reference/generator; certify a new trace-one positive NPT step by directed bounds and hostile normalization controls.',guards=['Normalize matrices and directions by the exact inherited mass; preserve old raw evidence as historical inputs.','Use the actual declared block/tangent domain; do not introduce offdiagonal M54 reset blocks.','A chosen finite descent direction does not establish full gradient stationarity or global optimality.','Normal ancillary finite-window contraction is a different theorem and does not certify instantaneous MLSI or global NPT optimality.','Retained endpoint repair does not validate unexamined legacy searches, gradients or all historical endpoints.'],falsifier='Any nonunit trace, lost positivity/NPT, failure of a full tangent derivative check, or an objective increase under outward bounds refutes the proposed next step.',reopening_conditions=['New actual normalized gradient or exact target-domain map.','Concrete inconsistency in the normalization mass, quotient convention or inherited endpoint.'],evidence=[pin(D+'review-analytic/trace-origin-receipt-v1.json'),pin(D+'review-analytic/historical-normalized-npt-receipt-v1.json'),pin(D+'review-analytic/independent-quantum-receipt-v2.json'),pin(D+'review-analytic/advisory-packet-v1.json')],current_selected_records=[ref(cp,'/records/8'),ref(cp,'/records/44')],current_qualification=pre,root_adoption_required=True,root_adjudicated=False,automatic_promotions=0)
np=save('normalized-gradient-question-proposal-v1',dict(schema='Theory417NormalizedGradientSuccessorProposal-v1',questions=[q],explicit_parent_scope_authorized=True,root_adoption_required=True,automatic_promotions=0))
# Conservative proof-provenance graph; no generic shared review file creates an edge.
parent={n:n for n in by};graph={n:set()for n in by};joins=[];original=[];taggroups=defaultdict(list)
def find(n):
 while parent[n]!=n:parent[n]=parent[parent[n]];n=parent[n]
 return n
def join(ns,kind,evidence,label):
 ns=sorted(set(ns));assert all(n in by for n in ns)
 if len(ns)<2:return
 joins.append(dict(kind=kind,label=label,ordinals=ns,evidence=evidence,new_execution_credit=0))
 for n in ns[1:]:parent[find(n)]=find(ns[0]);graph[ns[0]].add(n);graph[n].add(ns[0])
for r in C:
 candidate=resolve(r['original_candidate']);fields={k:candidate[k]for k in ['family_ids','semantic_family_ids']if k in candidate}
 original.append(dict(record_id=r['id'],ordinal=r['ordinal'],original_candidate=r['original_candidate'],namespaced_family_fields=fields))
 for values in fields.values():
  for tag in values:taggroups[(r['original_candidate']['manifest']['path'],tag)].append(r['ordinal'])
for (packet,tag),ns in sorted(taggroups.items()):join(ns,'same-primary-declared-mathematical-family',pin(packet),tag)
for i,x in enumerate(read(pre)['qualifications']):
 assert x['root_adjudicated'] and x['evidence']
 for e in x['evidence']:pin(e)
 join(x['consumer_test_ordinals'],'explicit-current-root-producer-consumers',ref(pre,'/qualifications/'+str(i)),x['id'])
# 87 consumes the actual services from the exact producer contract, not an independent proof.
join([8,13,14,41,49,64,87],'same-selected-offset-service-producer',pin(D+'runtime/selected-offset-mellin-dependencies-v1.json'),'selected-offset-Mellin')
join([9,10,30,34,35,45,52,62,65,70,87],'same-normal-entropy-service-producer',pin(D+'runtime/normal-ancillary-entropy-dependencies-v1.json'),'normal-ancillary-entropy')
join([8,11,13,14,41,49,64,87],'same-Gamma-GEM-prefix-service-producer',pin(D+'runtime/gamma-gem-prefix-dependencies-v1.json'),'Gamma-GEM-prefix')
join([87,88],'same-full174-product-service-producer',[pin(D+'runtime/principal174-dependencies-v1.json'),pin(D+'runtime/product312-dependencies-v1.json')],'principal174-product312')
uf=defaultdict(list)
for n in by:uf[find(n)].append(n)
components=[sorted(ns)for ns in uf.values()];components.sort(key=lambda ns:ns[0]);bfs=[];unseen=set(by)
while unseen:
 start=min(unseen);todo=[start];seen={start};unseen.remove(start)
 while todo:
  n=todo.pop()
  for m in graph[n]-seen:seen.add(m);unseen.remove(m);todo.append(m)
 bfs.append(sorted(seen))
assert components==bfs
families={by[n]['id']:by[min(ns)]['id']for ns in components for n in ns}
p=save('mathematical-family-quotient-v1',dict(schema='Theory417MathematicalFamilyQuotientAdvisory-v1',status='ADVISORY-ONLY',selected_records=cp,precedence=pre,record_count=89,original_candidate_records=original,joins=joins,component_count=len(components),components=[dict(representative=by[min(ns)]['id'],ordinals=ns,record_ids=[by[n]['id']for n in ns])for ns in components],families=families,root_decision_fields=dict(family_quotient_count=len(components),record_family_quotient=families),mathematical_family_argument_catalog=pin(P+'family-quotient-v2.json'),guards=['Only actual declared candidate family tags are joined, namespaced by exact primary packet.','Cross-lane joins use explicit current root producer/consumer qualifications or actual common service producer dependencies.','Generic shared reviews, old taxonomy, source proximity and identical labels across lanes do not create edges.','Transitive connected components are conservative dependence groups, not an ontology or proof of independence.','89 consumer records and duplicated bindings are not89 independent samples; no statistical independence claimed for any component.','This receipt adds no mathematical reexecution, new source execution, learned transition, native admission or literal closure.'],training_effective_sample_size=0,new_execution_credit=0,new_source_execution_credit=0,root_adjudicated=False,root_adoption_required=True,automatic_promotions=0,validation=dict(all89_original_candidate_pointers_resolved=True,union_find_equals_independent_BFS=True,exact_map_total_and_representatives_valid=True,components_sizes=[len(ns)for ns in components],actual_provenance_join_count=len(joins))))
print(dict(normalized_gradient_question=np,mathematical_family_quotient=p,components=[len(ns)for ns in components]))
