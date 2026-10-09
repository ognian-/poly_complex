"""Isolated exact historical frame and staged-construction controls.

Extract reviewed definitions into a private fixture namespace. No imported
historical module, hash function, native engine or service global is mutated.
No real repository source query or mathematical receiver is called.
"""
import ast
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import RLock
from types import MappingProxyType, SimpleNamespace
import sys

BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[2]
sys.path.insert(0, str(ROOT / 'apoly'))
from verified_pin_snapshot import (
    FilesystemThreatGuard, SnapshotRejected, VerifiedPinSnapshot)


def sha(path):
    return sha256(path.read_bytes()).hexdigest()


def definitions(path, names, namespace):
    tree = ast.parse(path.read_text())
    selected = [node for node in tree.body
                if isinstance(node, (ast.ClassDef, ast.FunctionDef)) and node.name in names]
    assert {node.name for node in selected} == set(names)
    exec(compile(ast.Module(body=selected, type_ignores=[]), str(path), 'exec'), namespace)


checks = []


def passed(name, **details):
    checks.append(dict(name=name, status='PASS', **details))


backend = ROOT / 'apoly/theory363_live_search_current.py'
historical = ROOT / 'apoly/theory361_live_search_current.py'
question = 'literal fixture question; no actual query'
found = dict(status='advisory-matches', exact_records_guard='fixture only',
             authority='advisory retrieval of root-reviewed literal361 registry; no execution or promotion',
             registry_version='theory361-v1')
context = dict(rows=[dict(question=question)], automatic_promotions=0)
base_result = dict(federation={'preserved': True}, source_versions={'fixture': 'exact'})
old_namespace = dict(deepcopy=deepcopy, clarify=lambda value: value,
                     bindings=lambda *a, **k: deepcopy(found),
                     question_context=lambda value: deepcopy(context))
definitions(historical, ['Source'], old_namespace)
calls = []
old = old_namespace['Source'](
    SimpleNamespace(query=lambda *a, **k: deepcopy(base_result)), lambda: calls.append(True))
old_frame = old.query(question)
new_namespace = dict()
definitions(backend, ['_retained361_frame'], new_namespace)
new_frame = new_namespace['_retained361_frame'](deepcopy(base_result), deepcopy(found), deepcopy(context))
assert old_frame == new_frame
assert json.dumps(old_frame, sort_keys=True).encode() == json.dumps(new_frame, sort_keys=True).encode()
passed('all historical361 source annotation values and serialized frame equal before overlay',
       annotation_fields=sorted(set(new_frame) - set(base_result)), old_bracket_calls=len(calls))

algorithm_calls = []


def fixture_binding_query(value, **kwargs):
    algorithm_calls.append((value, kwargs))
    return dict(status='fixture', original='unchanged')


direct_namespace = dict(algorithm=lambda: SimpleNamespace(query=fixture_binding_query))
definitions(backend, ['_bindings'], direct_namespace)
actual = direct_namespace['_bindings'](question, limit=7, input_sort='DeclaredFixtureInput')
assert algorithm_calls == [(question, dict(limit=7, input_sort='DeclaredFixtureInput'))]
assert actual['registry_version'] == found['registry_version']
assert actual['authority'] == found['authority']
passed('direct existing algorithm call preserves literal intent, limit and historical authority annotations')


class Native:
    def __init__(self):
        self._pins = {}
        self._rules = {str(i): SimpleNamespace(fn=self.receiver) for i in range(420)}
        self._interfaces = {str(i): i for i in range(432)}
        self._rules_digest = 'fixture-contract'
        self.registry = SimpleNamespace(digest='fixture-registry')

    def receiver(self):
        raise AssertionError('fixture receivers never execute')

    def _contract_digest(self):
        return 'fixture-contract'

    def _verify(self):
        raise AssertionError('native verification is outside this fixture')

    bind = receiver
    translate = receiver
    plan = receiver
    execute = receiver


