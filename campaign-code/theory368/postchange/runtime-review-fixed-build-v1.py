"""Append-only corrected inactive drafts; never imports a Source module."""
from pathlib import Path
import ast
import hashlib
import json

BASE = Path(__file__).resolve().parent


def replace(text, old, new):
    assert text.count(old) == 1, (old[:100], text.count(old))
    return text.replace(old, new, 1)


source = (BASE / 'runtime-draft-source-v1.py').read_text()
source = replace(source, 'import json\n', 'import json\nfrom types import MappingProxyType\n')
utilities = '''
def _binding_identity(value):
    """Finite value/code snapshot; module objects are explicitly bounded below.

    This seals consumed direct globals and closure/default values. It is not
    an arbitrary Python heap or external-service integrity claim.
    """
    if value is None or type(value) in (str, int, bool, float):
        return ('literal', type(value), value)
    if type(value) in (tuple, list):
        return (type(value), tuple(_binding_identity(v) for v in value))
    if type(value) in (set, frozenset):
        return (type(value), frozenset(_binding_identity(v) for v in value))
    if type(value) is dict or isinstance(value, MappingProxyType):
        return (type(value), tuple((_binding_identity(k), _binding_identity(v))
                                  for k, v in value.items()))
    function = getattr(value, '__func__', value)
    if hasattr(function, '__code__'):
        return ('callable', function, function.__code__)
    return ('object', value)


def operation_contract(function):
    function = getattr(function, '__func__', function)
    code = getattr(function, '__code__', None)
    namespace = getattr(function, '__globals__', {})
    consumed = () if code is None else tuple(
        (name, _binding_identity(namespace[name]))
        for name in sorted(set(code.co_names)) if name in namespace)
    closure = tuple(_binding_identity(cell.cell_contents)
                    for cell in (getattr(function, '__closure__', None) or ()))
    return (code_identity(function), consumed, closure,
            _binding_identity(getattr(function, '__defaults__', None)),
            _binding_identity(getattr(function, '__kwdefaults__', None)))


def federation_contract(parent):
    """Seal actual parent links and selected inventories in the finite chain.

    Each query/delegation operation and its consumed direct globals is sealed.
    This covers the selected366 source/mechanism inventories and their indexes.
    Live SQLite transactions, external literature services, and the entire
    Python heap are not claimed to be cryptographically sealed by this tuple.
    Canonical corpus file pins and inherited service guards remain separate.
    """
    rows = []
    seen = set()
    node = parent
    while node is not None:
        if id(node) in seen or len(rows) >= 64:
            raise ValueError('cyclic or unbounded inherited Source chain')
        seen.add(id(node))
        fields = vars(node)
        operations = tuple((name, operation_contract(getattr(node, name)))
                           for name in ('query', '__getattr__')
                           if hasattr(type(node), name) or name in fields)
        external = fields.get('external')
        selected = None if external is None else (
            external, external.path, external.inventory, external.index,
            digest(external.inventory), _index_identity(external.index),
            operation_contract(external.query),
            operation_contract(external.index.search))
        inventory = fields.get('mechanism_inventory')
        index = fields.get('mechanisms')
        mechanisms = None if inventory is None else (
            inventory, index, digest(inventory), _index_identity(index),
            operation_contract(index.search))
        next_parent = fields.get('parent')
        rows.append((node, type(node), next_parent, fields.get('owner'),
                     operations, selected, mechanisms))
        node = next_parent
    return tuple(rows)


'''
source = replace(source, '\n\nclass Source:', '\n\n' + utilities + 'class Source:')
source = replace(source, '(digest, _index_identity, question_context, activation,\n                                     code_identity, legacy._validate_mechanism_inventory)',
                 '(digest, _index_identity, question_context, activation,\n                                      code_identity, _binding_identity, operation_contract,\n                                      federation_contract, legacy._validate_mechanism_inventory)')
source = replace(source, '(self.query, self.verify_extra, self._extra_data,\n                                        self.external.query, self.external.index.search,',
                 '(self.query, self.verify_extra, self._verify_extra, self._extra_data,\n                                         self.external.query, self.external.index.search,')
