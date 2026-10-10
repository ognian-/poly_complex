"""Independent extracted-function fixtures. No Source import or real owner."""
from pathlib import Path
from types import SimpleNamespace
from copy import deepcopy
from hashlib import sha256
from collections import Counter
import ast
import json
import math

BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[2]
checks = []


def tree(name):
    return ast.parse((BASE / name).read_text(), filename=name)


def definitions(parsed, names, cls=None):
    body = parsed.body
    if cls:
        body = next(n.body for n in body if isinstance(n, ast.ClassDef) and n.name == cls)
    found = [n for n in body if isinstance(n, ast.FunctionDef) and n.name in names]
    assert {n.name for n in found} == set(names)
    return compile(ast.fix_missing_locations(ast.Module(body=found, type_ignores=[])), '<isolated AST>', 'exec')


backend = tree('runtime-draft-backend-v3.py')
family = tree('runtime-draft-family-v1.py')
source = tree('runtime-draft-source-v1.py')
cli = tree('runtime-draft-cli-v1.py')
binding = tree('runtime-draft-exact-binding-v1.py')
old_family = ast.parse((ROOT / 'apoly/theory367_source.py').read_text())


def bodies(parsed):
    return {n.name: ast.dump(n, include_attributes=False) for n in parsed.body
            if isinstance(n, (ast.FunctionDef, ast.ClassDef))}


normalized = ast.parse((BASE / 'runtime-draft-family-v1.py').read_text().replace(
    'Theory368FullScoredMetadataFamilies-v1', 'Theory367FullScoredMetadataFamilies-v1'))
assert bodies(normalized) == bodies(old_family)
checks.append({'check': 'family_algorithm_AST', 'status': 'PASS', 'source_owner_instances': 0})

ns = {'deepcopy': deepcopy}
exec(definitions(backend, ['_code_identity']), ns)


def reject_bad(self):
    if self.fixture_bad_metadata:
        raise ValueError('fixture metadata changed')


legacy_class = SimpleNamespace(_capture_runtime_contract=lambda self: None,
                               _runtime_invariants=reject_bad,
                               _full_verify=lambda self: None)
legacy = SimpleNamespace(AtlasObjectBoundSearch=legacy_class)
ns.update(legacy=legacy, SnapshotRejected=ValueError,
          EXTENSION_PATH='fixture-extension', EXTENSION_SHA='fixture-sha',
          BACKEND_PATH='fixture-backend', HELPER_PATH='fixture-helper',
          CURRENT={'fixture': '368'}, CONFIG_PATH='fixture-config', MANUAL_PATH='fixture-manual',
          _current_source_contract=lambda: ('current-source',),
          _helper_contract=lambda: ('planned-helper',), verify_revision=lambda: None)
exec(definitions(backend, ['_capture_runtime_contract', '_runtime_invariants', '_full_verify'],
                 'AtlasObjectBoundSearch'), ns)


class CallbackFixture:
    pass


for name in ('_capture_runtime_contract', '_runtime_invariants', '_full_verify'):
    setattr(CallbackFixture, name, ns[name])
fixture = object.__new__(CallbackFixture)
fixture._current365_source = SimpleNamespace(verify_extra=lambda: None)
fixture._initializing = False
fixture._planned_snapshot_sealed = True
fixture._snapshot = None
fixture._sealed_planned_snapshot = None
fixture._sealed_planned_snapshot_plan = None
fixture.fixture_bad_metadata = False
fixture._capture_runtime_contract()
fixture._runtime_invariants()
fixture.fixture_bad_metadata = True
try:
    fixture._runtime_invariants()
except ValueError as error:
    assert str(error) == 'fixture metadata changed'
else:
    raise AssertionError('original dependency did not reject bad fixture metadata')
legacy_class._runtime_invariants = lambda self: None
fixture._runtime_invariants()
checks.append({'check': 'unsealed_legacy_guard_replacement',
               'status': 'CONFIRMED_DRAFT_GAP_IN_ISOLATED_FIXTURE',
               'original_called_guard_rejects_bad_metadata': True,
               'replacement_called_guard_bypasses_rejection': True,
               'new_wrapper_function_and_seal_unchanged': True,
               'actual_source_owner_instances': 0})

family_ns = {'sha256': sha256, 'json': json}
exec(definitions(family, ['digest', '_index_identity']), family_ns)


