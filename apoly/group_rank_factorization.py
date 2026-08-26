"""Work 129: bounded group/rank factorization probes.

This module is an executable, deliberately finite detour.  It compares four
nearby constructions without identifying their ranks:

* an exact three-term chain complex over ``F_3`` and its Dold--Kan image;
* a nonabelian ``S_3`` crossed-module/internal-groupoid control;
* a chosen-relative-coordinate/base-change repair of one nonzero direct rank skip,
  again over ``F_3``;
* the positive/negative logarithmic ray charts adjacent to Work 127's EML
  compiler.

The Work-128 predecessor and the final Work-129 Lean companion are pinned
directly.  Simplicial degree, chain-linearization rank, representation rank,
and geometric rank remain different constructors.  The finite repair is not
packaged as a quotient or a ``ChainHomotopyEquiv``.  No geometric cell or
``Phi`` witness is inferred here.
"""

from __future__ import annotations

from dataclasses import dataclass, fields, is_dataclass, replace
from enum import Enum
import hashlib
import itertools
import json
import math
from pathlib import Path
from typing import Callable, Iterable

from . import alternative_binary_bases as ab
from . import eml_safe_compiler as eml
from . import equational_micro_atlas as ea
from .dimensional_equational import RankKind, RankRef


__all__ = [
    "WORK129_IDENTIFIER", "FROZEN_SOURCE_PINS",
    "WORK128_COMMIT", "EXPECTED_CHILD_DIGESTS",
    "EXPECTED_REPORT_DIGEST", "F3LinearMap",
    "ChainContractionCertificate", "DoldKanCertificate",
    "InvolutionCertificate", "FiniteLawCensus", "LawProfileCertificate",
    "CrossedModuleControl", "SplitRepairCertificate",
    "PhantomAccounting",
    "EmlRayChartCertificate", "PredecessorState",
    "Work129GroupRankFactorizationReport",
    "build_chain_contraction_certificate",
    "build_dold_kan_certificate", "build_involution_certificate",
    "build_law_profile_certificate", "build_crossed_module_control",
    "build_split_repair_certificate", "build_eml_ray_chart_certificate",
    "build_group_rank_factorization_report",
    "verify_group_rank_factorization_report", "self_check",
]


WORK129_IDENTIFIER = "Coh_poly/work129-group-rank-factorization/v1"
IMMUTABLE_CAMPAIGN_ROOT = "94f3f619047176746d0155f31ec6dce429e13dbd"
WORK128_COMMIT = "546d8246cfe0681412987c4b76795121c7e4d36b"
WORK128_REPORT_DIGEST = (
    "86a6b3db1e2ba95dbe3dcb6f84ff62ce74209d15ca48d65824e6a387f2cf8aa6"
)

FROZEN_SOURCE_PINS: tuple[tuple[str, str], ...] = (
    (
        "work-124.md",
        "1b162143e20632d93c5bb6656b0efc53cc71640d4a39e6e80d66483ec30b5821",
    ),
    (
        "apoly/dimensional_equational.py",
        "265fc7491d53f25268059171a99be827cc69dc7e1e6e16635dc545a274bcc4bf",
    ),
    (
        "env-lean/EnvLean/DimensionalEquational.lean",
        "62e1388bb0f47b79da3650d14fdfa6d56c460c816908dc129c7778f746c2e374",
    ),
    (
        "work-125.md",
        "c188ac5cae5798881d8128e419432be73147551ef3bc470011d2d8b8426387db",
    ),
    (
        "apoly/equational_micro_atlas.py",
        "08f5801eb7cbcfef8b5a19da9714e01950020d3bea1d3c94f720df53e5d7a046",
    ),
    (
        "env-lean/EnvLean/EquationalMicroAtlas.lean",
        "b5ddbbff799f8fe4dbf879de3287ecffb50d4afc602910323b05cc9cf6192a0e",
    ),
    (
        "work-127.md",
        "f0f92e56304130fb8ef53b326d2dd8d6fabae618b436b04aec18cfc2ee8b7576",
    ),
    (
        "apoly/eml_safe_compiler.py",
        "50576c4fb9cd2c2fc5f8ceaddc5d21649b1d74aaf2ba4de4b556936368d0a194",
    ),
    (
        "env-lean/EnvLean/SafeEMLCompiler.lean",
        "09f2afad8e67e256e63b5d3d62174dc398c3b16908c74dccced2ef8106d3de9c",
    ),
    (
        "work-128.md",
        "36bb177b8398a68bb1e8acdd0712c0eff06e7ec0f33c49c8cc916155cc8ef577",
    ),
    (
        "apoly/alternative_binary_bases.py",
        "397ce2e404604ee97c19033732959c025eb2707acd522e8335f1d7521439032a",
    ),
    (
        "env-lean/EnvLean/AlternativeBinaryBases.lean",
        "723a22d97f036a73219303f996fddcec4854469c04974ab7982924230b6186bf",
    ),
    (
        "env-lean/EnvLean/GroupRankFactorization.lean",
        "a4695324f9199dca7709941ae075e1d05998f28ca6f28114b69d72ceb0f131d8",
    ),
    (
        "env-lean/.lake/packages/mathlib/Mathlib/AlgebraicTopology/"
        "DoldKan/Equivalence.lean",
        "aad998ba3bcdef0aae6e881c8c9838a0237d1869ab79ca7b3de6aab83a707f83",
    ),
    (
        "env-lean/.lake/packages/mathlib/Mathlib/AlgebraicTopology/"
        "DoldKan/FunctorGamma.lean",
        "7941bd87fa46f51e7fa2f72d89c0fa91a04de3e0fd38848b54eec40e3cbfd5d8",
    ),
    (
        "env-lean/.lake/packages/mathlib/Mathlib/AlgebraicTopology/"
        "MooreComplex.lean",
        "fe3d64b1ae8d3a12acd81387d1e2467252e99c7cd71c26dc5ee6f329bb6d3b0a",
    ),
)

MATHLIB_COMMIT = "db584cd6d46c92f209a44c0f1c829460d327499d"
WORK127_REPORT_DIGEST = (
    "429c7a3b3ab9d9a6fb2e231547da7b3b3467e194f302c049064bbca74bac9581"
)

# Filled from a clean replay after all release fields are final.  Malformed or
# all-zero placeholders fail closed in the verifier.
EXPECTED_CHILD_DIGESTS: tuple[str, ...] = (
    "9bbc5b939c1205dfebdd7ec27a73c251a4a20813d561d6accc2ad10be3cd5ad4",
    "1ddf499150048e1c35b7acbb28869489b8cf1fb6b1b815f118c5da12b8fe484d",
    "30717bb37f0dfa87244174c45d85500be052352bd2b744b2874a6960eec90014",
    "4d9a44640d265db92751b2b4a2f732a074d4f7ea4f92557afec0d3a8831b2383",
    "d0b69fccebe155d4bb2f38d27c2e6f14f86548a5931472851e9a37f87922c475",
    "b41fa5221051af4d50a5c62a06795b79e40773af41dabe33c7280d8c7fd53f4c",
    "f058bd1899e5580275c2bd07f625f0a649a6a64558149a167e6ef260ba21305b",
    "fd579ff32437ebf6ef9a6825f2b3a26621b6c328dce7c1c4bedf4b89296150d2",
)
EXPECTED_REPORT_DIGEST = (
    "5800ba30f1edea8fd07014d72e771f0958d5e940edef04774e4229b22ad3514b"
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
    if type(left) is dict:
        return (
            len(left) == len(right)
            and all(key in right and _exact(value, right[key])
                    for key, value in left.items())
        )
    return bool(left == right)


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError,
        AssertionError,
        AttributeError,
        IndexError,
        KeyError,
        OSError,
        RecursionError,
        TypeError,
        ValueError,
        ZeroDivisionError,
    ):
        return False


def _seal(value: object) -> object:
    if not is_dataclass(value) or not hasattr(value, "digest"):
        raise TypeError("only digest-bearing dataclasses can be sealed")
    provisional = replace(value, digest="")
    return replace(provisional, digest=_sha256(provisional))


def _seal_valid(value: object, cls: type) -> bool:
    return (
        type(value) is cls and _is_sha256(value.digest)
        and value.digest == _sha256(replace(value, digest=""))
    )


