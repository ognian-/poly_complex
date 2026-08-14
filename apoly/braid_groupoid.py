"""Colored braid action groupoids and a typed braided-PROP fragment.

This module is the Work-45 correction to the historical generatorwise
``B_n -> B_{n-1}`` reindexing prototypes.  It has three deliberately separate
layers.

``ColoredBraidMorphism``
    A morphism in the action groupoid ``O_alpha // B_n``.  Every braid word
    stays in one fixed braid group.  Equality uses Sage's Garside normal form;
    source and target words are checked rather than inferred after an unsafe
    change of arity.

``Diagram``
    Typed strict-monoidal syntax with objects the natural numbers and explicit
    generators ``mu_plus, mu_times, delta, epsilon, antipode, crossing,
    theta``.  Arity change happens only by composing these nodes.  The module
    does *not* claim a word problem or a universal presentation for a braided
    Frobenius PROP.

``cartesian_evaluate``
    A declared semantic functor into the polynomial-map Lawvere theory,
    ``Hom(n,m) = Z[x_0,...,x_{n-1}]^m``.  The syntax has no nullary
    ``0 -> 1`` constants, so its quotient by the evaluator's kernel is only
    the generated nonunital image, not the whole Lawvere theory.  In that
    image the crossing is the swap, ``delta`` is the diagonal, ``epsilon`` is
    deletion, the antipode is additive negation, and the twist is forgotten.
    Thus it is a precise augmentation, not a claim that genuine braiding is
    cartesian.

The final section computes the Alexander polynomial of an oriented braid
closure from Sage's *reduced Burau representation* using exactly

    ((1-t)/(1-t^n)) det(I - Burau_reduced(beta)).

The result is normalized only up to the standard Laurent units ``+/- t^k``.
Writhe is separately exposed as an invariant of a braid element (and framed
closure); it is intentionally not called an invariant of an unframed closure.
"""

from __future__ import annotations

import itertools
import math
from collections import Counter
from dataclasses import dataclass
from typing import Iterable, Mapping, Sequence

import sympy as sp

from .braid import artin_to_sage, block_sum, braid_nf_key


ArtinLetter = tuple[int, int]
ArtinWord = tuple[ArtinLetter, ...]
ColorWord = tuple[str, ...]
MonomialKey = tuple[tuple[str, int], ...]


__all__ = [
    "ArtinLetter", "ArtinWord", "ColorWord", "MonomialKey",
    "ColorContent", "ColoredBraidMorphism", "StabilizerCertificate",
    "validate_artin_word", "strand_order", "apply_braid_to_word",
    "braid_writhe", "is_pure_braid", "permutation_lift",
    "transport_braid", "verify_action_groupoid_transitivity",
    "young_subgroup_orders", "is_young_permutation",
    "stabilizer_exact_sequence_certificate", "exhaustive_young_checks",
    "pure_linking_vector", "historical_arity_counterexample",
    "DecoratedFace", "GroupoidAlgebraElement", "refined_phi",
    "equal_phi_linking_fixture",
    "Diagram", "TypedEquation", "identity", "mu_plus", "mu_times",
    "delta", "epsilon", "antipode", "crossing", "theta",
    "tensor", "compose", "embedded_crossing", "fixed_braid_diagram",
    "fold_multiplication", "cartesian_evaluate", "evaluate_colored",
    "typed_equations", "equation_policy",
    "alexander_closure", "alexander_unit_key", "laurent_unit_equivalent",
    "markov_stabilize", "conjugate_word",
]


# ---------------------------------------------------------------------------
# Fixed-arity braid action and the colored action groupoid
# ---------------------------------------------------------------------------


def validate_artin_word(n: int, word: Sequence[ArtinLetter]) -> ArtinWord:
    """Return a canonical tuple after checking a word really lies in ``B_n``."""

    if n < 0:
        raise ValueError("braid arity must be nonnegative")
    out: list[ArtinLetter] = []
    for letter in word:
        if len(letter) != 2:
            raise ValueError(f"bad Artin letter {letter!r}")
        i, sign = int(letter[0]), int(letter[1])
        if sign not in (-1, 1):
            raise ValueError("Artin exponents must be single letters with sign +/-1")
        if not (0 <= i < n - 1):
            raise ValueError(f"bad Artin index {i} for B_{n}")
        out.append((i, sign))
    return tuple(out)


def strand_order(n: int, word: Sequence[ArtinLetter]) -> tuple[int, ...]:
    """Initial strand labels in their final left-to-right order.

    Both ``sigma_i`` and its inverse induce the adjacent transposition at the
    permutation level.  This convention is exactly the sequential right
    action used by :func:`apply_braid_to_word`.
    """

    braid = validate_artin_word(n, word)
    order = list(range(n))
    for i, _sign in braid:
        order[i], order[i + 1] = order[i + 1], order[i]
    return tuple(order)


def apply_braid_to_word(source: Sequence[str],
                        word: Sequence[ArtinLetter]) -> ColorWord:
    """Apply the permutation underlying a fixed-arity braid to a color word."""

    src = tuple(str(x) for x in source)
    order = strand_order(len(src), word)
    return tuple(src[i] for i in order)


def braid_writhe(word: Sequence[ArtinLetter]) -> int:
    """Exponent sum, invariant of a braid element and of braid conjugacy.

    It is an invariant of the corresponding framed braid closure.  It changes
    by ``+/-1`` under Markov stabilization and therefore is *not* an invariant
    of an unframed oriented link.
    """

    return sum(int(sign) for _i, sign in word)


