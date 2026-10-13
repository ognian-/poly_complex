import ast
import copy
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('snapshot_adapter', HERE / 'current_snapshots_v1.py')
adapter = importlib.util.module_from_spec(spec)
spec.loader.exec_module(adapter)


class Fixture:
    def __init__(self, root):
        self.root = Path(root)
        self.admission_path = 'campaign-code/theory393/root/current-search-snapshots-v1.json'
        self.old_path = 'theory393-search-current-v1.json'
        self.new_path = 'theory393-search-current-v2.json'
        old_wrapper = self.put('apoly/policy_bound_search.py', b'legacy')
        wrapper = self.put('apoly/policy_bound_search_393.py', b'qualified wrapper')
        frontend = self.put('apoly/current_atlas_search_389.py', b'qualified frontend')
        review = self.put('review.json', b'{"status":"PASS"}')
        route = dict(entrypoint=old_wrapper['path'], implementation=old_wrapper, review=review,
                     historical_policy={'old': True}, current_policy={'current': True},
                     prepare='python apoly/policy_bound_search.py prepare --config ' + self.old_path,
                     run='python apoly/policy_bound_search.py run -- COMMAND',
                     isolated_explicit_view=True, live_root_native_policy_rejection_preserved=True,
                     native_rules=427, native_interfaces=439, automatic_promotions=0)
        self.old = dict(schema='Theory393CurrentSearch-v1', entrypoint=frontend['path'],
                        documentation_revision='theory393-v1', immutable_configuration=self.old_path,
                        immutable_manual='theory393-search-manual-v1.md',
                        manual='theory393-search-manual-v1.md', data={'frozen': 'unchanged'},
                        runtime_revision={'native_rules': 427, 'native_interfaces': 439},
                        policy_bound_native_search=route)
        self.new = copy.deepcopy(self.old)
        self.new.update(documentation_revision='theory393-v2', immutable_configuration=self.new_path,
                        immutable_manual='theory393-search-manual-v2.md', manual='theory393-search-manual-v2.md')
        self.new['policy_bound_native_search'].update(entrypoint=wrapper['path'], implementation=wrapper,
                qualified_entrypoint=frontend, previous_runtime_review=review,
                prepare='python apoly/policy_bound_search_393.py prepare --config ' + self.new_path,
                run='python apoly/policy_bound_search_393.py run -- COMMAND')
        self.admission = dict(schema='Theory393CurrentSearchSnapshotAdmission-v1', campaign=393,
                             root_adjudicated=True, adjudicated_by='root', automatic_promotions=0,
                             mathematical_publication=self.put('theory393-scoped-math-publication-v1.json', b'{}'),
                             published_snapshots=dict(configuration=self.put(self.old_path, self.old),
                                manual=self.put('theory393-search-manual-v1.md', b'old manual')),
                             current_snapshots=dict(configuration=self.put(self.new_path, self.new),
                                manual=self.put('theory393-search-manual-v2.md', b'new manual')),
                             allowed_changed_configuration_keys=adapter.ALLOWED_KEYS,
                             runtime_route_change_only=True, native_and_mathematical_data_unchanged=True,
                             historical_snapshots_preserved=True,
                             reason='Actual current qualified frontend failed in old policy wrapper.',
                             repair_evidence=[review])
        self.flush()

    def put(self, name, value):
        p = self.root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        raw = value if isinstance(value, bytes) else (json.dumps(value, sort_keys=True, indent=2) + '\n').encode()
        p.write_bytes(raw)
        return dict(path=name, bytes=len(raw), sha256=sha256(raw).hexdigest())

    def flush(self):
        self.admission['current_snapshots']['configuration'] = self.put(self.new_path, self.new)
        self.put(self.admission_path, self.admission)


