"""Spherical mapping-class monodromy for the Work-65 ``U_(2,4)`` family.

The ordered realization quotient is ``M_(0,4)``.  In the framed affine chart

``(infinity, 0, 1, lambda)`` with basepoint ``lambda=2``,

only the last finite point moves.  Loops about ``0`` and ``1`` lift to the
pure three-strand disk braids ``A_13`` and ``A_23`` used by Work 45.  Capping
the disk boundary gives

``1 -> <Delta_3^2> -> B_3(D^2) -> Mod(S^2,4)_infinity -> 1``.

Thus Work 45's Garside braid retains the central full twist, while spherical
mapping classes kill it.  At ``t=-1`` the reduced Burau representation is the
integral homology action on the double cover of the sphere branched at the
four points: the full twist acts as ``-I``.  Consequently the action descends
exactly on primitive homology slopes modulo sign, giving a nontrivial
``PSL(2,Z)`` local system on which the spherical full twist is trivial.

Every ordered generator below is pure, preserves the four declared color
labels entry by entry, and hence preserves the commutative scalar ``Phi``.
Half twists are retained only as full/unlabelled negative controls.
"""

from __future__ import annotations

import itertools
import math
from dataclasses import dataclass
from typing import Iterable, Sequence

import sympy as sp

from .braid import artin_to_sage, braid_nf_key
from .braid_groupoid import (
    ArtinLetter,
    ArtinWord,
    ColoredBraidMorphism,
    apply_braid_to_word,
    is_pure_braid,
    permutation_lift,
    validate_artin_word,
)
from .realization_scheme import GroupPresentation


Matrix2 = tuple[tuple[int, int], tuple[int, int]]
LoopLetter = tuple[str, int]


SIGMA0_MATRIX: Matrix2 = ((1, 1), (0, 1))
SIGMA1_MATRIX: Matrix2 = ((1, 0), (-1, 1))
IDENTITY_MATRIX: Matrix2 = ((1, 0), (0, 1))
NEGATIVE_IDENTITY_MATRIX: Matrix2 = ((-1, 0), (0, -1))
BURAU_BASIS_CHANGE: Matrix2 = ((0, 1), (1, 1))

ZERO_LIFT: ArtinWord = ((1, 1), (0, 1), (0, 1), (1, -1))
ONE_LIFT: ArtinWord = ((1, 1), (1, 1))


__all__ = [
    "Matrix2", "LoopLetter", "SIGMA0_MATRIX", "SIGMA1_MATRIX",
    "IDENTITY_MATRIX", "NEGATIVE_IDENTITY_MATRIX", "BURAU_BASIS_CHANGE",
    "ZERO_LIFT", "ONE_LIFT", "PSL2Element", "PrimitiveSlope",
    "OrderedLoop", "FramedAffineChart", "RefinedState",
    "MonodromyActionCertificate", "FramedComparisonCertificate",
    "SphericalPresentationCertificate",
    "strict_artin_word", "inverse_artin_word", "full_twist_word",
    "sphere_relation_word", "artin_homology_matrix",
    "spherical_projective_homology",
    "sage_burau_minus_one_matrix", "verify_burau_basis_comparison",
    "zero_loop", "one_loop", "infinity_loop", "lift_ordered_loop",
    "framed_affine_chart", "disk_braid_presentation",
    "framed_mapping_class_presentation", "spherical_braid_presentation",
    "spherical_mapping_class_presentation",
    "spherical_presentation_certificate", "verify_spherical_presentation",
    "framed_comparison_certificate", "verify_framed_comparison",
    "braid_on_refined_state", "monodromy_action",
    "monodromy_action_certificate", "verify_action_certificate",
    "equal_phi_separator", "alternate_frame_transport",
]


# ---------------------------------------------------------------------------
# Exact braid words and the t=-1 homology representation
# ---------------------------------------------------------------------------


def _strict_integer(value: object, label: str) -> int:
    if isinstance(value, (bool, float, complex)):
        raise TypeError(f"{label} must be an exact integer")
    expression = sp.sympify(value)
    if expression.atoms(sp.Float) or expression.is_Integer is not True:
        raise TypeError(f"{label} must be an exact integer")
    return int(expression)


