"""Work 130: a bounded, typed representation atlas.

The atlas records the common algebraic spine exposed by Works 124--129 and
the face-word re-entry experiment.  Its only new positive theorem is
coefficient independent: integer matrices certify the contractible chain

``A --(c |-> (c,c))--> A^2 --((u,v) |-> -u+v)--> A``

and the exact chain/globular coordinate changes in dimensions one and two
for every additive commutative group ``A``.  The ``F2``/XOR and ``F3``
experiments are instances of this schema.  No unital ``F3 -> F2``
coefficient-ring transfer is present; the nonunital zero map is retained as a
distinct, non-representational fact.

EML and direct-five remain two source-mediated strong-semantic compilation
paths.  Formal integer face-word completion is kept separate from positive
realizable inventories.  Nothing here creates carrier geometry, a geometric
morphism, a rank transfer, a ``Phi`` lift, or a change to Work 97.
"""

from __future__ import annotations

from dataclasses import dataclass, fields, is_dataclass, replace
from enum import Enum
from functools import lru_cache
import hashlib
import json
from pathlib import Path
from typing import Callable, Iterable

from . import alternative_binary_bases as w128
from . import dimensional_equational as w124
from . import eml_safe_compiler as w127
from . import equational_micro_atlas as w125
from . import face_word_reentry as face
from . import group_rank_factorization as w129
from . import proof_relevant_derivations as w126
from .dimensional_equational import RankKind, RankRef


__all__ = [
    "WORK130_IDENTIFIER", "IMMUTABLE_CAMPAIGN_ROOT",
    "WORK129_PREDECESSOR_COMMIT", "FROZEN_SOURCE_PINS",
    "EXPECTED_CHILD_DIGESTS", "EXPECTED_REPORT_DIGEST",
    "NodeKind", "ArrowKind", "DomainKind", "TheoryKind",
    "ComparisonKind", "ComparisonVerdict", "AbsenceKind",
    "ZLinearMap", "CoefficientInstance", "AdditiveBridgeCertificate",
    "AtlasNode", "AtlasArrow", "AtlasAbsence", "AtlasPath",
    "PathExpression", "PathComparison", "TypedRepresentationAtlas",
    "ComparisonPanel", "UpstreamRelease", "UpstreamBundle",
    "CompilerCospanCertificate", "FaceWordKernelAtlasCertificate",
    "ScopeBoundaryCertificate", "Work130RepresentationAtlasReport",
    "build_additive_bridge_certificate", "build_typed_representation_atlas",
    "build_comparison_panel", "build_upstream_bundle",
    "build_compiler_cospan_certificate",
    "build_face_word_kernel_atlas_certificate",
    "build_scope_boundary_certificate", "build_representation_atlas_report",
    "verify_representation_atlas_report", "self_check",
]


WORK130_IDENTIFIER = "Coh_poly/work130-representation-atlas/v1"
IMMUTABLE_CAMPAIGN_ROOT = "94f3f619047176746d0155f31ec6dce429e13dbd"
WORK129_PREDECESSOR_COMMIT = "02297a35528cdd600c90353d9f848c29456e2dbc"

FROZEN_SOURCE_PINS: tuple[tuple[str, str], ...] = (
    ("work-124.md", "1b162143e20632d93c5bb6656b0efc53cc71640d4a39e6e80d66483ec30b5821"),
    ("apoly/dimensional_equational.py", "265fc7491d53f25268059171a99be827cc69dc7e1e6e16635dc545a274bcc4bf"),
    ("env-lean/EnvLean/DimensionalEquational.lean", "62e1388bb0f47b79da3650d14fdfa6d56c460c816908dc129c7778f746c2e374"),
    ("work-125.md", "c188ac5cae5798881d8128e419432be73147551ef3bc470011d2d8b8426387db"),
    ("apoly/equational_micro_atlas.py", "08f5801eb7cbcfef8b5a19da9714e01950020d3bea1d3c94f720df53e5d7a046"),
    ("env-lean/EnvLean/EquationalMicroAtlas.lean", "b5ddbbff799f8fe4dbf879de3287ecffb50d4afc602910323b05cc9cf6192a0e"),
    ("work-126.md", "59b79c7c128cf4a2c52e9c2041454ec61373564fc94f1dae106bcf4008b7ecff"),
    ("apoly/proof_relevant_derivations.py", "9e7e3a758d52a17df604a0f04f4f4ce4185e7c2af543a43f82b53cec0fb9cd75"),
    ("env-lean/EnvLean/ProofRelevantDerivations.lean", "c50d822d5b79aeda07b47bb76ffaf5c882968d2a3501dd3ada77fcb79d8160d4"),
    ("work-127.md", "f0f92e56304130fb8ef53b326d2dd8d6fabae618b436b04aec18cfc2ee8b7576"),
    ("apoly/eml_safe_compiler.py", "50576c4fb9cd2c2fc5f8ceaddc5d21649b1d74aaf2ba4de4b556936368d0a194"),
    ("env-lean/EnvLean/SafeEMLCompiler.lean", "09f2afad8e67e256e63b5d3d62174dc398c3b16908c74dccced2ef8106d3de9c"),
    ("work-128.md", "36bb177b8398a68bb1e8acdd0712c0eff06e7ec0f33c49c8cc916155cc8ef577"),
    ("apoly/alternative_binary_bases.py", "397ce2e404604ee97c19033732959c025eb2707acd522e8335f1d7521439032a"),
    ("env-lean/EnvLean/AlternativeBinaryBases.lean", "723a22d97f036a73219303f996fddcec4854469c04974ab7982924230b6186bf"),
    ("work-129.md", "06f531fb89e3871a19927d416535055b565d068721369db04e64e53a97653aa5"),
    ("apoly/group_rank_factorization.py", "7e1eff92a4540d761b3d2be3dc4dfb6a83264a0ae586710c0c4a5a76605a9bc8"),
    ("env-lean/EnvLean/GroupRankFactorization.lean", "a4695324f9199dca7709941ae075e1d05998f28ca6f28114b69d72ceb0f131d8"),
    ("apoly/face_word_reentry.py", "086a3f052e6b26b688ceae20e14a75f9a42548c0711889825ddb869ab05f56c2"),
    ("env-lean/EnvLean/RepresentationAtlas.lean", "b1fde71bca7f413955ed9ba096249e05991477d8fbededef827557e96b53b87c"),
)

