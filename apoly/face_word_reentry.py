"""Work 130: face-word group completion and primary-line re-entry.

This module retains every semantic macroface as an oriented cyclic word of
exact :class:`AtomicLabel` keys, including faces containing zero labels.  The
nonnegative inventory ``kappa`` embeds into its integer group completion and
``collect`` applies the existing atomic-label polynomial semantics.

The construction is deliberately representational.  Negative group
coefficients are formal differences, not ``NEG_ONE``-labelled positive faces;
coefficient positivity is not carrier or collar realizability.  No generator,
move, path, geometric inverse, lift, carrier cell, or Work-97 status change is
constructed here.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, fields, is_dataclass, replace
from enum import Enum
import hashlib
import json
from pathlib import Path
from typing import Callable

import sympy as sp

from . import arithmetic_macroball as am
from . import kernel_falsifier as kf


__all__ = [
    "WORK130_IDENTIFIER",
    "FROZEN_SOURCE_PINS",
    "EXPECTED_CHILD_DIGESTS",
    "EXPECTED_REPORT_DIGEST",
    "MonomialKey",
    "ProjectPolynomial",
    "OrientedFaceWord",
    "PositiveFaceInventory",
    "FaceWordGroupElement",
    "PhiAdapterCertificate",
    "EndpointKernelCertificate",
    "FrozenPresentationComponentEvidence",
    "AdditiveHeapCertificate",
    "ScopeBoundaryCertificate",
    "Work130FaceWordReentryReport",
    "kappa",
    "group_complete",
    "collect",
    "additive_heap",
    "collect_is_homomorphism",
    "collect_equal_iff_difference_in_kernel",
    "certify_phi_adapter",
    "build_k0_semantic_sphere",
    "build_g_empty_semantic_sphere",
    "build_endpoint_kernel_certificate",
    "build_frozen_presentation_component_evidence",
    "build_additive_heap_certificate",
    "build_scope_boundary_certificate",
    "build_face_word_reentry_report",
    "verify_face_word_reentry_report",
    "self_check",
]


WORK130_IDENTIFIER = "Coh_poly/work130-face-word-reentry/v1"
IMMUTABLE_CAMPAIGN_ROOT = "94f3f619047176746d0155f31ec6dce429e13dbd"
FROZEN_WORK85_TOTAL_DIGEST = (
    "9c038e4f46702668735c22832a17e3d56844d2ab2ae570e46077dc1cd105eac8"
)

FROZEN_SOURCE_PINS: tuple[tuple[str, str], ...] = (
    (
        "apoly/arithmetic_macroball.py",
        "cfd4162f8990bf3f8c57e385f073a6e48d2d9c9025e108c4886f95cee938bd12",
    ),
    (
        "apoly/kernel_falsifier.py",
        "fb4398b21cdf67d4828e2b97754c5ee24df7e1774b701994be378e5a77b174c9",
    ),
    (
        "work-87.md",
        "087e440573d2e076f397f1eb53f4b97eb575b48103b08a4472739e8ed489ef96",
    ),
    (
        "work-97.md",
        "e7d8898210bc428bd68bb3ba734f73137e62d4865bc27eb6ee44f92339dedfd8",
    ),
    (
        "theory-1.md",
        "87573fa697987250ffe7065641a933a3baaee4960264a1dd927f3c77539fc612",
    ),
)

EXPECTED_CHILD_DIGESTS: tuple[str, ...] = (
    "fae847af828fc600aecd07d3f0f19deefd61e30e85ea26adf66539fcd12a08f4",
    "40061485f6d9368d28dae75453a086c32e258f9445f95f3b2757b328392e5019",
    "375ca5e3da160a7c17fdf522f3db98f9927b7bfc8c53615b2bece57085a382d8",
    "3c3f8f4c8268243c611836c62ba1d4b6530e9e7b730dd8d88496657b498fbc79",
    "008784a3f6d2076675462cc946255cd9b2384528dac05a4accb92f9c5b30b141",
    "f7bc81d55d9ae639a4eaf836e959913e19acb605da0e738a13621a25b1f32ad6",
    "95b8b2951d9e4ba15503757bd560953d844408da32fe4e50204fef011497b828",
)
EXPECTED_REPORT_DIGEST = (
    "c5611a9d568ff3db54a4e66ca67bdd5da9db66a60ba293a7f7a28305724840dc"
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
            "enum",
            f"{type(value).__module__}.{type(value).__qualname__}",
            _typed(value.value),
        ]
    if is_dataclass(value):
        return [
            "dataclass",
            f"{type(value).__module__}.{type(value).__qualname__}",
            [[field.name, _typed(getattr(value, field.name))] for field in fields(value)],
        ]
    if type(value) in (tuple, list):
        return [type(value).__name__, [_typed(item) for item in value]]
    if type(value) is dict:
        rows = [[_typed(key), _typed(item)] for key, item in value.items()]
        rows.sort(key=lambda row: json.dumps(row[0], sort_keys=True))
        return ["dict", rows]
    raise TypeError(f"unsupported canonical payload type: {type(value)!r}")


def _sha256(value: object) -> str:
    encoded = json.dumps(
        _typed(value), sort_keys=True, separators=(",", ":")
    ).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def _is_sha256(value: object) -> bool:
    return (
        type(value) is str
        and len(value) == 64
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
            and all(key in right and _exact(item, right[key])
                    for key, item in left.items())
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


def _seal_valid(value: object, expected_type: type) -> bool:
    return (
        type(value) is expected_type
        and _is_sha256(value.digest)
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


@dataclass(frozen=True, order=True, slots=True)
class MonomialKey:
    """A commutative project monomial keyed by atom code and exponent."""

    exponents: tuple[tuple[int, int], ...]

    def __post_init__(self) -> None:
        if (
            type(self.exponents) is not tuple
            or any(
                type(row) is not tuple
                or len(row) != 2
                or type(row[0]) is not int
                or row[0] < 0
                or type(row[1]) is not int
                or row[1] <= 0
                for row in self.exponents
            )
            or tuple(sorted(self.exponents)) != self.exponents
            or len({atom for atom, _ in self.exponents}) != len(self.exponents)
        ):
            raise ValueError("monomial exponents need unique sorted nonnegative atom keys")

    @classmethod
    def from_atoms(cls, atoms: tuple[int, ...]) -> "MonomialKey":
        if type(atoms) is not tuple or any(type(atom) is not int or atom < 0 for atom in atoms):
            raise TypeError("atoms need an immutable tuple of exact nonnegative codes")
        counts = Counter(atoms)
        return cls(tuple(sorted(counts.items())))


@dataclass(frozen=True, slots=True)
class ProjectPolynomial:
    """Canonical integer coefficients in the project's ``x_i`` convention."""

    coefficients: tuple[tuple[MonomialKey, int], ...]

    def __post_init__(self) -> None:
        if (
            type(self.coefficients) is not tuple
            or any(
                type(row) is not tuple
                or len(row) != 2
                or type(row[0]) is not MonomialKey
                or type(row[1]) is not int
                or row[1] == 0
                for row in self.coefficients
            )
            or tuple(sorted(self.coefficients, key=lambda row: row[0]))
            != self.coefficients
            or len({monomial for monomial, _ in self.coefficients})
            != len(self.coefficients)
        ):
            raise ValueError("polynomial coefficients need unique sorted nonzero integer rows")

    @classmethod
    def from_counter(cls, values: Counter[MonomialKey]) -> "ProjectPolynomial":
        return cls(tuple(sorted(
            ((monomial, coefficient) for monomial, coefficient in values.items()
             if coefficient),
            key=lambda row: row[0],
        )))

    @classmethod
    def zero(cls) -> "ProjectPolynomial":
        return cls(())

    def __add__(self, other: "ProjectPolynomial") -> "ProjectPolynomial":
        if type(other) is not ProjectPolynomial:
            return NotImplemented
        values: Counter[MonomialKey] = Counter(dict(self.coefficients))
        values.update(dict(other.coefficients))
        return ProjectPolynomial.from_counter(values)

    def negated(self) -> "ProjectPolynomial":
        return ProjectPolynomial(tuple(
            (monomial, -coefficient) for monomial, coefficient in self.coefficients
        ))

    def __sub__(self, other: "ProjectPolynomial") -> "ProjectPolynomial":
        if type(other) is not ProjectPolynomial:
            return NotImplemented
        return self + other.negated()

    def to_sympy(self) -> sp.Expr:
        total: sp.Expr = sp.Integer(0)
        for monomial, coefficient in self.coefficients:
            term: sp.Expr = sp.Integer(coefficient)
            for atom, exponent in monomial.exponents:
                term *= sp.Symbol(f"x_{atom + 1}", integer=True) ** exponent
            total += term
        return sp.expand(total)


