"""Bounded represented-matroid, reciprocal-plane, and Hodge screen.

This is the reusable implementation for Detour 1, Work 77.  It is capped at
loopless rank-two rational representations on at most five labelled elements.
Five fixtures are recomputed exactly:

* the historical non-unimodular represented ``U_(2,4)``;
* a second rational realization of the same abstract matroid;
* a rank-two matroid with one parallel pair;
* two rational realizations of ``U_(2,5)``.

For every fixture the module enumerates primitive coefficient-sensitive
circuits, saturates their Orlik--Terao ideal by the full coordinate product,
independently eliminates the inverse row-space graph, computes the ordered
NBC complex and Hilbert series, and asks Singular for the complete minimal
graded Betti table and syzygies among the displayed circuit generators.

Two external theorem boundaries are kept explicit.  Proudfoot--Speyer is an
imported general theorem about reciprocal planes/NBC degenerations; the exact
five-row panel below is a recomputation, not a proof of that theorem.
Adiprasito--Huh--Katz supplies general Poincare-duality and Hodge-theoretic
theorems.  The rank-two Chow controls below are merely finite instances of
those statements.

The final incidence-rigidity attempt has a deliberately negative typed exit.
Its source is the kernel/cokernel of a circuit-coefficient matrix on a matroid
ground set.  Work 69's target is the one polynomial Koszul syzygy of the
labelled-hexagon defect ideal.  No ground-set-to-flip-cycle chain map is part
of either construction, and the displayed ranks do not match the suggested
identification.  The module records that endpoint obstruction; it does not
prove that no map can ever be added with extra choices.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from enum import Enum
from fractions import Fraction
from functools import lru_cache, reduce
import hashlib
from itertools import combinations
import json
from math import gcd, lcm
from typing import Iterable

import sympy as sp
from sage.all import PolynomialRing, QQ, ZZ, matrix, prod, vector
from sage.interfaces.singular import singular


__all__ = [
    "ImportedSource",
    "RankTwoMatroidType",
    "RepresentationSpec",
    "CircuitRecord",
    "RigidityCertificate",
    "GradedBasisRecord",
    "GradedFreeModuleRecord",
    "ResolutionDifferential",
    "MinimalResolutionCertificate",
    "RepresentationCertificate",
    "RepresentationClassification",
    "ChowRingControl",
    "SaturationAdversary",
    "KoszulGapAttempt",
    "MatroidHodgePanel",
    "imported_sources",
    "representation_specs",
    "build_representation_certificate",
    "build_matroid_hodge_panel",
]


# ---------------------------------------------------------------------------
# Imported theorem boundary
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class ImportedSource:
    identifier: str
    authors: tuple[str, ...]
    title: str
    url: str
    version: str
    locator: str
    imported_statement: str
    use_here: str
    nonclaim: str

    def __post_init__(self) -> None:
        fields = (
            self.identifier, self.title, self.url, self.version, self.locator,
            self.imported_statement, self.use_here, self.nonclaim,
        )
        if any(type(value) is not str or not value for value in fields):
            raise TypeError("source fields must be nonempty text")
        if type(self.authors) is not tuple or not self.authors \
                or any(type(value) is not str or not value
                       for value in self.authors):
            raise TypeError("source authors must be a nonempty tuple")


@lru_cache(maxsize=1)
def imported_sources() -> tuple[ImportedSource, ...]:
    return (
        ImportedSource(
            "proudfoot-speyer-broken-circuit-v2",
            ("Nicholas Proudfoot", "David Speyer"),
            "A broken circuit ring",
            "https://arxiv.org/abs/math/0410069v2",
            "arXiv:math/0410069v2",
            "Theorem 4 and Proposition 7",
            ("the circuit polynomials form the stated universal Groebner "
             "basis with broken-circuit degeneration, and the reciprocal-"
             "plane ring has the stated free l.s.o.p./Hilbert behavior"),
            ("source boundary for the general reciprocal-plane/NBC claims; "
             "the five exact ideals are independently recomputed"),
            ("the bounded panel is not a new proof for arbitrary matroids, "
             "and literal circuit coefficients are not matroid invariants"),
        ),
        ImportedSource(
            "ahk-hodge-combinatorial-geometries-v2",
            ("Karim Adiprasito", "June Huh", "Eric Katz"),
            "Hodge theory for combinatorial geometries",
            "https://arxiv.org/abs/1511.02888v2",
            "arXiv:1511.02888v2",
            "Theorems 6.19 and 8.8",
            ("Poincare duality and the Hard Lefschetz/Hodge--Riemann "
             "statements for the matroid Chow ring under the paper's hypotheses"),
            ("source boundary for interpreting the explicitly reduced "
             "rank-two Chow rings as finite instances"),
            ("the matrices checked here do not prove the AHK theorems or a "
             "new log-concavity theorem"),
        ),
    )


# ---------------------------------------------------------------------------
# Exact represented fixtures and circuit enumeration
# ---------------------------------------------------------------------------


def _fraction(value: object, label: str) -> Fraction:
    if isinstance(value, bool) or isinstance(value, (float, complex)):
        raise TypeError(f"{label} must be an exact rational")
    if isinstance(value, Fraction):
        return value
    if type(value) is int:
        return Fraction(value)
    if isinstance(value, sp.Rational):
        return Fraction(int(value.p), int(value.q))
    raise TypeError(f"{label} must be an exact rational")


class RankTwoMatroidType(Enum):
    """The three labelled abstract matroids admitted by the Work-77 panel."""

    UNIFORM_2_4 = "U(2,4)"
    PARALLEL_01_2_4 = "rank-2 with parallel class {0,1}"
    UNIFORM_2_5 = "U(2,5)"


_TYPE_PARALLEL_CLASSES = {
    RankTwoMatroidType.UNIFORM_2_4: ((0,), (1,), (2,), (3,)),
    RankTwoMatroidType.PARALLEL_01_2_4: ((0, 1), (2,), (3,)),
    RankTwoMatroidType.UNIFORM_2_5: ((0,), (1,), (2,), (3,), (4,)),
}


def _type_rank_signature(kind: RankTwoMatroidType) \
        -> tuple[tuple[tuple[int, ...], int], ...]:
    classes = _TYPE_PARALLEL_CLASSES[kind]
    n = sum(len(item) for item in classes)
    class_of = {
        element: class_index
        for class_index, parallel_class in enumerate(classes)
        for element in parallel_class
    }
    return tuple(
        (
            subset,
            min(2, len({class_of[element] for element in subset})),
        )
        for size in range(n + 1)
        for subset in combinations(range(n), size)
    )


def _matrix_rank_signature(represented) \
        -> tuple[tuple[tuple[int, ...], int], ...]:
    return tuple(
        (
            subset,
            int(represented.matrix_from_columns(subset).rank()) if subset else 0,
        )
        for size in range(represented.ncols() + 1)
        for subset in combinations(range(represented.ncols()), size)
    )


def _matrix_parallel_classes(represented) -> tuple[tuple[int, ...], ...]:
    unseen = set(range(represented.ncols()))
    classes = []
    while unseen:
        first = min(unseen)
        current = tuple(
            index for index in sorted(unseen)
            if represented.matrix_from_columns((first, index)).rank() == 1
        )
        classes.append(current)
        unseen.difference_update(current)
    return tuple(classes)


@dataclass(frozen=True)
class RepresentationSpec:
    name: str
    matrix_rows: tuple[tuple[Fraction, ...], ...]
    expected_type: RankTwoMatroidType

    def __post_init__(self) -> None:
        if type(self.name) is not str or not self.name:
            raise TypeError("a representation needs a nonempty name")
        if not isinstance(self.expected_type, RankTwoMatroidType):
            raise TypeError("expected_type must be a RankTwoMatroidType")
        if type(self.matrix_rows) is not tuple or not self.matrix_rows:
            raise TypeError("matrix rows must be a nonempty tuple")
        width = len(self.matrix_rows[0])
        if width < 2 or width > 5:
            raise ValueError("Work 77 is capped at two through five elements")
        normalized = []
        for row in self.matrix_rows:
            if type(row) is not tuple or len(row) != width:
                raise ValueError("representation rows must have equal width")
            normalized.append(tuple(_fraction(value, "matrix entry")
                                    for value in row))
        if len(normalized) > 2:
            raise ValueError("Work 77 is capped at rank at most two")
        sage_matrix = matrix(QQ, [[QQ(value.numerator) / value.denominator
                                  for value in row] for row in normalized])
        if sage_matrix.rank() != 2:
            raise ValueError("the Work-77 panel requires exact rank two")
        if any(sage_matrix.column(index).is_zero()
               for index in range(sage_matrix.ncols())):
            raise ValueError("the bounded Chow panel is loopless")
        actual_signature = _matrix_rank_signature(sage_matrix)
        expected_signature = _type_rank_signature(self.expected_type)
        actual_parallel = _matrix_parallel_classes(sage_matrix)
        expected_parallel = _TYPE_PARALLEL_CLASSES[self.expected_type]
        if actual_signature != expected_signature \
                or actual_parallel != expected_parallel:
            raise ValueError(
                "declared abstract type does not match the exact rank "
                "signature and parallel classes"
            )
        object.__setattr__(self, "matrix_rows", tuple(normalized))

    @property
    def n(self) -> int:
        return len(self.matrix_rows[0])

    def sage_matrix(self):
        result = matrix(QQ, [
            [QQ(value.numerator) / value.denominator for value in row]
            for row in self.matrix_rows
        ])
        result.set_immutable()
        return result


@lru_cache(maxsize=1)
def representation_specs() -> tuple[RepresentationSpec, ...]:
    return (
        RepresentationSpec(
            "historical-u24",
            ((Fraction(1), Fraction(0), Fraction(1), Fraction(1)),
             (Fraction(0), Fraction(1), Fraction(2), Fraction(3))),
            RankTwoMatroidType.UNIFORM_2_4,
        ),
        RepresentationSpec(
            "rational-u24",
            ((Fraction(1), Fraction(0), Fraction(1), Fraction(1)),
             (Fraction(0), Fraction(1), Fraction(1), Fraction(3, 2))),
            RankTwoMatroidType.UNIFORM_2_4,
        ),
        RepresentationSpec(
            "parallel-pair-rank2",
            ((Fraction(1), Fraction(2), Fraction(0), Fraction(1)),
             (Fraction(0), Fraction(0), Fraction(1), Fraction(1))),
            RankTwoMatroidType.PARALLEL_01_2_4,
        ),
        RepresentationSpec(
            "generic-u25-a",
            ((Fraction(1), Fraction(0), Fraction(1), Fraction(1), Fraction(1)),
             (Fraction(0), Fraction(1), Fraction(1), Fraction(2), Fraction(3))),
            RankTwoMatroidType.UNIFORM_2_5,
        ),
        RepresentationSpec(
            "generic-u25-b",
            ((Fraction(1), Fraction(0), Fraction(1), Fraction(2), Fraction(3)),
             (Fraction(0), Fraction(1), Fraction(2), Fraction(3), Fraction(5))),
            RankTwoMatroidType.UNIFORM_2_5,
        ),
    )


def _primitive_integer(values: Iterable[object]) -> tuple[int, ...]:
    rationals = [QQ(value) for value in values]
    denominator = reduce(lcm, (int(value.denominator())
                               for value in rationals), 1)
    integers = [int(value.numerator())
                * (denominator // int(value.denominator()))
                for value in rationals]
    divisor = reduce(gcd, (abs(value) for value in integers if value), 0) or 1
    integers = [value // divisor for value in integers]
    first = next(value for value in integers if value)
    if first < 0:
        integers = [-value for value in integers]
    return tuple(integers)


@dataclass(frozen=True)
class CircuitRecord:
    support: tuple[int, ...]
    coefficients: tuple[int, ...]
    polynomial: str

    def __post_init__(self) -> None:
        if type(self.support) is not tuple or len(self.support) < 2 \
                or any(type(value) is not int or value < 0 for value in self.support):
            raise TypeError("a circuit support is an ordered integer tuple")
        if tuple(sorted(set(self.support))) != self.support:
            raise ValueError("a circuit support must be strictly increasing")
        if type(self.coefficients) is not tuple \
                or any(type(value) is not int for value in self.coefficients):
            raise TypeError("circuit coefficients must be literal integers")
        if tuple(index for index, value in enumerate(self.coefficients) if value) \
                != self.support:
            raise ValueError("circuit support and coefficients disagree")
        if reduce(gcd, (abs(value) for value in self.coefficients if value), 0) != 1:
            raise ValueError("circuit coefficients must be primitive")
        if self.coefficients[self.support[0]] <= 0:
            raise ValueError("the first circuit coefficient fixes positive orientation")
        if type(self.polynomial) is not str or not self.polynomial:
            raise TypeError("a circuit polynomial must be stored exactly")


def _enumerate_circuits(spec: RepresentationSpec, ring) -> tuple[CircuitRecord, ...]:
    represented = spec.sage_matrix()
    variables = ring.gens()
    records = []
    for size in range(1, spec.n + 1):
        for support in combinations(range(spec.n), size):
            submatrix = represented.matrix_from_columns(support)
            if submatrix.rank() == size:
                continue
            if any(represented.matrix_from_columns(
                    tuple(value for value in support if value != omitted)
                    ).rank() < size - 1 for omitted in support):
                continue
            basis = submatrix.right_kernel().basis()
            if len(basis) != 1:
                raise ArithmeticError("a minimal dependence has wrong nullity")
            primitive = _primitive_integer(basis[0])
            coefficients = [0] * spec.n
            for index, coefficient in zip(support, primitive):
                coefficients[index] = coefficient
            polynomial = ring.zero()
            for index in support:
                polynomial += coefficients[index] * prod(
                    variables[other] for other in support if other != index
                )
            records.append(CircuitRecord(
                support, tuple(coefficients), str(polynomial)
            ))
    return tuple(records)


def _rank_signature(spec: RepresentationSpec) \
        -> tuple[tuple[tuple[int, ...], int], ...]:
    return _matrix_rank_signature(spec.sage_matrix())


def _matroid_digest(signature: tuple[tuple[tuple[int, ...], int], ...]) -> str:
    payload = json.dumps(
        [[list(subset), rank] for subset, rank in signature],
        separators=(",", ":"),
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def _parallel_classes(spec: RepresentationSpec) -> tuple[tuple[int, ...], ...]:
    return _matrix_parallel_classes(spec.sage_matrix())


def _broken_circuits(circuits: tuple[CircuitRecord, ...]) \
        -> tuple[tuple[int, ...], ...]:
    raw = {tuple(record.support[1:]) for record in circuits}
    minimal = tuple(sorted(
        (item for item in raw if not any(set(other) < set(item) for other in raw)),
        key=lambda item: (len(item), item),
    ))
    return minimal


def _nbc_faces(n: int, broken: tuple[tuple[int, ...], ...]) \
        -> tuple[tuple[int, ...], ...]:
    forbidden = tuple(map(set, broken))
    return tuple(
        face for size in range(n + 1) for face in combinations(range(n), size)
        if not any(item <= set(face) for item in forbidden)
    )


def _nbc_hilbert(n: int, broken: tuple[tuple[int, ...], ...]) \
        -> tuple[tuple[int, ...], sp.Expr]:
    faces = _nbc_faces(n, broken)
    maximal = max(map(len, faces), default=0)
    f_vector = tuple(sum(len(face) == size for face in faces)
                     for size in range(maximal + 1))
    t = sp.Symbol("t")
    series = sp.factor(sum((t / (1 - t)) ** len(face) for face in faces))
    return f_vector, series


def _reverse_lex_initial_exponents(circuits: tuple[CircuitRecord, ...], n: int) \
        -> tuple[tuple[int, ...], ...]:
    variables = sp.symbols(f"x0:{n}")
    ordered = tuple(reversed(variables))
    basis = sp.groebner(
        tuple(sp.sympify(record.polynomial.replace("^", "**"))
              for record in circuits),
        *ordered, order="lex", domain=sp.QQ,
    )
    raw = []
    for polynomial in basis.polys:
        exponents = polynomial.LM(order=basis.order).exponents
        lookup = dict(zip(ordered, exponents))
        raw.append(tuple(int(lookup[variable]) for variable in variables))
    minimal = tuple(sorted(set(
        item for item in raw
        if not any(other != item and all(a <= b for a, b in zip(other, item))
                   for other in raw)
    )))
    return minimal


def _characteristic_polynomial(spec: RepresentationSpec) -> sp.Expr:
    q = sp.Symbol("q")
    return sp.expand(sum(
        (-1) ** len(subset) * q ** (2 - rank)
        for subset, rank in _rank_signature(spec)
    ))


# ---------------------------------------------------------------------------
# Exact ideal, resolution, and rigidity certificates
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class RigidityCertificate:
    matrix_rows: tuple[tuple[int, ...], ...]
    rank: int
    kernel_rank: int
    cokernel_free_rank: int
    smith_nonzero: tuple[int, ...]
    torsion: tuple[int, ...]
    kernel_basis: tuple[tuple[int, ...], ...]
    kernel_equals_represented_rowspace: bool

    def verifies_for(self, spec: RepresentationSpec,
                     circuits: tuple[CircuitRecord, ...]) -> bool:
        try:
            expected_rows = tuple(record.coefficients for record in circuits)
            displayed = matrix(ZZ, self.matrix_rows)
            diagonal, _, _ = displayed.smith_form()
            values = tuple(abs(int(diagonal[index, index]))
                           for index in range(min(diagonal.dimensions()))
                           if diagonal[index, index])
            kernel = displayed.right_kernel_matrix()
            kernel_rows = tuple(tuple(map(int, row)) for row in kernel.rows())
            represented = spec.sage_matrix()
            rowspace_match = (
                displayed.change_ring(QQ) * represented.transpose()
                == matrix(QQ, displayed.nrows(), represented.nrows(), 0)
                and kernel.rank() == represented.rank() == 2
                and matrix(QQ, list(kernel.rows()) + list(represented.rows())).rank() == 2
            )
            return (
                self.matrix_rows == expected_rows
                and self.rank == displayed.rank() == spec.n - 2
                and self.kernel_rank == spec.n - self.rank == 2
                and self.cokernel_free_rank == len(circuits) - self.rank
                and self.smith_nonzero == values
                and self.torsion == tuple(value for value in values if value > 1)
                and self.kernel_basis == kernel_rows
                and self.kernel_equals_represented_rowspace == rowspace_match
                and rowspace_match and not self.torsion
            )
        except Exception:
            return False


def _rigidity(spec: RepresentationSpec,
              circuits: tuple[CircuitRecord, ...]) -> RigidityCertificate:
    rows = tuple(record.coefficients for record in circuits)
    displayed = matrix(ZZ, rows)
    diagonal, _, _ = displayed.smith_form()
    values = tuple(abs(int(diagonal[index, index]))
                   for index in range(min(diagonal.dimensions()))
                   if diagonal[index, index])
    kernel = displayed.right_kernel_matrix()
    result = RigidityCertificate(
        rows,
        int(displayed.rank()),
        spec.n - int(displayed.rank()),
        len(rows) - int(displayed.rank()),
        values,
        tuple(value for value in values if value > 1),
        tuple(tuple(map(int, row)) for row in kernel.rows()),
        True,
    )
    if not result.verifies_for(spec, circuits):
        raise AssertionError("the normalized circuit rigidity matrix failed")
    return result


@dataclass(frozen=True)
class GradedBasisRecord:
    """One named basis vector of ``S(-shift)`` in a free resolution."""

    label: str
    shift: int

    def __post_init__(self) -> None:
        if type(self.label) is not str or not self.label:
            raise TypeError("a graded basis vector needs a nonempty label")
        if type(self.shift) is not int or self.shift < 0:
            raise TypeError("a graded basis shift must be a nonnegative integer")


@dataclass(frozen=True)
class GradedFreeModuleRecord:
    """A fully labelled free module ``F_i`` in homological degree ``i``."""

    homological_degree: int
    basis: tuple[GradedBasisRecord, ...]

    def __post_init__(self) -> None:
        if type(self.homological_degree) is not int \
                or self.homological_degree < 0:
            raise TypeError("a homological degree must be a nonnegative integer")
        if type(self.basis) is not tuple:
            raise TypeError("a graded free-module basis must be a tuple")
        if any(not isinstance(item, GradedBasisRecord) for item in self.basis):
            raise TypeError("free-module basis entries must be GradedBasisRecord")
        if len({item.label for item in self.basis}) != len(self.basis):
            raise ValueError("free-module basis labels must be distinct")


@dataclass(frozen=True)
class ResolutionDifferential:
    """A serialized map ``d_i:F_i -> F_(i-1)``.

    Rows are indexed by the named target basis and columns by the named source
    basis.  All entries are literal polynomials in the declared resolution
    ring, so the map can be reconstructed without asking Singular for it.
    """

    homological_degree: int
    source_basis: tuple[str, ...]
    target_basis: tuple[str, ...]
    source_shifts: tuple[int, ...]
    target_shifts: tuple[int, ...]
    shape: tuple[int, int]
    matrix_rows: tuple[tuple[str, ...], ...]
    entry_ideal_groebner_basis: tuple[str, ...]
    generic_rank: int

    def __post_init__(self) -> None:
        if type(self.homological_degree) is not int \
                or self.homological_degree < 1:
            raise TypeError("a differential degree must be a positive integer")
        for name, value in (
            ("source basis", self.source_basis),
            ("target basis", self.target_basis),
        ):
            if type(value) is not tuple or any(
                    type(item) is not str or not item for item in value):
                raise TypeError(f"the {name} must be a tuple of labels")
        for name, value in (
            ("source shifts", self.source_shifts),
            ("target shifts", self.target_shifts),
        ):
            if type(value) is not tuple or any(
                    type(item) is not int or item < 0 for item in value):
                raise TypeError(f"the {name} must be nonnegative integers")
        if self.shape != (len(self.target_basis), len(self.source_basis)):
            raise ValueError("a differential shape must be target-rank by source-rank")
        if len(self.source_shifts) != len(self.source_basis) \
                or len(self.target_shifts) != len(self.target_basis):
            raise ValueError("differential shifts and basis labels disagree")
        if type(self.matrix_rows) is not tuple \
                or len(self.matrix_rows) != self.shape[0] \
                or any(type(row) is not tuple or len(row) != self.shape[1]
                       for row in self.matrix_rows) \
                or any(type(entry) is not str or not entry
                       for row in self.matrix_rows for entry in row):
            raise ValueError("serialized differential rows have the wrong shape")
        if type(self.entry_ideal_groebner_basis) is not tuple or any(
                type(item) is not str or not item
                for item in self.entry_ideal_groebner_basis):
            raise TypeError("an entry ideal needs a literal Groebner basis")
        if type(self.generic_rank) is not int or self.generic_rank < 0:
            raise TypeError("a differential generic rank must be nonnegative")

    def sage_matrix(self, ring):
        return matrix(
            ring,
            self.shape[0],
            self.shape[1],
            [ring(entry) for row in self.matrix_rows for entry in row],
        )


def _same_column_module(left, right) -> bool:
    """Test equality of two polynomial column modules by mutual containment."""

    if left.nrows() != right.nrows():
        return False
    ring = left.base_ring()
    left_rows = left.transpose()
    right_rows = right.transpose()
    left_module = left_rows.row_module()
    right_module = right_rows.row_module()
    return (
        all(vector(ring, row) in right_module for row in left_rows.rows())
        and all(vector(ring, row) in left_module for row in right_rows.rows())
    )


def _singular_right_syzygies(value):
    """Return Singular's exact polynomial kernel generators as columns."""

    ring = value.base_ring()
    ring._singular_()
    raw = singular(value).syz().sage()
    return matrix(ring, raw.nrows(), raw.ncols(), [ring(str(item)) for item in raw.list()])