EXPECTED_CHILD_DIGESTS: tuple[str, ...] = (
    "0f41cc301046190b2a876e291a7742eb98a9bcc63658cd22ee97402135a6d182",
    "9f15f68787a244bc1b26ca97bfc9ca564b7041dcbd07f4616f2af6eaade642a5",
    "2f30421af31e71927aa2037a4b1e5db394b33f32872b1217a4418408585a278f",
    "3012aba73843384c7fe2d4ccd72c64c430db9aeb10c744fa54abbab6f971017f",
    "16948b7e5feee8d0898ea6e6ec9babed5ae99633af4cc23506699757d6612471",
    "ccb7164671733fe5792f55402d38f9a90f26223371ae52d48f913e6fa30b4e7e",
    "a5114909f6a8c69de2573b2a9f5ffa543b1e549a168932e96c7272ef140f6bb1",
)
EXPECTED_REPORT_DIGEST = (
    "f26b5430c0ee73163bc51e4d3a1da41b421b261ff89180fb8aa53c37af8ccd92"
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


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
        return [
            "enum", f"{type(value).__module__}.{type(value).__qualname__}",
            _typed(value.value),
        ]
    if is_dataclass(value):
        return [
            "dataclass", f"{type(value).__module__}.{type(value).__qualname__}",
            [[field.name, _typed(getattr(value, field.name))]
             for field in fields(value)],
        ]
    if type(value) in (tuple, list):
        return [type(value).__name__, [_typed(item) for item in value]]
    raise TypeError(f"unsupported canonical payload: {type(value)!r}")


def _sha256(value: object) -> str:
    payload = json.dumps(
        _typed(value), sort_keys=True, separators=(",", ":")
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def _is_sha256(value: object) -> bool:
    return (
        type(value) is str and len(value) == 64
        and all(character in "0123456789abcdef" for character in value)
    )


def _is_git_commit(value: object) -> bool:
    return (
        type(value) is str and len(value) == 40
        and all(character in "0123456789abcdef" for character in value)
    )


def _exact(left: object, right: object) -> bool:
    if type(left) is not type(right):
        return False
    if is_dataclass(left):
        return all(
            _exact(getattr(left, field.name), getattr(right, field.name))
            for field in fields(left)
        )
    if isinstance(left, Enum):
        return left is right
    if type(left) in (tuple, list):
        return len(left) == len(right) and all(
            _exact(a, b) for a, b in zip(left, right, strict=True)
        )
    return bool(left == right)


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, RecursionError, TypeError, ValueError, ZeroDivisionError,
    ):
        return False


def _seal(value: object) -> object:
    if not is_dataclass(value) or not hasattr(value, "digest"):
        raise TypeError("only digest-bearing dataclasses can be sealed")
    provisional = replace(value, digest="")
    return replace(provisional, digest=_sha256(provisional))


def _seal_valid(value: object, expected_type: type) -> bool:
    return (
        type(value) is expected_type and _is_sha256(value.digest)
        and value.digest == _sha256(replace(value, digest=""))
    )


def _pins_verify() -> bool:
    return _fails_closed(lambda: (
        type(FROZEN_SOURCE_PINS) is tuple
        and len(FROZEN_SOURCE_PINS) == 20
        and all(
            type(row) is tuple and len(row) == 2
            and type(row[0]) is str and bool(row[0])
            and _is_sha256(row[1])
            and (_root() / row[0]).is_file()
            and hashlib.sha256((_root() / row[0]).read_bytes()).hexdigest()
                == row[1]
            for row in FROZEN_SOURCE_PINS
        )
    ))


class NodeKind(str, Enum):
    CHAIN_OBJECT = "chain-object"
    CHAIN_PRESENTATION = "chain-presentation"
    GLOBULAR_PRESENTATION = "globular-presentation"
    FINITE_INSTANCE = "finite-coefficient-instance"
    SIMPLICIAL_PRESENTATION = "simplicial-presentation"
    EQUATIONAL_ATLAS = "equational-atlas"
    REWRITE_ATLAS = "rewrite-atlas"
    POINTED_PRESENTATION = "pointed-presentation"
    DERIVED_OPERATION = "derived-operation"
    ANALYTIC_PRESENTATION = "analytic-presentation"
    SOURCE_LANGUAGE = "source-language"
    TARGET_LANGUAGE = "target-language"
    SEMANTIC_TARGET = "semantic-target"
    ENDPOINT_WITNESS = "endpoint-witness"
    POSITIVE_INVENTORY = "positive-inventory"
    GROUP_COMPLETION = "group-completion"


class ArrowKind(str, Enum):
    DIFFERENTIAL = "differential"
    CONTRACTION = "contraction"
    ZERO_MAP = "zero-map"
    IDENTITY = "identity"
    COORDINATE_EQUIVALENCE = "coordinate-equivalence"
    PROJECTION = "projection"
    COEFFICIENT_INSTANCE = "coefficient-instance"
    SIMPLICIAL_CONSTRUCTION = "simplicial-construction"
    NORMALIZATION = "normalization"
    REWRITE_ENRICHMENT = "rewrite-enrichment"
    DERIVED_OPERATION = "derived-operation"
    ANALYTIC_CONJUGACY = "analytic-conjugacy"
    SOURCE_COMPILATION = "source-compilation"
    SEMANTIC_EVALUATION = "semantic-evaluation"
    ENDPOINT_SELECTION = "endpoint-selection"
    GROUP_COMPLETION = "group-completion"
    COLLECTION_HOMOMORPHISM = "collection-homomorphism"


class DomainKind(str, Enum):
    ADDITIVE_COMMUTATIVE_GROUP = "arbitrary-additive-commutative-group"
    F2 = "F2"
    F3 = "F3"
    GROUP = "arbitrary-group"
    POINTED_ADDITIVE_GROUP = "pointed-additive-commutative-group"
    NONZERO_REAL = "nonzero-real"
    STRONG_REAL = "maximal-strong-real-domain"
    FINITE_MAGMA_PANEL = "bounded-finite-magma-panel"
    REWRITE_PANEL = "selected-proof-relevant-panel"
    SINGLETON_ENDPOINT = "singleton-endpoint-witness"
    POSITIVE_FACE_MONOID = "positive-face-inventory-monoid"
    FORMAL_Z_COMPLETION = "formal-Z-face-word-completion"
    POLYNOMIAL_GROUP = "additive-polynomial-group"


class TheoryKind(str, Enum):
    CONTRACTIBLE_CHAIN = "contractible-three-term-chain"
    GLOBULAR_COORDINATES = "globular-cell-coordinates"
    WORK124_XOR_TOWER = "work124-XOR-globular-tower"
    WORK125_ETP = "work125-bounded-ETP-atlas"
    WORK126_REWRITE = "work126-proof-relevant-derivations"
    WORK129_F3_CHAIN = "work129-F3-chain"
    WORK129_GAMMA = "work129-Dold-Kan-Gamma"
    POINTED_RIGHT_DIVISION = "pointed-right-division"
    GROUP_OPERATIONS = "group-product-and-inverse"
    ADDITIVE_DIFFERENCE = "additive-right-difference"
    ADDITIVE_HEAP = "additive-heap"
    SIGN_LOG = "sign-log-nonzero-real"
    XOR_DIFFERENCE = "XOR-times-additive-difference"
    ELEMENTARY_SOURCE = "seven-operation-elementary-source"
    GUARDED_EML = "guarded-EML-target"
    DIRECT5 = "direct-five-target"
    REAL_EVALUATOR = "strong-real-source-semantics"
    FACE_ENDPOINT = "K0-versus-G-empty-endpoint"
    POSITIVE_FACE_WORDS = "positive-oriented-face-words"
    FACE_WORD_GROUP = "oriented-face-word-group-completion"
    POLYNOMIAL_SEMANTICS = "collected-polynomial-semantics"


class ComparisonKind(str, Enum):
    CHAIN_IDENTITY = "chain-identity"
    COORDINATE_ROUNDTRIP = "coordinate-roundtrip"
    GLOBULAR_SQUARE = "globular-projection-square"
    COEFFICIENT_INSTANCE = "coefficient-instance"
    PRESENTATION_AGREEMENT = "presentation-agreement"
    SOURCE_MEDIATED_COSPAN = "source-mediated-strong-semantic-cospan"
    KERNEL_EQUALITY = "formal-kernel-equality"
    COEFFICIENT_OBSTRUCTION = "unital-coefficient-transfer-obstruction"
    REPRESENTATION_BOUNDARY = "unregistered-target-representation-boundary"


class ComparisonVerdict(str, Enum):
    EQUAL = "equal"
    SOURCE_MEDIATED_AGREEMENT = "source-mediated-agreement"
    EQUAL_WITH_DISTINCT_INTERMEDIATES = "equal-with-distinct-intermediates"
    OBSTRUCTED = "obstructed"
    DELIBERATELY_INCOMPARABLE = "deliberately-incomparable"


class AbsenceKind(str, Enum):
    UNITAL_CROSS_FIELD_COEFFICIENT_TRANSFER = (
        "unital-cross-field-coefficient-ring-transfer"
    )
    UNREGISTERED_TARGET_REPRESENTATION_ARROW = (
        "no-registered-semantics-preserving-target-representation-arrow"
    )
    POSITIVE_INVERSE = "positive-realizability-inverse"
    GEOMETRIC_CARRIER = "geometric-carrier"
    GEOMETRIC_MORPHISM = "geometric-morphism"
    RANK_TRANSFER = "rank-transfer"
    PHI_LIFT = "Phi-lift"
    WORK97_STATUS_CHANGE = "Work97-status-change"


Matrix = tuple[tuple[int, ...], ...]


def _matrix(rows: Iterable[Iterable[int]]) -> Matrix:
    return tuple(tuple(int(entry) for entry in row) for row in rows)


def _identity(size: int) -> Matrix:
    return tuple(tuple(int(row == column) for column in range(size))
                 for row in range(size))


def _zero(target: int, source: int) -> Matrix:
    return tuple(tuple(0 for _ in range(source)) for _ in range(target))


def _matmul(left: Matrix, right: Matrix, middle: int) -> Matrix:
    if len(left) == 0:
        return ()
    source = len(right[0]) if right else 0
    return tuple(
        tuple(sum(left[row][index] * right[index][column]
                  for index in range(middle))
              for column in range(source))
        for row in range(len(left))
    )


def _matadd(left: Matrix, right: Matrix) -> Matrix:
    if len(left) != len(right) or any(
        len(a) != len(b) for a, b in zip(left, right, strict=True)
    ):
        raise ValueError("matrix shape mismatch")
    return tuple(
        tuple(a + b for a, b in zip(left_row, right_row, strict=True))
        for left_row, right_row in zip(left, right, strict=True)
    )


def _reduce(matrix: Matrix, modulus: int) -> Matrix:
    if type(modulus) is not int or modulus < 2:
        raise ValueError("modulus must be at least two")
    return tuple(tuple(entry % modulus for entry in row) for row in matrix)


@dataclass(frozen=True, slots=True)
class ZLinearMap:
    identifier: str
    source_dimension: int
    target_dimension: int
    matrix: Matrix

    def verifies(self) -> bool:
        return (
            type(self) is ZLinearMap
            and type(self.identifier) is str and bool(self.identifier)
            and type(self.source_dimension) is int and self.source_dimension >= 0
            and type(self.target_dimension) is int and self.target_dimension >= 0
            and type(self.matrix) is tuple and len(self.matrix) == self.target_dimension
            and all(type(row) is tuple and len(row) == self.source_dimension
                    for row in self.matrix)
            and all(type(entry) is int for row in self.matrix for entry in row)
        )

    def after(self, before: "ZLinearMap", identifier: str) -> "ZLinearMap":
        if self.source_dimension != before.target_dimension:
            raise ValueError("incompatible integer-linear maps")
        return ZLinearMap(
            identifier, before.source_dimension, self.target_dimension,
            _matmul(self.matrix, before.matrix, self.source_dimension),
        )


def _linear(identifier: str, source: int, target: int,
            rows: Iterable[Iterable[int]]) -> ZLinearMap:
    result = ZLinearMap(identifier, source, target, _matrix(rows))
    if not result.verifies():
        raise ValueError(f"invalid integer-linear map {identifier}")
    return result


@dataclass(frozen=True, slots=True)
class CoefficientInstance:
    identifier: str
    domain: DomainKind
    modulus: int
    d2: Matrix
    d1: Matrix
    h0: Matrix
    h1: Matrix
    one_coordinates_match: bool
    two_coordinates_match: bool
    source_projection_match: bool
    target_projection_match: bool
    upstream_identifier: str
    upstream_digest: str
    opposite_field_unital_coefficient_transfer: None
    geometric_rank: None
    phi_lift: None
    digest: str


@dataclass(frozen=True, slots=True)
class AdditiveBridgeCertificate:
    identifier: str
    coefficient_scope: DomainKind
    universal_reason: str
    c2_dimension: int
    c1_dimension: int
    c0_dimension: int
    d2: ZLinearMap
    d1: ZLinearMap
    h0: ZLinearMap
    h1: ZLinearMap
    one_forward: ZLinearMap
    one_inverse: ZLinearMap
    two_forward: ZLinearMap
    two_inverse: ZLinearMap
    chain_two_source: ZLinearMap
    chain_two_target: ZLinearMap
    globular_two_lower: ZLinearMap
    globular_two_upper: ZLinearMap
    identity_names: tuple[str, ...]
    identity_results: tuple[bool, ...]
    f2_instance: CoefficientInstance
    f3_instance: CoefficientInstance
    nonunital_zero_f3_to_f2_map_exists: bool
    unital_f3_to_f2_ring_hom: None
    required_unital_f3_to_f2_coefficient_transfer: None
    representation_rank: RankRef
    geometric_rank: None
    phi_lift: None
    digest: str


def _seal_instance(instance: CoefficientInstance) -> CoefficientInstance:
    return _seal(instance)  # type: ignore[return-value]


def _tower_images(mapping: w124.FiniteAlgebraMap) -> tuple[int, ...]:
    rows = tuple(row for row in mapping.rows if row.sort == "U")
    rows = tuple(sorted(rows, key=lambda row: row.source_index))
    return tuple(row.target_index for row in rows)


def _bits(value: int, width: int) -> tuple[int, ...]:
    return tuple((value >> shift) & 1 for shift in reversed(range(width)))


def build_additive_bridge_certificate() -> AdditiveBridgeCertificate:
    d2 = _linear("d2:c->(c,c)", 1, 2, ((1,), (1,)))
    d1 = _linear("d1:(u,v)->-u+v", 2, 1, ((-1, 1),))
    h0 = _linear("h0:a->(0,a)", 1, 2, ((0,), (1,)))
    h1 = _linear("h1:(u,v)->u", 2, 1, ((1, 0),))
    one_forward = _linear(
        "one:(a,u,v)->(a,a-u+v,u)", 3, 3,
        ((1, 0, 0), (1, -1, 1), (0, 1, 0)),
    )
    one_inverse = _linear(
        "one^-1:(a,b,p)->(a,p,b-a+p)", 3, 3,
        ((1, 0, 0), (0, 0, 1), (-1, 1, 1)),
    )
    two_forward = _linear(
        "two:(a,u,v,c)->(a,a-u+v,u,u+c)", 4, 4,
        ((1, 0, 0, 0), (1, -1, 1, 0),
         (0, 1, 0, 0), (0, 1, 0, 1)),
    )
    two_inverse = _linear(
        "two^-1:(a,b,p,q)->(a,p,b-a+p,q-p)", 4, 4,
        ((1, 0, 0, 0), (0, 0, 1, 0),
         (-1, 1, 1, 0), (0, 0, -1, 1)),
    )
    chain_source = _linear(
        "chain-two-source", 4, 3,
        ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0)),
    )
    chain_target = _linear(
        "chain-two-target", 4, 3,
        ((1, 0, 0, 0), (0, 1, 0, 1), (0, 0, 1, 1)),
    )
    glob_lower = _linear(
        "globular-two-lower", 4, 3,
        ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0)),
    )
    glob_upper = _linear(
        "globular-two-upper", 4, 3,
        ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1)),
    )
    names = (
        "d1-after-d2-zero", "d1-after-h0-identity-C0",
        "d2-after-h1-plus-h0-after-d1-identity-C1",
        "h1-after-d2-identity-C2", "one-inverse-after-forward",
        "one-forward-after-inverse", "two-inverse-after-forward",
        "two-forward-after-inverse", "source-projection-square",
        "target-projection-square",
    )
    results = (
        d1.after(d2, "d1d2").matrix == _zero(1, 1),
        d1.after(h0, "d1h0").matrix == _identity(1),
        _matadd(
            d2.after(h1, "d2h1").matrix,
            h0.after(d1, "h0d1").matrix,
        ) == _identity(2),
        h1.after(d2, "h1d2").matrix == _identity(1),
        one_inverse.after(one_forward, "one-left").matrix == _identity(3),
        one_forward.after(one_inverse, "one-right").matrix == _identity(3),
        two_inverse.after(two_forward, "two-left").matrix == _identity(4),
        two_forward.after(two_inverse, "two-right").matrix == _identity(4),
        one_forward.after(chain_source, "source-left").matrix
            == glob_lower.after(two_forward, "source-right").matrix,
        one_forward.after(chain_target, "target-left").matrix
            == glob_upper.after(two_forward, "target-right").matrix,
    )
    if not all(results):
        raise AssertionError("universal additive bridge identity failed")

    tower = w124.build_bit_tower()
    one_forward_f2 = _reduce(one_forward.matrix, 2)
    one_inverse_f2 = _reduce(one_inverse.matrix, 2)
    two_forward_f2 = _reduce(two_forward.matrix, 2)
    two_inverse_f2 = _reduce(two_inverse.matrix, 2)
    f2_one_matrix = (
        _reduce(_matmul(one_inverse_f2, one_forward_f2, 3), 2)
            == _identity(3)
        and _reduce(_matmul(one_forward_f2, one_inverse_f2, 3), 2)
            == _identity(3)
    )
    f2_two_matrix = (
        _reduce(_matmul(two_inverse_f2, two_forward_f2, 4), 2)
            == _identity(4)
        and _reduce(_matmul(two_forward_f2, two_inverse_f2, 4), 2)
            == _identity(4)
    )
    # Work 124 stores *globular* bit tuples.  Decode each tuple to chain
    # coordinates and encode it back before comparing its public projections.
    f2_one = f2_one_matrix and all(
        (lambda globular, chain, recovered: (
            recovered == globular
            and _tower_images(tower.source_one)[value] == recovered[0]
            and _tower_images(tower.target_one)[value] == recovered[1]
        ))(
            _bits(value, 3),
            (
                _bits(value, 3)[0],
                _bits(value, 3)[2],
                (_bits(value, 3)[1] - _bits(value, 3)[0]
                 + _bits(value, 3)[2]) % 2,
            ),
            (
                _bits(value, 3)[0],
                (_bits(value, 3)[0] - _bits(value, 3)[2]
                 + (_bits(value, 3)[1] - _bits(value, 3)[0]
                    + _bits(value, 3)[2])) % 2,
                _bits(value, 3)[2],
            ),
        )
        for value in range(8)
    )
    f2_two_source = all(
        _tower_images(tower.source_two)[value]
        == int("".join(str(bit) for bit in _bits(value, 4)[:3]), 2)
        for value in range(16)
    )
    f2_two_target = all(
        _tower_images(tower.target_two)[value]
        == int("".join(str(bit) for bit in (
            _bits(value, 4)[0], _bits(value, 4)[1], _bits(value, 4)[3]
        )), 2)
        for value in range(16)
    )
    f2_source_square = (
        _reduce(_matmul(one_forward_f2, _reduce(chain_source.matrix, 2), 3), 2)
        == _reduce(_matmul(_reduce(glob_lower.matrix, 2), two_forward_f2, 4), 2)
    )
    f2_target_square = (
        _reduce(_matmul(one_forward_f2, _reduce(chain_target.matrix, 2), 3), 2)
        == _reduce(_matmul(_reduce(glob_upper.matrix, 2), two_forward_f2, 4), 2)
    )
    f2 = _seal_instance(CoefficientInstance(
        "work130/F2-XOR-instance", DomainKind.F2, 2,
        _reduce(d2.matrix, 2), _reduce(d1.matrix, 2),
        _reduce(h0.matrix, 2), _reduce(h1.matrix, 2),
        f2_one, f2_two_matrix and f2_two_source and f2_two_target,
        f2_source_square and f2_two_source,
        f2_target_square and f2_two_target,
        tower.identifier, tower.tower_digest, None, None, None, "",
    ))

    chain = w129.build_chain_contraction_certificate()
    f3_maps = (
        chain.d2.matrix == _reduce(d2.matrix, 3),
        chain.d1.matrix == _reduce(d1.matrix, 3),
        chain.s0.matrix == _reduce(h0.matrix, 3),
        chain.s1.matrix == _reduce(h1.matrix, 3),
    )
    one_forward_f3 = _reduce(one_forward.matrix, 3)
    one_inverse_f3 = _reduce(one_inverse.matrix, 3)
    two_forward_f3 = _reduce(two_forward.matrix, 3)
    two_inverse_f3 = _reduce(two_inverse.matrix, 3)
    f3_one = (
        _reduce(_matmul(one_inverse_f3, one_forward_f3, 3), 3)
            == _identity(3)
        and _reduce(_matmul(one_forward_f3, one_inverse_f3, 3), 3)
            == _identity(3)
    )
    f3_two = (
        _reduce(_matmul(two_inverse_f3, two_forward_f3, 4), 3)
            == _identity(4)
        and _reduce(_matmul(two_forward_f3, two_inverse_f3, 4), 3)
            == _identity(4)
    )
    f3_source_square = (
        _reduce(_matmul(one_forward_f3, _reduce(chain_source.matrix, 3), 3), 3)
        == _reduce(_matmul(_reduce(glob_lower.matrix, 3), two_forward_f3, 4), 3)
    )
    f3_target_square = (
        _reduce(_matmul(one_forward_f3, _reduce(chain_target.matrix, 3), 3), 3)
        == _reduce(_matmul(_reduce(glob_upper.matrix, 3), two_forward_f3, 4), 3)
    )
    f3 = _seal_instance(CoefficientInstance(
        "work130/F3-chain-instance", DomainKind.F3, 3,
        _reduce(d2.matrix, 3), _reduce(d1.matrix, 3),
        _reduce(h0.matrix, 3), _reduce(h1.matrix, 3),
        all(f3_maps) and f3_one, all(f3_maps) and f3_two,
        all(f3_maps) and f3_source_square,
        all(f3_maps) and f3_target_square,
        w129.WORK129_IDENTIFIER, chain.digest, None, None, None, "",
    ))

    provisional = AdditiveBridgeCertificate(
        "work130/universal-additive-chain-globular-bridge/v1",
        DomainKind.ADDITIVE_COMMUTATIVE_GROUP,
        (
            "Every displayed map is an integer matrix, so all ten matrix "
            "identities hold after interpretation in every additive "
            "commutative group; no field division is used."
        ),
        1, 2, 1, d2, d1, h0, h1, one_forward, one_inverse,
        two_forward, two_inverse, chain_source, chain_target,
        glob_lower, glob_upper, names, results, f2, f3,
        True, None, None,
        RankRef(RankKind.REPRESENTATION, 1), None, None, "",
    )
    return _seal(provisional)  # type: ignore[return-value]