def strict_artin_word(n: int, word: Sequence[ArtinLetter]) -> ArtinWord:
    arity = _strict_integer(n, "braid arity")
    if not isinstance(word, (tuple, list)):
        raise TypeError("an Artin word must be a tuple/list")
    checked: list[ArtinLetter] = []
    for letter in word:
        if not isinstance(letter, (tuple, list)) or len(letter) != 2:
            raise ValueError("every Artin letter must be an (index,sign) pair")
        index = _strict_integer(letter[0], "Artin index")
        sign = _strict_integer(letter[1], "Artin sign")
        checked.append((index, sign))
    # Work 45 supplies the fixed-arity range and unit-sign checks.
    return validate_artin_word(arity, tuple(checked))


def inverse_artin_word(n: int, word: Sequence[ArtinLetter]) -> ArtinWord:
    braid = strict_artin_word(n, word)
    return tuple((index, -sign) for index, sign in reversed(braid))


def full_twist_word(n: int) -> ArtinWord:
    arity = _strict_integer(n, "braid arity")
    if arity < 2:
        raise ValueError("a displayed full twist needs at least two strands")
    cycle = tuple((index, 1) for index in range(arity - 1))
    return cycle * arity


def sphere_relation_word(n: int) -> ArtinWord:
    """The Fadell--Van Buskirk sphere relator in zero-based notation."""

    arity = _strict_integer(n, "braid arity")
    if arity < 3:
        raise ValueError("the displayed sphere relation needs at least 3 strands")
    ascending = tuple((index, 1) for index in range(arity - 2))
    middle = ((arity - 2, 1), (arity - 2, 1))
    descending = tuple((index, 1) for index in reversed(range(arity - 2)))
    return ascending + middle + descending


def _matrix(value: Sequence[Sequence[object]]) -> Matrix2:
    if not isinstance(value, (tuple, list)) or len(value) != 2:
        raise TypeError("a homology matrix must have two rows")
    rows: list[tuple[int, int]] = []
    for row in value:
        if not isinstance(row, (tuple, list)) or len(row) != 2:
            raise TypeError("a homology matrix must be 2 by 2")
        rows.append((_strict_integer(row[0], "matrix entry"),
                     _strict_integer(row[1], "matrix entry")))
    return (rows[0], rows[1])


def _matmul(left: Matrix2, right: Matrix2) -> Matrix2:
    return (
        (left[0][0] * right[0][0] + left[0][1] * right[1][0],
         left[0][0] * right[0][1] + left[0][1] * right[1][1]),
        (left[1][0] * right[0][0] + left[1][1] * right[1][0],
         left[1][0] * right[0][1] + left[1][1] * right[1][1]),
    )


def _determinant(matrix: Matrix2) -> int:
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


