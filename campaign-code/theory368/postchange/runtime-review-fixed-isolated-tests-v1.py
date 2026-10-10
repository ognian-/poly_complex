"""Synthetic carriers execute extracted corrected functions, never Source imports."""
from pathlib import Path
from types import SimpleNamespace, MappingProxyType
from threading import RLock
from copy import deepcopy
from hashlib import sha256
import ast
import json
import os
import stat
import re

BASE = Path(__file__).resolve().parent


def extract(filename, names, cls=None):
    parsed = ast.parse((BASE / filename).read_text(), filename=filename)
    body = parsed.body if cls is None else next(n.body for n in parsed.body
        if isinstance(n, ast.ClassDef) and n.name == cls)
    selected = [n for n in body if isinstance(n, ast.FunctionDef) and n.name in names]
    assert set(names) == {n.name for n in selected}
    return compile(ast.fix_missing_locations(ast.Module(body=selected, type_ignores=[])), filename, 'exec')


def nop(*args, **kwargs):
    return None


class IndexFixture:
    def __init__(self):
        self.rows = {'r': {'id': 'r', 'text': 'fixture'}}
        self.features = {'r': {'fixture'}}
        self.postings = {'fixture': {'r'}}
        self.concepts = True

    def search(self, question, limit=4):
        return {'portfolio': []}


class ExternalFixture:
    def __init__(self, path):
        self.path = path
        self.inventory = {'automatic_promotions': 0, 'cards': []}
        self.index = IndexFixture()

    def query(self, question, limit=4):
        return {'path': self.path}


class RawFixture:
    def query(self, question, limit=4):
        return {}


class InheritedSourceFixture:
    def __init__(self):
        self.parent = RawFixture()
        self.external = ExternalFixture('old366-selected.json')
        self.mechanism_inventory = {'contracts': []}
        self.mechanisms = IndexFixture()

    def query(self, question, limit=4):
        return self.parent.query(question, limit)

    def __getattr__(self, name):
        return getattr(self.parent, name)


family_ns = {'sha256': sha256, 'json': json}
exec(extract('runtime-draft-family-v1.py', ['digest', '_index_identity']), family_ns)
source_ns = {**family_ns, 'MappingProxyType': MappingProxyType,
             'CONTEXT_PATH': 'context368', 'EXTERNAL_PATH': 'external368',
             'MECHANISM_PATH': 'mechanisms368', 'ADJUDICATION_PATH': 'adjudication368',
             'SOURCE_CONTEXT_PATH': 'source-context368', 'MAIN_PATH': 'main368',
             'PUBLICATION_PATH': 'publication368', 'question_context': nop,
             'legacy': SimpleNamespace(_validate_mechanism_inventory=nop,
                 INHERITED_NATIVE_SPECS=[('p', 'in', 'out', None)], NEW_NATIVE_SPECS=[])}
exec(extract('runtime-review-fixed-source-v1.py',
             ['code_identity', 'activation', '_binding_identity', 'operation_contract',
              'federation_contract']), source_ns)
exec(extract('runtime-review-fixed-source-v1.py',
             ['query', '__getattr__', '_extra_data', '_verify_extra', 'verify_extra'], 'Source'), source_ns)


class SourceCarrier:
    pass


for name in ('query', '__getattr__', '_extra_data', '_verify_extra', 'verify_extra'):
    setattr(SourceCarrier, name, source_ns[name])


class SnapshotCarrier:
    def __init__(self):
        self._poisoned = False
        self._lexical_plan = object()
        self.runtime = nop

    def check(self, **kwargs):
        return self.runtime()

    def _stable_hash(self, *args):
        return None

    def _guard_call(self, *args):
        return None

    def _after_chunk(self, *args):
        return None

    def _batch(self, *args):
        return None


class FilesystemGuardCarrier:
    def require(self):
        return None


class NativeCarrier:
    def __init__(self):
        self._rules = {'r': SimpleNamespace(fn=nop)}

    _verify = nop
    _contract_digest = nop
    bind = nop
    translate = nop
    plan = nop
    execute = nop