def _pins_verify() -> bool:
    if type(FROZEN_SOURCE_PINS) is not tuple:
        return False
    try:
        return all(
            type(row) is tuple
            and len(row) == 2
            and type(row[0]) is str
            and _is_sha256(row[1])
            and (_root() / row[0]).is_file()
            and hashlib.sha256((_root() / row[0]).read_bytes()).hexdigest()
            == row[1]
            for row in FROZEN_SOURCE_PINS
        )
    except OSError:
        return False


Matrix = tuple[tuple[int, ...], ...]
Vector = tuple[int, ...]


def _matrix(rows: Iterable[Iterable[int]]) -> Matrix:
    return tuple(tuple(value % 3 for value in row) for row in rows)


def _zero(rows: int, columns: int) -> Matrix:
    return tuple(tuple(0 for _ in range(columns)) for _ in range(rows))


def _identity(size: int) -> Matrix:
    return tuple(
        tuple(int(row == column) for column in range(size))
        for row in range(size)
    )


def _matmul(left: Matrix, right: Matrix, middle: int) -> Matrix:
    rows = len(left)
    columns = len(right[0]) if right else 0
    return tuple(
        tuple(
            sum(left[row][index] * right[index][column]
                for index in range(middle)) % 3
            for column in range(columns)
        )
        for row in range(rows)
    )


def _matadd(left: Matrix, right: Matrix) -> Matrix:
    return tuple(
        tuple((a + b) % 3 for a, b in zip(lrow, rrow, strict=True))
        for lrow, rrow in zip(left, right, strict=True)
    )


def _matsub(left: Matrix, right: Matrix) -> Matrix:
    return tuple(
        tuple((a - b) % 3 for a, b in zip(lrow, rrow, strict=True))
        for lrow, rrow in zip(left, right, strict=True)
    )


def _rank(matrix: Matrix, columns: int) -> int:
    rows = [list(row) for row in matrix]
    pivot_row = 0
    for column in range(columns):
        pivot = next(
            (row for row in range(pivot_row, len(rows))
             if rows[row][column] % 3),
            None,
        )
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        inverse = 1 if rows[pivot_row][column] == 1 else 2
        rows[pivot_row] = [(inverse * value) % 3 for value in rows[pivot_row]]
        for row in range(len(rows)):
            if row == pivot_row:
                continue
            factor = rows[row][column] % 3
            if factor:
                rows[row] = [
                    (value - factor * pivot_value) % 3
                    for value, pivot_value in zip(
                        rows[row], rows[pivot_row], strict=True
                    )
                ]
        pivot_row += 1
    return pivot_row


@dataclass(frozen=True, slots=True)
class F3LinearMap:
    name: str
    source_dim: int
    target_dim: int
    matrix: Matrix

    def verifies(self) -> bool:
        return (
            type(self) is F3LinearMap
            and type(self.name) is str and bool(self.name)
            and type(self.source_dim) is int and self.source_dim >= 0
            and type(self.target_dim) is int and self.target_dim >= 0
            and type(self.matrix) is tuple
            and len(self.matrix) == self.target_dim
            and all(type(row) is tuple and len(row) == self.source_dim
                    for row in self.matrix)
            and all(type(value) is int and 0 <= value < 3
                    for row in self.matrix for value in row)
        )

    def after(self, before: "F3LinearMap", name: str) -> "F3LinearMap":
        if self.source_dim != before.target_dim:
            raise ValueError("incompatible linear maps")
        return F3LinearMap(
            name, before.source_dim, self.target_dim,
            _matmul(self.matrix, before.matrix, self.source_dim),
        )


def _linear(name: str, source: int, target: int, rows: Iterable[Iterable[int]]) -> F3LinearMap:
    result = F3LinearMap(name, source, target, _matrix(rows))
    if not result.verifies():
        raise ValueError(f"invalid map {name}")
    return result


@dataclass(frozen=True, slots=True)
class ChainContractionCertificate:
    coefficient_ring: str
    bases: tuple[tuple[str, ...], ...]
    d2: F3LinearMap
    d1: F3LinearMap
    s0: F3LinearMap
    s1: F3LinearMap
    boundary_square_zero: bool
    contraction_equations: tuple[bool, bool, bool]
    homology_dimensions: tuple[int, int, int]
    chain_ranks: tuple[RankRef, ...]
    digest: str


def build_chain_contraction_certificate() -> ChainContractionCertificate:
    d2 = _linear("d2", 1, 2, ((1,), (1,)))
    d1 = _linear("d1", 2, 1, ((2, 1),))
    s0 = _linear("s0", 1, 2, ((0,), (1,)))
    s1 = _linear("s1", 2, 1, ((1, 0),))
    square = d1.after(d2, "d1d2").matrix == _zero(1, 1)
    eq0 = d1.after(s0, "d1s0").matrix == _identity(1)
    eq1 = _matadd(
        d2.after(s1, "d2s1").matrix,
        s0.after(d1, "s0d1").matrix,
    ) == _identity(2)
    eq2 = s1.after(d2, "s1d2").matrix == _identity(1)
    provisional = ChainContractionCertificate(
        coefficient_ring="F3",
        bases=(("z",), ("p+", "p-"), ("c",)),
        d2=d2, d1=d1, s0=s0, s1=s1,
        boundary_square_zero=square,
        contraction_equations=(eq0, eq1, eq2),
        homology_dimensions=(0, 0, 0),
        chain_ranks=tuple(
            RankRef(RankKind.CHAIN_LINEARIZATION, degree)
            for degree in range(3)
        ),
        digest="",
    )
    return _seal(provisional)  # type: ignore[return-value]


def _verify_chain(value: object) -> bool:
    return _fails_closed(lambda: (
        _seal_valid(value, ChainContractionCertificate)
        and _exact(value, build_chain_contraction_certificate())
        and value.boundary_square_zero is True
        and value.contraction_equations == (True, True, True)
        and all(rank.verifies() for rank in value.chain_ranks)
    ))


@dataclass(frozen=True, slots=True)
class DKBasisVector:
    cuts: tuple[int, ...]
    local_basis: str


def _dk_basis(degree: int) -> tuple[DKBasisVector, ...]:
    rows: list[DKBasisVector] = [DKBasisVector((), "z")]
    for cut in range(degree):
        rows.extend((DKBasisVector((cut,), "p+"), DKBasisVector((cut,), "p-")))
    for left in range(degree):
        for right in range(left + 1, degree):
            rows.append(DKBasisVector((left, right), "c"))
    return tuple(rows)


def _eta(cuts: tuple[int, ...], vertex: int) -> int:
    return sum(cut < vertex for cut in cuts)


def _dk_map(source_degree: int, target_degree: int, alpha: tuple[int, ...], name: str) -> F3LinearMap:
    if len(alpha) != target_degree + 1:
        raise ValueError("bad simplex operator arity")
    source_basis = _dk_basis(source_degree)
    target_basis = _dk_basis(target_degree)
    target_index = {row: index for index, row in enumerate(target_basis)}
    output = [
        [0 for _ in range(len(source_basis))]
        for _ in range(len(target_basis))
    ]
    for column, vector in enumerate(source_basis):
        composite = tuple(_eta(vector.cuts, vertex) for vertex in alpha)
        image = tuple(dict.fromkeys(composite))
        target_cuts = tuple(
            index for index in range(target_degree)
            if composite[index] != composite[index + 1]
        )
        rank = len(vector.cuts)
        if image == tuple(range(rank + 1)):
            output[target_index[DKBasisVector(target_cuts, vector.local_basis)]][column] = 1
        elif image == tuple(range(1, rank + 1)):
            if vector.local_basis == "p+":
                output[target_index[DKBasisVector(target_cuts, "z")]][column] = 2
            elif vector.local_basis == "p-":
                output[target_index[DKBasisVector(target_cuts, "z")]][column] = 1
            elif vector.local_basis == "c":
                output[target_index[DKBasisVector(target_cuts, "p+")]][column] = 1
                output[target_index[DKBasisVector(target_cuts, "p-")]][column] = 1
    return _linear(name, len(source_basis), len(target_basis), output)