def _verify_instance(value: object, expected: CoefficientInstance) -> bool:
    return _fails_closed(lambda: (
        _seal_valid(value, CoefficientInstance)
        and _exact(value, expected)
        and value.modulus in (2, 3)
        and all((
            value.one_coordinates_match, value.two_coordinates_match,
            value.source_projection_match, value.target_projection_match,
        ))
        and value.opposite_field_unital_coefficient_transfer is None
        and value.geometric_rank is None and value.phi_lift is None
    ))


def _verify_bridge(value: object) -> bool:
    def check() -> bool:
        if not _seal_valid(value, AdditiveBridgeCertificate):
            return False
        expected = build_additive_bridge_certificate()
        return (
            _exact(value, expected)
            and value.coefficient_scope is DomainKind.ADDITIVE_COMMUTATIVE_GROUP
            and value.c2_dimension == value.c0_dimension == 1
            and value.c1_dimension == 2
            and all(mapping.verifies() for mapping in (
                value.d2, value.d1, value.h0, value.h1,
                value.one_forward, value.one_inverse,
                value.two_forward, value.two_inverse,
                value.chain_two_source, value.chain_two_target,
                value.globular_two_lower, value.globular_two_upper,
            ))
            and len(value.identity_names) == 10
            and value.identity_results == (True,) * 10
            and _verify_instance(value.f2_instance, expected.f2_instance)
            and _verify_instance(value.f3_instance, expected.f3_instance)
            and value.f2_instance.domain is DomainKind.F2
            and value.f3_instance.domain is DomainKind.F3
            and value.nonunital_zero_f3_to_f2_map_exists is True
            and value.unital_f3_to_f2_ring_hom is None
            and value.required_unital_f3_to_f2_coefficient_transfer is None
            and value.representation_rank
                == RankRef(RankKind.REPRESENTATION, 1)
            and value.representation_rank.verifies()
            and value.geometric_rank is None and value.phi_lift is None
        )
    return _fails_closed(check)


@dataclass(frozen=True, slots=True)
class AtlasNode:
    identifier: str
    kind: NodeKind
    domain: DomainKind
    theory: TheoryKind
    coefficient_label: str
    plain_grade: int | None
    literal_rank: RankRef | None
    rank_absence_reason: str | None
    historically_certified_carrier: bool
    registered_collect_map_available: bool
    realized_endpoint_phi_agreement: bool
    new_geometric_carrier_from_atlas: None
    phi_lift_beyond_registered_adapter: None
    digest: str


@dataclass(frozen=True, slots=True)
class AtlasArrow:
    identifier: str
    kind: ArrowKind
    source: str
    target: str
    source_domain: DomainKind
    target_domain: DomainKind
    source_theory: TheoryKind
    target_theory: TheoryKind
    literal_rank: RankRef | None
    rank_absence_reason: str | None
    evidence: str
    invertible: bool
    inverse_identifier: str | None
    is_semantics_preserving: bool
    is_target_to_target_representation_arrow: bool
    is_unital_coefficient_ring_transfer: bool
    geometric_morphism_realizing_arrow: None
    phi_lift_beyond_registered_adapter: None
    digest: str


@dataclass(frozen=True, slots=True)
class AtlasAbsence:
    identifier: str
    kind: AbsenceKind
    source: str | None
    target: str | None
    exact_scope: str
    evidence: None
    digest: str


@dataclass(frozen=True, slots=True)
class AtlasPath:
    identifier: str
    source: str
    target: str
    arrow_identifiers: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class PathExpression:
    source: str
    target: str
    coefficients: tuple[int, ...]
    paths: tuple[AtlasPath, ...]


@dataclass(frozen=True, slots=True)
class PathComparison:
    identifier: str
    kind: ComparisonKind
    source: str
    target: str
    left: PathExpression | None
    right: PathExpression | None
    verdict: ComparisonVerdict
    exact_witness: str
    verified: bool
    digest: str


@dataclass(frozen=True, slots=True)
class TypedRepresentationAtlas:
    identifier: str
    nodes: tuple[AtlasNode, ...]
    arrows: tuple[AtlasArrow, ...]
    absences: tuple[AtlasAbsence, ...]
    node_identifiers_unique: bool
    arrow_identifiers_unique: bool
    all_arrows_typed: bool
    registered_cross_field_unital_transfers: int
    registered_eml_direct5_target_arrows: int
    geometric_morphism_count: int
    phi_lift_count: int
    child_digests: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class ComparisonPanel:
    identifier: str
    comparisons: tuple[PathComparison, ...]
    exact_count: int
    equality_count: int
    source_mediated_count: int
    obstruction_count: int
    deliberate_incomparability_count: int
    all_paths_typed: bool
    all_verified: bool
    child_digests: tuple[str, ...]
    digest: str


def _node(
    identifier: str, kind: NodeKind, domain: DomainKind, theory: TheoryKind,
    coefficient: str, *, grade: int | None = None,
    rank: RankRef | None = None,
    rank_absence: str | None = None,
    historical_carrier: bool = False,
    collect_map: bool = False,
    endpoint_phi: bool = False,
) -> AtlasNode:
    if (rank is None) == (rank_absence is None):
        raise ValueError("node requires exactly one of rank or rank-absence")
    return _seal(AtlasNode(
        identifier, kind, domain, theory, coefficient, grade, rank,
        rank_absence, historical_carrier, collect_map, endpoint_phi,
        None, None, "",
    ))  # type: ignore[return-value]


def _arrow(
    nodes: dict[str, AtlasNode], identifier: str, kind: ArrowKind,
    source: str, target: str, evidence: str, *,
    rank: RankRef | None = None, rank_absence: str | None = None,
    invertible: bool = False, inverse: str | None = None,
    semantics: bool = True, target_to_target: bool = False,
    unital_transfer: bool = False,
) -> AtlasArrow:
    if source not in nodes or target not in nodes:
        raise KeyError("atlas arrow endpoint missing")
    if (rank is None) == (rank_absence is None):
        raise ValueError("arrow requires exactly one of rank or rank-absence")
    if invertible != (inverse is not None):
        raise ValueError("inverse metadata mismatch")
    return _seal(AtlasArrow(
        identifier, kind, source, target,
        nodes[source].domain, nodes[target].domain,
        nodes[source].theory, nodes[target].theory,
        rank, rank_absence, evidence, invertible, inverse, semantics,
        target_to_target, unital_transfer, None, None, "",
    ))  # type: ignore[return-value]


