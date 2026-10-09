"""Prepared Theory366 source retrieval with the three INHERITED Theory365 finite arithmetic ports with a guarded, fully authorized pin seal.

Metadata acceleration assumes trustworthy non-restorable local change metadata,
a trusted process/kernel and no adversarial concurrent writer during retrieval.
It is not arbitrary-filesystem cryptographic equivalence. Every initial pin is
hashed and every changed signature receives a stable expected SHA256. Inherited native receivers retain their identity. Three inherited explicit arithmetic
ports are composed before the first new runtime seal; no analytic theorem cast.
"""
from copy import deepcopy
import json
from theory267_retrieval import DeterministicTextIndex
from pathlib import Path
from threading import RLock
from types import MappingProxyType

from theory257_adjudication import ROOT, file_sha
from theory362_live_search_current import AtlasObjectBoundSearch as Parent
from theory358_live_search_current import AtlasObjectBoundSearch as SourceAncestor
from theory359_live_search_current_v2 import clarify
from theory361_live_search_current import question_context as context361
from theory361_adjudication import algorithm
from theory361_source import DirectQuestionSearch
from theory273_retrieval import (
    checked_path, shared_global_pool, validate_request, validate_selected_sources)
from continuation_search_extension import ExternalSourceCards, question_context
from continuation_search_extension import extension_pins, verify_extension
from theory365_live_search_current import verify_revision as verify365_revision
from theory364_live_search_current import (
    verify_revision as verify_previous_revision, EXTENSION_PATH as PREVIOUS_EXTENSION_PATH,
    BACKEND_PATH as PREVIOUS_BACKEND_PATH)
from continuation_search_extension import extension_pins as previous_extension_pins
from theory365_interfaces import engine as native_engine, SPECS as NEW_NATIVE_SPECS
from theory365_services import verify as verify_services, pins as service_pins
from theory269_live_search import catalogue
from verified_pin_snapshot import (
    FilesystemThreatGuard, SnapshotRejected, VerifiedPinSnapshot)

EXTENSION_PATH='theory366-search-revision-dependencies.json'
EXTENSION_SHA='4bb3fe8612e6d8d5a7786ead794f412ae4a689e429849c92e42308044e9d1df6'
BACKEND_PATH='apoly/theory366_live_search_current.py'
CONTEXT_PATH='theory366-question-context-v1.json'
EXTERNAL_PATH='theory366-external-sourcecards-v2.json'
MECHANISM_PATH='theory366-mechanism-contracts-v1.json'
CURRENT=dict(atlas='atlas-deltas/theory366/atlas/manifest-v2.json',
             grammar='atlas-deltas/theory366/grammar-manifest.json',
             coordinates='theory366-coordinate-delta.json',
             registry='adjudication/theory267/operational-records-v1.jsonl.gz')

LOCAL_FILESYSTEM_GUARD = FilesystemThreatGuard(
    'prepared Theory366 local Linux source-read profile; trusted writers, '
    'non-restorable change metadata, trusted process/kernel', True, True, True, True)
NATIVE_METHODS = ('_verify', '_contract_digest', 'bind', 'translate', 'plan', 'execute')


def verify_revision():
    verify_extension(EXTENSION_PATH, EXTENSION_SHA, BACKEND_PATH)


def _physical_pins(pins):
    # Preserve lexical occurrences and symlink routes; do not resolve first.
    result = {}
    for path, expected in pins.items():
        requested = Path(path)
        key = str(requested if requested.is_absolute() else ROOT / requested)
        if key in result and result[key] != expected:
            raise SnapshotRejected('conflicting physical source occurrence: ' + path)
        result[key] = expected
    return result