def _face(degree: int, index: int) -> F3LinearMap:
    alpha = tuple(vertex for vertex in range(degree + 1) if vertex != index)
    return _dk_map(degree, degree - 1, alpha, f"d{index}@{degree}")


def _degeneracy(degree: int, index: int) -> F3LinearMap:
    alpha = tuple(vertex if vertex <= index else vertex - 1
                  for vertex in range(degree + 2))
    return _dk_map(degree, degree + 1, alpha, f"s{index}@{degree}")


def _dold_kan_identity_counts() -> tuple[int, int, int]:
    face_count = 0
    for degree in range(2, 5):
        for left in range(degree + 1):
            for right in range(left + 1, degree + 1):
                lhs = _face(degree - 1, left).after(_face(degree, right), "lhs")
                rhs = _face(degree - 1, right - 1).after(_face(degree, left), "rhs")
                if lhs.matrix != rhs.matrix:
                    raise AssertionError("face identity failed")
                face_count += 1
    degeneracy_count = 0
    for degree in range(4):
        for left in range(degree + 1):
            for right in range(left, degree + 1):
                lhs = _degeneracy(degree + 1, right + 1).after(
                    _degeneracy(degree, left), "lhs"
                )
                rhs = _degeneracy(degree + 1, left).after(
                    _degeneracy(degree, right), "rhs"
                )
                if lhs.matrix != rhs.matrix:
                    raise AssertionError("degeneracy identity failed")
                degeneracy_count += 1
    mixed_count = 0
    for degree in range(4):
        for face_index in range(degree + 2):
            for degeneracy_index in range(degree + 1):
                lhs = _face(degree + 1, face_index).after(
                    _degeneracy(degree, degeneracy_index), "lhs"
                )
                if face_index < degeneracy_index:
                    rhs = _degeneracy(degree - 1, degeneracy_index - 1).after(
                        _face(degree, face_index), "rhs"
                    )
                elif face_index in (degeneracy_index, degeneracy_index + 1):
                    rhs = _linear("id", len(_dk_basis(degree)), len(_dk_basis(degree)),
                                  _identity(len(_dk_basis(degree))))
                else:
                    rhs = _degeneracy(degree - 1, degeneracy_index).after(
                        _face(degree, face_index - 1), "rhs"
                    )
                if lhs.matrix != rhs.matrix:
                    raise AssertionError("mixed identity failed")
                mixed_count += 1
    return face_count, degeneracy_count, mixed_count


def _normalization_data() -> tuple[tuple[int, ...], tuple[Matrix, ...]]:
    dimensions: list[int] = []
    differentials: list[Matrix] = []
    original = (
        _zero(0, 1),
        _matrix(((2, 1),)),
        _matrix(((1,), (1,))),
        ((),),
        (),
    )
    for degree in range(5):
        basis = _dk_basis(degree)
        normal_indices = (
            tuple(range(len(basis))) if degree == 0
            else tuple(index for index, row in enumerate(basis)
                       if row.cuts == tuple(range(degree)))
        )
        inclusion = tuple(
            tuple(int(row == index) for index in normal_indices)
            for row in range(len(basis))
        )
        stacked = tuple(
            row
            for face_index in range(1, degree + 1)
            for row in _face(degree, face_index).matrix
        )
        if _matmul(stacked, inclusion, len(basis)) != _zero(len(stacked), len(normal_indices)):
            raise AssertionError("normal basis is not in the Moore kernel")
        if _rank(stacked, len(basis)) != len(basis) - len(normal_indices):
            raise AssertionError("normal basis does not span the Moore kernel")
        dimensions.append(len(normal_indices))
        if degree > 0:
            target_indices = (
                tuple(range(len(_dk_basis(0)))) if degree == 1
                else tuple(index for index, row in enumerate(_dk_basis(degree - 1))
                           if row.cuts == tuple(range(degree - 1)))
            )
            restricted = tuple(
                tuple(_face(degree, 0).matrix[row][column]
                      for column in normal_indices)
                for row in target_indices
            )
            if restricted != original[degree]:
                raise AssertionError("normalization differential drift")
            differentials.append(restricted)
    return tuple(dimensions), tuple(differentials)


@dataclass(frozen=True, slots=True)
class DoldKanCertificate:
    coefficient_ring: str
    construction: str
    vector_dimensions_0_to_4: tuple[int, ...]
    cardinalities_0_to_4: tuple[int, ...]
    degree1_faces: tuple[Matrix, Matrix]
    degree2_faces: tuple[Matrix, Matrix, Matrix]
    identity_counts: tuple[int, int, int]
    total_identity_count: int
    normalization_dimensions: tuple[int, ...]
    normalization_differentials: tuple[Matrix, ...]
    normalized_equals_original: bool
    simplicial_degrees_0_to_4: tuple[int, ...]
    representation_arrow_rank: RankRef
    rank_boundary: str
    source_commit: str
    digest: str


def build_dold_kan_certificate() -> DoldKanCertificate:
    dimensions = tuple(len(_dk_basis(degree)) for degree in range(5))
    identities = _dold_kan_identity_counts()
    normal_dimensions, normal_differentials = _normalization_data()
    provisional = DoldKanCertificate(
        coefficient_ring="F3",
        construction="Gamma(C)_n=sum_{S subset {0,...,n-1}, |S|<=2} C_|S|",
        vector_dimensions_0_to_4=dimensions,
        cardinalities_0_to_4=tuple(3 ** dimension for dimension in dimensions),
        degree1_faces=(_face(1, 0).matrix, _face(1, 1).matrix),
        degree2_faces=tuple(_face(2, index).matrix for index in range(3)),  # type: ignore[arg-type]
        identity_counts=identities,
        total_identity_count=sum(identities),
        normalization_dimensions=normal_dimensions,
        normalization_differentials=normal_differentials,
        normalized_equals_original=True,
        simplicial_degrees_0_to_4=tuple(range(5)),
        representation_arrow_rank=RankRef(RankKind.REPRESENTATION, 1),
        rank_boundary=(
            "The integers 0..4 are simplicial degrees only. C <-> Gamma(C) is "
            "one representation-level coordinate arrow; neither datum is a "
            "geometric carrier rank."
        ),
        source_commit=MATHLIB_COMMIT,
        digest="",
    )
    return _seal(provisional)  # type: ignore[return-value]


def _verify_dold_kan(value: object) -> bool:
    return _fails_closed(lambda: (
        _seal_valid(value, DoldKanCertificate)
        and _exact(value, build_dold_kan_certificate())
        and value.vector_dimensions_0_to_4 == (1, 3, 6, 10, 15)
        and value.cardinalities_0_to_4 == (3, 27, 729, 59049, 14348907)
        and value.identity_counts == (19, 20, 40)
        and value.total_identity_count == 79
        and value.normalization_dimensions == (1, 2, 1, 0, 0)
        and value.simplicial_degrees_0_to_4 == (0, 1, 2, 3, 4)
        and value.representation_arrow_rank
        == RankRef(RankKind.REPRESENTATION, 1)
        and value.representation_arrow_rank.verifies()
    ))


def _chain_tau(degree: int) -> Matrix:
    return (_matrix(((2,),)), _matrix(((0, 1), (1, 0))), _matrix(((1,),)))[degree]


def _gamma_tau(degree: int) -> F3LinearMap:
    basis = _dk_basis(degree)
    output = [list(row) for row in _zero(len(basis), len(basis))]
    for column, vector in enumerate(basis):
        if vector.local_basis == "z":
            output[column][column] = 2
        elif vector.local_basis == "c":
            output[column][column] = 1
        else:
            partner = "p-" if vector.local_basis == "p+" else "p+"
            output[basis.index(DKBasisVector(vector.cuts, partner))][column] = 1
    return _linear(f"Gamma(tau)@{degree}", len(basis), len(basis), output)


@dataclass(frozen=True, slots=True)
class InvolutionCertificate:
    chain_tau: tuple[Matrix, ...]
    chain_map_equations: tuple[bool, bool]
    gamma_square_count: int
    gamma_face_naturality_count: int
    gamma_degeneracy_naturality_count: int
    all_verified: bool
    digest: str


