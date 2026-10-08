"""Final-current dynamic backend audit, preserving the inactive v1 review.

Draft mode overrides only Theory360's unactivated verify function in this
process, replacing it with this independently frozen pin checker. It never
activates a file or overrides an inherited service. Active mode has no bypass.
"""
from collections import Counter
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import argparse, gzip, importlib, json, re, shlex, subprocess, time

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent


def read(path):
    return json.loads((ROOT / path).read_text())


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()).hexdigest()


def write(name, value):
    path = OUT / name
    if path.exists():
        raise ValueError('new advisory receipt required: ' + name)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + '\n')
    return dict(path=str(path.relative_to(ROOT)), sha256=sha256(path.read_bytes()).hexdigest(), bytes=path.stat().st_size)


def raw(name, value):
    path = OUT / name
    if path.exists():
        raise ValueError('new advisory raw receipt required: ' + name)
    path.parent.mkdir(parents=True, exist_ok=True)
    content = json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()
    path.write_bytes(gzip.compress(content, mtime=0))
    return dict(path=str(path.relative_to(ROOT)), sha256=sha256(path.read_bytes()).hexdigest(),
                uncompressed_sha256=sha256(content).hexdigest(), uncompressed_bytes=len(content))


def verify_freeze(freeze):
    if freeze.get('parent_ready_received') is not True:
        raise ValueError('explicit parent-ready review freeze required')
    for pin in freeze['pins']:
        path = ROOT / pin['path']
        if path.stat().st_size != pin['bytes'] or sha256(path.read_bytes()).hexdigest() != pin['sha256']:
            raise ValueError('changed frozen review input: ' + pin['path'])


def rejected(fn):
    try:
        result = fn()
    except (ValueError, TypeError, KeyError) as error:
        return dict(rejected=True, exception=type(error).__name__, reason=str(error))
    return dict(rejected=False, result=result)


def compact_binding(result):
    return dict(status=result['status'], matches=[row['id'] for row in result['matches']],
                registry_record_count=result['registry_record_count'], native_checker_calls=result['native_checker_calls'],
                candidate_record_count=result.get('candidate_record_count'), candidate_family_count=result.get('candidate_family_count'),
                retained_sibling_refs=sum(len(f['profiles']) for f in result.get('retained_family_profiles', [])),
                declared_intent=result.get('declared_intent'), conflicting_declarations=result.get('conflicting_declarations'),
                automatic_promotions=result['automatic_promotions'])


def prepare(freeze, draft):
    verify_freeze(freeze)
    import theory360_services as service
    if draft:
        if service.DEPENDENCY_SHA != 'PENDING':
            raise ValueError('draft review requires genuinely unactivated service')
        manifest_pin = next(pin for pin in freeze['pins'] if pin['path'] == service.DEPENDENCY_PATH)
        from autonomous_runtime import verify_manifest

        def frozen_draft_verify():
            verify_freeze(freeze)
            verify_manifest(service.DEPENDENCY_PATH, manifest_pin['sha256'])
            manifest = read(service.DEPENDENCY_PATH)
            ref = manifest['reviewed_unactivated_service']
            if ref['path'] != 'apoly/theory360_services.py' or sha256((ROOT / ref['path']).read_bytes()).hexdigest() != ref['sha256']:
                raise ValueError('changed reviewed unactivated service')
        service.verify = frozen_draft_verify
    service.verify()
    config = read(freeze['config'])
    profile_rows = read(freeze['profiles'])['profiles']
    profiles = [row['native_binding'] for row in profile_rows]
    if len(profiles) != 10 or len({row['interface'] for row in profiles}) != 6:
        raise ValueError('literal ten profiles/six ports required')
    return config, profiles


def registry_lane(prefix):
    import theory360_adjudication as bindings
    rows, manifest = bindings.records()
    previous = read('adjudication/theory359/manifest-v2.json')
    old_raw = (ROOT / previous['records']['path']).read_bytes()
    new_raw = (ROOT / manifest['records']['path']).read_bytes()
    old_rows = [json.loads(line) for line in old_raw.splitlines()]
    assert len(rows) == 69 and len(old_rows) == 59 and rows[:59] == old_rows and new_raw.startswith(old_raw)
    families = Counter((row['native_binding']['interface'], row['native_binding']['input_sort'], row['native_binding']['output_sort']) for row in rows)
    return write(prefix + 'registry.json', dict(schema='Theory360IndependentRegistryReview-v1', automatic_promotions=0,
        inherited_rows=59, current_rows=69, exact_inherited_byte_prefix_preserved=True,
        unique_binding_ids=len({row['id'] for row in rows}), profile_rows=10, new_ports=6,
        execution_family_count=len(families), execution_families_are_not_mathematical_independence=True,
        reviewed_manifest=manifest, old_positive_constructors_executed=0))