source = replace(source, '        self._sealed_extra_data = self._extra_data()\n',
                 '''        self._sealed_external_path = self.external.path
        if type(self._sealed_external_path) is not str or self._sealed_external_path != EXTERNAL_PATH:
            raise ValueError('literal current selected-source inventory path required')
        self._sealed_owner_operations = tuple(operation_contract(fn) for fn in
                                             (owner.verify, owner._full_verify,
                                              owner._runtime_invariants))
        self._sealed_federation = federation_contract(self.parent)
        self._sealed_extra_data = self._extra_data()
''')
source = replace(source, '    def verify_extra(self):\n        objects =', '''    def verify_extra(self):
        try:
            if getattr(self.owner, '_failed', False):
                raise ValueError('failed current Source owner; complete initialization required')
            self._verify_extra()
        except BaseException:
            self.owner._failed = True
            snapshot = getattr(self.owner, '_snapshot', None)
            if snapshot is not None:
                snapshot._poisoned = True
            raise

    def _verify_extra(self):
        objects =''')
source = replace(source, '(digest, _index_identity, question_context, activation,\n                  code_identity, legacy._validate_mechanism_inventory)',
                 '(digest, _index_identity, question_context, activation,\n                   code_identity, _binding_identity, operation_contract,\n                   federation_contract, legacy._validate_mechanism_inventory)')
source = replace(source, '(self.query, self.verify_extra, self._extra_data, self.external.query,',
                 '(self.query, self.verify_extra, self._verify_extra, self._extra_data, self.external.query,')
source = replace(source, '        if self._extra_data() != self._sealed_extra_data:', '''        if self.external.path != self._sealed_external_path:
            raise ValueError('current selected-source inventory address changed')
        if tuple(operation_contract(fn) for fn in (self.owner.verify, self.owner._full_verify,
                                                    self.owner._runtime_invariants)) != self._sealed_owner_operations:
            raise ValueError('current owner guard operation or consumed binding changed')
        if federation_contract(self.parent) != self._sealed_federation:
            raise ValueError('inherited Source delegation or selected inventory changed')
        if self._extra_data() != self._sealed_extra_data:''')
source = replace(source, '        with self.owner._verification_lock:\n            self.owner.verify()',
                 '        with self.owner._verification_lock:\n            self.verify_extra()\n            self.owner.verify()')
source = replace(source, '                    written_recipes_are_native_ports=False, automatic_promotions=0)',
                 '''                    written_recipes_are_native_ports=False, automatic_promotions=0,
                    in_memory_guard_scope='current inventories, immediate/delegated selected inventories and query/delegation callables; canonical corpus files retain inherited pin guards',
                    arbitrary_heap_or_external_service_integrity_claimed=False)''')

backend = (BASE / 'runtime-draft-backend-v3.py').read_text()
backend = replace(backend, 'import theory368_current_source as current_source\n',
                  'import theory368_current_source as current_source\nimport verified_pin_snapshot as snapshot_parent\n')