@dataclass(frozen=True)
class MinimalResolutionCertificate:
    """Complete serialized minimal graded resolution of ``S/I``."""

    ring_variables: tuple[str, ...]
    algorithm: str
    quotient_convention: str
    matrix_orientation: str
    modules: tuple[GradedFreeModuleRecord, ...]
    differentials: tuple[ResolutionDifferential, ...]
    graded_betti: tuple[tuple[int, int, int], ...]
    chain_identities_zero: bool
    exact_over_polynomial_ring: bool
    minimal_over_standard_grading: bool

    def verifies_for(self, ideal) -> bool:
        """Replay maps, module kernels, Betti ranks, and graded minimality."""

        try:
            ring = ideal.ring()
            if self.ring_variables != tuple(map(str, ring.gens())):
                return False
            if self.algorithm != "Singular graded_free_resolution: heuristic":
                return False
            if self.quotient_convention != (
                    "minimal graded free resolution of S/I with F_0=S"):
                return False
            if self.matrix_orientation != (
                    "d_i:F_i->F_(i-1); rows=target basis, columns=source basis"):
                return False
            projective_dimension = len(self.differentials)
            if len(self.modules) != projective_dimension + 1 \
                    or tuple(item.homological_degree for item in self.modules) \
                    != tuple(range(projective_dimension + 1)) \
                    or tuple(item.homological_degree
                             for item in self.differentials) \
                    != tuple(range(1, projective_dimension + 1)):
                return False
            for degree, module in enumerate(self.modules):
                expected_labels = tuple(
                    f"F{degree}.e{index}" for index in range(len(module.basis))
                )
                if tuple(item.label for item in module.basis) != expected_labels:
                    return False
            if len(self.modules[0].basis) != 1 \
                    or self.modules[0].basis[0].shift != 0:
                return False

            matrices = []
            entry_minimality = True
            for differential in self.differentials:
                source = self.modules[differential.homological_degree]
                target = self.modules[differential.homological_degree - 1]
                if differential.source_basis != tuple(
                        item.label for item in source.basis) \
                        or differential.target_basis != tuple(
                            item.label for item in target.basis) \
                        or differential.source_shifts != tuple(
                            item.shift for item in source.basis) \
                        or differential.target_shifts != tuple(
                            item.shift for item in target.basis):
                    return False
                displayed = differential.sage_matrix(ring)
                if displayed.dimensions() != differential.shape:
                    return False
                nonzero_entries = tuple(item for item in displayed.list() if item)
                if not nonzero_entries:
                    return False
                entry_ideal = ring.ideal(nonzero_entries)
                if differential.entry_ideal_groebner_basis != tuple(
                        map(str, entry_ideal.groebner_basis())):
                    return False
                irrelevant = ring.ideal(ring.gens())
                entries_positive = all(item in irrelevant for item in nonzero_entries)
                entry_minimality = entry_minimality and entries_positive
                for row_index in range(displayed.nrows()):
                    for column_index in range(displayed.ncols()):
                        entry = displayed[row_index, column_index]
                        if entry and (
                            not entry.is_homogeneous()
                            or int(entry.degree())
                            != source.basis[column_index].shift
                            - target.basis[row_index].shift
                        ):
                            return False
                generic_rank = int(
                    displayed.change_ring(ring.fraction_field()).rank()
                )
                if differential.generic_rank != generic_rank:
                    return False
                matrices.append(displayed)

            chain_ok = all(
                matrices[index] * matrices[index + 1]
                == matrix(
                    ring,
                    matrices[index].nrows(),
                    matrices[index + 1].ncols(),
                    0,
                )
                for index in range(len(matrices) - 1)
            )
            image_at_zero = ring.ideal(matrices[0].list()) == ideal
            exact = image_at_zero
            for index, differential in enumerate(matrices):
                kernel_generators = _singular_right_syzygies(differential)
                if index + 1 < len(matrices):
                    exact = exact and _same_column_module(
                        matrices[index + 1], kernel_generators
                    )
                else:
                    exact = exact and all(
                        item == 0 for item in kernel_generators.list()
                    )

            ranks = tuple(item.generic_rank for item in self.differentials)
            generic_exact = bool(ranks and ranks[0] == len(self.modules[0].basis))
            for degree in range(1, len(self.modules)):
                outgoing = ranks[degree - 1]
                incoming = ranks[degree] if degree < len(ranks) else 0
                generic_exact = generic_exact and (
                    outgoing + incoming == len(self.modules[degree].basis)
                )
            exact = exact and generic_exact

            derived_betti = tuple(
                (module.homological_degree, shift, multiplicity)
                for module in self.modules
                for shift, multiplicity in sorted(
                    Counter(item.shift for item in module.basis).items()
                )
            )
            return bool(
                self.graded_betti == derived_betti
                and self.chain_identities_zero is chain_ok and chain_ok
                and self.exact_over_polynomial_ring is exact and exact
                and self.minimal_over_standard_grading is entry_minimality
                and entry_minimality
            )
        except Exception:
            return False