class IndexFixture:
    def __init__(self):
        self.rows = {'r': {'id': 'r', 'text': 'fixture'}}
        self.features = {'r': {'fixture'}}
        self.postings = {'fixture': {'r'}}
        self.concepts = True

    def search(self, question, limit):
        return {'portfolio': []}


class ExternalFixture:
    def __init__(self):
        self.path = 'reviewed-original-path.json'
        self.inventory = {'cards': []}
        self.index = IndexFixture()

    def query(self, question, limit):
        return {'path': self.path}


source_ns = {**family_ns, 'CONTEXT_PATH': 'c', 'EXTERNAL_PATH': 'e',
             'MECHANISM_PATH': 'm', 'ADJUDICATION_PATH': 'a', 'SOURCE_CONTEXT_PATH': 's',
             'MAIN_PATH': 'i', 'PUBLICATION_PATH': 'p',
             'question_context': lambda path, q: [],
             'legacy': SimpleNamespace(_validate_mechanism_inventory=lambda i: None,
                 INHERITED_NATIVE_SPECS=[('p', 'in', 'out', None)], NEW_NATIVE_SPECS=[])}
exec(definitions(source, ['code_identity', 'activation']), source_ns)
exec(definitions(source, ['_extra_data', 'verify_extra'], 'Source'), source_ns)


class InventoryFixture:
    def query(self, question, limit):
        return {}


for name in ('_extra_data', 'verify_extra'):
    setattr(InventoryFixture, name, source_ns[name])
inventory_fixture = object.__new__(InventoryFixture)
inventory_fixture.parent = object()
inventory_fixture.owner = object()
inventory_fixture.external = ExternalFixture()
inventory_fixture.mechanism_inventory = {'contracts': []}
inventory_fixture.mechanisms = IndexFixture()
inventory_fixture.family_portfolio = object()
inventory_fixture._sealed_activation = source_ns['activation']()
inventory_fixture._sealed_objects = (inventory_fixture.parent, inventory_fixture.owner,
    inventory_fixture.external, inventory_fixture.external.inventory,
    inventory_fixture.external.index, inventory_fixture.mechanism_inventory,
    inventory_fixture.mechanisms, inventory_fixture.family_portfolio)
code_identity = source_ns['code_identity']
inventory_fixture._sealed_helpers = tuple(code_identity(fn) for fn in (
    source_ns['digest'], source_ns['_index_identity'], source_ns['question_context'],
    source_ns['activation'], code_identity, source_ns['legacy']._validate_mechanism_inventory))
inventory_fixture._sealed_operations = tuple(code_identity(fn) for fn in (
    inventory_fixture.query, inventory_fixture.verify_extra, inventory_fixture._extra_data,
    inventory_fixture.external.query, inventory_fixture.external.index.search,
    inventory_fixture.mechanisms.search))
inventory_fixture._sealed_extra_data = inventory_fixture._extra_data()
inventory_fixture.verify_extra()
inventory_fixture.external.path = 'changed-unreviewed-path.json'
inventory_fixture.verify_extra()
checks.append({'check': 'external_path_mutation',
    'status': 'CONFIRMED_DRAFT_GAP_IN_ISOLATED_FIXTURE',
    'object_identity_inventory_indexes_functions_unchanged': True,
    'result_address_changes_without_rejection': inventory_fixture.external.query('', 1),
    'actual_source_instances': 0})


class FakePath:
    def __truediv__(self, _):
        return self

    def is_file(self):
        return True


stale = {'backend': 'theory368_live_search_current', 'data': {
    'atlas': 'atlas-deltas/theory367/atlas/manifest.json',
    'grammar': 'atlas-deltas/theory367/grammar-manifest.json',
    'coordinates': 'theory367-coordinate-delta.json',
    'registry': 'adjudication/theory267/operational-records-v1.jsonl.gz'}}
import re
cli_ns = {'read_json': lambda _: deepcopy(stale), 'ROOT': FakePath(), 're': re,
          'DATA_KEYS': {'atlas', 'grammar', 'coordinates', 'registry'},
          'repository_path': lambda p: p, 'Path': Path, 'sha': lambda _: 'fixture-sha'}
exec(definitions(cli, ['load_config']), cli_ns)
accepted, _ = cli_ns['load_config']('fixture-config')
assert accepted == stale
checks.append({'check': 'CLI_stale_368_backend_367_data_load_config',
    'status': 'CONFIRMED_DRAFT_GAP_IN_ISOLATED_FIXTURE',
    'accepted': accepted, 'path_checks_mocked_only_to_represent_future_installation': True,
    'owner_routes_still_reject_before_construction': True,
    'no_owner_routes': ['info', 'chart', 'grammar']})

