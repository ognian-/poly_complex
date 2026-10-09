#!/usr/bin/env python3
"""Freeze the complete after367 inventory, computed counts and owner view.

Historical records are canonical pointers into the immutable full successor.
No Source, corpus, native constructor, atlas, ledger or Git mutation occurs.
"""
from collections import Counter
from pathlib import Path
import importlib.util
import re
import sys

from common_v1 import (ROOT, OWN, canonical, digest, escape, now, pin, pointer,
                       read, reference, manifest_reference, Resolver, walk,
                       write_new, zero_invariant)

OPENING = 'planning/after-theory367/scope-v1.json'
BASELINE_COMMIT = '77ef030f07ee498aeaf6f03d5292e29c9c40a21c'
BUNDLES = {
    'cycles_targets_choices': [0, 1, 2, 12, 13, 46, 47, 48, 49, 53, 54, 55],
    'affine_periods_integral_weights': [40, 57, 62],
    'clock_law_states_metric': [3, 6, 7, 8, 9, 10, 18, 28, 34, 35, 38, 39, 41, 50, 51, 52, 61],
    'higher_work2_integral_fillers': [4, 5, 11, 31, 32, 37, 42, 44, 45],
    'initialized_native_history': [17, 19, 20, 21, 22, 23, 24, 26, 43, 56, 59, 60],
    'operation_laws_fibres': [30, 33, 36, 58],
    'categorical_group_prismatic': [14, 15, 16, 25, 27],
    'prospective_search_trajectory': [29],
}
OWNERS = {
    'geometry': ['affine_periods_integral_weights', 'cycles_targets_choices'],
    'clock': ['clock_law_states_metric'],
    'higher_history': ['higher_work2_integral_fillers', 'initialized_native_history',
                       'operation_laws_fibres'],
    'root': ['categorical_group_prismatic', 'prospective_search_trajectory'],
}


def full_inventory(scope):
    parents, facets, operative, candidates, actions = {}, {}, {}, {}, {}
    for qi, q in enumerate(scope['questions']):
        cid, qp = q['commitment_id'], '/questions/' + str(qi)
        if cid in parents:
            raise ValueError('Duplicate parent: ' + cid)
        ids = set()
        for address, row in walk(q, qp):
            if 'facet_id' not in row:
                continue
            fid, h = row['facet_id'], digest(row)
            f = facets.setdefault(fid, dict(facet_id=fid, variants={}, parents=set(), occurrences=[]))
            f['variants'].setdefault(h, reference(address, row))
            f['parents'].add(cid)
            f['occurrences'].append(dict(parent=cid, json_pointer=address, canonical_sha256=h))
            ids.add(fid)
        latest = {}
        for fi, row in enumerate(q.get('current_facet_receiver_interpretations', [])):
            if not row.get('current_remaining_operand'):
                raise ValueError('Missing current receiver operand: ' + cid)
            latest[row['facet_id']] = (fi, row)
        for fid, (fi, row) in latest.items():
            f = operative.setdefault(fid, dict(facet_id=fid, parents=[], interpretations=[], operand_refs=[]))
            ip = qp + '/current_facet_receiver_interpretations/' + str(fi)
            f['parents'].append(cid)
            f['interpretations'].append(dict(parent=cid, full_interpretation=reference(ip, row)))
            rr = reference(ip + '/current_remaining_operand', row['current_remaining_operand'])
            if rr['canonical_sha256'] not in {v['canonical_sha256'] for v in f['operand_refs']}:
                f['operand_refs'].append(rr)
        for fi, row in enumerate(q.get('pending_candidate_extensions', [])):
            fid, h = row['facet_id'], digest(row)
            c = candidates.setdefault(fid, dict(facet_id=fid, parents=[], variants={}))
            c['parents'].append(cid)
            c['variants'].setdefault(h, reference(qp + '/pending_candidate_extensions/' + str(fi), row))
        for ai, action in enumerate(q.get('accepted_current_search_actions_from_theory367', [])):
            aid = 'manual-source-action.' + cid + '.' + str(ai + 1)
            actions[aid] = dict(request_id=aid, kind='manual-source-action', parents=[cid],
                               full_action=reference(qp + '/accepted_current_search_actions_from_theory367/' + str(ai), action),
                               next_action=reference(qp + '/accepted_current_search_actions_from_theory367/' + str(ai) + '/next_action', action['next_action']),
                               later_visibility_not_first_origin=True, original_source_authority_preserved=True)
        parents[cid] = dict(commitment_id=cid, question=q['question'], completion_test=q['completion_test'],
            original_registered_next_action=q['original_registered_next_action'],
            full_parent=reference(qp, q),
            every_parent_field_reference={k: reference(qp + '/' + escape(k), v) for k, v in q.items()},
            current_operative_facet_ids=sorted(latest), all_facet_ids=sorted(ids),
            pending_candidate_ids=sorted({r['facet_id'] for r in q.get('pending_candidate_extensions', [])}),
            manual_source_action_ids=[aid for aid, a in actions.items() if cid in a['parents']],
            lines=q.get('lines', []), dependencies=q.get('dependencies', []),
            original_watch_lines=q.get('watch_lines', []),
            full_original_question_and_completion_test_unchanged=True,
            all_fields_proofs_guards_alternates_watches_preserved=True)
    for f in facets.values():
        f['parents'] = sorted(f['parents'])
        f['variants'] = [dict(canonical_sha256=h, full_record=r) for h, r in sorted(f['variants'].items())]
    for c in candidates.values():
        c['parents'] = sorted(set(c['parents']))
        c['variants'] = [dict(canonical_sha256=h, full_record=r) for h, r in sorted(c['variants'].items())]
    return parents, facets, operative, candidates, actions