class LegacyCarrier:
    def _capture_runtime_contract(self):
        return None

    def _full_verify(self):
        return None

    def _runtime_invariants(self):
        if self.fixture_bad_metadata:
            raise ValueError('fixture metadata changed')

    def verify(self):
        return self._snapshot.check(expected_pin_map={})

    @property
    def source(self):
        return self._current365_source

    source_proposals = nop
    close = nop
    interfaces = nop
    propose = nop
    run = nop


legacy = SimpleNamespace(AtlasObjectBoundSearch=LegacyCarrier, Parent=LegacyCarrier,
    SourceAncestor=LegacyCarrier, InheritedSource366=InheritedSourceFixture,
    DirectQuestionSearch=RawFixture, ExternalSourceCards=ExternalFixture,
    DeterministicTextIndex=IndexFixture, LOCAL_FILESYSTEM_GUARD=None,
    NATIVE_METHODS=('_verify', '_contract_digest', 'bind', 'translate', 'plan', 'execute'))
for name in ('_physical_pins', 'verify_revision', 'verify_previous_revision',
             'verify365_revision', 'verify366_revision', 'verify_services',
             'service_invariants', 'previous_extension_pins', 'continuation_extension_pins',
             'extension_pins', 'service_pins', 'native_engine', 'catalogue',
             '_validate_mechanism_inventory'):
    setattr(legacy, name, nop)
snapshot_parent = SimpleNamespace(VerifiedPinSnapshot=SnapshotCarrier,
    FilesystemThreatGuard=FilesystemGuardCarrier, signature=nop, traced_binding=nop,
    os=os, stat=stat, Path=Path)
planned_helper = SimpleNamespace(BatchPlannedSnapshot=SnapshotCarrier,
    LexicalPlan=SnapshotCarrier, LexicalShape=SnapshotCarrier,
    lexical_plan=nop, Binding=object, RouteNode=object,
    VerifiedPinSnapshot=SnapshotCarrier, traced_binding=nop, signature=nop,
    os=os, stat=stat, Path=Path)
current_source = SimpleNamespace(Source=SourceCarrier, FamilyPortfolio=object,
    **{n: source_ns[n] for n in ('activation', 'code_identity', '_binding_identity',
                               'operation_contract', 'federation_contract')})
backend_ns = dict(deepcopy=deepcopy, json=json, RLock=RLock, MappingProxyType=MappingProxyType,
    legacy=legacy, snapshot_parent=snapshot_parent, planned_helper=planned_helper,
    current_source=current_source, SnapshotRejected=ValueError,
    continuation_verify_extension=nop, continuation_extension_pins=nop,
    EXTENSION_PATH='extension368', EXTENSION_SHA='fixture-sha',
    BACKEND_PATH='backend368', HELPER_PATH='helper368',
    CONFIG_PATH='config368', MANUAL_PATH='manual368', CURRENT={'fixture': '368'})
exec(extract('runtime-review-fixed-backend-v2.py', ['_code_identity', '_current_source_contract',
    '_callback_contract', '_legacy_dependency_contract', '_dependency_contract', '_helper_contract']), backend_ns)
backend_ns['verify_revision'] = nop
parsed = ast.parse((BASE / 'runtime-review-fixed-backend-v2.py').read_text())
class_tree = next(n for n in parsed.body if isinstance(n, ast.ClassDef))
exec(compile(ast.fix_missing_locations(ast.Module(body=[class_tree], type_ignores=[])),
             '<synthetic corrected backend class>', 'exec'), backend_ns)
OwnerCarrier = backend_ns['AtlasObjectBoundSearch']