def _minimal_label_rotation(labels: tuple[am.AtomicLabel, ...]) -> tuple[am.AtomicLabel, ...]:
    rotations = tuple(labels[index:] + labels[:index] for index in range(len(labels)))
    return min(rotations, key=lambda row: tuple(label.token() for label in row))


@dataclass(frozen=True, order=True, slots=True)
class OrientedFaceWord:
    """Atomic-label cyclic word modulo rotation only; reversal is not quotiented."""

    labels: tuple[am.AtomicLabel, ...]

    def __post_init__(self) -> None:
        if (
            type(self.labels) is not tuple
            or len(self.labels) < 3
            or any(type(label) is not am.AtomicLabel for label in self.labels)
        ):
            raise TypeError("face words need at least three exact AtomicLabel keys")
        object.__setattr__(self, "labels", _minimal_label_rotation(self.labels))

    @property
    def key(self) -> tuple[tuple[str, int | None], ...]:
        return tuple((label.kind.value, label.atom_code) for label in self.labels)

    @property
    def contains_zero(self) -> bool:
        return any(label.kind is am.LabelKind.ZERO for label in self.labels)

    def reversed_orientation(self) -> "OrientedFaceWord":
        return OrientedFaceWord(tuple(reversed(self.labels)))


@dataclass(frozen=True, slots=True)
class PositiveFaceInventory:
    """A nonnegative face multiset; zero-labelled faces remain present."""

    entries: tuple[tuple[OrientedFaceWord, int], ...]

    def __post_init__(self) -> None:
        if (
            type(self.entries) is not tuple
            or any(
                type(row) is not tuple
                or len(row) != 2
                or type(row[0]) is not OrientedFaceWord
                or type(row[1]) is not int
                or row[1] <= 0
                for row in self.entries
            )
            or tuple(sorted(self.entries, key=lambda row: row[0])) != self.entries
            or len({word for word, _ in self.entries}) != len(self.entries)
        ):
            raise ValueError("positive inventories need unique sorted positive word counts")

    @property
    def face_count(self) -> int:
        return sum(count for _, count in self.entries)

    @property
    def zero_face_count(self) -> int:
        return sum(count for word, count in self.entries if word.contains_zero)