def _retained361_frame(result, found, context):
    """Exact historical361 annotation values, before the current overlay."""
    result['current_manual_receiver_bindings']=found
    result['retained_question_context']=context
    result['current_root_adjudication']='theory361-commitment-adjudication-v3.json'
    result['root_admission_evidence_refinement']=dict(
        path='theory360-admission-evidence-refinement.json',
        authority='inherited root-reviewed Theory360 evidence refinement; historical scoped claims only',
        automatic_promotions=0)
    result['reviewed_portable_native_contracts']=dict(
        manifest='theory361-mechanism-contracts.json', automatic_promotions=0,
        automatic_receiver_adapter=False, proposal_service_extension=False)
    result['source_context_refinement']=dict(
        path='theory361-source-context-refinement.json', automatic_promotions=0)
    result['compact_guard_refinement']=dict(
        path='theory361-compact-guard-refinement.json',
        authority='current root receiver guard qualification; no inferred marked maps',
        automatic_promotions=0)
    result['source_excerpt_pin_refinement']=dict(
        path='theory361-source-excerpt-pin-refinement.json', automatic_promotions=0)
    result['candidate_evidence_refinement']=dict(
        path='theory361-candidate-evidence-refinement.json', automatic_promotions=0)
    return result


def _bindings(question, *, limit=4, **intent):
    # The reviewed algorithm still calls exact records(): every SHA, prefix,
    # identity, authority and literal-intent guard remains executable here.
    # Its existing factory owns its local inheritance reference; no patch.
    result = algorithm().query(question, limit=limit, **intent)
    result['authority']='advisory retrieval of root-reviewed literal361 registry; no execution or promotion'
    result['registry_version']='theory361-v1'
    return result


def _validate_mechanism_inventory(inventory):
    if (type(inventory) is not dict or inventory.get('adjudicated_by') != 'root'
            or type(inventory.get('automatic_promotions')) is not int
            or inventory['automatic_promotions'] != 0
            or type(inventory.get('contracts')) is not list):
        raise ValueError('root-reviewed nonexecuting receiver mechanism inventory required')
    identities = set()
    for card in inventory['contracts']:
        if (type(card) is not dict or card.get('semantic_executable') is not False
                or type(card.get('automatic_promotions')) is not int
                or card['automatic_promotions'] != 0
                or any(type(card.get(key)) is not str or not card[key]
                       for key in ('id', 'name', 'text'))
                or card['id'] in identities):
            raise ValueError('unique literal root-reviewed nonexecuting mechanism contract required')
        identities.add(card['id'])