def profiles_lane(config, profiles, prefix):
    AtlasObjectBoundSearch = importlib.import_module(config['backend']).AtlasObjectBoundSearch
    receipts, controls, trajectories = [], [], []
    for profile in profiles:
        given = read(profile['input_path'])
        request, goal = read(profile['request_path']), read(profile['goal_path'])
        live = AtlasObjectBoundSearch(given=given, use_catalogue=False, config=config['data'])
        try:
            discovered = live.interfaces(profile['output_sort'], 64)
            assert profile['interface'] in discovered['matched_interfaces'] and discovered['checker_calls'] == 0
            envelope = live.propose(request, max_steps=2)
            assert envelope['translation']['status'] == 'bound' and envelope['translation']['goal'] == goal
            assert envelope['source_retrieval']['status'] == 'not-requested'
            stopped = live.run(envelope, goal=goal, reviewer='Theory360 independent runtime role', evidence='zero-budget guard', checker_budget=0)
            assert stopped['status'] == 'budget-stop' and stopped['checker_calls'] == 0 and stopped['certificate'] is None
            start = time.monotonic()
            result = live.run(envelope, goal=goal, reviewer='Theory360 independent runtime role', evidence='actual literal inputs; root adjudication separate', checker_budget=1)
            assert result['status'] == 'constructed' and result['checker_calls'] == 1
            terminal = result['result']['analysis']['result']
            assert terminal['accepted'] is True and terminal['output_sort'] == profile['output_sort']
            assert type(terminal['automatic_promotions']) is int and terminal['automatic_promotions'] == 0
            ref = raw(prefix + 'profiles/' + profile['profile'] + '.json.gz', dict(profile=profile, interfaces=discovered, envelope=envelope, zero_budget=stopped, result=result))
            receipts.append(dict(profile=profile['profile'], input_sha256=digest(given), retained_output_sha256=digest(terminal),
                                 status=result['status'], checker_calls=result['checker_calls'], seconds=round(time.monotonic()-start, 5), raw=ref))
            if prefix == 'active/':
                family_groups = {'actual-triple-pochhammer':'period-triple-commutator', 'actual-balanced-two-star':'balanced-two-star',
                    'actual-d8-integral-filtration':'actual-D8-quotient', 'actual-work2-d8-cover':'actual-D8-quotient',
                    'actual-original-clock-mellin':'original-clock-Mellin', 'actual-complex-deck-support':'complex-deck-support'}
                # Alpha-normalize only object variable names and generated step
                # IDs. Actual operand coefficients, branches, sheets and native
                # addresses remain in the frozen raw input, never discarded.
                ast = dict(rule=profile['interface'], inputs=[dict(slot=0, input_sort=profile['input_sort'])])
                state = dict(source_sort=profile['input_sort'], target_sort=profile['output_sort'],
                             operand_sha256=digest(given[0]['value']), construction_ast=ast,
                             actual_coefficients_branches_and_addresses_retained=True,
                             checker_budget=1, atlas=config['data']['atlas'], grammar=config['data']['grammar'])
                trajectories.append(dict(schema='AtlasTrajectory-v1', campaign='Theory360', origin_class='reviewed-literal-native-input',
                    family=family_groups[profile['interface']], profile=profile['profile'],
                    canonical_construction_ast=ast, state_hash=digest(state), canonical_state=state,
                    action_steps=1, checker_calls=1, terminal='validated-scoped-literal-construction',
                    authority='independent operational reconstruction; root mathematical adjudication remains separate',
                    learned_proposal=False, blindness=False, automatic_promotions=0,
                    raw_derivation_and_all_guards=ref, campaign_numbers_and_family_labels_not_model_features=True))
            wrong_goal = deepcopy(goal); wrong_goal['output_type'] = 'GlobalAlgebraicCycleRealization'
            control = rejected(lambda: live.run(envelope, goal=wrong_goal, reviewer='review', evidence='hostile external goal', checker_budget=1))
            assert control['rejected']; controls.append(dict(profile=profile['profile'], case='external-goal-cast', **control))
            changed = deepcopy(envelope); changed['automatic_promotions'] = 1
            control = rejected(lambda: live.run(changed, goal=goal, reviewer='review', evidence='hostile mutation', checker_budget=1))
            assert control['rejected']; controls.append(dict(profile=profile['profile'], case='mutated-envelope', **control))
            control = rejected(lambda: live.native.registry.__class__([dict(id='cast', type=profile['output_sort'], value=terminal)], extra_raw_types=live.native.registry.raw_types))
            assert control['rejected']; controls.append(dict(profile=profile['profile'], case='output-as-raw-input', **control))
        finally:
            live.close()
        print('PASS ' + prefix + 'literal ' + profile['profile'], flush=True)
    trajectory_ref = None
    if trajectories:
        trajectory_ref = write('active/canonical-literal-trajectories.json', dict(schema='Theory360AdvisoryCanonicalTrajectoryExport-v1',
            automatic_promotions=0, trajectories=trajectories, raw_records=10, canonical_records=10,
            family_clusters=len({row['family'] for row in trajectories}), independent_training_examples_claimed=False,
            companion_profiles_grouped=True, action_steps=10, learned_training=False, feature_dataset_created=False,
            omitted_metadata_from_any_future_model_features=['campaign numbers','profile names','proof filenames','benchmark verdicts','manual successor rankings'],
            retained_mathematics='Actual coefficients, deck addresses, branches, raw derivations and alternate profiles stay frozen in referenced native input receipts',
            temporal_holdout_gain_claimed=False, whole_lineage_holdout_gain_claimed=False, readiness_gate='closed'))
    return write(prefix + 'profiles-receipt.json', dict(schema='Theory360IndependentLiteralProfiles-v1', automatic_promotions=0,
        profiles=receipts, controls=controls, old_positive_constructors_executed=0, actual_profiles=10, canonical_trajectory_export=trajectory_ref))