@dataclass(frozen=True, slots=True)
class FaceWordGroupElement:
    """Integer group completion of the positive face-inventory monoid."""

    coefficients: tuple[tuple[OrientedFaceWord, int], ...]

    def __post_init__(self) -> None:
        if (
            type(self.coefficients) is not tuple
            or any(
                type(row) is not tuple
                or len(row) != 2
                or type(row[0]) is not OrientedFaceWord
                or type(row[1]) is not int
                or row[1] == 0
                for row in self.coefficients
            )
            or tuple(sorted(self.coefficients, key=lambda row: row[0]))
            != self.coefficients
            or len({word for word, _ in self.coefficients})
            != len(self.coefficients)
        ):
            raise ValueError("group elements need unique sorted nonzero integer rows")

    @classmethod
    def from_counter(cls, values: Counter[OrientedFaceWord]) -> "FaceWordGroupElement":
        return cls(tuple(sorted(
            ((word, coefficient) for word, coefficient in values.items() if coefficient),
            key=lambda row: row[0],
        )))

    @classmethod
    def zero(cls) -> "FaceWordGroupElement":
        return cls(())

    def __add__(self, other: "FaceWordGroupElement") -> "FaceWordGroupElement":
        if type(other) is not FaceWordGroupElement:
            return NotImplemented
        values: Counter[OrientedFaceWord] = Counter(dict(self.coefficients))
        values.update(dict(other.coefficients))
        return FaceWordGroupElement.from_counter(values)

    def negated(self) -> "FaceWordGroupElement":
        return FaceWordGroupElement(tuple(
            (word, -coefficient) for word, coefficient in self.coefficients
        ))

    def __sub__(self, other: "FaceWordGroupElement") -> "FaceWordGroupElement":
        if type(other) is not FaceWordGroupElement:
            return NotImplemented
        return self + other.negated()


def kappa(sphere: am.SemanticSphere) -> PositiveFaceInventory:
    """Extract every oriented semantic face word, including zero faces."""

    if type(sphere) is not am.SemanticSphere:
        raise TypeError("kappa requires one exact accepted SemanticSphere")
    labels = sphere.label_map
    counts: Counter[OrientedFaceWord] = Counter(
        OrientedFaceWord(tuple(labels[vertex] for vertex in face.cycle))
        for face in sphere.faces
    )
    return PositiveFaceInventory(tuple(sorted(counts.items(), key=lambda row: row[0])))