class Source:
    def __init__(self, parent, owner):
        self.parent = parent
        self.owner = owner
        self.external = ExternalSourceCards(EXTERNAL_PATH)
        inventory = json.loads((ROOT / MECHANISM_PATH).read_text())
        _validate_mechanism_inventory(inventory)
        self.mechanism_inventory = inventory
        self.mechanisms = DeterministicTextIndex(inventory['contracts'], concepts=True)

    def __getattr__(self, name):
        return getattr(self.parent, name)

    def query(self, question, *, limit=4, **intent):
        with self.owner._verification_lock:
            self.owner.verify()
            try:
                found = _bindings(question, limit=limit, **intent)
                if found['status'] in {'conflicting-declared-intent', 'declared-intent-not-visible'}:
                    raise ValueError(found['status'])
                result = clarify(deepcopy(self.parent.query(question, limit=limit)))
                _retained361_frame(result, found, context361(question))
                result['retained_question_context'] = question_context(CONTEXT_PATH, question)
                result['current_root_adjudication'] = 'theory366-commitment-adjudication-v1.json'
                result['current_source_context_manifest'] = 'theory366-source-context-manifest-v2.json'
                result['reviewed_external_source_candidates'] = self.external.query(question, limit)
                contracts = deepcopy(self.mechanisms.search(question, limit))
                contracts.update(authority='Root-reviewed portable written mechanisms and declared callable research scripts; missing receiver inputs remain guards',
                    manifest=MECHANISM_PATH, automatic_promotions=0, native_checker_calls=0,
                    native_input_inferred=False, native_adapter_automatic=False,
                    recipes_execute_during_retrieval=False)
                result['reviewed_receiver_mechanisms'] = contracts
                result['reviewed_literal_arithmetic_ports'] = dict(
                    authority='reviewed explicit finite rational arithmetic only; independent literal inputs and goals required',
                    contract='campaign-code/theory365/runtime-prep/operational-contract-v1.json',
                    inherited_manual_registry='theory361-v1', inherited_manual_bindings_unchanged=True,
                    input_inferred_from_question=False, SourceCard_cast=False,
                    automatic_promotions=0,
                    ports=[
                        dict(name=NEW_NATIVE_SPECS[0][0], input_sort=NEW_NATIVE_SPECS[0][1],
                             output_sort=NEW_NATIVE_SPECS[0][2], coefficient='Q',
                             guards='n1..64; alpha,g,x>0; sticks in(0,1); retained positive state, orientation and coordinate pushforward',
                             nonclaim='No random primitive, distribution identity, infinite sampler, TV theorem or original-poly realization.'),
                        dict(name=NEW_NATIVE_SPECS[1][0], input_sort=NEW_NATIVE_SPECS[1][1],
                             output_sort=NEW_NATIVE_SPECS[1][2], coefficient='Q',
                             guards='0<3epsilon^3<1; exact unit-circle phases; Arg in(-pi,pi]; literal theta_lift and cover_sheet integers0..2',
                             nonclaim='No analytic angular map, global normalized volume integral, chart gluing or native original graph realization.'),
                        dict(name=NEW_NATIVE_SPECS[2][0], input_sort=NEW_NATIVE_SPECS[2][1],
                             output_sort=NEW_NATIVE_SPECS[2][2], coefficient='Q',
                             guards='0<3epsilon^3<1; q>0; affine four-generator deck marking and explicit entropy-rate convention',
                             nonclaim='No Psi evaluation, Rayleigh quadrature, eigenpair, entropy, Stein or FoxH theorem.')])
                result['continuation_authority_boundary'] = dict(
                    main_integration='theory366-main-integration.md',
                    publication='theory366-publication-v2.json',
                    inherited_native_rules_unchanged=True, new_native_rules=0,
                    native_rules=423, native_interfaces=435,
                    finite_arithmetic_only=True,
                    explicit_literal_native_ports=[r[0] for r in NEW_NATIVE_SPECS],
                    native_input_inferred=False, analytic_proofs_executed=False,
                    written_recipes_are_native_ports=False, automatic_promotions=0)
            finally:
                self.owner.verify()
            return result