def _minimal_resolution_certificate(ideal, resolution, graded_betti) \
        -> MinimalResolutionCertificate:
    ring = ideal.ring()
    modules = tuple(
        GradedFreeModuleRecord(
            degree,
            tuple(
                GradedBasisRecord(f"F{degree}.e{index}", int(shift))
                for index, shift in enumerate(resolution.shifts(degree))
            ),
        )
        for degree in range(len(resolution) + 1)
    )
    differentials = []
    for degree in range(1, len(resolution) + 1):
        displayed = resolution.matrix(degree)
        source = modules[degree]
        target = modules[degree - 1]
        nonzero_entries = tuple(item for item in displayed.list() if item)
        entry_ideal = ring.ideal(nonzero_entries)
        differentials.append(ResolutionDifferential(
            degree,
            tuple(item.label for item in source.basis),
            tuple(item.label for item in target.basis),
            tuple(item.shift for item in source.basis),
            tuple(item.shift for item in target.basis),
            (displayed.nrows(), displayed.ncols()),
            tuple(tuple(str(displayed[row, column])
                        for column in range(displayed.ncols()))
                  for row in range(displayed.nrows())),
            tuple(map(str, entry_ideal.groebner_basis())),
            int(displayed.change_ring(ring.fraction_field()).rank()),
        ))
    result = MinimalResolutionCertificate(
        tuple(map(str, ring.gens())),
        "Singular graded_free_resolution: heuristic",
        "minimal graded free resolution of S/I with F_0=S",
        "d_i:F_i->F_(i-1); rows=target basis, columns=source basis",
        modules,
        tuple(differentials),
        graded_betti,
        True,
        True,
        True,
    )
    if not result.verifies_for(ideal):
        raise AssertionError("the serialized minimal resolution failed exact replay")
    return result