class Parent:
    def __init__(self, *, given, use_catalogue, config):
        self.config = deepcopy(config)
        self._closed = False
        self._eager = None
        self._issued = {}
        self.native = Native()
        self.reading = SimpleNamespace(scopes={'fixture-scope'}, select=lambda *a: dict(
            current_scoped_obligations=[], portfolio=[]))
        self._wrapper_pin = {}
        self._pins = MappingProxyType(dict(fixture_pins))
        self.verify()

    def verify(self):
        events.append('parent-full-SHA')
        assert not self._closed
        for path, expected in self._pins.items():
            if sha(repository / path) != expected:
                raise ValueError('fixture full SHA changed')

    def source_proposals(self, question, scope, limit=8, polarity=None):
        assert self._strict_source_extension is True
        events.append('selected-source-exact-guard')
        self.verify()
        additions = {str(selected): sha(selected)}
        for path, expected in additions.items():
            assert sha(Path(path)) == expected
        self._pins = MappingProxyType({**self._pins, **additions})
        return dict(selected_source_pins=additions)


class Eager:
    def __init__(self, config):
        events.append('eager-materialized')
        self.pins = dict(fixture_pins)
        if missing_eager_pin:
            self.pins[str(missing)] = sha(missing)
        self.closed = False

    def close(self):
        self.closed = True
        events.append('eager-closed')


class FixtureExternal:
    def __init__(self, path):
        self.path = path

    def query(self, question, limit):
        return dict(advisory=True, executable=False, automatic_promotions=0)