backend = replace(backend, '            _code_identity(current_source.Source._extra_data),\n',
                  '''            _code_identity(current_source.Source._extra_data),
            _code_identity(current_source.Source._verify_extra),
            _code_identity(current_source.Source.__getattr__),
            _code_identity(current_source._binding_identity),
            _code_identity(current_source.operation_contract),
            _code_identity(current_source.federation_contract),
''')
backend = replace(backend, 'def _helper_contract():', '''def _callback_contract(function):
    return current_source.operation_contract(function)


def _legacy_dependency_contract():
    method_names = ('__init__', '_full_verify', '_capture_runtime_contract',
                    '_runtime_invariants', 'verify', 'source', 'source_proposals',
                    'close', 'interfaces', 'propose', 'run')
    classes = tuple(dict.fromkeys(
        legacy.AtlasObjectBoundSearch.__mro__ + legacy.Parent.__mro__
        + legacy.SourceAncestor.__mro__))
    methods = []
    for cls in classes:
        for name in method_names:
            operation = vars(cls).get(name)
            if isinstance(operation, property):
                operation = operation.fget
            if operation is not None:
                methods.append((cls, name, _callback_contract(operation)))
    functions = tuple((name, _callback_contract(getattr(legacy, name))) for name in (
        '_physical_pins', 'verify_revision', 'verify_previous_revision',
        'verify365_revision', 'verify366_revision', 'verify_services',
        'service_invariants', 'previous_extension_pins', 'continuation_extension_pins',
        'extension_pins', 'service_pins', 'native_engine', 'catalogue',
        '_validate_mechanism_inventory'))
    return (legacy, legacy.AtlasObjectBoundSearch, legacy.Parent,
            legacy.SourceAncestor, legacy.InheritedSource366,
            legacy.DirectQuestionSearch, legacy.ExternalSourceCards,
            legacy.DeterministicTextIndex, classes, tuple(methods), functions,
            _callback_contract(continuation_verify_extension),
            _callback_contract(continuation_extension_pins))


def _dependency_contract():
    return (_legacy_dependency_contract(), _helper_contract())


def _helper_contract():''')
backend = replace(backend, '        _code_identity(planned_helper.signature),\n', '''        _code_identity(planned_helper.signature),
        snapshot_parent, snapshot_parent.VerifiedPinSnapshot,
        snapshot_parent.FilesystemThreatGuard,
        tuple((name, _callback_contract(getattr(snapshot_parent.VerifiedPinSnapshot, name)))
              for name in ('__init__', 'check', '_stable_hash', '_guard_call',
                           '_after_chunk', '_batch')),
        _callback_contract(snapshot_parent.FilesystemThreatGuard.require),
        _callback_contract(snapshot_parent.signature),
        _callback_contract(snapshot_parent.traced_binding),
        tuple((module, module.os, module.stat, module.Path,
               tuple((name, getattr(module.os, name)) for name in
                     ('lstat', 'readlink', 'open', 'fstat', 'read', 'close')),
               tuple((name, getattr(module.stat, name)) for name in
                     ('S_ISREG', 'S_ISDIR', 'S_ISLNK')))
              for module in (planned_helper, snapshot_parent)),
''')
backend = replace(backend, '        verify_revision()\n        try:', '''        self._construction_source_contract = _current_source_contract()
        self._construction_dependencies = _dependency_contract()
        self._construction_owner_functions = self._owner_functions()
        verify_revision()
        try:''')
backend = replace(backend, '    def _full_verify(self):\n        legacy.AtlasObjectBoundSearch._full_verify(self)',
                  '    def _full_verify(self):\n        self._runtime_dependency_invariants()\n        legacy.AtlasObjectBoundSearch._full_verify(self)')
backend = replace(backend, '    def _capture_runtime_contract(self):\n        legacy.AtlasObjectBoundSearch._capture_runtime_contract(self)',
                  '    def _capture_runtime_contract(self):\n        self._runtime_dependency_invariants()\n        legacy.AtlasObjectBoundSearch._capture_runtime_contract(self)')
backend = replace(backend, '        self._sealed_planned_owner_class = type(self)\n',
                  '''        self._sealed_current_native_operations = tuple(_callback_contract(getattr(self.native, name))
                                                       for name in legacy.NATIVE_METHODS)
        self._sealed_current_native_rules = tuple((name, _callback_contract(rule.fn))
                                                   for name, rule in self.native._rules.items())
        self._sealed_planned_owner_class = type(self)
''')
old = '''        self._sealed_planned_owner_functions = tuple(_code_identity(fn) for fn in (
            type(self).__init__, type(self)._full_verify,
            type(self)._capture_runtime_contract, type(self)._runtime_invariants,
            verify_revision, _helper_contract, _code_identity, _current_source_contract,
        ))'''
