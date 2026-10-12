"""Freeze a complete advisory Theory386 handoff; never open/execute Theory386."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import argparse
import json
import sys

R = Path(__file__).resolve().parents[3]
O = Path(__file__).resolve().parent
D = 'campaign-code/theory385/'
sys.path.insert(0, str(R/'campaign-code/theory381-385/continuation-prep'))
from read_inventory_v1 import Adapter, LANES
from specs_v1 import SPECS
from source_passes_v1 import PASSES, OTHER_PARENT_PASSES

def read(p):
    return json.loads((R/p).read_bytes())

def pin(p):
    p = str(p)
    b = (R/p).read_bytes()
    return dict(path=p, bytes=len(b), sha256=sha256(b).hexdigest())

def ref(p, pointer):
    return dict(manifest=p, json_pointer=pointer, full_record_preserved=True)

def dump(name, value):
    b = (json.dumps(value, sort_keys=True, ensure_ascii=False,
                    separators=(',', ':'), allow_nan=False)+'\n').encode()
    assert len(b) < 100_000_000, (name, len(b))
    (O/name).write_bytes(b)
    return pin((O/name).relative_to(R))

def main(final=False, root_inputs=None):
    a = Adapter(R/(D+'continuity-prep/adapter-input-v1.json'))
    desc = read(D+'continuity-prep/adapter-input-v1.json')
    invpin = a.bundle['inventory']
    assert set(PASSES) == set(range(46))
    assert len(SPECS) == 50
    assert {i for s in SPECS for i in s['predecessor_test_indices']} == set(range(38))
    assert {i for s in SPECS for i in s['record_indices']} == set(range(37))
    assert {i for s in SPECS for i in s['source_action_ordinals']} == set(range(46))
    assert len({s['id'] for s in SPECS}) == len(SPECS)

    role_paths = dict(selected_records=D+'root/selected-records-input-v1.json',
        complete_coverage=D+'root/complete-receiver-coverage-v1.json',
        residual_decisions=D+'root/root-residual-decisions-v1.json',
        residual_handoff=D+'root/residual-handoff-v1.json',
        reviewed_mathematics=D+'root/reviewed-mathematics-freeze-v1.json',
        local_debt_lifecycle=D+'root/local-debt-lifecycle-v1.json',
        record_assembly=D+'root/record-assembly-input-v2.json',
        source_association_correction=D+'root/source-association-correction-v1.json',
        root_mathematical_adjudication=D+'root/mathematical-adjudication-v1.md')
    if root_inputs:
        descriptor = read(root_inputs)
        provided = descriptor.get('inputs', descriptor.get('input_roles', {}))
        for role,p in provided.items():
            if role in role_paths and isinstance(p,dict) and 'path' in p:
                assert pin(p['path']) == {k:p[k] for k in ('path','bytes','sha256')}
                role_paths[role] = p['path']
    missing = [p for p in role_paths.values() if not (R/p).exists()]
    if final:
        assert not missing, ('Final root pins missing', missing)
    selected_path = role_paths['selected_records'] if (R/role_paths['selected_records']).exists() else D+'root/selected-records-draft-v1.json'
    selected_pin = pin(selected_path)
    records = read(selected_path)['records']
    assert len(records) == 37
    assert records[0]['id'] == 't385-geometry-cm11-A2-33-integral'
    assert records[36]['id'] == 't385-CM11-higher-cycle-projector-and-specialization-jump'
    if final:
        assert read(selected_path).get('root_adjudicated') is True
    coverage_pin = pin(role_paths['complete_coverage']) if (R/role_paths['complete_coverage']).exists() else None
    current_coverage = read(coverage_pin['path']) if coverage_pin else None
    current_indices = {} if current_coverage is None else {(r['commitment_id'],r['facet_id']):i for i,r in enumerate(current_coverage['rows'])}

    evidence_paths = [D+p for p in (
        'root/mathematical-scope-v1.md',
        'geometry/primary-proofs-v1.md', 'geometry/candidate-records-v2.json',
        'integral-history/primary-proofs-v1.md', 'analytic/primary-proofs-v1.md',
        'review-geometry/review.md', 'review-geometry/review-v1.json',
        'review-geometry/root-coverage-overrides-v1.json',
        'review-geometry/independent-exact-v1.json',
        'review-geometry/independent-bilinear-laurent-v1.json',
        'review-geometry/seal-v1.json',
        'review-integral/reconstruction-v1.md', 'review-integral/review-v1.json',
        'review-integral/source-action-supplements-v1.json',
        'review-integral/review-seal-v1.json',
        'review-analytic/fullreview-v1.md', 'review-analytic/review-v1.json',
        'review-analytic/direct-source-supplements-v1.json',
        'review-analytic/weighted-branch-v1.json',
        'review-analytic/source-action-review-v1.json',
        'review-analytic/special-facet-qualifications-v1.json',
        'review-analytic/binding-source-qualifications-v1.json',
        'review-analytic/seal-v1.json',
        'root/prismatic/full-gq3-descent-proof-v1.md',
        'root/prismatic/solid-roos-proof-v1.md',
        'root/prismatic/cm11-higher-cycle-proof-v1.md',
        'root/prismatic/cm-divisor-descent-addendum-v1.md',
        'root/prismatic/proof-clarifications-v1.md',
        'review-prismatic/fullmathreview.md', 'review-prismatic/review-v1.json',
        'review-prismatic/seal-v1.json')]
    evidence_pins = [pin(p) for p in evidence_paths]
    baseline_pin = pin('theory385-baseline.json')
    baseline = read(baseline_pin['path'])
    execution_scope_pin = pin(D+'execution-scope-v1.json')
    evidence_pins += [baseline_pin,execution_scope_pin]
    qualifier_pin = pin(D+'review-analytic/binding-source-qualifications-v1.json')
    qualifiers = read(qualifier_pin['path'])['qualifications']
    qualifier_map = {(q['commitment_id'],q['facet_id']):(i,q) for i,q in enumerate(qualifiers)}
    assert len(qualifier_map) == 165
    assert Counter(q['retained_source_action_ordinal'] for q in qualifiers) == {6:97,39:68}
    review_overrides_pin = pin(D+'review-geometry/root-coverage-overrides-v1.json')
    review_overrides = read(review_overrides_pin['path'])['rows']
    special_pin = pin(D+'review-analytic/special-facet-qualifications-v1.json')
    operative = {pair for pair,r in a.entries.items() if r['operative_assignment_required']}
    parent_owner = {cid:lane for lane in LANES for cid in a.assignment(lane)['primary_parent_ids']}
    binding_owner = {i:lane for lane in LANES for i in a.assignment(lane)['owned_incidence_indices']}
    action_owner = {i:lane for lane in LANES for i in a.assignment(lane)['owned_source_action_indices']}

    tests = []
    for rawspec in SPECS:
        s = dict(rawspec)
        indices = s.pop('record_indices')
        predecessors = s.pop('predecessor_test_indices')
        pairs = {(b['commitment_id'],b['facet_id']) for i in predecessors for b in a.portfolio['tests'][i]['existing_bindings']}
        # Literal source6/39 qualifications are additive and separately scheduled.
        for pair,(_,q) in qualifier_map.items():
            if q['retained_source_action_ordinal'] in s['source_action_ordinals']:
                pairs.add(pair)
        # Newly repaired facets must receive a direct pass wherever they occur.
        facet_routes = {
            'original-outward-rounded-gamma-normalization-dag':['370-frontier-certified-Gamma-normalization-DAG'],
            'positive-characteristic-recursion-and-milnor-dr-bridge':[
                't371-frontier-positive-characteristic-cubic-coefficient-recursion',
                't374-GF4-Milnor-DR-coefficient-separator-remaining-operand'],
            'ruled-third-jet-bundle-and-original-law-map':[
                row['facet_id'] for row in review_overrides if 'jet' in row['facet_id'] or 'Hamiltonian' in row['facet_id']],
            'stein-pilot-useful-partials-and-prospective-composition':['t361-source-stein-flat-test']}
        watched = facet_routes.get(s['id'], [])
        pairs |= {pair for pair in operative if pair[1] in watched}
        assert pairs <= operative
        parents = {c for c,f in pairs}
        parents |= {c for i in indices for c in records[i].get('parents', [])}
        parents |= {a.actions[i]['commitment_id'] for i in s['source_action_ordinals']}
        assert parents <= set(a.parents)
        bindings = []
        for pair in sorted(pairs):
            cid,fid = pair
            entry = a.entries[pair]
            b = dict(commitment_id=cid, facet_id=fid,
                original_question_ref=a.parents[cid]['question_record'],
                inherited_binding_ref=entry['inherited_operative_record'],
                current_theory384_receiver_ref=ref(a.documents['latest_complete_coverage'], '/rows/'+str(a.coverage_indices[pair])),
                all_historical_context_indices=entry['context_indices'])
            if coverage_pin:
                b['current_theory385_receiver_ref'] = ref(coverage_pin,'/rows/'+str(current_indices[pair]))
            if pair in qualifier_map:
                b['additive_source_qualifications'] = [ref(qualifier_pin,'/qualifications/'+str(qualifier_map[pair][0]))]
            if fid == 't361-source-stein-flat-test':
                b['special_facet_qualification'] = special_pin
            bindings.append(b)
        tests.append(dict(**s, consumes_record_ids=[records[i]['id'] for i in indices],
            original_selected_clause_refs=[ref(selected_pin,'/records/'+str(i)) for i in indices],
            predecessor_test_ids=[a.portfolio['tests'][i]['id'] for i in predecessors],
            carries_inherited_test_ids=[a.portfolio['tests'][i]['id'] for i in predecessors],
            predecessor_tests=[ref(a.documents['latest_successor_test_portfolio'],'/tests/'+str(i)) for i in predecessors],
            declared_parent_question_refs=[a.parents[c]['question_record'] for c in sorted(parents)],
            contextual_parent_ids=sorted(parents), existing_bindings=bindings,
            direct_additive_facet_watches=watched, hostile_controls=s['cheapest_falsifier'],
            watched_producer=s['missing_producer_and_reopening_trigger'],
            completed_clauses_are_inputs=True, broader_parents_remain_open=True,
            source_adjuncts_preserve_their_own_parent_proof_and_residual=True,
            consumed_record_does_not_identify_different_receivers=True,
            review_qualifications_override_unqualified_primary_or_draft_wording=True,
            status='advisory-next-attempt-not-executed', automatic_promotions=0))
    assert {r for t in tests for r in t['consumes_record_ids']} == {r['id'] for r in records}
    assert {p for t in tests for p in t['predecessor_test_ids']} == {t['id'] for t in a.portfolio['tests']}

    actions = []
    action_parents = {x['commitment_id'] for x in a.actions}
    assert action_parents | set(OTHER_PARENT_PASSES) == set(a.parents)
    assert not action_parents & set(OTHER_PARENT_PASSES)
    for i,x in enumerate(a.actions):
        old_action = x['literal_action']['full_root_retained_source_action']['action']
        guard, next_action, missing_operand = PASSES[i]
        source_tests = [t['id'] for t in tests if i in t['source_action_ordinals']]
        assert source_tests
        actions.append(dict(inventory_ordinal=i, commitment_id=x['commitment_id'],
            primary_lane=action_owner[i], original_action_ref=x['full_action_ref'],
            literal_source_action_preserved=ref(a.inventory['literal_source_actions'],'/source_actions/'+str(i)),
            current_source_specific_guard=guard, concrete_changed_source_pass=next_action,
            precise_missing_producer=dict(registered_commitment_id=x['commitment_id'],
                exact_required_input=missing_operand, producer_status='pending-to-construct-or-test-in-successor'),
            original_literal_falsifier=old_action.get('falsifier',old_action.get('falsifier_next_actual_test')),
            original_literal_next_action=old_action.get('next_action',old_action.get('action')),
            proposed_test_context=source_tests,
            success_requires_direct_literal_source_application=True,
            adjacent_family_or_parent_context_is_not_execution=True,
            a_failed_attempt_must_pursue_this_producer_or_another_implementation_while_retaining_debt=True,
            source_hypotheses_and_exact_literal_action_remain_mandatory=True,
            status='pending-prospective-literal-source-pass', automatic_promotions=0))

    parent_assignments = []
    for cid,p in a.parents.items():
        ai = [i for i,x in enumerate(a.actions) if x['commitment_id']==cid]
        new_pass = '\n'.join(PASSES[i][1] for i in ai) if ai else OTHER_PARENT_PASSES[cid]
        parent_assignments.append(dict(commitment_id=cid, primary_lane=parent_owner[cid],
            original_question_ref=p['question_record'], concrete_changed_input_pass=new_pass,
            complete_operative_incidence_indices=[i for i,e in enumerate(a.inventory['incidences']) if e['commitment_id']==cid and e['operative_assignment_required']],
            all_source_action_ordinals=ai,
            proposed_test_context=[t['id'] for t in tests if cid in t['contextual_parent_ids']],
            context_is_not_a_binding_application=True,
            every_operative_binding_requires_substantive_receiver_pass=True,
            no_contextual_test_drops_the_literal_question=True,
            parent_completion_requires_original_question_not_only_local_pass=True))
    parent_index = {x['commitment_id']:i for i,x in enumerate(parent_assignments)}
    direct = {pair:[] for pair in operative}
    for t in tests:
        for b in t['existing_bindings']:
            direct[b['commitment_id'],b['facet_id']].append(t['id'])
    binding_assignments = []
    for i,e in enumerate(a.inventory['incidences']):
        if not e['operative_assignment_required']:
            continue
        pair = a.pair(e)
        cid,fid = pair
        row = dict(commitment_id=cid, facet_id=fid, primary_lane=binding_owner[i],
            operative_incidence_index=i, full_literal_binding_ref=ref(invpin,'/incidences/'+str(i)),
            exact_parent_question_ref=a.parents[cid]['question_record'],
            all_historical_context_indices=e['context_indices'],
            current_residual_ref=ref(coverage_pin,'/rows/'+str(current_indices[pair])+'/current_residual') if coverage_pin else ref(a.documents['latest_complete_coverage'],'/rows/'+str(a.coverage_indices[pair])+'/current_residual'),
            current_residual_campaign=385 if coverage_pin else 384,
            direct_new_test_context=direct[pair],
            parent_construction_pass_pointer='/parent_assignments/'+str(parent_index[cid]),
            required_receiver_pass=dict(literal_operand_ref=ref(invpin,'/incidences/'+str(i)),
                new_input_choice_context=direct[pair],
                instruction='Resolve every literal original operand and latest residual; test a changed producer against its exact guards. If blocked, identify the registered producer commitment and exact missing input in this row. Parent context alone is not a pass; completed local clauses are inputs. No execution is claimed by this assignment.'),
            every_literal_completion_test_and_residual_must_receive_a_substantive_pass=True,
            parent_or_family_context_does_not_count_as_binding_execution=True,
            postchange_revisit_required_when_any_watched_producer_or_guard_changes=True)
        if pair in qualifier_map:
            qi,q = qualifier_map[pair]
            row['additive_source_qualifications'] = [ref(qualifier_pin,'/qualifications/'+str(qi))]
            row['mandatory_additive_source_obligation'] = q['mandatory_qualification']
            row['original_family_and_literal_residual_preserved'] = True
        override_indices = [j for j,q in enumerate(review_overrides) if q['facet_id']==fid]
        if override_indices:
            row['additive_geometry_review_qualifications'] = [ref(review_overrides_pin,'/rows/'+str(j)) for j in override_indices]
        if fid == 't361-source-stein-flat-test':
            row['special_facet_qualification'] = special_pin
        binding_assignments.append(row)
    assert len(binding_assignments)==2298
    facet_ids = sorted({b['facet_id'] for b in binding_assignments})
    assert len(facet_ids)==557
    facet_assignments = [dict(facet_id=fid,
        binding_assignment_indices=[i for i,b in enumerate(binding_assignments) if b['facet_id']==fid],
        every_binding_requires_individual_literal_application=True,
        shared_mathematical_family_counts_once=True) for fid in facet_ids]
    done = [dict(operative_incidence_index=i, commitment_id=e['commitment_id'], facet_id=e['facet_id'],
        input_ref=ref(invpin,'/incidences/'+str(i)), consume_as_input=True,
        replay_only_on_changed_dependency_schema_failure_or_new_proof_need=True)
        for i,e in enumerate(a.inventory['incidences']) if e['completed_local_input_only']]
    assert len(done)==86 and len(parent_assignments)==63 and len(a.contexts)==5307
    assert sum(len(p['complete_operative_incidence_indices']) for p in parent_assignments)==2298
    assert all(p['concrete_changed_input_pass'] for p in parent_assignments)

    suffix = 'v1' if final else 'draft-v1'
    assignment = dict(schema='Theory385SuccessorWholeViewAssignment-v1',
        authority='Advisory addressing and prospective construction assignments only; no successor work is executed.',
        complete_assignment_bundle=desc['bundle'], inventory=invpin,
        complete_current_receiver_coverage=coverage_pin, reference_documents=a.documents,
        parent_assignments=parent_assignments, operative_binding_assignments=binding_assignments,
        facet_assignments=facet_assignments, source_action_assignments=actions,
        completed_whole_inputs=dict(count=86, inherited_lifecycle=a.documents['local_debt_lifecycle'],
            current_lifecycle=pin(role_paths['local_debt_lifecycle']) if (R/role_paths['local_debt_lifecycle']).exists() else None,
            assignments=done, replay_required=False),
        all5307_historical_contexts=a.inventory['context_occurrences'],
        additive_analytic_source_qualifications=qualifier_pin,
        additive_geometry_review_qualifications=review_overrides_pin,
        special_stein_facet_qualification=special_pin,
        additive_qualification_rule='Preserve all165 analytic qualifications, every family residual and all new exact geometry crossbindings; reviewed guard corrections supersede false predecessor wording without rewriting history.',
        assignment_rule='All63 parents,557 facets,2298 operative bindings,46 literal actions and5307 contexts remain mandatory. The50 tests sequence changed-input work, not a smaller scope. All86 completed whole inputs and37 new clauses are inputs. Every operative binding needs its own literal receiver pass and every changed producer triggers affected later passes. No generated row is an experiment.',
        automatic_promotions=0, root_adjudicated=False)
    assignment_pin = dump('whole-view-assignment-'+suffix+'.json',assignment)
    inputs = [pin(p) for p in role_paths.values() if (R/p).exists()]+evidence_pins
    if selected_pin not in inputs:
        inputs.append(selected_pin)
    if root_inputs:
        inputs.append(pin(root_inputs))
    out = dict(schema='Theory385AdvisorySuccessorTests-v1', proposed_campaign='Theory386',
        authority='Complete advisory handoff after the fifth campaign. Root adoption is sequencing, not execution or automatic admission. Theory386 is not opened.',
        inputs=inputs, pending_root_inputs=missing, pending_review_inputs=[],
        handoff_baseline=dict(theory385_opening_baseline=baseline_pin,
            repository_commit=baseline['repository_commit'],
            written_atlas_at_opening=baseline['written_atlas'],
            written_grammar_at_opening=baseline['written_grammar'],
            exact_executed_theory385_scope=execution_scope_pin,
            current_mathematical_inputs='The explicitly pinned current root roles and review supplements below.',
            future_opening_requirement='Theory386 must pin the actual committed Theory385 closure, current atlas/grammar/search and source digests afresh; this handoff does not assert or create its baseline.'),
        complete_shared_scope=a.documents['opening_scope'], complete_assignment_bundle=desc['bundle'],
        reference_documents=a.documents, whole_view_assignments=assignment_pin,
        opening_inventory_counts=a.counts(), counts=dict(a.counts(),new_completed_scoped_clauses=37,
            new_root_successor_tests=len(tests),newest_root_successor_tests=len(tests),successor_execution_claimed=False),
        current_handoff_counts=dict(new_completed_scoped_clauses=37, successor_tests=len(tests)),
        complete_frontier_required=dict(parents=63,facets=557,bindings=2298,literal_source_actions=46,
            historical_contexts=5307,completed_whole_inputs=86,new_scoped_clause_inputs=37),
        tests=tests, new_parent_ids=[],new_facet_ids=[],whole_binding_closures=0,
        additive_analytic_source_qualifications=qualifier_pin,
        source_qualification_counts=dict(weak_star=97,entropy_energy=68,total=165),
        additive_geometry_review_qualifications=review_overrides_pin,
        special_stein_facet_qualification=special_pin,
        sequencing_is_not_scope_reduction=True,all_other_literal_obligations_remain_mandatory=True,
        no_unbounded_absence_claim_from_failed_bounded_test=True,
        independently_scoped_source_adjunct_rule='The corrected geometry local source adjuncts2,3,6,9 retain their own parent, proof and residual. Association with a selected record supplies no cross-receiver proof inference; all46 global literal ordinals remain those of the conserved inventory.',
        root_input_roles={k:pin(p) for k,p in role_paths.items() if (R/p).exists()},
        recurring_lane_requirements=dict(
            blind='Fresh source-free four-standing-client sentinel before expected conclusions or literature suggestions; freeze compact no-change or typed deep-attack triggers.',
            corpus='Fresh exact-source and atlas-adapter readers with an orthogonal-surprise/historical-reopening role after blind freeze. Mirror is read-only. Every46 literal action receives its own changed application or precise missing producer, not a nominal family template.',
            search='Freeze question to proposal to probe to feedback before constructor choice; preserve native, checked-instance and written boundaries and test changed manual/configuration recipes.',
            trajectory='Export canonical mathematical families and new guard rejections; group companion receipts. Report temporal/whole-lineage holdouts, leakage, effective sample size, hostile abstention, useful partials and equal-checker-budget symbolic comparisons. No RL/return training without explicit readiness gate.',
            review='Fresh skeptical receiver-local reconstruction, source and public-runtime guards; root alone admits. Complete continuity/closure checker must pass; selective Lean only where reusable and honest.'),
        protected_effort=dict(minimum_fraction='1/4',actual_implementation_required=True,
            proposed_substantive_effort_units=64,proposed_paper_implementation_units=22,
            proposed_fraction='11/32',unit='Estimated predeclared substantive work units; concurrent agent effort counted separately.',
            allocation=[dict(lane='integral-history',substantive=12,implementation=5),
                dict(lane='geometry',substantive=15,implementation=6),
                dict(lane='analytic',substantive=12,implementation=5),
                dict(lane='root-prismatic-and-adjudication',substantive=8,implementation=3),
                dict(lane='fresh-independent-reviews',substantive=11,implementation=3),
                dict(lane='trajectory-runtime-halo-synthesis',substantive=6,implementation=0)],
            candidate_portfolio=[t['id'] for t in tests if t['protected_implementation_candidate']],
            accounting='Only actual changed source-to-receiver constructor/checker implementation attempts count. Reading, plans, contracts, indexing and unchanged replay have zero protected credit. A blocker requires pursuing its missing producer or another mechanism while retaining the original commitment. Reconcile actual effort and increase implementation if new substantive work lowers the fraction.',
            native_composition_credit='Count only admitted actual typed composition; standalone checked services and written theorems remain separate.',
            current_handoff_implementation_credit=0),
        priority_order=[
            'This handoff does not open a sixth campaign. A future authorized Theory386 opening must pin its actual baseline and fresh blind packet.',
            'Consume37 reviewed clauses and86 completed inputs. Begin efficient full weight11 image; signed bilinear descent; actual nonsplit K3 object; CM11 special divisors and solid Witt layers; original stochastic/metric maps.',
            'Execute all50 proposals and all63 parent passes across2298 literal bindings and46 exact source actions; preserve all165 analytic qualifications and every geometry repair. CM15 remains explicit without a new selected record.',
            'Advance original-clock domain, diffuse entropy, aligned Clifford return, coupled ancilla, noninteger positive Thorin and true dynamic history map; each changed producer requires a later affected-binding pass.',
            'Review independently, evaluate trajectory and source implementation effort, freeze exact typed deltas and complete the full residual successor. No completed local example closes its broader original parent.'
        ], automatic_promotions=0, successor_opened=False, successor_execution_claimed=False,
        root_adjudicated=False)
    portfolio_pin = dump('next-tests-'+suffix+'.json',out)
    qualifications = dict(schema='Theory385SuccessorRootAdoptionQualifications-v1',
        authority='Advisory guard corrections already integrated in tests; root current mathematics controls admission.',
        base_portfolio=portfolio_pin, required_test_overrides={}, top_level_overrides={},
        original_test_ids_preserved=True,new_tests_added=0,new_bindings_added=0,
        mandatory_current_guards=[
            'Swapped separating polarizations are in the SAME chamber; actual equivariant gluing remains pending.',
            'Use correctly graded2-form Stokes for a3-chain, or1-form Stokes on a2-face; planar3-current is zero.',
            'The signed transpose cyclic Z/n calculation is not full building coinvariant homology; valued lattice requires cocharacter/frame/reference lattice.',
            'The declared mapping-torus matrix/relators use point shear(z*y,y).',
            'Ainf to W(Cflat) is injective, not faithfully flat; the finite-free uniqueness argument needs only injectivity.',
            'Clifford monomials prove full matrix algebra by trace orthogonality; full geometric cap-kernel equality still requires the source exterior-Lefschetz and cap hypotheses.',
            'The source object may require residue-field/coefficient enlargement; no bounding cochain over the original Novikov field or marked specialization is supplied.',
            'All97 original-clock and68 diffuse entropy obligations remain additive; t361-source-stein-flat-test retains damped-domain finite/infinite distinction everywhere.',
            'Full532 dependency plus wrapper/configuration preflight is mandatory for any admitted Stein pilot; global native inventory cannot change by local invocation.',
            'The geometry public-service timeout is at most300seconds; a310second contract is not runnable.'
        ],
        review_refs=[pin(D+'review-geometry/seal-v1.json'),pin(D+'review-integral/review-seal-v1.json'),pin(D+'review-analytic/seal-v1.json')],
        no_advisory_selection_promotes_a_candidate=True,automatic_promotions=0)
    qual_pin = dump('root-adoption-qualifications-'+suffix+'.json', qualifications)
    checks = dict(schema='Theory385SuccessorValidation-v1',
        status='PASS' if final else 'DRAFT-PASS-PENDING-ROOT-PINS',
        tests=len(tests),all38_inherited_tests_have_successors=True,
        all37_current_clauses_consumed=True,full_parent_assignments=63,
        full_operative_binding_assignments=2298,unique_facets=557,literal_source_actions=46,
        source_specific_changed_passes=46,historical_contexts=5307,completed_whole_inputs=86,
        additive_analytic_qualifications=165,geometry_override_facets=len(review_overrides),
        cm15_explicit_without_selected_clause=True,
        exact_existing_binding_refs=sum(len(t['existing_bindings']) for t in tests),
        full_frontier_carried_by_pin=True,protected_fraction='22/64=11/32 >=1/4',
        no_scope_file_copied=True,pending_root_inputs=missing,pending_review_inputs=[],
        mathematical_execution_claimed=False,root_adjudicated=False,automatic_promotions=0,
        portfolio=portfolio_pin,assignment=assignment_pin,qualifications=qual_pin)
    dump('validation-'+suffix+'.json',checks)
    paragraphs = [
        '# Theory386 complete successor design — advisory, not opened',
        'The fifth requested campaign ends at Theory385. This document sequences a future Theory386 only; no sixth campaign, mathematical experiment, source import or atlas promotion is executed here.',
        'The handoff consumes all 37 current root clauses and all 38 inherited tests. It retains 63 parents, 557 operative facets, 2,298 operative bindings, 46 literal source actions, 5,307 historical context occurrences and 86 completed whole inputs. The 50 tests below are construction routes inside that entire scope. Every literal binding still needs its own receiver pass. All 165 analytic qualifications remain additive (97 original-clock and 68 diffuse-entropy), together with the geometry crossbinding repairs and the Stein flat-test qualification.',
        'Completed work now supplies inputs: full weight-ten boundaries; ordinary bilinear X3 correction; CM11 integral blocks; actual curve markings; the Clifford target; rational Gamma source; a refining CP family; the linked CIR transform; positive u4 inversion; full Galois descent and the reduced solid Roos defect. The new frontier is their missing integral, geometric, stochastic, topological and object maps. CM15 stays an explicit global construction question although it supplied no selected Theory385 clause.',
        'The review corrections are mandatory: swapped separating polarizations occupy the same chamber; planar prism Stokes uses the correct degree; cyclic multiplication-by-seven is not building coinvariant homology; the mapping-torus shear is (z*y,y); coefficient-extension uniqueness uses injectivity, not faithful flatness. An actual nonsplit K3 controlled object and source cap hypotheses remain required.',
        'Each literal source action has its own changed pass and precise registered missing producer in whole-view-assignment-v1.json. Direct review supplements include signed circuits, legal clique Tietze moves, affine logarithmic loops, the pure log/power tag DAG, entropy/BKM and complete ancillary modes, positive Thorin approximation, contact heat derivatives, weighted ALE, aligned deck maps, the F4 Hermitian lattice, characteristic-p recursion and Milnor/deRham separation. Their bounded examples do not close their broader actions.',
        'A future authorized opening first pins its actual clean baseline and runs a fresh blind sentinel for all four standing clients. It then runs fresh source/adapter/surprise readers, receiver-local construction and review, and the verifier-constrained trajectory lane. The proposed protected allocation is 22 of 64 substantive units (11/32); only actual source implementation attempts count. This preparation has zero paper-to-execution credit.',
        'Root input selected records: `'+selected_path+'`. Current review mathematics: `'+role_paths['reviewed_mathematics']+'`. Exact pins and complete references are in next-tests-v1.json; machine-readable coverage is independently checked before sealing.'
    ]
    for i,t in enumerate(tests,1):
        paragraphs.extend([
            '## '+str(i)+'. '+t['id'],
            '**Lane:** '+t['primary_lane']+'. **Current guard:** '+t['exact_current_guard'],
            t['experiment'],
            '**Falsifier:** '+t['cheapest_falsifier'],
            '**Bounded success:** '+t['bounded_success']+' **Non-claim:** '+t['broader_nonclaim'],
            '**Required producer/reopening:** '+t['missing_producer_and_reopening_trigger'],
            '**Current clause inputs:** '+(', '.join(t['consumes_record_ids']) or 'No new selected clause; the complete inherited question remains mandatory.')+'.',
            '**Inherited tests:** '+', '.join(t['predecessor_test_ids'])+'.'
        ])
    (O/('next-frontier-'+suffix+'.md')).write_text('\n\n'.join(paragraphs)+'\n')
    print(json.dumps(checks,sort_keys=True))

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--final',action='store_true')
    parser.add_argument('--root-inputs')
    args=parser.parse_args()
    main(args.final,args.root_inputs)