def build_involution_certificate() -> InvolutionCertificate:
    chain = build_chain_contraction_certificate()
    chain_maps = (
        _matmul(_chain_tau(1), chain.d2.matrix, 2)
        == _matmul(chain.d2.matrix, _chain_tau(2), 1),
        _matmul(_chain_tau(0), chain.d1.matrix, 1)
        == _matmul(chain.d1.matrix, _chain_tau(1), 2),
    )
    square_count = 0
    for degree in range(5):
        tau = _gamma_tau(degree)
        if tau.after(tau, "square").matrix != _identity(tau.source_dim):
            raise AssertionError("Gamma(tau) is not involutive")
        square_count += 1
    face_count = 0
    for degree in range(1, 5):
        for index in range(degree + 1):
            if _gamma_tau(degree - 1).after(_face(degree, index), "lhs").matrix != \
                    _face(degree, index).after(_gamma_tau(degree), "rhs").matrix:
                raise AssertionError("face naturality failed")
            face_count += 1
    degeneracy_count = 0
    for degree in range(4):
        for index in range(degree + 1):
            if _gamma_tau(degree + 1).after(_degeneracy(degree, index), "lhs").matrix != \
                    _degeneracy(degree, index).after(_gamma_tau(degree), "rhs").matrix:
                raise AssertionError("degeneracy naturality failed")
            degeneracy_count += 1
    provisional = InvolutionCertificate(
        chain_tau=tuple(_chain_tau(degree) for degree in range(3)),
        chain_map_equations=chain_maps,
        gamma_square_count=square_count,
        gamma_face_naturality_count=face_count,
        gamma_degeneracy_naturality_count=degeneracy_count,
        all_verified=all(chain_maps),
        digest="",
    )
    return _seal(provisional)  # type: ignore[return-value]


@dataclass(frozen=True, slots=True)
class LawCounterexample:
    law: str
    assignment: tuple[tuple[str, int], ...]
    left: int
    right: int


@dataclass(frozen=True, slots=True)
class FiniteLawCensus:
    carrier: str
    operation: str
    order: int
    valuation_counts: tuple[tuple[str, int], ...]
    failure_counts: tuple[tuple[str, int], ...]
    profile: tuple[str, ...]


Permutation = tuple[int, int, int]


def _permutations() -> tuple[Permutation, ...]:
    return tuple(itertools.permutations(range(3)))  # type: ignore[return-value]


def _perm_mul(left: Permutation, right: Permutation) -> Permutation:
    return tuple(left[right[index]] for index in range(3))  # type: ignore[return-value]


def _perm_inv(value: Permutation) -> Permutation:
    return tuple(value.index(index) for index in range(3))  # type: ignore[return-value]


def _eval_operation_term(
    term: ea.MagmaTerm,
    assignment: dict[str, object],
    operation: Callable[[object, object], object],
) -> object:
    if term.variable is not None:
        return assignment[term.variable]
    return operation(
        _eval_operation_term(term.children[0], assignment, operation),
        _eval_operation_term(term.children[1], assignment, operation),
    )


def _finite_law_census(
    carrier: str,
    operation_name: str,
    elements: tuple[object, ...],
    operation: Callable[[object, object], object],
) -> FiniteLawCensus:
    if not elements:
        raise ValueError("law census requires a nonempty carrier")
    valuation_counts: list[tuple[str, int]] = []
    failure_counts: list[tuple[str, int]] = []
    profile: list[str] = []
    for law in ea.curated_laws():
        failures = 0
        valuations = 0
        for values in itertools.product(elements, repeat=len(law.variables)):
            assignment = dict(zip(law.variables, values, strict=True))
            left = _eval_operation_term(law.left, assignment, operation)
            right = _eval_operation_term(law.right, assignment, operation)
            valuations += 1
            if not _exact(left, right):
                failures += 1
        valuation_counts.append((law.identifier, valuations))
        failure_counts.append((law.identifier, failures))
        if failures == 0:
            profile.append(law.identifier)
    return FiniteLawCensus(
        carrier=carrier,
        operation=operation_name,
        order=len(elements),
        valuation_counts=tuple(valuation_counts),
        failure_counts=tuple(failure_counts),
        profile=tuple(profile),
    )


def _cyclic_operation(order: int, right_division: bool) -> Callable[[object, object], object]:
    if type(order) is not int or order <= 0:
        raise ValueError("cyclic order must be a positive exact integer")

    def operation(left: object, right: object) -> object:
        if type(left) is not int or type(right) is not int:
            raise TypeError("cyclic operation expects exact integers")
        return (left - right if right_division else left + right) % order

    return operation


def _s3_operation(right_division: bool) -> Callable[[object, object], object]:
    group = _permutations()

    def operation(left: object, right: object) -> object:
        if type(left) is not tuple or type(right) is not tuple:
            raise TypeError("S3 operation expects exact permutation tuples")
        if left not in group or right not in group:
            raise ValueError("value is not an S3 permutation")
        inverse_right = _perm_inv(right) if right_division else right
        return _perm_mul(left, inverse_right)

    return operation


def _cyclic_counterexamples(
    order: int,
    operation: Callable[[object, object], object],
    profile: tuple[str, ...],
) -> tuple[LawCounterexample, ...]:
    rows: list[LawCounterexample] = []
    elements = tuple(range(order))
    for law in ea.curated_laws():
        if law.identifier in profile:
            continue
        witness: LawCounterexample | None = None
        for values in itertools.product(elements, repeat=len(law.variables)):
            assignment = dict(zip(law.variables, values, strict=True))
            left = _eval_operation_term(law.left, assignment, operation)
            right = _eval_operation_term(law.right, assignment, operation)
            if type(left) is not int or type(right) is not int:
                raise TypeError("cyclic evaluator returned a non-integer")
            if left != right:
                witness = LawCounterexample(
                    law=law.identifier,
                    assignment=tuple(
                        (variable, assignment[variable])
                        for variable in law.variables
                    ),
                    left=left,
                    right=right,
                )
                break
        if witness is None:
            raise AssertionError("missing cyclic counterexample")
        rows.append(witness)
    return tuple(rows)


def _s3_law_profile() -> tuple[tuple[str, ...], int]:
    census = _finite_law_census(
        "S3", "group-multiplication", _permutations(), _s3_operation(False)
    )
    return census.profile, sum(int(count != 0) for _, count in census.failure_counts)


@dataclass(frozen=True, slots=True)
class LawProfileCertificate:
    law_order: tuple[str, ...]
    chain_grading_context: tuple[int, ...]
    simplicial_grading_context: tuple[int, ...]
    c3_group_multiplication: FiniteLawCensus
    c2_xor: FiniteLawCensus
    s3_group_multiplication: FiniteLawCensus
    c3_right_division: FiniteLawCensus
    s3_right_division: FiniteLawCensus
    abelian_f3_profile: tuple[str, ...]
    exponent2_abelian_profile: tuple[str, ...]
    s3_profile: tuple[str, ...]
    right_division_universal_profile: tuple[str, ...]
    abelian_counterexamples: tuple[LawCounterexample, ...]
    c3_right_division_counterexamples: tuple[LawCounterexample, ...]
    right_division_universality: str
    pointed_interdefinition: str
    constant_free_signature_boundary: str
    exact: bool
    digest: str


