"""Work 134: promote the shielded degree-three relabelling into v4.

The promoted family changes only one boundary decoration on a certified
Work-80 macroball.  Its complete degree-three star and oriented triangular
link are inspected from the source; every exterior face and every carrier
simplex remains literal.  Four closed finite schemata cover the all-zero link
and the three possible one-one link positions.  Reverse traversal is typed
separately and reconstructs the source exactly.

Promotion is fail-closed on three independent inputs:

* the construction-generic Lean carrier/semantic theorem;
* the standalone executable review in ``shielded_relabel_review``; and
* a fresh v4 digest extending the exact v3.1 wallet presentation.

No theorem proved for v1, v2, v3, or v3.1 is silently transported to v4.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, fields, is_dataclass, replace
from enum import Enum
from functools import lru_cache
import hashlib
import json
from pathlib import Path
from typing import Callable

import sympy as sp

from . import arithmetic_macroball as am
from . import audit4_contracts as a4
from . import boundary_fibration as bf
from . import collared_zero_pachner as cz
from . import defect_wallet as dw
from . import post_audit4_contracts as pc
from . import shielded_relabel_review as independent
from .proof_recognition import MacroballSnapshot


__all__ = [
    "WORK134_IDENTIFIER", "V4_PRESENTATION_IDENTIFIER",
    "EXPECTED_CHILD_DIGESTS", "EXPECTED_REPORT_DIGEST", "ShieldVariant",
    "ShieldDirection", "PromotionStatus", "ShieldSchemaCell",
    "GenericTheoremCertificate", "ShieldedRelabelOccurrence",
    "GroundCoverageCertificate", "ShieldedV4Presentation", "DependencyRow",
    "DependencyAudit", "Work134PromotionReport", "build_shield_schema_cells",
    "build_generic_theorem_certificate", "instantiate_shielded_relabel",
    "instantiate_inverse", "match_shielded_source",
    "build_ground_coverage_certificate",
    "build_shielded_v4_presentation", "build_dependency_audit",
    "build_work134_promotion_report", "verify_work134_promotion_report",
    "self_check",
]


WORK134_IDENTIFIER = "Coh_poly/work134-shielded-degree3-promotion/v1"
V4_PRESENTATION_IDENTIFIER = (
    "M_total/post-audit8/shielded-degree3-relabel/v4"
)
SHIELD_FAMILY_IDENTIFIER = "Mh/v4/shielded-degree3-relabel"
LEAN_SOURCE_SHA256 = (
    "8e4140ab40c63560642bad2de6f7ac057ed3aee41ca87f829dc4884e275172e4"
)

# Frozen only after production, formal, independent, migration, and attack
# replay.  Empty values keep development builds visibly unpromoted.
EXPECTED_CHILD_DIGESTS: tuple[str, ...] = (
    "1a22bcb816658fc23ecfe148e5d29054bd1592cb8b411aa4c36f7d87c44ce491",
    "7defd2c9b79bd0952388c903b29722ced02ff36afdc74dce00c92a75ad8b31b8",
    "ac9be9899e97bd68a4fe7a486d7050617442b64aceab595f48b96971d9d4e4a2",
    "acd2b8091b7cee3a4e51b3f1cf7aba8f845d998886ea65dfed2c3656a68cc6d1",
    "9b279c43df6c6cc25a4f906c2874d6b3f1abc35f9e221b91f55e7d733c20427d",
    "5149864e91925b38563bc39e20a3dca0f500f77b53bb73e2298f897b338773b1",
    "3a5314c6c2868a73a7bfb1185d4b66b13f14677262ab620f6214ba0d94697331",
    "d0774408e8fbc9f2c79ec4aad46dcd0d5ea152f0a7c88cac6398ce8e2ba70201",
    "5802ab8637e912cf928941cda4cb31bae984412a7c9b64effe88de5196c3f42f",
    "b5cf86a7f552305c814f4bc5e46a851af9e0cf2324e5d386e417661c2159e460",
    "ae4b7ec6fd832998dfcfc7167496baaf9c6445d0e80060d93f0d42211f10d1fb",
    "02171a4878d6f4cc78c0d80f58fedf59a7e6f0dfff13bc608b4ee0036f0aff62",
    "c4d667a6a2ca2cb8e6815dc4a25820f2d50be9d1ab85de41b3c5cc2cbff5fcdc",
    "a2bfeeef86773971fb74e3ee540b579cdab5ebfebd063e8ebed5b8a1637b2d50",
    "760dcefd809b9ce4e649f404dbf9431e9692ae11104d45e3cdff7b31b88d2894",
    "580a1385531a8b10d90ecc2a536fa18fab45f6de48c3090523f7157c24d53916",
    "b27838357b348f4bda2d4706f3b9f569d7ff5c4196b786b2a1ba8bb98ab636d8",
    "3aabfc175d30bd689785134f528c2b83dca4f1bafe2ebf24b3610b5ca4cd24e2",
    "9b6be8c7adbdadc1ed87c465b0a7550f6d405102fac0d0623ed14bcd0932f6c5",
    "24ba72dd2e3a5fd44a8094d0430563a2b56cad8c3ec53a348b3febbcc62c2b23",
    "0b28365e511da5382df6abe07486c65e8e2900c096a33c5789cec87734b31963",
    "c3bf7ff5eae85b095e8a0f08de6002cb5a2190ef791c9285d6f6ac7fd957be3c",
    "59e44090b1a0bda4d69f4ede3b20750e8e8faa278cc4629ae7e14fd4634655df",
    "bd51dfb7fbd217cf00e812aec9ffc0c26d82c9264e8e5ce21262691aee2380c2",
    "b73f7e9d178881e0e4f1100ca7e320caae3965f64f93211f7de11479a82f7041",
    "aa170f02cd0f94cdca2b9739670a34baecfeaaba863880947384db6c4348bd5f",
    "4155e5e6daf0524db2f583fe906994b1d2ae8071caa3b813e98ede27bbdc502e",
    "50065ec2f3da7c5620b2d1b08b92ca4c9ab40f4844e54ad3f5b155701f368ac6",
    "b53b99731f12af943e1b08c29dbde1cb896c5a374d15cd1b32528dc7c49eb9ef",
    "4b0772b93f8131d9a69a3b901cb849ee55b42b6c7a401c8934fe82d4b99bad1a",
    "2fdef0adeb599bb2157dbba213f159b46ac18cfeac9cf8a114cb291cdfc3abcf",
    "895dcd2e360a0b6ff729145ae33396a9b623c7d8a4b4947fd68f698eddfa1358",
    "c0780a95974d891599bef29d20435cd75017941b8dad0e06e6a89b4a8a820911",
    "d213a3608b8257a4b5b2dc0bad94b83b72acfc8dad9048fdfa6e5b85ef5f69d6",
    "aab1b7d2574839b30ce6034bdfbf97a4b6749a1d8f7d5a52241e4e45a606cbed",
    "4fbf8ab607baabfd5a50c95e3c7cd61ae71ae55baf530cfc99c87697b6ecc8cb",
    "c9ecfb7cdedbb2aa0a326a9344f9b02e3d0bd526593d783030c6b2146e6cbea0",
    "86d36193faa2fdf6c6f4e75d9557f570f15622cf22883464d72c57b740b520d9",
)
EXPECTED_REPORT_DIGEST = (
    "703262f84d543dd6d549ec6a314ff43ed3169113f9fc17044c5746fcbf42404e"
)


_ROOT = Path(__file__).resolve().parents[1]
_LEAN_SOURCE = _ROOT / "env-lean/EnvLean/ShieldedDegreeThreeRelabel.lean"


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
    raise TypeError(f"unsupported canonical promotion payload: {type(value)!r}")


def _sha256(value: object) -> str:
    return hashlib.sha256(json.dumps(
        _typed(value), sort_keys=True, separators=(",", ":"),
    ).encode("utf-8")).hexdigest()


def _file_sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _seal(value: object) -> object:
    provisional = replace(value, digest="")
    return replace(provisional, digest=_sha256(provisional))


def _seal_valid(value: object, expected: type) -> bool:
    return (
        type(value) is expected and type(value.digest) is str
        and len(value.digest) == 64
        and value.digest == _sha256(replace(value, digest=""))
    )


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


class ShieldVariant(str, Enum):
    A000 = "A/link-000"
    B100 = "B/link-100"
    B010 = "B/link-010"
    B001 = "B/link-001"

    @property
    def bits(self) -> tuple[int, int, int]:
        return {
            ShieldVariant.A000: (0, 0, 0),
            ShieldVariant.B100: (1, 0, 0),
            ShieldVariant.B010: (0, 1, 0),
            ShieldVariant.B001: (0, 0, 1),
        }[self]


class ShieldDirection(str, Enum):
    FORWARD = "zero-to-one"
    REVERSE = "one-to-zero"

    @property
    def inverse(self) -> "ShieldDirection":
        return (ShieldDirection.REVERSE if self is ShieldDirection.FORWARD
                else ShieldDirection.FORWARD)


class PromotionStatus(str, Enum):
    PROMOTED_V4 = "promoted-v4"
    HISTORICAL_SCOPE_RETAINED = "historical-scope-retained"


@dataclass(frozen=True, slots=True)
class ShieldSchemaCell:
    identifier: str
    family_identifier: str
    variant: ShieldVariant
    local_schema: a4.LocalSchema
    oriented_incident_cycles: tuple[tuple[str, str, str], ...]
    full_interface: tuple[str, ...]
    source_structural_guards: tuple[str, ...]
    forward_identifier: str
    reverse_identifier: str
    semantic_theorem: str
    carrier_theorem: str
    locality_bound: tuple[int, int]
    digest: str


@dataclass(frozen=True, slots=True)
class GenericTheoremCertificate:
    lean_source: str
    lean_source_sha256: str
    carrier_theorems: tuple[str, ...]
    semantic_theorems: tuple[str, ...]
    quantified_scope: tuple[str, ...]
    coefficient_scope: str
    arbitrary_exterior: bool
    theorem_status: str
    digest: str


@dataclass(frozen=True, slots=True)
class ShieldedRelabelOccurrence:
    identifier: str
    direction: ShieldDirection
    variant: ShieldVariant
    schema_digest: str
    source: MacroballSnapshot
    target: MacroballSnapshot
    center: int
    incident_face_ids: tuple[int, int, int]
    link_cycle: tuple[int, int, int]
    collar_edges: tuple[tuple[int, int], tuple[int, int], tuple[int, int]]
    neighbor_bits: tuple[int, int, int]
    complement_face_ids: tuple[int, ...]
    complement_digest: str
    topology_digest: str
    source_phi_srepr: str
    target_phi_srepr: str
    common_carrier_digest: str
    carrier_equal: bool
    oriented_tetrahedra_equal: bool
    boundary_chain_equal: bool
    changed_decoration_codes: tuple[int, ...]
    exact_inverse_replay: bool
    uses_requested_target: bool
    uses_phi_oracle: bool
    digest: str


@dataclass(frozen=True, slots=True)
class GroundCoverageCertificate:
    work99_universe_digest: str
    generator_identifiers: tuple[str, ...]
    occurrence_digests: tuple[str, ...]
    variant_counts: tuple[tuple[ShieldVariant, int], ...]
    all_sixteen_literal_targets: bool
    all_sixteen_carrier_certified: bool
    k0_path_states: tuple[tuple[int, int, int, int], ...]
    k0_path_occurrence_digests: tuple[str, str]
    k0_path_reaches_g_empty: bool
    minimum_path_length_retained: int
    digest: str


@dataclass(frozen=True, slots=True)
class ShieldedV4Presentation:
    identifier: str
    predecessor_identifier: str
    predecessor_digest: str
    predecessor_report_digest: str
    retained_v3_identifier: str
    retained_v3_digest: str
    retained_v31_schema_digests: tuple[str, ...]
    shield_family_identifier: str
    shield_schema_cells: tuple[ShieldSchemaCell, ...]
    forward_schema_count: int
    directed_schema_count: int
    theorem_certificate_digest: str
    independent_review_digest: str
    locality_kind: str
    permitted_whiskering: tuple[str, ...]
    status: PromotionStatus
    presentation_digest: str
    nonclaims: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class DependencyRow:
    work: int
    document: str
    document_sha256: str
    experiment: str
    presentation_scope: str
    predecessor_cells_retained: bool
    theorem_transported_to_v4: bool
    historical_verdict_changed: bool
    disposition: PromotionStatus
    digest: str


@dataclass(frozen=True, slots=True)
class DependencyAudit:
    rows: tuple[DependencyRow, ...]
    declared_work_surface: tuple[int, ...]
    all_documents_byte_exact: bool
    v3_predecessor_verifies: bool
    v31_predecessor_verifies: bool
    historical_experiments: tuple[str, ...]
    old_verdicts_changed: bool
    automatic_theorem_transfers: tuple[str, ...]
    newly_open_v4_obligations: tuple[str, ...]
    evidence_policy: str
    digest: str


@dataclass(frozen=True, slots=True)
class Work134PromotionReport:
    identifier: str
    work133_report_digest: str
    theorem: GenericTheoremCertificate
    independent_review_digest: str
    schemas: tuple[ShieldSchemaCell, ...]
    ground_coverage: GroundCoverageCertificate
    presentation: ShieldedV4Presentation
    dependency_audit: DependencyAudit
    promotion_gate_passed: bool
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


def _label_term(bit: int) -> a4.LabelTerm:
    return a4.LabelTerm(a4.LabelTermKind.CONSTANT, str(bit))


def _schema_pattern(
    center_bit: int, neighbor_bits: tuple[int, int, int],
) -> a4.FinitePatchPattern:
    vertices = (
        a4.PatchNode("a", a4.PatchNodeSort.SEMANTIC_VERTEX,
                     _label_term(neighbor_bits[0])),
        a4.PatchNode("b", a4.PatchNodeSort.SEMANTIC_VERTEX,
                     _label_term(neighbor_bits[1])),
        a4.PatchNode("d", a4.PatchNodeSort.SEMANTIC_VERTEX,
                     _label_term(neighbor_bits[2])),
        a4.PatchNode("x", a4.PatchNodeSort.SEMANTIC_VERTEX,
                     _label_term(center_bit)),
    )
    edge_data = (
        ("eab", "a", "b"), ("ebd", "b", "d"), ("eda", "d", "a"),
        ("exa", "x", "a"), ("exb", "x", "b"), ("exd", "x", "d"),
    )
    face_data = (
        ("fab", ("eab", "exb", "exa")),
        ("fbd", ("ebd", "exd", "exb")),
        ("fda", ("eda", "exa", "exd")),
    )
    edges = tuple(
        a4.PatchNode(identifier, a4.PatchNodeSort.EDGE, None)
        for identifier, _, _ in edge_data
    )
    faces = tuple(
        a4.PatchNode(identifier, a4.PatchNodeSort.FACE, None)
        for identifier, _ in face_data
    )
    incidences = tuple(sorted((
        tuple(a4.PatchIncidence(vertex, edge)
              for edge, left, right in edge_data for vertex in (left, right))
        + tuple(a4.PatchIncidence(edge, face)
                for face, boundary in face_data for edge in boundary)
    ), key=lambda row: (row.lower, row.upper)))
    return a4.FinitePatchPattern(
        vertices + edges + faces,
        incidences,
        ("a", "eab", "b", "ebd", "d", "eda"),
    )


def _build_schema_cell(variant: ShieldVariant) -> ShieldSchemaCell:
    if type(variant) is not ShieldVariant:
        raise TypeError("a shield schema needs one exact variant")
    suffix = variant.value.replace("/", "-")
    schema = a4.LocalSchema(
        f"{SHIELD_FAMILY_IDENTIFIER}/{suffix}/schema",
        SHIELD_FAMILY_IDENTIFIER,
        a4.GeneratorLevel.SCHEMA,
        _schema_pattern(0, variant.bits),
        _schema_pattern(1, variant.bits),
        a4.BoundPolicy.PER_SCHEMA_UNIFORM_FINITE,
    )
    provisional = ShieldSchemaCell(
        f"{WORK134_IDENTIFIER}/schema/{suffix}",
        SHIELD_FAMILY_IDENTIFIER,
        variant,
        schema,
        (("a", "b", "x"), ("b", "d", "x"), ("d", "a", "x")),
        ("a", "eab", "b", "ebd", "d", "eda"),
        (
            "the selected center has exactly three incident triangular faces",
            "the three opposite directed edges are one complete oriented triangle",
            f"the oriented link labels are exactly {variant.bits}",
            "the complement is arbitrary, literal, and unchanged",
            "matching uses neither a requested target nor Phi",
        ),
        f"{SHIELD_FAMILY_IDENTIFIER}/{suffix}/forward",
        f"{SHIELD_FAMILY_IDENTIFIER}/{suffix}/reverse",
        "EnvLean.ShieldedDegreeThreeRelabel.contextualPhiShield",
        "EnvLean.ShieldedDegreeThreeRelabel.carrierSkeleton_relabel",
        (schema.bound.changed_incidence_bound, schema.bound.outer_interface_bound),
        "",
    )
    return _seal(provisional)


@lru_cache(maxsize=1)
def build_shield_schema_cells() -> tuple[ShieldSchemaCell, ...]:
    return tuple(_build_schema_cell(variant) for variant in ShieldVariant)


def _schema_valid(row: ShieldSchemaCell) -> bool:
    return (
        _seal_valid(row, ShieldSchemaCell)
        and row == _build_schema_cell(row.variant)
        and row.family_identifier == SHIELD_FAMILY_IDENTIFIER
        and row.local_schema.before.interface_nodes
            == row.local_schema.after.interface_nodes == row.full_interface
        and row.local_schema.bound.outer_interface_bound == 6
        and row.forward_identifier != row.reverse_identifier
    )


@lru_cache(maxsize=1)
def build_generic_theorem_certificate() -> GenericTheoremCertificate:
    provisional = GenericTheoremCertificate(
        "env-lean/EnvLean/ShieldedDegreeThreeRelabel.lean",
        _file_sha256(_LEAN_SOURCE),
        (
            "carrierSkeleton_relabel", "attaching_relabel",
            "fullTriangleCollar_preserved", "relabel_forward_inverse",
        ),
        (
            "localPhi_zero_one_of_pairwise_zero", "contextualPhiShield",
            "shield000", "shield100", "shield010", "shield001",
        ),
        (
            "arbitrary vertex and face types",
            "arbitrary attaching map and exterior contribution",
            "arbitrary selected center and complete triangular collar",
            "every source already certified by the Work-80 constructor",
        ),
        "arbitrary commutative semiring; the four promoted schemata use literal 0 and 1",
        True,
        "proved-construction-generic",
        "",
    )
    return _seal(provisional)


def _theorem_valid(row: GenericTheoremCertificate) -> bool:
    return (
        _seal_valid(row, GenericTheoremCertificate)
        and row == build_generic_theorem_certificate()
        and row.lean_source_sha256 == LEAN_SOURCE_SHA256
        and row.arbitrary_exterior
        and row.theorem_status == "proved-construction-generic"
    )


def _topology_payload(sphere: am.SemanticSphere) -> tuple[object, ...]:
    return (
        tuple(vertex.identifier for vertex in sphere.vertices),
        tuple((face.identifier, face.cycle) for face in sphere.faces),
    )


def _complement_payload(
    sphere: am.SemanticSphere, center: int, incident: tuple[int, ...],
) -> tuple[object, ...]:
    return (
        tuple((vertex.identifier, vertex.label.token())
              for vertex in sphere.vertices if vertex.identifier != center),
        tuple((face.identifier, face.cycle,
               tuple(sphere.label_map[vertex].token() for vertex in face.cycle))
              for face in sphere.faces if face.identifier not in set(incident)),
    )


def _analyze_star(
    sphere: am.SemanticSphere, center: int, direction: ShieldDirection,
) -> tuple[ShieldVariant, tuple[int, int, int], tuple[int, int, int],
           tuple[tuple[int, int], tuple[int, int], tuple[int, int]], tuple[int, ...]]:
    if type(sphere) is not am.SemanticSphere or type(center) is not int:
        raise TypeError("a promoted occurrence needs one exact sphere and center")
    if type(direction) is not ShieldDirection:
        raise TypeError("a promoted occurrence needs one exact direction")
    required = (am.AtomicLabel.zero() if direction is ShieldDirection.FORWARD
                else am.AtomicLabel.one())
    if sphere.label_map.get(center) != required:
        raise ValueError("the selected center has the wrong directional label")
    incident_faces = tuple(face for face in sphere.faces if center in face.cycle)
    if len(incident_faces) != 3 or any(len(face.cycle) != 3 for face in incident_faces):
        raise ValueError("the selected center is not one complete triangular degree-three star")
    opposite = []
    for face in incident_faces:
        position = face.cycle.index(center)
        following = face.cycle[(position + 1) % 3]
        previous = face.cycle[position - 1]
        # The edge not containing the center occurs as following -> previous.
        if (following, previous) not in face.directed_edges:
            raise ValueError("an incident face lost its directed opposite edge")
        opposite.append((following, previous))
    outgoing = {left: right for left, right in opposite}
    if len(outgoing) != 3 or set(outgoing) != set(outgoing.values()):
        raise ValueError("the opposite edges are not one oriented triangle")
    start = min(outgoing)
    link = (start, outgoing[start], outgoing[outgoing[start]])
    if len(set(link)) != 3 or outgoing[link[-1]] != start:
        raise ValueError("the complete oriented link does not close")
    labels = tuple(sphere.label_map[vertex] for vertex in link)
    if any(label.kind not in (am.LabelKind.ZERO, am.LabelKind.ONE)
           for label in labels):
        raise ValueError("the complete link is not binary-labelled")
    bits = tuple(1 if label.kind is am.LabelKind.ONE else 0 for label in labels)
    try:
        variant = next(row for row in ShieldVariant if row.bits == bits)
    except StopIteration as exc:
        raise ValueError("the complete link contains more than one one") from exc
    collar = tuple((link[index], link[(index + 1) % 3]) for index in range(3))
    incident = tuple(sorted(face.identifier for face in incident_faces))
    complement = tuple(face.identifier for face in sphere.faces
                       if face.identifier not in set(incident))
    return variant, incident, link, collar, complement


def _relabel(
    source: am.Macroball, center: int, label: am.AtomicLabel, name: str,
) -> am.Macroball:
    return am.canonical_macroball(am.SemanticSphere(
        tuple(am.SemanticVertex(
            vertex.identifier,
            label if vertex.identifier == center else vertex.label,
        ) for vertex in source.semantic.vertices),
        source.semantic.faces,
        name,
    ))


def match_shielded_source(
    source: am.Macroball, center: int,
    direction: ShieldDirection = ShieldDirection.FORWARD,
) -> tuple[ShieldVariant, tuple[int, int, int], tuple[int, int, int],
           tuple[tuple[int, int], tuple[int, int], tuple[int, int]], tuple[int, ...]]:
    """Run the bounded source-only matcher without evaluating ``Phi``."""

    if type(source) is not am.Macroball:
        raise TypeError("the shield matcher needs one exact Work-80 macroball")
    return _analyze_star(source.semantic, center, direction)


def _schema_for_variant(variant: ShieldVariant) -> ShieldSchemaCell:
    return next(row for row in build_shield_schema_cells() if row.variant is variant)


def _build_occurrence(
    source: am.Macroball, center: int, direction: ShieldDirection,
) -> ShieldedRelabelOccurrence:
    if type(source) is not am.Macroball:
        raise TypeError("a promoted occurrence needs one exact Work-80 macroball")
    variant, incident, link, collar, complement = _analyze_star(
        source.semantic, center, direction,
    )
    target_label = (am.AtomicLabel.one() if direction is ShieldDirection.FORWARD
                    else am.AtomicLabel.zero())
    target = _relabel(
        source, center, target_label,
        source.semantic.name,
    )
    source_fibre = bf.canonical_fibre_carrier(source)
    target_fibre = bf.canonical_fibre_carrier(target)
    before = {row[0]: row[1:] for row in source_fibre.current.decorations.semantic_labels}
    after = {row[0]: row[1:] for row in target_fibre.current.decorations.semantic_labels}
    changed = tuple(sorted(code for code in before if before[code] != after[code]))
    inverse_label = (am.AtomicLabel.zero() if direction is ShieldDirection.FORWARD
                     else am.AtomicLabel.one())
    replay = _relabel(target, center, inverse_label, source.semantic.name)
    schema = _schema_for_variant(variant)
    provisional = ShieldedRelabelOccurrence(
        f"{WORK134_IDENTIFIER}/occurrence/{direction.value}/{center}/{variant.value}",
        direction, variant, schema.digest,
        MacroballSnapshot.from_macroball(source),
        MacroballSnapshot.from_macroball(target),
        center, incident, link, collar, variant.bits, complement,
        _sha256(_complement_payload(source.semantic, center, incident)),
        _sha256(_topology_payload(source.semantic)),
        sp.srepr(sp.expand(am.phi_semantic(source))),
        sp.srepr(sp.expand(am.phi_semantic(target))),
        source_fibre.carrier.digest,
        source.carrier == target.carrier
            and source_fibre.carrier == target_fibre.carrier,
        source_fibre.current.oriented_tetrahedra
            == target_fibre.current.oriented_tetrahedra,
        source_fibre.current.boundary_chain == target_fibre.current.boundary_chain,
        changed,
        replay.semantic.vertices == source.semantic.vertices
            and replay.semantic.faces == source.semantic.faces
            and replay.carrier == source.carrier,
        False, False, "",
    )
    return _seal(provisional)


def _occurrence_valid(row: ShieldedRelabelOccurrence) -> bool:
    if not _seal_valid(row, ShieldedRelabelOccurrence):
        return False
    try:
        source = row.source.rebuild()
        target = row.target.rebuild()
        expected = _build_occurrence(source, row.center, row.direction)
    except (TypeError, ValueError, AssertionError, AttributeError):
        return False
    return (
        row == expected
        and row.schema_digest == _schema_for_variant(row.variant).digest
        and row.neighbor_bits == row.variant.bits
        and row.source_phi_srepr == row.target_phi_srepr
        and row.carrier_equal and row.oriented_tetrahedra_equal
        and row.boundary_chain_equal and len(row.changed_decoration_codes) == 1
        and row.exact_inverse_replay
        and _sha256(_topology_payload(target.semantic)) == row.topology_digest
        and _sha256(_complement_payload(target.semantic, row.center,
                                        row.incident_face_ids))
            == row.complement_digest
        and not row.uses_requested_target and not row.uses_phi_oracle
    )


def instantiate_shielded_relabel(
    source: am.Macroball, center: int,
    direction: ShieldDirection = ShieldDirection.FORWARD,
) -> ShieldedRelabelOccurrence:
    result = _build_occurrence(source, center, direction)
    if not _occurrence_valid(result):
        raise AssertionError("the promoted shield occurrence failed exact replay")
    return result


def instantiate_inverse(
    occurrence: ShieldedRelabelOccurrence,
) -> ShieldedRelabelOccurrence:
    if not _occurrence_valid(occurrence):
        raise TypeError("an inverse needs one replayable promoted occurrence")
    result = instantiate_shielded_relabel(
        occurrence.target.rebuild(), occurrence.center, occurrence.direction.inverse,
    )
    if result.target != occurrence.source:
        raise AssertionError("the promoted inverse did not compose literally")
    return result


@lru_cache(maxsize=1)
def build_ground_coverage_certificate() -> GroundCoverageCertificate:
    universe = pc.build_candidate_universe()
    occurrences = []
    literal_targets = True
    for generator in universe.generators:
        changed = tuple(
            index for index, (left, right) in enumerate(
                zip(generator.lower_bits, generator.upper_bits, strict=True)
            ) if left != right
        )
        if len(changed) != 1:
            raise AssertionError("a Work-99 generator no longer changes one bit")
        source = pc.tetra_macroball(generator.lower_bits)
        occurrence = instantiate_shielded_relabel(source, changed[0])
        occurrences.append(occurrence)
        literal_targets = literal_targets and (
            occurrence.target.rebuild().semantic.vertices
                == pc.tetra_macroball(generator.upper_bits).semantic.vertices
            and occurrence.target.rebuild().semantic.faces
                == pc.tetra_macroball(generator.upper_bits).semantic.faces
        )
    counts = Counter(row.variant for row in occurrences)
    first = instantiate_shielded_relabel(pc.tetra_macroball(pc.K0_BITS), 3)
    second = instantiate_shielded_relabel(first.target.rebuild(), 2)
    states = (pc.K0_BITS, (0, 0, 0, 1), pc.G_EMPTY_BITS)
    provisional = GroundCoverageCertificate(
        universe.universe_digest,
        tuple(row.identifier for row in universe.generators),
        tuple(row.digest for row in occurrences),
        tuple((variant, counts[variant]) for variant in ShieldVariant),
        literal_targets,
        all(_occurrence_valid(row) for row in occurrences),
        states,
        (first.digest, second.digest),
        second.target.rebuild().semantic.vertices
            == pc.tetra_macroball(pc.G_EMPTY_BITS).semantic.vertices,
        2,
        "",
    )
    return _seal(provisional)


def _coverage_valid(row: GroundCoverageCertificate) -> bool:
    return (
        _seal_valid(row, GroundCoverageCertificate)
        and row == build_ground_coverage_certificate()
        and len(row.generator_identifiers) == len(row.occurrence_digests) == 16
        and sum(count for _, count in row.variant_counts) == 16
        and row.all_sixteen_literal_targets
        and row.all_sixteen_carrier_certified
        and row.k0_path_reaches_g_empty
        and row.minimum_path_length_retained == 2
    )


@lru_cache(maxsize=1)
def build_shielded_v4_presentation() -> ShieldedV4Presentation:
    predecessor = dw.build_work110_report()
    v31 = predecessor.presentation
    v3 = cz.build_collared_v3_presentation()
    theorem = build_generic_theorem_certificate()
    review = independent.build_independent_review()
    schemas = build_shield_schema_cells()
    nonclaims = (
        "v4 extends v3.1 and does not mutate any v1, v2, v3, or v3.1 artifact",
        "the four shield schemata do not prove arbitrary geometric-kernel completeness",
        "presentation-dependent normalization, coherence, localization, and FDT theorems are not transported automatically",
        "the degree-three guard is source-structural and cannot be weakened to a face-word or Phi oracle",
    )
    provisional = ShieldedV4Presentation(
        V4_PRESENTATION_IDENTIFIER,
        v31.identifier,
        v31.presentation_digest,
        predecessor.report_digest,
        v3.identifier,
        v3.presentation_digest,
        tuple(schema.schema_digest for schema in v31.schemas),
        SHIELD_FAMILY_IDENTIFIER,
        schemas,
        len(schemas),
        2 * len(schemas),
        theorem.digest,
        review.digest,
        "finite degree-three star/full oriented triangular edge collar",
        ("arbitrary literal unchanged semantic complement",),
        PromotionStatus.PROMOTED_V4,
        "",
        nonclaims,
        "",
    )
    presentation_payload = replace(provisional, presentation_digest="", digest="")
    with_presentation = replace(
        provisional, presentation_digest=_sha256(presentation_payload), digest="",
    )
    return replace(with_presentation, digest=_sha256(with_presentation))


def _presentation_valid(row: ShieldedV4Presentation) -> bool:
    if not _seal_valid(row, ShieldedV4Presentation):
        return False
    predecessor = dw.build_work110_report()
    v3 = cz.build_collared_v3_presentation()
    review = independent.build_independent_review()
    presentation_payload = replace(row, presentation_digest="", digest="")
    return (
        row == build_shielded_v4_presentation()
        and predecessor.presentation.verifies()
        and row.predecessor_identifier == predecessor.presentation.identifier
        and row.predecessor_digest == predecessor.presentation.presentation_digest
        and row.predecessor_report_digest == predecessor.report_digest
        and row.retained_v3_identifier == v3.identifier
        and row.retained_v3_digest == v3.presentation_digest
        and row.shield_schema_cells == build_shield_schema_cells()
        and all(_schema_valid(schema) for schema in row.shield_schema_cells)
        and row.forward_schema_count == 4 and row.directed_schema_count == 8
        and _theorem_valid(build_generic_theorem_certificate())
        and independent.verify_independent_review(review)
        and row.independent_review_digest == review.digest
        and row.presentation_digest == _sha256(presentation_payload)
        and row.presentation_digest not in {
            row.predecessor_digest, row.retained_v3_digest,
        }
        and row.status is PromotionStatus.PROMOTED_V4
    )


_DEPENDENCIES: tuple[tuple[int, str, str], ...] = (
    (84, "351963aafa02fce7ed74ec61e0ba52be5e63dfa5199640eab4071ac47c25d031", "experiments/exp99_geometric_polygraph.py"),
    (85, "ce6f1bead733da35b82b9dae1cb1fd3f9eda5b9c7df04b3a002c58a8fb7c747d", "experiments/exp100_kernel_gadgets.py"),
    (86, "22e6e5954538dff10fa4b52cb0f22b4400b93b49552a71a14f38e9cb62e0e57b", "experiments/exp101_geometric_normalization.py"),
    (87, "087e440573d2e076f397f1eb53f4b97eb575b48103b08a4472739e8ed489ef96", "experiments/exp102_kernel_falsifier.py"),
    (88, "39507d4c028d669eee6f4661ea4b066e4754f8d346e5c0549819596208c9d784", "experiments/exp103_geometric_kernel_classification.py"),
    (89, "990cd863ffa4cf1f1ab552aae2cadfae5bfdc415552be6911110b2200c8a5c54", "experiments/exp104_kernel_paths.py"),
    (94, "e9a9107f70549c39c7021536f38064d9b94d68c815659527ff15ca7c9eb2cd1b", "experiments/exp109_squier_modulo.py"),
    (97, "e7d8898210bc428bd68bb3ba734f73137e62d4865bc27eb6ee44f92339dedfd8", "experiments/exp112_geometric_uapoly.py"),
    (102, "a9d8f42a9be73c92b57ba8a44410abefc2346898b40947e0a2813f442c199ecd", "experiments/exp117_versioned_geometric_presentation.py"),
    (103, "a6e332daeadcf08d234a759d58506bf7867dd4069ab6900854fe5280707c82df", "experiments/exp118_versioned_geometric_normalization.py"),
    (104, "16dbff3ab6c7a8f4104b60bf72031fa1b50b01a20465ece645573dc5c63e3110", "experiments/exp119_versioned_kernel_classification.py"),
    (105, "46f24f62c1e6215f28942e2fc127c3e7204a2fae181be74c049652058a3885a4", "experiments/exp120_versioned_kernel_paths.py"),
    (106, "ca83b853704addcd988e2b3169ca0b16a99b8c07246d6a2d83c080ce9e0820d9", "experiments/exp121_versioned_geometric_coherence.py"),
    (107, "b6e2496910c91a787fedf418a3dde635b1fc4c6e84a9b0f66a7402fde279d3b1", "experiments/exp122_versioned_geometric_uapoly.py"),
    (108, "31f5876ea5312c7d2035fc141a09f267fcac1883591804c4cd07345d23c2aac2", "experiments/exp123_post_audit4_capstone.py"),
    (109, "5d43877e0c9ac905855c38dfc89f184fab3b5b8c0e4a2012f127a51b10e54df5", "experiments/exp124_collared_zero_pachner.py"),
    (110, "c68af9330331e61908d8393a2ef550c7c33d0d93f747a01a0887a0e8408558cb", "experiments/exp125_defect_wallet.py"),
    (111, "f500386c906dd7dee60fba352de0a21625e8dcad88a7a73c25f491a0f4fbe439", "experiments/exp126_occurrence_wallet_obstruction.py"),
    (112, "2af73da2a9cb3e64a9323b53c52f5b107fe69e982526f83d1423aef6ee55847e", "experiments/exp127_literal_fibred_disposition.py"),
    (113, "d555e728c1bced3f3b0b54f0a2daf06b0685733de2d5092a33dd7e9816bcdbb3", "experiments/exp128_morse_localization.py"),
    (114, "7503f3f018076a3f92460e164626ff1aa3a6ab234339d982da25135b20f00cc1", "experiments/exp129_component_moduli.py"),
    (115, "9836e6536263481c35afd917a99bfb8f4c80ac5ca44368108ecb66fa51510a0f", "experiments/exp130_contextual_coherence.py"),
    (116, "d74de6640c873daecf86f8734950fd1a45a6c5dd04662b8ea7787fdc41b25c54", "experiments/exp131_audit6_capstone.py"),
    (117, "cd66eef9adfb3b532ad6dcf549762c34b4147973c6ba1010ce1335e6246c5030", "experiments/exp132_proof_relevant_localization.py"),
    (118, "7acbcd4faa457b6472bfc1c7b152493c36de0ea342e7e7410682e0b00e5e34d6", "experiments/exp133_proof_relevant_choice_coherence.py"),
    (119, "0c8196aca954cb81edfd647a823ef56696d2222913216feb00acb8b0cf8aa235", "experiments/exp134_choice_free_localization.py"),
    (120, "03f9856b41a7deda139fff46d17d5bb95ec98c12bf8f59256afae0e2ec1ebc7f", "experiments/exp135_typed_two_quotient.py"),
    (121, "7078a83df4d00d5abbe26e63911adb150768c157c9476c01d5cd937bdd36f49f", "experiments/exp136_registered_reverse_localization.py"),
    (122, "6579f23753b808903330cabef1548f4dcfbda16b4b04b0839aad9f10f0839eeb", "experiments/exp137_z22_interaction_atlas.py"),
    (123, "f668327cdeb5e657dafafda0b61543462aa6552c1de365a68057fac5d4d5d4fb", "experiments/exp138_bounded_globular_three_cell.py"),
)


def _scope(work: int) -> str:
    if work <= 97:
        return "frozen Work-85/v1 lineage"
    if work <= 108:
        return "frozen post-audit4/v2 lineage"
    if work == 109:
        return "frozen collared-zero/v3 presentation"
    return "frozen defect-wallet/v3.1 presentation"


@lru_cache(maxsize=1)
def build_dependency_audit() -> DependencyAudit:
    rows = []
    for work, expected_sha, experiment in _DEPENDENCIES:
        document = f"work-{work}.md"
        actual_sha = _file_sha256(_ROOT / document)
        rows.append(_seal(DependencyRow(
            work, document, expected_sha, experiment, _scope(work),
            work in (102, 109, 110),
            False,
            False,
            PromotionStatus.HISTORICAL_SCOPE_RETAINED,
            "",
        )))
        if actual_sha != expected_sha:
            raise AssertionError(f"dependency document drifted: {document}")
    v3 = cz.build_collared_v3_presentation()
    v31 = dw.build_work110_report()
    provisional = DependencyAudit(
        tuple(rows),
        tuple(work for work, _, _ in _DEPENDENCIES),
        all(_file_sha256(_ROOT / row.document) == row.document_sha256
            for row in rows),
        v3.verifies(),
        v31.presentation.verifies(),
        tuple(experiment for _, _, experiment in _DEPENDENCIES),
        False,
        (),
        (
            "v4-wide normalization and geometric-kernel classification",
            "v4 coherence, localization, and relation-cell transport",
            "v4 finite derivation type or global confluence",
        ),
        "frozen-provenance/changed-cone-only/no-automatic-transfer",
        "",
    )
    return _seal(provisional)


def _dependency_valid(row: DependencyAudit) -> bool:
    return (
        _seal_valid(row, DependencyAudit)
        and row == build_dependency_audit()
        and len(row.rows) == len(_DEPENDENCIES) == 30
        and all(_seal_valid(item, DependencyRow)
                and _file_sha256(_ROOT / item.document) == item.document_sha256
                and not item.theorem_transported_to_v4
                and not item.historical_verdict_changed
                for item in row.rows)
        and row.all_documents_byte_exact
        and row.v3_predecessor_verifies and row.v31_predecessor_verifies
        and not row.old_verdicts_changed and not row.automatic_theorem_transfers
    )


@lru_cache(maxsize=1)
def build_work134_promotion_report() -> Work134PromotionReport:
    from . import face_word_generator_screen as work133

    theorem = build_generic_theorem_certificate()
    review = independent.build_independent_review()
    schemas = build_shield_schema_cells()
    coverage = build_ground_coverage_certificate()
    presentation = build_shielded_v4_presentation()
    dependency = build_dependency_audit()
    provisional = Work134PromotionReport(
        WORK134_IDENTIFIER,
        work133.EXPECTED_REPORT_DIGEST,
        theorem,
        review.digest,
        schemas,
        coverage,
        presentation,
        dependency,
        True,
        (
            "four inverse-closed full-collar degree-three shield schemata are promoted in fresh v4",
            "the construction-generic carrier identity and arbitrary-exterior semantic theorem are proved",
            "all sixteen Work-99 ground generators are instances and the exact K0 path has length two",
        ),
        (
            "no frozen v1, v2, v3, or v3.1 verdict changes",
            "no presentation-sensitive predecessor theorem is automatically transported to v4",
            "v4 geometric-kernel completeness, normalization, coherence, localization, and FDT remain open",
            "promotion supplies no primary-carrier to Work2 realization arrow",
        ),
        "",
    )
    return _seal(provisional)


def verify_work134_promotion_report(
    report: object, *, enforce_release_digest: bool = True,
) -> bool:
    return _fails_closed(lambda: (
        type(report) is Work134PromotionReport
        and _seal_valid(report, Work134PromotionReport)
        and report == build_work134_promotion_report()
        and report.identifier == WORK134_IDENTIFIER
        and _theorem_valid(report.theorem)
        and independent.verify_independent_review(
            independent.build_independent_review())
        and report.independent_review_digest
            == independent.EXPECTED_REVIEW_DIGEST
        and len(report.schemas) == 4
        and all(_schema_valid(row) for row in report.schemas)
        and _coverage_valid(report.ground_coverage)
        and _presentation_valid(report.presentation)
        and _dependency_valid(report.dependency_audit)
        and report.promotion_gate_passed
        and (
            not enforce_release_digest
            or (
                EXPECTED_CHILD_DIGESTS == (
                    report.theorem.digest,
                    *(row.digest for row in report.schemas),
                    report.ground_coverage.digest,
                    report.presentation.digest,
                    *(row.digest for row in report.dependency_audit.rows),
                    report.dependency_audit.digest,
                )
                and report.digest == EXPECTED_REPORT_DIGEST
            )
        )
    ))


def self_check() -> bool:
    return verify_work134_promotion_report(build_work134_promotion_report())