def native_hostile_lane(profiles, prefix):
    from theory360_interfaces import engine
    import theory360_services as service
    unique = {row['interface']: row for row in profiles}
    assert len(unique) == 6
    cases = []
    for name, profile in sorted(unique.items()):
        operand = dict(id='source-card', type=profile['input_sort'], value=dict(schema='SourceCard', source_paper='2610.01731', automatic_promotions=0))
        native = engine([operand])
        request = dict(interface=name, inputs=[operand['id']])
        translation = native.translate(request)
        assert translation['status'] == 'bound' and translation['checker_calls'] == 0
        goal = dict(label=name, output_type=profile['output_sort'], accepted_statuses=['constructed', 'obstructed'], alternatives=[dict(rule=name, inputs=[dict(object=operand['id'])])])
        plan = native.plan(goal, max_steps=1, max_nodes=4, max_candidates=1)
        result = native.execute(plan, goal=goal, reviewer='review', evidence='source-only wrong actual payload', checker_budget=1)
        assert result['certificate'] is None and result['checker_calls'] == 1 and result['events'][0]['result']['status'] == 'rejected'
        other = next(row['input_sort'] for row in profiles if row['input_sort'] != profile['input_sort'])
        wrong = engine([dict(operand, type=other)]).translate(request)
        assert wrong['status'] == 'type-mismatch' and wrong['checker_calls'] == 0
        payload = deepcopy(read(profile['input_path'])[0]['value']); payload['automatic_promotions'] = False
        family = next(key for key, value in service.OUTPUTS.items() if value == profile['output_sort'])
        strict = rejected(lambda: getattr(service, family)(payload)); assert strict['rejected']
        cases.append(dict(interface=name, relabelled_source_card=result, wrong_raw_sort=wrong, boolean_zero=strict))
        print('PASS ' + prefix + 'source/sort/zero ' + name, flush=True)
    # Synthetic receiver outputs isolate the boundary guard; no mathematical
    # constructor or inherited service is replaced in these encoding controls.
    original = service.receivers.two_star
    guards = []
    try:
        for identity, bad in [
            ('boolean-zero', dict(accepted=True, output_sort=service.OUTPUTS['two_star'], automatic_promotions=False)),
            ('nonzero', dict(accepted=True, output_sort=service.OUTPUTS['two_star'], automatic_promotions=1)),
            ('wrong-sort', dict(accepted=True, output_sort='GlobalAlgebraicCycleRealization', automatic_promotions=0)),
            ('boolean-accepted', dict(accepted=1, output_sort=service.OUTPUTS['two_star'], automatic_promotions=0)),
            ('nonmapping', [])]:
            service.receivers.two_star = lambda packet, value=bad: value
            control = rejected(lambda: service._call('two_star', {})); assert control['rejected']
            guards.append(dict(case=identity, synthetic_output=bad, **control))
    finally:
        service.receivers.two_star = original
    return write(prefix + 'native-hostile-receipt.json', dict(schema='Theory360IndependentNativeHostiles-v1', automatic_promotions=0,
        cases=cases, isolated_service_output_controls=guards, synthetic_outputs_not_mathematical_examples=True,
        old_positive_constructors_executed=0))


