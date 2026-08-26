"""Work 135: frozen adapters for the generic witnessed operation-fold kernel.

The module translates one Work-126 parallel proof-path family and the Work-132
tree/DAG/copy fixture into :mod:`apoly.operation_fold`.  Work 44 is retained as
the semantic/topological anchor for the next work, but its source-specific
mutable fiber and BFS join policy are not imported into the generic ontology.

Historical artifacts are trusted through byte pins and their already frozen
report facts.  This work performs no recursive replay and creates no arrow
between the ETP and scalar/EML components.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
import hashlib
from pathlib import Path
from typing import Callable, Iterable

from . import operation_fold as of


__all__ = [
    "WORK135_IDENTIFIER", "FROZEN_SOURCE_PINS", "EXPECTED_IMPORT_DIGESTS",
    "EXPECTED_CHILD_DIGESTS", "EXPECTED_REPORT_DIGEST", "SourcePin",
    "FrozenImport", "ImportedView", "ComparisonRecord", "AdapterFixture",
    "Work135OperationFoldReport", "build_frozen_imports",
    "build_work126_fixture", "build_work132_fixture",
    "build_work135_operation_fold_report", "verify_frozen_imports",
    "verify_work135_operation_fold_report", "self_check",
]


WORK135_IDENTIFIER = "Coh_poly/work135-witnessed-operation-fold/v1"
CHARTER_PATH = "operation-fold-geometry.md"
CHARTER_SHA256 = "853e990cbd8685a21404d376c7b43e321ddf163c2eba79703206294c7506dd34"
CORE_SOURCE_PATH = "apoly/operation_fold.py"
CORE_SOURCE_SHA256 = "7763699ab64e1d21f143dfeb99d472288c97490949a31c70ef794ef3d8d348fd"

FROZEN_SOURCE_PINS: tuple[tuple[str, str, str], ...] = (
    ("work44", "work-44.md", "e96153d44cbf38f7c5510af125d0a28ab7f3ec13511c7ebe6c5dbb9433585cfe"),
    ("work44", "apoly/polygraph.py", "00e65dfad0d839afb640ae86610bd3df8dce4758de5dc9f3ac8cc57906704475"),
    ("work44", "experiments/exp59_rewrite_fiber.py", "8e63616995999b4d588f80fb5b700edc72209fd8381f10027043335e5df11755"),
    ("work44", "apoly/circuit.py", "51f3b3ece5a203490e29899f23092a4894748b9643b2048c32601925cd42b684"),
    ("work126", "work-126.md", "59b79c7c128cf4a2c52e9c2041454ec61373564fc94f1dae106bcf4008b7ecff"),
    ("work126", "apoly/proof_relevant_derivations.py", "9e7e3a758d52a17df604a0f04f4f4ce4185e7c2af543a43f82b53cec0fb9cd75"),
    ("work126", "env-lean/EnvLean/ProofRelevantDerivations.lean", "c50d822d5b79aeda07b47bb76ffaf5c882968d2a3501dd3ada77fcb79d8160d4"),
    ("work132", "work-132.md", "e1b44e873a799ba1fe2276d4d6c0e372b575005b26be844bddc338359499ccda"),
    ("work132", "apoly/scalar_jet_kernel.py", "799898c20f7babf79ec49ad3405f07c9ad897231d797c9f6dab0add9ae32417f"),
    ("work132", "env-lean/EnvLean/ScalarJetKernel.lean", "a77c7202903d4ba17f4b3009b3096d7028ce5e85a29267efb9c4a5344d1fb8cd"),
)

# Filled after the clean-room review freezes the exact translated cut.
EXPECTED_IMPORT_DIGESTS: tuple[str, ...] = (
    "8321d110678ea56b2c916430a01925a3d25ae3ad8af682aa11feefbac738fcd3",
    "064e4c7a71ec04942493c416696001f56dc8bf2a6947a7f53377b101f22bf674",
    "4db8bc5a36d5806196f4e4bcdc19b6a9e462e436623b432f2780da39fa28c737",
)
EXPECTED_CHILD_DIGESTS: tuple[str, ...] = (
    "8321d110678ea56b2c916430a01925a3d25ae3ad8af682aa11feefbac738fcd3",
    "064e4c7a71ec04942493c416696001f56dc8bf2a6947a7f53377b101f22bf674",
    "4db8bc5a36d5806196f4e4bcdc19b6a9e462e436623b432f2780da39fa28c737",
    "c2bd86d4bb604f7442e9e1f468c3f0fc6cd6a55c629666604212533ce77fc289",
    "615580a9d61dac500362cdc932181126ad1c74066c0e4da767cf0d0edefee82e",
    "a781d92604015b30b62c279db338932c180860089a94c7c424737e47a505ce4c",
    "0240b5d1206f41b2c2e4de86a886398b43c5e3839a2a47b946a8324902136812",
    "2d0ce74369eec4526f789d273350c79e8e641c0fc26088c5238628bc7dbd64a2",
    "7809c4b1a62fb8b248f7967945e44a6ddeedaac8291361da89878111ce13a685",
    "ce8cec4cd9f4358f365ac5c1a5679fe6382419195dbc417cda545b68241df6fc",
    "ea8818b5f29dd168468d6d451e79575e1e51290ab90292cf4ffb960abb98386d",
    "21a7da0df8a37c4240dafae44d311177934e0358ca0501c8fd4efcacc88e1a90",
    "4bf693b1f4628b44e457cf9d58e9312b3d179fabb27cbaaa84700e3cf8a461c0",
    "31a9667ff1c3d7c9dc68b11bf0cea7e4880685a3569c084a74cc619c7023bde3",
)
EXPECTED_REPORT_DIGEST = "3659eaa173e9bcc14ed5b780d68d20c1f5ef4cce468cc71bf8d3072c287d4628"


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _is_sha256(value: object) -> bool:
    return (
        type(value) is str and len(value) == 64
        and all(character in "0123456789abcdef" for character in value)
    )


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, TypeError, ValueError,
    ):
        return False


def _tag(namespace: str, name: str, version: int = 1) -> of.Tag:
    result = of.Tag(namespace, name, version)
    if not result.valid():
        raise ValueError("invalid Work-135 qualified tag")
    return result


CORE_SCHEMA = _tag("operation-fold", "schema", 1)
CORE_NORMALIZER = _tag("operation-fold", "literal-normalizer", 1)
CORE_STORED_KEY = _tag("operation-fold", "full-local-key", 1)
CORE_CANDIDATE_KEY = _tag("operation-fold", "semantic-bucket", 1)
CORE_MERGE_POLICY = _tag("operation-fold", "explicit-witness-only", 1)
ROLE_ARGUMENT = _tag("operation-fold", "argument-port", 1)
ROLE_RESULT = _tag("operation-fold", "result-port", 1)
ROLE_PRODUCER = _tag("operation-fold", "producer-end", 1)
ROLE_CONSUMER = _tag("operation-fold", "consumer-end", 1)
WIRE = _tag("operation-fold", "typed-wire", 1)

ETP_ADAPTER = _tag("work126", "proof-path-adapter", 1)
ETP_CARRIER = _tag("work126", "proof-rewrite-path", 1)
ETP_PRESENTATION = _tag("work126", "selected-eight-law-panel", 1)
ETP_SORT = _tag("work126", "magma-term", 1)
ETP_REWRITE_ROLE = _tag("work126", "rewrite-step", 1)

SCALAR_ADAPTER = _tag("work132", "scalar-sharing-adapter", 1)
SCALAR_TREE = _tag("work132", "rooted-term-tree", 1)
SCALAR_DAG = _tag("work132", "shared-operation-dag", 1)
SCALAR_PRESENTATION = _tag("work132", "safe-real-scalar-kernel", 1)
SCALAR_SORT = _tag("work132", "safe-real-value", 1)
SCALAR_OPERATION_ROLE = _tag("work132", "semantic-operation", 1)
SCALAR_WIRING_ROLE = _tag("work132", "structural-wiring", 1)


@dataclass(frozen=True, slots=True)
class SourcePin:
    component: str
    path: str
    sha256: str
    digest: str


@dataclass(frozen=True, slots=True)
class FrozenImport:
    identifier: str
    component: str
    artifact_commit: str
    report_identifier: str | None
    report_digest: str | None
    source_pins: tuple[SourcePin, ...]
    literal_facts: tuple[tuple[str, object], ...]
    retained_nonclaims: tuple[str, ...]
    replay_policy: str
    digest: str


@dataclass(frozen=True, slots=True)
class ImportedView:
    identifier: str
    component: str
    carrier_kind: of.Tag
    representation: of.Tag
    operation_count: int
    semantic_mode: str
    evidence_ref: str
    deferred_literal_incidence: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ComparisonRecord:
    identifier: str
    source_view: str
    target_view: str
    kind: str
    disposition: str
    evidence_ref: str
    digest: str


@dataclass(frozen=True, slots=True)
class AdapterFixture:
    identifier: str
    component: str
    certificate: of.FoldCertificate
    related_histories: tuple[of.OperationHistory, ...]
    neutral_projection: tuple[tuple[str, object], ...]
    digest: str


@dataclass(frozen=True, slots=True)
class Work135OperationFoldReport:
    identifier: str
    charter_path: str
    charter_sha256: str
    core_source_path: str
    core_source_sha256: str
    imports: tuple[FrozenImport, ...]
    etp_fixture: AdapterFixture
    scalar_fixture: AdapterFixture
    views: tuple[ImportedView, ...]
    comparisons: tuple[ComparisonRecord, ...]
    positive_cross_component_arrows: int
    retained_nonclaims: tuple[str, ...]
    digest: str


def _source_pin(component: str, path: str, sha256: str) -> SourcePin:
    return of._seal(SourcePin(component, path, sha256, ""))


def _source_pin_valid(row: object, *, replay: bool) -> bool:
    if not (
        of._seal_valid(row, SourcePin) and type(row.component) is str
        and bool(row.component) and type(row.path) is str and bool(row.path)
        and _is_sha256(row.sha256)
    ):
        return False
    return not replay or hashlib.sha256((_root() / row.path).read_bytes()).hexdigest() == row.sha256


def build_frozen_imports() -> tuple[FrozenImport, ...]:
    pins = tuple(_source_pin(*row) for row in FROZEN_SOURCE_PINS)
    by_component = {
        component: tuple(row for row in pins if row.component == component)
        for component in ("work44", "work126", "work132")
    }
    work44 = of._seal(FrozenImport(
        "import/work44-x-fiber", "primary-polynomial", "7aa25a1fda5ebc3e3c8dfd1fa71c00b9ac26cab0",
        None, None, by_component["work44"],
        (
            ("universe_objects", 383), ("fiber_objects", 50),
            ("internal_occurrence_edges", 111), ("exiting_steps", 24),
            ("native_two_cells", 83), ("overlap_joins", 77),
            ("disjoint_squares", 6), ("pi1_trivial", True),
            ("H0", "Z"), ("H1", "0"), ("H2", "Z^21"),
            ("legacy_universe_digest", "7ed3ee1f3146355b568d5a9ff954673f940c5aa4db040fdfee3b6e4541dda1cb"),
            ("legacy_fiber_digest", "43b91acb29c231e62a95ccae4a85f126e9b5100017df13036b124b69392c24d0"),
            ("legacy_cell_path_digest", "b7675f25ed42e107d3d49346599c6cf6181560beae5946dc949a0c50f4e59432"),
        ),
        (
            "the finite BFS join policy is not a universal cell constructor",
            "nullhomotopic section loops do not store coherent chosen fillers",
            "the bounded x-fiber theorem is not global completeness",
        ),
        "frozen-provenance; adapt occurrences in Work136; no recursive replay", "",
    ))
    work126 = of._seal(FrozenImport(
        "import/work126-proof-paths", "etp", "b327f2c313636d10e1d61fb0316582e644473f42",
        "work126/proof-relevant-selected-panel/v1",
        "43ba4f0267f2ba5d0c707d29a3a5cfb9f5b6809977bc1cc4f57e107eb3b6f50d",
        by_component["work126"],
        (
            ("selected_laws", 8), ("classification_entries", 64),
            ("positive_cells", 19), ("negative_cells", 45),
            ("canonical_positive_paths", 19), ("named_paths", 22),
            ("primitive_step_occurrences", 33),
            ("E4_parallel_lengths", (2, 3)),
            ("E46_parallel_lengths", (1, 4, 4)),
            ("declared_comparison_cells", 1),
            ("endpoint_cell_factory_exists", False),
        ),
        (
            "the parallel families are not exhaustive",
            "shared endpoints do not manufacture a comparison cell",
            "selected-panel completeness is not global equational completeness",
        ),
        "frozen-report identity plus literal selected fixture translation", "",
    ))
    work132 = of._seal(FrozenImport(
        "import/work132-scalar-jet", "scalar-eml", "85592fdb72dc2e5aae6a9126b7ce3b0962467374",
        "Coh_poly/work132-scalar-jet-kernel/v1",
        "92ca400cd56cbb10e97993c26a39cd735b6e92460387040d5f9b9da16bca4f08",
        by_component["work132"],
        (
            ("source_syntax_kinds", 7), ("relation_cells", 5),
            ("pilot", "exp(log(x)+y)"), ("pilot_domain", "x>0"),
            ("eml_gates", 27), ("direct5_gates", 7),
            ("shared_source_tree_nodes", 9), ("shared_source_dag_nodes", 5),
            ("explicit_copy_cells", 1), ("multiplication_eml_gates", 361),
            ("reciprocal_eml_gates", 2296),
        ),
        (
            "no EML-to-direct5 target syntax or representation arrow",
            "no complex branch or monodromy semantics",
            "no carrier realization or geometric cost",
        ),
        "frozen-report identity plus literal selected fixture translation", "",
    ))
    return work44, work126, work132


def verify_frozen_imports(imports: object, *, replay_sources: bool) -> bool:
    def check() -> bool:
        expected = build_frozen_imports()
        if type(imports) is not tuple or imports != expected:
            return False
        if EXPECTED_IMPORT_DIGESTS and tuple(row.digest for row in imports) != EXPECTED_IMPORT_DIGESTS:
            return False
        return all(
            of._seal_valid(row, FrozenImport)
            and type(row.source_pins) is tuple and bool(row.source_pins)
            and all(_source_pin_valid(pin, replay=replay_sources) for pin in row.source_pins)
            and type(row.literal_facts) is tuple and bool(row.literal_facts)
            and all(type(fact) is tuple and len(fact) == 2
                    and type(fact[0]) is str and of._canonical_value_valid(fact[1])
                    for fact in row.literal_facts)
            and type(row.retained_nonclaims) is tuple and bool(row.retained_nonclaims)
            and row.replay_policy
            for row in imports
        )
    return _fails_closed(check)


def _port(local_id: str, polarity: of.PortPolarity, sort: of.Tag,
          role: of.Tag, ordinal: int) -> of.PortDecl:
    result = of.PortDecl(local_id, polarity, sort, role, ordinal)
    if not result.valid():
        raise ValueError("invalid adapter port")
    return result


def _occurrence(
    history_id: str, local_id: str, operation: of.Tag, role: of.Tag,
    ports: tuple[of.PortDecl, ...], local_state: object,
    *, guards: tuple[object, ...] = (), branch: object = None,
    orientation: of.Tag | None = None, ranks: tuple[object, ...] = (),
) -> of.Occurrence:
    return of._seal(of.Occurrence(
        of.OccurrenceRef(history_id, local_id), operation, role, ports,
        local_state, guards, branch, orientation, ranks, "",
    ))


def _endpoint(history_id: str, owner: str, port: str, interface: bool,
              role: of.Tag, ordinal: int) -> of.IncidenceEnd:
    return of.IncidenceEnd(
        of.PortRef(history_id, owner, port, interface), role, ordinal,
    )


def _wire(history_id: str, local_id: str, source_owner: str, source_port: str,
          target_owner: str, target_port: str, *, source_interface: bool = False,
          target_interface: bool = False, record: object = ()) -> of.Incidence:
    return of._seal(of.Incidence(
        of.IncidenceRef(history_id, local_id), WIRE,
        (
            _endpoint(history_id, source_owner, source_port, source_interface,
                      ROLE_PRODUCER, 0),
            _endpoint(history_id, target_owner, target_port, target_interface,
                      ROLE_CONSUMER, 1),
        ),
        record, "",
    ))


def _normal_payload(
    carrier: of.Tag, presentation: of.Tag,
    occurrences: tuple[of.Occurrence, ...], incidences: tuple[of.Incidence, ...],
) -> object:
    return (
        carrier, presentation,
        tuple((row.ref.local_id, row.operation, row.operation_role,
               tuple((port.local_id, port.polarity.value, port.sort, port.role, port.ordinal)
                     for port in row.ports), row.local_state, row.guards,
               row.branch, row.orientation, row.ranks)
              for row in occurrences),
        tuple((row.ref.local_id, row.kind,
               tuple((end.port.owner_id, end.port.port_id, end.port.is_interface,
                      end.incidence_role, end.ordinal) for end in row.ends),
               row.record) for row in incidences),
    )


def _path_history(
    identifier: str, steps: tuple[tuple[str, str, str, str, str], ...],
    path_digest: str,
) -> of.OperationHistory:
    interface = (
        _port("source", of.PortPolarity.INPUT, ETP_SORT, ROLE_ARGUMENT, 0),
        _port("target", of.PortPolarity.OUTPUT, ETP_SORT, ROLE_RESULT, 0),
    )
    ports = (
        _port("in", of.PortPolarity.INPUT, ETP_SORT, ROLE_ARGUMENT, 0),
        _port("out", of.PortPolarity.OUTPUT, ETP_SORT, ROLE_RESULT, 0),
    )
    occurrences = tuple(_occurrence(
        identifier, f"step-{index}", _tag("work126", f"law-{law}", 1),
        ETP_REWRITE_ROLE, ports,
        ("direction", direction, "address", address,
         "source", source, "target", target, "step-digest", digest),
        ranks=(("rewrite-rank", 1),),
    ) for index, (law, direction, address, source, target, digest) in enumerate(steps))
    incidences = [
        _wire(identifier, "wire-source", "interface", "source", "step-0", "in",
              source_interface=True),
    ]
    incidences.extend(
        _wire(identifier, f"wire-{index}", f"step-{index}", "out",
              f"step-{index + 1}", "in")
        for index in range(len(steps) - 1)
    )
    incidences.append(_wire(
        identifier, "wire-target", f"step-{len(steps) - 1}", "out",
        "interface", "target", target_interface=True,
    ))
    incidence_tuple = tuple(incidences)
    normal = of.NormalizedEncoding(
        CORE_NORMALIZER,
        ("work126/path", tuple(step[-1] for step in steps), path_digest),
    )
    return of.make_history(
        identifier, ETP_CARRIER, ETP_PRESENTATION, ETP_ADAPTER, interface,
        occurrences, incidence_tuple, (normal,), (path_digest,),
    )


def _stored_value(history: of.OperationHistory, occurrence: of.Occurrence) -> object:
    return (
        history.carrier_kind, history.presentation, occurrence.operation,
        occurrence.operation_role,
        tuple((port.local_id, port.polarity.value, port.sort, port.role, port.ordinal)
              for port in occurrence.ports),
        occurrence.local_state, occurrence.guards, occurrence.branch,
        occurrence.orientation, occurrence.ranks,
    )


def _candidate_value(component: str, occurrence: of.Occurrence) -> object:
    return (component, occurrence.operation, occurrence.local_state)


def _key_specs(adapter: of.Tag) -> tuple[of.KeySpec, of.KeySpec]:
    stored = of._seal(of.KeySpec(
        CORE_STORED_KEY, of.KeyRole.STORED, adapter, CORE_NORMALIZER,
        tuple(_tag("operation-fold", name, 1) for name in (
            "carrier", "presentation", "operation", "role", "ordered-ports",
            "local-state", "guards", "branch", "orientation", "ranks",
        )), (), "",
    ))
    candidate = of._seal(of.KeySpec(
        CORE_CANDIDATE_KEY, of.KeyRole.CANDIDATE, adapter, CORE_NORMALIZER,
        (_tag("operation-fold", "operation", 1),
         _tag("operation-fold", "semantic-coordinate", 1)),
        ("bucketing-only",), "",
    ))
    return stored, candidate


def _assignments(
    histories: tuple[of.OperationHistory, ...], component: str,
    stored_spec: of.KeySpec, candidate_spec: of.KeySpec,
) -> tuple[tuple[of.KeyAssignment, ...], tuple[of.KeyAssignment, ...]]:
    history_map = {history.identifier: history for history in histories}
    occurrences = tuple(row for history in histories for row in history.occurrences)
    stored = of.make_key_assignments(
        histories, stored_spec,
        ((row.ref, _stored_value(history_map[row.ref.history_id], row)) for row in occurrences),
    )
    candidate = of.make_key_assignments(
        histories, candidate_spec,
        ((row.ref, _candidate_value(component, row)) for row in occurrences),
    )
    return stored, candidate


def _decision(
    identifier: str, members: tuple[of.OccurrenceRef, ...],
    witnesses: tuple[str, ...], histories: tuple[str, ...], patches: tuple[str, ...],
) -> of.MergeDecision:
    return of._seal(of.MergeDecision(
        identifier, members, CORE_CANDIDATE_KEY, True, patches, witnesses,
        histories, False, None, "",
    ))


def _display_policy(identifier: of.Tag, carrier: of.Tag, adapter: of.Tag) -> of.DisplayPolicy:
    return of._seal(of.DisplayPolicy(
        identifier, carrier, adapter,
        _tag("operation-fold", "source-history-enumerator", 1),
        CORE_NORMALIZER, of.AdmissionMode.SOURCE_LIFTED_ONLY,
        (_tag("operation-fold", "whole-history", 1),), None, True,
        ("no combinatorial quotient display is admitted without a source lift",), "",
    ))


AXES = tuple(_tag("operation-fold", name, 1) for name in (
    "incidence-derived", "type-safe", "pairwise-phantom-free",
    "joint-patch-phantom-free", "display-image-valid",
    "display-support-exact", "display-multiset-exact",
    "semantic-support-exact", "source-lineage-exact", "proof-history-exact",
))


def _claim(
    axis: of.Tag, verdict: of.Verdict, scope: object, policy: of.Tag | None,
    evidence: tuple[str, ...], missing: tuple[str, ...] = (),
) -> of.ExactnessClaim:
    return of._seal(of.ExactnessClaim(
        axis, verdict, scope, policy, CORE_NORMALIZER if policy else None,
        evidence, missing, "",
    ))


def _evidence(
    identifier: str, statement: str, source_refs: tuple[str, ...],
    display: of.DisplaySnapshot,
) -> of.EvidenceRef:
    return of._seal(of.EvidenceRef(
        identifier, _tag("operation-fold", "proved-by-construction", 1),
        _tag("operation-fold", "work135-selected-fixture", 1), source_refs,
        statement, (),
        (display.support_fingerprint, display.multiset_fingerprint),
        _tag("operation-fold", "core-validator", 1), CORE_SOURCE_SHA256,
        ("joint-display and self-witnessing are deferred to Works 136-137",), "",
    ))


def _certificate(
    identifier: str, fold: of.OperationFold, policy: of.DisplayPolicy,
    history_records: tuple[tuple[of.OperationHistory, object], ...],
    semantic_evidence: str, proof_history_applicable: bool,
) -> of.FoldCertificate:
    records = tuple(of._seal(of.DisplayRecord(
        encoding, tuple(
            class_id for ref, class_id in fold.quotient.occurrence_classes
            if ref.history_id == history.identifier
        ), (history.identifier,), history.normalized_encodings, "",
    )) for history, encoding in history_records)
    display = of.make_display_snapshot(
        fold, policy, of.Completeness.EXHAUSTIVE, records,
    )
    evidence_id = f"{identifier}/structural-enumeration"
    source_ids = tuple(history.identifier for history, _encoding in history_records)
    evidence = _evidence(
        evidence_id,
        "the displayed source-image cut is an exact incidence-preserving quotient",
        source_ids, display,
    )
    claims = (
        _claim(AXES[0], of.Verdict.CERTIFIED_TRUE,
               ("literal quotient projection",), policy.identifier, (evidence_id,)),
        _claim(AXES[1], of.Verdict.CERTIFIED_TRUE,
               ("stored-key facets",), policy.identifier, (evidence_id,)),
        _claim(AXES[2], of.Verdict.NOT_CLAIMED,
               ("future patch registry",), policy.identifier, (),
               ("pair witness layer not yet constructed",)),
        _claim(AXES[3], of.Verdict.NOT_CLAIMED,
               ("future joint display",), policy.identifier, (),
               ("higher joint witnesses not yet constructed",)),
        _claim(AXES[4], of.Verdict.CERTIFIED_TRUE,
               ("source-lifted-only",), policy.identifier, (evidence_id,)),
        _claim(AXES[5], of.Verdict.CERTIFIED_TRUE,
               ("listed source histories",), policy.identifier, (evidence_id,)),
        _claim(AXES[6], of.Verdict.CERTIFIED_TRUE,
               ("listed source-history multiset",), policy.identifier, (evidence_id,)),
        _claim(AXES[7], of.Verdict.FROZEN_TRUE,
               (semantic_evidence,), policy.identifier, (semantic_evidence,)),
        _claim(AXES[8], of.Verdict.CERTIFIED_TRUE,
               ("occurrence-ref source namespace",), policy.identifier, (evidence_id,)),
        _claim(AXES[9],
               of.Verdict.CERTIFIED_TRUE if proof_history_applicable
               else of.Verdict.NOT_APPLICABLE,
               ("ordered primitive path" if proof_history_applicable
                else "scalar computation, not a rewrite proof"),
               policy.identifier,
               (evidence_id,) if proof_history_applicable else ()),
    )
    exactness = of._seal(of.ExactnessVector(claims, (), ""))
    result = of._seal(of.FoldCertificate(
        identifier, fold, display, exactness, (evidence,),
        (
            "no joint-display theorem",
            "no path self-witnessing theorem",
            "no higher comparison cell inferred from shared endpoints",
        ), "",
    ))
    if not of.fold_certificate_valid(result):
        raise AssertionError("invalid Work-135 fold certificate")
    return result


def build_work126_fixture() -> AdapterFixture:
    short = _path_history(
        "work126/E4-assoc-short",
        (
            ("E4", "backward", "right", "mul(x,mul(y,z))", "mul(x,y)",
             "15751f06f32386bbe08847ccd8ddc71fc9eb9e1f9f066110058521f1fdb7b271"),
            ("E4", "forward", "root", "mul(x,y)", "mul(mul(x,y),z)",
             "076356c6b6da445cb8b43fba4d6337ba42d564a024264a841fc3958a34c1f3ec"),
        ),
        "94279a4695f889e0cb554b5dd596628734c29253850915e82c3fd44b567b1104",
    )
    long = _path_history(
        "work126/E4-assoc-long",
        (
            ("E4", "backward", "root", "mul(x,mul(y,z))", "x",
             "07ae1b21dcc37a7c30ecb0eef992ecff13b4fe69f9099904a044f9d1e0512c9d"),
            ("E4", "forward", "root", "x", "mul(x,y)",
             "16c93508a87dcd5acf12e665a6280be7507ae6f54c483a4f3c17964e05a36563"),
            ("E4", "forward", "root", "mul(x,y)", "mul(mul(x,y),z)",
             "076356c6b6da445cb8b43fba4d6337ba42d564a024264a841fc3958a34c1f3ec"),
        ),
        "07a5264ea3f021cb03723562f225cbc3ccd26a19c5f3378350a9cfd7f0e72e69",
    )
    histories = (short, long)
    stored_spec, candidate_spec = _key_specs(ETP_ADAPTER)
    stored, candidate = _assignments(
        histories, "work126", stored_spec, candidate_spec,
    )
    common = (
        of.OccurrenceRef(short.identifier, "step-1"),
        of.OccurrenceRef(long.identifier, "step-2"),
    )
    decision = _decision(
        "work126/merge-common-terminal-step", common,
        ("work126/exact-step/076356c6",),
        (short.identifier, long.identifier),
        ("terminal-E4-forward-step",),
    )
    class_members = (
        ("etp/short-0", (of.OccurrenceRef(short.identifier, "step-0"),)),
        ("etp/long-0", (of.OccurrenceRef(long.identifier, "step-0"),)),
        ("etp/long-1", (of.OccurrenceRef(long.identifier, "step-1"),)),
        ("etp/common-final", common),
    )
    fold = of.build_operation_fold(
        "work135/etp-E4-parallel-fold", CORE_SCHEMA,
        _tag("work135", "etp-fold-presentation", 1), histories,
        stored_spec, candidate_spec, stored, candidate, (decision,),
        class_members, CORE_MERGE_POLICY,
    )
    policy = _display_policy(
        _tag("work135", "etp-source-lifted-display", 1), ETP_CARRIER, ETP_ADAPTER,
    )
    certificate = _certificate(
        "work135/etp-E4-certificate", fold, policy,
        ((short, ("E4-assoc", "short", 2)),
         (long, ("E4-assoc", "long", 3))),
        "work126/report/parallel-E4-sound", True,
    )
    projection = (
        ("source_histories", 2), ("unfold_occurrences", 5),
        ("fold_classes", 4), ("source_incidences", 7),
        ("quotient_incidences", 7), ("display_support", 2),
        ("display_multiset", 2), ("declared_comparison_cells", 0),
    )
    return of._seal(AdapterFixture(
        "fixture/work126-E4-parallel", "etp", certificate, (), projection, "",
    ))


def _scalar_ports(arity: int) -> tuple[of.PortDecl, ...]:
    return tuple(
        _port(f"in{index}", of.PortPolarity.INPUT, SCALAR_SORT,
              ROLE_ARGUMENT, index) for index in range(arity)
    ) + (_port("out", of.PortPolarity.OUTPUT, SCALAR_SORT, ROLE_RESULT, 0),)


def _scalar_tree_history() -> of.OperationHistory:
    identifier = "work132/shared-square-tree"
    interface = tuple(
        _port(name, of.PortPolarity.INPUT, SCALAR_SORT, ROLE_ARGUMENT, index)
        for index, name in enumerate(("x-left", "y-left", "x-right", "y-right"))
    ) + (_port("result", of.PortPolarity.OUTPUT, SCALAR_SORT, ROLE_RESULT, 0),)
    specs = (
        ("x-left", "variable-read", SCALAR_WIRING_ROLE, 1, ("variable", "x"), ()),
        ("log-left", "log", SCALAR_OPERATION_ROLE, 1, ("coordinate", "log(x)"), ("x>0",)),
        ("y-left", "variable-read", SCALAR_WIRING_ROLE, 1, ("variable", "y"), ()),
        ("add-left", "add", SCALAR_OPERATION_ROLE, 2, ("coordinate", "log(x)+y"), ("x>0",)),
        ("x-right", "variable-read", SCALAR_WIRING_ROLE, 1, ("variable", "x"), ()),
        ("log-right", "log", SCALAR_OPERATION_ROLE, 1, ("coordinate", "log(x)"), ("x>0",)),
        ("y-right", "variable-read", SCALAR_WIRING_ROLE, 1, ("variable", "y"), ()),
        ("add-right", "add", SCALAR_OPERATION_ROLE, 2, ("coordinate", "log(x)+y"), ("x>0",)),
        ("mul-root", "mul", SCALAR_OPERATION_ROLE, 2, ("coordinate", "square(log(x)+y)"), ("x>0",)),
    )
    occurrences = tuple(_occurrence(
        identifier, local, _tag("work132", operation, 1), role,
        _scalar_ports(arity), state, guards=guards,
    ) for local, operation, role, arity, state, guards in specs)
    edges = (
        ("e00", "interface", "x-left", "x-left", "in0", True, False),
        ("e01", "x-left", "out", "log-left", "in0", False, False),
        ("e02", "log-left", "out", "add-left", "in0", False, False),
        ("e03", "interface", "y-left", "y-left", "in0", True, False),
        ("e04", "y-left", "out", "add-left", "in1", False, False),
        ("e05", "add-left", "out", "mul-root", "in0", False, False),
        ("e06", "interface", "x-right", "x-right", "in0", True, False),
        ("e07", "x-right", "out", "log-right", "in0", False, False),
        ("e08", "log-right", "out", "add-right", "in0", False, False),
        ("e09", "interface", "y-right", "y-right", "in0", True, False),
        ("e10", "y-right", "out", "add-right", "in1", False, False),
        ("e11", "add-right", "out", "mul-root", "in1", False, False),
        ("e12", "mul-root", "out", "interface", "result", False, True),
    )
    incidences = tuple(_wire(
        identifier, local, source, source_port, target, target_port,
        source_interface=source_interface, target_interface=target_interface,
    ) for local, source, source_port, target, target_port,
        source_interface, target_interface in edges)
    normal = of.NormalizedEncoding(
        CORE_NORMALIZER,
        _normal_payload(SCALAR_TREE, SCALAR_PRESENTATION, occurrences, incidences),
    )
    return of.make_history(
        identifier, SCALAR_TREE, SCALAR_PRESENTATION, SCALAR_ADAPTER,
        interface, occurrences, incidences, (normal,),
        ("work132/size-certificate/9-tree-nodes",),
    )


def _scalar_dag_history() -> of.OperationHistory:
    identifier = "work132/shared-square-explicit-copy-DAG"
    interface = (
        _port("x", of.PortPolarity.INPUT, SCALAR_SORT, ROLE_ARGUMENT, 0),
        _port("y", of.PortPolarity.INPUT, SCALAR_SORT, ROLE_ARGUMENT, 1),
        _port("result", of.PortPolarity.OUTPUT, SCALAR_SORT, ROLE_RESULT, 0),
    )
    occurrences = (
        _occurrence(identifier, "x", _tag("work132", "variable-read", 1),
                    SCALAR_WIRING_ROLE, _scalar_ports(1), ("variable", "x")),
        _occurrence(identifier, "log", _tag("work132", "log", 1),
                    SCALAR_OPERATION_ROLE, _scalar_ports(1),
                    ("coordinate", "log(x)"), guards=("x>0",)),
        _occurrence(identifier, "y", _tag("work132", "variable-read", 1),
                    SCALAR_WIRING_ROLE, _scalar_ports(1), ("variable", "y")),
        _occurrence(identifier, "add", _tag("work132", "add", 1),
                    SCALAR_OPERATION_ROLE, _scalar_ports(2),
                    ("coordinate", "log(x)+y"), guards=("x>0",)),
        _occurrence(identifier, "copy", _tag("work132", "copy", 1),
                    SCALAR_WIRING_ROLE,
                    (
                        _port("in0", of.PortPolarity.INPUT, SCALAR_SORT, ROLE_ARGUMENT, 0),
                        _port("out0", of.PortPolarity.OUTPUT, SCALAR_SORT, ROLE_RESULT, 0),
                        _port("out1", of.PortPolarity.OUTPUT, SCALAR_SORT, ROLE_RESULT, 1),
                    ), ("structural-copy", 2), guards=("x>0",)),
        _occurrence(identifier, "mul", _tag("work132", "mul", 1),
                    SCALAR_OPERATION_ROLE, _scalar_ports(2),
                    ("coordinate", "square(log(x)+y)"), guards=("x>0",)),
    )
    edges = (
        ("d00", "interface", "x", "x", "in0", True, False),
        ("d01", "x", "out", "log", "in0", False, False),
        ("d02", "log", "out", "add", "in0", False, False),
        ("d03", "interface", "y", "y", "in0", True, False),
        ("d04", "y", "out", "add", "in1", False, False),
        ("d05", "add", "out", "copy", "in0", False, False),
        ("d06", "copy", "out0", "mul", "in0", False, False),
        ("d07", "copy", "out1", "mul", "in1", False, False),
        ("d08", "mul", "out", "interface", "result", False, True),
    )
    incidences = tuple(_wire(
        identifier, local, source, source_port, target, target_port,
        source_interface=source_interface, target_interface=target_interface,
    ) for local, source, source_port, target, target_port,
        source_interface, target_interface in edges)
    normal = of.NormalizedEncoding(
        CORE_NORMALIZER,
        _normal_payload(SCALAR_DAG, SCALAR_PRESENTATION, occurrences, incidences),
    )
    return of.make_history(
        identifier, SCALAR_DAG, SCALAR_PRESENTATION, SCALAR_ADAPTER,
        interface, occurrences, incidences, (normal,),
        ("work132/size-certificate/5-DAG-nodes-plus-copy",),
    )


def _named_source_history() -> of.OperationHistory:
    identifier = "work132/named-pilot-source-tree"
    interface = (
        _port("x", of.PortPolarity.INPUT, SCALAR_SORT, ROLE_ARGUMENT, 0),
        _port("y", of.PortPolarity.INPUT, SCALAR_SORT, ROLE_ARGUMENT, 1),
        _port("result", of.PortPolarity.OUTPUT, SCALAR_SORT, ROLE_RESULT, 0),
    )
    specs = (
        ("x", "variable-read", SCALAR_WIRING_ROLE, 1, ("variable", "x"), ()),
        ("log", "log", SCALAR_OPERATION_ROLE, 1, ("coordinate", "log(x)"), ("x>0",)),
        ("y", "variable-read", SCALAR_WIRING_ROLE, 1, ("variable", "y"), ()),
        ("add", "add", SCALAR_OPERATION_ROLE, 2, ("coordinate", "log(x)+y"), ("x>0",)),
        ("exp", "exp", SCALAR_OPERATION_ROLE, 1, ("coordinate", "exp(log(x)+y)"), ("x>0",)),
    )
    occurrences = tuple(_occurrence(
        identifier, local, _tag("work132", operation, 1), role,
        _scalar_ports(arity), state, guards=guards,
    ) for local, operation, role, arity, state, guards in specs)
    edges = (
        ("p00", "interface", "x", "x", "in0", True, False),
        ("p01", "x", "out", "log", "in0", False, False),
        ("p02", "log", "out", "add", "in0", False, False),
        ("p03", "interface", "y", "y", "in0", True, False),
        ("p04", "y", "out", "add", "in1", False, False),
        ("p05", "add", "out", "exp", "in0", False, False),
        ("p06", "exp", "out", "interface", "result", False, True),
    )
    incidences = tuple(_wire(
        identifier, local, source, source_port, target, target_port,
        source_interface=source_interface, target_interface=target_interface,
    ) for local, source, source_port, target, target_port,
        source_interface, target_interface in edges)
    normal = of.NormalizedEncoding(
        CORE_NORMALIZER,
        _normal_payload(SCALAR_TREE, SCALAR_PRESENTATION, occurrences, incidences),
    )
    return of.make_history(
        identifier, SCALAR_TREE, SCALAR_PRESENTATION, SCALAR_ADAPTER,
        interface, occurrences, incidences, (normal,),
        ("work132/pilot-square/source",),
    )


def build_work132_fixture() -> AdapterFixture:
    tree = _scalar_tree_history()
    dag = _scalar_dag_history()
    named = _named_source_history()
    histories = (tree,)
    stored_spec, candidate_spec = _key_specs(SCALAR_ADAPTER)
    stored, candidate = _assignments(
        histories, "work132", stored_spec, candidate_spec,
    )
    pairs = (
        ("x", "x-left", "x-right"),
        ("log", "log-left", "log-right"),
        ("y", "y-left", "y-right"),
        ("add", "add-left", "add-right"),
    )
    decisions = tuple(_decision(
        f"work132/merge-shared-{name}",
        (of.OccurrenceRef(tree.identifier, left),
         of.OccurrenceRef(tree.identifier, right)),
        (f"work132/shared-subterm/{name}",), (tree.identifier,),
        (f"shared-{name}-occurrence-pair",),
    ) for name, left, right in pairs)
    class_members = tuple(
        (f"scalar/{name}", decision.proposed_members)
        for (name, _left, _right), decision in zip(pairs, decisions, strict=True)
    ) + (("scalar/mul", (of.OccurrenceRef(tree.identifier, "mul-root"),)),)
    fold = of.build_operation_fold(
        "work135/scalar-tree-sharing-fold", CORE_SCHEMA,
        _tag("work135", "scalar-sharing-fold-presentation", 1), histories,
        stored_spec, candidate_spec, stored, candidate, decisions,
        class_members, CORE_MERGE_POLICY,
    )
    policy = _display_policy(
        _tag("work135", "scalar-source-lifted-display", 1),
        SCALAR_TREE, SCALAR_ADAPTER,
    )
    certificate = _certificate(
        "work135/scalar-sharing-certificate", fold, policy,
        ((tree, ("square", "log(x)+y", "tree-occurrences", 9)),),
        "work132/report/value-domain-JVP-cospan", False,
    )
    projection = (
        ("source_histories", 1), ("unfold_occurrences", 9),
        ("fold_classes", 5), ("source_incidences", 13),
        ("quotient_incidences", 10), ("display_support", 1),
        ("display_multiset", 1), ("explicit_DAG_occurrences", 6),
        ("semantic_DAG_nodes", 5), ("explicit_copy_cells", 1),
    )
    return of._seal(AdapterFixture(
        "fixture/work132-tree-DAG-copy", "scalar-eml", certificate,
        (dag, named), projection, "",
    ))


def _fixture_valid(row: object) -> bool:
    return _fails_closed(lambda: (
        of._seal_valid(row, AdapterFixture) and type(row.identifier) is str
        and bool(row.identifier) and type(row.component) is str and bool(row.component)
        and of.fold_certificate_valid(row.certificate)
        and type(row.related_histories) is tuple
        and all(of.history_valid(history) for history in row.related_histories)
        and type(row.neutral_projection) is tuple and bool(row.neutral_projection)
        and all(type(item) is tuple and len(item) == 2
                and type(item[0]) is str and of._canonical_value_valid(item[1])
                for item in row.neutral_projection)
    ))


def _view(
    identifier: str, component: str, carrier: of.Tag, representation: of.Tag,
    count: int, mode: str, evidence: str, deferred: bool,
) -> ImportedView:
    return of._seal(ImportedView(
        identifier, component, carrier, representation, count, mode,
        evidence, deferred, "",
    ))


def _comparison(
    identifier: str, source: str, target: str, kind: str,
    disposition: str, evidence: str,
) -> ComparisonRecord:
    return of._seal(ComparisonRecord(
        identifier, source, target, kind, disposition, evidence, "",
    ))


def _assemble_report() -> Work135OperationFoldReport:
    imports = build_frozen_imports()
    etp = build_work126_fixture()
    scalar = build_work132_fixture()
    views = (
        _view("view/work126-E4-paths", "etp", ETP_CARRIER,
              _tag("work126", "proof-path-syntax", 1), 5,
              "proof-relevant rewrite", "import/work126-proof-paths", False),
        _view("view/work132-source", "scalar-eml", SCALAR_TREE,
              _tag("work132", "source-scalar-syntax", 1), 5,
              "safe-real value/domain/JVP", "import/work132-scalar-jet", False),
        _view("view/work132-eml", "scalar-eml", SCALAR_TREE,
              _tag("work132", "pure-EML-tree", 1), 27,
              "safe-real value/domain/JVP", "import/work132-scalar-jet", True),
        _view("view/work132-direct5", "scalar-eml", SCALAR_TREE,
              _tag("work132", "direct-five-tree", 1), 7,
              "safe-real value/domain/JVP", "import/work132-scalar-jet", True),
        _view("view/work132-shared-DAG", "scalar-eml", SCALAR_DAG,
              _tag("work132", "explicit-copy-DAG", 1), 6,
              "source sharing only", "import/work132-scalar-jet", False),
    )
    comparisons = (
        _comparison("comparison/source-to-eml", "view/work132-source",
                    "view/work132-eml", "frozen-cospan-leg", "proved",
                    "work132/report/value-domain-JVP-cospan"),
        _comparison("comparison/source-to-direct5", "view/work132-source",
                    "view/work132-direct5", "frozen-cospan-leg", "proved",
                    "work132/report/value-domain-JVP-cospan"),
        _comparison("absence/eml-to-direct5", "view/work132-eml",
                    "view/work132-direct5", "absent-target-arrow", "not-claimed",
                    "work132/report/explicit-none"),
        _comparison("absence/etp-to-eml", "view/work126-E4-paths",
                    "view/work132-eml", "cross-component-arrow", "absent",
                    "work135/typed-component-boundary"),
    )
    return of._seal(Work135OperationFoldReport(
        WORK135_IDENTIFIER, CHARTER_PATH, CHARTER_SHA256,
        CORE_SOURCE_PATH, CORE_SOURCE_SHA256, imports, etp, scalar, views,
        comparisons, 0,
        (
            "no ETP-to-EML semantic, syntax, representation, or carrier arrow",
            "no Work44 occurrence fold until Work136",
            "no joint-display or self-witnessing theorem",
            "no partition-forest identification",
            "no geometric realization or metric claim",
            "no historical result or presentation status changed",
        ), "",
    ))


def build_work135_operation_fold_report() -> Work135OperationFoldReport:
    report = _assemble_report()
    if not verify_work135_operation_fold_report(
        report, replay_sources=False, enforce_release_digest=False,
    ):
        raise AssertionError("invalid Work-135 operation-fold report")
    return report


def verify_work135_operation_fold_report(
    report: object, *, replay_sources: bool = False,
    enforce_release_digest: bool = True,
) -> bool:
    def check() -> bool:
        if not (
            of._seal_valid(report, Work135OperationFoldReport)
            and report == _assemble_report()
            and report.identifier == WORK135_IDENTIFIER
            and report.charter_path == CHARTER_PATH
            and report.charter_sha256 == CHARTER_SHA256
            and report.core_source_path == CORE_SOURCE_PATH
            and report.core_source_sha256 == CORE_SOURCE_SHA256
            and verify_frozen_imports(report.imports, replay_sources=replay_sources)
            and _fixture_valid(report.etp_fixture)
            and _fixture_valid(report.scalar_fixture)
            and type(report.views) is tuple and len(report.views) == 5
            and all(of._seal_valid(row, ImportedView) for row in report.views)
            and type(report.comparisons) is tuple and len(report.comparisons) == 4
            and all(of._seal_valid(row, ComparisonRecord) for row in report.comparisons)
            and report.positive_cross_component_arrows == 0
            and type(report.retained_nonclaims) is tuple
            and len(report.retained_nonclaims) == 6
        ):
            return False
        views = {row.identifier: row for row in report.views}
        positive = tuple(row for row in report.comparisons
                         if row.disposition == "proved")
        if not (
            {row.identifier for row in positive}
                == {"comparison/source-to-eml", "comparison/source-to-direct5"}
            and all(views[row.source_view].component == views[row.target_view].component
                    for row in positive)
            and any(row.identifier == "absence/etp-to-eml"
                    and row.disposition == "absent" for row in report.comparisons)
            and any(row.identifier == "absence/eml-to-direct5"
                    and row.disposition == "not-claimed" for row in report.comparisons)
        ):
            return False
        etp = dict(report.etp_fixture.neutral_projection)
        scalar = dict(report.scalar_fixture.neutral_projection)
        etp_fold = report.etp_fixture.certificate.fold
        scalar_fold = report.scalar_fixture.certificate.fold
        if not (
            (etp["source_histories"], etp["unfold_occurrences"],
             etp["fold_classes"], etp["declared_comparison_cells"]) == (2, 5, 4, 0)
            and (etp["source_incidences"], etp["quotient_incidences"])
                == (len(etp_fold.unfold.incidence_refs), len(etp_fold.incidences))
            and (scalar["unfold_occurrences"], scalar["fold_classes"],
                 scalar["semantic_DAG_nodes"], scalar["explicit_copy_cells"])
                == (9, 5, 5, 1)
            and (scalar["source_incidences"], scalar["quotient_incidences"])
                == (len(scalar_fold.unfold.incidence_refs), len(scalar_fold.incidences))
            and sum(1 for row in report.scalar_fixture.related_histories
                    for occurrence in row.occurrences
                    if occurrence.operation == _tag("work132", "copy", 1)) == 1
        ):
            return False
        children = (
            *(row.digest for row in report.imports),
            report.etp_fixture.digest, report.scalar_fixture.digest,
            *(row.digest for row in report.views),
            *(row.digest for row in report.comparisons),
        )
        return not enforce_release_digest or (
            EXPECTED_CHILD_DIGESTS == children
            and report.digest == EXPECTED_REPORT_DIGEST
            and hashlib.sha256((_root() / CHARTER_PATH).read_bytes()).hexdigest()
                == CHARTER_SHA256
            and hashlib.sha256((_root() / CORE_SOURCE_PATH).read_bytes()).hexdigest()
                == CORE_SOURCE_SHA256
        )
    return _fails_closed(check)


def self_check() -> bool:
    return verify_work135_operation_fold_report(
        build_work135_operation_fold_report(), replay_sources=True,
        enforce_release_digest=bool(EXPECTED_REPORT_DIGEST),
    )