def _absence(
    identifier: str, kind: AbsenceKind, source: str | None,
    target: str | None, scope: str,
) -> AtlasAbsence:
    return _seal(AtlasAbsence(
        identifier, kind, source, target, scope, None, "",
    ))  # type: ignore[return-value]


def build_typed_representation_atlas() -> TypedRepresentationAtlas:
    rep = RankRef(RankKind.REPRESENTATION, 1)
    rewrite = RankRef(RankKind.REWRITE, 1)
    no_rank = "plain grading or aggregate presentation; no literal rank attached"
    rows: list[AtlasNode] = []

    def n(identifier: str, kind: NodeKind, domain: DomainKind,
          theory: TheoryKind, coefficient: str, **kwargs: object) -> None:
        rows.append(_node(
            identifier, kind, domain, theory, coefficient,
            grade=kwargs.get("grade"),  # type: ignore[arg-type]
            rank=kwargs.get("rank"),  # type: ignore[arg-type]
            rank_absence=kwargs.get("rank_absence"),  # type: ignore[arg-type]
            historical_carrier=kwargs.get("historical_carrier", False),  # type: ignore[arg-type]
            collect_map=kwargs.get("collect_map", False),  # type: ignore[arg-type]
            endpoint_phi=kwargs.get("endpoint_phi", False),  # type: ignore[arg-type]
        ))

    n("A.C2", NodeKind.CHAIN_OBJECT, DomainKind.ADDITIVE_COMMUTATIVE_GROUP,
      TheoryKind.CONTRACTIBLE_CHAIN, "A", grade=2,
      rank=RankRef(RankKind.CHAIN_LINEARIZATION, 2))
    n("A.C1", NodeKind.CHAIN_OBJECT, DomainKind.ADDITIVE_COMMUTATIVE_GROUP,
      TheoryKind.CONTRACTIBLE_CHAIN, "A^2", grade=1,
      rank=RankRef(RankKind.CHAIN_LINEARIZATION, 1))
    n("A.C0", NodeKind.CHAIN_OBJECT, DomainKind.ADDITIVE_COMMUTATIVE_GROUP,
      TheoryKind.CONTRACTIBLE_CHAIN, "A", grade=0,
      rank=RankRef(RankKind.CHAIN_LINEARIZATION, 0))
    for identifier, kind, theory, coefficient in (
        ("A.chain1", NodeKind.CHAIN_PRESENTATION,
         TheoryKind.CONTRACTIBLE_CHAIN, "(a,u,v) in A^3"),
        ("A.glob1", NodeKind.GLOBULAR_PRESENTATION,
         TheoryKind.GLOBULAR_COORDINATES, "(a,b,p) in A^3"),
        ("A.chain2", NodeKind.CHAIN_PRESENTATION,
         TheoryKind.CONTRACTIBLE_CHAIN, "(a,u,v,c) in A^4"),
        ("A.glob2", NodeKind.GLOBULAR_PRESENTATION,
         TheoryKind.GLOBULAR_COORDINATES, "(a,b,p,q) in A^4"),
    ):
        n(identifier, kind, DomainKind.ADDITIVE_COMMUTATIVE_GROUP,
          theory, coefficient, rank=rep)
    n("F2.chain-coordinates", NodeKind.FINITE_INSTANCE, DomainKind.F2,
      TheoryKind.CONTRACTIBLE_CHAIN, "F2; aggregate chain degrees 0..2",
      rank_absence="aggregate fixture; per-degree chain ranks stay separate")
    n("F2.work124-globular", NodeKind.FINITE_INSTANCE, DomainKind.F2,
      TheoryKind.WORK124_XOR_TOWER, "F2/XOR", rank_absence=no_rank)
    n("F3.schema", NodeKind.FINITE_INSTANCE, DomainKind.F3,
      TheoryKind.CONTRACTIBLE_CHAIN, "F3; aggregate chain degrees 0..2",
      rank_absence="aggregate fixture; no single literal rank")
    n("F3.work129-chain", NodeKind.FINITE_INSTANCE, DomainKind.F3,
      TheoryKind.WORK129_F3_CHAIN, "F3; chain degrees 0..2",
      rank_absence="per-degree chain-linearization ranks, not one node rank")
    n("F3.Gamma", NodeKind.SIMPLICIAL_PRESENTATION, DomainKind.F3,
      TheoryKind.WORK129_GAMMA, "F3; simplicial plain grades 0..4",
      rank_absence="simplicial degrees 0..4 are plain grades, not literal ranks")
    n("ETP.selected", NodeKind.EQUATIONAL_ATLAS,
      DomainKind.FINITE_MAGMA_PANEL, TheoryKind.WORK125_ETP,
      "finite magmas of order <=3 plus controls", rank_absence=no_rank)
    n("ETP.rewrite", NodeKind.REWRITE_ATLAS, DomainKind.REWRITE_PANEL,
      TheoryKind.WORK126_REWRITE, "selected eight-law panel", rank=rewrite)
    n("Q.pointed-group", NodeKind.POINTED_PRESENTATION, DomainKind.GROUP,
      TheoryKind.POINTED_RIGHT_DIVISION, "Q(x,y)=x*y^-1; point=1", rank=rep)
    n("Q.group-operations", NodeKind.DERIVED_OPERATION, DomainKind.GROUP,
      TheoryKind.GROUP_OPERATIONS, "multiplication and inverse", rank=rep)
    n("Q.additive", NodeKind.POINTED_PRESENTATION,
      DomainKind.POINTED_ADDITIVE_GROUP, TheoryKind.POINTED_RIGHT_DIVISION,
      "Q(x,y)=x-y; point=0", rank=rep)
    n("Q.additive-group-operations", NodeKind.DERIVED_OPERATION,
      DomainKind.POINTED_ADDITIVE_GROUP, TheoryKind.GROUP_OPERATIONS,
      "addition, negation, and zero on an AddCommGroup", rank=rep)
    n("D.additive", NodeKind.DERIVED_OPERATION,
      DomainKind.POINTED_ADDITIVE_GROUP, TheoryKind.ADDITIVE_DIFFERENCE,
      "D(x,y)=x-y", rank=rep)
    n("H.additive", NodeKind.DERIVED_OPERATION,
      DomainKind.ADDITIVE_COMMUTATIVE_GROUP, TheoryKind.ADDITIVE_HEAP,
      "H(a,u,v)=a-u+v", rank=rep)
    n("R*.sign-log", NodeKind.ANALYTIC_PRESENTATION,
      DomainKind.NONZERO_REAL, TheoryKind.SIGN_LOG,
      "C2 x R via (negativeBit,log(abs))", rank=rep)
    n("C2xR.xor-difference", NodeKind.DERIVED_OPERATION,
      DomainKind.NONZERO_REAL, TheoryKind.XOR_DIFFERENCE,
      "(xor,difference)", rank=rep)
    n("source.elementary7", NodeKind.SOURCE_LANGUAGE,
      DomainKind.STRONG_REAL, TheoryKind.ELEMENTARY_SOURCE,
      "id,exp,log,neg,add,mul,inv", rank=rep)
    n("target.EML", NodeKind.TARGET_LANGUAGE, DomainKind.STRONG_REAL,
      TheoryKind.GUARDED_EML, "guarded EML", rank=rep)
    n("target.direct5", NodeKind.TARGET_LANGUAGE, DomainKind.STRONG_REAL,
      TheoryKind.DIRECT5, "direct five-binary basis", rank=rep)
    n("semantic.real", NodeKind.SEMANTIC_TARGET, DomainKind.STRONG_REAL,
      TheoryKind.REAL_EVALUATOR, "source evaluator on maximal domain",
      rank_absence=no_rank)
    n("face.endpoint-pair", NodeKind.ENDPOINT_WITNESS,
      DomainKind.SINGLETON_ENDPOINT, TheoryKind.FACE_ENDPOINT,
      "K0 and G(empty)", rank_absence=no_rank, historical_carrier=True,
      endpoint_phi=True)
    for identifier in ("face.K0-positive", "face.G-empty-positive"):
        n(identifier, NodeKind.POSITIVE_INVENTORY,
          DomainKind.POSITIVE_FACE_MONOID, TheoryKind.POSITIVE_FACE_WORDS,
          "N-valued oriented face inventory derived from a certified endpoint",
          rank=rep, endpoint_phi=True)
    for identifier in ("face.K0-Z", "face.G-empty-Z"):
        n(identifier, NodeKind.GROUP_COMPLETION,
          DomainKind.FORMAL_Z_COMPLETION, TheoryKind.FACE_WORD_GROUP,
          "Z-valued oriented face-word inventory", rank=rep,
          collect_map=True, endpoint_phi=True)
    n("face.heap-cell-Z", NodeKind.GLOBULAR_PRESENTATION,
      DomainKind.FORMAL_Z_COMPLETION, TheoryKind.ADDITIVE_HEAP,
      "formal H(center,previous,next)", rank=rep, collect_map=True)
    n("collect.polynomial", NodeKind.SEMANTIC_TARGET,
      DomainKind.POLYNOMIAL_GROUP, TheoryKind.POLYNOMIAL_SEMANTICS,
      "generic additive collected polynomial", rank_absence=no_rank)

    nodes = {row.identifier: row for row in rows}
    arrows: list[AtlasArrow] = []

    def a(identifier: str, kind: ArrowKind, source: str, target: str,
          evidence: str, **kwargs: object) -> None:
        arrows.append(_arrow(
            nodes, identifier, kind, source, target, evidence,
            rank=kwargs.get("rank"),  # type: ignore[arg-type]
            rank_absence=kwargs.get("rank_absence"),  # type: ignore[arg-type]
            invertible=kwargs.get("invertible", False),  # type: ignore[arg-type]
            inverse=kwargs.get("inverse"),  # type: ignore[arg-type]
            semantics=kwargs.get("semantics", True),  # type: ignore[arg-type]
            target_to_target=kwargs.get("target_to_target", False),  # type: ignore[arg-type]
            unital_transfer=kwargs.get("unital_transfer", False),  # type: ignore[arg-type]
        ))

    a("chain.d2", ArrowKind.DIFFERENTIAL, "A.C2", "A.C1",
      "integer matrix ((1),(1))", rank=RankRef(RankKind.CHAIN_LINEARIZATION, 2))
    a("chain.d1", ArrowKind.DIFFERENTIAL, "A.C1", "A.C0",
      "integer row (-1,1)", rank=RankRef(RankKind.CHAIN_LINEARIZATION, 1))
    a("chain.zero20", ArrowKind.ZERO_MAP, "A.C2", "A.C0",
      "zero integer matrix", rank_absence="zero comparison map; no literal rank")
    a("chain.h0", ArrowKind.CONTRACTION, "A.C0", "A.C1",
      "integer column (0,1)", rank=RankRef(RankKind.CHAIN_LINEARIZATION, 0))
    a("chain.h1", ArrowKind.CONTRACTION, "A.C1", "A.C2",
      "integer row (1,0)", rank=RankRef(RankKind.CHAIN_LINEARIZATION, 1))
    for node_id in ("A.C0", "A.C1", "A.C2", "A.chain1", "A.glob1",
                    "A.chain2", "A.glob2", "F3.work129-chain",
                    "Q.pointed-group", "R*.sign-log"):
        a(f"id:{node_id}", ArrowKind.IDENTITY, node_id, node_id,
          "literal identity path", rank_absence="identity path; no new rank")
    a("coord.one.forward", ArrowKind.COORDINATE_EQUIVALENCE,
      "A.chain1", "A.glob1", "(a,u,v)->(a,a-u+v,u)", rank=rep,
      invertible=True, inverse="coord.one.inverse")
    a("coord.one.inverse", ArrowKind.COORDINATE_EQUIVALENCE,
      "A.glob1", "A.chain1", "(a,b,p)->(a,p,b-a+p)", rank=rep,
      invertible=True, inverse="coord.one.forward")
    a("coord.one.heap", ArrowKind.DERIVED_OPERATION,
      "A.chain1", "A.glob1",
      "full tuple (a,H(a,u,v),u)=(a,a-u+v,u)", rank=rep)
    a("coord.two.forward", ArrowKind.COORDINATE_EQUIVALENCE,
      "A.chain2", "A.glob2", "(a,u,v,c)->(a,a-u+v,u,u+c)", rank=rep,
      invertible=True, inverse="coord.two.inverse")
    a("coord.two.inverse", ArrowKind.COORDINATE_EQUIVALENCE,
      "A.glob2", "A.chain2", "(a,b,p,q)->(a,p,b-a+p,q-p)", rank=rep,
      invertible=True, inverse="coord.two.forward")
    a("chain.two.source", ArrowKind.PROJECTION, "A.chain2", "A.chain1",
      "(a,u,v,c)->(a,u,v)", rank_absence="plain globular projection")
    a("chain.two.target", ArrowKind.PROJECTION, "A.chain2", "A.chain1",
      "(a,u,v,c)->(a,u+c,v+c)", rank_absence="plain globular projection")
    a("glob.two.lower", ArrowKind.PROJECTION, "A.glob2", "A.glob1",
      "(a,b,p,q)->(a,b,p)", rank_absence="plain globular projection")
    a("glob.two.upper", ArrowKind.PROJECTION, "A.glob2", "A.glob1",
      "(a,b,p,q)->(a,b,q)", rank_absence="plain globular projection")
    a("F2.universal-coordinate-instance", ArrowKind.COEFFICIENT_INSTANCE,
      "F2.chain-coordinates", "F2.work124-globular",
      "reduce universal coordinate matrices mod 2", rank=rep)
    a("F2.work124-XOR-adapter", ArrowKind.COEFFICIENT_INSTANCE,
      "F2.chain-coordinates", "F2.work124-globular",
      "decode Work124 globular bits, then re-encode", rank=rep)
    a("F3.universal-chain-instance", ArrowKind.COEFFICIENT_INSTANCE,
      "F3.schema", "F3.work129-chain",
      "reduce universal d/h matrices mod 3", rank=rep)
    a("F3.work129-chain-fixture", ArrowKind.COEFFICIENT_INSTANCE,
      "F3.schema", "F3.work129-chain", "live Work129 chain matrices", rank=rep)
    a("F3.Gamma", ArrowKind.SIMPLICIAL_CONSTRUCTION,
      "F3.work129-chain", "F3.Gamma", "bounded Dold-Kan Gamma", rank=rep)
    a("F3.normalize", ArrowKind.NORMALIZATION, "F3.Gamma",
      "F3.work129-chain", "Moore normalization in degrees 0..4", rank=rep)
    a("ETP.proof-relevant-enrichment", ArrowKind.REWRITE_ENRICHMENT,
      "ETP.selected", "ETP.rewrite",
      "selected derivation paths and declared comparison cell", rank=rewrite)
    a("Q.reconstruct-group", ArrowKind.DERIVED_OPERATION,
      "Q.pointed-group", "Q.group-operations",
      "inverse=Q(1,x); product=Q(x,Q(1,y))", rank=rep,
      invertible=True, inverse="Q.group-reduct")
    a("Q.group-reduct", ArrowKind.DERIVED_OPERATION,
      "Q.group-operations", "Q.pointed-group", "Q(x,y)=x*y^-1", rank=rep,
      invertible=True, inverse="Q.reconstruct-group")
    a("Q.additive-reconstruct", ArrowKind.DERIVED_OPERATION,
      "Q.additive", "Q.additive-group-operations",
      "negation=Q(0,x); addition=Q(x,Q(0,y))", rank=rep,
      invertible=True, inverse="Q.additive-reduct")
    a("Q.additive-reduct", ArrowKind.DERIVED_OPERATION,
      "Q.additive-group-operations", "Q.additive",
      "Q(x,y)=x-y in the same AddCommGroup domain", rank=rep,
      invertible=True, inverse="Q.additive-reconstruct")
    a("Q.to-difference", ArrowKind.DERIVED_OPERATION,
      "Q.additive", "D.additive", "Q(x,y)=D(x,y)=x-y", rank=rep)
    a("D.to-heap", ArrowKind.DERIVED_OPERATION, "D.additive", "H.additive",
      "H(a,u,v)=D(D(a,u),D(0,v)); the point 0 is explicitly charged", rank=rep)
    a("sign.work128-bridge", ArrowKind.ANALYTIC_CONJUGACY,
      "R*.sign-log", "C2xR.xor-difference",
      "division conjugates to (XOR,difference)", rank=rep,
      invertible=True, inverse="sign.work128-inverse")
    a("sign.work128-inverse", ArrowKind.ANALYTIC_CONJUGACY,
      "C2xR.xor-difference", "R*.sign-log",
      "(bit,r)->(-1)^bit exp(r)", rank=rep,
      invertible=True, inverse="sign.work128-bridge")
    a("sign.four-case-split", ArrowKind.ANALYTIC_CONJUGACY,
      "R*.sign-log", "C2xR.xor-difference",
      "independent four sign cases plus log quotient", rank=rep)
    a("compile.EML", ArrowKind.SOURCE_COMPILATION,
      "source.elementary7", "target.EML",
      "Work127 guarded compiler with exact domain square", rank=rep)
    a("compile.direct5", ArrowKind.SOURCE_COMPILATION,
      "source.elementary7", "target.direct5",
      "Work128 direct-five compiler with exact domain square", rank=rep)
    a("evaluate.EML", ArrowKind.SEMANTIC_EVALUATION,
      "target.EML", "semantic.real", "evaluate only on source maximal domain",
      rank_absence="semantic evaluation, not a representation rank")
    a("evaluate.direct5", ArrowKind.SEMANTIC_EVALUATION,
      "target.direct5", "semantic.real", "evaluate only on source maximal domain",
      rank_absence="semantic evaluation, not a representation rank")
    for suffix, target in (("K0", "face.K0-positive"),
                           ("G-empty", "face.G-empty-positive")):
        a(f"face.select-{suffix}", ArrowKind.ENDPOINT_SELECTION,
          "face.endpoint-pair", target, f"select live {suffix} endpoint",
          rank_absence="constant endpoint witness")
    a("face.complete-K0", ArrowKind.GROUP_COMPLETION,
      "face.K0-positive", "face.K0-Z", "canonical N->Z inventory embedding",
      rank=rep)
    a("face.complete-G-empty", ArrowKind.GROUP_COMPLETION,
      "face.G-empty-positive", "face.G-empty-Z",
      "canonical N->Z inventory embedding", rank=rep)
    a("face.collect-K0", ArrowKind.COLLECTION_HOMOMORPHISM,
      "face.K0-Z", "collect.polynomial", "collect oriented words multiplicatively",
      rank_absence="additive semantic homomorphism")
    a("face.collect-G-empty", ArrowKind.COLLECTION_HOMOMORPHISM,
      "face.G-empty-Z", "collect.polynomial", "collect oriented words multiplicatively",
      rank_absence="additive semantic homomorphism")
    a("face.heap-instance", ArrowKind.COEFFICIENT_INSTANCE,
      "H.additive", "face.heap-cell-Z",
      "instantiate A with the formal oriented-face-word group", rank=rep)
    a("face.build-heap-kernel-cell", ArrowKind.DERIVED_OPERATION,
      "face.endpoint-pair", "face.heap-cell-Z",
      "center=G(empty), previous=G(empty), next=K0; H=K0 and "
      "next-previous is the sealed delta",
      rank=rep)
    a("face.heap-collect", ArrowKind.COLLECTION_HOMOMORPHISM,
      "face.heap-cell-Z", "collect.polynomial",
      "collect preserves H; next-previous in kernel iff collected target=source",
      rank_absence="registered collect homomorphism/polynomial semantics, not a Phi lift")

    absences = (
        _absence(
            "absence.unital-F3-to-F2", AbsenceKind.UNITAL_CROSS_FIELD_COEFFICIENT_TRANSFER,
            "F3.schema", "F2.chain-coordinates",
            "No unital coefficient-ring hom/representation transfer preserving 1; "
            "the nonunital zero map still exists and is not an atlas transfer.",
        ),
        _absence(
            "absence.unital-F2-to-F3", AbsenceKind.UNITAL_CROSS_FIELD_COEFFICIENT_TRANSFER,
            "F2.chain-coordinates", "F3.schema",
            "No unital cross-field coefficient transfer is registered; this is "
            "not a claim that no set function or nonunital zero map exists.",
        ),
        _absence(
            "absence.EML-to-direct5", AbsenceKind.UNREGISTERED_TARGET_REPRESENTATION_ARROW,
            "target.EML", "target.direct5",
            "No semantics-preserving target compiler/representation-arrow evidence "
            "is registered; constant set functions are irrelevant.",
        ),
        _absence(
            "absence.direct5-to-EML", AbsenceKind.UNREGISTERED_TARGET_REPRESENTATION_ARROW,
            "target.direct5", "target.EML",
            "Only the common-source cospan is certified; no reverse target compiler "
            "evidence is registered.",
        ),
        _absence(
            "absence.positive-completion-inverse", AbsenceKind.POSITIVE_INVERSE,
            None, None,
            "No global inverse/retraction sends every signed formal Z inventory "
            "to a positive realizable inventory; this does not deny inversion on "
            "the embedded K0 or G(empty) endpoint elements.",
        ),
        _absence("absence.new-carrier", AbsenceKind.GEOMETRIC_CARRIER, None, None,
                 "No new carrier is constructed from an atlas representation; the "
                 "historically certified K0/G(empty) carriers remain recorded."),
        _absence("absence.geometric-morphism", AbsenceKind.GEOMETRIC_MORPHISM,
                 None, None, "No certified primary-line carrier-geometric or "
                 "cell-attaching morphism realizes an atlas algebra arrow; the "
                 "analytic sign/log homeomorphism remains positive evidence."),
        _absence("absence.rank-transfer", AbsenceKind.RANK_TRANSFER, None, None,
                 "Plain grade, chain rank, rewrite rank, representation rank, and "
                 "geometric rank remain distinct constructors."),
        _absence("absence.Phi-lift", AbsenceKind.PHI_LIFT, None, None,
                 "No Phi lift beyond the registered kappa/collect adapter is built."),
        _absence("absence.Work97-change", AbsenceKind.WORK97_STATUS_CHANGE, None, None,
                 "Work97 frozen status is unchanged."),
    )
    node_ids = tuple(row.identifier for row in rows)
    arrow_ids = tuple(row.identifier for row in arrows)
    cross = sum(
        {row.source_domain, row.target_domain} == {DomainKind.F2, DomainKind.F3}
        for row in arrows
    )
    target_pairs = {
        ("target.EML", "target.direct5"),
        ("target.direct5", "target.EML"),
    }
    direct_targets = sum(
        (row.source, row.target) in target_pairs
        for row in arrows
    )
    all_typed = all(
        row.source in nodes and row.target in nodes
        and row.source_domain is nodes[row.source].domain
        and row.target_domain is nodes[row.target].domain
        and row.source_theory is nodes[row.source].theory
        and row.target_theory is nodes[row.target].theory
        for row in arrows
    )
    children = tuple(row.digest for row in rows + arrows) + tuple(
        row.digest for row in absences
    )
    return _seal(TypedRepresentationAtlas(
        "work130/typed-representation-atlas/v1", tuple(rows), tuple(arrows),
        absences, len(node_ids) == len(set(node_ids)),
        len(arrow_ids) == len(set(arrow_ids)), all_typed, cross,
        direct_targets,
        sum(row.geometric_morphism_realizing_arrow is not None for row in arrows),
        sum(row.phi_lift_beyond_registered_adapter is not None for row in arrows),
        children, "",
    ))  # type: ignore[return-value]