def group_complete(inventory: PositiveFaceInventory) -> FaceWordGroupElement:
    if type(inventory) is not PositiveFaceInventory:
        raise TypeError("group completion requires one exact positive inventory")
    return FaceWordGroupElement(inventory.entries)


def _collect_word(word: OrientedFaceWord) -> tuple[MonomialKey, int] | None:
    if type(word) is not OrientedFaceWord:
        raise TypeError("collect needs exact oriented face words")
    if word.contains_zero:
        return None
    sign = -1 if sum(
        label.kind is am.LabelKind.NEG_ONE for label in word.labels
    ) % 2 else 1
    atoms = tuple(
        int(label.atom_code)
        for label in word.labels
        if label.kind is am.LabelKind.ATOM and label.atom_code is not None
    )
    return MonomialKey.from_atoms(atoms), sign


def collect(value: PositiveFaceInventory | FaceWordGroupElement) -> ProjectPolynomial:
    if type(value) is PositiveFaceInventory:
        rows = value.entries
    elif type(value) is FaceWordGroupElement:
        rows = value.coefficients
    else:
        raise TypeError("collect requires a positive inventory or its exact group completion")
    coefficients: Counter[MonomialKey] = Counter()
    for word, multiplicity in rows:
        image = _collect_word(word)
        if image is None:
            continue
        monomial, sign = image
        coefficients[monomial] += multiplicity * sign
    return ProjectPolynomial.from_counter(coefficients)


def additive_heap(
    center: FaceWordGroupElement,
    pivot: FaceWordGroupElement,
    target: FaceWordGroupElement,
) -> FaceWordGroupElement:
    if any(type(value) is not FaceWordGroupElement for value in (center, pivot, target)):
        raise TypeError("the additive heap needs three exact group-completion elements")
    return center - pivot + target


def collect_is_homomorphism(
    left: FaceWordGroupElement, right: FaceWordGroupElement,
) -> bool:
    if type(left) is not FaceWordGroupElement or type(right) is not FaceWordGroupElement:
        raise TypeError("homomorphism replay needs two exact group elements")
    return collect(left + right) == collect(left) + collect(right)


def collect_equal_iff_difference_in_kernel(
    left: FaceWordGroupElement, right: FaceWordGroupElement,
) -> bool:
    if type(left) is not FaceWordGroupElement or type(right) is not FaceWordGroupElement:
        raise TypeError("kernel replay needs two exact group elements")
    return (collect(left) == collect(right)) == (
        collect(left - right) == ProjectPolynomial.zero()
    )


@dataclass(frozen=True, slots=True)
class PhiAdapterCertificate:
    sphere_digest: str
    face_count: int
    inventory: PositiveFaceInventory
    group_element: FaceWordGroupElement
    collected: ProjectPolynomial
    independent_phi_srepr: str
    production_phi_srepr: str
    equality_verified: bool
    scope: str
    digest: str

    def verifies(self, sphere: am.SemanticSphere) -> bool:
        if not _seal_valid(self, PhiAdapterCertificate) or type(sphere) is not am.SemanticSphere:
            return False
        expected = certify_phi_adapter(sphere)
        return (
            _exact(self, expected)
            and self.sphere_digest == sphere.canonical_digest()
            and self.face_count == len(sphere.faces) == self.inventory.face_count
            and self.group_element == group_complete(self.inventory)
            and self.collected == collect(self.group_element)
            and self.equality_verified is True
        )


def certify_phi_adapter(sphere: am.SemanticSphere) -> PhiAdapterCertificate:
    """Certify ``collect(kappa(S)) = Phi(S)`` for any accepted exact sphere."""

    if type(sphere) is not am.SemanticSphere:
        raise TypeError("the Phi adapter accepts exact SemanticSphere values only")
    inventory = kappa(sphere)
    group_element = group_complete(inventory)
    polynomial = collect(group_element)
    independent = sp.expand(kf.independent_phi(sphere))
    production = sp.expand(am.phi_semantic(sphere))
    equality = (
        sp.expand(polynomial.to_sympy() - independent) == 0
        and sp.expand(independent - production) == 0
    )
    provisional = PhiAdapterCertificate(
        sphere_digest=sphere.canonical_digest(),
        face_count=len(sphere.faces),
        inventory=inventory,
        group_element=group_element,
        collected=polynomial,
        independent_phi_srepr=sp.srepr(independent),
        production_phi_srepr=sp.srepr(production),
        equality_verified=equality,
        scope=(
            "every constructor-accepted exact SemanticSphere; semantic macrofaces "
            "only, not the fine-mesh diagnostic"
        ),
        digest="",
    )
    return _seal(provisional)  # type: ignore[return-value]


