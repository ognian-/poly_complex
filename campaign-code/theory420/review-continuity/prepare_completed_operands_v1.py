"""Preserve exact completed clauses without closing their larger conjunctions."""
from common_v1 import *
A=D+'review-math-a/local-discharge-and-successor-v1.json';B=D+'review-math-b/completed-operands-and-pending-bindings-v1.json'
a=read(A);b=read(B)
rows0=[]
for i,r in enumerate(a['local_completed_operands']):rows0.append(dict(id=r['id'],exact_reviewed_clause=ref(A,'/local_completed_operands/'+str(i)),completed_clause=r['completed'],remaining_original_conjuncts=r['not_completed'],whole_binding_closed=False))
for i,r in enumerate(b['rows']):rows0.append(dict(id=r['id'],exact_reviewed_clause=ref(B,'/rows/'+str(i)),completed_clauses=r['discharged_clauses'],remaining_original_conjuncts=r['remaining_conjuncts'],whole_binding_closed=False))
p=save('completed-operand-precedence-v1',dict(schema='Theory420CompletedOperandPrecedenceAdvisory-v1',rows=rows0,current_root_math=pin(D+'root/mathematical-adjudication-v1.md'),current_root_qualifications=pin(D+'root/receiver-qualifications-v1.json'),applies_to_all_current_and_successor_consumers=True,operative_rule='Use each completed local clause as an input wherever the same marked receiver is consumed. Historic original questions remain intact by reference; their completed clauses cease to be tasks. Remaining conjuncts and missing original interfaces stay pending. No closure follows from phrase matching.',all_historical_original_predicates_retained=True,new_whole_binding_closures=0,automatic_promotions=0,root_adoption_required=True))
r=a['new_discovery'];save('review-discovery-questions-v1',dict(schema='Theory420ReviewDiscoveryQuestions-v1',questions=[dict(id=r['id'],question=r['successor_question'],next_exact_test=r['successor_question'],consumer_test_ordinals=[19,23,76,78],current_completed_input=r['statement'],exact_review=ref(A,'/new_discovery'),guards=[r['does_not_assert'],'Every flat deformation retains class3h^2-[scroll]; outside-span carrier remains separate.'],automatic_promotions=0)],automatic_promotions=0))
print(p)