def intent_lane(profiles, prefix, config):
    import theory360_adjudication as bindings
    from theory360_live_search_current import Source, question_context
    controls = []
    class NeverFederate:
        calls = 0
        def query(self, *args, **kwargs):
            self.calls += 1
            raise AssertionError('rejected intent reached federation')
    parent = NeverFederate()
    source = Source(parent, lambda: None)
    for identity, question, intent in [
        ('invisible-standing-output', 'periods', dict(output_sort='GlobalAlgebraicCycleRealization')),
        ('conflicting-output', 'output A output B', {}),
        ('boolean-limit', 'periods', dict(limit=True)),
        ('nonliteral-question', {'source': 'card'}, {})]:
        control = rejected(lambda: source.query(question, **intent)); assert control['rejected'] and parent.calls == 0
        controls.append(dict(case=identity, federation_calls=parent.calls, **control))
    diagnostics = []
    for profile in profiles:
        intent = {key: profile[key] for key in ('input_sort', 'output_sort', 'interface')}
        result = bindings.query('', limit=16, **intent)
        assert result['status'] == 'advisory-matches'
        retained = [row for family in result['retained_family_profiles'] for row in family['profiles']]
        assert any(row['profile'] == profile['profile'] for row in retained)
        diagnostics.append(dict(profile=profile['profile'], result=compact_binding(result)))
    assert question_context('changed unregistered exact context')['rows'] == []
    actual_source = []
    if prefix == 'active/':
        AtlasObjectBoundSearch = importlib.import_module(config['backend']).AtlasObjectBoundSearch
        live = AtlasObjectBoundSearch(given=(), use_catalogue=False, config=config['data'])
        try:
            for profile in {row['interface']: row for row in profiles}.values():
                question = 'output ' + profile['output_sort']
                result = live.source.query(question, limit=4)
                current = result['current_manual_receiver_bindings']
                assert current['status'] == 'advisory-matches' and current['registry_record_count'] == 69
                assert current['declared_intent']['output_sort'] == profile['output_sort']
                assert all(row['native_binding']['output_sort'] == profile['output_sort'] for row in current['matches'])
                assert result['literature_candidates']['question'] == question and result['literature_candidates']['native_checker_calls'] == 0
                assert result['receiver_scope_clarification']['automatic_promotions'] == 0
                ref = raw('active/new-declared-source/' + profile['profile'] + '.json.gz', result)
                actual_source.append(dict(question=question, binding=compact_binding(current), frozen359_scope_clarifications_retained=True, raw=ref))
        finally:
            live.close()
    return write(prefix + 'intent-controls.json', dict(schema='Theory360IndependentIntentGuards-v1', automatic_promotions=0,
        before_federation_controls=controls, actual_profile_intents=diagnostics, actual_new_declared_source_queries=actual_source,
        inactive_source_federation_calls=0 if prefix == 'draft/' else None, no_native_inputs_inferred=True))


