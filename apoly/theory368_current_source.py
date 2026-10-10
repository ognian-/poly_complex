"""INACTIVE draft of explicit current368 advisory Source; no native additions.

Built before the new owner's capture, directly over the same inherited366/358
federation. It does not mutate or replace an initialized historical Source.
"""
from copy import deepcopy
import json
from types import MappingProxyType

import theory367_live_search_current as legacy
from theory368_source import FamilyPortfolio, digest, _index_identity
from continuation_search_extension import question_context
from theory257_adjudication import ROOT

CONTEXT_PATH='theory368-question-context-v1.json'
EXTERNAL_PATH='theory368-external-sourcecards-v1.json'
MECHANISM_PATH='theory368-mechanism-contracts-v1.json'
ADJUDICATION_PATH='theory368-commitment-adjudication-v1.json'
SOURCE_CONTEXT_PATH='theory368-source-context-manifest-v1.json'
MAIN_PATH='theory368-main-integration.md'
PUBLICATION_PATH='theory368-publication.json'
SUPPLEMENT_PATH='theory368-source-reopening-supplement-v2.json'


def code_identity(function):
    function = getattr(function, '__func__', function)
    return function, getattr(function, '__code__', None)


def activation():
    return (CONTEXT_PATH, EXTERNAL_PATH, MECHANISM_PATH, ADJUDICATION_PATH,
            SOURCE_CONTEXT_PATH, MAIN_PATH, PUBLICATION_PATH, SUPPLEMENT_PATH)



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


