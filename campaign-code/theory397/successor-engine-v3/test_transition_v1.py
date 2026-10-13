"""Bounded controls of changed transition boundaries; no actual capture is run."""
from pathlib import Path
from unittest.mock import patch
from types import SimpleNamespace
import ast, copy, hashlib, importlib.util, inspect, json, tempfile, unittest

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('reviewed398transition', HERE / 'transition_actual_closure_v1.py')
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


class Controls(unittest.TestCase):
    def test_exact_thirteen_roles_and_eleven_publication_modules_unchanged(self):
        old = m.prior.engine(398)
        new = m.engine(398)
        shared = old.keys() & new.keys()
        self.assertEqual(len(old), 12)
        self.assertEqual(len(new), 13)
        self.assertEqual(len(shared), 11)
        for path in shared:
            self.assertEqual(old[path], new[path])
        for path, raw in new.items():
            self.assertTrue(path.startswith('campaign-code/theory398/'))
            self.assertLess(len(raw), 1_000_000)
            ast.parse(raw)

    def test_actual_closure_and_helper_are_translated_with_same_import(self):
        out = m.engine(398)
        closure = out['campaign-code/theory398/closure-prep/finish_campaign_v6.py'].decode()
        helper = out['campaign-code/theory398/closure-prep/closure_receipt_views_v1.py'].decode()
        self.assertIn('from closure_receipt_views_v1 import current_trajectory_check,changed_paths', closure)
        self.assertIn('C=398;NEXT=399', closure)
        self.assertIn("'Theory398TrajectoryEvaluation-v1'", helper)
        self.assertIn('eligible_for_tool_goal_completion=False', closure)

    def test_namespace_is_fresh_and_no_actual_capture_for_plan(self):
        with patch.object(m.base, 'capture', side_effect=AssertionError('capture forbidden')):
            out = m.engine(398)
        self.assertFalse(any(path.endswith('.json') for path in out))
        self.assertIn('apoly/policy_bound_search_393.py',
                      out['campaign-code/theory398/publication-prep/publish_scoped_math_v9.py'].decode())

    def test_simultaneous_translation_and_historical_runtime_protection(self):
        text = 'x=(396,397,398);s="Theory396 Theory397 Theory398 t397-r apoly/theory397_fixed.py"'
        self.assertEqual(m.translate_397(text, 398).strip(),
                         'x=(397,398,399);s="Theory397 Theory398 Theory399 t398-r apoly/theory397_fixed.py"')

    def test_wrong_campaigns_and_boolean_rejected(self):
        for n in (397, 399, True, '398', 398.0):
            with self.subTest(n=n), self.assertRaises(ValueError):
                m.engine(n)

    def test_stale_each_reviewed_dependency_rejected(self):
        for role in ('actual_closure', 'actual_closure_helper', 'previous_namespace_transition',
                     'previous_actual_closure_transition', 'reviewed_installed_closure',
                     'publication_engineering_controls'):
            changed = copy.deepcopy(m.manifest)
            changed[role]['bytes'] += 1
            with self.subTest(role=role), patch.object(m, 'manifest', changed), self.assertRaises(ValueError):
                m.engine(398)

    def test_wrong_explicit_helper_pin_and_old_closure_rejected(self):
        closure, helper = m.manifest['actual_closure'], m.manifest['actual_closure_helper']
        good = dict(closure_implementation=closure)
        self.assertEqual(m.declared_verifier(398, good, closure, helper), closure['path'])
        for validation, implementation, h in [
            (dict(good, closure_receipt_helper=dict(helper, bytes=0)), closure, helper),
            (good, m.manifest['reviewed_installed_closure'], helper),
            (good, closure, dict(helper, sha256='0' * 64)),
        ]:
            with self.subTest(validation=validation), self.assertRaises(ValueError):
                m.declared_verifier(398, validation, implementation, h)

    def test_pin_paths_cannot_escape_or_use_absolute_aliases(self):
        for path in ('../outside', '/tmp/outside', 'campaign-code/../AGENTS.md'):
            with self.subTest(path=path), self.assertRaises(ValueError):
                m.pin(path)

    def test_no_unchanged_boundary_function_replaced(self):
        old = {key: getattr(m.base, key) for key in
               ('state_gate', 'goal_gate', 'dynamic_counts', 'compact_successor', 'stage', 'store')}
        current = m.configured_base()
        for key, fn in old.items():
            self.assertIs(getattr(current, key), fn)
        self.assertIs(current.preview, m.original_preview)

    def test_dirty_capture_rejected_before_read_or_write(self):
        current = m.configured_base()
        with patch.object(current, 'git', return_value=' M fixture'), \
             patch.object(current, 'read', side_effect=AssertionError('read forbidden')), \
             patch.object(current, 'store', side_effect=AssertionError('write forbidden')), \
             self.assertRaisesRegex(ValueError, 'actual clean predecessor'):
            current.capture(398)

    def test_failed_actual_verifier_rejected_before_write(self):
        current = m.configured_base()
        with patch.object(current, 'git', return_value=''), \
             patch.object(current, 'read', return_value={}), \
             patch.object(current, 'predecessor_verifier', side_effect=ValueError('actual closure missing')), \
             patch.object(current, 'store', side_effect=AssertionError('write forbidden')), \
             self.assertRaisesRegex(ValueError, 'actual closure missing'):
            current.capture(398)

    def test_reviewed_v6_changes_exactly_two_functions_and_one_import(self):
        old = ast.parse((m.ROOT / m.manifest['reviewed_installed_closure']['path']).read_text())
        new = ast.parse((m.ROOT / m.manifest['actual_closure']['path']).read_text())
        old_functions = {x.name: x for x in old.body if isinstance(x, ast.FunctionDef)}
        new_functions = {x.name: x for x in new.body if isinstance(x, ast.FunctionDef)}
        self.assertEqual(old_functions.keys(), new_functions.keys())
        changed = {key for key in old_functions if ast.dump(old_functions[key]) != ast.dump(new_functions[key])}
        self.assertEqual(changed, {'artifact_sizes', 'trajectory_check'})
        old_other = [ast.dump(x) for x in old.body if not isinstance(x, ast.FunctionDef)]
        new_other = [ast.dump(x) for x in new.body if not isinstance(x, ast.FunctionDef)
                     and not (isinstance(x, ast.ImportFrom) and x.module == 'closure_receipt_views_v1')]
        self.assertEqual(old_other, new_other)
        artifact = ast.unparse(new_functions['artifact_sizes'])
        old_artifact = ast.unparse(old_functions['artifact_sizes'])
        self.assertEqual(artifact.replace('changed_paths(R, base)',
            "subprocess.check_output(['git', 'diff', '--no-renames', '--name-only', '-z', base], cwd=R)"), old_artifact)

    def test_legacy_final_state_is_still_hostile_to_remote_or_closure_failures(self):
        current = m.configured_base()
        state = dict(status='PASS', campaign=397, successor_campaign=398, clean_tree=True,
                     head='a' * 40, upstream_head='a' * 40, remote_head='a' * 40,
                     actual_clean_receipt_verified=True, complete_successor_verified=True,
                     documentary_receipt_committed=True, baseline_is_ancestor=True,
                     synthesis_is_ancestor=True, automatic_promotions=0)
        pointer = dict(active_campaign=397, active_campaign_status='actual-clean-closed',
                       next_campaign_opened=False, pending_discussion_supplements=[], goal_complete=False,
                       enclosing_goal_still_active=True, requested_campaign_count=4,
                       authorized_campaigns=[395, 396, 397, 398], goal_scope_achieved=False)
        current.state_gate(398, state, pointer)
        for field, value in [('remote_head', 'b' * 40), ('clean_tree', False),
                             ('documentary_receipt_committed', False),
                             ('complete_successor_verified', False), ('synthesis_is_ancestor', False)]:
            with self.subTest(field=field), self.assertRaises(ValueError):
                current.state_gate(398, dict(state, **{field: value}), pointer)
        for field, value in [('goal_scope_achieved', True), ('next_campaign_opened', True),
                             ('enclosing_goal_still_active', False), ('requested_campaign_count', 5)]:
            with self.subTest(field=field), self.assertRaises(ValueError):
                current.state_gate(398, state, dict(pointer, **{field: value}))

    def test_in_memory_full_capture_preserves_exact_selected_revision_and_dependency_pins(self):
        current = m.configured_base()
        with tempfile.TemporaryDirectory(prefix='theory398-capture-fixture-') as tmp:
            root = Path(tmp)
            for name, content in [('discovery-frontier/commitments-v1.jsonl', '{}\n'),
                                  ('search-current.json', '{}\n'), ('frozen-search.json', '{}\n'),
                                  ('search-manual.md', 'fixture\n'), ('frozen-manual.md', 'fixture\n')]:
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content)
            def pin(path):
                raw = (root / path).read_bytes()
                return dict(path=path, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())
            def ref(path):
                return dict(path=path, bytes=7, sha256='f' * 64)
            roles = dict(successor_portfolio=ref('portfolio.json'), local_debt_lifecycle=ref('life.json'),
                         selected_records=ref('selected-records-v17.json'))
            pointer = dict(active_campaign=397, active_campaign_status='actual-clean-closed',
                           next_campaign_opened=False, pending_discussion_supplements=[], goal_complete=False,
                           enclosing_goal_still_active=True, requested_campaign_count=4,
                           authorized_campaigns=[395, 396, 397, 398], goal_scope_achieved=False,
                           commitment_scope=ref('scope.json'), root_input_versions=ref('roles.json'),
                           current_receiver_coverage=ref('coverage.json'), actual_clean_closure=ref('actual.json'),
                           frontier_manifest=ref('frontier.json'), operational_search=ref('frozen-search.json'),
                           current_manual=ref('frozen-manual.md'), checked_source_services=ref('services.json'),
                           active_publication=ref('publication.json'))
            final = dict(status='PASS', campaign=397, successor_campaign=398, clean_tree=True,
                         head='a' * 40, upstream_head='a' * 40, remote_head='a' * 40,
                         actual_clean_receipt_verified=True, complete_successor_verified=True,
                         documentary_receipt_committed=True, baseline_is_ancestor=True,
                         synthesis_is_ancestor=True, automatic_promotions=0)
            ledger = pin('discovery-frontier/commitments-v1.jsonl')
            values = {'research-frontier-current.json': pointer,
                      'scope.json': dict(questions=[dict(commitment_id='p')], operative_binding_view=ref('view.json'),
                                         complete_current_inputs=dict(root_input_versions=pointer['root_input_versions'],
                                                                      portfolio=roles['successor_portfolio']),
                                         opening_event_count=1, opening_prefix={k: ledger[k] for k in ('bytes', 'sha256')}),
                      'roles.json': dict(inputs=roles),
                      'portfolio.json': dict(root_adjudicated=True, root_adoption_required=False,
                                             source_followups=ref('sources.json'),
                                             tests=[dict(id='t', ordinal=1, consumes_record_ids=['r'])],
                                             complete_consumption_mapping=[dict(record_id='r', successor_test_ordinals=[1])]),
                      'sources.json': dict(source_actions=[dict(id='literal')], additional_source_followups=[dict(id='new')]),
                      'coverage.json': dict(rows=[dict(commitment_id='p', facet_id='f')], active_contexts=1,
                                            completed_input_contexts=0, historical_contexts=1),
                      'view.json': dict(operative_pairs=[['p', 'f']], completed_local_pairs=[], all_historical_pairs=[['p', 'f']]),
                      'life.json': dict(completed_bindings=[]), 'selected-records-v17.json': dict(records=[dict(id='r')]),
                      'theory397-work-evidence-manifest-v1.json': dict(works=[dict(path='work-987.md')]),
                      'services.json': dict(services=[dict(id='s')])}
            (root / 'theory397-work-evidence-manifest-v1.json').write_text(json.dumps(values['theory397-work-evidence-manifest-v1.json']))
            saved = {}
            def store(path, raw):
                self.assertNotIn(path, saved)
                self.assertLess(len(raw), 1_000_000)
                saved[path] = raw
                return dict(path='fixture-engineering/' + path, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())
            with patch.object(current, 'ROOT', root), patch.object(current, 'pin', pin), \
                 patch.object(current, 'read', side_effect=lambda r: values[r['path'] if isinstance(r, dict) else r]), \
                 patch.object(current, 'git', side_effect=lambda *args: '' if args[0] == 'status' else 'a' * 40), \
                 patch.object(current, 'predecessor_verifier', return_value=m.manifest['actual_closure']['path']), \
                 patch.object(current.subprocess, 'run', return_value=SimpleNamespace(stdout=json.dumps(final))), \
                 patch.object(current, 'store', side_effect=store):
                result = current.capture(398)
            self.assertEqual(result['status'], 'ADVISORY-CAPTURED-NOT-OPENED')
            receipt = json.loads(saved['staging-v1/theory398/campaign-code/theory398/prep/predecessor-capture-v1.json'])
            capture = json.loads(saved['captures-v1/theory398/capture-manifest-v1.json'])
            self.assertEqual(len(capture['outputs']), 14)
            self.assertEqual(receipt['predecessor_root_inputs']['selected_records'], ref('selected-records-v17.json'))
            self.assertEqual(receipt['actual_predecessor_execution_dependencies'], m.execution_dependencies())
            self.assertEqual(capture['actual_predecessor_execution_dependencies'], m.execution_dependencies())
            self.assertEqual(receipt['first_work_number'], 988)
            self.assertEqual(receipt['previous_checked_service_count'], 1)
            self.assertEqual(receipt['counts']['mandatory_tests'], 1)


if __name__ == '__main__':
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(Controls)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    print(json.dumps(dict(schema='Theory398SuccessorTransitionControls-v1',
                          status='PASS' if result.wasSuccessful() else 'FAIL',
                          tests_run=result.testsRun, failures=len(result.failures), errors=len(result.errors),
                          actual_capture_performed=False, authority_writes=0, automatic_promotions=0),
                     sort_keys=True, indent=2))
    raise SystemExit(0 if result.wasSuccessful() else 1)