def halo_lane(live):
    blind = read('campaign-code/theory360/blind/raw/native-inventory.json')
    from theory253_global_index import grammar_chain
    grammar_rows, grammar_handles = grammar_chain(ROOT, live.config['grammar'])
    native = live.native
    rules = [dict(name=row.name, input_sorts=list(row.inputs), output_sort=row.output, contract_id=row.contract_id) for row in native._rules.values()]
    interfaces = [dict(name=row.name, input_sorts=list(row.input_types), output_sort=row.output_type, templates=list(row.templates), question_patterns=list(row.question_patterns)) for row in native._interfaces.values()]
    byrule, byinterface = {row['name']: row for row in rules}, {row['name']: row for row in interfaces}
    assert all(byrule[row['name']] == row for row in blind['rules'])
    assert all(byinterface[row['name']] == row for row in blind['interfaces'])
    from theory360_interfaces import SPECS
    newnames = {row[0] for row in SPECS}
    assert len(newnames) == 6
    assert set(byrule) - {row['name'] for row in blind['rules']} == newnames
    assert set(byinterface) - {row['name'] for row in blind['interfaces']} == newnames
    assert set(blind['raw_sorts']) <= set(native.registry.raw_types)
    inventory_ref = write('active/native-inventory.json', dict(rules=rules, interfaces=interfaces, raw_sorts=sorted(native.registry.raw_types),
        rules_digest=native._rules_digest, registry_digest=native.registry.digest, automatic_promotions=0))
    receipts = []
    blind_packets = read('campaign-code/theory360/blind/sentinels.json')['clients']
    for before in blind_packets:
        ref = before['spec_ref']; spec_bytes = (ROOT / ref['path']).read_bytes()
        assert sha256(spec_bytes).hexdigest() == ref['sha256']
        client = json.loads(spec_bytes)
        assert digest(client['type_guards']) == before['guards_sha256']
        assert digest(client['normalized_residuals']) == before['residual_before_sha256']
        records = []
        for identity, output, kind in [(row['id'], row['expected_type'], 'hard-gate') for row in client['hard_obligations']] + [(client['client_id'] + ':global-target', client['target_interface'], 'global-target')]:
            found = live.interfaces(output, 64)
            matching = [row for row in rules if row['output_sort'] == output]
            declarations = [row for row in grammar_rows if row.get('output_sort') == output]
            blind_result = next(row for row in before['blind_results'] if row['obligation_id'] == identity)
            blind_target = read(blind_result['receipt']['path'])
            old_ids = set(blind_target['grammar']['all_matched_ids'])
            new_ids = {row['id'] for row in declarations}
            assert old_ids <= new_ids
            assert found['checker_calls'] == 0
            records.append(dict(obligation_id=identity, output_sort=output, kind=kind, current_interfaces=found,
                                exact_native_rules=matching, actual_typed_inputs=0,
                                grammar_matches=[dict(id=row['id'], declaration=row, execution_binding_admitted=False) for row in declarations],
                                grammar_match_ids_before=sorted(old_ids), new_grammar_match_ids=sorted(new_ids-old_ids),
                                typed_trigger=bool(matching or found['matched_interfaces'] or new_ids-old_ids), hard_discharge=False))
        receipts.append(dict(client_id=client['client_id'], spec_ref=ref, guards_sha256=before['guards_sha256'],
            residual_before_sha256=before['residual_before_sha256'], residual_after_sha256=digest(client['normalized_residuals']),
            results=records, typed_trigger=any(row['typed_trigger'] for row in records), hard_discharges=0,
            reopening_condition=client['reopening_policy'], authority='bounded empty-input conditioned sentinel; absence is not mathematical impossibility'))
    assert sum(row['kind'] == 'hard-gate' for client in receipts for row in client['results']) == 15
    assert sum(row['kind'] == 'global-target' for client in receipts for row in client['results']) == 4
    return write('active/conditioned-halo.json', dict(schema='Theory360IndependentConditionedHalo-v1', automatic_promotions=0,
        clients=receipts, native_inventory=inventory_ref, blind_rules=len(blind['rules']), current_rules=len(rules),
        blind_interfaces=len(blind['interfaces']), current_interfaces=len(interfaces), all_inherited_signatures_unchanged=True,
        current_grammar_declarations_scanned=len(grammar_rows), current_grammar_manifest=live.config['grammar'],
        exact_new_port_names=sorted(newnames), hard_gates=15, global_targets=4, native_checker_calls=0,
        unchanged_client_spec_guard_and_residual_bytes=True, actual_typed_client_inputs=0, inventory_absence_is_impossibility=False))