def is_pure_braid(n: int, word: Sequence[ArtinLetter]) -> bool:
    """Whether the braid has identity permutation."""

    return strand_order(n, word) == tuple(range(n))


@dataclass(frozen=True, order=True)
class ColorContent:
    """A finite exponent/color vector ``alpha`` with positive entries."""

    entries: tuple[tuple[str, int], ...]

    def __post_init__(self) -> None:
        normalized = tuple(sorted((str(c), int(a)) for c, a in self.entries))
        if normalized != self.entries:
            raise ValueError("content entries must be sorted canonically")
        if any(not color or multiplicity <= 0
               for color, multiplicity in normalized):
            raise ValueError("colors must be nonempty and multiplicities positive")
        if len({color for color, _ in normalized}) != len(normalized):
            raise ValueError("a color may occur only once in a content vector")

    @classmethod
    def from_mapping(cls, multiplicities: Mapping[str, int]) -> "ColorContent":
        return cls(tuple(sorted((str(c), int(a))
                                for c, a in multiplicities.items())))

    @classmethod
    def from_word(cls, word: Sequence[str]) -> "ColorContent":
        counts = Counter(str(x) for x in word)
        if not counts:
            return cls(())
        return cls.from_mapping(counts)

    @property
    def arity(self) -> int:
        return sum(multiplicity for _color, multiplicity in self.entries)

    @property
    def base_word(self) -> ColorWord:
        return tuple(color for color, multiplicity in self.entries
                     for _ in range(multiplicity))

    @property
    def monomial_key(self) -> MonomialKey:
        return self.entries

    @property
    def orbit_size(self) -> int:
        answer = math.factorial(self.arity)
        for _color, multiplicity in self.entries:
            answer //= math.factorial(multiplicity)
        return answer

    def orbit(self) -> tuple[ColorWord, ...]:
        """The full finite orbit ``O_alpha`` in lexicographic order."""

        return tuple(sorted(set(itertools.permutations(self.base_word))))


@dataclass(frozen=True, eq=False)
class ColoredBraidMorphism:
    """A checked arrow ``source --beta--> target`` in ``O_alpha // B_n``.

    The representative ``word`` and its Garside key both live in exactly
    ``B_n``, where ``n=len(source)=len(target)``.  No strand is deleted,
    merged, inserted, or reindexed in this object.
    """

    source: ColorWord
    target: ColorWord
    word: ArtinWord

    def __post_init__(self) -> None:
        src = tuple(str(x) for x in self.source)
        tgt = tuple(str(x) for x in self.target)
        braid = validate_artin_word(len(src), self.word)
        object.__setattr__(self, "source", src)
        object.__setattr__(self, "target", tgt)
        object.__setattr__(self, "word", braid)
        if len(src) != len(tgt):
            raise ValueError("source and target arities differ")
        if Counter(src) != Counter(tgt):
            raise ValueError("source and target have different color content")
        actual = apply_braid_to_word(src, braid)
        if actual != tgt:
            raise ValueError(f"declared target {tgt} is not braid target {actual}")

    @classmethod
    def from_word(cls, source: Sequence[str],
                  word: Sequence[ArtinLetter]) -> "ColoredBraidMorphism":
        src = tuple(str(x) for x in source)
        braid = validate_artin_word(len(src), word)
        return cls(src, apply_braid_to_word(src, braid), braid)

    @classmethod
    def identity(cls, source: Sequence[str]) -> "ColoredBraidMorphism":
        return cls.from_word(source, ())

    @property
    def arity(self) -> int:
        return len(self.source)

    @property
    def content(self) -> ColorContent:
        return ColorContent.from_word(self.source)

    @property
    def garside_key(self) -> tuple:
        return braid_nf_key(self.arity, self.word)

    @property
    def key(self) -> tuple:
        return (self.source, self.target, self.garside_key)

    def __eq__(self, other: object) -> bool:
        """Semantic equality in the action groupoid, not raw-word equality."""

        if not isinstance(other, ColoredBraidMorphism):
            return NotImplemented
        return self.key == other.key

    def __hash__(self) -> int:
        return hash(self.key)

    @property
    def is_isotropy(self) -> bool:
        return self.source == self.target

    def then(self, other: "ColoredBraidMorphism") -> "ColoredBraidMorphism":
        """Path-order composition: first ``self``, then ``other``."""

        if self.target != other.source:
            raise ValueError("colored braid morphisms are not composable")
        return ColoredBraidMorphism.from_word(self.source,
                                              self.word + other.word)

    def inverse(self) -> "ColoredBraidMorphism":
        inverse_word = tuple((i, -sign) for i, sign in reversed(self.word))
        return ColoredBraidMorphism.from_word(self.target, inverse_word)

    def tensor(self, other: "ColoredBraidMorphism") -> "ColoredBraidMorphism":
        """External block tensor, an arrow on the concatenated color word.

        Unlike the historical merge/delete maps, this moves from ``B_n`` and
        ``B_m`` to ``B_{n+m}`` by the standard injective block sum and never
        loses a strand.
        """

        return ColoredBraidMorphism.from_word(
            self.source + other.source,
            block_sum(self.word, other.word, self.arity),
        )


