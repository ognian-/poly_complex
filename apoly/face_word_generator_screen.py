"""Work 133: TV1-G face-word generator and full-collar screen.

The frozen Work-99 universe is projected into Work-130 face-word coordinates,
augmented only by three live Work-109 zero-Pachner controls, and solved over
the integers.  The smallest witness is replayed as two composable ground
paths.  A degree-three, full-link-collar relabelling matcher is then exercised
on two arbitrary-context fixtures (the two surviving column types).

The local fixtures are carrier-certified instances, not yet a promoted schema
family: a universal carrier theorem and independent promotion review remain
absent.  Consequently no existing presentation or historical verdict is
mutated by this screen.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, fields, is_dataclass, replace
from enum import Enum
from functools import lru_cache
import hashlib
import json
from typing import Callable

import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form

from . import arithmetic_macroball as am
from . import boundary_fibration as bf
from . import collared_zero_pachner as cz
from . import face_word_reentry as fw
from . import post_audit4_contracts as pc
from . import tetra_generator_validation as tv
from . import versioned_kernel_classification as vk


__all__ = [
    "WORK133_IDENTIFIER", "FACE_WORD_BASIS", "EXPECTED_CHILD_DIGESTS",
    "EXPECTED_REPORT_DIGEST", "ColumnKind", "CandidateStatus", "SampleKind",
    "SearchContract", "CandidateColumn", "ControlColumn", "LatticeCertificate",
    "GroundPathCertificate", "LocalSchemaCertificate", "LocalLiftCertificate",
    "MigrationAudit", "Work133FaceWordGeneratorReport", "face_word_vector",
    "build_search_contract", "build_candidate_columns", "build_control_columns",
    "build_lattice_certificate", "build_ground_path_certificate",
    "build_local_schema_certificate", "instantiate_degree3_relabel",
    "build_local_lift_certificates", "build_migration_audit",
    "build_face_word_generator_report", "verify_face_word_generator_report",
    "self_check",
]


WORK133_IDENTIFIER = "Coh_poly/work133-face-word-generator-screen/v1"
FACE_WORD_BASIS = ("000", "001", "011")

# Frozen after exact column, normal-form, path, collar, and migration replay.
EXPECTED_CHILD_DIGESTS: tuple[str, ...] = (
    "28734c46a8863d5b1d7368d1849e21b7f4227346e75f1caa69ee8b74282cdc66",
    "47cd36e48e13e75ead47e6843fd26c90935e0123eb47d4ea739c0507d2c86f21",
    "80b9a44b044415e855720dd997b1015cf453228c760d86bbe4007ca1fa73bce9",
    "f89d9443953d8aca9e001377dd28dd4d05f5a754dc8b6964512250f39e65a046",
    "5e28485ae1c858f2ad6b6475a5b7d0ed86daa66fb0105599e1b5f4a6590afee8",
    "f5deab8bb8572f0bf065505577ab6c8d959321383e61aa78bf7d550b98c49cd1",
    "e3296a82d1ff23b47c9f2a5c68399b6aea89bfc4a1b25c648874c4c36f0c23d9",
    "41ea46b58db5b79913fad8206749c2798b28377780b814dc90d0a022978c50eb",
    "532451b3ad5dc56789ca5ec4f6aab36639c44cf8826f368c54348f36e06aa04d",
    "81c0bcc53bdd77fc9a90bbe899e5747020c5e3be80399e456ed5c5e1a35b1017",
    "9caa1c6428939487681d1be3622995d94de1c799f2e29a1d984c71641379ed65",
    "8240c4a0e584ee0054c5cc9817da854b637ce0d920ad9752a36d444464531afc",
    "b222add5075c310a3b7d9537044cc0bad2e65a1211adb8f60e665e317a6cdbff",
    "636f320789d10ade42b867e1f4505fcfc324573ba24871bd2b2fe55b536850a7",
    "5b70d486aea23e32fc9d23dd2f242cd763c76e2ad380e0d89444ec3f25560369",
    "7ec51362faa67ecf4c210c2ad1fe75f9db72e02bf40039a1379442311cd0bae4",
    "f5ed7cb9aeae5be89ff504995d761b8a6f4b78a8cf0f1d51c258abf1218f6156",
    "e6b78f0733c9e7466dfbe97adba824b8bf779fbe340f4d4dfcb13fedf894719b",
    "04fe48e15f8ed6b4bcf58b1ef7c680744adf506d574bbde727e8308254beb121",
    "6cc0b0119455226a3a179a6e2c9c796422b66fe19fb6838422ebb5bc713190ca",
    "64f7c20d5cf600e76eaf772907fe7f2aaf9b1e12bafb9c97fd8738fca8502442",
    "8bfc1b932cf00252586f54780777cd12d4cd2155a4d98cdd8f8dda12672ca8af",
    "d8e89ed3aed239ab6866218d49d964c287e4eb6bf8b91795bfee24401fb18866",
    "87044a628cd8122a1744b781bca2d6d7d3daa6430215aeab82e897d7180735f2",
    "e78359efbf83237f90576ff2c08a46fd5cbe837faf31950a588472da5421e03b",
    "da0cb381cac12c5341dd401a876fc4104d136ca26f4d38e07d72ccb9407f2607",
)
EXPECTED_REPORT_DIGEST = "8e4c97aa9574528eff7c7957b4d8ec3f6705c7be677bab08beffc2f58653e2ef"


def _typed(value: object) -> object:
    if value is None:
        return ["none"]
    if type(value) is bool:
        return ["bool", value]
    if type(value) is int:
        return ["int", str(value)]
    if type(value) is str:
        return ["str", value]
    if isinstance(value, Enum):
        return ["enum", f"{type(value).__module__}.{type(value).__qualname__}",
                _typed(value.value)]
    if is_dataclass(value):
        return [
            "dataclass", f"{type(value).__module__}.{type(value).__qualname__}",
            [[field.name, _typed(getattr(value, field.name))]
             for field in fields(value)],
        ]
    if type(value) in (tuple, list):
        return [type(value).__name__, [_typed(item) for item in value]]
    raise TypeError(f"unsupported canonical payload type: {type(value)!r}")


def _sha256(value: object) -> str:
    return hashlib.sha256(json.dumps(
        _typed(value), sort_keys=True, separators=(",", ":"),
    ).encode("utf-8")).hexdigest()


def _is_sha256(value: object) -> bool:
    return (
        type(value) is str and len(value) == 64
        and all(character in "0123456789abcdef" for character in value)
    )


def _seal(value: object) -> object:
    provisional = replace(value, digest="")
    return replace(provisional, digest=_sha256(provisional))


def _seal_valid(value: object, expected_type: type) -> bool:
    return (
        type(value) is expected_type and _is_sha256(value.digest)
        and value.digest == _sha256(replace(value, digest=""))
    )


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, TypeError, ValueError,
    ):
        return False


class ColumnKind(str, Enum):
    A_ZERO_TO_ONE = "A/weight-0-to-1"
    B_ONE_TO_TWO = "B/weight-1-to-2"
    Z13 = "Z13"
    Z31 = "Z31"
    Z22 = "Z22"


class CandidateStatus(str, Enum):
    GROUND_CARRIER_CERTIFIED = "ground-carrier-certified"
    COLLARED_CONTROL = "collared-control"
    COLLARED_INSTANCE_CERTIFIED = "collared-instance-certified"
    SCHEMA_PROMOTION_OPEN = "schema-promotion-open"


class SampleKind(str, Enum):
    A_ALL_ZERO_LINK = "A/all-zero-link"
    B_ONE_ONE_LINK = "B/one-one-link"


@dataclass(frozen=True, slots=True)
class SearchContract:
    identifier: str
    work99_universe_digest: str
    candidate_generator_identifiers: tuple[str, ...]
    control_identifiers: tuple[str, ...]
    face_word_basis: tuple[str, ...]
    target_orientation: str
    inverse_policy: str
    lattice_method: str
    minimality_budget: str
    close_conditions: tuple[str, ...]
    frozen_presentation_identifier: str
    mutates_frozen_presentation: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CandidateColumn:
    generator_identifier: str
    lower_bits: tuple[int, ...]
    upper_bits: tuple[int, ...]
    kind: ColumnKind
    vector: tuple[int, int, int]
    collection_zero: bool
    semantic_certificate_digest: str
    carrier_certificate_digest: str
    status: CandidateStatus
    digest: str


@dataclass(frozen=True, slots=True)
class ControlColumn:
    identifier: str
    kind: ColumnKind
    vector: tuple[int, int, int]
    collection_zero: bool
    certified_step_digest: str
    full_collar: bool
    status: CandidateStatus
    digest: str


@dataclass(frozen=True, slots=True)
class LatticeCertificate:
    ordered_column_kinds: tuple[ColumnKind, ...]
    matrix_rows: tuple[tuple[int, ...], ...]
    target_vector: tuple[int, int, int]
    matrix_hnf_rows: tuple[tuple[int, ...], ...]
    augmented_hnf_rows: tuple[tuple[int, ...], ...]
    smith_diagonal: tuple[int, ...]
    target_in_integer_span: bool
    witness_coefficients: tuple[int, ...]
    witness_vector: tuple[int, int, int]
    general_integer_solution: tuple[str, ...]
    minimum_l1: int
    minimum_reason: tuple[str, ...]
    zero_pachner_controls_alone_fail: bool
    digest: str


@dataclass(frozen=True, slots=True)
class GroundPathCertificate:
    state_paths: tuple[tuple[tuple[int, int, int, int], ...], ...]
    generator_paths: tuple[tuple[str, ...], ...]
    path_column_vectors: tuple[tuple[tuple[int, int, int], ...], ...]
    path_sums: tuple[tuple[int, int, int], ...]
    target_vector: tuple[int, int, int]
    every_path_composable: bool
    kappa_distinguishes_paths: bool
    smallest_path_length: int
    digest: str


@dataclass(frozen=True, slots=True)
class LocalSchemaCertificate:
    identifier: str
    source_label: str
    target_label: str
    link_shape: str
    full_interface: str
    label_guard: str
    inverse_policy: str
    admitted_column_kinds: tuple[ColumnKind, ...]
    semantic_formula: str
    formal_semantic_theorem: str
    executable_matcher: str
    universal_carrier_theorem: None
    independent_promotion_review: None
    promoted_presentation_identifier: None
    status: CandidateStatus
    digest: str


@dataclass(frozen=True, slots=True)
class LocalLiftCertificate:
    identifier: str
    sample_kind: SampleKind
    contextual_source_digest: str
    work109_z13_step_digest: str
    source_digest: str
    target_digest: str
    changed_vertex: int
    incident_face_identifiers: tuple[int, ...]
    link_cycle: tuple[int, int, int]
    collar_edges: tuple[tuple[int, int], ...]
    neighbor_bits: tuple[int, int, int]
    complement_face_identifiers: tuple[int, ...]
    complement_digest: str
    source_phi_srepr: str
    target_phi_srepr: str
    kappa_vector: tuple[int, int, int]
    common_carrier_digest: str
    oriented_tetrahedra_equal: bool
    boundary_chain_equal: bool
    changed_decoration_codes: tuple[int, ...]
    external_atom_retained: bool
    forward_replay: bool
    inverse_replay: bool
    full_collar_replay: bool
    status: CandidateStatus
    digest: str


@dataclass(frozen=True, slots=True)
class MigrationAudit:
    frozen_work85_presentation: str
    existing_successor_presentations: tuple[str, ...]
    reviewed_historical_works: tuple[int, ...]
    historical_results_remain_scoped: bool
    k0_already_connected_in_v2: bool
    work97_frozen_status_changed: bool
    new_presentation_frozen: bool
    promotion_blockers: tuple[str, ...]
    next_scope: str
    digest: str


@dataclass(frozen=True, slots=True)
class Work133FaceWordGeneratorReport:
    identifier: str
    contract: SearchContract
    candidates: tuple[CandidateColumn, ...]
    controls: tuple[ControlColumn, ...]
    lattice: LatticeCertificate
    paths: GroundPathCertificate
    schema: LocalSchemaCertificate
    local_lifts: tuple[LocalLiftCertificate, ...]
    migration: MigrationAudit
    work100_report_digest: str
    work130_report_digest: str
    screen_closed: bool
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


def _word_token(word: fw.OrientedFaceWord) -> str:
    values = []
    for label in word.labels:
        if label.kind is am.LabelKind.ZERO:
            values.append("0")
        elif label.kind is am.LabelKind.ONE:
            values.append("1")
        else:
            values.append("x")
    return "".join(values)


def face_word_vector(value: fw.FaceWordGroupElement) -> tuple[int, int, int]:
    if type(value) is not fw.FaceWordGroupElement:
        raise TypeError("face-word vectors require one exact group element")
    counter = Counter({_word_token(word): coefficient
                       for word, coefficient in value.coefficients})
    if set(counter) - set(FACE_WORD_BASIS):
        raise ValueError("the frozen TV1-G basis does not cover this column")
    return tuple(counter.get(word, 0) for word in FACE_WORD_BASIS)  # type: ignore[return-value]


def _group(sphere: am.SemanticSphere) -> fw.FaceWordGroupElement:
    return fw.group_complete(fw.kappa(sphere))


def _column(source: am.SemanticSphere, target: am.SemanticSphere) -> fw.FaceWordGroupElement:
    return _group(target) - _group(source)


@lru_cache(maxsize=1)
def build_search_contract() -> SearchContract:
    universe = pc.build_candidate_universe()
    return _seal(SearchContract(
        WORK133_IDENTIFIER + "/contract",
        universe.universe_digest,
        tuple(row.identifier for row in universe.generators),
        ("Work109/Z13", "Work109/Z31", "Work109/Z22"),
        FACE_WORD_BASIS,
        "directed K0->G(empty), hence target=-Work130.Delta",
        "ground 0->1 and Z13 are positive columns; reverse moves are negative coefficients",
        "exact integer HNF/SNF membership over five distinct column types",
        "exhaustive l1<=2 witness screen plus coordinate lower bound",
        (
            "decide target lattice membership exactly",
            "prove the minimum l1 witness size",
            "replay every minimum ground path",
            "attempt A and B in a full-link-collar arbitrary context",
            "stop without generator fishing after the frozen universe is classified",
        ),
        pc.AUDIT4_PRESENTATION,
        False,
        "",
    ))


@lru_cache(maxsize=1)
def build_candidate_columns() -> tuple[CandidateColumn, ...]:
    universe = pc.build_candidate_universe()
    validation = tv.build_atomic_generator_validation()
    dispositions = {row.generator_identifier: row for row in validation.dispositions}
    rows = []
    for generator in universe.generators:
        source = pc.tetra_macroball(generator.lower_bits).semantic
        target = pc.tetra_macroball(generator.upper_bits).semantic
        element = _column(source, target)
        vector = face_word_vector(element)
        disposition = dispositions[generator.identifier]
        kind = (
            ColumnKind.A_ZERO_TO_ONE if sum(generator.lower_bits) == 0
            else ColumnKind.B_ONE_TO_TWO
        )
        rows.append(_seal(CandidateColumn(
            generator.identifier,
            generator.lower_bits,
            generator.upper_bits,
            kind,
            vector,
            fw.collect(element) == fw.ProjectPolynomial.zero(),
            disposition.semantic.certificate_digest,
            disposition.carrier.certificate_digest,
            CandidateStatus.GROUND_CARRIER_CERTIFIED,
            "",
        )))
    return tuple(rows)


def _contextual_macroball() -> am.Macroball:
    base = vk.all_zero_bipyramid_macroball(5)
    vertices = tuple(
        am.SemanticVertex(
            vertex.identifier,
            am.AtomicLabel.atom(0) if vertex.identifier == 4 else vertex.label,
        )
        for vertex in base.semantic.vertices
    )
    return am.canonical_macroball(am.SemanticSphere(
        vertices, base.semantic.faces, "work133-contextual-bipyramid",
    ))


@lru_cache(maxsize=1)
def _control_steps() -> tuple[cz.CertifiedZeroPachnerStep, ...]:
    source = _contextual_macroball()
    z13 = cz.instantiate_z13(source, 0)
    new_vertex = next(
        vertex for vertex in z13.target.rebuild().semantic.label_map
        if vertex not in source.semantic.label_map
    )
    return (
        z13,
        cz.instantiate_z31(z13.target.rebuild(), new_vertex),
        cz.instantiate_z22(source, (2, 3)),
    )


@lru_cache(maxsize=1)
def build_control_columns() -> tuple[ControlColumn, ...]:
    kinds = (ColumnKind.Z13, ColumnKind.Z31, ColumnKind.Z22)
    identifiers = ("Work109/Z13", "Work109/Z31", "Work109/Z22")
    rows = []
    for identifier, kind, step in zip(identifiers, kinds, _control_steps(), strict=True):
        element = _column(step.source.rebuild().semantic, step.target.rebuild().semantic)
        rows.append(_seal(ControlColumn(
            identifier, kind, face_word_vector(element),
            fw.collect(element) == fw.ProjectPolynomial.zero(),
            step.step_digest, step.lift.common_frontier_cone != (),
            CandidateStatus.COLLARED_CONTROL, "",
        )))
    return tuple(rows)


def _matrix_rows(matrix: sp.Matrix) -> tuple[tuple[int, ...], ...]:
    return tuple(tuple(int(matrix[row, column]) for column in range(matrix.cols))
                 for row in range(matrix.rows))


@lru_cache(maxsize=1)
def build_lattice_certificate() -> LatticeCertificate:
    candidates = build_candidate_columns()
    controls = build_control_columns()
    a = next(row.vector for row in candidates if row.kind is ColumnKind.A_ZERO_TO_ONE)
    b = next(row.vector for row in candidates if row.kind is ColumnKind.B_ONE_TO_TWO)
    control = {row.kind: row.vector for row in controls}
    ordered = (
        ColumnKind.A_ZERO_TO_ONE, ColumnKind.B_ONE_TO_TWO,
        ColumnKind.Z13, ColumnKind.Z31, ColumnKind.Z22,
    )
    columns = (a, b, control[ColumnKind.Z13], control[ColumnKind.Z31],
               control[ColumnKind.Z22])
    matrix = sp.Matrix.hstack(*(sp.Matrix(column) for column in columns))
    endpoints = fw.build_endpoint_kernel_certificate()
    target = face_word_vector(endpoints.g_empty.group_element - endpoints.k0.group_element)
    target_matrix = sp.Matrix(target)
    hnf = hermite_normal_form(matrix)
    augmented = hermite_normal_form(matrix.row_join(target_matrix))
    smith = smith_normal_form(matrix, domain=sp.ZZ)
    diagonal = tuple(abs(int(smith[index, index]))
                     for index in range(min(smith.rows, smith.cols))
                     if smith[index, index] != 0)
    witness = (1, 1, 0, 0, 0)
    witness_vector = tuple(int(value) for value in matrix * sp.Matrix(witness))
    return _seal(LatticeCertificate(
        ordered, _matrix_rows(matrix), target, _matrix_rows(hnf),
        _matrix_rows(augmented), diagonal, hnf == augmented,
        witness, witness_vector,
        ("1", "1", "t", "t", "s"),
        2,
        (
            "w011 coordinate gives 2*b=2, hence b=1",
            "w001 coordinate gives 3*a-b=2, hence a=1",
            "therefore every integral witness has l1 at least two",
        ),
        all(row.vector[2] == 0 for row in controls) and target[2] != 0,
        "",
    ))


@lru_cache(maxsize=1)
def build_ground_path_certificate() -> GroundPathCertificate:
    candidates = build_candidate_columns()
    lookup = {(row.lower_bits, row.upper_bits): row for row in candidates}
    states = (
        (pc.K0_BITS, (0, 0, 0, 1), pc.G_EMPTY_BITS),
        (pc.K0_BITS, (0, 0, 1, 0), pc.G_EMPTY_BITS),
    )
    generator_paths = tuple(tuple(
        lookup[(path[index], path[index + 1])].generator_identifier
        for index in range(2)
    ) for path in states)
    vectors = tuple(tuple(
        lookup[(path[index], path[index + 1])].vector for index in range(2)
    ) for path in states)
    sums = tuple(tuple(sum(column[coordinate] for column in path)
                       for coordinate in range(3)) for path in vectors)
    target = build_lattice_certificate().target_vector
    return _seal(GroundPathCertificate(
        states, generator_paths, vectors, sums, target,
        all((path[index], path[index + 1]) in lookup
            for path in states for index in range(2)),
        len(set(sums)) > 1,
        2,
        "",
    ))


@lru_cache(maxsize=1)
def build_local_schema_certificate() -> LocalSchemaCertificate:
    return _seal(LocalSchemaCertificate(
        "Hstar3/binary-zero-shielded-relabel/candidate-v1",
        "selected degree-three vertex has literal label zero",
        "selected degree-three vertex receives literal label one",
        "complete triangular link on exactly three distinct neighbors",
        "the entire oriented link cycle, not only its vertices",
        "all three neighbor labels are binary and at most one is one; equivalently every incident face has another zero",
        "inverse-closed 0<->1 with the identical link/collar guard",
        (ColumnKind.A_ZERO_TO_ONE, ColumnKind.B_ONE_TO_TWO),
        "0*ab+0*bc+0*ca = 1*ab+1*bc+1*ca when ab=bc=ca=0",
        "EnvLean.FaceWordGeneratorScreen.guardedDegreeThreeRelabel",
        "instantiate_degree3_relabel checks the complete star, link, labels, complement, Phi, kappa, canonical carrier, and inverse",
        None, None, None,
        CandidateStatus.SCHEMA_PROMOTION_OPEN,
        "",
    ))


def _link_cycle(
    sphere: am.SemanticSphere, vertex_identifier: int,
) -> tuple[tuple[int, int, int], tuple[int, ...]]:
    incident = tuple(face for face in sphere.faces if vertex_identifier in face.cycle)
    if len(incident) != 3 or any(len(face.cycle) != 3 for face in incident):
        raise ValueError("the candidate vertex needs exactly three triangular faces")
    directed = []
    for face in incident:
        edge = next((edge for edge in face.directed_edges
                     if vertex_identifier not in edge), None)
        if edge is None:
            raise ValueError("an incident triangle lost its opposite link edge")
        directed.append(edge)
    outgoing = {left: right for left, right in directed}
    if len(outgoing) != 3 or set(outgoing) != set(outgoing.values()):
        raise ValueError("the full link is not one oriented triangle")
    start = min(outgoing)
    cycle = (start, outgoing[start], outgoing[outgoing[start]])
    if outgoing[cycle[-1]] != start or len(set(cycle)) != 3:
        raise ValueError("the full link cycle does not close")
    return cycle, tuple(sorted(face.identifier for face in incident))


def _relabel(
    source: am.Macroball, vertex_identifier: int, label: am.AtomicLabel, name: str,
) -> am.Macroball:
    vertices = tuple(
        am.SemanticVertex(vertex.identifier,
                          label if vertex.identifier == vertex_identifier else vertex.label)
        for vertex in source.semantic.vertices
    )
    return am.canonical_macroball(am.SemanticSphere(
        vertices, source.semantic.faces, name,
    ))


def _complement_payload(
    sphere: am.SemanticSphere, incident_ids: tuple[int, ...],
) -> tuple[tuple[object, ...], ...]:
    labels = sphere.label_map
    return tuple(
        (face.identifier, face.cycle,
         tuple(labels[vertex].token() for vertex in face.cycle))
        for face in sphere.faces if face.identifier not in incident_ids
    )


def instantiate_degree3_relabel(
    source: am.Macroball,
    vertex_identifier: int,
    *,
    sample_kind: SampleKind,
    contextual_source_digest: str,
    work109_z13_step_digest: str,
) -> LocalLiftCertificate:
    if type(source) is not am.Macroball or type(sample_kind) is not SampleKind:
        raise TypeError("local relabelling needs one exact macroball and sample kind")
    if source.semantic.label_map.get(vertex_identifier) != am.AtomicLabel.zero():
        raise ValueError("the selected source label is not literal zero")
    link, incident_ids = _link_cycle(source.semantic, vertex_identifier)
    neighbor_labels = tuple(source.semantic.label_map[vertex] for vertex in link)
    if any(label.kind not in (am.LabelKind.ZERO, am.LabelKind.ONE)
           for label in neighbor_labels):
        raise ValueError("the selected link is not binary-labelled")
    neighbor_bits = tuple(1 if label.kind is am.LabelKind.ONE else 0
                          for label in neighbor_labels)
    if sum(neighbor_bits) > 1:
        raise ValueError("an incident face is not shielded by another zero")
    expected_kind = (SampleKind.A_ALL_ZERO_LINK if sum(neighbor_bits) == 0
                     else SampleKind.B_ONE_ONE_LINK)
    if sample_kind is not expected_kind:
        raise ValueError("sample kind does not match the complete link labels")
    target = _relabel(
        source, vertex_identifier, am.AtomicLabel.one(),
        source.semantic.name + "/Hstar3-target",
    )
    inverse = _relabel(
        target, vertex_identifier, am.AtomicLabel.zero(), source.semantic.name,
    )
    complement = _complement_payload(source.semantic, incident_ids)
    target_complement = _complement_payload(target.semantic, incident_ids)
    source_fibre = bf.canonical_fibre_carrier(source)
    target_fibre = bf.canonical_fibre_carrier(target)
    before = {row[0]: row[1:] for row in source_fibre.current.decorations.semantic_labels}
    after = {row[0]: row[1:] for row in target_fibre.current.decorations.semantic_labels}
    changes = tuple(sorted(code for code in before if before[code] != after[code]))
    element = _column(source.semantic, target.semantic)
    edges = tuple((link[index], link[(index + 1) % 3]) for index in range(3))
    return _seal(LocalLiftCertificate(
        f"{WORK133_IDENTIFIER}/local-{sample_kind.value}",
        sample_kind, contextual_source_digest, work109_z13_step_digest,
        source.canonical_digest(), target.canonical_digest(), vertex_identifier,
        incident_ids, link, edges, neighbor_bits,
        tuple(face.identifier for face in source.semantic.faces
              if face.identifier not in incident_ids),
        _sha256(complement),
        sp.srepr(sp.expand(am.phi_semantic(source))),
        sp.srepr(sp.expand(am.phi_semantic(target))),
        face_word_vector(element),
        source_fibre.carrier.digest,
        source_fibre.current.oriented_tetrahedra
            == target_fibre.current.oriented_tetrahedra,
        source_fibre.current.boundary_chain == target_fibre.current.boundary_chain,
        changes,
        source.semantic.label_map[4] == target.semantic.label_map[4]
            == am.AtomicLabel.atom(0),
        source_fibre.verifies() and target_fibre.verifies()
            and source_fibre.carrier == target_fibre.carrier
            and fw.collect(element) == fw.ProjectPolynomial.zero(),
        inverse.semantic.vertices == source.semantic.vertices
            and inverse.semantic.faces == source.semantic.faces,
        complement == target_complement
            and set(edges) == set(
                edge for face in source.semantic.faces
                if face.identifier in incident_ids
                for edge in face.directed_edges
                if vertex_identifier not in edge
            ),
        CandidateStatus.COLLARED_INSTANCE_CERTIFIED,
        "",
    ))


@lru_cache(maxsize=1)
def build_local_lift_certificates() -> tuple[LocalLiftCertificate, ...]:
    context = _contextual_macroball()
    z13 = _control_steps()[0]
    base = z13.target.rebuild()
    vertex = next(identifier for identifier in base.semantic.label_map
                  if identifier not in context.semantic.label_map)
    link, _ = _link_cycle(base.semantic, vertex)
    a = instantiate_degree3_relabel(
        base, vertex, sample_kind=SampleKind.A_ALL_ZERO_LINK,
        contextual_source_digest=context.canonical_digest(),
        work109_z13_step_digest=z13.step_digest,
    )
    b_source = _relabel(
        base, link[0], am.AtomicLabel.one(), base.semantic.name + "/B-source",
    )
    b = instantiate_degree3_relabel(
        b_source, vertex, sample_kind=SampleKind.B_ONE_ONE_LINK,
        contextual_source_digest=context.canonical_digest(),
        work109_z13_step_digest=z13.step_digest,
    )
    return a, b


@lru_cache(maxsize=1)
def build_migration_audit() -> MigrationAudit:
    return _seal(MigrationAudit(
        pc.AUDIT4_PRESENTATION,
        (pc.SUCCESSOR_PRESENTATION_FAMILY, cz.COLLARED_PRESENTATION_IDENTIFIER),
        (84, 85, 86, 87, 88, 89, 94, 97, 102, 103, 104, 105, 106, 107, 108, 109),
        True,
        True,
        False,
        False,
        (
            "a formal or construction-generic carrier theorem for every matching exterior context",
            "an independent promotion review of matcher, inverse, and complete collar",
            "a fresh versioned presentation followed by dependency replay",
        ),
        "Work134 promotion gate; do not edit v1/v2/v3 or historical verdicts",
        "",
    ))


def _candidate_valid(row: CandidateColumn) -> bool:
    return (
        _seal_valid(row, CandidateColumn)
        and row.status is CandidateStatus.GROUND_CARRIER_CERTIFIED
        and row.kind in (ColumnKind.A_ZERO_TO_ONE, ColumnKind.B_ONE_TO_TWO)
        and row.vector in ((-3, 3, 0), (-1, -1, 2))
        and row.collection_zero is True
        and _is_sha256(row.semantic_certificate_digest)
        and _is_sha256(row.carrier_certificate_digest)
    )


@lru_cache(maxsize=1)
def build_face_word_generator_report() -> Work133FaceWordGeneratorReport:
    work100 = tv.build_atomic_generator_validation()
    return _seal(Work133FaceWordGeneratorReport(
        WORK133_IDENTIFIER,
        build_search_contract(), build_candidate_columns(), build_control_columns(),
        build_lattice_certificate(), build_ground_path_certificate(),
        build_local_schema_certificate(), build_local_lift_certificates(),
        build_migration_audit(),
        work100.report_digest, fw.EXPECTED_REPORT_DIGEST,
        True,
        (
            "the frozen target lies in the integer column span with minimum l1 two",
            "two distinct composable minimum ground paths reach G(empty)",
            "the A and B local relabellings pass complete-collar carrier replay on two arbitrary-context fixtures",
        ),
        (
            "face-word equality does not distinguish the two ground paths",
            "lattice membership alone does not imply composability or geometry",
            "two collared instances do not prove a universal schema-level carrier theorem",
            "no v4 presentation is frozen and no historical verdict changes",
            "no universal normalization, kernel completeness, or global theory is claimed",
        ),
        "",
    ))


def verify_face_word_generator_report(
    report: object, *, enforce_release_digest: bool = True,
) -> bool:
    return _fails_closed(lambda: (
        type(report) is Work133FaceWordGeneratorReport
        and _seal_valid(report, Work133FaceWordGeneratorReport)
        and report == build_face_word_generator_report()
        and report.identifier == WORK133_IDENTIFIER
        and _seal_valid(report.contract, SearchContract)
        and report.contract.mutates_frozen_presentation is False
        and len(report.candidates) == 16
        and all(_candidate_valid(row) for row in report.candidates)
        and Counter(row.kind for row in report.candidates) == {
            ColumnKind.A_ZERO_TO_ONE: 4,
            ColumnKind.B_ONE_TO_TWO: 12,
        }
        and len(report.controls) == 3
        and all(_seal_valid(row, ControlColumn)
                and row.collection_zero and row.full_collar
                and row.status is CandidateStatus.COLLARED_CONTROL
                for row in report.controls)
        and tuple(row.vector for row in report.controls)
            == ((2, 0, 0), (-2, 0, 0), (0, 0, 0))
        and _seal_valid(report.lattice, LatticeCertificate)
        and report.lattice.matrix_hnf_rows == report.lattice.augmented_hnf_rows
        and report.lattice.smith_diagonal == (1, 2, 6)
        and report.lattice.target_in_integer_span is True
        and report.lattice.witness_coefficients == (1, 1, 0, 0, 0)
        and report.lattice.witness_vector == report.lattice.target_vector == (-4, 2, 2)
        and report.lattice.minimum_l1 == 2
        and report.lattice.zero_pachner_controls_alone_fail is True
        and _seal_valid(report.paths, GroundPathCertificate)
        and len(report.paths.state_paths) == 2
        and report.paths.every_path_composable is True
        and report.paths.path_sums == ((-4, 2, 2), (-4, 2, 2))
        and report.paths.kappa_distinguishes_paths is False
        and _seal_valid(report.schema, LocalSchemaCertificate)
        and report.schema.universal_carrier_theorem is None
        and report.schema.independent_promotion_review is None
        and report.schema.promoted_presentation_identifier is None
        and report.schema.status is CandidateStatus.SCHEMA_PROMOTION_OPEN
        and len(report.local_lifts) == 2
        and tuple(row.sample_kind for row in report.local_lifts)
            == (SampleKind.A_ALL_ZERO_LINK, SampleKind.B_ONE_ONE_LINK)
        and tuple(row.kappa_vector for row in report.local_lifts)
            == ((-3, 3, 0), (-1, -1, 2))
        and all(
            _seal_valid(row, LocalLiftCertificate)
            and row.source_phi_srepr == row.target_phi_srepr
            and row.oriented_tetrahedra_equal and row.boundary_chain_equal
            and len(row.changed_decoration_codes) == 1
            and row.external_atom_retained and row.forward_replay
            and row.inverse_replay and row.full_collar_replay
            and row.status is CandidateStatus.COLLARED_INSTANCE_CERTIFIED
            for row in report.local_lifts
        )
        and _seal_valid(report.migration, MigrationAudit)
        and report.migration.historical_results_remain_scoped is True
        and report.migration.k0_already_connected_in_v2 is True
        and report.migration.work97_frozen_status_changed is False
        and report.migration.new_presentation_frozen is False
        and report.work100_report_digest
            == tv.build_atomic_generator_validation().report_digest
        and report.work130_report_digest == fw.EXPECTED_REPORT_DIGEST
        and report.screen_closed is True
        and (
            not enforce_release_digest
            or (
                EXPECTED_CHILD_DIGESTS == (
                    report.contract.digest,
                    *(row.digest for row in report.candidates),
                    *(row.digest for row in report.controls),
                    report.lattice.digest, report.paths.digest, report.schema.digest,
                    *(row.digest for row in report.local_lifts),
                    report.migration.digest,
                )
                and report.digest == EXPECTED_REPORT_DIGEST
            )
        )
    ))


def self_check() -> bool:
    return verify_face_word_generator_report(build_face_word_generator_report())