_TETRA_BOUNDARY_CYCLES = (
    (1, 2, 3),
    (0, 3, 2),
    (0, 1, 3),
    (0, 2, 1),
)


def build_k0_semantic_sphere() -> am.SemanticSphere:
    """Rebuild Work-87 ``K0`` through public semantic constructors."""

    sphere = am.SemanticSphere(
        tuple(am.SemanticVertex(index, am.AtomicLabel.zero()) for index in range(4)),
        tuple(
            am.SemanticFace(index, cycle)
            for index, cycle in enumerate(_TETRA_BOUNDARY_CYCLES)
        ),
        "work130-K0-all-zero-tetrahedron",
    )
    return am.canonical_macroball(sphere, am.ConeOrigin.DIRECT).semantic


def build_g_empty_semantic_sphere() -> am.SemanticSphere:
    """Rebuild ``G(empty)`` through the public occurrence-section constructor."""

    result = am.G(())
    if type(result) is not am.Macroball:
        raise TypeError("the public empty occurrence section did not return a Macroball")
    return result.semantic


@dataclass(frozen=True, slots=True)
class EndpointKernelCertificate:
    k0: PhiAdapterCertificate
    g_empty: PhiAdapterCertificate
    delta: FaceWordGroupElement
    delta_nonzero: bool
    delta_collects_to_zero: bool
    common_phi: ProjectPolynomial
    external_negative_rows: tuple[tuple[OrientedFaceWord, int], ...]
    positive_neg_one_labelled_faces: tuple[int, int]
    exact_inventory_source: str
    digest: str


def build_endpoint_kernel_certificate() -> EndpointKernelCertificate:
    k0_sphere = build_k0_semantic_sphere()
    g_sphere = build_g_empty_semantic_sphere()
    k0_adapter = certify_phi_adapter(k0_sphere)
    g_adapter = certify_phi_adapter(g_sphere)
    delta = k0_adapter.group_element - g_adapter.group_element
    negative_rows = tuple(row for row in delta.coefficients if row[1] < 0)
    neg_one_counts = tuple(
        sum(
            count for word, count in adapter.inventory.entries
            if any(label.kind is am.LabelKind.NEG_ONE for label in word.labels)
        )
        for adapter in (k0_adapter, g_adapter)
    )
    provisional = EndpointKernelCertificate(
        k0=k0_adapter,
        g_empty=g_adapter,
        delta=delta,
        delta_nonzero=(delta != FaceWordGroupElement.zero()),
        delta_collects_to_zero=(collect(delta) == ProjectPolynomial.zero()),
        common_phi=k0_adapter.collected,
        external_negative_rows=negative_rows,
        positive_neg_one_labelled_faces=neg_one_counts,  # type: ignore[arg-type]
        exact_inventory_source=(
            "live public constructors; no proposed Work130 inventory count was assumed"
        ),
        digest="",
    )
    return _seal(provisional)  # type: ignore[return-value]


def _label_from_profile_key(kind: str, atom_code: int | None) -> am.AtomicLabel:
    if kind == am.LabelKind.ZERO.value and atom_code is None:
        return am.AtomicLabel.zero()
    if kind == am.LabelKind.ONE.value and atom_code is None:
        return am.AtomicLabel.one()
    if kind == am.LabelKind.NEG_ONE.value and atom_code is None:
        return am.AtomicLabel.neg_one()
    if kind == am.LabelKind.ATOM.value and type(atom_code) is int and atom_code >= 0:
        return am.AtomicLabel.atom(atom_code)
    raise ValueError("Work87 profile contained a malformed AtomicLabel key")


def _work87_profile_inventory(sphere: am.SemanticSphere) -> PositiveFaceInventory:
    profile = kf.independent_boundary_profile(sphere)
    counts: Counter[OrientedFaceWord] = Counter(
        OrientedFaceWord(tuple(
            _label_from_profile_key(kind, atom_code)
            for kind, atom_code in cycle
        ))
        for cycle in profile.oriented_face_label_cycles
    )
    return PositiveFaceInventory(tuple(sorted(counts.items(), key=lambda row: row[0])))


