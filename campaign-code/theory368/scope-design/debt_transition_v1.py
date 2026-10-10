#!/usr/bin/env python3
"""Reference-only actual local-input/remaining-debt view; no math selection."""
from collections import Counter

from common_v1 import ROOT, OWN, digest, escape, now, pin, read, reference, manifest_reference, Resolver, write_new


def main():
    opening_path = 'planning/after-theory367/scope-v1.json'
    scope = read(opening_path)
    view_path = 'campaign-code/theory368/scope-design/assignment-view-v1.json'
    view = read(view_path)
    rows = []
    for qi,q in enumerate(scope['questions']):
        cid, qp = q['commitment_id'],'/questions/' + str(qi)
        inputs = q.get('accepted_actual_math_facets_from_theory367',[])
        rows.append(dict(parent=cid,original_question=q['question'],completion_test=q['completion_test'],
            full_original_parent=view['parents'][cid]['full_parent'],
            theory367_actual_local_input_refs=[reference(qp + '/accepted_actual_math_facets_from_theory367/' + str(i),f) for i,f in enumerate(inputs)],
            newest_root_remaining_operands=reference(qp + '/current_parent_remaining_operand_from_theory367',q['current_parent_remaining_operand_from_theory367']),
            newest_root_next_action=reference(qp + '/current_next_action_from_theory367',q['current_next_action_from_theory367']),
            original_broader_parent_pending=True,
            completed_local_debt_is_input_not_repeated_missing_producer=True,
            all804_receiver_incidence_debt_is_separately_mandatory=True,
            every_full_historical_variant_guard_source_action_and_watch_still_required=True))
    result = dict(schema='Theory368InheritedActualInputAndDebtTransition-v1',created_utc=now(),automatic_promotions=0,
        opening=pin(opening_path),complete_assignment=pin(view_path),parents=rows,
        counts=dict(parents=len(rows),parents_with_new367_local_inputs=sum(bool(r['theory367_actual_local_input_refs']) for r in rows),
            local_input_parent_attachments=sum(len(r['theory367_actual_local_input_refs']) for r in rows),
            unique_new367_pending_facets=view['counts']['new_theory367_facets'],full_parent_closures=0),
        authority='Exact reference extraction of existing root decisions only; no new mechanism chosen, no proof reexecuted, no result promoted.',
        no_local_example_closes_its_broader_parent=True,source_calls=0,native_checker_calls=0,constructor_calls=0,
        next_action_selection='Each owner consults its complete references and fresh frozen proposals. This inventory does not prioritize conclusions.')
    resolver = Resolver(view['scopes'])
    resolver.verify_references(result)
    result['unique_canonical_references_verified'] = len(resolver.checked_refs)
    rp = write_new(OWN / 'current-debt-input-transition-v1.json',result)
    print(dict(status='PASS',counts=result['counts'],output=rp))


if __name__ == '__main__':
    main()