def make_fixture():
    owner = object.__new__(OwnerCarrier)
    owner._verification_lock = RLock()
    owner._failed = False
    owner._initializing = False
    owner._planned_snapshot_sealed = True
    owner._snapshot = SnapshotCarrier()
    owner._sealed_planned_snapshot = owner._snapshot
    owner._sealed_planned_snapshot_plan = owner._snapshot._lexical_plan
    owner.native = NativeCarrier()
    owner.fixture_bad_metadata = False
    owner._construction_source_contract = backend_ns['_current_source_contract']()
    owner._construction_dependencies = backend_ns['_dependency_contract']()
    owner._construction_owner_functions = owner._owner_functions()
    source = object.__new__(SourceCarrier)
    source.parent = InheritedSourceFixture()
    source.owner = owner
    source.external = ExternalFixture('external368')
    source.mechanism_inventory = {'contracts': []}
    source.mechanisms = IndexFixture()
    source.family_portfolio = object()
    source._sealed_activation = source_ns['activation']()
    source._sealed_objects = (source.parent, owner, source.external,
        source.external.inventory, source.external.index, source.mechanism_inventory,
        source.mechanisms, source.family_portfolio)
    source._sealed_helpers = tuple(source_ns['code_identity'](fn) for fn in (
        source_ns['digest'], source_ns['_index_identity'], source_ns['question_context'],
        source_ns['activation'], source_ns['code_identity'], source_ns['_binding_identity'],
        source_ns['operation_contract'], source_ns['federation_contract'],
        source_ns['legacy']._validate_mechanism_inventory))
    source._sealed_operations = tuple(source_ns['code_identity'](fn) for fn in
        (source.query, source.verify_extra, source._verify_extra, source._extra_data,
         source.external.query, source.external.index.search, source.mechanisms.search))
    source._sealed_external_path = source.external.path
    source._sealed_owner_operations = tuple(source_ns['operation_contract'](fn) for fn in
        (owner.verify, owner._full_verify, owner._runtime_invariants))
    source._sealed_federation = source_ns['federation_contract'](source.parent)
    source._sealed_extra_data = source._extra_data()
    owner._current365_source = source
    owner._capture_runtime_contract()
    owner._snapshot.runtime = owner._runtime_invariants
    owner.verify()
    return owner


tests = []


def expect_permanent(name, mutate, restore):
    fixture = make_fixture()
    token = mutate(fixture)
    try:
        fixture.verify()
    except ValueError as error:
        first = str(error)
    else:
        raise AssertionError('changed dependency was accepted: ' + name)
    assert fixture._failed and fixture._snapshot._poisoned
    restore(fixture, token)
    try:
        fixture.verify()
    except ValueError as error:
        restored = str(error)
    else:
        raise AssertionError('restoration healed fixture: ' + name)
    assert fixture._failed and fixture._snapshot._poisoned
    tests.append(dict(name=name, status='PASS-isolated-rejection-and-permanent-poison',
                      initial_reason=first, restored_reason=restored))


def replace_attr(obj, name, value):
    previous = getattr(obj, name)
    setattr(obj, name, value)
    return previous


expect_permanent('legacy_runtime_guard_replacement',
    lambda f: replace_attr(LegacyCarrier, '_runtime_invariants', nop),
    lambda f, t: setattr(LegacyCarrier, '_runtime_invariants', t))
expect_permanent('legacy_same_function_code_mutation',
    lambda f: replace_attr(LegacyCarrier._runtime_invariants, '__code__', nop.__code__),
    lambda f, t: setattr(LegacyCarrier._runtime_invariants, '__code__', t))
expect_permanent('snapshot_check_replacement_before_dispatch',
    lambda f: replace_attr(SnapshotCarrier, 'check', nop),
    lambda f, t: setattr(SnapshotCarrier, 'check', t))
expect_permanent('snapshot_stable_hash_replacement',
    lambda f: replace_attr(SnapshotCarrier, '_stable_hash', nop),
    lambda f, t: setattr(SnapshotCarrier, '_stable_hash', t))
expect_permanent('filesystem_guard_require_replacement',
    lambda f: replace_attr(FilesystemGuardCarrier, 'require', nop),
    lambda f, t: setattr(FilesystemGuardCarrier, 'require', t))
expect_permanent('legacy_class_binding_replacement',
    lambda f: replace_attr(legacy, 'AtlasObjectBoundSearch', type('ChangedLegacy', (LegacyCarrier,), {})),
    lambda f, t: setattr(legacy, 'AtlasObjectBoundSearch', t))
expect_permanent('legacy_public_verify_replacement',
    lambda f: replace_attr(LegacyCarrier, 'verify', nop),
    lambda f, t: setattr(LegacyCarrier, 'verify', t))
expect_permanent('legacy_source_property_replacement',
    lambda f: replace_attr(LegacyCarrier, 'source', property(nop)),
    lambda f, t: setattr(LegacyCarrier, 'source', t))