backend = replace(backend, old, '        self._sealed_planned_owner_functions = self._owner_functions()')
backend = replace(backend, '    def _runtime_invariants(self):\n', '''    def _owner_functions(self):
        return tuple(_code_identity(fn) for fn in (
            type(self).__init__, type(self)._full_verify,
            type(self)._capture_runtime_contract, type(self)._runtime_invariants,
            type(self).verify, type(self)._runtime_dependency_invariants,
            type(self)._owner_functions,
            verify_revision, _helper_contract, _code_identity, _current_source_contract,
            _callback_contract, _legacy_dependency_contract, _dependency_contract,
        ))

    def _runtime_dependency_invariants(self):
        # These checks run before dispatch to any inherited guard or verifier.
        if self._owner_functions() != self._construction_owner_functions:
            raise SnapshotRejected('current owner guard or dependency checker changed')
        if _current_source_contract() != self._construction_source_contract:
            raise SnapshotRejected('current Source/helper class binding or code changed')
        if _dependency_contract() != self._construction_dependencies:
            raise SnapshotRejected('inherited guard/helper binding, code or consumed global changed')

    def verify(self):
        with self._verification_lock:
            if self._failed:
                raise SnapshotRejected('failed current owner; complete initialization required')
            try:
                self._runtime_dependency_invariants()
                return legacy.AtlasObjectBoundSearch.verify(self)
            except BaseException:
                self._failed = True
                snapshot = getattr(self, '_snapshot', None)
                if snapshot is not None:
                    snapshot._poisoned = True
                raise

    def _runtime_invariants(self):
        self._runtime_dependency_invariants()
''')
old = '''                or tuple(_code_identity(fn) for fn in (
                    type(self).__init__, type(self)._full_verify,
                    type(self)._capture_runtime_contract, type(self)._runtime_invariants,
                    verify_revision, _helper_contract, _code_identity, _current_source_contract,
                )) != self._sealed_planned_owner_functions):'''
backend = replace(backend, old, '                or self._owner_functions() != self._sealed_planned_owner_functions):')
backend += '''
        if (tuple(_callback_contract(getattr(self.native, name)) for name in legacy.NATIVE_METHODS)
                != self._sealed_current_native_operations
                or tuple((name, _callback_contract(rule.fn)) for name, rule in self.native._rules.items())
                != self._sealed_current_native_rules):
            raise SnapshotRejected('native operation or receiver code/global contract changed')
'''

cli = (BASE / 'runtime-draft-cli-v1.py').read_text()
cli = replace(cli, "DATA_KEYS={'atlas','grammar','coordinates','registry'}\n", '''DATA_KEYS={'atlas','grammar','coordinates','registry'}
CURRENT368_BACKEND='theory368_live_search_current'
CURRENT368_DATA=dict(atlas='atlas-deltas/theory368/atlas/manifest.json',
                    grammar='atlas-deltas/theory368/grammar-manifest.json',
                    coordinates='theory368-coordinate-delta.json',
                    registry='adjudication/theory267/operational-records-v1.jsonl.gz')


def validate_backend_data_pairing(backend, data):
    if (backend == CURRENT368_BACKEND
            and (type(data) is not dict or set(data) != DATA_KEYS
                 or any(type(data[key]) is not str or data[key] != CURRENT368_DATA[key]
                        for key in CURRENT368_DATA))):
        raise ValueError('current368 backend requires exact literal current368 data on every CLI route')
    # Explicit versioned historical configurations retain their own operators.
    # This does not assert every historical module declares one unique view.
''')
cli = replace(cli, "    if type(data) is not dict or set(data)!=DATA_KEYS:raise ValueError('data requires atlas/grammar/coordinates/registry only')\n",
                  "    if type(data) is not dict or set(data)!=DATA_KEYS:raise ValueError('data requires atlas/grammar/coordinates/registry only')\n    validate_backend_data_pairing(backend, data)\n")

outputs = {'runtime-review-fixed-source-v1.py': source,
           'runtime-review-fixed-backend-v1.py': backend,
           'runtime-review-fixed-cli-v1.py': cli}
refs = []
for name, content in outputs.items():
    p = BASE / name
    assert not p.exists(), 'Preserve earlier corrected drafts'
    ast.parse(content, filename=name)
    p.write_text(content)
    refs.append(dict(path=str(p), bytes=p.stat().st_size,
                     sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
receipt = dict(schema='Theory368InactiveCorrectedRuntimeDraftGeneration-v1',
               status='generated-not-imported-or-installed', files=refs,
               Source_imports=0, Source_instances=0, native_calls=0,
               automatic_promotions=0, root_only_activation=True)
p = BASE / 'runtime-review-fixed-generation-receipt-v1.json'
p.write_text(json.dumps(receipt, indent=2, sort_keys=True) + '\n')
print(json.dumps(receipt, indent=2))