def auxiliary(scope, candidates):
    """Preserve all39 literal tests/actions/routes, including exact text spans."""
    tests = {}
    cp = next(q for q in scope['questions'] if 'projector_successor_literal_tests' in q)
    qi = scope['questions'].index(cp)
    for i, t in enumerate(cp['projector_successor_literal_tests']):
        identity = t['id'].split('-', 1)[0]
        tests['cp-test.' + identity] = dict(kind='cp-test', identity=identity,
            literal=reference('/questions/' + str(qi) + '/projector_successor_literal_tests/' + str(i), t),
            operand=reference('/current_cp_remaining_operands/' + identity, scope['current_cp_remaining_operands'][identity]),
            parents=candidates['t361-cm-rational-projector-successor']['parents'])
    prym_parents = sorted({p for fid, c in candidates.items() if fid != 't361-cm-rational-projector-successor' for p in c['parents']})
    py = next(q for q in scope['questions'] if 'prym_conic_literal_tests_full_text' in q)
    qpi = scope['questions'].index(py)
    block = py['prym_conic_literal_tests_full_text']
    matches = list(re.finditer(r'(?m)^\* (P[1-9])\. ', block))
    if len(matches) != 9:
        raise ValueError('Complete P1-P9 literal block required')
    for i, m in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else block.find('\n\nRelevant parent questions', m.start())
        if end < 0:
            end = len(block)
        identity, segment = m.group(1), block[m.start():end].rstrip()
        tests['prym-test.' + identity] = dict(kind='prym-test', identity=identity,
            literal_text_carrier=reference('/questions/' + str(qpi) + '/prym_conic_literal_tests_full_text', block),
            literal_segment=dict(start=m.start(), end=m.start() + len(segment), canonical_sha256=digest(segment)),
            operand=reference('/current_prym_remaining_operands/' + identity, scope['current_prym_remaining_operands'][identity]), parents=prym_parents)
    for i, t in enumerate(cp['projector_successor_actions']):
        identity = 'action-' + str(i + 1)
        tests['cp-action.' + identity] = dict(kind='cp-action', identity=identity,
            literal=reference('/questions/' + str(qi) + '/projector_successor_actions/' + str(i), t),
            operand=reference('/current_projector_action_remaining_operands/' + str(i), scope['current_projector_action_remaining_operands'][i]),
            parents=candidates['t361-cm-rational-projector-successor']['parents'])
    for i, r in enumerate(scope['retained_pending_cross_line_routes_from_theory366']['routes']):
        p, identity = '/retained_pending_cross_line_routes_from_theory366/routes/' + str(i), r['id']
        tests['old-route.' + identity] = dict(kind='old-route', identity=identity,
            full_route=reference(p, r),
            historical_route=reference('/retained_pending_cross_line_routes_from_theory365/routes/' + str(i), scope['retained_pending_cross_line_routes_from_theory365']['routes'][i]),
            operand=reference(p + '/next_action', r['next_action']), parents=r['parents'], completed_local_input_is_input=True)
    route_names = ['Fermat-clock-quantile', 'square-angular-normal-state', 'history-family-ranking', 'directed-moment-poly-pinch']
    for i, r in enumerate(scope['new_cross_line_construction_routes_from_theory366']):
        p, identity = '/new_cross_line_construction_routes_from_theory366/' + str(i), route_names[i]
        tests['new-route.' + identity] = dict(kind='new-route', identity=identity,
            full_route=reference(p, r), operand=reference(p + '/first_test', r['first_test']), parents=r['parents'])
    for i, t in enumerate(scope['late_reviewed_ordinary_topology_lead_from_theory366']['complete_tests']):
        p = '/late_reviewed_ordinary_topology_lead_from_theory366/complete_tests/' + str(i)
        tests['topology-test.' + t['test_id']] = dict(kind='topology-test', identity=t['test_id'],
            literal=reference(p, t), operand=reference(p + '/test', t['test']), parents=scope['new_cross_line_construction_routes_from_theory366'][3]['parents'])
    for i, t in enumerate(scope['new_cross_line_construction_routes_from_theory366'][2]['complete_successor_tests']):
        p = '/new_cross_line_construction_routes_from_theory366/2/complete_successor_tests/' + str(i)
        tests['ranking-test.' + t['test_id']] = dict(kind='ranking-test', identity=t['test_id'],
            literal=reference(p, t), operand=reference(p + '/required', t['required']), parents=['search-prospective-cross-lineage'])
    return tests