def _verify_endpoint(value: object) -> bool:
    return _fails_closed(lambda: (
        _seal_valid(value, EndpointKernelCertificate)
        and _exact(value, build_endpoint_kernel_certificate())
        and value.k0.verifies(build_k0_semantic_sphere())
        and value.g_empty.verifies(build_g_empty_semantic_sphere())
        and value.delta == value.k0.group_element - value.g_empty.group_element
        and value.delta_nonzero is True
        and value.delta_collects_to_zero is True
        and collect(value.delta) == ProjectPolynomial.zero()
        and value.k0.collected == value.g_empty.collected == ProjectPolynomial.zero()
        and value.external_negative_rows
        == tuple(row for row in value.delta.coefficients if row[1] < 0)
        and value.external_negative_rows != ()
        and value.positive_neg_one_labelled_faces == (0, 0)
        and value.k0.inventory == _work87_profile_inventory(
            build_k0_semantic_sphere()
        )
        and value.g_empty.inventory == _work87_profile_inventory(
            build_g_empty_semantic_sphere()
        )
    ))


@dataclass(frozen=True, slots=True)
class FrozenPresentationComponentEvidence:
    accepted_presentation_digest: str
    work87_invariant_digest: str
    work87_scope: str
    vertical_schema_count: int
    structural_equation_count: int
    full_profile_component: str
    kappa_component_preserved: bool
    component_alone_complete: bool
    generator_or_path_inferred: bool
    digest: str


def build_frozen_presentation_component_evidence() -> FrozenPresentationComponentEvidence:
    invariant = kf.fixed_presentation_invariant()
    verified = invariant.verifies()
    provisional = FrozenPresentationComponentEvidence(
        accepted_presentation_digest=invariant.guard.accepted_digest,
        work87_invariant_digest=invariant.certificate_digest,
        work87_scope=invariant.scope.value,
        vertical_schema_count=len(invariant.vertical_proofs),
        structural_equation_count=len(invariant.structural_proofs),
        full_profile_component="oriented_face_label_cycles",
        kappa_component_preserved=(
            verified
            and "label/face-incidence profile" in invariant.statement
            and invariant.guard.accepted_digest == FROZEN_WORK85_TOTAL_DIGEST
        ),
        component_alone_complete=False,
        generator_or_path_inferred=False,
        digest="",
    )
    return _seal(provisional)  # type: ignore[return-value]


def _verify_frozen_evidence(value: object) -> bool:
    return _fails_closed(lambda: (
        _seal_valid(value, FrozenPresentationComponentEvidence)
        and _exact(value, build_frozen_presentation_component_evidence())
        and value.accepted_presentation_digest == FROZEN_WORK85_TOTAL_DIGEST
        and value.work87_scope == "all-schema-occurrences"
        and value.vertical_schema_count == 4
        and value.structural_equation_count == 2
        and value.kappa_component_preserved is True
        and value.component_alone_complete is False
        and value.generator_or_path_inferred is False
    ))


@dataclass(frozen=True, slots=True)
class AdditiveHeapCertificate:
    center: FaceWordGroupElement
    pivot: FaceWordGroupElement
    target: FaceWordGroupElement
    heap_value: FaceWordGroupElement
    malcev_left: bool
    malcev_right: bool
    para_associative: bool
    collect_homomorphism: bool
    collect_affine_square: bool
    equality_iff_kernel: bool
    digest: str


def build_additive_heap_certificate() -> AdditiveHeapCertificate:
    endpoints = build_endpoint_kernel_certificate()
    center = endpoints.k0.group_element
    pivot = endpoints.g_empty.group_element
    target = center + pivot
    heap_value = additive_heap(center, pivot, target)
    zero = FaceWordGroupElement.zero()
    para_left = additive_heap(
        additive_heap(center, pivot, target), zero, endpoints.delta
    )
    para_right = additive_heap(
        center, pivot, additive_heap(target, zero, endpoints.delta)
    )
    provisional = AdditiveHeapCertificate(
        center=center,
        pivot=pivot,
        target=target,
        heap_value=heap_value,
        malcev_left=(additive_heap(center, pivot, pivot) == center),
        malcev_right=(additive_heap(pivot, pivot, target) == target),
        para_associative=(para_left == para_right),
        collect_homomorphism=collect_is_homomorphism(center, pivot),
        collect_affine_square=(
            collect(heap_value)
            == collect(center) - collect(pivot) + collect(target)
        ),
        equality_iff_kernel=collect_equal_iff_difference_in_kernel(center, pivot),
        digest="",
    )
    return _seal(provisional)  # type: ignore[return-value]