def permutation_lift(order: Sequence[int]) -> ArtinWord:
    """A positive adjacent-transposition braid lifting a permutation.

    ``order`` lists initial strand indices in desired final left-to-right
    order.  The bubble construction proves surjectivity ``B_n -> S_n``.
    """

    desired = tuple(int(i) for i in order)
    n = len(desired)
    if sorted(desired) != list(range(n)):
        raise ValueError("not a permutation of range(n)")
    current = list(range(n))
    braid: list[ArtinLetter] = []
    for position, wanted in enumerate(desired):
        location = current.index(wanted, position)
        while location > position:
            braid.append((location - 1, 1))
            current[location - 1], current[location] = (
                current[location], current[location - 1])
            location -= 1
    if tuple(current) != desired:
        raise AssertionError("internal permutation lift failure")
    return tuple(braid)


def transport_braid(source: Sequence[str],
                    target: Sequence[str]) -> ColoredBraidMorphism:
    """Construct an arrow between any two words with the same content.

    At each target position the leftmost required color is bubbled left.  The
    unmatched suffix strictly shrinks, so the algorithm terminates and proves
    transitivity of ``O_alpha // B_n`` for every finite ``alpha``.
    """

    src = tuple(str(x) for x in source)
    tgt = tuple(str(x) for x in target)
    if Counter(src) != Counter(tgt):
        raise ValueError("words do not belong to the same color orbit")
    current = list(src)
    braid: list[ArtinLetter] = []
    for position, wanted in enumerate(tgt):
        location = current.index(wanted, position)
        while location > position:
            braid.append((location - 1, 1))
            current[location - 1], current[location] = (
                current[location], current[location - 1])
            location -= 1
    return ColoredBraidMorphism(src, tgt, tuple(braid))


def verify_action_groupoid_transitivity(content: ColorContent) -> dict[str, int | bool]:
    """Exhaustively check the constructive arrows on the finite object orbit."""

    orbit = content.orbit()
    checked = 0
    for source in orbit:
        for target in orbit:
            arrow = transport_braid(source, target)
            if arrow.source != source or arrow.target != target:
                return {"objects": len(orbit), "arrows_checked": checked,
                        "transitive": False}
            checked += 1
    return {"objects": len(orbit), "arrows_checked": checked,
            "transitive": True}


def is_young_permutation(content: ColorContent,
                         order: Sequence[int]) -> bool:
    """Membership in the Young subgroup preserving the base-word blocks."""

    desired = tuple(int(i) for i in order)
    if sorted(desired) != list(range(content.arity)):
        return False
    base = content.base_word
    return all(base[desired[position]] == base[position]
               for position in range(content.arity))


def young_subgroup_orders(content: ColorContent) -> tuple[tuple[int, ...], ...]:
    """All permutation images in ``prod_c S_{alpha_c}`` (finite quotient)."""

    return tuple(order for order in itertools.permutations(range(content.arity))
                 if is_young_permutation(content, order))


@dataclass(frozen=True)
class StabilizerCertificate:
    """Finite permutation certificate for the standard stabilizer theorem.

    The infinite-group statement does not depend on finite search:

    ``B_alpha`` is *defined* as the inverse image of the Young subgroup ``H``
    under the surjection ``pi:B_n->S_n``.  Hence the restricted kernel is
    ``ker(pi)=P_n``.  Every ``h in H`` has the adjacent-transposition lift
    returned by :func:`permutation_lift`, and that lift lies in ``B_alpha``;
    the restricted image is therefore all of ``H``.  This proves

    ``1 -> P_n -> B_alpha -> prod_c S_{alpha_c} -> 1``.

    The fields below exhaustively certify the finite permutation statements.
    """

    content: ColorContent
    symmetric_order: int
    young_order: int
    orbit_order: int
    all_preimage_checks: bool
    all_young_lifts_checked: bool
    kernel_is_pure_by_definition: bool
    special_case: str


def stabilizer_exact_sequence_certificate(content: ColorContent
                                           ) -> StabilizerCertificate:
    n = content.arity
    base = content.base_word
    all_preimage = True
    young_lifts = True
    young_count = 0
    for order in itertools.permutations(range(n)):
        in_young = is_young_permutation(content, order)
        lift = permutation_lift(order)
        fixes_base = apply_braid_to_word(base, lift) == base
        all_preimage = all_preimage and (in_young == fixes_base)
        if in_young:
            young_count += 1
            young_lifts = young_lifts and fixes_base
    expected_young = math.prod(math.factorial(a) for _c, a in content.entries)
    if young_count != expected_young:
        raise AssertionError("Young subgroup order mismatch")
    if len(content.entries) <= 1:
        special = "monochromatic: B_alpha = B_n"
    elif all(a == 1 for _c, a in content.entries):
        special = "all distinct: B_alpha = P_n"
    else:
        special = "mixed: colored braid stabilizer"
    return StabilizerCertificate(
        content=content,
        symmetric_order=math.factorial(n),
        young_order=young_count,
        orbit_order=content.orbit_size,
        all_preimage_checks=all_preimage,
        all_young_lifts_checked=young_lifts,
        kernel_is_pure_by_definition=True,
        special_case=special,
    )


def _compositions(total: int) -> Iterable[tuple[int, ...]]:
    if total == 0:
        yield ()
        return
    for first in range(1, total + 1):
        if first == total:
            yield (first,)
        else:
            for tail in _compositions(total - first):
                yield (first,) + tail