def build():
    scope = read(OPENING)
    zero_invariant(scope)
    parents, facets, operative, candidates, actions = full_inventory(scope)
    if set(parents) != set(scope['carried_commitment_ids']) or set(parents) != set(scope['must_attempt_commitment_ids']):
        raise ValueError('Complete parent carry-forward mismatch')
    aux = auxiliary(scope, candidates)
    new = scope['new_discoveries_from_theory367']['facets']
    newrefs = {f['facet_id']: reference('/new_discoveries_from_theory367/facets/' + str(i), f) for i, f in enumerate(new)}
    if len(newrefs) != len(new):
        raise ValueError('Duplicate new367 facet')
    for facet in new:
        for cid in facet['parents']:
            q = scope['questions'][list(parents).index(cid)]
            if not any(row == facet for row in q['accepted_actual_math_facets_from_theory367']):
                raise ValueError('New facet complete variant omitted: ' + cid + '/' + facet['facet_id'])
            if facet['facet_id'] not in parents[cid]['current_operative_facet_ids']:
                raise ValueError('New facet current receiver omitted')
    names = list(parents)
    bundles = {name: dict(bundle_id=name, primary_parents=[names[i] for i in indices])
               for name, indices in BUNDLES.items()}
    owners = {}
    for owner, bundle_names in OWNERS.items():
        for b in bundle_names:
            for cid in bundles[b]['primary_parents']:
                if cid in owners:
                    raise ValueError('Duplicate primary owner')
                owners[cid] = owner
    if set(owners) != set(parents):
        raise ValueError('Unassigned original parent')
    for fid, f in operative.items():
        votes = Counter(owners[cid] for cid in f['parents'])
        f['coordination_lead_owner'] = min(votes, key=lambda o: (-votes[o], list(OWNERS).index(o)))
        f['all_receiver_owners'] = sorted(votes)
    counts = dict(parents=len(parents), historical_facet_ids=len(facets),
        full_canonical_variants=sum(len(f['variants']) for f in facets.values()),
        historical_facet_parent_attachments=sum(len(f['parents']) for f in facets.values()),
        full_facet_occurrences=sum(len(f['occurrences']) for f in facets.values()),
        operative_facet_ids=len(operative),
        operative_parent_facet_incidences=sum(len(f['parents']) for f in operative.values()),
        raw_current_interpretation_rows=sum(len(q['current_facet_receiver_interpretations']) for q in scope['questions']),
        candidate_packets=len(candidates), auxiliary_requests=len(aux),
        new_theory367_facets=len(new), new_theory367_attachments=sum(len(f['parents']) for f in new),
        inherited_manual_source_actions=len(actions), mathematical_owners=len(OWNERS))
    counts['complete_prospective_request_units'] = sum(counts[k] for k in ('parents', 'operative_facet_ids', 'candidate_packets', 'auxiliary_requests', 'inherited_manual_source_actions'))
    view = dict(schema='Theory368LosslessCompactScopeAssignment-v1', created_utc=now(),
        status='PASS', automatic_promotions=0, baseline_commit=BASELINE_COMMIT,
        authority='Advisory complete continuity and assignment only; no mathematical attempt or promotion.',
        scopes=dict(opening=pin(OPENING)), complete_scope_reference=reference('', scope), counts=counts,
        parents=parents, facet_records=facets, operative_facets=operative,
        pending_candidates=candidates, auxiliary_requests=aux, inherited_manual_source_actions=actions,
        theory367_discovery_records=newrefs, mathematical_bundles=bundles,
        primary_parent_owner=owners,
        all_nonparent_scope_fields={k: reference('/' + escape(k), v) for k, v in scope.items() if k != 'questions'},
        current_interpretation_selection='Last append-ordered current_facet_receiver_interpretations row per original parent/facet, matching the inherited continuity convention. All earlier rows, full variants and guards remain canonical historical inputs; this does not equate variants.',
        owner_rule='Primary owner coordinates a common proof; every attached receiver incidence independently retains its literal question, current operand, all historical variants, guards, evidence, watches and original broader completion test.',
        inherited_documentary_metadata_qualification='The after367 scope contains inherited older baseline/authorization prose. These fields remain frozen historical evidence. The active368 opening is the separately pinned clean77ef030 baseline and root-approved execution metadata; the old text does not narrow this scope.',
        no_constructor_selection=True, source_search_constructor_calls=0, mathematical_attempts=0,
        atlas_grammar_ledger_git_mutations=0, mirror_mutations=0)
    resolver = Resolver(view['scopes'])
    resolver.verify_references(view)
    view['unique_verified_canonical_references'] = len(resolver.checked_refs)
    return view