def _verify_heap(value: object) -> bool:
    return _fails_closed(lambda: (
        _seal_valid(value, AdditiveHeapCertificate)
        and _exact(value, build_additive_heap_certificate())
        and value.heap_value == additive_heap(value.center, value.pivot, value.target)
        and value.malcev_left is True
        and value.malcev_right is True
        and value.para_associative is True
        and value.collect_homomorphism is True
        and value.collect_affine_square is True
        and value.equality_iff_kernel is True
    ))


@dataclass(frozen=True, slots=True)
class ScopeBoundaryCertificate:
    kappa_endpoint_inventories_are_realized: bool
    arbitrary_positive_inventory_is_realized: bool
    positive_monoid_scope: str
    group_completion_is_formal: bool
    rotation_is_quotiented: bool
    reversal_is_quotiented: bool
    asymmetric_reversal_control: bool
    external_negative_coefficient_is_neg_one_label: bool
    coefficient_positivity_implies_carrier_realisability: bool
    coefficient_positivity_implies_collar_realisability: bool
    generator: None
    move: None
    path: None
    geometric_inverse: None
    lift: None
    geometric_rank: None
    phi_witness_beyond_adapter: None
    work97_status_changed: bool
    nonclaims: tuple[str, ...]
    digest: str


def build_scope_boundary_certificate() -> ScopeBoundaryCertificate:
    asymmetric_word = OrientedFaceWord((
        am.AtomicLabel.zero(), am.AtomicLabel.one(), am.AtomicLabel.atom(0),
    ))
    provisional = ScopeBoundaryCertificate(
        kappa_endpoint_inventories_are_realized=True,
        arbitrary_positive_inventory_is_realized=False,
        positive_monoid_scope=(
            "kappa images and formal nonnegative sums of their face words; no "
            "arbitrary carrier synthesis"
        ),
        group_completion_is_formal=True,
        rotation_is_quotiented=(
            OrientedFaceWord((
                am.AtomicLabel.one(), am.AtomicLabel.atom(0), am.AtomicLabel.zero(),
            )) == asymmetric_word
        ),
        reversal_is_quotiented=False,
        asymmetric_reversal_control=(
            asymmetric_word != asymmetric_word.reversed_orientation()
        ),
        external_negative_coefficient_is_neg_one_label=False,
        coefficient_positivity_implies_carrier_realisability=False,
        coefficient_positivity_implies_collar_realisability=False,
        generator=None,
        move=None,
        path=None,
        geometric_inverse=None,
        lift=None,
        geometric_rank=None,
        phi_witness_beyond_adapter=None,
        work97_status_changed=False,
        nonclaims=(
            "The positive monoid records faces of an accepted sphere; an arbitrary "
            "positive inventory is not thereby realizable.",
            "The integer completion is formal and supplies no geometric inverse.",
            "A negative group coefficient is external subtraction, not a positive "
            "face carrying an AtomicLabel.neg_one decoration.",
            "No kernel element is promoted to a generator, move, path, or lift.",
            "No carrier, collar, geometric rank, Work-97 reconnection, or status "
            "change is claimed.",
        ),
        digest="",
    )
    return _seal(provisional)  # type: ignore[return-value]


def _verify_scope(value: object) -> bool:
    return _fails_closed(lambda: (
        _seal_valid(value, ScopeBoundaryCertificate)
        and _exact(value, build_scope_boundary_certificate())
        and value.kappa_endpoint_inventories_are_realized is True
        and value.arbitrary_positive_inventory_is_realized is False
        and value.group_completion_is_formal is True
        and value.rotation_is_quotiented is True
        and value.reversal_is_quotiented is False
        and value.asymmetric_reversal_control is True
        and value.external_negative_coefficient_is_neg_one_label is False
        and value.coefficient_positivity_implies_carrier_realisability is False
        and value.coefficient_positivity_implies_collar_realisability is False
        and value.generator is None
        and value.move is None
        and value.path is None
        and value.geometric_inverse is None
        and value.lift is None
        and value.geometric_rank is None
        and value.phi_witness_beyond_adapter is None
        and value.work97_status_changed is False
    ))