def metadata_lane(live, config):
    source = live.source
    atlas = source.global_index.atlas
    assert atlas.latest == config['data']['atlas']
    overlay = atlas.chain[-1]['data']['top_level_overlay']
    publication = read('theory360-current-context-publication.json')
    expected = publication['root_current_fields']
    assert all(overlay[key] == value for key, value in expected.items())
    assert expected['active_search'] == dict(backend=config['backend'], entrypoint=config['entrypoint'])
    assert expected['current_literal_goal_revision']['path'] == config['manual_receiver_bindings']['manifest']
    assert expected['current_original_question_context']['path'] == config['retained_question_context']['manifest']
    assert expected['current_portable_contracts']['path'] == config['reviewed_portable_native_contracts']['manifest']
    assert overlay['current_receiver_scope_clarifications'] == publication['inherited_current_fields']['current_receiver_scope_clarifications']
    for key, ref in expected.items():
        if type(ref) is dict and 'path' in ref and 'sha256' in ref:
            assert sha256((ROOT/ref['path']).read_bytes()).hexdigest() == ref['sha256']
    assert atlas.counts == publication['global_counts']
    assert publication['mathematical_rows_added'] == 0 and publication['mathematical_rows_rewritten'] == 0
    import theory360_adjudication as bindings
    rows, manifest = bindings.records()
    interfaces = {row['native_binding']['interface'] for row in rows}
    assert len(rows) == config['manual_receiver_bindings']['records']
    assert len(interfaces) == config['manual_receiver_bindings']['native_interfaces']
    return write('active/current-metadata-receipt.json', dict(schema='Theory360IndependentActualCurrentContext-v1', automatic_promotions=0,
        actual_backend=config['backend'], atlas=config['data']['atlas'], global_counts=atlas.counts,
        root_current_fields=expected, inherited359_scope_clarification_intentionally_retained=True,
        mathematical_rows_added=0, mathematical_rows_rewritten=0, actual_registry_records=len(rows),
        actual_registry_interface_count=len(interfaces), native_constructor_calls=0,
        old_provisional_and_metadata_records_preserved=True))


