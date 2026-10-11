"""Check detailed residual clauses, cross-line guards and parent-only guards."""
from audit_support_v1 import *
import json

handoff=read(PREFIX+'root/residual-handoff-v1.json')
scope=read('planning/after-theory377/scope-v1.json')
parents={q['commitment_id']:q for q in scope['questions']}
view=read(PREFIX+'root/operative-successor-view-v1.json')
operative={tuple(x) for x in view['operative_pairs']}
primary=set();cross=set();parent_guards=[];clauses=0
for row in handoff['rows']:
    for field,target in [('existing_bindings',primary),('cross_line_guard_bindings',cross)]:
        for b in row[field]:
            pair=b['commitment_id'],b['facet_id']
            assert pair in operative,('unavailable-residual-or-cross-guard',row['scoped_record'],pair)
            target.add(pair)
    for guard in row['parent_question_guards']:
        assert guard['commitment_id'] in parents and guard['reason']
        assert guard['match_status'].startswith('existing-parent-question-guard')
        parent_guards.append(dict(scoped_record=row['scoped_record'],guard=guard))
    for clause in row['remaining_operands']:
        assert clause['remaining_operand'] and clause['next_action']
        for b in clause['existing_bindings']:
            assert (b['commitment_id'],b['facet_id']) in operative
        clauses+=1
assert len(primary)==81 and len(cross-primary)==3 and len(primary|cross)==84
assert len(parent_guards)==2
receipt=save('residual-guard-target-receipt-v1.json',dict(schema='Theory377IndependentResidualGuardTargetAudit-v1',status='PASS',
    handoff=pin(PREFIX+'root/residual-handoff-v1.json'),successor=pin('planning/after-theory377/scope-v1.json'),
    scoped_results=len(handoff['rows']),distinct_primary_residual_bindings=len(primary),
    additional_cross_line_guard_bindings=len(cross-primary),distinct_all_referenced_bindings=len(primary|cross),
    parent_question_guards=parent_guards,explicit_remaining_operand_clauses=clauses,
    all_binding_targets_currently_operative=True,new_pending_companions=0,root_adjudicated=False,automatic_promotions=0))
print(json.dumps(dict(status='PASS',receipt=receipt)))