@dataclass(frozen=True, slots=True)
class Work130FaceWordReentryReport:
    identifier: str
    immutable_campaign_root: str
    source_pins: tuple[tuple[str, str], ...]
    k0_adapter: PhiAdapterCertificate
    g_empty_adapter: PhiAdapterCertificate
    semantic_probe_adapter: PhiAdapterCertificate
    endpoints: EndpointKernelCertificate
    frozen_presentation: FrozenPresentationComponentEvidence
    additive_heap: AdditiveHeapCertificate
    scope_boundary: ScopeBoundaryCertificate
    child_digests: tuple[str, ...]
    release_status: str
    release_ready: bool
    digest: str


def build_face_word_reentry_report() -> Work130FaceWordReentryReport:
    endpoints = build_endpoint_kernel_certificate()
    semantic_probe = certify_phi_adapter(
        am.monomial_semantic_sphere((0, 0), -1, "work130-label-semantics-probe")
    )
    if semantic_probe.collected != ProjectPolynomial((
        (MonomialKey(((0, 2),)), -1),
    )):
        raise AssertionError("the nonzero AtomicLabel semantics probe drifted")
    frozen = build_frozen_presentation_component_evidence()
    heap = build_additive_heap_certificate()
    scope = build_scope_boundary_certificate()
    children = (
        endpoints.k0.digest,
        endpoints.g_empty.digest,
        semantic_probe.digest,
        endpoints.digest,
        frozen.digest,
        heap.digest,
        scope.digest,
    )
    provisional = Work130FaceWordReentryReport(
        identifier=WORK130_IDENTIFIER,
        immutable_campaign_root=IMMUTABLE_CAMPAIGN_ROOT,
        source_pins=FROZEN_SOURCE_PINS,
        k0_adapter=endpoints.k0,
        g_empty_adapter=endpoints.g_empty,
        semantic_probe_adapter=semantic_probe,
        endpoints=endpoints,
        frozen_presentation=frozen,
        additive_heap=heap,
        scope_boundary=scope,
        child_digests=children,
        release_status="released",
        release_ready=True,
        digest="",
    )
    return _seal(provisional)  # type: ignore[return-value]


def verify_face_word_reentry_report(report: object) -> bool:
    def check() -> bool:
        if not _seal_valid(report, Work130FaceWordReentryReport):
            return False
        assert type(report) is Work130FaceWordReentryReport
        expected = build_face_word_reentry_report()
        return (
            _pins_verify()
            and _exact(report, expected)
            and report.k0_adapter.verifies(build_k0_semantic_sphere())
            and report.g_empty_adapter.verifies(build_g_empty_semantic_sphere())
            and report.semantic_probe_adapter.verifies(
                am.monomial_semantic_sphere(
                    (0, 0), -1, "work130-label-semantics-probe"
                )
            )
            and report.semantic_probe_adapter.collected == ProjectPolynomial((
                (MonomialKey(((0, 2),)), -1),
            ))
            and _verify_endpoint(report.endpoints)
            and _verify_frozen_evidence(report.frozen_presentation)
            and _verify_heap(report.additive_heap)
            and _verify_scope(report.scope_boundary)
            and report.k0_adapter == report.endpoints.k0
            and report.g_empty_adapter == report.endpoints.g_empty
            and report.child_digests == (
                report.k0_adapter.digest,
                report.g_empty_adapter.digest,
                report.semantic_probe_adapter.digest,
                report.endpoints.digest,
                report.frozen_presentation.digest,
                report.additive_heap.digest,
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
    def check() -> bool:
        report = build_face_word_reentry_report()
        if not verify_face_word_reentry_report(report):
            return False
        if verify_face_word_reentry_report(replace(report, release_ready=False)):
            return False
        if verify_face_word_reentry_report(replace(
                report, release_status="provisional", digest="")):
            return False
        bad_endpoints = replace(
            report.endpoints,
            delta_nonzero=False,
            digest=report.endpoints.digest,
        )
        if _verify_endpoint(bad_endpoints):
            return False
        bad_scope = replace(
            report.scope_boundary,
            work97_status_changed=True,
            digest=report.scope_boundary.digest,
        )
        if _verify_scope(bad_scope):
            return False
        if not collect_equal_iff_difference_in_kernel(
                report.endpoints.k0.group_element,
                report.endpoints.g_empty.group_element):
            return False
        return True

    return _fails_closed(check)


if __name__ == "__main__":
    raise SystemExit(0 if self_check() else 1)
