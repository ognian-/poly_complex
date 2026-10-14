# Adapted from exact campaign-code/theory409/root/open_scope_v1.py sha256 4118bb629d4725591e050ebca0e71456b2a6f189365ff9eb24a1752c017d7e13; root-reviewed batch fields and completed-input semantics.
"""Root-only complete opening with unchanged literal questions and contexts."""
from pathlib import Path
from hashlib import sha256
import copy
import json
import sys

R = Path(__file__).resolve().parents[3]
D = 'campaign-code/theory410/root/'
A = 'campaign-code/theory410/opening-continuity/'
sys.path.insert(0, str(R / 'campaign-code/theory410/publication-prep'))
from compact_questions_v1 import resolve_questions, current_contexts, context_inventory


def read(path):
    return json.loads((R / path).read_bytes())


def pin(path):
    raw = (R / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def freeze(path, value):
    raw = (json.dumps(value, sort_keys=True, ensure_ascii=False, indent=2) + '\n').encode()
    assert len(raw) < 100_000_000
    p = R / path
    p.parent.mkdir(parents=True, exist_ok=True)
    if p.exists():
        assert p.read_bytes() == raw, path
    else:
        p.write_bytes(raw)
    return pin(path)


def main():
    base = read('theory410-baseline.json')
    predecessor = read(D + 'predecessor-current-pointer-v1.json')
    inventory = read(A + 'inventory-v1.json')
    contract = read(D + 'prospective-research-contract-v1.json')
    blind = read(D + 'blind-adjudication-v1.json')
    assert blind['source_phase_may_begin'] and blind['root_adjudicated']
    assert inventory['baseline_commit'] == base['repository_commit']
    assert predecessor['pending_discussion_supplements'] == []
    oldref = inventory['complete_inputs']['successor_test_portfolio']
    assert pin(oldref['path']) == oldref
    original = read(oldref['path'])
    tests = [dict(t, source=dict(manifest=oldref, json_pointer='/tests/' + str(i),
                                full_record_preserved=True))
             for i, t in enumerate(original['tests'])]
    assert len(tests) == 89 and [t['ordinal'] for t in tests] == list(range(1, 90))
    portfolio = freeze(D + 'execution-test-portfolio-v1.json', dict(
        schema='Theory410OpeningExecutionTestPortfolio-v1', campaign=410,
        root_adjudicated=True, adjudicated_by='root', automatic_promotions=0,
        inherited_portfolio=oldref, tests=tests,
        original_tests_preserved_with_exact_source_pointer=True,
        complete_consumers=pin(A + 'inventory-v1.json'),
        mathematical_execution_credit=0, source_execution_credit=0))
    routing = freeze(D + 'routing-adjudication-v1.json', dict(
        schema='Theory410OpeningRoutingAdjudication-v1', status='PASS',
        root_adjudicated=True, adjudicated_by='root', automatic_promotions=0,
        inventory=pin(A + 'inventory-v1.json'), inventory_seal=pin(A + 'seal-v1.json'),
        roles=inventory['roles'], role_test_ordinals=inventory['role_test_ordinals'],
        counts=inventory['counts'], all_literal_consumers_mandatory=True,
        operative_budget=pin(D + 'prospective-research-contract-v1.json'),
        advisory_budget_is_not_an_additional_allocation=True))
    scope = copy.deepcopy(read(base['predecessor_scope']['path']))
    questions_before = resolve_questions(scope)
    contexts_before = context_inventory(scope)
    assert len(contexts_before['contexts']) == 5353
    assert contexts_before['discussion_context_addendum'] is None
    view = read(scope['operative_binding_view']['path'])
    assert len(view['operative_pairs']) == 2299 and len(view['completed_local_pairs']) == 131
    scope.update(
        scope_id='theory410-complete-execution-v1', campaign='Theory410',
        authorized_campaigns=[410, 411, 412, 413], requested_campaign_count=4, campaign_index=1,
        root_adjudicated=True, root_adopted=True, root_adoption_required=False,
        adjudicated_by='root', authority='root-frozen-complete-execution-scope',
        immediate_predecessor_scope=base['predecessor_scope'],
        current_execution_test_portfolio=portfolio, root_routing_adjudication=routing,
        campaign_goal=base['goal'], active_goal=base['goal'],
        actual_clean_baseline_commit=base['repository_commit'],
        current_search_configuration=base['current_search'], current_manual=base['current_manual'],
        execution_status='Open after complete root adoption and fresh frozen blind pass',
        question_resolver=pin('campaign-code/theory410/publication-prep/compact_questions_v1.py'),
        question_resolution='Use the pinned Theory410 resolver; all original question cores, addenda and context occurrence indices remain unchanged.',
        historical_consumed_discussion_supplements=scope.get('consumed_discussion_supplements', []),
        consumed_discussion_supplements=[], pending_discussion_supplements=[],
        paper_to_execution_allocation=contract['planned_effort'],
        campaign_success_criteria=contract['success_criteria'],
        campaign_hostile_controls=contract['hostile_controls'],
        campaign_nonclaims=contract['nonclaims'], primary_frontier=contract['mathematical_priorities'],
        mathematical_scope='Substantively advance all89 complete successor tests and their exact literal, discovery and source consumers; completed algebraicity and construction clauses are inputs.',
        prospective_research_contract=pin(D + 'prospective-research-contract-v1.json'),
        blind_halo=pin(D + 'blind-adjudication-v1.json'), campaign_goal_status='active',
        enclosing_goal_still_active=True, goal_complete=False, goal_scope_achieved=False,
        campaign_scope_achieved=False, successor_campaign=411, successor_opened=False,
        complete_theory410_opening_inventory=pin(A + 'inventory-v1.json'),
        current_input_authority_qualification='The current_execution_test_portfolio and root_routing_adjudication select all89 Theory410 tests. complete_current_inputs retains historical producer/consumer input pins; the current inventory pins all final409 inputs. Older snapshots remain historical; unchanged contexts require no synthetic discussion addendum.',
    )
    scope['historical_theory409_scope_header_counts'] = copy.deepcopy(scope.get('counts', {}))
    scope['counts'] = copy.deepcopy(inventory['counts'])
    scope['historical_predecessor_assignments'] = copy.deepcopy(scope['assignments'])
    scope['assignments'] = {role: dict(portfolio=portfolio, ordinal_list=ordinals,
                                     complete_role_view=inventory['roles'][role])
                            for role, ordinals in inventory['role_test_ordinals'].items()}
    assert resolve_questions(scope) == questions_before
    assert context_inventory(scope)['contexts'] == contexts_before['contexts']
    assert sum(len(current_contexts(q)) for q in questions_before) == 5353
    ledger_path = 'discovery-frontier/commitments-v1.jsonl'
    ledger = (R / ledger_path).read_bytes()
    assert len(ledger) == base['ledger_prefix']['bytes']
    assert sha256(ledger).hexdigest() == base['ledger_prefix']['sha256']
    count = len(ledger.splitlines())
    assert count == base['ledger_prefix']['events'] == 3599
    event = dict(schema='ResearchCommitmentEvent-v1', sequence=count + 1, event='change',
                 scope_id=scope['scope_id'],
                 reason='Open authorized Theory410 with all89 complete successor tests and unchanged literal commitments; consume completed primitive NS174 equations, full integral Hodge40 cycle constructor, open curve-to-Work2 H1 map and deck homotopy; investigate actual cochain/cup/deRham, family/common-place/Chow comparisons, two individual irreducible conic ideals, same-W global obstruction, octic24 and all remaining original facets. Opening registration earns no execution credit.',
                 evidence=[portfolio, routing, pin(D + 'prospective-research-contract-v1.json')],
                 changes=dict(lines=['compiler', 'hodge', 'poly', 'object-per-dimension', 'work2', 'fold', 'eml', 'rdic', 'gamma', 'fox-h', 'categorical-kahler', 'discrete-lie', 'condensed-perfectoid', 'search'],
                              inputs=['theory409-completed-producers', 'geometric-comparisons-family-Chow-and-same-object-obstructions', 'runtime87-completed409-public-and-new-contract-obligations'],
                              commitment_ids=scope['carried_commitment_ids']),
                 automatic_promotions=0)
    suffix = (json.dumps(event, sort_keys=True, separators=(',', ':')) + '\n').encode()
    new = ledger + suffix
    assert len(new) < 100_000_000
    scope['opening_event_count'] = count + 1
    scope['opening_prefix'] = dict(bytes=len(new), sha256=sha256(new).hexdigest())
    scope['opening_evidence'] = [pin('theory410-baseline.json'), routing, portfolio, pin(D + 'blind-adjudication-v1.json')]
    scope_ref = freeze(D + 'execution-scope-v1.json', scope)
    qualification = freeze(D + 'opening-qualification-v1.json', dict(
        schema='Theory410OpeningQualification-v1', status='PASS', root_adjudicated=True,
        adjudicated_by='root', execution_scope=scope_ref, inventory=pin(A + 'inventory-v1.json'),
        counts=inventory['counts'], discussion_status_clarification=contract['accepted_discussion_clarification'],
        current_test_authority=portfolio, no_new_discussion_contexts=True,
        all_original_question_cores_and_occurrence_indices_preserved=True, automatic_promotions=0))
    validation = freeze(D + 'opening-validation-v1.json', dict(
        schema='Theory410OpeningValidation-v1', status='PASS', root_adjudicated=True,
        adjudicated_by='root', baseline=pin('theory410-baseline.json'), execution_scope=scope_ref,
        qualification=qualification, counts=inventory['counts'],
        all89_inherited_test_fields_preserved=True, all5353_contexts_preserved=True,
        new_bindings=0, opening_ledger_events=count + 1, automatic_promotions=0))
    assert (R / ledger_path).read_bytes() == ledger
    with (R / ledger_path).open('ab') as f:
        f.write(suffix)
    pointer = read('research-frontier-current.json')
    pointer.update(active_campaign='Theory410', active_campaign_status='open',
                   active_baseline=pin('theory410-baseline.json'), active_execution_scope=scope_ref,
                   current_opening_portfolio=portfolio, active_goal=base['goal'], campaign_goal=base['goal'],
                   current_goal=base['goal'], goal_status_snapshot='active', goal_tool_is_authoritative=True,
                   authorized_campaigns=[410, 411, 412, 413], requested_campaign_count=4, campaign_scope_achieved=False,
                   goal_scope_achieved=False, goal_complete=False, enclosing_goal_still_active=True,
                   next_campaign_opened=True, last_published_campaign=409,
                   status='Theory410 open with complete89-test successor; published atlas remains Theory409 until reviewed Theory410 publication.',
                   theory410_current_execution_scope=scope_ref, theory410_opening_qualification=qualification,
                   pending_discussion_opening_rule='No pending supplement at Theory410 opening; preserve the accepted status clarification and mandatory existing87 observations through the root scope.')
    (R / 'research-frontier-current.json').write_text(json.dumps(pointer, sort_keys=True, indent=2) + '\n')
    print(json.dumps(dict(status='OPENED', scope=scope_ref, validation=validation,
                         tests=89, pending_bindings=2299, contexts=5353, automatic_promotions=0)))


if __name__ == '__main__':
    main()