@dataclass(frozen=True)
class RepresentationCertificate:
    spec: RepresentationSpec
    matroid_digest: str
    rank_signature: tuple[tuple[tuple[int, ...], int], ...]
    parallel_classes: tuple[tuple[int, ...], ...]
    circuits: tuple[CircuitRecord, ...]
    broken_circuits: tuple[tuple[int, ...], ...]
    nbc_faces: tuple[tuple[int, ...], ...]
    nbc_f_vector: tuple[int, ...]
    nbc_initial_exponents: tuple[tuple[int, ...], ...]
    hilbert_series: sp.Expr
    characteristic_polynomial: sp.Expr
    circuit_groebner_basis: tuple[str, ...]
    coordinate_product: str
    saturated_groebner_basis: tuple[str, ...]
    saturation_exponent: int
    inverse_graph_equations: tuple[str, ...]
    elimination_groebner_basis: tuple[str, ...]
    quotient_dimension: int
    graded_betti: tuple[tuple[int, int, int], ...]
    minimal_resolution: MinimalResolutionCertificate
    circuit_syzygy_rows: tuple[tuple[str, ...], ...]
    syzygy_total_degrees: tuple[int, ...]
    rigidity: RigidityCertificate

    def verifies(self) -> bool:
        try:
            return self == _canonical_representation(self.spec)
        except Exception:
            return False