def owner_contexts(view, viewpin):
    result = {}
    for owner, bundle_names in OWNERS.items():
        ps = [cid for cid, o in view['primary_parent_owner'].items() if o == owner]
        touching = {fid: f for fid, f in view['operative_facets'].items() if set(f['parents']) & set(ps)}
        allhist = sorted({fid for cid in ps for fid in view['parents'][cid]['all_facet_ids']})
        local = lambda address, value: manifest_reference(viewpin, address, value)
        ctx = dict(schema='Theory368OwnerCompleteReferenceContext-v1', automatic_promotions=0,
            owner=owner, mathematical_bundles=bundle_names, primary_parents=ps,
            complete_assignment_view=viewpin, opening_scope=view['scopes']['opening'],
            authority='Scheduling/reference context; no mathematical authority.',
            parent_records={cid: local('/parents/' + escape(cid), view['parents'][cid]) for cid in ps},
            operative_facet_records={fid: dict(coordination_lead_owner=f['coordination_lead_owner'],
                all_receiver_owners=f['all_receiver_owners'], all_receiver_parents=f['parents'],
                full_current_interpretations=local('/operative_facets/' + escape(fid), f),
                all_full_historical_variants=local('/facet_records/' + escape(fid), view['facet_records'][fid]),
                owner_receiver_interpretations=[r for r in f['interpretations'] if r['parent'] in ps],
                full_operand_refs=f['operand_refs']) for fid, f in touching.items()},
            all_other_historical_facet_records={fid: local('/facet_records/' + escape(fid), view['facet_records'][fid]) for fid in allhist if fid not in touching},
            pending_candidate_records={fid: local('/pending_candidates/' + escape(fid), f) for fid, f in view['pending_candidates'].items() if set(f['parents']) & set(ps)},
            auxiliary_test_route_action_records={rid: local('/auxiliary_requests/' + escape(rid), r) for rid, r in view['auxiliary_requests'].items() if set(r['parents']) & set(ps)},
            inherited_manual_source_action_records={rid: local('/inherited_manual_source_actions/' + escape(rid), r) for rid, r in view['inherited_manual_source_actions'].items() if set(r['parents']) & set(ps)},
            primary_unique_operative_facet_ids=sorted(fid for fid, f in touching.items() if f['coordination_lead_owner'] == owner),
            complete_parent_scope_required=True,
            substantive_attempt_requirements=['Freeze question/proposal before source/constructor choice.',
                'Supply pertinent new receiver-local construction, exact source-mechanism investigation or prospective probe, with pinned evidence.',
                'A blocked pass names an exact missing input and registered producer commitment.',
                'Record preserved guards, actual atlas disposition, authority, residual and reopening conditions for each attached receiver.',
                'Completed local debt is input; do not repeat unchanged fixtures as a trust ritual.',
                'Changed watched producers/sources/guards require a later pertinent receiver pass.',
                'Broader parent closure requires root adjudication of the original registered question and completion test.'])
        ref = write_new(OWN / (owner + '-context-v1.json'), ctx)
        result[owner] = dict(context=ref, primary_parents=ps,
            counts=dict(parents=len(ps), operative_ids_touched=len(touching),
                coordination_lead_operative_ids=len(ctx['primary_unique_operative_facet_ids']),
                parent_facet_incidences=sum(len(view['parents'][cid]['current_operative_facet_ids']) for cid in ps),
                historical_ids_touched=len(allhist), candidates=len(ctx['pending_candidate_records']),
                auxiliary_records=len(ctx['auxiliary_test_route_action_records']),
                manual_source_actions=len(ctx['inherited_manual_source_action_records'])))
    return result