class AtlasObjectBoundSearch(Parent):
    def __init__(self, *, given=(), use_catalogue=True, config=None,
                 verification_mode='metadata', filesystem_guard=LOCAL_FILESYSTEM_GUARD):
        if verification_mode not in ('metadata', 'full-sha'):
            raise ValueError('literal metadata or full-sha verification mode required')
        self._verification_lock = RLock()
        self._snapshot = None
        self._initializing = True
        self._failed = False
        self._strict_source_extension = verification_mode == 'full-sha'
        self._current365_source = None
        # No dispatch to the fast path is permitted until the entire Parent362
        # constructor, current extension and eager source boundary have passed.
        verify_revision()
        try:
            super().__init__(given=(), use_catalogue=False,
                             config=deepcopy(config or CURRENT))
            # Parent362 finishes before installing the reviewed extended engine.
            # This instance has not captured/sealed any runtime contract yet.
            # Never mutate an already sealed364 instance to add declarations.
            self.native = native_engine((catalogue() if use_catalogue else [])
                                        + deepcopy(list(given)))
            combined = dict(self._pins)
            for supplied in (previous_extension_pins(PREVIOUS_EXTENSION_PATH, PREVIOUS_BACKEND_PATH),
                             service_pins(), self.native._pins,
                             extension_pins(EXTENSION_PATH, BACKEND_PATH)):
                for path, expected in supplied.items():
                    if path in combined and combined[path] != expected:
                        raise ValueError('conflicting inherited backend source pin: ' + path)
                    combined[path] = expected
            self._pins = MappingProxyType(combined)
            self._full_verify()
            eager = DirectQuestionSearch(self.config)
            try:
                for path, expected in eager.pins.items():
                    if self._pins.get(path) != expected:
                        raise ValueError('source dependency missing or changed: ' + path)
                self._full_verify()
            except BaseException:
                eager.close()
                raise
            self._eager = eager
            # Federation is the exact358 ancestor over the current-data eager
            # receiver, preserving historical cards and issued-source guards.
            self._current365_source = Source(SourceAncestor.source.fget(self), self)
            self._capture_runtime_contract()
            if not self._strict_source_extension:
                self._snapshot = VerifiedPinSnapshot(
                    _physical_pins(self._pins), authorization=self._full_verify,
                    runtime_invariants=self._runtime_invariants,
                    filesystem_guard=filesystem_guard)
            else:
                self._full_verify()
                self._runtime_invariants()
            self._initializing = False
            self.verify()
        except BaseException:
            self._failed = True
            eager = getattr(self, '_eager', None)
            if eager is not None:
                eager.close()
                self._eager = None
            raise

    def _full_verify(self):
        Parent.verify(self)
        verify_previous_revision()
        verify365_revision()
        verify_services()
        verify_revision()

    def _capture_runtime_contract(self):
        native = self.native
        if len(native._rules) != 423 or len(native._interfaces) != 435:
            raise ValueError('reviewed inherited420/432 plus three arithmetic declarations required')
        for name, input_sort, output_sort, _ in NEW_NATIVE_SPECS:
            rule, interface = native._rules.get(name), native._interfaces.get(name)
            if (rule is None or interface is None or rule.inputs != (input_sort,)
                    or rule.output != output_sort or interface.input_types != (input_sort,)
                    or interface.output_type != output_sort):
                raise ValueError('reviewed exact literal arithmetic declaration required: ' + name)
        self._sealed_pins = MappingProxyType(dict(self._pins))
        self._authorized_source_expansions = MappingProxyType({})
        self._sealed_config = deepcopy(self.config)
        self._sealed_native = native
        self._sealed_native_pins = dict(native._pins)
        self._sealed_registry = native.registry
        self._sealed_registry_digest = native.registry.digest
        self._sealed_contract_digest = native._rules_digest
        self._sealed_native_methods = {name: getattr(native, name) for name in NATIVE_METHODS}
        self._sealed_rule_functions = {name: rule.fn for name, rule in native._rules.items()}
        self._sealed_eager = self._eager
        self._sealed_eager_pins = dict(self._eager.pins)
        self._sealed_source = self._current365_source
        self._sealed_activation = (EXTENSION_PATH, EXTENSION_SHA, BACKEND_PATH,
                                   CONTEXT_PATH, EXTERNAL_PATH, MECHANISM_PATH, deepcopy(CURRENT))

    def _runtime_invariants(self):
        if self._closed or self._failed:
            raise SnapshotRejected('closed or failed live instance')
        if self.config != self._sealed_config:
            raise SnapshotRejected('configured data identity changed')
        if (EXTENSION_PATH, EXTENSION_SHA, BACKEND_PATH, CONTEXT_PATH,
                EXTERNAL_PATH, MECHANISM_PATH, CURRENT) != self._sealed_activation:
            raise SnapshotRejected('module activation or current-data identity changed')
        if self._strict_source_extension:
            if dict(self._pins) != {**self._sealed_pins, **self._authorized_source_expansions}:
                raise SnapshotRejected('strict source expansion changed authorized expected pin map')
        elif dict(self._pins) != dict(self._sealed_pins):
            raise SnapshotRejected('pin set changed; explicit strict source expansion required')
        native = self.native
        if (native is not self._sealed_native or native.registry is not self._sealed_registry
                or native.registry.digest != self._sealed_registry_digest
                or dict(native._pins) != self._sealed_native_pins
                or native._rules_digest != self._sealed_contract_digest
                or native._contract_digest() != self._sealed_contract_digest
                or len(native._rules) != 423 or len(native._interfaces) != 435):
            raise SnapshotRejected('native registry, pins or contracts changed')
        if any(getattr(native, name) != bound for name, bound in self._sealed_native_methods.items()):
            raise SnapshotRejected('native operation callable identity changed')
        if {name: rule.fn for name, rule in native._rules.items()} != self._sealed_rule_functions:
            raise SnapshotRejected('native receiver callable identity changed')
        if (self._eager is not self._sealed_eager
                or dict(self._eager.pins) != self._sealed_eager_pins
                or self._current365_source is not self._sealed_source):
            raise SnapshotRejected('eager source or source pin identity changed')

    def verify(self):
        with self._verification_lock:
            if self._failed:
                raise SnapshotRejected('failed live instance; complete reinitialization required')
            if self._initializing:
                return self._full_verify()
            try:
                if self._strict_source_extension:
                    self._runtime_invariants()
                    self._full_verify()
                    self._runtime_invariants()
                else:
                    if self._snapshot is None:
                        raise SnapshotRejected('missing fully initialized pin snapshot')
                    self._snapshot.check(expected_pin_map=_physical_pins(self._pins))
            except BaseException:
                self._failed = True
                raise

    @property
    def source(self):
        self.verify()
        return self._current365_source

    def source_proposals(self, question, scope, limit=8, polarity=None):
        with self._verification_lock:
            # Same literal validation as the effective inherited273 method,
            # before source-index selection. Source references selected below
            # retain its exact repository-only containment and SHA guards.
            if type(scope) is not str:
                raise ValueError('literal reviewed reading scope required')
            if polarity is not None and type(polarity) is not str:
                raise ValueError('literal reading polarity required')
            validate_request(question, scope, limit, polarity, self.reading.scopes)
            self.verify()
            # This is an explicit API transition, never recovery from failure.
            # The exact inherited selection and new-reference guards remain.
            # Its old whole-union repository-only checked_path loop cannot
            # consume the explicitly authorized external closure prefix. That
            # prefix keeps every expected SHA and its full Parent verification;
            # only newly selected references are repository-contained inputs.
            # Future calls remain full-SHA; returning to metadata needs a new
            # fully initialized instance or a separately reviewed reseal.
            self._strict_source_extension = True
            pool, counts = shared_global_pool(self.source, question)
            result = self.reading.select(question, scope, pool, limit, polarity)
            selected_pins = validate_selected_sources(result)
            status_pins = {}
            for obligation in result['current_scoped_obligations']:
                for reference in obligation['evidence']:
                    path, expected = reference['path'], reference['sha256']
                    if file_sha(checked_path(path)) != expected:
                        raise ValueError('scoped status source changed: ' + path)
                    if path in status_pins and status_pins[path] != expected:
                        raise ValueError('scoped status source digest conflict: ' + path)
                    status_pins[path] = expected
            additions = dict(selected_pins)
            for path, expected in status_pins.items():
                if path in additions and additions[path] != expected:
                    raise ValueError('selected/status source digest conflict: ' + path)
                additions[path] = expected
            for path, expected in additions.items():
                if path in self._pins and self._pins[path] != expected:
                    raise ValueError('selected source conflicts with live pin: ' + path)
            merged = {**self._pins, **additions}
            # Before any mutation, hash every already authorized occurrence,
            # including external prefix pins, plus every contained new source.
            for path, expected in merged.items():
                physical = ROOT / path if path in self._pins else checked_path(path)
                if file_sha(physical) != expected:
                    if path in self._pins:
                        self._failed = True
                    raise ValueError('reading issuance source changed: ' + path)
            self._authorized_source_expansions = MappingProxyType(
                {**self._authorized_source_expansions, **additions})
            self._pins = MappingProxyType(merged)
            result['selected_source_pins'] = selected_pins
            result['scoped_status_source_pins'] = status_pins
            result['issuance_reference_pins'] = additions
            result['selected_sources_checked_at_issuance'] = True
            result['global_pool_counts'] = counts
            result['reviewed_wrapper_pins'] = {
                **self._wrapper_pin, 'apoly/theory273_live_search_current.py':
                file_sha(ROOT / 'apoly/theory273_live_search_current.py')}
            main_cap = max(1, limit - 2)
            result['channel_budget_policy'] = {
                'total_display_cap': limit, 'same_scope_cap': main_cap,
                'nominal_cross_receiver_capacity': min(1, max(0, limit - main_cap)),
                'nominal_unknown_capacity': min(1, max(0, limit - main_cap - 1)),
                'remaining_capacity_can_fill_later_channels': True,
                'matching_cross_receiver_or_unknown_sources_guaranteed': False}
            result['aliases_are_native_bindings'] = False
            self.verify()
            return result