expect_permanent('external_inventory_path',
    lambda f: replace_attr(f._current365_source.external, 'path', 'unreviewed'),
    lambda f, t: setattr(f._current365_source.external, 'path', t))
expect_permanent('inherited366_inventory_auto_promotion',
    lambda f: f._current365_source.parent.external.inventory.update(automatic_promotions=1),
    lambda f, t: f._current365_source.parent.external.inventory.update(automatic_promotions=0))
expect_permanent('inherited366_posting_mutation',
    lambda f: f._current365_source.parent.external.index.postings['fixture'].add('foreign'),
    lambda f, t: f._current365_source.parent.external.index.postings['fixture'].remove('foreign'))
expect_permanent('current_Source_query_code_mutation',
    lambda f: replace_attr(SourceCarrier.query, '__code__', nop.__code__),
    lambda f, t: setattr(SourceCarrier.query, '__code__', t))
expect_permanent('Source_delegation_code_mutation',
    lambda f: replace_attr(SourceCarrier.__getattr__, '__code__', nop.__code__),
    lambda f, t: setattr(SourceCarrier.__getattr__, '__code__', t))
expect_permanent('selected_legacy_helper_binding',
    lambda f: replace_attr(legacy, 'service_invariants', lambda: None),
    lambda f, t: setattr(legacy, 'service_invariants', t))
expect_permanent('native_operation_same_function_code_mutation',
    lambda f: replace_attr(NativeCarrier._verify, '__code__', (lambda: 1).__code__),
    lambda f, t: setattr(NativeCarrier._verify, '__code__', t))

cli_ns = dict(Path=Path, re=re, DATA_KEYS={'atlas', 'grammar', 'coordinates', 'registry'},
    CURRENT368_BACKEND='theory368_live_search_current',
    CURRENT368_DATA=dict(atlas='atlas-deltas/theory368/atlas/manifest.json',
        grammar='atlas-deltas/theory368/grammar-manifest.json',
        coordinates='theory368-coordinate-delta.json',
        registry='adjudication/theory267/operational-records-v1.jsonl.gz'))
exec(extract('runtime-review-fixed-cli-v1.py', ['validate_backend_data_pairing']), cli_ns)
pair = cli_ns['validate_backend_data_pairing']
current = deepcopy(cli_ns['CURRENT368_DATA'])
pair('theory368_live_search_current', current)
stale = {k: v.replace('theory368', 'theory367') for k, v in current.items()}
for bad in (stale, dict(current, atlas=True), dict(current, atlas=Path(current['atlas'])), {}):
    try:
        pair('theory368_live_search_current', bad)
    except ValueError:
        continue
    raise AssertionError('invalid368 CLI pairing accepted')
pair('theory367_live_search_current', stale)
tests.append(dict(name='all_route_current368_CLI_pairing', status='PASS-isolated',
    invalid_pairs_rejected=4, explicit_historical367_retained=True))

receipt = dict(schema='Theory368CorrectedInactiveRuntimeIsolatedTests-v1',
    status='PASS-isolated-only', tests=tests, tests_count=len(tests),
    Source_imports=0, actual_Source_instances=0, actual_search_owner_instances=0,
    synthetic_carriers_only=True, native_calls=0, automatic_promotions=0,
    installed_or_promoted=False,
    inputs=[dict(path=str(BASE/f), sha256=sha256((BASE/f).read_bytes()).hexdigest()) for f in
        ('runtime-review-fixed-expected-goals-v1.json', 'runtime-review-fixed-backend-v2.py',
         'runtime-review-fixed-source-v1.py', 'runtime-review-fixed-cli-v1.py')],
    code=dict(path=str(Path(__file__)), sha256=sha256(Path(__file__).read_bytes()).hexdigest()),
    limitations=['Synthetic extracted functions do not validate a fully initialized actual owner.',
                 'Root must materialize/pin actual368 inputs and run fresh actual owner controls.',
                 'Trusted entry/core checker and process/kernel remain explicit assumptions.'])
p = BASE / 'runtime-review-fixed-isolated-tests-receipt-v1.json'
p.write_text(json.dumps(receipt, indent=2, sort_keys=True)+'\n')
print(json.dumps(receipt, indent=2, sort_keys=True))
