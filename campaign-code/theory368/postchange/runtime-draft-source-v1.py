"""INACTIVE draft of explicit current368 advisory Source; no native additions.

Built before the new owner's capture, directly over the same inherited366/358
federation. It does not mutate or replace an initialized historical Source.
"""
from copy import deepcopy
import json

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


def code_identity(function):
    function = getattr(function, '__func__', function)
    return function, getattr(function, '__code__', None)


def activation():
    return (CONTEXT_PATH, EXTERNAL_PATH, MECHANISM_PATH, ADJUDICATION_PATH,
            SOURCE_CONTEXT_PATH, MAIN_PATH, PUBLICATION_PATH)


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
                                     code_identity, legacy._validate_mechanism_inventory))
        self._sealed_operations = tuple(code_identity(fn) for fn in
                                       (self.query, self.verify_extra, self._extra_data,
                                        self.external.query, self.external.index.search,
                                        self.mechanisms.search))
        self._sealed_extra_data = self._extra_data()

    def __getattr__(self, name):
        return getattr(self.parent, name)

    def _extra_data(self):
        return (digest(self.external.inventory), _index_identity(self.external.index),
                digest(self.mechanism_inventory), _index_identity(self.mechanisms),
                digest([(row[0], row[1], row[2]) for row in
                        legacy.INHERITED_NATIVE_SPECS + legacy.NEW_NATIVE_SPECS]))

    def verify_extra(self):
        objects = (self.parent, self.owner, self.external, self.external.inventory,
                   self.external.index, self.mechanism_inventory, self.mechanisms,
                   self.family_portfolio)
        if activation() != self._sealed_activation or any(a is not b for a, b in zip(objects, self._sealed_objects)):
            raise ValueError('current368 source activation or inventory object changed')
        if tuple(code_identity(fn) for fn in
                 (digest, _index_identity, question_context, activation,
                  code_identity, legacy._validate_mechanism_inventory)) != self._sealed_helpers:
            raise ValueError('current368 source helper or code changed')
        if tuple(code_identity(fn) for fn in
                 (self.query, self.verify_extra, self._extra_data, self.external.query,
                  self.external.index.search, self.mechanisms.search)) != self._sealed_operations:
            raise ValueError('current368 source operation or code changed')
        if self._extra_data() != self._sealed_extra_data:
            raise ValueError('current368 source inventory, index or literal port metadata changed')

    def query(self, question, *, limit=4, **intent):
        with self.owner._verification_lock:
            self.owner.verify()
            try:
                raw = deepcopy(self.parent.query(question, limit=limit, **intent))
                result = deepcopy(raw)
                result['raw_source_result'] = raw
                result['reviewed_metadata_families'] = self.family_portfolio.query(question, limit)
                result['retained_question_context'] = question_context(CONTEXT_PATH, question)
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
                    written_recipes_are_native_ports=False, automatic_promotions=0)
            finally:
                self.owner.verify()
            return result