def _canonical_ideal_data(spec: RepresentationSpec,
                          circuits: tuple[CircuitRecord, ...]):
    ring = PolynomialRing(
        QQ, names=tuple(f"x{index}" for index in range(spec.n)),
        order="degrevlex",
    )
    variables = ring.gens()
    generators = tuple(ring(record.polynomial) for record in circuits)
    ideal = ring.ideal(generators)
    groebner = tuple(map(str, ideal.groebner_basis()))
    coordinate_product = prod(variables)
    saturation, exponent = ideal.saturation(ring.ideal(coordinate_product))
    saturated = tuple(map(str, saturation.groebner_basis()))

    elimination_ring = PolynomialRing(
        QQ,
        names=tuple(f"s{index}" for index in range(2))
        + tuple(f"x{index}" for index in range(spec.n)),
        order="lex",
    )
    all_variables = elimination_ring.gens()
    row_parameters = all_variables[:2]
    inverse_variables = all_variables[2:]
    represented = spec.sage_matrix()
    inverse_equations = tuple(
        inverse_variables[column] * sum(
            represented[row, column] * row_parameters[row] for row in range(2)
        ) - 1
        for column in range(spec.n)
    )
    eliminated = elimination_ring.ideal(inverse_equations).elimination_ideal(
        list(row_parameters)
    )
    elimination_ideal = ring.ideal([
        ring(str(polynomial)) for polynomial in eliminated.groebner_basis()
    ])
    elimination = tuple(map(str, elimination_ideal.groebner_basis()))
    if saturation != ideal or elimination_ideal != saturation:
        raise ArithmeticError("circuit/saturation/inverse-elimination ideals differ")

    resolution = ideal.graded_free_resolution(algorithm="heuristic")
    betti = tuple(
        (homological, int(degree), int(multiplicity))
        for homological in range(len(resolution) + 1)
        for degree, multiplicity in sorted(resolution.betti(homological).items())
    )
    minimal_resolution = _minimal_resolution_certificate(
        ideal, resolution, betti
    )
    syzygy = ideal.syzygy_module()
    syzygy_rows = tuple(tuple(str(entry) for entry in row)
                         for row in syzygy.rows())
    generator_degrees = tuple(int(value.degree()) for value in generators)
    total_degrees = []
    for row in syzygy.rows():
        degrees = {
            int(entry.degree()) + generator_degrees[index]
            for index, entry in enumerate(row) if entry
        }
        if len(degrees) != 1 or sum(row[index] * generators[index]
                                   for index in range(len(generators))) != 0:
            raise ArithmeticError("a circuit syzygy is not homogeneous/exact")
        total_degrees.append(next(iter(degrees)))
    return (
        ring, ideal, groebner, str(coordinate_product), saturated, int(exponent),
        tuple(map(str, inverse_equations)), elimination, int(ideal.dimension()),
        betti, minimal_resolution, syzygy_rows, tuple(total_degrees),
    )