def _verify_atlas(value: object) -> bool:
    def check() -> bool:
        if not _seal_valid(value, TypedRepresentationAtlas):
            return False
        expected = build_typed_representation_atlas()
        if not _exact(value, expected):
            return False
        nodes = {row.identifier: row for row in value.nodes}
        arrows = {row.identifier: row for row in value.arrows}
        if len(nodes) != len(value.nodes) or len(arrows) != len(value.arrows):
            return False
        return (
            value.node_identifiers_unique is True
            and value.arrow_identifiers_unique is True
            and value.all_arrows_typed is True
            and value.registered_cross_field_unital_transfers == 0
            and value.registered_eml_direct5_target_arrows == 0
            and value.geometric_morphism_count == 0
            and value.phi_lift_count == 0
            and all(_seal_valid(row, AtlasNode) for row in value.nodes)
            and all(
                _seal_valid(row, AtlasArrow)
                and ((row.literal_rank is not None)
                     != (row.rank_absence_reason is not None))
                and (row.literal_rank is None or row.literal_rank.verifies())
                and row.geometric_morphism_realizing_arrow is None
                and row.phi_lift_beyond_registered_adapter is None
                for row in value.arrows
            )
            and all(_seal_valid(row, AtlasAbsence) and row.evidence is None
                    for row in value.absences)
            and all(
                ((row.literal_rank is not None)
                 != (row.rank_absence_reason is not None))
                and (row.literal_rank is None or row.literal_rank.verifies())
                and row.new_geometric_carrier_from_atlas is None
                and row.phi_lift_beyond_registered_adapter is None
                for row in value.nodes
            )
            and nodes["face.endpoint-pair"].historically_certified_carrier
            and nodes["face.K0-positive"].realized_endpoint_phi_agreement
            and nodes["face.G-empty-positive"].realized_endpoint_phi_agreement
            and nodes["face.K0-Z"].registered_collect_map_available
            and nodes["face.G-empty-Z"].registered_collect_map_available
            and nodes["face.heap-cell-Z"].registered_collect_map_available
            and not nodes["face.heap-cell-Z"].realized_endpoint_phi_agreement
            and not any(
                {row.source_domain, row.target_domain}
                    == {DomainKind.F2, DomainKind.F3}
                for row in value.arrows
            )
            and not any(
                (row.source, row.target) in {
                    ("target.EML", "target.direct5"),
                    ("target.direct5", "target.EML"),
                }
                for row in value.arrows
            )
            and value.child_digests
                == tuple(row.digest for row in value.nodes + value.arrows)
                   + tuple(row.digest for row in value.absences)
        )
    return _fails_closed(check)