with TemporaryDirectory(prefix='theory363-source-frame-') as owned:
    owned = Path(owned)
    repository = owned / 'repo'
    repository.mkdir()
    data = repository / 'data'
    selected = repository / 'selected'
    missing = repository / 'unreviewed-eager'
    external = owned / 'explicitly-authorized-external'
    for path in (data, selected, missing, external):
        path.write_text(path.name + '\n')
    fixture_pins = {str(data): sha(data), str(external): sha(external)}
    events = []
    missing_eager_pin = False
    binding_status = 'advisory-matches'

    def federation_query(question, *, limit):
        events.append('source-federation-query')
        return deepcopy(base_result)

    fixture_namespace = dict(
        Parent=Parent, ROOT=repository, Path=Path, RLock=RLock, deepcopy=deepcopy,
        MappingProxyType=MappingProxyType, SnapshotRejected=SnapshotRejected,
        VerifiedPinSnapshot=VerifiedPinSnapshot,
        EXTENSION_PATH='fixture-extension', EXTENSION_SHA='fixture-authorized-digest',
        BACKEND_PATH='fixture-backend', CONTEXT_PATH='fixture-context', EXTERNAL_PATH='fixture-external',
        CURRENT=dict(fixture=str(data)),
        NATIVE_METHODS=('_verify', '_contract_digest', 'bind', 'translate', 'plan', 'execute'),
        LOCAL_FILESYSTEM_GUARD=FilesystemThreatGuard('isolated fixture only', True, True, True, True),
        verify_revision=lambda: events.append('extension-full-authorization'),
        file_sha=lambda path: sha(path) if path != repository/'apoly/theory273_live_search_current.py' else 'fixture-wrapper-digest',
        checked_path=lambda value: repository/value if not Path(value).is_absolute() and (repository/value).resolve().is_relative_to(repository) else (_ for _ in ()).throw(ValueError('repository-only selection')),
        validate_request=lambda *a: None,
        shared_global_pool=lambda *a: ([], dict(fixture=True)),
        validate_selected_sources=lambda value: {'selected': sha(selected)},
        _bindings=lambda *a, **k: dict(found, status=binding_status),
        _retained361_frame=new_namespace['_retained361_frame'],
        clarify=lambda result: result,
        context361=lambda value: deepcopy(context),
        question_context=lambda path, value: dict(exact_current_question=value, rows=[]),
        extension_pins=lambda *a: dict(fixture_pins), DirectQuestionSearch=Eager,
        SourceAncestor=SimpleNamespace(source=SimpleNamespace(fget=lambda owner: SimpleNamespace(query=federation_query))),
        ExternalSourceCards=FixtureExternal)
    definitions(backend, ['_physical_pins', 'Source', 'AtlasObjectBoundSearch'], fixture_namespace)
    Backend = fixture_namespace['AtlasObjectBoundSearch']
    instance = Backend(use_catalogue=False)
    assert instance.source_materialized if hasattr(instance, 'source_materialized') else instance._eager is not None
    assert instance._snapshot.statistics['initial_sha_reads'] == 2
    assert events.index('parent-full-SHA') < events.index('eager-materialized')
    initial_calls = events.count('parent-full-SHA')
    instance.verify()
    assert events.count('parent-full-SHA') == initial_calls
    passed('entire parent and extension authorization precede eager construction and complete snapshot seal',
           full_parent_calls_before_seal=initial_calls,
           initial_sha_reads=instance._snapshot.statistics['initial_sha_reads'])
    result = instance.source.query(question, input_sort='DeclaredFixtureInput')
    for field in set(new_frame) - {'retained_question_context', 'current_root_adjudication'}:
        assert result[field] == new_frame[field]
    assert result['current_root_adjudication'] == 'theory363-commitment-adjudication-v1.json'
    assert result['reviewed_external_source_candidates']['executable'] is False
    passed('complete new source adapter retains historical frame values then appends current advisory fields')
    binding_status = 'declared-intent-not-visible'
    old_federation_calls = events.count('source-federation-query')
    try:
        instance.source.query(question, input_sort='UnseenFixtureInput')
    except ValueError as error:
        assert str(error) == binding_status
    else:
        raise AssertionError('invisible intent accepted')
    assert events.count('source-federation-query') == old_federation_calls
    binding_status = 'advisory-matches'
    passed('invisible declared intent rejects before source federation')
    instance.source_proposals(question, 'fixture-scope')
    assert instance._strict_source_extension is True
    assert 'selected' in instance._pins
    strict_calls = events.count('parent-full-SHA')
    instance.verify()
    assert events.count('parent-full-SHA') == strict_calls + 1
    assert instance._snapshot.statistics['initial_sha_reads'] == 2
    assert str(external) in instance._pins and instance._pins[str(external)] == sha(external)
    passed('selected repository source expansion succeeds with authorized external prefix in permanent full-SHA mode without resealing')
    # Inherited envelope equality is untouched by this override.
    node = next(node for node in ast.parse(backend.read_text()).body
                if isinstance(node, ast.ClassDef) and node.name == 'AtlasObjectBoundSearch')
    assert not {'propose', 'run', 'interfaces'} & {getattr(n, 'name', '') for n in node.body}
    passed('native proposal, execution and envelope pin methods remain inherited callable implementations')
    bad = Backend(use_catalogue=False)
    bad._pins = MappingProxyType({**bad._pins, str(selected): sha(selected)})
    try:
        bad.verify()
    except SnapshotRejected:
        assert bad._failed
    else:
        raise AssertionError('unreviewed metadata pin expansion accepted')
    bad._pins = bad._sealed_pins
    try:
        bad.verify()
    except SnapshotRejected as error:
        assert 'complete reinitialization' in str(error)
    else:
        raise AssertionError('failed instance silently healed')
    passed('unreviewed pin expansion poisons instance even after map restoration')
    native_bad = Backend(use_catalogue=False)
    native_bad.native.plan = lambda *a: None
    try:
        native_bad.verify()
    except SnapshotRejected:
        assert native_bad._failed
    else:
        raise AssertionError('native callable mutation accepted')
    passed('native operation callable identity mutation rejected')
    missing_eager_pin = True
    try:
        Backend(use_catalogue=False)
    except ValueError as error:
        assert 'source dependency missing or changed' in str(error)
        assert events[-1] == 'eager-closed'
    else:
        raise AssertionError('unsealed eager pin accepted')
    passed('new eager pin rejects before seal and closes staged receiver')

receipt = dict(schema='Theory363IsolatedSourceAdapterControls-v1', status='PASS',
               checks=checks, actual_repository_queries_executed=0,
               mathematical_receivers_executed=False, backend_activated=False,
               imported_historical_modules_mutated=False, automatic_promotions=0,
               code=[dict(path=str(path.relative_to(ROOT)), sha256=sha(path))
                     for path in (backend, historical, ROOT/'apoly/verified_pin_snapshot.py')],
               limits='Private software fixtures establish frame and staging behavior; live current-data/federation/CLI comparison remains a postactivation gate.')
target = BASE / 'source-frame-fixture-receipt-v1.json'
target.write_text(json.dumps(receipt, indent=2, sort_keys=True) + '\n')
print(json.dumps(dict(status='PASS', checks=len(checks), receipt=str(target.relative_to(ROOT)))))