binding_ns = {'deepcopy': deepcopy}
exec(definitions(binding, ['append_exact_bindings']), binding_ns)
parent_map = {'families': [], 'policy': {'automatic_promotions': 0}}
valid = {'adjudicated_by': 'root', 'root_review_accepted': True, 'automatic_promotions': 0,
         'bindings': [{'metadata_id': 'actual:r', 'commitment_id': 'parent:c',
                      'original_question': 'Full original question?',
                      'family_is_mathematical_equivalence': False,
                      'exact_record_reference': {'path': 'exact-record'},
                      'receiver_guard_reference': {'path': 'exact-guard'}}]}
function = binding_ns['append_exact_bindings']
result = function(parent_map, valid, {'actual:r'}, {'parent:c': 'Full original question?'})
assert result['families'][0]['exact_metadata_ids'] == ['actual:r']
bad_cases = []
for key, value in [('root_review_accepted', False), ('automatic_promotions', True)]:
    case = deepcopy(valid); case[key] = value; bad_cases.append(case)
for key, value in [('metadata_id', 'absent:r'), ('original_question', 'Short surrogate'),
                   ('receiver_guard_reference', {}), ('family_is_mathematical_equivalence', True)]:
    case = deepcopy(valid); case['bindings'][0][key] = value; bad_cases.append(case)
for case in bad_cases:
    try:
        function(parent_map, case, {'actual:r'}, {'parent:c': 'Full original question?'})
    except ValueError:
        continue
    raise AssertionError('bad exact-binding fixture was accepted')
checks.append({'check': 'exact_binding_helper', 'status': 'PASS_scoped',
    'valid_literal_binding': True, 'invalid_cases_rejected': len(bad_cases),
    'authority_is_display_only': True,
    'reference_existence_SHA_content_verification_is_root_requirement': True})

manifest = json.loads((BASE / 'runtime-draft-installation-plan-v1.json').read_text())
remaining = {r['node']: set(r['depends_on']) for r in manifest['dependency_DAG']}
order = []
while remaining:
    ready = sorted(n for n, deps in remaining.items() if not deps.intersection(remaining))
    assert ready, 'dependency cycle'
    for n in ready:
        order.append(n); del remaining[n]
checks.append({'check': 'declared_DAG', 'status': 'PASS', 'order': order,
               'actual_extension_and_publication_materialization_pending': True})

science = json.loads((BASE / 'root-science-adjudication-v1.json').read_text())
assert len(science['components']) == 44
assert all(c['adjudicated_by'] == 'root' and c['automatic_promotions'] == 0
           and any('executor is absent' in g for g in c['guards'])
           for c in science['components'])
checks.append({'check': '44_written_components', 'status': 'PASS_authority_boundary',
               'native_rules_added': 0, 'native_interfaces_added': 0})

receipt = {'schema': 'Theory368IndependentRuntimeIsolatedFixtures-v1',
    'status': 'REVIEW_CORRECTIONS_REQUIRED', 'checks': checks,
    'inputs': [{'path': str(BASE / n), 'sha256': sha256((BASE / n).read_bytes()).hexdigest()}
               for n in ['runtime-draft-backend-v3.py', 'runtime-draft-source-v1.py',
                         'runtime-draft-family-v1.py', 'runtime-draft-cli-v1.py',
                         'runtime-draft-exact-binding-v1.py', 'runtime-review-hostile-goals-v1.json']],
    'code': {'path': str(Path(__file__)), 'sha256': sha256(Path(__file__).read_bytes()).hexdigest()},
    'Source_imports': 0, 'actual_Source_instances': 0, 'actual_search_owner_instances': 0,
    'native_calls': 0, 'installed_or_promoted': False, 'automatic_promotions': 0,
    'limits': ['Isolated extracted-function fixtures are static dependency evidence, not a live owner validation.',
               'Actual full initialized-owner mutation/restoration controls required after corrections.']}
p = BASE / 'runtime-review-isolated-fixtures-receipt-v1.json'
p.write_text(json.dumps(receipt, indent=2, sort_keys=True) + '\n')
print(json.dumps(receipt, indent=2, sort_keys=True))