def _path(atlas: TypedRepresentationAtlas, identifier: str,
          arrow_identifiers: tuple[str, ...]) -> AtlasPath:
    if type(arrow_identifiers) is not tuple or not arrow_identifiers:
        raise ValueError("atlas paths must contain at least one registered arrow")
    arrows = {row.identifier: row for row in atlas.arrows}
    selected = tuple(arrows[name] for name in arrow_identifiers)
    if any(left.target != right.source
           for left, right in zip(selected, selected[1:])):
        raise ValueError("noncomposable atlas path")
    return AtlasPath(
        identifier, selected[0].source, selected[-1].target,
        arrow_identifiers,
    )


def _verify_path(path: object, atlas: TypedRepresentationAtlas) -> bool:
    return _fails_closed(lambda: (
        type(path) is AtlasPath
        and type(path.identifier) is str and bool(path.identifier)
        and _exact(
            path,
            _path(atlas, path.identifier, path.arrow_identifiers),
        )
    ))


def _expression(paths: tuple[AtlasPath, ...],
                coefficients: tuple[int, ...] | None = None) -> PathExpression:
    if type(paths) is not tuple or not paths:
        raise ValueError("path expression cannot be empty")
    if coefficients is None:
        coefficients = (1,) * len(paths)
    if (
        type(coefficients) is not tuple or len(coefficients) != len(paths)
        or any(type(value) is not int or value == 0 for value in coefficients)
        or any(path.source != paths[0].source or path.target != paths[0].target
               for path in paths)
    ):
        raise ValueError("malformed path expression")
    return PathExpression(paths[0].source, paths[0].target, coefficients, paths)


def _verify_expression(value: object, atlas: TypedRepresentationAtlas,
                       source: str, target: str) -> bool:
    return _fails_closed(lambda: (
        type(value) is PathExpression
        and value.source == source and value.target == target
        and type(value.coefficients) is tuple
        and len(value.coefficients) == len(value.paths) > 0
        and all(type(coefficient) is int and coefficient != 0
                for coefficient in value.coefficients)
        and all(_verify_path(path, atlas) for path in value.paths)
        and all(path.source == source and path.target == target
                for path in value.paths)
    ))


def _comparison(
    identifier: str, kind: ComparisonKind, source: str, target: str,
    left: PathExpression | None, right: PathExpression | None,
    verdict: ComparisonVerdict, witness: str, verified: bool,
) -> PathComparison:
    return _seal(PathComparison(
        identifier, kind, source, target, left, right, verdict,
        witness, verified, "",
    ))  # type: ignore[return-value]


def build_comparison_panel(
    atlas: TypedRepresentationAtlas | None = None,
    bridge: AdditiveBridgeCertificate | None = None,
) -> ComparisonPanel:
    atlas = build_typed_representation_atlas() if atlas is None else atlas
    bridge = build_additive_bridge_certificate() if bridge is None else bridge
    if not _verify_atlas(atlas) or not _verify_bridge(bridge):
        raise ValueError("comparison panel requires exact live atlas and bridge")

    def p(identifier: str, *arrows: str) -> AtlasPath:
        return _path(atlas, identifier, tuple(arrows))

    comparisons: list[PathComparison] = []
    comparisons.append(_comparison(
        "C01.boundary-square", ComparisonKind.CHAIN_IDENTITY, "A.C2", "A.C0",
        _expression((p("d1-after-d2", "chain.d2", "chain.d1"),)),
        _expression((p("zero-C2-C0", "chain.zero20"),)),
        ComparisonVerdict.EQUAL, "(-1,1)*(1,1)^T=0 over Z", bridge.identity_results[0],
    ))
    comparisons.append(_comparison(
        "C02.contraction-degree-zero", ComparisonKind.CHAIN_IDENTITY,
        "A.C0", "A.C0",
        _expression((p("d1-after-h0", "chain.h0", "chain.d1"),)),
        _expression((p("identity-C0", "id:A.C0"),)),
        ComparisonVerdict.EQUAL, "d1 h0=id_A over Z", bridge.identity_results[1],
    ))
    comparisons.append(_comparison(
        "C03.contraction-degree-one", ComparisonKind.CHAIN_IDENTITY,
        "A.C1", "A.C1",
        _expression((
            p("d2-after-h1", "chain.h1", "chain.d2"),
            p("h0-after-d1", "chain.d1", "chain.h0"),
        )),
        _expression((p("identity-C1", "id:A.C1"),)),
        ComparisonVerdict.EQUAL, "d2 h1+h0 d1=id_A2 over Z",
        bridge.identity_results[2],
    ))
    comparisons.append(_comparison(
        "C04.contraction-degree-two", ComparisonKind.CHAIN_IDENTITY,
        "A.C2", "A.C2",
        _expression((p("h1-after-d2", "chain.d2", "chain.h1"),)),
        _expression((p("identity-C2", "id:A.C2"),)),
        ComparisonVerdict.EQUAL, "h1 d2=id_A over Z", bridge.identity_results[3],
    ))
    comparisons.append(_comparison(
        "C05.one-coordinate-roundtrip", ComparisonKind.COORDINATE_ROUNDTRIP,
        "A.chain1", "A.chain1",
        _expression((p("one-roundtrip", "coord.one.forward", "coord.one.inverse"),)),
        _expression((p("identity-chain1", "id:A.chain1"),)),
        ComparisonVerdict.EQUAL,
        "forward/inverse are two-sided integer-matrix inverses; this row displays the chain side",
        bridge.identity_results[4] and bridge.identity_results[5],
    ))
    comparisons.append(_comparison(
        "C06.two-coordinate-roundtrip", ComparisonKind.COORDINATE_ROUNDTRIP,
        "A.chain2", "A.chain2",
        _expression((p("two-roundtrip", "coord.two.forward", "coord.two.inverse"),)),
        _expression((p("identity-chain2", "id:A.chain2"),)),
        ComparisonVerdict.EQUAL,
        "forward/inverse are two-sided integer-matrix inverses; c=q-p",
        bridge.identity_results[6] and bridge.identity_results[7],
    ))
    comparisons.append(_comparison(
        "C07.source-projection-square", ComparisonKind.GLOBULAR_SQUARE,
        "A.chain2", "A.glob1",
        _expression((p("source-chain-route", "chain.two.source", "coord.one.forward"),)),
        _expression((p("source-globular-route", "coord.two.forward", "glob.two.lower"),)),
        ComparisonVerdict.EQUAL, "lower projection recovers Work124-form source",
        bridge.identity_results[8],
    ))
    comparisons.append(_comparison(
        "C08.target-projection-square", ComparisonKind.GLOBULAR_SQUARE,
        "A.chain2", "A.glob1",
        _expression((p("target-chain-route", "chain.two.target", "coord.one.forward"),)),
        _expression((p("target-globular-route", "coord.two.forward", "glob.two.upper"),)),
        ComparisonVerdict.EQUAL, "upper projection recovers Work124-form target",
        bridge.identity_results[9],
    ))
    comparisons.append(_comparison(
        "C09.globular-target-is-heap", ComparisonKind.GLOBULAR_SQUARE,
        "A.chain1", "A.glob1",
        _expression((p("coordinate-target", "coord.one.forward"),)),
        _expression((p("heap-target", "coord.one.heap"),)),
        ComparisonVerdict.EQUAL,
        "(a,a-u+v,u)=(a,H(a,u,v),u) in every AddCommGroup", True,
    ))
    comparisons.append(_comparison(
        "C10.F2-XOR-instance", ComparisonKind.COEFFICIENT_INSTANCE,
        "F2.chain-coordinates", "F2.work124-globular",
        _expression((p("F2-universal", "F2.universal-coordinate-instance"),)),
        _expression((p("F2-work124", "F2.work124-XOR-adapter"),)),
        ComparisonVerdict.EQUAL,
        "decode globular (a,b,p)/(a,b,p,q), then re-encode and match all Work124 projections",
        all((bridge.f2_instance.one_coordinates_match,
             bridge.f2_instance.two_coordinates_match,
             bridge.f2_instance.source_projection_match,
             bridge.f2_instance.target_projection_match)),
    ))
    comparisons.append(_comparison(
        "C11.F3-chain-instance", ComparisonKind.COEFFICIENT_INSTANCE,
        "F3.schema", "F3.work129-chain",
        _expression((p("F3-universal", "F3.universal-chain-instance"),)),
        _expression((p("F3-work129", "F3.work129-chain-fixture"),)),
        ComparisonVerdict.EQUAL,
        "the four universal d/h matrices reduce exactly to the live Work129 F3 fixture",
        all((bridge.f3_instance.one_coordinates_match,
             bridge.f3_instance.two_coordinates_match,
             bridge.f3_instance.source_projection_match,
             bridge.f3_instance.target_projection_match)),
    ))
    sign = w128.build_bridge_certificate()
    comparisons.append(_comparison(
        "C12.sign-XOR-difference", ComparisonKind.PRESENTATION_AGREEMENT,
        "R*.sign-log", "C2xR.xor-difference",
        _expression((p("sign-bridge", "sign.work128-bridge"),)),
        _expression((p("sign-four-cases", "sign.four-case-split"),)),
        ComparisonVerdict.EQUAL,
        "four signs give XOR and log(abs(x/y)) gives magnitude difference",
        sign.positive_square_holds and sign.left_inverse_holds
        and sign.right_inverse_holds and sign.all_four_sign_cases_hold
        and sign.source_evidence_level is w128.EvidenceLevel.ALGEBRAIC
        and sign.target_evidence_level is w128.EvidenceLevel.TOPOLOGICAL_CONJUGACY,
    ))
    comparisons.append(_comparison(
        "C13.no-unital-F3-to-F2-transfer",
        ComparisonKind.COEFFICIENT_OBSTRUCTION,
        "F3.schema", "F2.chain-coordinates", None, None,
        ComparisonVerdict.OBSTRUCTED,
        "a unital map would send 3*1=0 in F3 to 3*1=1 in F2; the nonunital zero map remains",
        (3 % 2) != 0 and bridge.nonunital_zero_f3_to_f2_map_exists
        and bridge.unital_f3_to_f2_ring_hom is None,
    ))
    eml_report = w127.build_safe_eml_compiler_report()
    direct_report = w128.build_alternative_binary_basis_report()
    semantic_equal = (
        w127.verify_safe_eml_compiler_report(eml_report)
        and w128.verify_alternative_binary_basis_report(direct_report)
        and all(row.evaluator_square.domains_exactly_equal
                and row.evaluator_square.values_exactly_equal
                for row in eml_report.selected_compilations)
        and all(row.domains_exactly_equal and row.values_exactly_equal
                for row in direct_report.compilations)
    )
    comparisons.append(_comparison(
        "C14.EML-direct5-source-cospan",
        ComparisonKind.SOURCE_MEDIATED_COSPAN,
        "source.elementary7", "semantic.real",
        _expression((p("source-EML-eval", "compile.EML", "evaluate.EML"),)),
        _expression((p("source-direct5-eval", "compile.direct5", "evaluate.direct5"),)),
        ComparisonVerdict.SOURCE_MEDIATED_AGREEMENT,
        "both maximal domains and evaluator values agree through the common seven-operation source",
        semantic_equal,
    ))
    comparisons.append(_comparison(
        "C15.EML-direct5-target-boundary",
        ComparisonKind.REPRESENTATION_BOUNDARY,
        "target.EML", "target.direct5", None, None,
        ComparisonVerdict.DELIBERATELY_INCOMPARABLE,
        "no semantics-preserving target compiler/representation-arrow evidence is registered; the cospan is not promoted",
        any(row.identifier == "absence.EML-to-direct5"
            and row.evidence is None for row in atlas.absences),
    ))
    face_report = face.build_face_word_reentry_report()
    comparisons.append(_comparison(
        "C16.face-word-heap-kernel-bridge", ComparisonKind.KERNEL_EQUALITY,
        "face.endpoint-pair", "collect.polynomial",
        _expression((p(
            "endpoint-G-empty-collect", "face.select-G-empty",
            "face.complete-G-empty", "face.collect-G-empty",
        ),)),
        _expression((p(
            "endpoint-heap-collect", "face.build-heap-kernel-cell",
            "face.heap-collect",
        ),)),
        ComparisonVerdict.EQUAL_WITH_DISTINCT_INTERMEDIATES,
        "A=formal face-word group: H(G,G,K0)=K0 and delta=K0-G is nonzero but lies in ker collect; endpoint Phi agreement remains adapter-scoped",
        face.verify_face_word_reentry_report(face_report)
        and face_report.endpoints.delta_nonzero
        and face_report.endpoints.delta_collects_to_zero
        and face_report.additive_heap.malcev_right
        and face_report.additive_heap.collect_homomorphism
        and face_report.additive_heap.collect_affine_square
        and face_report.additive_heap.equality_iff_kernel
        and face.additive_heap(
            face_report.endpoints.g_empty.group_element,
            face_report.endpoints.g_empty.group_element,
            face_report.endpoints.k0.group_element,
        ) == face_report.endpoints.k0.group_element
        and face.collect_equal_iff_difference_in_kernel(
            face_report.endpoints.k0.group_element,
            face_report.endpoints.g_empty.group_element,
        ),
    ))
    children = tuple(row.digest for row in comparisons)
    return _seal(ComparisonPanel(
        "work130/exact-sixteen-comparison-panel/v1", tuple(comparisons),
        len(comparisons),
        sum(row.verdict in (
            ComparisonVerdict.EQUAL,
            ComparisonVerdict.EQUAL_WITH_DISTINCT_INTERMEDIATES,
        ) for row in comparisons),
        sum(row.verdict is ComparisonVerdict.SOURCE_MEDIATED_AGREEMENT
            for row in comparisons),
        sum(row.verdict is ComparisonVerdict.OBSTRUCTED for row in comparisons),
        sum(row.verdict is ComparisonVerdict.DELIBERATELY_INCOMPARABLE
            for row in comparisons),
        all(
            (row.left is None and row.right is None)
            if row.verdict in (
                ComparisonVerdict.OBSTRUCTED,
                ComparisonVerdict.DELIBERATELY_INCOMPARABLE,
            ) else (
                row.left is not None and row.right is not None
                and _verify_expression(row.left, atlas, row.source, row.target)
                and _verify_expression(row.right, atlas, row.source, row.target)
            )
            for row in comparisons
        ),
        all(row.verified for row in comparisons), children, "",
    ))  # type: ignore[return-value]