class SnapshotControls(unittest.TestCase):
    def run_case(self, mutation=None, good=False):
        with tempfile.TemporaryDirectory() as temp:
            f = Fixture(temp)
            if mutation:
                mutation(f)
                f.flush()
            if good:
                return adapter.validate_current_snapshots(temp)
            with self.assertRaises((ValueError, FileNotFoundError, KeyError)):
                adapter.validate_current_snapshots(temp)

    def test_exact_runtime_repair(self):
        out = self.run_case(good=True)
        self.assertEqual(out['configuration'], 'theory393-search-current-v2.json')
        self.assertEqual(out['published_configuration'], 'theory393-search-current-v1.json')

    def test_no_root_adjudication(self):
        self.run_case(lambda f: f.admission.update(root_adjudicated=False))

    def test_wrong_root_identity(self):
        self.run_case(lambda f: f.admission.update(adjudicated_by='subagent'))

    def test_wrong_campaign(self):
        self.run_case(lambda f: f.admission.update(campaign=394))

    def test_promotion(self):
        self.run_case(lambda f: f.admission.update(automatic_promotions=1))

    def test_false_boundary(self):
        for key in ['runtime_route_change_only', 'native_and_mathematical_data_unchanged', 'historical_snapshots_preserved']:
            with self.subTest(key=key):
                self.run_case(lambda f: f.admission.update({key: False}))

    def test_extra_change_allowance(self):
        self.run_case(lambda f: f.admission.update(allowed_changed_configuration_keys=adapter.ALLOWED_KEYS + ['data']))

    def test_native_count_changed(self):
        self.run_case(lambda f: f.new['runtime_revision'].update(native_rules=428))

    def test_data_changed(self):
        self.run_case(lambda f: f.new.update(data={'replacement': True}))

    def test_schema_changed(self):
        self.run_case(lambda f: f.new.update(schema='Theory393CurrentSearch-v2'))

    def test_missing_metadata_update(self):
        self.run_case(lambda f: f.new.update(manual='theory393-search-manual-v1.md'))

    def test_wrong_metadata_update(self):
        self.run_case(lambda f: f.new.update(immutable_configuration='search-current.json'))

    def test_missing_qualified_frontend(self):
        self.run_case(lambda f: f.new['policy_bound_native_search'].pop('qualified_entrypoint'))

    def test_wrong_qualified_frontend(self):
        self.run_case(lambda f: f.new['policy_bound_native_search'].update(
            qualified_entrypoint=f.put('apoly/other.py', b'other')))

    def test_stale_implementation(self):
        self.run_case(lambda f: f.new['policy_bound_native_search'].update(
            implementation=f.old['policy_bound_native_search']['implementation']))

    def test_native_route_count_changed(self):
        self.run_case(lambda f: f.new['policy_bound_native_search'].update(native_rules=428))

    def test_historical_policy_changed(self):
        self.run_case(lambda f: f.new['policy_bound_native_search'].update(historical_policy={'new': True}))

    def test_previous_runtime_provenance_changed(self):
        self.run_case(lambda f: f.new['policy_bound_native_search'].update(previous_runtime_review={'other': True}))

    def test_isolation_lost(self):
        self.run_case(lambda f: f.new['policy_bound_native_search'].update(isolated_explicit_view=False))

    def test_live_root_bypass(self):
        self.run_case(lambda f: f.new['policy_bound_native_search'].update(live_root_native_policy_rejection_preserved=False))

    def test_legacy_prepare(self):
        self.run_case(lambda f: f.new['policy_bound_native_search'].update(
            prepare=f.old['policy_bound_native_search']['prepare']))

    def test_changed_old_manual(self):
        self.run_case(lambda f: f.put('theory393-search-manual-v1.md', b'tampered'))

    def test_changed_old_configuration(self):
        self.run_case(lambda f: f.put(f.old_path, {'rewritten': True}))

    def test_changed_mathematical_publication(self):
        self.run_case(lambda f: f.put('theory393-scoped-math-publication-v1.json', b'{"new":true}'))

    def test_changed_wrapper_after_pin(self):
        self.run_case(lambda f: f.put('apoly/policy_bound_search_393.py', b'changed'))

    def test_missing_repair_evidence(self):
        self.run_case(lambda f: f.admission.update(repair_evidence=[]))

    def test_wrong_snapshot_version(self):
        self.run_case(lambda f: f.admission['published_snapshots'].update(configuration=f.put('other.json', f.old)))

    def test_literal_confined_paths(self):
        with tempfile.TemporaryDirectory() as temp:
            f = Fixture(temp)
            ref = f.admission['current_snapshots']['manual']
            p = f.root / ref['path']
            target = f.root / 'actual-manual.md'
            p.rename(target)
            p.symlink_to(target.name)
            with self.assertRaises(ValueError):
                adapter.validate_current_snapshots(temp)

    def test_no_mutations_on_validation(self):
        with tempfile.TemporaryDirectory() as temp:
            Fixture(temp)
            root = Path(temp)
            before = {str(p.relative_to(root)): p.read_bytes() for p in root.rglob('*') if p.is_file()}
            adapter.validate_current_snapshots(root)
            after = {str(p.relative_to(root)): p.read_bytes() for p in root.rglob('*') if p.is_file()}
            self.assertEqual(before, after)

    def test_all_other_closure_functions_identical(self):
        root = HERE.parents[3]
        old = ast.parse((root / 'campaign-code/theory393/closure-prep/finish_campaign_v4.py').read_text())
        new = ast.parse((HERE / 'finish_campaign_v5.py').read_text())
        oldf = {n.name: ast.dump(n, include_attributes=False) for n in old.body if isinstance(n, ast.FunctionDef)}
        newf = {n.name: ast.dump(n, include_attributes=False) for n in new.body if isinstance(n, ast.FunctionDef)}
        self.assertEqual(oldf.keys(), newf.keys())
        changed = {k for k in oldf if oldf[k] != newf[k]}
        self.assertEqual(changed, {'verified_validation', 'validate', 'prepare_closure', 'missing'})


if __name__ == '__main__':
    unittest.main(verbosity=2)