class Source:
    def __init__(self, parent, owner):
        self.parent = parent
        self.owner = owner
        self.external = legacy.ExternalSourceCards(EXTERNAL_PATH)
        inventory = json.loads((ROOT / MECHANISM_PATH).read_text())
        legacy._validate_mechanism_inventory(inventory)
        self.mechanism_inventory = inventory
        self.mechanisms = legacy.DeterministicTextIndex(inventory['contracts'], concepts=True)
        self.family_portfolio = FamilyPortfolio(owner._eager.metadata)
        self._sealed_activation = activation()
        self._sealed_objects = (self.parent, self.owner, self.external, self.external.inventory,
                               self.external.index, self.mechanism_inventory, self.mechanisms,
                               self.family_portfolio)
        self._sealed_helpers = tuple(code_identity(fn) for fn in
                                    (digest, _index_identity, question_context, activation,
                                      code_identity, _binding_identity, operation_contract,
                                      federation_contract, legacy._validate_mechanism_inventory))
        self._sealed_operations = tuple(code_identity(fn) for fn in
                                       (self.query, self.verify_extra, self._verify_extra, self._extra_data,
                                         self.external.query, self.external.index.search,
                                        self.mechanisms.search))
        self._sealed_external_path = self.external.path
        if type(self._sealed_external_path) is not str or self._sealed_external_path != EXTERNAL_PATH:
            raise ValueError('literal current selected-source inventory path required')
        self._sealed_owner_operations = tuple(operation_contract(fn) for fn in
                                             (owner.verify, owner._full_verify,
                                              owner._runtime_invariants))
        self._sealed_federation = federation_contract(self.parent)
        self._sealed_extra_data = self._extra_data()

    def __getattr__(self, name):
        return getattr(self.parent, name)

    def _extra_data(self):
        return (digest(self.external.inventory), _index_identity(self.external.index),
                digest(self.mechanism_inventory), _index_identity(self.mechanisms),
                digest([(row[0], row[1], row[2]) for row in
                        legacy.INHERITED_NATIVE_SPECS + legacy.NEW_NATIVE_SPECS]))

    def verify_extra(self):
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
        objects = (self.parent, self.owner, self.external, self.external.inventory,
                   self.external.index, self.mechanism_inventory, self.mechanisms,
                   self.family_portfolio)
        if activation() != self._sealed_activation or any(a is not b for a, b in zip(objects, self._sealed_objects)):
            raise ValueError('current368 source activation or inventory object changed')
        if tuple(code_identity(fn) for fn in
                 (digest, _index_identity, question_context, activation,
                   code_identity, _binding_identity, operation_contract,
                   federation_contract, legacy._validate_mechanism_inventory)) != self._sealed_helpers:
            raise ValueError('current368 source helper or code changed')
        if tuple(code_identity(fn) for fn in
                 (self.query, self.verify_extra, self._verify_extra, self._extra_data, self.external.query,
                  self.external.index.search, self.mechanisms.search)) != self._sealed_operations:
            raise ValueError('current368 source operation or code changed')
        if self.external.path != self._sealed_external_path:
            raise ValueError('current selected-source inventory address changed')
        if tuple(operation_contract(fn) for fn in (self.owner.verify, self.owner._full_verify,
                                                    self.owner._runtime_invariants)) != self._sealed_owner_operations:
            raise ValueError('current owner guard operation or consumed binding changed')
        if federation_contract(self.parent) != self._sealed_federation:
            raise ValueError('inherited Source delegation or selected inventory changed')
        if self._extra_data() != self._sealed_extra_data:
            raise ValueError('current368 source inventory, index or literal port metadata changed')

    def query(self, question, *, limit=4, **intent):
        with self.owner._verification_lock:
            self.verify_extra()
            self.owner.verify()
            try:
                raw = deepcopy(self.parent.query(question, limit=limit, **intent))
                result = deepcopy(raw)
                result['raw_source_result'] = raw
                result['reviewed_metadata_families'] = self.family_portfolio.query(question, limit)
                result['retained_question_context'] = question_context(CONTEXT_PATH, question)
                # Separate exact-only pending context; the existing63-row field is unchanged.
                supplement = json.loads((ROOT / SUPPLEMENT_PATH).read_text())
                if (supplement.get('schema') != 'Theory368RootSourceReopeningSupplement-v2'
                        or supplement.get('adjudicated_by') != 'root'
                        or supplement.get('automatic_promotions') != 0):
                    raise ValueError('literal root-reviewed zero-promotion supplement required')
                supplemental_questions = supplement['questions']
                if (type(supplemental_questions) is not list
                        or len(supplemental_questions) != 4
                        or any(q.get('authority_class') != 'pending-research-question'
                               or q.get('automatic_promotions') != 0
                               or q.get('semantic_executable') is not False
                               or q.get('full_parent_closed') is not False
                               or q.get('new_native_ports') != 0
                               for q in supplemental_questions)):
                    raise ValueError('exact four pending nonnative supplemental questions required')
                result['retained_supplemental_question_context'] = dict(
                    authority='root-reviewed pending source/receiver reopening context; no inferred native input',
                    automatic_promotions=0, semantic_executable=False,
                    questions=deepcopy([
                        q for q in supplemental_questions
                        if q['question'] == question
                        or q['id'] == question
                        or any(b['original_question'] == question
                               for b in q['parent_bindings'])]),
                    supplement=SUPPLEMENT_PATH,
                    matching='exact supplemental question body, exact supplemental question ID, or exact original bound parent question')
                result['current_root_adjudication'] = ADJUDICATION_PATH
                result['current_source_context_manifest'] = SOURCE_CONTEXT_PATH
                result['reviewed_external_source_candidates'] = self.external.query(question, limit)
                result['reviewed_portable_native_contracts'] = dict(
                    manifest=MECHANISM_PATH, automatic_promotions=0,
                    automatic_receiver_adapter=False, proposal_service_extension=False,
                    full_contract_inventory=deepcopy(self.mechanism_inventory),
                    advisory_mechanism_candidates=self.mechanisms.search(question, limit),
                    semantic_execution=False, written_recipes_are_native_ports=False)
                result['reviewed_literal_finite_ports'] = dict(
                    contract='theory367-operational-contract-v2.json',
                    ports=[dict(name=row[0], input_sort=row[1], output_sort=row[2])
                           for row in legacy.NEW_NATIVE_SPECS],
                    inherited_version=367, new_native_rules=0,
                    input_inferred_from_question=False, SourceCard_cast=False,
                    automatic_promotions=0)
                result['continuation_authority_boundary'] = dict(
                    main_integration=MAIN_PATH, publication=PUBLICATION_PATH,
                    inherited_native_rules_unchanged=True, inherited_native_rules=427,
                    inherited_native_interfaces=439, new_native_rules=0,
                    new_native_interfaces=0, native_rules=427, native_interfaces=439,
                    finite_arithmetic_only=True,
                    explicit_literal_native_ports=[row[0] for row in
                        legacy.INHERITED_NATIVE_SPECS + legacy.NEW_NATIVE_SPECS],
                    native_input_inferred=False, analytic_proofs_executed=False,
                    written_recipes_are_native_ports=False, automatic_promotions=0,
                    in_memory_guard_scope='current inventories, immediate/delegated selected inventories and query/delegation callables; canonical corpus files retain inherited pin guards',
                    arbitrary_heap_or_external_service_integrity_claimed=False)
            finally:
                self.owner.verify()
            return result