def questions_and_policy_lane(live, profiles, config):
    import theory360_adjudication as bindings
    questions = read('campaign-code/theory360/execution-scope.json')['questions']
    context_path = config['retained_question_context']['manifest']
    contexts = read(context_path)['rows']
    rows, manifest = bindings.records()
    assert len(questions) == 63 and len(rows) == 69
    family = {row['id']: (row['native_binding']['interface'], row['native_binding']['input_sort'], row['native_binding']['output_sort']) for row in rows}
    def baseline(question, limit):
        terms = set(re.findall(r'[a-z0-9]+', question.lower()))
        scored = [(len(terms & set(re.findall(r'[a-z0-9]+', ' '.join((row['title'], row['receiver'], *row['tags'])).lower()))), row) for row in rows]
        return [row['id'] for score, row in sorted(scored, key=lambda pair: (-pair[0], pair[1]['id'])) if score][:limit]
    coverage, comparisons = [], []
    for question in questions:
        text, identity = question['question'], question['commitment_id']
        source = live.source.query(text, limit=4)
        direct = bindings.query(text, limit=4)
        assert source['current_manual_receiver_bindings'] == direct
        assert source['literature_candidates']['question'] == text and source['literature_candidates']['native_checker_calls'] == 0
        retained = source['retained_question_context']['rows']
        expected = [row for row in contexts if row['question'] == text]
        assert retained == expected and any(row['commitment_id'] == identity for row in retained)
        own_context = next(row for row in retained if row['commitment_id'] == identity)
        assert own_context['original_registered_next_action'] == question['original_registered_next_action']
        assert own_context['historical_source_context'] == question['source_context_refs']
        inherited_sources = {ref['source_id'] for ref in question['source_context_refs']}
        retained_sources = {ref['source_id'] for ref in own_context['source_context']}
        assert inherited_sources <= retained_sources and set(question['source_ids']) <= retained_sources
        current_source = {ref['source_id']: ref for ref in own_context['source_context']}
        for old in question['source_context_refs']:
            now = current_source[old['source_id']]
            assert now['physical_source']['sha256'] == old['physical_source']['sha256']
            assert (ROOT/now['physical_source']['path']).resolve() == (ROOT/old['physical_source']['path']).resolve()
        ref = raw('active/questions/' + identity + '.json.gz', dict(original=question, source=source, direct_adjudication=direct))
        coverage.append(dict(commitment_id=identity, original_question=text, question_sha256=digest(text), exact_context_rows=len(retained),
            original_source_ids=sorted(inherited_sources), retained_source_ids=sorted(retained_sources), literal_source_identity_conserved=True,
            original_registered_next_action_conserved=True, binding=compact_binding(direct), raw=ref))
        episodes = []
        for limit in (1, 4, 16):
            old, new = baseline(text, limit), bindings.query(text, limit=limit)
            assert new['native_checker_calls'] == 0 and new['registry_record_count'] == 69 and type(new['automatic_promotions']) is int and new['automatic_promotions'] == 0
            current = [row['id'] for row in new['matches']]
            episodes.append(dict(limit=limit, lexical_baseline=old, current_family_ranking=current,
                baseline_interface_slots=len({family[identity] for identity in old}), current_interface_slots=len({family[identity] for identity in current}),
                rows_scanned_per_arm=69, checker_calls_per_arm=0, source_budget_per_arm=0,
                retained_sibling_refs=sum(len(group['profiles']) for group in new['retained_family_profiles'])))
        comparisons.append(dict(commitment_id=identity, question_sha256=digest(text), episodes=episodes))
        print('PASS active original ' + identity, flush=True)
    context_ref = write('active/original-questions-receipt.json', dict(schema='Theory360IndependentPostChangeQuestionCoverage-v1', automatic_promotions=0,
        original_full_questions=63, queries=coverage, exact_original_questions_not_replaced=True, source_context_associations_conserved=True,
        current_backend=config['backend'], native_checker_calls=0, full_parent_closure_claimed=False))
    policy_ref = write('active/current69-policy-receipt.json', dict(schema='Theory360IndependentSymbolicPolicyComparison-v1', automatic_promotions=0,
        comparisons=comparisons, equal_limit_episodes=189, profiles=len(profiles), registry_records_per_arm=69, limits=[1,4,16],
        checker_budget_per_arm=0, native_constructor_calls=0, source_budget_in_ranking_per_arm=0, manual_adjudication_budget_per_arm=0,
        features=['title','receiver','tags','declared literal input/output/interface/profile fields'], expected_ids_used_in_ranking=False,
        benchmark_verdicts_used_in_ranking=False, source_cards_used_in_ranking=False, learned_training=False, fitted_model=None,
        mathematical_independent_sample_size_claimed=False, execution_family_slots_are_independence=False,
        independent_training_effective_sample_size=0,
        companion_quotient='Three limits per63questions and ten profile diagnostics are companions of existing families; they are not189or199 independent training examples.',
        temporal_holdout=dict(evaluated=False, gain_claimed=False, reason='No fitted model or prospective independent training labels; current deterministic visibility diagnostic only'),
        whole_lineage_holdout=dict(evaluated=False, gain_claimed=False, reason='Ports and profiles are explicit diversity proxies; no independent lineage holdout labels'),
        useful_partial_constructions='Already root-reviewed literal profile references exposed with exact guards; this ranking lane constructs no mathematics',
        hostile_abstention='Independent active/intent-controls.json and active/native-hostile-receipt.json record exact rejection boundaries',
        first_origin_discovery_claimed=False, return_conditioned_reinforcement_gate='closed', automatic_atlas_mutation=False))
    return [context_ref, policy_ref]


def mechanisms_lane(config):
    service = importlib.import_module(config['reviewed_mechanism_service']['module']).ReviewedMechanismService()
    state = dict(id='T360.independent-runtime.prospective', question='Can a reviewed typed action retain the supplied literal complex deck support receiver and reject a source-card cast?',
        objects={'receiver':dict(category='carrier', axes={'coefficient':'Q(zeta12)'}, data={'kind':'supplied literal finite complex support request; no hydrated result'})},
        relations=[], guards={'source-card-cast':'refuted','native-realization':'unknown'}, events=[], branches=[],
        budgets={'checker':0,'manual':0,'index_contracts':64}, source_versions={})
    missing = rejected(lambda: service.run(state, round_id='T360.runtime.missing-pin', limit=2, index_limit=64)); assert missing['rejected']
    pinned = service.pin_question(state)
    assert pinned['objects'] == state['objects'] and pinned['guards'] == state['guards'] and pinned['source_versions']
    result = service.run(pinned, round_id='T360.runtime.pinned-question', limit=2, index_limit=64)
    stale = deepcopy(pinned); key = next(iter(stale['source_versions'])); stale['source_versions'][key] = '0'*64
    stale_result = rejected(lambda: service.run(stale, round_id='T360.runtime.stale-pin', limit=2, index_limit=64)); assert stale_result['rejected']
    late_state = deepcopy(state); late_state['events'] = [dict(id='already-probed')]
    late = rejected(lambda: service.pin_question(late_state)); assert late['rejected']
    ref = raw('active/mechanism-round.json.gz', dict(original=state, pinned=pinned, result=result))
    return write('active/mechanism-receipt.json', dict(schema='Theory360IndependentMechanismPinReview-v1', automatic_promotions=0,
        module=config['reviewed_mechanism_service']['module'], contracts=len(service.contracts), no_hydration=True,
        missing_pin=missing, stale_pin=stale_result, pin_after_events=late, round=ref, native_producers_executed=0))