def build_law_profile_certificate() -> LawProfileCertificate:
    c3_product_operation = _cyclic_operation(3, False)
    c2_product_operation = _cyclic_operation(2, False)
    c3_division_operation = _cyclic_operation(3, True)
    c3_product = _finite_law_census(
        "C3", "group-multiplication", tuple(range(3)), c3_product_operation
    )
    c2_xor = _finite_law_census(
        "C2", "group-multiplication/XOR", tuple(range(2)), c2_product_operation
    )
    s3_product = _finite_law_census(
        "S3", "group-multiplication", _permutations(), _s3_operation(False)
    )
    c3_division = _finite_law_census(
        "C3", "right-division-Q", tuple(range(3)), c3_division_operation
    )
    s3_division = _finite_law_census(
        "S3", "right-division-Q", _permutations(), _s3_operation(True)
    )
    product_counterexamples = _cyclic_counterexamples(
        3, c3_product_operation, c3_product.profile
    )
    division_counterexamples = _cyclic_counterexamples(
        3, c3_division_operation, c3_division.profile
    )
    provisional = LawProfileCertificate(
        law_order=ea.ETP_LAW_ORDER,
        chain_grading_context=(0, 1, 2),
        simplicial_grading_context=(0, 1, 2, 3, 4),
        c3_group_multiplication=c3_product,
        c2_xor=c2_xor,
        s3_group_multiplication=s3_product,
        c3_right_division=c3_division,
        s3_right_division=s3_division,
        abelian_f3_profile=c3_product.profile,
        exponent2_abelian_profile=c2_xor.profile,
        s3_profile=s3_product.profile,
        right_division_universal_profile=("E40",),
        abelian_counterexamples=product_counterexamples,
        c3_right_division_counterexamples=division_counterexamples,
        right_division_universality=(
            "For every group, Q(x,x)=x*x^-1=e, so E40 is universal for "
            "right division. Exact C3 counterexamples reject each of the "
            "other seven curated laws."
        ),
        pointed_interdefinition=(
            "With a charged unit e, inv(x)=Q(e,x) and "
            "mul(x,y)=Q(x,Q(e,y)); conversely Q(x,y)=mul(x,inv(y)) "
            "in the pointed group structure."
        ),
        constant_free_signature_boundary=(
            "The pointed interdefinition charges e. It does not make group "
            "multiplication and Q isomorphic as constant-free one-operation "
            "ETP signatures; their exact finite law profiles differ."
        ),
        exact=True,
        digest="",
    )
    return _seal(provisional)  # type: ignore[return-value]


def _verify_laws(value: object) -> bool:
    return _fails_closed(lambda: (
        _seal_valid(value, LawProfileCertificate)
        and _exact(value, build_law_profile_certificate())
        and value.abelian_f3_profile == ("E43", "E4512")
        and value.chain_grading_context == (0, 1, 2)
        and value.simplicial_grading_context == (0, 1, 2, 3, 4)
        and value.exponent2_abelian_profile == ("E40", "E43", "E4512")
        and value.s3_profile == ("E4512",)
        and value.right_division_universal_profile == ("E40",)
        and value.c3_right_division.profile == ("E40",)
        and value.s3_right_division.profile == ("E40",)
        and len(value.abelian_counterexamples) == 6
        and len(value.c3_right_division_counterexamples) == 7
        and all(
            census.valuation_counts
            == tuple(
                (law.identifier, census.order ** len(law.variables))
                for law in ea.curated_laws()
            )
            for census in (
                value.c3_group_multiplication,
                value.c2_xor,
                value.s3_group_multiplication,
                value.c3_right_division,
                value.s3_right_division,
            )
        )
    ))


Arrow = tuple[Permutation, Permutation]


def _conjugate(group_element: Permutation, acted: Permutation) -> Permutation:
    return _perm_mul(_perm_mul(group_element, acted), _perm_inv(group_element))


def _arrow_mul(left: Arrow, right: Arrow) -> Arrow:
    h, g = left
    hp, gp = right
    return _perm_mul(h, _conjugate(g, hp)), _perm_mul(g, gp)


def _source(arrow: Arrow) -> Permutation:
    return arrow[1]


def _target(arrow: Arrow) -> Permutation:
    return _perm_mul(arrow[0], arrow[1])


def _vertical(after: Arrow, before: Arrow) -> Arrow:
    if _source(after) != _target(before):
        raise ValueError("arrows are not composable")
    return _perm_mul(after[0], before[0]), before[1]


@dataclass(frozen=True, slots=True)
class CrossedModuleControl:
    group: str
    group_order: int
    arrow_group_order: int
    boundary: str
    action: str
    crossed_module_axiom_checks: int
    arrow_group_axiom_checks: int
    source_target_homomorphism_checks: int
    category_axiom_checks: int
    interchange_checks: int
    pair_groupoid_identification: bool
    trivial_action_peiffer_counterexample: tuple[Permutation, Permutation]
    trivial_action_rejected: bool
    s3_law_profile: tuple[str, ...]
    all_verified: bool
    digest: str


def build_crossed_module_control() -> CrossedModuleControl:
    group = _permutations()
    identity: Permutation = (0, 1, 2)
    arrows = tuple((h, g) for h in group for g in group)
    crossed_checks = 0
    for g, h, k in itertools.product(group, repeat=3):
        if _conjugate(g, _perm_mul(h, k)) != _perm_mul(
                _conjugate(g, h), _conjugate(g, k)):
            raise AssertionError("action is not by automorphisms")
        if _conjugate(_perm_mul(g, h), k) != _conjugate(
                g, _conjugate(h, k)):
            raise AssertionError("action law failed")
        # The boundary is the identity, so equivariance compares the acted
        # element itself with conjugation by the boundary-group element.
        if _conjugate(g, h) != _perm_mul(
                _perm_mul(g, h), _perm_inv(g)):
            raise AssertionError("boundary equivariance failed")
        if _conjugate(h, k) != _perm_mul(_perm_mul(h, k), _perm_inv(h)):
            raise AssertionError("Peiffer law failed")
        crossed_checks += 4
    arrow_identity: Arrow = (identity, identity)
    arrow_group_checks = 0
    for arrow in arrows:
        h, g = arrow
        inverse: Arrow = (
            _conjugate(_perm_inv(g), _perm_inv(h)), _perm_inv(g)
        )
        if _arrow_mul(arrow_identity, arrow) != arrow:
            raise AssertionError("arrow-group left identity failed")
        if _arrow_mul(arrow, arrow_identity) != arrow:
            raise AssertionError("arrow-group right identity failed")
        if _arrow_mul(inverse, arrow) != arrow_identity:
            raise AssertionError("arrow-group left inverse failed")
        if _arrow_mul(arrow, inverse) != arrow_identity:
            raise AssertionError("arrow-group right inverse failed")
        arrow_group_checks += 4
    for first, second, third in itertools.product(arrows, repeat=3):
        if _arrow_mul(_arrow_mul(first, second), third) != _arrow_mul(
                first, _arrow_mul(second, third)):
            raise AssertionError("arrow-group associativity failed")
        arrow_group_checks += 1
    hom_checks = 0
    for left, right in itertools.product(arrows, repeat=2):
        product = _arrow_mul(left, right)
        if _source(product) != _perm_mul(_source(left), _source(right)):
            raise AssertionError("source is not a homomorphism")
        if _target(product) != _perm_mul(_target(left), _target(right)):
            raise AssertionError("target is not a homomorphism")
        hom_checks += 2
    category_checks = 0
    for g, h, k, ell in itertools.product(group, repeat=4):
        a, b, c = (h, g), (k, _perm_mul(h, g)), (
            ell, _perm_mul(k, _perm_mul(h, g))
        )
        if _vertical(c, _vertical(b, a)) != _vertical(_vertical(c, b), a):
            raise AssertionError("category associativity failed")
        if _vertical((identity, _target(a)), a) != a:
            raise AssertionError("left identity failed")
        if _vertical(a, (identity, _source(a))) != a:
            raise AssertionError("right identity failed")
        inverse = (_perm_inv(h), _target(a))
        if _vertical(inverse, a) != (identity, g):
            raise AssertionError("vertical inverse failed")
        if _vertical(a, inverse) != (identity, _target(a)):
            raise AssertionError("vertical reverse inverse failed")
        category_checks += 5
    interchange_checks = 0
    for g, gp, h, hp, k, kp in itertools.product(group, repeat=6):
        a, b = (h, g), (k, _perm_mul(h, g))
        ap, bp = (hp, gp), (kp, _perm_mul(hp, gp))
        if _vertical(_arrow_mul(b, bp), _arrow_mul(a, ap)) != _arrow_mul(
                _vertical(b, a), _vertical(bp, ap)):
            raise AssertionError("interchange failed")
        interchange_checks += 1
    pair_groupoid = (
        len({(_source(arrow), _target(arrow)) for arrow in arrows}) == 36
        and all(sum(
            int(_source(arrow) == source and _target(arrow) == target)
            for arrow in arrows
        ) == 1 for source, target in itertools.product(group, repeat=2))
    )
    transposition_12: Permutation = (1, 0, 2)
    transposition_23: Permutation = (0, 2, 1)
    trivial_fails = transposition_23 != _conjugate(
        transposition_12, transposition_23
    )
    s3_profile, _ = _s3_law_profile()
    provisional = CrossedModuleControl(
        group="S3", group_order=6, arrow_group_order=36,
        boundary="identity:S3->S3", action="conjugation",
        crossed_module_axiom_checks=crossed_checks,
        arrow_group_axiom_checks=arrow_group_checks,
        source_target_homomorphism_checks=hom_checks,
        category_axiom_checks=category_checks,
        interchange_checks=interchange_checks,
        pair_groupoid_identification=pair_groupoid,
        trivial_action_peiffer_counterexample=(transposition_12, transposition_23),
        trivial_action_rejected=trivial_fails,
        s3_law_profile=s3_profile,
        all_verified=pair_groupoid and trivial_fails,
        digest="",
    )
    return _seal(provisional)  # type: ignore[return-value]