def _verify_comparison_panel(
    value: object, atlas: TypedRepresentationAtlas,
    bridge: AdditiveBridgeCertificate,
) -> bool:
    def check() -> bool:
        if not _seal_valid(value, ComparisonPanel):
            return False
        expected = build_comparison_panel(atlas, bridge)
        return (
            _exact(value, expected)
            and value.exact_count == len(value.comparisons) == 16
            and value.equality_count == 13
            and value.source_mediated_count == 1
            and value.obstruction_count == 1
            and value.deliberate_incomparability_count == 1
            and value.all_paths_typed is True
            and value.all_verified is True
            and all(_seal_valid(row, PathComparison) and row.verified is True
                    for row in value.comparisons)
            and tuple(row.identifier for row in value.comparisons)
                == tuple(f"C{index:02d}." + row.identifier.split(".", 1)[1]
                         for index, row in enumerate(value.comparisons, start=1))
            and value.child_digests
                == tuple(row.digest for row in value.comparisons)
        )
    return _fails_closed(check)


@dataclass(frozen=True, slots=True)
class UpstreamRelease:
    work_identifier: str
    artifact_path: str
    artifact_sha256: str
    report_digest: str
    report_verified_live: bool
    predecessor_commit: str | None
    release_state: str
    digest: str


@dataclass(frozen=True, slots=True)
class UpstreamBundle:
    identifier: str
    releases: tuple[UpstreamRelease, ...]
    work_numbers: tuple[int, ...]
    all_reports_verified_live: bool
    exact_report_digests: tuple[str, ...]
    source_pins_verified_live: bool
    child_digests: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class CompilerCospanCertificate:
    identifier: str
    source_operations: tuple[str, ...]
    source_node: str
    eml_target_node: str
    direct5_target_node: str
    semantic_target_node: str
    eml_domains_exact: bool
    eml_evaluators_exact: bool
    direct5_domains_exact: bool
    direct5_evaluators_exact: bool
    common_maximal_domain: bool
    common_evaluator: bool
    target_syntax_arrow_evidence: None
    target_representation_arrow_evidence: None
    representation_rank: RankRef
    geometric_rank: None
    digest: str


@dataclass(frozen=True, slots=True)
class FaceWordKernelAtlasCertificate:
    identifier: str
    k0_inventory: tuple[tuple[tuple[tuple[str, int | None], ...], int], ...]
    g_empty_inventory: tuple[tuple[tuple[tuple[str, int | None], ...], int], ...]
    k0_positive_face_count: int
    g_empty_positive_face_count: int
    delta_coefficients: tuple[tuple[tuple[tuple[str, int | None], ...], int], ...]
    delta_nonzero: bool
    delta_collects_to_zero: bool
    endpoint_collections_equal: bool
    heap_endpoint_identity: bool
    kernel_iff_collected_source_target_equal: bool
    formal_completion_is_not_positive_realizability: bool
    historically_certified_endpoint_carriers_retained: bool
    new_carrier_or_move_from_kernel: None
    work97_status_changed: bool
    source_report_digest: str
    digest: str


@dataclass(frozen=True, slots=True)
class ScopeBoundaryCertificate:
    identifier: str
    universal_scope: str
    f2_f3_policy: str
    eml_direct5_policy: str
    face_completion_policy: str
    new_geometric_carrier: None
    primary_line_cell_morphism: None
    geometric_rank_transfer: None
    phi_lift_beyond_registered_adapter: None
    quotient_or_chain_homotopy_equivalence: None
    global_theory_claimed: bool
    work97_status_changed: bool
    retained_nonclaims: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class Work130RepresentationAtlasReport:
    identifier: str
    immutable_campaign_root: str
    predecessor_commit: str
    source_pins: tuple[tuple[str, str], ...]
    upstream: UpstreamBundle
    additive_bridge: AdditiveBridgeCertificate
    atlas: TypedRepresentationAtlas
    comparison_panel: ComparisonPanel
    compiler_cospan: CompilerCospanCertificate
    face_word_kernel: FaceWordKernelAtlasCertificate
    scope_boundary: ScopeBoundaryCertificate
    child_digests: tuple[str, ...]
    release_status: str
    release_ready: bool
    digest: str


@lru_cache(maxsize=1)
def _live_reports() -> tuple[object, ...]:
    return (
        w124.build_dimensional_equational_report(),
        w125.build_equational_micro_atlas_report(),
        w126.build_proof_relevant_derivation_report(),
        w127.build_safe_eml_compiler_report(),
        w128.build_alternative_binary_basis_report(),
        w129.build_group_rank_factorization_report(),
        face.build_face_word_reentry_report(),
    )


def _file_sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _release(identifier: str, path: str, report_digest: str,
             verified: bool, predecessor: str | None) -> UpstreamRelease:
    return _seal(UpstreamRelease(
        identifier, path, _file_sha(path), report_digest, verified,
        predecessor, "verified-live" if verified else "verification-failed", "",
    ))  # type: ignore[return-value]


@lru_cache(maxsize=1)
def build_upstream_bundle() -> UpstreamBundle:
    r124, r125, r126, r127, r128, r129, rface = _live_reports()
    assert type(r124) is w124.Work124DimensionalEquationalReport
    assert type(r125) is w125.Work125MicroAtlasReport
    assert type(r126) is w126.Work126ProofRelevantReport
    assert type(r127) is w127.Work127SafeEmlCompilerReport
    assert type(r128) is w128.Work128AlternativeBasisReport
    assert type(r129) is w129.Work129GroupRankFactorizationReport
    assert type(rface) is face.Work130FaceWordReentryReport
    rows = (
        _release(r124.identifier, "apoly/dimensional_equational.py",
                 r124.report_digest, r124.verifies(), None),
        _release(r125.identifier, "apoly/equational_micro_atlas.py",
                 r125.digest, r125.verifies(), r125.work124_commit),
        _release(r126.identifier, "apoly/proof_relevant_derivations.py",
                 r126.digest, r126.verifies(), r126.predecessor_commit),
        _release(r127.identifier, "apoly/eml_safe_compiler.py",
                 r127.digest, w127.verify_safe_eml_compiler_report(r127),
                 r127.frozen_predecessor_commit),
        _release(r128.identifier, "apoly/alternative_binary_bases.py",
                 r128.digest, w128.verify_alternative_binary_basis_report(r128),
                 r128.predecessor_commit),
        _release(r129.identifier, "apoly/group_rank_factorization.py",
                 r129.digest, w129.verify_group_rank_factorization_report(r129),
                 r129.predecessor.predecessor_commit),
        _release(rface.identifier, "apoly/face_word_reentry.py",
                 rface.digest, face.verify_face_word_reentry_report(rface), None),
    )
    return _seal(UpstreamBundle(
        "work130/live-upstream-release-bundle/v1", rows,
        (124, 125, 126, 127, 128, 129, 130),
        all(row.report_verified_live for row in rows),
        tuple(row.report_digest for row in rows), _pins_verify(),
        tuple(row.digest for row in rows), "",
    ))  # type: ignore[return-value]


_EXPECTED_UPSTREAM_REPORT_DIGESTS = (
    "cd77ae63671f7ef36add4024371fff0a7b648105865e3a055c6d3701e5a47105",
    "cb98af8061cd366d7036e75bb923341b3013f8e21dc0ea1c13dd6ad0048f56f3",
    "43ba4f0267f2ba5d0c707d29a3a5cfb9f5b6809977bc1cc4f57e107eb3b6f50d",
    "429c7a3b3ab9d9a6fb2e231547da7b3b3467e194f302c049064bbca74bac9581",
    "86a6b3db1e2ba95dbe3dcb6f84ff62ce74209d15ca48d65824e6a387f2cf8aa6",
    "5800ba30f1edea8fd07014d72e771f0958d5e940edef04774e4229b22ad3514b",
    "c5611a9d568ff3db54a4e66ca67bdd5da9db66a60ba293a7f7a28305724840dc",
)