def recipes_lane(freeze):
    text = (ROOT / freeze['manual']).read_text()
    blocks = re.findall(r'```bash\n(.*?)```', text, re.S)
    if not blocks:
        raise ValueError('documented bash recipe block required')
    receipts = []
    for number, line in enumerate(blocks[0].strip().splitlines(), 1):
        if not line.strip() or line.lstrip().startswith('#'):
            continue
        argv = shlex.split(line)
        if argv[0] not in ('./campaign-code/theory358/run-python.sh', 'campaign-code/theory358/run-python.sh'):
            raise ValueError('manual recipe must use installed wrapper argv')
        completed = subprocess.run(argv, cwd=ROOT, capture_output=True, text=True, timeout=300)
        if completed.returncode:
            ref = write('active/manual-failure-' + str(number) + '.json', dict(argv=argv, exit_code=completed.returncode, stdout=completed.stdout, stderr=completed.stderr))
            raise ValueError('manual recipe failed: ' + str(ref))
        result = json.loads(completed.stdout)
        assert type(result['automatic_promotions']) is int and result['automatic_promotions'] == 0 and result['atlas_mutated'] is False
        ref = raw('active/manual/recipe-' + str(number) + '.json.gz', result)
        receipts.append(dict(argv=argv, exit_code=0, raw=ref))
        print('PASS documented recipe ' + str(number), flush=True)
    return write('active/manual-recipes-receipt.json', dict(schema='Theory360IndependentActualManualRecipes-v1', automatic_promotions=0,
        manual=freeze['manual'], manual_sha256=sha256((ROOT / freeze['manual']).read_bytes()).hexdigest(), commands=receipts))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--ready-freeze', required=True)
    parser.add_argument('--draft', action='store_true')
    parser.add_argument('--lane', choices=['boundary','halo','metadata','questions','mechanisms','recipes','ancillary','all'], default='all')
    args = parser.parse_args()
    freeze = json.loads(Path(args.ready_freeze).read_text())
    config, profiles = prepare(freeze, args.draft)
    prefix = 'draft/' if args.draft else 'active/'
    if args.draft and args.lane not in ('boundary', 'all'):
        raise ValueError('inactive review is limited to literal boundary; original queries require actual activation')
    refs = []
    if args.lane in ('boundary','all'):
        refs += [registry_lane(prefix), profiles_lane(config, profiles, prefix), native_hostile_lane(profiles, prefix), intent_lane(profiles, prefix, config)]
    if not args.draft:
        if args.lane in ('halo','metadata','questions','ancillary','all'):
            AtlasObjectBoundSearch = importlib.import_module(config['backend']).AtlasObjectBoundSearch
            live = AtlasObjectBoundSearch(given=(), use_catalogue=False, config=config['data'])
            try:
                if args.lane in ('halo','ancillary','all'): refs.append(halo_lane(live))
                if args.lane in ('metadata','ancillary','all'): refs.append(metadata_lane(live, config))
                if args.lane in ('questions','all'): refs += questions_and_policy_lane(live, profiles, config)
            finally:
                live.close()
        if args.lane in ('mechanisms','ancillary','all'): refs.append(mechanisms_lane(config))
        if args.lane in ('recipes','ancillary','all'): refs.append(recipes_lane(freeze))
    verify_freeze(freeze)
    print(json.dumps(dict(lane=args.lane, draft=args.draft, receipts=refs, automatic_promotions=0), sort_keys=True))


if __name__ == '__main__':
    main()