def exhaustive_young_checks(max_arity: int = 5) -> dict[str, int | bool]:
    """Check every ordered positive multiplicity vector through ``max_arity``."""

    if max_arity < 1:
        raise ValueError("max_arity must be positive")
    vectors = 0
    permutations = 0
    for n in range(1, max_arity + 1):
        for multiplicities in _compositions(n):
            content = ColorContent(tuple((f"c{i}", a)
                                         for i, a in enumerate(multiplicities)))
            certificate = stabilizer_exact_sequence_certificate(content)
            vectors += 1
            permutations += certificate.symmetric_order
            if not (certificate.all_preimage_checks
                    and certificate.all_young_lifts_checked
                    and certificate.young_order * certificate.orbit_order
                    == certificate.symmetric_order):
                return {"vectors": vectors, "permutations": permutations,
                        "all_pass": False}
    return {"vectors": vectors, "permutations": permutations,
            "all_pass": True}


# ---------------------------------------------------------------------------
# Pure-braid linking and a groupoid-algebra lift of the scalar signature
# ---------------------------------------------------------------------------


def pure_linking_vector(n: int, word: Sequence[ArtinLetter]
                        ) -> tuple[int, ...]:
    """Pairwise linking vector of a pure braid in lexicographic pair order.

    Track the *initial strand identities* at each crossing.  Reidemeister-II
    cancellation contributes opposite signs to the same pair; far commuting
    generators only reorder independent contributions; and the two sides of
    Yang--Baxter contribute the same three signed strand-pair crossings.
    Thus the signed crossing counts descend to the braid group.  For a pure
    braid every pair count is even, and half that count is the oriented
    linking number of the corresponding two components of the closure.
    """

    braid = validate_artin_word(n, word)
    if not is_pure_braid(n, braid):
        raise ValueError("pairwise pure-braid linking requires identity permutation")
    order = list(range(n))
    crossing_counts = {(i, j): 0 for i in range(n) for j in range(i + 1, n)}
    for position, sign in braid:
        left, right = order[position], order[position + 1]
        pair = tuple(sorted((left, right)))
        crossing_counts[pair] += sign
        order[position], order[position + 1] = right, left
    if any(value % 2 for value in crossing_counts.values()):
        raise AssertionError("pure braid has an odd pair-crossing count")
    return tuple(crossing_counts[pair] // 2 for pair in sorted(crossing_counts))


def historical_arity_counterexample() -> dict[str, object]:
    """The preserved negative control against generatorwise merge/deletion.

    The two input words are equal in ``B_3`` by Yang--Baxter.  The historical
    merge-at-zero spelling deletes every ``sigma_0`` and shifts ``sigma_1`` to
    ``sigma_0``; its outputs are ``sigma_0`` and ``sigma_0^2`` in ``B_2``.
    Their Garside keys differ, so no such generatorwise rule descends to braid
    elements.
    """

    lhs: ArtinWord = ((0, 1), (1, 1), (0, 1))
    rhs: ArtinWord = ((1, 1), (0, 1), (1, 1))

    def unsafe_merge_zero(braid: ArtinWord) -> ArtinWord:
        return tuple((i - 1, sign) for i, sign in braid if i != 0)

    lhs_image = unsafe_merge_zero(lhs)
    rhs_image = unsafe_merge_zero(rhs)
    return {
        "input_equal": braid_nf_key(3, lhs) == braid_nf_key(3, rhs),
        "lhs_image": lhs_image,
        "rhs_image": rhs_image,
        "output_equal": (braid_nf_key(2, lhs_image)
                         == braid_nf_key(2, rhs_image)),
    }


@dataclass(frozen=True)
class DecoratedFace:
    """One signed scalar-face contribution decorated by a groupoid arrow."""

    label: str
    coefficient: int
    morphism: ColoredBraidMorphism

    def __post_init__(self) -> None:
        if not isinstance(self.coefficient, int):
            raise TypeError("face coefficient must be an integer")


class GroupoidAlgebraElement:
    """A finite integral linear combination of colored-groupoid arrows.

    ``*`` uses path order (first the left arrow, then the right one), and
    noncomposable pairs contribute zero, as in a groupoid algebra.  The
    coefficientwise forgetting map sends every arrow of content ``alpha`` to
    ``X^alpha``.  That map is linear but is *not* multiplicative for internal
    groupoid composition: composing two arrows does not double their content.

    :meth:`tensor` is the separate external block tensor.  It concatenates
    color words and block-sums braids, hence adds exponent vectors; the scalar
    forgetting map is multiplicative for this monoidal product.
    """

    def __init__(self, terms: Iterable[tuple[int, ColoredBraidMorphism]] = ()):
        bucket: dict[tuple, tuple[ColoredBraidMorphism, int]] = {}
        for coefficient, morphism in terms:
            coefficient = int(coefficient)
            if not coefficient:
                continue
            key = morphism.key
            old = bucket.get(key)
            total = coefficient + (old[1] if old else 0)
            if total:
                bucket[key] = (old[0] if old else morphism, total)
            else:
                bucket.pop(key, None)
        self._bucket = bucket

    @property
    def terms(self) -> tuple[tuple[int, ColoredBraidMorphism], ...]:
        return tuple((coefficient, morphism)
                     for _key, (morphism, coefficient)
                     in sorted(self._bucket.items()))

    @property
    def key(self) -> tuple:
        return tuple((morphism.key, coefficient)
                     for coefficient, morphism in self.terms)

    def __add__(self, other: "GroupoidAlgebraElement"
                ) -> "GroupoidAlgebraElement":
        return GroupoidAlgebraElement(self.terms + other.terms)

    def __neg__(self) -> "GroupoidAlgebraElement":
        return GroupoidAlgebraElement((-coefficient, morphism)
                                      for coefficient, morphism in self.terms)

    def __sub__(self, other: "GroupoidAlgebraElement"
                ) -> "GroupoidAlgebraElement":
        return self + (-other)

    def __mul__(self, other: "GroupoidAlgebraElement"
                ) -> "GroupoidAlgebraElement":
        products: list[tuple[int, ColoredBraidMorphism]] = []
        for left_coefficient, left in self.terms:
            for right_coefficient, right in other.terms:
                if left.target == right.source:
                    products.append((left_coefficient * right_coefficient,
                                     left.then(right)))
        return GroupoidAlgebraElement(products)

    def tensor(self, other: "GroupoidAlgebraElement"
               ) -> "GroupoidAlgebraElement":
        """External monoidal product, for which scalar forgetting is a ring map."""

        return GroupoidAlgebraElement(
            (left_coefficient * right_coefficient, left.tensor(right))
            for left_coefficient, left in self.terms
            for right_coefficient, right in other.terms
        )

    def augmentation_signature(self) -> dict[MonomialKey, int]:
        """Linear scalar forgetting, multiplicative under :meth:`tensor`."""

        signature: dict[MonomialKey, int] = {}
        for coefficient, morphism in self.terms:
            alpha = morphism.content.monomial_key
            signature[alpha] = signature.get(alpha, 0) + coefficient
        return {alpha: coefficient for alpha, coefficient in signature.items()
                if coefficient}

    def augmentation_expression(self) -> sp.Expr:
        """The scalar polynomial after forgetting every groupoid arrow.

        This is additive and respects the external block tensor.  It is not
        asserted to respect internal path composition.
        """

        value = sp.Integer(0)
        for alpha, coefficient in self.augmentation_signature().items():
            monomial = sp.Integer(1)
            for color, exponent in alpha:
                monomial *= sp.Symbol(color) ** exponent
            value += coefficient * monomial
        return sp.expand(value)


def refined_phi(faces: Iterable[DecoratedFace]) -> GroupoidAlgebraElement:
    """The finite decorated-face lift ``sum_F epsilon_F [beta_F] X^alpha_F``."""

    return GroupoidAlgebraElement((face.coefficient, face.morphism)
                                  for face in faces)


def equal_phi_linking_fixture() -> dict[str, object]:
    """Two one-face presentations with scalar value ``x^2*y``.

    The first decoration is the identity pure braid; the second is
    ``sigma_0^2``.  They have distinct groupoid-algebra keys and pure linking
    vectors ``(0,0,0)`` and ``(1,0,0)``.  The separator is an invariant of the
    based pure-braid element and of its oriented three-component closure.
    """

    source = ("x", "x", "y")
    trivial = ColoredBraidMorphism.from_word(source, ())
    linked = ColoredBraidMorphism.from_word(source, ((0, 1), (0, 1)))
    left = refined_phi((DecoratedFace("plain", 1, trivial),))
    right = refined_phi((DecoratedFace("linked", 1, linked),))
    return {
        "left": left,
        "right": right,
        "scalar": left.augmentation_expression(),
        "equal_scalar": (left.augmentation_signature()
                         == right.augmentation_signature()),
        "distinct_refinement": left.key != right.key,
        "left_linking": pure_linking_vector(3, trivial.word),
        "right_linking": pure_linking_vector(3, linked.word),
    }


# ---------------------------------------------------------------------------
# Typed strict-monoidal diagrams and the cartesian polynomial quotient
# ---------------------------------------------------------------------------


_GENERATOR_TYPES: dict[str, tuple[int, int]] = {
    "mu_plus": (2, 1),
    "mu_times": (2, 1),
    "delta": (1, 2),
    "epsilon": (1, 0),
    "antipode": (1, 1),
    "crossing": (2, 2),
    "theta": (1, 1),
}


@dataclass(frozen=True)
class Diagram:
    """A typed expression with natural-number objects and strict tensor.

    ``compose`` and ``tensor`` flatten association and remove the appropriate
    strict units.  General diagram equality is syntactic; explicitly declared
    braid or cartesian quotients are supplied separately below.
    """

    kind: str
    dom: int
    cod: int
    children: tuple["Diagram", ...] = ()
    data: tuple[object, ...] = ()

    def __post_init__(self) -> None:
        if type(self.dom) is not int or type(self.cod) is not int:
            raise TypeError("diagram arities must be exact integers")
        if self.dom < 0 or self.cod < 0:
            raise ValueError("diagram arities must be nonnegative")
        allowed = {"id", "tensor", "compose"} | set(_GENERATOR_TYPES)
        if self.kind not in allowed:
            raise ValueError(f"unknown diagram kind {self.kind!r}")
        if not isinstance(self.children, tuple) or not isinstance(self.data, tuple):
            raise TypeError("diagram children and data must be tuples")
        if any(not isinstance(child, Diagram) for child in self.children):
            raise TypeError("every diagram child must itself be a Diagram")

        if self.kind == "id":
            if self.dom != self.cod:
                raise ValueError("identity must have equal source and target")
            if self.children or self.data:
                raise ValueError("identity has no children or generator data")
            return

        if self.kind in _GENERATOR_TYPES:
            expected = _GENERATOR_TYPES[self.kind]
            if (self.dom, self.cod) != expected:
                raise ValueError(f"bad type for {self.kind}: expected {expected}")
            if self.children:
                raise ValueError(f"generator {self.kind} cannot have children")
        if self.kind == "crossing":
            if (len(self.data) != 1 or type(self.data[0]) is not int
                    or self.data[0] not in (-1, 1)):
                raise ValueError("crossing sign must be +/-1")
        elif self.kind in _GENERATOR_TYPES:
            if self.data:
                raise ValueError(f"generator {self.kind} has no auxiliary data")
        elif self.kind == "tensor":
            if self.data:
                raise ValueError("tensor has no auxiliary data")
            if len(self.children) < 2:
                raise ValueError("normalized tensor needs at least two children")
            if any(child.kind == "tensor" for child in self.children):
                raise ValueError("normalized tensor children must be flattened")
            if any(child.kind == "id" and child.dom == 0
                   for child in self.children):
                raise ValueError("normalized tensor cannot retain the arity-zero unit")
            if any(left.kind == right.kind == "id"
                   for left, right in zip(self.children, self.children[1:])):
                raise ValueError("normalized tensor must merge adjacent identities")
            expected = (sum(child.dom for child in self.children),
                        sum(child.cod for child in self.children))
            if (self.dom, self.cod) != expected:
                raise ValueError(
                    f"tensor boundary {(self.dom, self.cod)} != child sum {expected}")
        elif self.kind == "compose":
            if self.data:
                raise ValueError("composition has no auxiliary data")
            if len(self.children) < 2:
                raise ValueError("normalized composition needs at least two children")
            if any(child.kind == "compose" for child in self.children):
                raise ValueError("normalized composition children must be flattened")
            if any(child.kind == "id" for child in self.children):
                raise ValueError("normalized composition cannot retain identities")
            for left, right in zip(self.children, self.children[1:]):
                if left.cod != right.dom:
                    raise ValueError(
                        f"composition child mismatch {left.dom}->{left.cod} then "
                        f"{right.dom}->{right.cod}")
            expected = (self.children[0].dom, self.children[-1].cod)
            if (self.dom, self.cod) != expected:
                raise ValueError(
                    f"composition boundary {(self.dom, self.cod)} != endpoints {expected}")

    def then(self, other: "Diagram") -> "Diagram":
        return compose(self, other)

    def tensor(self, other: "Diagram") -> "Diagram":
        return tensor(self, other)


def identity(arity: int) -> Diagram:
    return Diagram("id", arity, arity)


def _generator(name: str, data: tuple[object, ...] = ()) -> Diagram:
    dom, cod = _GENERATOR_TYPES[name]
    return Diagram(name, dom, cod, (), data)


def mu_plus() -> Diagram:
    return _generator("mu_plus")


def mu_times() -> Diagram:
    return _generator("mu_times")


def delta() -> Diagram:
    return _generator("delta")


def epsilon() -> Diagram:
    return _generator("epsilon")


def antipode() -> Diagram:
    return _generator("antipode")


def crossing(sign: int = 1) -> Diagram:
    return _generator("crossing", (sign,))


def theta() -> Diagram:
    return _generator("theta")


def tensor(*diagrams: Diagram) -> Diagram:
    """Strict tensor: flatten association and identify the arity-zero unit."""

    flat: list[Diagram] = []
    for diagram in diagrams:
        if not isinstance(diagram, Diagram):
            raise TypeError("tensor arguments must be diagrams")
        if diagram.kind == "tensor":
            flat.extend(diagram.children)
        elif diagram.kind == "id" and diagram.dom == 0:
            continue
        else:
            flat.append(diagram)
    if not flat:
        return identity(0)
    # id_a tensor id_b = id_{a+b}; merge adjacent identity blocks so strict
    # associativity gives the same syntax key under every parenthesization.
    compressed: list[Diagram] = []
    for diagram in flat:
        if (compressed and compressed[-1].kind == "id"
                and diagram.kind == "id"):
            compressed[-1] = identity(compressed[-1].dom + diagram.dom)
        else:
            compressed.append(diagram)
    if len(compressed) == 1:
        return compressed[0]
    return Diagram("tensor", sum(d.dom for d in compressed),
                   sum(d.cod for d in compressed), tuple(compressed))


def compose(*diagrams: Diagram) -> Diagram:
    """Path-order composition with strict category units and type checking."""

    if not diagrams:
        raise ValueError("compose needs at least one diagram")
    expanded: list[Diagram] = []
    for diagram in diagrams:
        if not isinstance(diagram, Diagram):
            raise TypeError("compose arguments must be diagrams")
        if diagram.kind == "compose":
            expanded.extend(diagram.children)
        else:
            expanded.append(diagram)
    for left, right in zip(expanded, expanded[1:]):
        if left.cod != right.dom:
            raise ValueError(
                f"cannot compose {left.dom}->{left.cod} then "
                f"{right.dom}->{right.cod}")
    dom, cod = expanded[0].dom, expanded[-1].cod
    nonidentity = [d for d in expanded if d.kind != "id"]
    if not nonidentity:
        if dom != cod:
            raise AssertionError("identity-only composition changed arity")
        return identity(dom)
    if len(nonidentity) == 1:
        only = nonidentity[0]
        if only.dom != dom or only.cod != cod:
            # This can only arise from ill-typed identities, caught above.
            raise AssertionError("identity removal changed diagram type")
        return only
    return Diagram("compose", dom, cod, tuple(nonidentity))


def embedded_crossing(arity: int, position: int, sign: int = 1) -> Diagram:
    """``id_position tensor c^sign tensor id`` as an ``arity -> arity`` node."""

    if not (0 <= position < arity - 1):
        raise ValueError("crossing position outside the object arity")
    return tensor(identity(position), crossing(sign),
                  identity(arity - position - 2))


def fixed_braid_diagram(arity: int, word: Sequence[ArtinLetter]) -> Diagram:
    """Represent a fixed-arity braid word as a typed ``arity -> arity`` diagram."""

    braid = validate_artin_word(arity, word)
    pieces = [identity(arity)]
    pieces.extend(embedded_crossing(arity, i, sign) for i, sign in braid)
    return compose(*pieces)


def fold_multiplication(arity: int, operation: str = "times") -> Diagram:
    """Left-associated ``mu`` tree ``arity -> 1`` without changing braid data."""

    if arity < 1:
        raise ValueError("this fragment has no nullary ring-unit generator")
    mu = mu_times if operation == "times" else mu_plus if operation == "plus" else None
    if mu is None:
        raise ValueError("operation must be 'times' or 'plus'")
    result = identity(1)
    for _ in range(arity - 1):
        result = compose(tensor(result, identity(1)), mu())
    return result


def _cartesian_eval(diagram: Diagram,
                    inputs: tuple[sp.Expr, ...]) -> tuple[sp.Expr, ...]:
    if len(inputs) != diagram.dom:
        raise ValueError("wrong number of inputs for diagram")
    kind = diagram.kind
    if kind == "id":
        return inputs
    if kind == "mu_plus":
        return (sp.expand(inputs[0] + inputs[1]),)
    if kind == "mu_times":
        return (sp.expand(inputs[0] * inputs[1]),)
    if kind == "delta":
        return (inputs[0], inputs[0])
    if kind == "epsilon":
        return ()
    if kind == "antipode":
        return (sp.expand(-inputs[0]),)
    if kind == "crossing":
        # Positive and inverse crossings have the same symmetric/cartesian
        # image.  Their distinction remains at the fixed-braid layer.
        return (inputs[1], inputs[0])
    if kind == "theta":
        # The cartesian scalar quotient forgets framing/twist.
        return inputs
    if kind == "tensor":
        result: list[sp.Expr] = []
        offset = 0
        for child in diagram.children:
            child_inputs = inputs[offset:offset + child.dom]
            result.extend(_cartesian_eval(child, child_inputs))
            offset += child.dom
        return tuple(result)
    if kind == "compose":
        state = inputs
        for child in diagram.children:
            state = _cartesian_eval(child, state)
        return state
    raise ValueError(f"unknown diagram kind {kind!r}")


def cartesian_evaluate(diagram: Diagram) -> tuple[sp.Expr, ...]:
    """Polynomial-map image in ``Z[x_0,...,x_{n-1}]^m``."""

    inputs = tuple(sp.Symbol(f"x{i}") for i in range(diagram.dom))
    return tuple(sp.expand(value) for value in _cartesian_eval(diagram, inputs))


def evaluate_colored(diagram: Diagram,
                     input_colors: Sequence[str]) -> tuple[sp.Expr, ...]:
    """Evaluate after identifying occurrence inputs carrying the same color."""

    colors = tuple(str(color) for color in input_colors)
    if len(colors) != diagram.dom:
        raise ValueError("one color is required for every input wire")
    values = tuple(sp.Symbol(color) for color in colors)
    return tuple(sp.expand(value) for value in _cartesian_eval(diagram, values))


@dataclass(frozen=True)
class TypedEquation:
    """A type-checked equation together with its explicitly declared scope."""

    name: str
    lhs: Diagram
    rhs: Diagram
    scope: str

    def __post_init__(self) -> None:
        if (self.lhs.dom, self.lhs.cod) != (self.rhs.dom, self.rhs.cod):
            raise ValueError(f"ill-typed equation {self.name!r}")

    @property
    def type(self) -> tuple[int, int]:
        return (self.lhs.dom, self.lhs.cod)

    def holds_in_cartesian_quotient(self) -> bool:
        return cartesian_evaluate(self.lhs) == cartesian_evaluate(self.rhs)


def _distributivity_equation() -> TypedEquation:
    # x*(y+z)
    lhs = compose(tensor(identity(1), mu_plus()), mu_times())
    # (x,y,z) -> (x,x,y,z) -> (x,y,x,z) -> (xy,xz) -> xy+xz
    rhs = compose(
        tensor(delta(), identity(2)),
        tensor(identity(1), crossing(), identity(1)),
        tensor(mu_times(), mu_times()),
        mu_plus(),
    )
    return TypedEquation("distributivity", lhs, rhs,
                         "cartesian commutative-ring quotient")


def typed_equations() -> tuple[TypedEquation, ...]:
    """The finite equation panel; every pair has mechanically equal types.

    Artin R-II/Yang--Baxter are imposed on fixed-arity braid pieces by Garside
    equality.  Ring, diagonal, counit, and distributivity equations are
    imposed only in the cartesian polynomial semantic quotient.  No special
    Frobenius, general ribbon-balancing, or categorical-universality equation
    is silently included.
    """

    c0 = embedded_crossing(3, 0)
    c1 = embedded_crossing(3, 1)
    equations = (
        TypedEquation("R-II", compose(crossing(), crossing(-1)), identity(2),
                      "fixed-arity braid quotient"),
        TypedEquation("Yang-Baxter", compose(c0, c1, c0),
                      compose(c1, c0, c1), "fixed-arity braid quotient"),
        TypedEquation("addition associativity",
                      compose(tensor(mu_plus(), identity(1)), mu_plus()),
                      compose(tensor(identity(1), mu_plus()), mu_plus()),
                      "cartesian commutative-ring quotient"),
        TypedEquation("addition commutativity", mu_plus(),
                      compose(crossing(), mu_plus()),
                      "cartesian commutative-ring quotient"),
        TypedEquation("multiplication associativity",
                      compose(tensor(mu_times(), identity(1)), mu_times()),
                      compose(tensor(identity(1), mu_times()), mu_times()),
                      "cartesian commutative-ring quotient"),
        TypedEquation("multiplication commutativity", mu_times(),
                      compose(crossing(), mu_times()),
                      "cartesian commutative-ring quotient"),
        TypedEquation("coassociativity",
                      compose(delta(), tensor(delta(), identity(1))),
                      compose(delta(), tensor(identity(1), delta())),
                      "cartesian diagonal quotient"),
        TypedEquation("left counit",
                      compose(delta(), tensor(epsilon(), identity(1))),
                      identity(1), "cartesian diagonal quotient"),
        TypedEquation("right counit",
                      compose(delta(), tensor(identity(1), epsilon())),
                      identity(1), "cartesian diagonal quotient"),
        TypedEquation("cocommutative diagonal", compose(delta(), crossing()),
                      delta(), "cartesian diagonal quotient"),
        TypedEquation("multiplicative diagonal compatibility",
                      compose(mu_times(), delta()),
                      compose(tensor(delta(), delta()),
                              tensor(identity(1), crossing(), identity(1)),
                              tensor(mu_times(), mu_times())),
                      "cartesian diagonal quotient"),
        _distributivity_equation(),
    )
    return equations


def equation_policy() -> dict[str, tuple[str, ...]]:
    """Machine-readable theorem boundary for the typed fragment."""

    return {
        "implemented_exactly": (
            "natural-number object arities",
            "typed tensor and path-order composition",
            "fixed-arity Artin/Garside braid equality",
            "cartesian polynomial-map evaluator",
        ),
        "cartesian_quotient": (
            "commutative ring associativity/commutativity/distributivity",
            "diagonal coassociativity/cocommutativity/counit",
            "crossing becomes the symmetric swap",
            "antipode becomes additive negation",
            "theta becomes identity",
        ),
        "represented_not_imposed": (
            "special Frobenius laws",
            "general bialgebra or Hopf presentations beyond the tested maps",
            "ribbon balancing and twist naturality",
            "a complete word problem for arbitrary typed diagrams",
            "categorical universality",
        ),
    }


# ---------------------------------------------------------------------------
# Reduced-Burau Alexander specialization and Markov checks
# ---------------------------------------------------------------------------


def alexander_closure(n: int, word: Sequence[ArtinLetter]):
    """Exact one-variable Alexander polynomial of the oriented braid closure.

    For ``n>=2`` this calls Sage's reduced Burau representation and evaluates

    ``((1-t)/(1-t^n))*det(I-rho_reduced(beta))``.

    The returned Laurent polynomial is not assigned an ad-hoc table value.
    The removable ``n=1`` case is the unknot and is returned as ``1``.  A
    split closure may return zero (for example the identity braid on at least
    two strands), which is retained rather than normalized away.
    """

    if n < 1:
        raise ValueError("an oriented braid closure needs at least one strand")
    braid = validate_artin_word(n, word)
    from sage.all import BraidGroup, LaurentPolynomialRing, ZZ, identity_matrix

    if n == 1:
        if braid:
            raise AssertionError("B_1 has no Artin generators")
        ring = LaurentPolynomialRing(ZZ, "t")
        return ring.one()

    group = BraidGroup(n)
    element = group.one()
    generators = group.gens()
    for i, sign in braid:
        element *= generators[i] ** sign
    burau = element.burau_matrix(reduced=True)
    ring = burau.base_ring()
    t = ring.gen()
    determinant = (identity_matrix(ring, n - 1) - burau).det()
    fraction = ((1 - t) * determinant) / (1 - t ** n)
    try:
        return ring(fraction)
    except (TypeError, ValueError) as error:
        raise ArithmeticError(
            "reduced-Burau closure expression did not simplify to a Laurent "
            "polynomial") from error


def alexander_unit_key(polynomial) -> tuple[tuple[int, int], ...]:
    """Canonical key modulo multiplication by a Laurent unit ``+/- t^k``."""

    if polynomial == 0:
        return ()
    coefficients = {int(exponent): int(coefficient)
                    for exponent, coefficient in polynomial.dict().items()
                    if coefficient}
    lowest = min(coefficients)
    sign = 1 if coefficients[lowest] > 0 else -1
    return tuple((exponent - lowest, sign * coefficients[exponent])
                 for exponent in sorted(coefficients))


def laurent_unit_equivalent(left, right) -> bool:
    """Equality up to precisely ``+/- t^k`` (with zero equivalent only to zero)."""

    return alexander_unit_key(left) == alexander_unit_key(right)


def markov_stabilize(n: int, word: Sequence[ArtinLetter], sign: int = 1
                     ) -> tuple[int, ArtinWord]:
    """Positive or negative Markov stabilization ``beta -> beta sigma_n^sign``."""

    braid = validate_artin_word(n, word)
    if n < 1 or sign not in (-1, 1):
        raise ValueError("Markov stabilization needs n>=1 and sign +/-1")
    return n + 1, braid + ((n - 1, sign),)


def conjugate_word(n: int, beta: Sequence[ArtinLetter],
                   gamma: Sequence[ArtinLetter]) -> ArtinWord:
    """The fixed-arity conjugate ``gamma beta gamma^{-1}``."""

    b = validate_artin_word(n, beta)
    g = validate_artin_word(n, gamma)
    inverse = tuple((i, -sign) for i, sign in reversed(g))
    return g + b + inverse