@lru_cache(maxsize=16)
def _canonical_representation(spec: RepresentationSpec) -> RepresentationCertificate:
    ring = PolynomialRing(
        QQ, names=tuple(f"x{index}" for index in range(spec.n)),
        order="degrevlex",
    )
    circuits = _enumerate_circuits(spec, ring)
    signature = _rank_signature(spec)
    broken = _broken_circuits(circuits)
    faces = _nbc_faces(spec.n, broken)
    f_vector, hilbert = _nbc_hilbert(spec.n, broken)
    initial = _reverse_lex_initial_exponents(circuits, spec.n)
    expected_initial = tuple(sorted(
        tuple(1 if index in item else 0 for index in range(spec.n))
        for item in broken
    ))
    if initial != expected_initial:
        raise ArithmeticError("the selected initial ideal is not the NBC ideal")
    (
        _, ideal, groebner, coordinate_product, saturated, exponent,
        inverse_equations, elimination, dimension, betti, minimal_resolution,
        syzygies, syzygy_degrees,
    ) = _canonical_ideal_data(spec, circuits)
    t = ideal.hilbert_series().parent().gen()
    expected_hilbert = ideal.hilbert_series().parent()(str(hilbert).replace("**", "^"))
    if ideal.hilbert_series() != expected_hilbert:
        raise ArithmeticError("NBC and quotient Hilbert series differ")
    result = RepresentationCertificate(
        spec,
        _matroid_digest(signature),
        signature,
        _parallel_classes(spec),
        circuits,
        broken,
        faces,
        f_vector,
        initial,
        hilbert,
        _characteristic_polynomial(spec),
        groebner,
        coordinate_product,
        saturated,
        exponent,
        inverse_equations,
        elimination,
        dimension,
        betti,
        minimal_resolution,
        syzygies,
        syzygy_degrees,
        _rigidity(spec, circuits),
    )
    return result


def build_representation_certificate(spec: RepresentationSpec) \
        -> RepresentationCertificate:
    if not isinstance(spec, RepresentationSpec):
        raise TypeError("a RepresentationSpec is required")
    result = _canonical_representation(spec)
    if not result.rigidity.verifies_for(result.spec, result.circuits):
        raise AssertionError("the representation certificate failed replay")
    ring = PolynomialRing(
        QQ, names=tuple(f"x{index}" for index in range(spec.n)),
        order="degrevlex",
    )
    ideal = ring.ideal([ring(item.polynomial) for item in result.circuits])
    if not result.minimal_resolution.verifies_for(ideal):
        raise AssertionError("the complete minimal resolution failed replay")
    return result


# ---------------------------------------------------------------------------
# Representation-independent classification and Chow controls
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class RepresentationClassification:
    groups: tuple[tuple[str, ...], ...]
    representation_independent_fields: tuple[str, ...]
    coefficient_sensitive_fields: tuple[str, ...]
    same_matroid_checks: tuple[tuple[str, str, bool, bool], ...]
    conclusion: str

    def verifies(self, rows: tuple[RepresentationCertificate, ...]) -> bool:
        try:
            by_digest: dict[str, list[RepresentationCertificate]] = {}
            for row in rows:
                by_digest.setdefault(row.matroid_digest, []).append(row)
            expected_groups = tuple(sorted(
                (tuple(item.spec.name for item in group)
                 for group in by_digest.values()),
                key=lambda item: item[0],
            ))
            checks = []
            for group in by_digest.values():
                if len(group) != 2:
                    continue
                left, right = group
                abstract_same = (
                    tuple(item.support for item in left.circuits)
                    == tuple(item.support for item in right.circuits)
                    and left.broken_circuits == right.broken_circuits
                    and left.nbc_faces == right.nbc_faces
                    and sp.factor(left.hilbert_series-right.hilbert_series) == 0
                    and left.graded_betti == right.graded_betti
                    and left.characteristic_polynomial
                    == right.characteristic_polynomial
                )
                embedded_differs = (
                    tuple(item.coefficients for item in left.circuits)
                    != tuple(item.coefficients for item in right.circuits)
                    and left.circuit_groebner_basis != right.circuit_groebner_basis
                    and left.minimal_resolution.differentials
                    != right.minimal_resolution.differentials
                    and left.circuit_syzygy_rows != right.circuit_syzygy_rows
                    and left.rigidity.kernel_basis != right.rigidity.kernel_basis
                )
                checks.append((left.spec.name, right.spec.name,
                               abstract_same, embedded_differs))
            return (
                self.groups == expected_groups
                and self.representation_independent_fields == (
                    "rank signature and abstract circuit supports",
                    "ordered broken circuits, NBC faces, and Hilbert series",
                    "characteristic polynomial and minimal graded Betti table",
                    "rigidity rank/kernel dimension/cokernel free rank",
                )
                and self.coefficient_sensitive_fields == (
                    "primitive circuit coefficient vectors and polynomials",
                    "literal embedded Groebner bases and inverse-graph equations",
                    "literal minimal-resolution differentials in pinned bases",
                    "syzygy entries for the displayed circuit presentation",
                    "embedded rigidity-kernel basis inside QQ^E",
                )
                and self.same_matroid_checks == tuple(checks)
                and len(checks) == 2
                and all(abstract and embedded for _, _, abstract, embedded in checks)
                and self.conclusion
                == "support/NBC/Hilbert/Betti data are constant on the two tested realization pairs; coefficients and embedded ideals/resolution maps/syzygies are not"
            )
        except Exception:
            return False


def _classification(rows: tuple[RepresentationCertificate, ...]) \
        -> RepresentationClassification:
    by_digest: dict[str, list[RepresentationCertificate]] = {}
    for row in rows:
        by_digest.setdefault(row.matroid_digest, []).append(row)
    groups = tuple(sorted(
        (tuple(item.spec.name for item in group) for group in by_digest.values()),
        key=lambda item: item[0],
    ))
    checks = []
    for group in by_digest.values():
        if len(group) == 2:
            left, right = group
            checks.append((
                left.spec.name,
                right.spec.name,
                tuple(item.support for item in left.circuits)
                == tuple(item.support for item in right.circuits)
                and left.broken_circuits == right.broken_circuits
                and left.nbc_faces == right.nbc_faces
                and sp.factor(left.hilbert_series-right.hilbert_series) == 0
                and left.graded_betti == right.graded_betti
                and left.characteristic_polynomial == right.characteristic_polynomial,
                tuple(item.coefficients for item in left.circuits)
                != tuple(item.coefficients for item in right.circuits)
                and left.circuit_groebner_basis != right.circuit_groebner_basis
                and left.minimal_resolution.differentials
                != right.minimal_resolution.differentials
                and left.circuit_syzygy_rows != right.circuit_syzygy_rows
                and left.rigidity.kernel_basis != right.rigidity.kernel_basis,
            ))
    result = RepresentationClassification(
        groups,
        (
            "rank signature and abstract circuit supports",
            "ordered broken circuits, NBC faces, and Hilbert series",
            "characteristic polynomial and minimal graded Betti table",
            "rigidity rank/kernel dimension/cokernel free rank",
        ),
        (
            "primitive circuit coefficient vectors and polynomials",
            "literal embedded Groebner bases and inverse-graph equations",
            "literal minimal-resolution differentials in pinned bases",
            "syzygy entries for the displayed circuit presentation",
            "embedded rigidity-kernel basis inside QQ^E",
        ),
        tuple(checks),
        ("support/NBC/Hilbert/Betti data are constant on the two tested "
         "realization pairs; coefficients and embedded ideals/resolution "
         "maps/syzygies are not"),
    )
    if not result.verifies(rows):
        raise AssertionError("the representation-dependence classification failed")
    return result


