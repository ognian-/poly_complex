from common_v1 import *
selected=D+'root/selected-records-input-v2.json';j=read(selected);assert len(j['records'])==89
A=D+'review-math-a/local-discharge-and-successor-v1.json';B=D+'review-math-b/completed-operands-and-pending-bindings-v1.json'
for r in read(A)['local_completed_operands']:assert not r['whole_predicate_closed']
for r in read(B)['rows']:assert not r['whole_binding_closed']
assert all(not r['full_parent_closed']for r in j['records'])
# Completed local operands must not remain current tasks.
for r in j['records']:
 for f in ['remaining_operand','next_exact_test']:assert 'Independently review the geometricflatness/Hilbertgerm comparison' not in r[f]
save('whole-binding-closure-review-v1',dict(schema='Theory420IndependentLiteralClosureReview-v1',status='PASS-ADVISORY',selected_records=pin(selected),independent_of_primary=True,accepted_bindings=[],literal_decision_pending=False,final_review=True,automatic_promotions=0,root_adoption_required=True,review_scope='Independent continuity comparison of current qualified receiver results, complete original predicates and fresh mathematical reviewer local-discharge decisions. This is not a new proof or one experiment per row.',actual_primary_coverage=pin(P+'actual-consumer-coverage-v2.json'),completed_operand_precedence=pin(P+'completed-operand-precedence-v1.json'),mathematical_reviews=[pin(A),pin(B)],current_residual_correction=pin(D+'root/current-residual-qualification-v1.json'),decision='No complete original compound binding is established by the reviewed new results. The specific completed subclauses are inputs globally; each missing original interface stays pending. No closure quota is imposed.',public_runtime_admission='Fresh independent runtime review, actual current public invocation and root service adoption are separate; this receipt does not claim completion of native general-program predicates.'))
print('PASS-ADVISORY')