def _verify_upstream(value: object) -> bool:
    return _fails_closed(lambda: (
        _seal_valid(value, UpstreamBundle)
        and _exact(value, build_upstream_bundle())
        and value.work_numbers == (124, 125, 126, 127, 128, 129, 130)
        and value.all_reports_verified_live is True
        and value.source_pins_verified_live is True
        and value.exact_report_digests == _EXPECTED_UPSTREAM_REPORT_DIGESTS
        and all(_seal_valid(row, UpstreamRelease)
                and row.report_verified_live is True
                and row.release_state == "verified-live"
                and _is_sha256(row.artifact_sha256)
                and _is_sha256(row.report_digest)
                for row in value.releases)
        and value.child_digests == tuple(row.digest for row in value.releases)
    ))


def build_compiler_cospan_certificate() -> CompilerCospanCertificate:
    reports = _live_reports()
    eml = reports[3]
    direct = reports[4]
    assert type(eml) is w127.Work127SafeEmlCompilerReport
    assert type(direct) is w128.Work128AlternativeBasisReport
    eml_domains = all(row.evaluator_square.domains_exactly_equal
                      for row in eml.selected_compilations)
    eml_values = all(row.evaluator_square.values_exactly_equal
                     for row in eml.selected_compilations)
    direct_rows = tuple(
        row for row in direct.compilations if row.basis is w128.BasisId.DIRECT5
    )
    operations = tuple(row.operation.value for row in eml.selected_compilations)
    if tuple(row.source_operation for row in direct_rows) != operations:
        raise AssertionError("EML/direct5 source-operation panels drifted")
    return _seal(CompilerCospanCertificate(
        "work130/EML-direct5-source-mediated-cospan/v1", operations,
        "source.elementary7", "target.EML", "target.direct5", "semantic.real",
        eml_domains, eml_values,
        all(row.domains_exactly_equal for row in direct_rows),
        all(row.values_exactly_equal for row in direct_rows),
        eml_domains and all(row.domains_exactly_equal for row in direct_rows),
        eml_values and all(row.values_exactly_equal for row in direct_rows),
        None, None, RankRef(RankKind.REPRESENTATION, 1), None, "",
    ))  # type: ignore[return-value]


def _verify_cospan(value: object) -> bool:
    return _fails_closed(lambda: (
        _seal_valid(value, CompilerCospanCertificate)
        and _exact(value, build_compiler_cospan_certificate())
        and value.source_operations == ("id", "exp", "log", "neg", "add", "mul", "inv")
        and all((
            value.eml_domains_exact, value.eml_evaluators_exact,
            value.direct5_domains_exact, value.direct5_evaluators_exact,
            value.common_maximal_domain, value.common_evaluator,
        ))
        and value.target_syntax_arrow_evidence is None
        and value.target_representation_arrow_evidence is None
        and value.representation_rank == RankRef(RankKind.REPRESENTATION, 1)
        and value.representation_rank.verifies()
        and value.geometric_rank is None
    ))


def _inventory_rows(inventory: face.PositiveFaceInventory) -> tuple[
    tuple[tuple[tuple[str, int | None], ...], int], ...
]:
    return tuple((word.key, count) for word, count in inventory.entries)


def _group_rows(element: face.FaceWordGroupElement) -> tuple[
    tuple[tuple[tuple[str, int | None], ...], int], ...
]:
    return tuple((word.key, count) for word, count in element.coefficients)


def build_face_word_kernel_atlas_certificate() -> FaceWordKernelAtlasCertificate:
    report = _live_reports()[6]
    assert type(report) is face.Work130FaceWordReentryReport
    endpoint = report.endpoints
    g = endpoint.g_empty.group_element
    k0 = endpoint.k0.group_element
    return _seal(FaceWordKernelAtlasCertificate(
        "work130/formal-face-word-heap-kernel-bridge/v1",
        _inventory_rows(endpoint.k0.inventory),
        _inventory_rows(endpoint.g_empty.inventory),
        endpoint.k0.inventory.face_count, endpoint.g_empty.inventory.face_count,
        _group_rows(endpoint.delta), endpoint.delta_nonzero,
        endpoint.delta_collects_to_zero,
        endpoint.k0.collected == endpoint.g_empty.collected,
        face.additive_heap(g, g, k0) == k0,
        face.collect_equal_iff_difference_in_kernel(k0, g),
        True, True, None, False, report.digest, "",
    ))  # type: ignore[return-value]


def _verify_face_kernel(value: object) -> bool:
    return _fails_closed(lambda: (
        _seal_valid(value, FaceWordKernelAtlasCertificate)
        and _exact(value, build_face_word_kernel_atlas_certificate())
        and value.k0_positive_face_count == value.g_empty_positive_face_count == 4
        and value.delta_nonzero is True
        and value.delta_collects_to_zero is True
        and value.endpoint_collections_equal is True
        and value.heap_endpoint_identity is True
        and value.kernel_iff_collected_source_target_equal is True
        and value.formal_completion_is_not_positive_realizability is True
        and value.historically_certified_endpoint_carriers_retained is True
        and value.new_carrier_or_move_from_kernel is None
        and value.work97_status_changed is False
        and value.source_report_digest == face.EXPECTED_REPORT_DIGEST
    ))


def build_scope_boundary_certificate() -> ScopeBoundaryCertificate:
    return _seal(ScopeBoundaryCertificate(
        "work130/representation-atlas-scope-boundary/v1",
        "integer-linear identities valid in every additive commutative group",
        "F2/XOR and F3 are separate instances; no unital cross-field transfer is registered",
        "two strong-semantic paths through their common source; no target compiler arrow",
        "formal Z completion and positive realizable inventories remain different types",
        None, None, None, None, None, False, False,
        (
            "No global theory is concluded from this bounded atlas.",
            "No finite ETP census is promoted to global equational completeness.",
            "No rewrite comparison cell is promoted to a geometric filler.",
            "No Dold-Kan or coordinate arrow identifies simplicial grade, chain rank, representation rank, or geometric rank.",
            "No rank-skip repair is promoted to a quotient or ChainHomotopyEquiv.",
            "No EML/direct5 semantic cospan is promoted to a target syntax translation.",
            "No formal face-word kernel element is promoted to a carrier move, path, inverse, or realizability theorem.",
            "No Phi lift beyond the exact endpoint adapter is asserted.",
            "No historical Work97 status is changed.",
        ),
        "",
    ))  # type: ignore[return-value]


def _verify_scope(value: object) -> bool:
    return _fails_closed(lambda: (
        _seal_valid(value, ScopeBoundaryCertificate)
        and _exact(value, build_scope_boundary_certificate())
        and value.new_geometric_carrier is None
        and value.primary_line_cell_morphism is None
        and value.geometric_rank_transfer is None
        and value.phi_lift_beyond_registered_adapter is None
        and value.quotient_or_chain_homotopy_equivalence is None
        and value.global_theory_claimed is False
        and value.work97_status_changed is False
        and len(value.retained_nonclaims) == 9
    ))


def build_representation_atlas_report() -> Work130RepresentationAtlasReport:
    upstream = build_upstream_bundle()
    bridge = build_additive_bridge_certificate()
    atlas = build_typed_representation_atlas()
    panel = build_comparison_panel(atlas, bridge)
    cospan = build_compiler_cospan_certificate()
    kernel = build_face_word_kernel_atlas_certificate()
    scope = build_scope_boundary_certificate()
    children = (
        upstream.digest, bridge.digest, atlas.digest, panel.digest,
        cospan.digest, kernel.digest, scope.digest,
    )
    provisional = Work130RepresentationAtlasReport(
        WORK130_IDENTIFIER, IMMUTABLE_CAMPAIGN_ROOT,
        WORK129_PREDECESSOR_COMMIT, FROZEN_SOURCE_PINS, upstream, bridge,
        atlas, panel, cospan, kernel, scope, children,
        "released", True, "",
    )
    return _seal(provisional)  # type: ignore[return-value]


def verify_representation_atlas_report(report: object) -> bool:
    """Replay the complete exact release surface and fail closed on drift."""

    def check() -> bool:
        if not _seal_valid(report, Work130RepresentationAtlasReport):
            return False
        assert type(report) is Work130RepresentationAtlasReport
        expected = build_representation_atlas_report()
        return (
            _pins_verify()
            and _is_git_commit(WORK129_PREDECESSOR_COMMIT)
            and WORK129_PREDECESSOR_COMMIT
                == "02297a35528cdd600c90353d9f848c29456e2dbc"
            and _exact(report, expected)
            and report.identifier == WORK130_IDENTIFIER
            and report.immutable_campaign_root == IMMUTABLE_CAMPAIGN_ROOT
            and report.predecessor_commit == WORK129_PREDECESSOR_COMMIT
            and report.source_pins == FROZEN_SOURCE_PINS
            and _verify_upstream(report.upstream)
            and _verify_bridge(report.additive_bridge)
            and _verify_atlas(report.atlas)
            and _verify_comparison_panel(
                report.comparison_panel, report.atlas, report.additive_bridge,
            )
            and _verify_cospan(report.compiler_cospan)
            and _verify_face_kernel(report.face_word_kernel)
            and _verify_scope(report.scope_boundary)
            and report.child_digests == (
                report.upstream.digest, report.additive_bridge.digest,
                report.atlas.digest, report.comparison_panel.digest,
                report.compiler_cospan.digest, report.face_word_kernel.digest,
                report.scope_boundary.digest,
            )
            and type(EXPECTED_CHILD_DIGESTS) is tuple
            and len(EXPECTED_CHILD_DIGESTS) == 7
            and all(_is_sha256(digest) and digest != "0" * 64
                    for digest in EXPECTED_CHILD_DIGESTS)
            and report.child_digests == EXPECTED_CHILD_DIGESTS
            and _is_sha256(EXPECTED_REPORT_DIGEST)
            and EXPECTED_REPORT_DIGEST != "0" * 64
            and report.digest == EXPECTED_REPORT_DIGEST
            and report.release_status == "released"
            and report.release_ready is True
        )

    return _fails_closed(check)


def self_check() -> bool:
    """Run the exact release and representative nested mutation controls."""

    def check() -> bool:
        report = build_representation_atlas_report()
        if not verify_representation_atlas_report(report):
            return False
        if verify_representation_atlas_report(replace(report, release_ready=False)):
            return False
        if verify_representation_atlas_report(replace(
                report, release_status="provisional", digest="")):
            return False

        bad_f2 = _seal(replace(
            report.additive_bridge.f2_instance,
            one_coordinates_match=False, digest="",
        ))
        bad_bridge = _seal(replace(
            report.additive_bridge, f2_instance=bad_f2, digest="",
        ))
        if _verify_bridge(bad_bridge):
            return False

        first = report.comparison_panel.comparisons[0]
        bad_comparison = _seal(replace(first, verified=False, digest=""))
        bad_panel = _seal(replace(
            report.comparison_panel,
            comparisons=(bad_comparison,) + report.comparison_panel.comparisons[1:],
            child_digests=(bad_comparison.digest,)
                + report.comparison_panel.child_digests[1:],
            all_verified=False, digest="",
        ))
        if _verify_comparison_panel(
                bad_panel, report.atlas, report.additive_bridge):
            return False

        bad_kernel = _seal(replace(
            report.face_word_kernel,
            new_carrier_or_move_from_kernel="invented move", digest="",
        ))
        if _verify_face_kernel(bad_kernel):
            return False
        bad_cospan = _seal(replace(
            report.compiler_cospan,
            target_representation_arrow_evidence="invented compiler", digest="",
        ))
        if _verify_cospan(bad_cospan):
            return False
        return True

    return _fails_closed(check)


if __name__ == "__main__":
    raise SystemExit(0 if self_check() else 1)