def _verify_crossed(value: object) -> bool:
    return _fails_closed(lambda: (
        _seal_valid(value, CrossedModuleControl)
        and _exact(value, build_crossed_module_control())
        and value.all_verified is True
        and value.s3_law_profile == ("E4512",)
        and value.interchange_checks == 46656
    ))


@dataclass(frozen=True, slots=True)
class PhantomAccounting:
    original_bases_degree_2_to_0: tuple[tuple[str, ...], ...]
    repaired_bases_degree_2_to_0: tuple[tuple[str, ...], ...]
    inserted_basis_vectors: tuple[str, ...]
    inserted_total: int
    middle_phantom_pair: int
    target_copy: int
    lift_copy: int


@dataclass(frozen=True, slots=True)
class SplitRepairCertificate:
    coefficient_ring: str
    realization_kind: str
    basis_accounting: PhantomAccounting
    direct_skip: F3LinearMap
    d2: F3LinearMap
    d1: F3LinearMap
    inclusion2: F3LinearMap
    inclusion0: F3LinearMap
    collapse2: F3LinearMap
    collapse0: F3LinearMap
    homotopy0: F3LinearMap
    homotopy1: F3LinearMap
    semantic_lift: F3LinearMap
    semantic_readout: F3LinearMap
    semantic_readout_role: str
    semantic_readout_is_not_differential: bool
    relative_d2: F3LinearMap
    relative_d1: F3LinearMap
    degree0_kernel_generator: F3LinearMap
    degree0_kernel_coordinate_readout: F3LinearMap
    degree0_kernel_collapses_to_zero: bool
    degree0_kernel_coordinate_normalized: bool
    chain_square_zero: bool
    inclusion_collapse_equations: tuple[bool, ...]
    homotopy_equations: tuple[bool, ...]
    semantic_triangle: bool
    chosen_relative_coordinates_equal_f3_pilot: bool
    relative_boundary_square_zero: bool
    relative_homology_dimensions: tuple[int, int, int]
    relative_complex_acyclic: bool
    coefficient_reduction_seam: str
    universal_obstruction: str
    direct_skip_nonzero: bool
    universal_obstruction_verified: bool
    one_phantom_first: F3LinearMap
    one_phantom_second: F3LinearMap
    one_phantom_square: Matrix
    one_phantom_rejected: bool
    repair_chain_degrees: tuple[int, int, int]
    repair_representation_arrow_rank: RankRef
    repair_rank_boundary: str
    geometric_rank: None
    phi_witness: None
    digest: str


def build_split_repair_certificate() -> SplitRepairCertificate:
    accounting = PhantomAccounting(
        original_bases_degree_2_to_0=(("x",), (), ("y",)),
        repaired_bases_degree_2_to_0=(
            ("X", "W"), ("p+", "p-"), ("Y", "Ybar"),
        ),
        inserted_basis_vectors=("W", "p+", "p-", "Ybar"),
        inserted_total=4,
        middle_phantom_pair=2,
        target_copy=1,
        lift_copy=1,
    )
    direct = _linear("J", 1, 1, ((1,),))
    d2 = _linear("tilde-d2", 2, 2, ((1, 1), (1, 1)))
    d1 = _linear("tilde-d1", 2, 2, ((1, 2), (2, 1)))
    i2 = _linear("i2", 1, 2, ((1,), (2,)))
    i0 = _linear("i0", 1, 2, ((1,), (0,)))
    q2 = _linear("q2", 2, 1, ((1, 0),))
    q0 = _linear("q0", 2, 1, ((1, 1),))
    h0 = _linear("h0", 2, 2, ((0, 0), (0, 2)))
    h1 = _linear("h1", 2, 2, ((0, 0), (2, 0)))
    ell = _linear("ell", 1, 2, ((1,), (0,)))
    rho = _linear("rho", 2, 1, ((1, 0),))
    relative_d2 = _linear("relative-d2", 1, 2, ((1,), (1,)))
    relative_d1 = _linear("relative-d1", 2, 1, ((2, 1),))
    degree0_kernel_generator = _linear(
        "degree0-kernel-generator", 1, 2, ((2,), (1,))
    )
    degree0_kernel_coordinate_readout = _linear(
        "degree0-kernel-coordinate-readout", 2, 1, ((0, 1),)
    )
    one_phantom_first = _linear("one-phantom-first", 1, 1, ((1,),))
    one_phantom_second = _linear("one-phantom-second", 1, 1, ((1,),))
    square = d1.after(d2, "square").matrix == _zero(2, 2)
    chain_map_equations = (
        d2.after(i2, "d2i2").matrix == _zero(2, 1),
        d1.after(_linear("zero", 0, 2, ((), ())), "d1i1").matrix == _zero(2, 0),
        q0.after(d1, "q0d1").matrix == _zero(1, 2),
        _linear("q1", 2, 0, ()).after(d2, "q1d2").matrix == _zero(0, 2),
        q2.after(i2, "q2i2").matrix == _identity(1),
        q0.after(i0, "q0i0").matrix == _identity(1),
    )
    iq0 = i0.after(q0, "i0q0").matrix
    iq2 = i2.after(q2, "i2q2").matrix
    homotopy = (
        _matsub(iq0, _identity(2)) == d1.after(h0, "d1h0").matrix,
        _matsub(_zero(2, 2), _identity(2)) == _matadd(
            d2.after(h1, "d2h1").matrix,
            h0.after(d1, "h0d1").matrix,
        ),
        _matsub(iq2, _identity(2)) == h1.after(d2, "h1d2").matrix,
    )
    semantic = rho.after(d2.after(ell, "d2ell"), "rho-d2-ell").matrix == direct.matrix
    chosen_relative_coordinates_equal_pilot = (
        relative_d2.matrix == build_chain_contraction_certificate().d2.matrix
        and relative_d1.matrix == build_chain_contraction_certificate().d1.matrix
    )
    relative_square = (
        relative_d1.after(relative_d2, "relative-square").matrix
        == _zero(1, 1)
    )
    relative_homology = (
        relative_d2.source_dim - _rank(relative_d2.matrix, relative_d2.source_dim),
        relative_d2.target_dim
        - _rank(relative_d2.matrix, relative_d2.source_dim)
        - _rank(relative_d1.matrix, relative_d1.source_dim),
        relative_d1.target_dim - _rank(relative_d1.matrix, relative_d1.source_dim),
    )
    direct_nonzero = direct.matrix != _zero(direct.target_dim, direct.source_dim)
    universal_obstruction_verified = (
        direct.verifies() and direct_nonzero and square
    )
    phantom_square = one_phantom_second.after(
        one_phantom_first, "one-phantom-square"
    ).matrix
    provisional = SplitRepairCertificate(
        coefficient_ring="F3",
        realization_kind=(
            "chosen relative/base-change coordinate realization; no quotient "
            "object and no packaged ChainHomotopyEquiv"
        ),
        basis_accounting=accounting,
        direct_skip=direct, d2=d2, d1=d1,
        inclusion2=i2, inclusion0=i0, collapse2=q2, collapse0=q0,
        homotopy0=h0, homotopy1=h1,
        semantic_lift=ell, semantic_readout=rho,
        semantic_readout_role="semantic readout only; not a differential",
        semantic_readout_is_not_differential=(
            rho.name == "rho"
            and rho.source_dim == d2.target_dim
            and rho.target_dim == direct.target_dim
            and rho.target_dim != d1.target_dim
            and rho.matrix != relative_d1.matrix
        ),
        relative_d2=relative_d2, relative_d1=relative_d1,
        degree0_kernel_generator=degree0_kernel_generator,
        degree0_kernel_coordinate_readout=degree0_kernel_coordinate_readout,
        degree0_kernel_collapses_to_zero=(
            q0.after(
                degree0_kernel_generator, "q0-degree0-kernel-generator"
            ).matrix == _zero(1, 1)
        ),
        degree0_kernel_coordinate_normalized=(
            degree0_kernel_coordinate_readout.after(
                degree0_kernel_generator, "read-degree0-kernel-generator"
            ).matrix == _identity(1)
        ),
        chain_square_zero=square,
        inclusion_collapse_equations=chain_map_equations,
        homotopy_equations=homotopy,
        semantic_triangle=semantic,
        chosen_relative_coordinates_equal_f3_pilot=(
            chosen_relative_coordinates_equal_pilot
        ),
        relative_boundary_square_zero=relative_square,
        relative_homology_dimensions=relative_homology,
        relative_complex_acyclic=(relative_square and relative_homology == (0, 0, 0)),
        coefficient_reduction_seam=(
            "All displayed repair matrices and the chosen-relative-coordinate "
            "comparison are over F3. "
            "The integral row (-1,1) agrees with (2,1) only after reduction mod 3; "
            "no literal integral identification is claimed."
        ),
        universal_obstruction=(
            "Consecutive differentials in every chain complex satisfy d1*d2=0, "
            "while the live direct-skip matrix J is nonzero; therefore J cannot "
            "literally be such a composite."
        ),
        direct_skip_nonzero=direct_nonzero,
        universal_obstruction_verified=universal_obstruction_verified,
        one_phantom_first=one_phantom_first,
        one_phantom_second=one_phantom_second,
        one_phantom_square=phantom_square,
        one_phantom_rejected=phantom_square != _zero(1, 1),
        repair_chain_degrees=(2, 1, 0),
        repair_representation_arrow_rank=RankRef(RankKind.REPRESENTATION, 1),
        repair_rank_boundary=(
            "The tuple (2,1,0) is a chain grading. The comparison with the "
            "direct skip is one representation-level arrow, not three "
            "representation ranks and not a geometric rank."
        ),
        geometric_rank=None,
        phi_witness=None,
        digest="",
    )
    return _seal(provisional)  # type: ignore[return-value]