@dataclass(frozen=True)
class ChowRingControl:
    representation_name: str
    rank_one_flats: tuple[tuple[int, ...], ...]
    chow_groebner_basis: tuple[str, ...]
    hilbert_vector: tuple[int, int]
    full_characteristic_coefficients: tuple[int, int, int]
    reduced_characteristic_coefficients: tuple[int, int]
    full_log_concavity_inequality: tuple[int, int]
    reduced_log_concavity_is_vacuous_in_rank_two: bool
    poincare_pairing_matrix: tuple[tuple[int, ...], ...]
    lefschetz_matrix: tuple[tuple[int, ...], ...]
    hodge_riemann_matrix: tuple[tuple[int, ...], ...]
    imported_source_id: str
    finite_instance_only: bool

    def verifies_for(self, row: RepresentationCertificate) -> bool:
        try:
            flats = row.parallel_classes
            count = len(flats)
            ring = PolynomialRing(
                QQ, names=tuple(f"z{index}" for index in range(count)),
                order="degrevlex",
            )
            variables = ring.gens()
            ideal = ring.ideal(
                [variables[index] - variables[0] for index in range(1, count)]
                + [variables[i] * variables[j]
                   for i in range(count) for j in range(i + 1, count)]
            )
            chi = sp.Poly(row.characteristic_polynomial, sp.Symbol("q"))
            full = tuple(abs(int(value)) for value in chi.all_coeffs())
            reduced_expr = sp.div(
                sp.Poly(row.characteristic_polynomial, sp.Symbol("q")),
                sp.Poly(sp.Symbol("q") - 1, sp.Symbol("q")),
            )
            if not reduced_expr[1].is_zero:
                return False
            reduced = tuple(abs(int(value))
                            for value in reduced_expr[0].all_coeffs())
            return (
                self.representation_name == row.spec.name
                and self.rank_one_flats == flats
                and self.chow_groebner_basis
                == tuple(map(str, ideal.groebner_basis()))
                and str(ideal.hilbert_series()) == "t + 1"
                and ideal.dimension() == 0
                and self.hilbert_vector == (1, 1)
                and self.full_characteristic_coefficients == full
                and self.reduced_characteristic_coefficients == reduced
                and self.full_log_concavity_inequality
                == (full[1] ** 2, full[0] * full[2])
                and full[1] ** 2 >= full[0] * full[2]
                and self.reduced_log_concavity_is_vacuous_in_rank_two
                and self.poincare_pairing_matrix == ((1,),)
                and self.lefschetz_matrix == ((count,),)
                and self.hodge_riemann_matrix == ((count,),)
                and count > 0
                and self.imported_source_id
                == "ahk-hodge-combinatorial-geometries-v2"
                and self.finite_instance_only
            )
        except Exception:
            return False


def _chow_control(row: RepresentationCertificate) -> ChowRingControl:
    count = len(row.parallel_classes)
    ring = PolynomialRing(
        QQ, names=tuple(f"z{index}" for index in range(count)),
        order="degrevlex",
    )
    variables = ring.gens()
    ideal = ring.ideal(
        [variables[index] - variables[0] for index in range(1, count)]
        + [variables[i] * variables[j]
           for i in range(count) for j in range(i + 1, count)]
    )
    q = sp.Symbol("q")
    full = tuple(abs(int(value)) for value in
                 sp.Poly(row.characteristic_polynomial, q).all_coeffs())
    reduced = tuple(abs(int(value)) for value in
                    sp.div(sp.Poly(row.characteristic_polynomial, q),
                           sp.Poly(q - 1, q))[0].all_coeffs())
    result = ChowRingControl(
        row.spec.name,
        row.parallel_classes,
        tuple(map(str, ideal.groebner_basis())),
        (1, 1),
        full,
        reduced,
        (full[1] ** 2, full[0] * full[2]),
        True,
        ((1,),),
        ((count,),),
        ((count,),),
        "ahk-hodge-combinatorial-geometries-v2",
        True,
    )
    if not result.verifies_for(row):
        raise AssertionError("the bounded rank-two Chow control failed")
    return result


# ---------------------------------------------------------------------------
# Saturation and Work-69 comparison controls
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class SaturationAdversary:
    representation_name: str
    planted_coordinate: int
    full_generator_indices: tuple[int, ...]
    omitted_generator_indices: tuple[int, ...]
    planted_groebner_basis: tuple[str, ...]
    full_saturation_groebner_basis: tuple[str, ...]
    omitted_saturation_groebner_basis: tuple[str, ...]
    full_exponent: int
    omitted_exponent: int
    full_recovers_circuit_ideal: bool
    omitted_preserves_planted_component: bool

    def verifies_for(self, row: RepresentationCertificate) -> bool:
        try:
            spec = row.spec
            ring = PolynomialRing(
                QQ, names=tuple(f"x{index}" for index in range(spec.n)),
                order="degrevlex",
            )
            variables = ring.gens()
            ideal = ring.ideal([ring(record.polynomial)
                               for record in row.circuits])
            planted = ring.ideal([
                variables[self.planted_coordinate] * generator
                for generator in ideal.gens()
            ])
            full_product = prod(variables[index]
                                for index in self.full_generator_indices)
            omitted_product = prod(variables[index]
                                   for index in self.omitted_generator_indices)
            full, full_exponent = planted.saturation(ring.ideal(full_product))
            omitted, omitted_exponent = planted.saturation(
                ring.ideal(omitted_product)
            )
            return (
                self.representation_name == spec.name == "historical-u24"
                and self.planted_coordinate == 0
                and self.full_generator_indices == tuple(range(spec.n))
                and self.omitted_generator_indices == tuple(range(1, spec.n))
                and self.planted_groebner_basis
                == tuple(map(str, planted.groebner_basis()))
                and self.full_saturation_groebner_basis
                == tuple(map(str, full.groebner_basis()))
                and self.omitted_saturation_groebner_basis
                == tuple(map(str, omitted.groebner_basis()))
                and self.full_exponent == int(full_exponent) == 1
                and self.omitted_exponent == int(omitted_exponent) == 0
                and self.full_recovers_circuit_ideal == (full == ideal)
                and self.full_recovers_circuit_ideal
                and self.omitted_preserves_planted_component == (omitted == planted)
                and self.omitted_preserves_planted_component
                and omitted != ideal
            )
        except Exception:
            return False