def main():
    view = build()
    viewpin = write_new(OWN / 'assignment-view-v1.json', view)
    owners = owner_contexts(view, viewpin)
    if sum(o['counts']['parents'] for o in owners.values()) != view['counts']['parents']:
        raise ValueError('Parent owner conservation failed')
    if sum(o['counts']['parent_facet_incidences'] for o in owners.values()) != view['counts']['operative_parent_facet_incidences']:
        raise ValueError('Receiver incidence owner conservation failed')
    if sum(o['counts']['coordination_lead_operative_ids'] for o in owners.values()) != view['counts']['operative_facet_ids']:
        raise ValueError('Facet coordination conservation failed')
    receipt = dict(schema='Theory368OpeningScopeConservation-v1', status='PASS',
        automatic_promotions=0, baseline_commit=BASELINE_COMMIT, assignment_view=viewpin,
        opening_scope=view['scopes']['opening'], counts=view['counts'], owners=owners,
        unique_verified_canonical_references=view['unique_verified_canonical_references'],
        all_original_questions_actions_guards_proofs_watches_retained=True,
        all_full_historical_variants_retained=True, new367_facets_complete_on_every_named_parent=True,
        earlier_current_interpretation_rows_preserved=True,
        substantive_research_attempts=0, source_search_constructor_calls=0,
        source_mirror_or_global_mutations=0, closure_claimed=False,
        scheduling_tie_rule='Most attached original parents; deterministic geometry,clock,higher_history,root tie order; scheduling only.')
    write_new(OWN / 'conservation-receipt-v1.json', receipt)
    print(dict(status='PASS', counts=view['counts'], owners={o:r['counts'] for o,r in owners.items()}))


if __name__ == '__main__':
    main()