def _verify_repair(value: object) -> bool:
    return _fails_closed(lambda: (
        _seal_valid(value, SplitRepairCertificate)
        and _exact(value, build_split_repair_certificate())
        and value.chain_square_zero is True
        and all(value.inclusion_collapse_equations)
        and all(value.homotopy_equations)
        and value.semantic_triangle is True
        and value.semantic_readout_is_not_differential is True
        and value.semantic_readout.target_dim != value.d1.target_dim
        and value.semantic_readout.matrix != value.relative_d1.matrix
        and value.chosen_relative_coordinates_equal_f3_pilot is True
        and value.degree0_kernel_generator.matrix == ((2,), (1,))
        and value.degree0_kernel_coordinate_readout.matrix == ((0, 1),)
        and value.degree0_kernel_collapses_to_zero is True
        and value.collapse0.after(
            value.degree0_kernel_generator,
            "q0-degree0-kernel-generator",
        ).matrix == _zero(1, 1)
        and value.degree0_kernel_coordinate_normalized is True
        and value.degree0_kernel_coordinate_readout.after(
            value.degree0_kernel_generator,
            "read-degree0-kernel-generator",
        ).matrix == _identity(1)
        and value.relative_boundary_square_zero is True
        and value.relative_homology_dimensions == (0, 0, 0)
        and value.relative_complex_acyclic is True
        and value.direct_skip_nonzero is True
        and value.universal_obstruction_verified is True
        and value.universal_obstruction_verified
        == (
            value.direct_skip.verifies()
            and value.direct_skip_nonzero
            and value.chain_square_zero
        )
        and value.basis_accounting == PhantomAccounting(
            original_bases_degree_2_to_0=(("x",), (), ("y",)),
            repaired_bases_degree_2_to_0=(
                ("X", "W"), ("p+", "p-"), ("Y", "Ybar"),
            ),
            inserted_basis_vectors=("W", "p+", "p-", "Ybar"),
            inserted_total=4, middle_phantom_pair=2,
            target_copy=1, lift_copy=1,
        )
        and value.one_phantom_square
        == value.one_phantom_second.after(
            value.one_phantom_first, "one-phantom-square"
        ).matrix
        and value.one_phantom_rejected is True
        and value.repair_chain_degrees == (2, 1, 0)
        and value.repair_representation_arrow_rank
        == RankRef(RankKind.REPRESENTATION, 1)
        and value.repair_representation_arrow_rank.verifies()
        and value.geometric_rank is None and value.phi_witness is None
    ))


@dataclass(frozen=True, slots=True)
class EmlRayChartCertificate:
    work127_report_digest: str
    target_operation: str
    source_identity: str
    identity_image: str
    additive_identity: str
    group_homomorphism_rejected: bool
    positive_chart: str
    positive_group_laws: tuple[str, ...]
    positive_samples_checked: tuple[str, ...]
    negative_chart: str
    reciprocal_conjugacy: str
    signed_log_bijection: str
    work127_branch_samples: tuple[tuple[str, str], ...]
    ordinary_addition_control: str
    zero_control: str
    geometry_kind: str
    geometric_rank: None
    phi_witness: None
    representation_rank: RankRef
    all_verified: bool
    digest: str


def build_eml_ray_chart_certificate() -> EmlRayChartCertificate:
    report = eml.build_safe_eml_compiler_report()
    if not eml.verify_safe_eml_compiler_report(report):
        raise AssertionError("Work127 report no longer verifies")
    if report.digest != WORK127_REPORT_DIGEST:
        raise AssertionError("Work127 report digest drift")
    variable = eml.eml_variable("x")
    positive = eml.evaluate_eml(eml.reciprocal_positive(variable), {"x": 2})
    negative = eml.evaluate_eml(eml.reciprocal_negative(variable), {"x": -2})
    branch_ok = (
        positive.status is eml.RealEvaluationStatus.DEFINED
        and negative.status is eml.RealEvaluationStatus.DEFINED
        and positive.value is not None and negative.value is not None
        and math.isclose(positive.value, 0.5, rel_tol=0.0, abs_tol=1.0e-10)
        and math.isclose(negative.value, -0.5, rel_tol=0.0, abs_tol=1.0e-10)
    )
    chart_ok = all(
        math.isclose(math.exp(math.log(value)), value,
                     rel_tol=1.0e-12, abs_tol=1.0e-12)
        and math.isclose(math.log(1.0 / value), -math.log(value),
                         rel_tol=1.0e-12, abs_tol=1.0e-12)
        for value in (0.25, 0.5, 1.0, 2.0, 4.0)
    )
    provisional = EmlRayChartCertificate(
        work127_report_digest=report.digest,
        target_operation="E(a,b)=exp(a)-log(b)",
        source_identity="(0,1) in (R,+) x (R_{>0},*)",
        identity_image="E(0,1)=1",
        additive_identity="0",
        group_homomorphism_rejected=(math.exp(0.0) - math.log(1.0) != 0.0),
        positive_chart="chi_+(t)=exp(t): (R,+) -> (R_{>0},*)",
        positive_group_laws=(
            "log(u*v)=log(u)+log(v)",
            "log(1/u)=-log(u)",
            "exp(s+t)=exp(s)*exp(t)",
        ),
        positive_samples_checked=("1/4", "1/2", "1", "2", "4"),
        negative_chart="chi_-(t)=-exp(t): R -> R_{<0}",
        reciprocal_conjugacy="chi_+^{-1}(1/chi_+(t))=-t; likewise on negative ray",
        signed_log_bijection="{+,-} x R <-> R^x via (sign,t) |-> sign*exp(t)",
        work127_branch_samples=(("R(2)", "1/2"), ("N(R(N(-2)))", "-1/2")),
        ordinary_addition_control="exp(0)+exp(0)=2 != 1=exp(0+0)",
        zero_control="0 is absent from both logarithmic ray charts",
        geometry_kind="analytic-ray-homeomorphism-only",
        geometric_rank=None,
        phi_witness=None,
        representation_rank=RankRef(RankKind.REPRESENTATION, 1),
        all_verified=branch_ok and chart_ok,
        digest="",
    )
    return _seal(provisional)  # type: ignore[return-value]