def _saturation_adversary(row: RepresentationCertificate) -> SaturationAdversary:
    ring = PolynomialRing(QQ, names=tuple(f"x{index}" for index in range(row.spec.n)),
                          order="degrevlex")
    variables = ring.gens()
    ideal = ring.ideal([ring(record.polynomial) for record in row.circuits])
    planted = ring.ideal([variables[0] * generator for generator in ideal.gens()])
    full, full_exponent = planted.saturation(ring.ideal(prod(variables)))
    omitted, omitted_exponent = planted.saturation(ring.ideal(prod(variables[1:])))
    result = SaturationAdversary(
        row.spec.name,
        0,
        tuple(range(row.spec.n)),
        tuple(range(1, row.spec.n)),
        tuple(map(str, planted.groebner_basis())),
        tuple(map(str, full.groebner_basis())),
        tuple(map(str, omitted.groebner_basis())),
        int(full_exponent),
        int(omitted_exponent),
        full == ideal,
        omitted == planted,
    )
    if not result.verifies_for(row):
        raise AssertionError("the changed-saturation-generator control failed")
    return result


@dataclass(frozen=True)
class KoszulGapAttempt:
    rigidity_source_type: str
    work69_source_type: str
    work69_target_type: str
    work69_map_profile: tuple[int, int, int, int, int]
    rigidity_profiles: tuple[tuple[str, int, int, int, int, int], ...]
    scalar_extension_available: bool
    groundset_to_cycle_map_supplied: bool
    representation_independent_endpoint_map_supplied: bool
    constructed_natural_map: bool
    rank_prediction_succeeds: bool
    disposition: str
    exact_obstruction: str

    def verifies(self, rows: tuple[RepresentationCertificate, ...]) -> bool:
        try:
            from .associahedral_gap import build_associahedral_gap

            gap = build_associahedral_gap()
            profile = gap.cycles_to_minimal.smith.profile
            expected_work69 = (
                profile.source_rank, profile.target_rank, profile.rank,
                profile.kernel_rank, profile.cokernel_free_rank,
            )
            expected_rigidity = tuple(
                (
                    row.spec.name,
                    row.spec.n,
                    len(row.circuits),
                    row.rigidity.rank,
                    row.rigidity.kernel_rank,
                    row.rigidity.cokernel_free_rank,
                ) for row in rows
            )
            cokernels = {item[-1] for item in expected_rigidity}
            return (
                self.rigidity_source_type
                == "ker/coker of C_A: ZZ^E -> ZZ^Circuits(M), after optional scalar extension"
                and self.work69_source_type
                == "integral labelled-hexagon graph-cycle lattice ZZ^8"
                and self.work69_target_type
                == "minimal polynomial Koszul syzygy module R over R=QQ[a,b]"
                and self.work69_map_profile == expected_work69 == (8, 1, 0, 8, 1)
                and self.rigidity_profiles == expected_rigidity
                and self.scalar_extension_available
                and not self.groundset_to_cycle_map_supplied
                and not self.representation_independent_endpoint_map_supplied
                and not self.constructed_natural_map
                and not self.rank_prediction_succeeds
                and cokernels == {1, 2, 7}
                and all(row.rigidity.kernel_rank == 2 for row in rows)
                and self.disposition == "rejected at the declared endpoints"
                and "no ground-set-to-flip-cycle chain map" in self.exact_obstruction
                and "2 versus 1" in self.exact_obstruction
                and "1, 2, and 7" in self.exact_obstruction
            )
        except Exception:
            return False


def _gap_attempt(rows: tuple[RepresentationCertificate, ...]) -> KoszulGapAttempt:
    from .associahedral_gap import build_associahedral_gap

    gap = build_associahedral_gap()
    profile = gap.cycles_to_minimal.smith.profile
    result = KoszulGapAttempt(
        "ker/coker of C_A: ZZ^E -> ZZ^Circuits(M), after optional scalar extension",
        "integral labelled-hexagon graph-cycle lattice ZZ^8",
        "minimal polynomial Koszul syzygy module R over R=QQ[a,b]",
        (profile.source_rank, profile.target_rank, profile.rank,
         profile.kernel_rank, profile.cokernel_free_rank),
        tuple((row.spec.name, row.spec.n, len(row.circuits),
               row.rigidity.rank, row.rigidity.kernel_rank,
               row.rigidity.cokernel_free_rank) for row in rows),
        True,
        False,
        False,
        False,
        False,
        "rejected at the declared endpoints",
        ("there is no ground-set-to-flip-cycle chain map in either package; "
         "the rigidity kernels have rank 2 versus 1 missing Koszul target "
         "direction, while rigidity cokernel ranks vary through 1, 2, and 7"),
    )
    if not result.verifies(rows):
        raise AssertionError("the Work-69 rigidity comparison obstruction failed")
    return result


@dataclass(frozen=True)
class MatroidHodgePanel:
    sources: tuple[ImportedSource, ...]
    representations: tuple[RepresentationCertificate, ...]
    classification: RepresentationClassification
    chow_controls: tuple[ChowRingControl, ...]
    saturation_adversary: SaturationAdversary
    gap_attempt: KoszulGapAttempt
    resource_cap: str
    general_theorem_claimed: bool

    def verifies(self) -> bool:
        try:
            expected_specs = representation_specs()
            if tuple(row.spec for row in self.representations) != expected_specs:
                return False
            return (
                self.sources == imported_sources()
                and all(row.verifies() for row in self.representations)
                and self.classification.verifies(self.representations)
                and len(self.chow_controls) == len(self.representations)
                and all(control.verifies_for(row)
                        for control, row in zip(self.chow_controls,
                                                self.representations))
                and self.saturation_adversary.verifies_for(self.representations[0])
                and self.gap_attempt.verifies(self.representations)
                and self.resource_cap
                == "loopless rational rank two, four or five elements, exact homological degrees only"
                and not self.general_theorem_claimed
            )
        except Exception:
            return False


@lru_cache(maxsize=1)
def build_matroid_hodge_panel() -> MatroidHodgePanel:
    rows = tuple(build_representation_certificate(spec)
                 for spec in representation_specs())
    result = MatroidHodgePanel(
        imported_sources(),
        rows,
        _classification(rows),
        tuple(_chow_control(row) for row in rows),
        _saturation_adversary(rows[0]),
        _gap_attempt(rows),
        "loopless rational rank two, four or five elements, exact homological degrees only",
        False,
    )
    if not result.verifies():
        raise AssertionError("the bounded Work-77 panel failed replay")
    return result