def _inverse_matrix(matrix: Matrix2) -> Matrix2:
    determinant = _determinant(matrix)
    if determinant not in (-1, 1):
        raise ValueError("the integral basis change must be unimodular")
    return ((matrix[1][1] // determinant, -matrix[0][1] // determinant),
            (-matrix[1][0] // determinant, matrix[0][0] // determinant))


def artin_homology_matrix(n: int, word: Sequence[ArtinLetter]) -> Matrix2:
    """The standard ``B3 -> SL(2,Z)`` specialization at ``t=-1``."""

    arity = _strict_integer(n, "braid arity")
    if arity != 3:
        raise ValueError("this double-cover homology model is the B3 chart")
    braid = strict_artin_word(arity, word)
    result = IDENTITY_MATRIX
    generators = (SIGMA0_MATRIX, SIGMA1_MATRIX)
    for index, sign in braid:
        generator = generators[index]
        if sign == -1:
            generator = _inverse_matrix(generator)
        result = _matmul(result, generator)
    if _determinant(result) != 1:
        raise AssertionError("internal SL2 representation failure")
    return result


def sage_burau_minus_one_matrix(word: Sequence[ArtinLetter]) -> Matrix2:
    """Independent exact Sage reduced-Burau matrix at ``t=-1``."""

    braid = strict_artin_word(3, word)
    element = artin_to_sage(3, braid)
    matrix = element.burau_matrix(reduced=True)
    parameter = matrix.base_ring().gen()
    # Matrix-level substitution in Sage may choose a floating parent for a
    # negative Laurent exponent.  Entrywise substitution at the exact Sage
    # integer keeps the computation in QQ.
    from sage.all import ZZ
    specialized = tuple(tuple(matrix[row, column].subs({parameter: ZZ(-1)})
                              for column in range(2))
                        for row in range(2))
    return _matrix(specialized)


def verify_burau_basis_comparison(word: Sequence[ArtinLetter]) -> bool:
    braid = strict_artin_word(3, word)
    change = BURAU_BASIS_CHANGE
    conjugated = _matmul(_matmul(change, artin_homology_matrix(3, braid)),
                         _inverse_matrix(change))
    return conjugated == sage_burau_minus_one_matrix(braid)


@dataclass(frozen=True, eq=False)
class PSL2Element:
    """An ``SL2(Z)`` matrix modulo its central signs ``+/-I``."""

    matrix: Matrix2

    def __post_init__(self) -> None:
        checked = _matrix(self.matrix)
        if _determinant(checked) != 1:
            raise ValueError("a PSL2 representative must have determinant one")
        object.__setattr__(self, "matrix", checked)

    @property
    def key(self) -> Matrix2:
        entries = tuple(entry for row in self.matrix for entry in row)
        first = next(entry for entry in entries if entry)
        if first < 0:
            return tuple(tuple(-entry for entry in row)
                         for row in self.matrix)  # type: ignore[return-value]
        return self.matrix

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, PSL2Element):
            return NotImplemented
        return self.key == other.key

    def __hash__(self) -> int:
        return hash(self.key)

    def then(self, other: "PSL2Element") -> "PSL2Element":
        return PSL2Element(_matmul(self.matrix, other.matrix))

    def inverse(self) -> "PSL2Element":
        return PSL2Element(_inverse_matrix(self.matrix))


def spherical_projective_homology(
        word: Sequence[ArtinLetter]) -> PSL2Element:
    """The four-branch-point mapping-class action in ``PSL(2,Z)``.

    In the standard chain of three adjacent branch arcs, the first and third
    half twists lift to the same torus Dehn-twist class, while the middle
    half twist lifts to the transverse class.  Thus ``sigma0,sigma1,sigma2``
    map to ``A,B,A`` projectively.  The sphere relator maps to ``-I`` before
    quotienting by deck sign, and the mapping-class full twist maps to ``I``;
    consequently both defining relators are literal identities here.
    """

    braid = strict_artin_word(4, word)
    chart_word = tuple((0 if index == 2 else index, sign)
                       for index, sign in braid)
    return PSL2Element(artin_homology_matrix(3, chart_word))


def _mod_two_key(element: PSL2Element) -> Matrix2:
    if not isinstance(element, PSL2Element):
        raise TypeError("reduction modulo two needs a PSL2 element")
    return tuple(tuple(entry % 2 for entry in row)
                 for row in element.key)  # type: ignore[return-value]


def _matmul_mod_two(left: Matrix2, right: Matrix2) -> Matrix2:
    product = _matmul(_matrix(left), _matrix(right))
    return tuple(tuple(entry % 2 for entry in row)
                 for row in product)  # type: ignore[return-value]


def _label_mod_two_data() -> tuple[
        tuple[tuple[int, int, int, int], ...], tuple[Matrix2, ...]]:
    """Kernel/image of the induced ``S4 -> PSL2(F2)=S3`` label action."""

    buckets: dict[Matrix2, list[tuple[int, int, int, int]]] = {}
    for order in itertools.permutations(range(4)):
        lift = permutation_lift(order)
        key = _mod_two_key(spherical_projective_homology(lift))
        labels = tuple(index + 1 for index in order)
        buckets.setdefault(key, []).append(labels)  # type: ignore[arg-type]
    identity_key = _mod_two_key(PSL2Element(IDENTITY_MATRIX))
    return (tuple(buckets[identity_key]), tuple(sorted(buckets)))


@dataclass(frozen=True)
class PrimitiveSlope:
    """A primitive row class in ``H1(T2,Z)`` modulo simultaneous sign.

    Work 45 composes paths by concatenating the first braid word with the
    second.  Row action ``v |-> v*rho(beta)`` therefore makes sequential
    monodromy agree with that path order.
    """

    u: int
    v: int

    def __post_init__(self) -> None:
        u = _strict_integer(self.u, "slope coordinate")
        v = _strict_integer(self.v, "slope coordinate")
        if (u, v) == (0, 0) or math.gcd(abs(u), abs(v)) != 1:
            raise ValueError("a projective homology slope must be primitive")
        first = u if u else v
        if first < 0:
            u, v = -u, -v
        object.__setattr__(self, "u", u)
        object.__setattr__(self, "v", v)

    @property
    def vector(self) -> tuple[int, int]:
        return (self.u, self.v)

    def acted_on(self, element: PSL2Element) -> "PrimitiveSlope":
        if not isinstance(element, PSL2Element):
            raise TypeError("a slope action needs a PSL2 element")
        matrix = element.matrix
        return PrimitiveSlope(self.u * matrix[0][0] + self.v * matrix[1][0],
                              self.u * matrix[0][1] + self.v * matrix[1][1])


# ---------------------------------------------------------------------------
# Ordered puncture loops and their explicit Work-45 affine lifts
# ---------------------------------------------------------------------------


def _reduce_loop_letters(letters: Iterable[LoopLetter]) -> tuple[LoopLetter, ...]:
    result: list[LoopLetter] = []
    for letter in letters:
        if not isinstance(letter, (tuple, list)) or len(letter) != 2:
            raise ValueError("a loop letter must be a (generator,sign) pair")
        generator, raw_sign = letter
        if generator not in ("zero", "one"):
            raise ValueError("ordered loops use only the zero and one generators")
        sign = _strict_integer(raw_sign, "loop sign")
        if sign not in (-1, 1):
            raise ValueError("loop letters use unit exponents")
        normalized = (generator, sign)
        if result and result[-1] == (generator, -sign):
            result.pop()
        else:
            result.append(normalized)
    return tuple(result)


@dataclass(frozen=True)
class OrderedLoop:
    """A freely reduced word in ``pi1(M_0,4)=<zero,one>``."""

    letters: tuple[LoopLetter, ...]

    def __post_init__(self) -> None:
        if not isinstance(self.letters, tuple):
            raise TypeError("ordered loop letters must be a tuple")
        reduced = _reduce_loop_letters(self.letters)
        if reduced != self.letters:
            raise ValueError("OrderedLoop stores only freely reduced words")

    @classmethod
    def from_letters(cls, letters: Iterable[LoopLetter]) -> "OrderedLoop":
        return cls(_reduce_loop_letters(letters))

    @classmethod
    def identity(cls) -> "OrderedLoop":
        return cls(())

    def then(self, other: "OrderedLoop") -> "OrderedLoop":
        if not isinstance(other, OrderedLoop):
            raise TypeError("loop composition needs another OrderedLoop")
        return OrderedLoop.from_letters(self.letters + other.letters)

    def inverse(self) -> "OrderedLoop":
        return OrderedLoop.from_letters((generator, -sign)
                                        for generator, sign
                                        in reversed(self.letters))


def zero_loop() -> OrderedLoop:
    return OrderedLoop((("zero", 1),))


def one_loop() -> OrderedLoop:
    return OrderedLoop((("one", 1),))


def infinity_loop() -> OrderedLoop:
    # gamma_0 gamma_1 gamma_infinity = 1.
    return one_loop().inverse().then(zero_loop().inverse())


def _signed_braid_power(word: ArtinWord, sign: int) -> ArtinWord:
    return word if sign == 1 else inverse_artin_word(3, word)


def lift_ordered_loop(loop: OrderedLoop) -> ColoredBraidMorphism:
    if not isinstance(loop, OrderedLoop):
        raise TypeError("the affine lift needs an OrderedLoop")
    braid: ArtinWord = ()
    for generator, sign in loop.letters:
        base = ZERO_LIFT if generator == "zero" else ONE_LIFT
        braid += _signed_braid_power(base, sign)
    morphism = ColoredBraidMorphism.from_word(("b", "c", "d"), braid)
    if not morphism.is_isotropy or not is_pure_braid(3, braid):
        raise AssertionError("an ordered puncture loop acquired a permutation")
    return morphism


@dataclass(frozen=True)
class FramedAffineChart:
    """The exact affine chart used to compare with Work 45."""

    infinity_label: str
    finite_labels: tuple[str, str, str]
    finite_base_coordinates: tuple[sp.Expr, sp.Expr, sp.Expr]
    zero_generator_lift: ArtinWord
    one_generator_lift: ArtinWord
    cap_kernel_generator: ArtinWord

    def __post_init__(self) -> None:
        labels = (self.infinity_label,) + self.finite_labels
        if any(not isinstance(label, str) or not label.isidentifier()
               for label in labels) or len(set(labels)) != 4:
            raise ValueError("the framed chart needs four distinct color labels")
        if (not isinstance(self.finite_base_coordinates, tuple)
                or len(self.finite_base_coordinates) != 3):
            raise ValueError("the chart needs three finite base coordinates")
        if any(isinstance(value, (bool, float, complex))
               for value in self.finite_base_coordinates):
            raise TypeError("chart coordinates must be exact")
        coordinates = tuple(sp.sympify(value)
                            for value in self.finite_base_coordinates)
        if any(value.atoms(sp.Float) for value in coordinates):
            raise TypeError("chart coordinates must be exact")
        if len(set(coordinates)) != 3:
            raise ValueError("chart base coordinates must be distinct")
        strict_artin_word(3, self.zero_generator_lift)
        strict_artin_word(3, self.one_generator_lift)
        strict_artin_word(3, self.cap_kernel_generator)

    def verifies(self) -> bool:
        return self == framed_affine_chart()


def framed_affine_chart() -> FramedAffineChart:
    return FramedAffineChart(
        infinity_label="a",
        finite_labels=("b", "c", "d"),
        finite_base_coordinates=(sp.Integer(0), sp.Integer(1), sp.Integer(2)),
        zero_generator_lift=ZERO_LIFT,
        one_generator_lift=ONE_LIFT,
        cap_kernel_generator=full_twist_word(3),
    )


# ---------------------------------------------------------------------------
# Exact presentations and the disk/sphere/full-twist comparison
# ---------------------------------------------------------------------------


def _inverse_named_word(word: tuple[tuple[str, int], ...]
                        ) -> tuple[tuple[str, int], ...]:
    return tuple((generator, -sign) for generator, sign in reversed(word))


def _equality_relator(left: tuple[tuple[str, int], ...],
                      right: tuple[tuple[str, int], ...]
                      ) -> tuple[tuple[str, int], ...]:
    return left + _inverse_named_word(right)


def disk_braid_presentation() -> GroupPresentation:
    left = (("sigma0", 1), ("sigma1", 1), ("sigma0", 1))
    right = (("sigma1", 1), ("sigma0", 1), ("sigma1", 1))
    return GroupPresentation(
        name="B3(D2)", generators=("sigma0", "sigma1"),
        relators=(_equality_relator(left, right),),
        interpretation="Work-45 ordinary disk braid group; center retained",
    )


def framed_mapping_class_presentation() -> GroupPresentation:
    braid = disk_braid_presentation()
    center = (("sigma0", 1), ("sigma1", 1)) * 3
    return GroupPresentation(
        name="Mod(S2,4)_infinity",
        generators=braid.generators,
        relators=braid.relators + (center,),
        interpretation=("B3(D2)/<Delta3^2> = PSL(2,Z); the cap fixes the "
                        "framed puncture at infinity"),
    )


def spherical_braid_presentation() -> GroupPresentation:
    generators = ("sigma0", "sigma1", "sigma2")
    yb01 = _equality_relator(
        (("sigma0", 1), ("sigma1", 1), ("sigma0", 1)),
        (("sigma1", 1), ("sigma0", 1), ("sigma1", 1)),
    )
    yb12 = _equality_relator(
        (("sigma1", 1), ("sigma2", 1), ("sigma1", 1)),
        (("sigma2", 1), ("sigma1", 1), ("sigma2", 1)),
    )
    far = (("sigma0", 1), ("sigma2", 1),
           ("sigma0", -1), ("sigma2", -1))
    sphere = (("sigma0", 1), ("sigma1", 1),
              ("sigma2", 1), ("sigma2", 1),
              ("sigma1", 1), ("sigma0", 1))
    return GroupPresentation(
        name="B4(S2)", generators=generators,
        relators=(yb01, yb12, far, sphere),
        interpretation=("spherical braid group; Delta4^2 is central of order "
                        "two rather than yet being killed"),
    )


def spherical_mapping_class_presentation() -> GroupPresentation:
    spherical = spherical_braid_presentation()
    full_twist = (("sigma0", 1), ("sigma1", 1), ("sigma2", 1)) * 4
    return GroupPresentation(
        name="Mod(S2,4)", generators=spherical.generators,
        relators=spherical.relators + (full_twist,),
        interpretation=("B4(S2)/<Delta4^2>; this is the noneffective S4-stack "
                        "mapping-class group"),
    )


@dataclass(frozen=True)
class SphericalPresentationCertificate:
    disk_b3: GroupPresentation
    framed_mapping_class: GroupPresentation
    spherical_b4: GroupPresentation
    spherical_mapping_class: GroupPresentation
    sphere_relator_b4: ArtinWord
    full_twist_b4: ArtinWord
    spherical_generator_projective_keys: tuple[Matrix2, Matrix2, Matrix2]
    sphere_relator_projective_key: Matrix2
    full_twist_projective_key: Matrix2
    label_mod_two_kernel: tuple[tuple[int, int, int, int], ...]
    label_mod_two_image: tuple[Matrix2, ...]

    def __post_init__(self) -> None:
        strict_artin_word(4, self.sphere_relator_b4)
        strict_artin_word(4, self.full_twist_b4)
        if (not isinstance(self.spherical_generator_projective_keys, tuple)
                or len(self.spherical_generator_projective_keys) != 3):
            raise ValueError("three spherical generator matrices are required")
        for matrix in (self.spherical_generator_projective_keys
                       + (self.sphere_relator_projective_key,
                          self.full_twist_projective_key)
                       + self.label_mod_two_image):
            _matrix(matrix)
        if (not isinstance(self.label_mod_two_kernel, tuple)
                or any(not isinstance(order, tuple) or len(order) != 4
                       or any(type(value) is not int for value in order)
                       or sorted(order) != [1, 2, 3, 4]
                       for order in self.label_mod_two_kernel)):
            raise ValueError("the label kernel must contain S4 permutations")

    def verifies(self) -> bool:
        return verify_spherical_presentation(self)


def spherical_presentation_certificate() -> SphericalPresentationCertificate:
    sphere = sphere_relation_word(4)
    full_twist = full_twist_word(4)
    label_kernel, label_image = _label_mod_two_data()
    return SphericalPresentationCertificate(
        disk_b3=disk_braid_presentation(),
        framed_mapping_class=framed_mapping_class_presentation(),
        spherical_b4=spherical_braid_presentation(),
        spherical_mapping_class=spherical_mapping_class_presentation(),
        sphere_relator_b4=sphere,
        full_twist_b4=full_twist,
        spherical_generator_projective_keys=tuple(
            spherical_projective_homology(((index, 1),)).key
            for index in range(3)),  # type: ignore[arg-type]
        sphere_relator_projective_key=(
            spherical_projective_homology(sphere).key),
        full_twist_projective_key=(
            spherical_projective_homology(full_twist).key),
        label_mod_two_kernel=label_kernel,
        label_mod_two_image=label_image,
    )


def _named_b4_word(word: tuple[tuple[str, int], ...]) -> ArtinWord:
    indices = {"sigma0": 0, "sigma1": 1, "sigma2": 2}
    if any(generator not in indices for generator, _sign in word):
        raise ValueError("the presentation word is not a B4 Artin word")
    return strict_artin_word(
        4, tuple((indices[generator], sign) for generator, sign in word))


def verify_spherical_presentation(
        certificate: SphericalPresentationCertificate) -> bool:
    if not isinstance(certificate, SphericalPresentationCertificate):
        raise TypeError("expected a SphericalPresentationCertificate")
    expected = spherical_presentation_certificate()
    if certificate != expected:
        return False
    identity = PSL2Element(IDENTITY_MATRIX).key
    mapped_relators = tuple(
        spherical_projective_homology(_named_b4_word(relator)).key
        for relator in certificate.spherical_mapping_class.relators
    )
    expected_kernel = {
        (1, 2, 3, 4), (2, 1, 4, 3),
        (3, 4, 1, 2), (4, 3, 2, 1),
    }
    mod_two_generators = tuple(
        _mod_two_key(spherical_projective_homology(((index, 1),)))
        for index in range(3)
    )
    mod_two_identity = _mod_two_key(PSL2Element(IDENTITY_MATRIX))
    return (
        certificate.spherical_generator_projective_keys
        == (PSL2Element(SIGMA0_MATRIX).key,
            PSL2Element(SIGMA1_MATRIX).key,
            PSL2Element(SIGMA0_MATRIX).key)
        and certificate.sphere_relator_projective_key == identity
        and certificate.full_twist_projective_key == identity
        and all(key == identity for key in mapped_relators)
        and set(certificate.label_mod_two_kernel) == expected_kernel
        and len(certificate.label_mod_two_image) == 6
        and all(_matmul_mod_two(generator, generator) == mod_two_identity
                for generator in mod_two_generators)
        and _matmul_mod_two(
            _matmul_mod_two(mod_two_generators[0], mod_two_generators[1]),
            mod_two_generators[0]) == _matmul_mod_two(
                _matmul_mod_two(mod_two_generators[1],
                                mod_two_generators[0]),
                mod_two_generators[1])
    )


@dataclass(frozen=True)
class FramedComparisonCertificate:
    chart: FramedAffineChart
    disk_full_twist_key: tuple
    disk_identity_key: tuple
    full_twist_matrix: Matrix2
    full_twist_projective_key: Matrix2
    zero_lift_pure: bool
    one_lift_pure: bool
    half_twist_pure: bool
    squared_half_twist_pure: bool
    braid_relation_holds: bool
    burau_oracle_agrees: bool

    def __post_init__(self) -> None:
        if any(type(flag) is not bool for flag in (
                self.zero_lift_pure, self.one_lift_pure,
                self.half_twist_pure, self.squared_half_twist_pure,
                self.braid_relation_holds, self.burau_oracle_agrees)):
            raise TypeError("comparison-certificate flags must be booleans")
        _matrix(self.full_twist_matrix)
        _matrix(self.full_twist_projective_key)

    def verifies(self) -> bool:
        return verify_framed_comparison(self)


def _build_framed_comparison() -> FramedComparisonCertificate:
    center = full_twist_word(3)
    yb_left: ArtinWord = ((0, 1), (1, 1), (0, 1))
    yb_right: ArtinWord = ((1, 1), (0, 1), (1, 1))
    oracle_words = ((), ((0, 1),), ((0, -1),),
                    ((1, 1),), ((1, -1),), ZERO_LIFT,
                    ONE_LIFT, center, yb_left)
    full_matrix = artin_homology_matrix(3, center)
    return FramedComparisonCertificate(
        chart=framed_affine_chart(),
        disk_full_twist_key=braid_nf_key(3, center),
        disk_identity_key=braid_nf_key(3, ()),
        full_twist_matrix=full_matrix,
        full_twist_projective_key=PSL2Element(full_matrix).key,
        zero_lift_pure=is_pure_braid(3, ZERO_LIFT),
        one_lift_pure=is_pure_braid(3, ONE_LIFT),
        half_twist_pure=is_pure_braid(3, ((0, 1),)),
        squared_half_twist_pure=is_pure_braid(3, ((0, 1), (0, 1))),
        braid_relation_holds=(braid_nf_key(3, yb_left)
                              == braid_nf_key(3, yb_right)),
        burau_oracle_agrees=all(verify_burau_basis_comparison(word)
                                for word in oracle_words),
    )


def framed_comparison_certificate() -> FramedComparisonCertificate:
    return _build_framed_comparison()


def verify_framed_comparison(certificate: FramedComparisonCertificate) -> bool:
    if not isinstance(certificate, FramedComparisonCertificate):
        raise TypeError("expected a FramedComparisonCertificate")
    expected = _build_framed_comparison()
    return (
        certificate == expected
        and certificate.chart.verifies()
        and certificate.disk_full_twist_key != certificate.disk_identity_key
        and certificate.full_twist_matrix == NEGATIVE_IDENTITY_MATRIX
        and certificate.full_twist_projective_key == IDENTITY_MATRIX
        and certificate.zero_lift_pure and certificate.one_lift_pure
        and not certificate.half_twist_pure
        and certificate.squared_half_twist_pure
        and certificate.braid_relation_holds
        and certificate.burau_oracle_agrees
    )


# ---------------------------------------------------------------------------
# Refined-state action and equal-Phi separator
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class RefinedState:
    """Fixed ordered colors plus a projective double-cover homology slope."""

    colors: tuple[str, str, str, str]
    slope: PrimitiveSlope

    def __post_init__(self) -> None:
        if not isinstance(self.colors, tuple) or len(self.colors) != 4:
            raise ValueError("a refined state needs four ordered color labels")
        if (any(not isinstance(color, str) or not color.isidentifier()
                for color in self.colors) or len(set(self.colors)) != 4):
            raise ValueError("refined-state colors must be distinct identifiers")
        if not isinstance(self.slope, PrimitiveSlope):
            raise TypeError("a refined state needs a PrimitiveSlope")

    @property
    def scalar_phi(self) -> sp.Expr:
        return sp.prod(sp.Symbol(color) for color in self.colors)


def braid_on_refined_state(word: Sequence[ArtinLetter], state: RefinedState,
                           require_ordered: bool = True) -> RefinedState:
    if not isinstance(state, RefinedState):
        raise TypeError("the braid action needs a RefinedState")
    if type(require_ordered) is not bool:
        raise TypeError("require_ordered must be a boolean")
    braid = strict_artin_word(3, word)
    finite_source = state.colors[1:]
    finite_target = apply_braid_to_word(finite_source, braid)
    if require_ordered and finite_target != finite_source:
        raise ValueError("a full braid does not preserve ordered color labels")
    element = PSL2Element(artin_homology_matrix(3, braid))
    return RefinedState((state.colors[0],) + finite_target,
                        state.slope.acted_on(element))


def monodromy_action(loop: OrderedLoop, state: RefinedState) -> RefinedState:
    if not isinstance(loop, OrderedLoop):
        raise TypeError("monodromy needs an OrderedLoop")
    lift = lift_ordered_loop(loop)
    return braid_on_refined_state(lift.word, state, require_ordered=True)


@dataclass(frozen=True)
class MonodromyActionCertificate:
    loop: OrderedLoop
    before: RefinedState
    after: RefinedState
    affine_lift: ArtinWord
    projective_matrix: Matrix2
    colors_fixed: bool
    scalar_fixed: bool
    refinement_changed: bool

    def __post_init__(self) -> None:
        strict_artin_word(3, self.affine_lift)
        _matrix(self.projective_matrix)
        if any(type(flag) is not bool for flag in (
                self.colors_fixed, self.scalar_fixed,
                self.refinement_changed)):
            raise TypeError("action-certificate flags must be booleans")

    def verifies(self) -> bool:
        return verify_action_certificate(self)


def monodromy_action_certificate(loop: OrderedLoop,
                                  state: RefinedState
                                  ) -> MonodromyActionCertificate:
    if not isinstance(loop, OrderedLoop) or not isinstance(state, RefinedState):
        raise TypeError("certificate inputs must be an OrderedLoop and state")
    lift = lift_ordered_loop(loop)
    after = monodromy_action(loop, state)
    projective = PSL2Element(artin_homology_matrix(3, lift.word))
    return MonodromyActionCertificate(
        loop=loop,
        before=state,
        after=after,
        affine_lift=lift.word,
        projective_matrix=projective.key,
        colors_fixed=(after.colors == state.colors),
        scalar_fixed=(sp.expand(after.scalar_phi - state.scalar_phi) == 0),
        refinement_changed=(after.slope != state.slope),
    )


def verify_action_certificate(certificate: MonodromyActionCertificate) -> bool:
    if not isinstance(certificate, MonodromyActionCertificate):
        raise TypeError("expected a MonodromyActionCertificate")
    expected = monodromy_action_certificate(certificate.loop,
                                             certificate.before)
    return certificate == expected and certificate.colors_fixed and certificate.scalar_fixed


def equal_phi_separator() -> MonodromyActionCertificate:
    initial = RefinedState(("a", "b", "c", "d"), PrimitiveSlope(0, 1))
    certificate = monodromy_action_certificate(zero_loop(), initial)
    if not certificate.refinement_changed:
        raise AssertionError("the selected monodromy separator became trivial")
    return certificate


def alternate_frame_transport(loop: OrderedLoop,
                              frame_braid: Sequence[ArtinLetter]
                              ) -> tuple[ArtinWord, PSL2Element]:
    """Conjugate an ordered lift after changing the framed finite ordering."""

    if not isinstance(loop, OrderedLoop):
        raise TypeError("alternate-frame transport needs an OrderedLoop")
    change = strict_artin_word(3, frame_braid)
    lift = lift_ordered_loop(loop).word
    conjugated = change + lift + inverse_artin_word(3, change)
    if not is_pure_braid(3, conjugated):
        raise AssertionError("conjugating a pure loop should remain pure")
    return conjugated, PSL2Element(artin_homology_matrix(3, conjugated))