def _verify_eml(value: object) -> bool:
    return _fails_closed(lambda: (
        _seal_valid(value, EmlRayChartCertificate)
        and _exact(value, build_eml_ray_chart_certificate())
        and value.group_homomorphism_rejected is True
        and value.all_verified is True
        and value.geometric_rank is None and value.phi_witness is None
        and value.representation_rank == RankRef(RankKind.REPRESENTATION, 1)
        and value.representation_rank.verifies()
    ))


@dataclass(frozen=True, slots=True)
class PredecessorState:
    predecessor_work: str
    predecessor_commit: str
    work_note_sha256: str
    python_sha256: str
    lean_sha256: str
    report_digest: str
    predecessor_report_verified: bool
    release_ready: bool
    digest: str


def _build_predecessor_state() -> PredecessorState:
    work128_report = ab.build_alternative_binary_basis_report()
    predecessor_verified = (
        ab.verify_alternative_binary_basis_report(work128_report)
        and work128_report.digest == WORK128_REPORT_DIGEST
    )
    sealed = PredecessorState(
        predecessor_work="Work128",
        predecessor_commit=WORK128_COMMIT,
        work_note_sha256=(
            "36bb177b8398a68bb1e8acdd0712c0eff06e7ec0f33c49c8cc916155cc8ef577"
        ),
        python_sha256=(
            "397ce2e404604ee97c19033732959c025eb2707acd522e8335f1d7521439032a"
        ),
        lean_sha256=(
            "723a22d97f036a73219303f996fddcec4854469c04974ab7982924230b6186bf"
        ),
        report_digest=WORK128_REPORT_DIGEST,
        predecessor_report_verified=predecessor_verified,
        release_ready=predecessor_verified,
        digest="",
    )
    return _seal(sealed)  # type: ignore[return-value]


@dataclass(frozen=True, slots=True)
class Work129GroupRankFactorizationReport:
    identifier: str
    immutable_campaign_root: str
    source_pins: tuple[tuple[str, str], ...]
    predecessor: PredecessorState
    chain: ChainContractionCertificate
    dold_kan: DoldKanCertificate
    involution: InvolutionCertificate
    law_profiles: LawProfileCertificate
    crossed_module: CrossedModuleControl
    split_repair: SplitRepairCertificate
    eml_charts: EmlRayChartCertificate
    child_digests: tuple[str, ...]
    coefficient_policy: str
    separated_rank_kinds: tuple[RankKind, ...]
    geometric_rank: None
    phi_witness: None
    release_status: str
    release_ready: bool
    nonclaims: tuple[str, ...]
    digest: str


def build_group_rank_factorization_report() -> Work129GroupRankFactorizationReport:
    predecessor = _build_predecessor_state()
    chain = build_chain_contraction_certificate()
    dold_kan = build_dold_kan_certificate()
    involution = build_involution_certificate()
    laws = build_law_profile_certificate()
    crossed = build_crossed_module_control()
    repair = build_split_repair_certificate()
    charts = build_eml_ray_chart_certificate()
    children = (
        predecessor.digest, chain.digest, dold_kan.digest, involution.digest,
        laws.digest, crossed.digest, repair.digest, charts.digest,
    )
    released = Work129GroupRankFactorizationReport(
        identifier=WORK129_IDENTIFIER,
        immutable_campaign_root=IMMUTABLE_CAMPAIGN_ROOT,
        source_pins=FROZEN_SOURCE_PINS,
        predecessor=predecessor,
        chain=chain,
        dold_kan=dold_kan,
        involution=involution,
        law_profiles=laws,
        crossed_module=crossed,
        split_repair=repair,
        eml_charts=charts,
        child_digests=children,
        coefficient_policy=(
            "The finite chain, Dold-Kan coordinates, and split repair are over F3. "
            "Any integral display is compared only through explicit reduction mod 3."
        ),
        separated_rank_kinds=(
            RankKind.CHAIN_LINEARIZATION, RankKind.REPRESENTATION,
        ),
        geometric_rank=None,
        phi_witness=None,
        release_status="released",
        release_ready=True,
        nonclaims=(
            "No global theory follows from the bounded probes.",
            "Dold-Kan equivalence is not an identification of geometric and representation rank.",
            "The split semantic triangle is not a literal factorization by consecutive differentials.",
            "The repair is chosen relative/base-change coordinate data, not a "
            "constructed quotient "
            "or packaged ChainHomotopyEquiv.",
            "The S3 control does not promote the abelian F3 ETP profile.",
            "Pointed multiplication/right-division formulas do not identify their "
            "constant-free one-operation ETP signatures.",
            "Analytic logarithmic ray charts are not arithmetic carrier geometry.",
            "No geometric cell, geometric rank, Phi witness, minimality, or uniqueness is claimed.",
        ),
        digest="",
    )
    return _seal(released)  # type: ignore[return-value]


def verify_group_rank_factorization_report(report: object) -> bool:
    """Verify the exact release artifact and all live predecessor/source pins."""

    def check() -> bool:
        if not _seal_valid(report, Work129GroupRankFactorizationReport):
            return False
        assert type(report) is Work129GroupRankFactorizationReport
        expected = build_group_rank_factorization_report()
        return (
            _pins_verify()
            and _is_git_commit(WORK128_COMMIT)
            and _exact(report, expected)
            and _seal_valid(report.predecessor, PredecessorState)
            and report.predecessor.predecessor_commit == WORK128_COMMIT
            and report.predecessor.report_digest == WORK128_REPORT_DIGEST
            and report.predecessor.predecessor_report_verified is True
            and report.predecessor.release_ready is True
            and _verify_chain(report.chain)
            and _verify_dold_kan(report.dold_kan)
            and _seal_valid(report.involution, InvolutionCertificate)
            and _exact(report.involution, build_involution_certificate())
            and report.involution.all_verified is True
            and _verify_laws(report.law_profiles)
            and _verify_crossed(report.crossed_module)
            and _verify_repair(report.split_repair)
            and _verify_eml(report.eml_charts)
            and report.child_digests == (
                report.predecessor.digest, report.chain.digest,
                report.dold_kan.digest, report.involution.digest,
                report.law_profiles.digest, report.crossed_module.digest,
                report.split_repair.digest, report.eml_charts.digest,
            )
            and type(EXPECTED_CHILD_DIGESTS) is tuple
            and len(EXPECTED_CHILD_DIGESTS) == 8
            and all(_is_sha256(digest) and digest != "0" * 64
                    for digest in EXPECTED_CHILD_DIGESTS)
            and report.child_digests == EXPECTED_CHILD_DIGESTS
            and _is_sha256(EXPECTED_REPORT_DIGEST)
            and EXPECTED_REPORT_DIGEST != "0" * 64
            and report.digest == EXPECTED_REPORT_DIGEST
            and report.separated_rank_kinds == (
                RankKind.CHAIN_LINEARIZATION, RankKind.REPRESENTATION,
            )
            and report.geometric_rank is None and report.phi_witness is None
            and report.release_status == "released"
            and report.release_ready is True
        )

    return _fails_closed(check)


def self_check() -> bool:
    """Replay every bounded child and the exact aggregate fail-closed seam."""

    def check() -> bool:
        report = build_group_rank_factorization_report()
        if not verify_group_rank_factorization_report(report):
            return False
        # Mutation controls: release demotion and geometric promotion fail.
        if verify_group_rank_factorization_report(replace(report, release_ready=False)):
            return False
        if verify_group_rank_factorization_report(replace(
                report, release_status="provisional", digest="")):
            return False
        bad_repair = replace(
            report.split_repair,
            chosen_relative_coordinates_equal_f3_pilot=False,
            digest=report.split_repair.digest,
        )
        if _verify_repair(bad_repair):
            return False
        return True

    return _fails_closed(check)


if __name__ == "__main__":
    raise SystemExit(0 if self_check() else 1)
