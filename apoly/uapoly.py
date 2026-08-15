"""Scoped ``UAPoly`` integration contracts for Audit-3 Work 67.

The capstone deliberately does not merge three different categorical layers.

``scalar_kernel_presentation``
    The cartesian scalar layer from Work 48.  Its hom-set quotient is *defined*
    by equality of exact integer-polynomial tuples, so evaluator and reifier
    give an unconditional equivalence at precisely that scope.

``ribbon_functor_certificates`` and ``state_sum_functor_certificates``
    Separately typed semantic packages for the fixed Work-56/57 data.  A
    genuine crossing never becomes a generator of the cartesian scalar
    presentation merely because the scalar-forgetting map sees a swap.

``geometric_universality_contract``
    A presentation parametrized by a declared move family.  Soundness gives a
    map from its move quotient to arithmetic semantics; injectivity, and hence
    a geometric-kernel presentation theorem, remains conditional on an
    explicit completeness hypothesis.  Neither Work 52's four-rule result nor
    Work 63's bounded census discharges that global hypothesis.

The finite Boolean countermodel and the finite geometric quotient below are
reusable negative controls.  They witness respectively that one displayed
scalar relation is not redundant and that an incomplete sound move family
need not generate an entire semantic kernel.
"""

from __future__ import annotations

from dataclasses import dataclass
from itertools import product
import hashlib
import json
from pathlib import Path
import re
from typing import Iterable, Sequence

import sympy as sp

from . import lawvere as lv


__all__ = [
    "GeneratorSchema",
    "ScalarKernelPresentation",
    "ScalarSurjectivityCertificate",
    "ScalarNormalizationCertificate",
    "DroppedRelationWitness",
    "CrossingSeparationCertificate",
    "RibbonFunctorCertificate",
    "StateSumFunctorCertificate",
    "BoundaryFunctorCertificate",
    "FiniteGeometricMove",
    "FiniteGeometricPresentation",
    "FiniteGeometricQuotientCertificate",
    "GeometricUniversalityContract",
    "CampaignStage",
    "CampaignFileReport",
    "CampaignLedgerReport",
    "LeanTrustSurface",
    "scalar_kernel_presentation",
    "certify_scalar_surjectivity",
    "certify_scalar_normalization",
    "dropped_additive_inverse_countermodel",
    "crossing_separation_certificate",
    "ribbon_functor_certificates",
    "state_sum_functor_certificates",
    "boundary_functor_certificates",
    "certify_finite_geometric_quotient",
    "geometric_universality_contract",
    "campaign_manifest",
    "audit_campaign_files",
    "audit_campaign_ledger",
    "audit_lean_trust_surface",
    "theorem_scope",
]


def _exact_nonnegative(value: object, role: str) -> int:
    if type(value) is not int:
        raise TypeError(f"{role} must be an exact integer")
    if value < 0:
        raise ValueError(f"{role} must be nonnegative")
    return value


def _nonempty_text(value: object, role: str) -> str:
    if not isinstance(value, str):
        raise TypeError(f"{role} must be a string")
    if not value or value.strip() != value:
        raise ValueError(f"{role} must be nonempty and already stripped")
    return value


def _text_tuple(values: object, role: str, *, nonempty: bool = False) -> tuple[str, ...]:
    if type(values) is not tuple:
        raise TypeError(f"{role} must be an immutable tuple")
    normalized = tuple(_nonempty_text(value, role) for value in values)
    if nonempty and not normalized:
        raise ValueError(f"{role} must be nonempty")
    if len(set(normalized)) != len(normalized):
        raise ValueError(f"{role} entries must be unique")
    return normalized


# ---------------------------------------------------------------------------
# The exact cartesian scalar semantic-kernel presentation
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class GeneratorSchema:
    """One generator family in an explicitly named categorical layer."""

    name: str
    domain: str
    codomain: str
    layer: str

    def __post_init__(self) -> None:
        _nonempty_text(self.name, "generator name")
        _nonempty_text(self.domain, "generator domain")
        _nonempty_text(self.codomain, "generator codomain")
        _nonempty_text(self.layer, "generator layer")


_SCALAR_GENERATORS = (
    GeneratorSchema("zero", "0", "1", "cartesian-scalar"),
    GeneratorSchema("one", "0", "1", "cartesian-scalar"),
    GeneratorSchema("addition", "2", "1", "cartesian-scalar"),
    GeneratorSchema("multiplication", "2", "1", "cartesian-scalar"),
    GeneratorSchema("antipode", "1", "1", "cartesian-scalar"),
    GeneratorSchema("copy", "1", "2", "cartesian-scalar"),
    GeneratorSchema("delete", "1", "0", "cartesian-scalar"),
    GeneratorSchema("permutation[n,sigma]", "n", "n", "cartesian-scalar"),
)


@dataclass(frozen=True)
class ScalarKernelPresentation:
    """The Work-48 quotient, not a finite displayed-equation presentation."""

    name: str
    objects: str
    generators: tuple[GeneratorSchema, ...]
    relation: str
    target: str
    source_work: int

    def __post_init__(self) -> None:
        if (
            self.name != "UAPoly.scalar-kernel"
            or self.objects != "natural-number wire arities"
            or self.generators != _SCALAR_GENERATORS
            or self.relation
            != "D~E iff their exact integer-polynomial maps are equal"
            or self.target != "PolyMap_Z(n,m)"
            or type(self.source_work) is not int
            or self.source_work != 48
        ):
            raise ValueError("scalar presentation must retain the exact Work-48 contract")

    def classify(self, diagram: lv.CartesianDiagram) -> lv.SemanticKernelClass:
        if not isinstance(diagram, lv.CartesianDiagram):
            raise TypeError("scalar classification requires a cartesian diagram")
        return lv.quotient_class(diagram)

    def reify(self, polynomial_map: lv.PolynomialMap) -> lv.CartesianDiagram:
        if not isinstance(polynomial_map, lv.PolynomialMap):
            raise TypeError("scalar reification requires an exact polynomial map")
        return lv.reify_polynomial_map(polynomial_map)


def scalar_kernel_presentation() -> ScalarKernelPresentation:
    return ScalarKernelPresentation(
        "UAPoly.scalar-kernel",
        "natural-number wire arities",
        _SCALAR_GENERATORS,
        "D~E iff their exact integer-polynomial maps are equal",
        "PolyMap_Z(n,m)",
        48,
    )


@dataclass(frozen=True)
class ScalarSurjectivityCertificate:
    """Evaluator-after-reifier for one exact polynomial tuple."""

    requested: lv.PolynomialMap
    reified: lv.CartesianDiagram
    work48_certificate: lv.ReificationCertificate

    def verify(self) -> bool:
        if not isinstance(self.requested, lv.PolynomialMap):
            return False
        if not isinstance(self.reified, lv.CartesianDiagram):
            return False
        if not isinstance(self.work48_certificate, lv.ReificationCertificate):
            return False
        return (
            self.work48_certificate.verify()
            and self.work48_certificate.requested == self.requested
            and self.work48_certificate.diagram == self.reified
            and lv.polynomial_normal_form(self.reified) == self.requested
            and scalar_kernel_presentation().classify(self.reified).normal_form
            == self.requested
        )


def certify_scalar_surjectivity(
    polynomial_map: lv.PolynomialMap,
) -> ScalarSurjectivityCertificate:
    if not isinstance(polynomial_map, lv.PolynomialMap):
        raise TypeError("surjectivity certification requires a PolynomialMap")
    imported = lv.certify_reification(polynomial_map)
    result = ScalarSurjectivityCertificate(
        polynomial_map, imported.diagram, imported
    )
    if not result.verify():
        raise AssertionError("imported Work-48 evaluator/reifier theorem failed")
    return result


@dataclass(frozen=True)
class ScalarNormalizationCertificate:
    """Reifier-after-evaluator identity in the explicit kernel quotient."""

    original: lv.CartesianDiagram
    normal_form: lv.PolynomialMap
    reified: lv.CartesianDiagram
    work48_certificate: lv.NormalizationCertificate

    def verify(self) -> bool:
        if not isinstance(self.original, lv.CartesianDiagram):
            return False
        if not isinstance(self.normal_form, lv.PolynomialMap):
            return False
        if not isinstance(self.reified, lv.CartesianDiagram):
            return False
        if not isinstance(self.work48_certificate, lv.NormalizationCertificate):
            return False
        return (
            self.work48_certificate.verify()
            and self.work48_certificate.original == self.original
            and self.work48_certificate.normal_form == self.normal_form
            and self.work48_certificate.reified == self.reified
            and scalar_kernel_presentation().classify(self.original)
            == scalar_kernel_presentation().classify(self.reified)
        )


def certify_scalar_normalization(
    diagram: lv.CartesianDiagram,
) -> ScalarNormalizationCertificate:
    if not isinstance(diagram, lv.CartesianDiagram):
        raise TypeError("normalization certification requires a CartesianDiagram")
    imported = lv.certify_normalization(diagram)
    result = ScalarNormalizationCertificate(
        diagram, imported.normal_form, imported.reified, imported
    )
    if not result.verify():
        raise AssertionError("imported Work-48 quotient normalization failed")
    return result


# ---------------------------------------------------------------------------
# Relation-removal and crossing-separation controls
# ---------------------------------------------------------------------------


def _boolean_semiring_evaluate(
    diagram: lv.CartesianDiagram, inputs: tuple[int, ...]
) -> tuple[int, ...]:
    if not isinstance(diagram, lv.CartesianDiagram):
        raise TypeError("Boolean evaluation requires a cartesian diagram")
    if type(inputs) is not tuple or len(inputs) != diagram.dom:
        raise ValueError("Boolean input tuple has the wrong arity")
    if any(type(value) is not int or value not in (0, 1) for value in inputs):
        raise ValueError("Boolean inputs must be literal integers 0 or 1")
    kind = diagram.kind
    if kind == "id":
        return inputs
    if kind == "zero":
        return (0,)
    if kind == "one":
        return (1,)
    if kind == "add":
        return (inputs[0] | inputs[1],)
    if kind == "mul":
        return (inputs[0] & inputs[1],)
    if kind == "neg":
        # This deliberately violates additive inverse at the element 1.
        return (0,)
    if kind == "copy":
        return (inputs[0], inputs[0])
    if kind == "delete":
        return ()
    if kind == "permute":
        return tuple(inputs[index] for index in diagram.data[0])
    if kind == "tensor":
        output: list[int] = []
        offset = 0
        for child in diagram.children:
            output.extend(
                _boolean_semiring_evaluate(
                    child, inputs[offset : offset + child.dom]
                )
            )
            offset += child.dom
        return tuple(output)
    if kind == "compose":
        state = inputs
        for child in diagram.children:
            state = _boolean_semiring_evaluate(child, state)
        return state
    raise AssertionError("validated cartesian diagram has an unknown node")


def _boolean_relation_failures() -> dict[str, tuple[tuple[int, ...], ...]]:
    failures: dict[str, tuple[tuple[int, ...], ...]] = {}
    for equation in lv.displayed_equations():
        bad = tuple(
            inputs
            for inputs in product((0, 1), repeat=equation.lhs.dom)
            if _boolean_semiring_evaluate(equation.lhs, inputs)
            != _boolean_semiring_evaluate(equation.rhs, inputs)
        )
        failures[equation.name] = bad
    return failures


@dataclass(frozen=True)
class DroppedRelationWitness:
    """A finite model satisfying every displayed row except the omitted one."""

    carrier: tuple[int, int]
    omitted_relation: str
    satisfied_relations: tuple[str, ...]
    failing_inputs: tuple[tuple[int, ...], ...]

    def verify(self) -> bool:
        if self.carrier != (0, 1):
            return False
        if self.omitted_relation != "additive inverse":
            return False
        failures = _boolean_relation_failures()
        expected_satisfied = tuple(
            equation.name
            for equation in lv.displayed_equations()
            if equation.name != self.omitted_relation
        )
        return (
            self.satisfied_relations == expected_satisfied
            and self.failing_inputs == failures[self.omitted_relation]
            and self.failing_inputs == ((1,),)
            and all(not failures[name] for name in expected_satisfied)
        )


def dropped_additive_inverse_countermodel() -> DroppedRelationWitness:
    failures = _boolean_relation_failures()
    result = DroppedRelationWitness(
        (0, 1),
        "additive inverse",
        tuple(
            equation.name
            for equation in lv.displayed_equations()
            if equation.name != "additive inverse"
        ),
        failures["additive inverse"],
    )
    if not result.verify():
        raise AssertionError("the finite relation-removal model is inconsistent")
    return result


@dataclass(frozen=True)
class CrossingSeparationCertificate:
    """Positive and negative crossings share a permutation, not braid data."""

    arity: int
    positive_word: tuple[tuple[int, int], ...]
    negative_word: tuple[tuple[int, int], ...]
    common_permutation: tuple[int, ...]
    positive_writhe: int
    negative_writhe: int

    def verify(self) -> bool:
        from . import braid_groupoid as bg

        if type(self.arity) is not int or self.arity != 2:
            return False
        expected_positive = ((0, 1),)
        expected_negative = ((0, -1),)
        if self.positive_word != expected_positive or self.negative_word != expected_negative:
            return False
        positive_diagram = bg.crossing(1)
        negative_diagram = bg.crossing(-1)
        return (
            self.common_permutation == bg.strand_order(2, expected_positive)
            == bg.strand_order(2, expected_negative)
            == (1, 0)
            and self.positive_writhe == bg.braid_writhe(expected_positive) == 1
            and self.negative_writhe == bg.braid_writhe(expected_negative) == -1
            and bg.cartesian_evaluate(positive_diagram)
            == bg.cartesian_evaluate(negative_diagram)
            and self.positive_word != self.negative_word
        )


def crossing_separation_certificate() -> CrossingSeparationCertificate:
    from . import braid_groupoid as bg

    positive = ((0, 1),)
    negative = ((0, -1),)
    result = CrossingSeparationCertificate(
        2,
        positive,
        negative,
        bg.strand_order(2, positive),
        bg.braid_writhe(positive),
        bg.braid_writhe(negative),
    )
    if not result.verify():
        raise AssertionError("cartesian symmetry was confused with a braid crossing")
    return result


# ---------------------------------------------------------------------------
# Separately typed fixed ribbon, state-sum, and boundary functors
# ---------------------------------------------------------------------------


def _orbit_with_key(key: str):
    from .rank2_braiding import ribbon_orbits

    matches = tuple(orbit for orbit in ribbon_orbits() if orbit.key == key)
    if len(matches) != 1:
        raise ValueError(f"unknown retained Work-56 ribbon orbit {key!r}")
    return matches[0]


@dataclass(frozen=True)
class RibbonFunctorCertificate:
    orbit_key: str
    source_layer: str
    target_layer: str
    object_map: tuple[tuple[int, str], ...]
    scalar_forgetting_is_faithful: bool

    def verify(self) -> bool:
        from .rank2_braiding import (
            associator_by_key,
            balancing_residuals,
            braidings,
            hexagon_residuals,
            validate_ribbon_orbit,
        )

        if not isinstance(self.orbit_key, str):
            return False
        if (
            self.source_layer != "fixed rank-two braided/ribbon presentation"
            or self.target_layer != "exact Work-56 number-field linear data"
            or self.object_map != ((0, "tensor-unit"), (1, "X"))
            or type(self.scalar_forgetting_is_faithful) is not bool
            or self.scalar_forgetting_is_faithful
        ):
            return False
        try:
            orbit = _orbit_with_key(self.orbit_key)
            validate_ribbon_orbit(orbit)
            associator = associator_by_key(orbit.associator_key)
            braid = tuple(
                item
                for item in braidings(associator.key)
                if item.chirality == orbit.chirality
            )
            if len(braid) != 1:
                return False
            return (
                all(
                    residual.value == 0
                    for orientation in ("positive", "negative")
                    for residual in hexagon_residuals(
                        associator, braid[0], orientation
                    )
                )
                and all(residual.value == 0 for residual in balancing_residuals(orbit))
            )
        except (TypeError, ValueError, ArithmeticError):
            return False


def ribbon_functor_certificates() -> tuple[RibbonFunctorCertificate, ...]:
    from .rank2_braiding import ribbon_orbits

    result = tuple(
        RibbonFunctorCertificate(
            orbit.key,
            "fixed rank-two braided/ribbon presentation",
            "exact Work-56 number-field linear data",
            ((0, "tensor-unit"), (1, "X")),
            False,
        )
        for orbit in ribbon_orbits()
    )
    if len(result) != 12 or not all(item.verify() for item in result):
        raise AssertionError("the fixed Work-56 ribbon functors failed replay")
    return result


@dataclass(frozen=True)
class StateSumFunctorCertificate:
    orbit_key: str
    source_layer: str
    target_layer: str
    relation_family: tuple[str, ...]
    scalar_target: str

    def verify(self) -> bool:
        from .modular import local_move_profile

        if (
            not isinstance(self.orbit_key, str)
            or self.source_layer != "fixed Work-56 spherical fusion data"
            or self.target_layer != "Work-57 closed triangulated state sums"
            or self.relation_family != ("weighted 2-3", "weighted 1-4")
            or self.scalar_target != "declared exact Work-56 number field"
        ):
            return False
        try:
            profile = local_move_profile(_orbit_with_key(self.orbit_key))
        except (TypeError, ValueError, ArithmeticError):
            return False
        return (
            profile.two_three_count > 0
            and profile.one_four_count > 0
            and profile.two_three_exact
            and profile.one_four_exact
        )


def state_sum_functor_certificates() -> tuple[StateSumFunctorCertificate, ...]:
    from .rank2_braiding import ribbon_orbits

    result = tuple(
        StateSumFunctorCertificate(
            orbit.key,
            "fixed Work-56 spherical fusion data",
            "Work-57 closed triangulated state sums",
            ("weighted 2-3", "weighted 1-4"),
            "declared exact Work-56 number field",
        )
        for orbit in ribbon_orbits()
    )
    if len(result) != 12 or not all(item.verify() for item in result):
        raise AssertionError("the fixed Work-57 state-sum functors failed replay")
    return result


def _boundary_theory(key: str):
    from .boundary_state import fibonacci_regular_boundary, pointed_z2_regular_boundary

    if key == "fibonacci":
        return fibonacci_regular_boundary()
    if key == "pointed-z2-e0":
        return pointed_z2_regular_boundary(0)
    if key == "pointed-z2-e1":
        return pointed_z2_regular_boundary(1)
    raise ValueError(f"unknown retained Work-58 boundary theory {key!r}")


@dataclass(frozen=True)
class BoundaryFunctorCertificate:
    theory_key: str
    source_layer: str
    target_layer: str
    formal_phi_recovered: bool
    scalar_specialization: str

    def verify(self) -> bool:
        from .boundary_state import (
            projector_certificate,
            regular_simple_ansatz_obstruction,
        )

        if (
            self.theory_key not in {"fibonacci", "pointed-z2-e0", "pointed-z2-e1"}
            or self.source_layer != "Work-58 regular A=1 boundary module"
            or self.target_layer != "exact rank-two state vectors and dimension pairing"
            or type(self.formal_phi_recovered) is not bool
            or self.formal_phi_recovered
            or self.scalar_specialization != "a=b=d_X"
        ):
            return False
        try:
            theory = _boundary_theory(self.theory_key)
            projector = projector_certificate(theory)
            obstruction = regular_simple_ansatz_obstruction(theory)
        except (TypeError, ValueError, ArithmeticError):
            return False
        required = (
            "source_idempotent",
            "target_idempotent",
            "intertwines",
            "reverse_intertwines",
            "source_inverse_on_image",
            "target_inverse_on_image",
        )
        return (
            all(projector[name] is True for name in required)
            and obstruction.variable_collision
            and sp.expand(obstruction.formal_collision_witness) != 0
            and sp.expand(obstruction.dimension_polynomial_value) == 0
        )


def boundary_functor_certificates() -> tuple[BoundaryFunctorCertificate, ...]:
    result = tuple(
        BoundaryFunctorCertificate(
            key,
            "Work-58 regular A=1 boundary module",
            "exact rank-two state vectors and dimension pairing",
            False,
            "a=b=d_X",
        )
        for key in ("fibonacci", "pointed-z2-e0", "pointed-z2-e1")
    )
    if not all(item.verify() for item in result):
        raise AssertionError("the Work-58 boundary functors failed replay")
    return result


# ---------------------------------------------------------------------------
# Parametric geometric arithmetic presentations
# ---------------------------------------------------------------------------


@dataclass(frozen=True, order=True)
class FiniteGeometricMove:
    name: str
    source: str
    target: str

    def __post_init__(self) -> None:
        _nonempty_text(self.name, "finite move name")
        _nonempty_text(self.source, "finite move source")
        _nonempty_text(self.target, "finite move target")
        if self.source == self.target:
            raise ValueError("finite geometric controls omit reflexive generators")


@dataclass(frozen=True)
class FiniteGeometricPresentation:
    """A complete, directly checkable finite analogue of the conditional claim."""

    objects: tuple[str, ...]
    semantic_values: tuple[tuple[str, str], ...]
    moves: tuple[FiniteGeometricMove, ...]

    def __post_init__(self) -> None:
        objects = _text_tuple(self.objects, "finite objects", nonempty=True)
        if tuple(sorted(objects)) != objects:
            raise ValueError("finite objects must be sorted canonically")
        if type(self.semantic_values) is not tuple:
            raise TypeError("finite semantic values must be an immutable tuple")
        if any(type(item) is not tuple or len(item) != 2 for item in self.semantic_values):
            raise TypeError("semantic values must be (object,value) pairs")
        semantic_pairs = tuple(
            (
                _nonempty_text(obj, "semantic object"),
                _nonempty_text(value, "semantic value"),
            )
            for obj, value in self.semantic_values
        )
        if tuple(obj for obj, _ in semantic_pairs) != objects:
            raise ValueError("semantic values must cover canonical objects exactly")
        if type(self.moves) is not tuple or any(
            not isinstance(move, FiniteGeometricMove) for move in self.moves
        ):
            raise TypeError("finite moves must be an immutable typed tuple")
        if tuple(sorted(self.moves)) != self.moves or len(set(self.moves)) != len(self.moves):
            raise ValueError("finite moves must be sorted and unique")
        object_set = set(objects)
        if any(move.source not in object_set or move.target not in object_set for move in self.moves):
            raise ValueError("every finite move endpoint must be declared")

    @property
    def semantic_map(self) -> dict[str, str]:
        return dict(self.semantic_values)

    def moves_are_sound(self) -> bool:
        semantics = self.semantic_map
        return all(semantics[move.source] == semantics[move.target] for move in self.moves)

    def move_components(self) -> tuple[tuple[str, ...], ...]:
        adjacency = {obj: set() for obj in self.objects}
        for move in self.moves:
            adjacency[move.source].add(move.target)
            adjacency[move.target].add(move.source)
        unseen = set(self.objects)
        components: list[tuple[str, ...]] = []
        while unseen:
            seed = min(unseen)
            stack = [seed]
            seen = {seed}
            unseen.remove(seed)
            while stack:
                current = stack.pop()
                for target in sorted(adjacency[current]):
                    if target not in seen:
                        seen.add(target)
                        unseen.remove(target)
                        stack.append(target)
            components.append(tuple(sorted(seen)))
        return tuple(sorted(components))

    def semantic_fibers(self) -> tuple[tuple[str, ...], ...]:
        fibers: dict[str, list[str]] = {}
        for obj, value in self.semantic_values:
            fibers.setdefault(value, []).append(obj)
        return tuple(sorted(tuple(sorted(fiber)) for fiber in fibers.values()))

    def kernel_complete(self) -> bool:
        return self.moves_are_sound() and self.move_components() == self.semantic_fibers()


@dataclass(frozen=True)
class FiniteGeometricQuotientCertificate:
    presentation: FiniteGeometricPresentation
    components: tuple[tuple[str, ...], ...]
    semantic_fibers: tuple[tuple[str, ...], ...]
    sound: bool
    complete: bool

    def verify(self) -> bool:
        if not isinstance(self.presentation, FiniteGeometricPresentation):
            return False
        expected_components = self.presentation.move_components()
        expected_fibers = self.presentation.semantic_fibers()
        return (
            self.components == expected_components
            and self.semantic_fibers == expected_fibers
            and type(self.sound) is bool
            and self.sound == self.presentation.moves_are_sound()
            and type(self.complete) is bool
            and self.complete
            == (self.presentation.moves_are_sound() and expected_components == expected_fibers)
        )


def certify_finite_geometric_quotient(
    presentation: FiniteGeometricPresentation,
) -> FiniteGeometricQuotientCertificate:
    if not isinstance(presentation, FiniteGeometricPresentation):
        raise TypeError("finite quotient certification requires a typed presentation")
    result = FiniteGeometricQuotientCertificate(
        presentation,
        presentation.move_components(),
        presentation.semantic_fibers(),
        presentation.moves_are_sound(),
        presentation.kernel_complete(),
    )
    if not result.verify():
        raise AssertionError("finite quotient replay failed")
    return result


_GEOMETRIC_SOUNDNESS = (
    "every declared move relates equal arithmetic semantics in its typed domain"
)
_GEOMETRIC_COMPLETENESS = (
    "every equal-semantic typed pair is related by the congruence generated "
    "by the declared move family"
)
_GEOMETRIC_CONCLUSION = (
    "the move quotient maps bijectively to the implemented semantic image"
)
_NON_DISCHARGING_EVIDENCE = (
    "Work 52: scoped four-rule rewriting modulo AC only",
    "Work 63: bounded induced 3-ball census only",
)


@dataclass(frozen=True)
class GeometricUniversalityContract:
    move_family: tuple[str, ...]
    soundness_hypothesis: str
    completeness_hypothesis: str
    conditional_conclusion: str
    completeness_discharged: bool
    non_discharging_evidence: tuple[str, ...]

    def verify(self) -> bool:
        try:
            family = _text_tuple(self.move_family, "declared move family", nonempty=True)
        except (TypeError, ValueError):
            return False
        return (
            family == self.move_family
            and self.soundness_hypothesis == _GEOMETRIC_SOUNDNESS
            and self.completeness_hypothesis == _GEOMETRIC_COMPLETENESS
            and self.conditional_conclusion == _GEOMETRIC_CONCLUSION
            and type(self.completeness_discharged) is bool
            and not self.completeness_discharged
            and self.non_discharging_evidence == _NON_DISCHARGING_EVIDENCE
        )


def geometric_universality_contract(
    move_family: Sequence[str],
) -> GeometricUniversalityContract:
    if not isinstance(move_family, (tuple, list)):
        raise TypeError("a declared move family must be a tuple or list")
    family = tuple(move_family)
    _text_tuple(family, "declared move family", nonempty=True)
    result = GeometricUniversalityContract(
        family,
        _GEOMETRIC_SOUNDNESS,
        _GEOMETRIC_COMPLETENESS,
        _GEOMETRIC_CONCLUSION,
        False,
        _NON_DISCHARGING_EVIDENCE,
    )
    if not result.verify():
        raise AssertionError("geometric universality contract lost its hypothesis")
    return result


# ---------------------------------------------------------------------------
# Campaign and trusted-surface parity
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class CampaignStage:
    work: int
    experiment: str
    log: str
    required_artifacts: tuple[str, ...]
    claim_ids: tuple[str, ...]

    def __post_init__(self) -> None:
        work = _exact_nonnegative(self.work, "work number")
        if not 47 <= work <= 67:
            raise ValueError("the Audit-3 campaign is Work 47 through Work 67")
        expected_experiment_prefix = f"experiments/exp{work + 15:02d}_"
        if not isinstance(self.experiment, str) or not self.experiment.startswith(
            expected_experiment_prefix
        ) or not self.experiment.endswith(".py"):
            raise ValueError("experiment numbering must match the Audit-3 stage")
        if self.log != f"work-{work}.md":
            raise ValueError("work-log number must match the stage")
        artifacts = _text_tuple(
            self.required_artifacts, "required stage artifacts", nonempty=True
        )
        claims = _text_tuple(self.claim_ids, "stage claim identifiers", nonempty=True)
        for path in (self.experiment, self.log) + artifacts:
            candidate = Path(path)
            if candidate.is_absolute() or ".." in candidate.parts:
                raise ValueError("campaign artifacts must be workspace-relative paths")
        object.__setattr__(self, "required_artifacts", artifacts)
        object.__setattr__(self, "claim_ids", claims)


_STAGE_ROWS = (
    (47, "contracts", ("apoly/macro.py", "apoly/newton.py"),
     ("macro.literal-endpoint-replay", "newton.exact-affine-hull",
      "rewrite.unrestricted-evaluation-connectivity")),
    (48, "lawvere", ("apoly/lawvere.py", "env-lean/EnvLean/Lawvere.lean"),
     ("category.unital-lawvere",)),
    (49, "rewrite_tower", ("apoly/rewrite_tower.py",),
     ("rewrite.persistent-higher-cells",)),
    (50, "rewrite_3coherence", ("apoly/polygraph3.py",),
     ("rewrite.persistent-higher-cells",)),
    (51, "ac_termination", ("apoly/ac_rewrite.py", "env-lean/EnvLean/ACRewrite.lean"),
     ("rewrite.four-rule-ac-convergence",)),
    (52, "ac_completion", ("apoly/ac_completion.py", "env-lean/EnvLean/ACCompletion.lean"),
     ("rewrite.four-rule-ac-convergence", "rewrite.four-rule-fdt")),
    (53, "defect_resolution", ("apoly/defect_resolution.py",),
     ("defect.hexagon-syzygies", "incidence.orlik-terao-closure")),
    (54, "geometric_lifts", ("apoly/geometric_lifts.py",),
     ("toric.geometric-lifts",)),
    (55, "secondary_persistence", ("apoly/polytope_invariants.py",),
     ("polytope.hexagon-persistence",)),
    (56, "rank2_ribbon", ("apoly/rank2_braiding.py",),
     ("category.rank-two-ribbon-fixed",)),
    (57, "modular_tube", ("apoly/modular.py",),
     ("category.rank-two-ribbon-modular",)),
    (58, "boundary_pairing", ("apoly/boundary_state.py",),
     ("boundary.phi-tv-pairing",)),
    (59, "filtered_categorification", ("apoly/filtered_cat.py",),
     ("categorification.filtered-geometric",)),
    (60, "recognition_backend", ("apoly/recognition.py",),
     ("carrier.global-recognition",)),
    (61, "global_recognition", ("apoly/global_recognition.py",),
     ("carrier.global-recognition",)),
    (62, "ball_census", ("apoly/ball_census.py",),
     ("ball-search.bounded-universe-classification",)),
    (63, "ball_kernel", ("apoly/ball_kernel.py",),
     ("ball-search.bounded-universe-classification",)),
    (64, "hochschild", ("apoly/deformation.py",),
     ("deformation.quantum-plane-hochschild",)),
    (65, "realization_monodromy", (
        "apoly/realization_scheme.py", "apoly/realization_monodromy.py"),
     ("realization.u24-pgl-monodromy",)),
    (66, "geometry_complexity", (
        "apoly/complexity.py", "env-lean/EnvLean/CarrierSignature.lean"),
     ("complexity.minimal-geometry-circuit",)),
    (67, "uapoly_capstone", (
        "apoly/uapoly.py", "env-lean/EnvLean/UAPoly.lean", "theory-1.md",
        "audit-3-coverage.md", "theorem-ledger.json", "env-lean/EnvLean.lean"),
     ("category.uapoly-universality",)),
)


def campaign_manifest() -> tuple[CampaignStage, ...]:
    result = tuple(
        CampaignStage(
            work,
            f"experiments/exp{work + 15:02d}_{stem}.py",
            f"work-{work}.md",
            tuple(artifacts),
            tuple(claim_ids),
        )
        for work, stem, artifacts, claim_ids in _STAGE_ROWS
    )
    if tuple(stage.work for stage in result) != tuple(range(47, 68)):
        raise AssertionError("Audit-3 manifest is not a contiguous 21-stage campaign")
    return result


@dataclass(frozen=True)
class CampaignFileReport:
    root: str
    stage_count: int
    expected_paths: tuple[str, ...]
    missing_paths: tuple[str, ...]

    def verify(self) -> bool:
        if not isinstance(self.root, str) or not self.root:
            return False
        base = Path(self.root).resolve()
        expected = tuple(
            sorted(
                {
                    path
                    for stage in campaign_manifest()
                    for path in (stage.experiment, stage.log) + stage.required_artifacts
                }
            )
        )
        missing = tuple(path for path in expected if not (base / path).is_file())
        return (
            self.stage_count == 21
            and self.expected_paths == expected
            and self.missing_paths == missing
        )


def audit_campaign_files(root: str | Path) -> CampaignFileReport:
    base = Path(root).resolve()
    expected = tuple(
        sorted(
            {
                path
                for stage in campaign_manifest()
                for path in (stage.experiment, stage.log) + stage.required_artifacts
            }
        )
    )
    result = CampaignFileReport(
        str(base),
        len(campaign_manifest()),
        expected,
        tuple(path for path in expected if not (base / path).is_file()),
    )
    if not result.verify():
        raise AssertionError("campaign file audit did not replay")
    return result


@dataclass(frozen=True)
class CampaignLedgerReport:
    root: str
    record_count: int
    artifact_index_count: int
    coverage_row_count: int
    required_claim_ids: tuple[str, ...]
    missing_claim_ids: tuple[str, ...]
    missing_artifact_index_ids: tuple[str, ...]
    coverage_missing_ids: tuple[str, ...]
    record_artifact_id_mismatch: tuple[str, ...]
    record_coverage_id_mismatch: tuple[str, ...]
    duplicate_coverage_ids: tuple[str, ...]
    coverage_status_mismatches: tuple[tuple[str, str, str, str, str], ...]
    invalid_artifact_index_ids: tuple[str, ...]
    missing_artifact_paths: tuple[tuple[str, str], ...]
    evidence_missing_indexed_paths: tuple[tuple[str, str], ...]
    evidence_missing_work_logs: tuple[tuple[str, str], ...]
    stage_gate_rows: tuple[tuple[int, str], ...]
    missing_stage_gates: tuple[int, ...]
    duplicate_stage_gates: tuple[int, ...]
    nonreviewed_stage_gates: tuple[tuple[int, str], ...]
    schema_errors: tuple[str, ...]

    def verify(self) -> bool:
        if type(self.root) is not str or not self.root:
            return False
        try:
            replay = _compute_campaign_ledger_report(Path(self.root))
        except (OSError, TypeError, ValueError, json.JSONDecodeError):
            return False
        return self == replay

    @property
    def parity(self) -> bool:
        return (
            self.verify()
            and type(self.record_count) is int
            and type(self.artifact_index_count) is int
            and type(self.coverage_row_count) is int
            and self.record_count == self.artifact_index_count
            == self.coverage_row_count == 70
            and len(self.stage_gate_rows) == 21
            and not (
                self.missing_claim_ids
                or self.missing_artifact_index_ids
                or self.coverage_missing_ids
                or self.record_artifact_id_mismatch
                or self.record_coverage_id_mismatch
                or self.duplicate_coverage_ids
                or self.coverage_status_mismatches
                or self.invalid_artifact_index_ids
                or self.missing_artifact_paths
                or self.evidence_missing_indexed_paths
                or self.evidence_missing_work_logs
                or self.missing_stage_gates
                or self.duplicate_stage_gates
                or self.nonreviewed_stage_gates
                or self.schema_errors
            )
        )


def _strict_json_object(path: Path) -> dict:
    """Load JSON while rejecting duplicate keys at every object level."""

    def unique_object(pairs: list[tuple[str, object]]) -> dict:
        result: dict[str, object] = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"duplicate JSON key {key!r} in {path}")
            result[key] = value
        return result

    with path.open(encoding="utf-8") as handle:
        payload = json.load(handle, object_pairs_hook=unique_object)
    if not isinstance(payload, dict):
        raise TypeError("the theorem ledger must contain one JSON object")
    return payload


def _coverage_parity_rows(coverage: str) -> tuple[tuple[str, str, str], ...]:
    if coverage.count("## Machine-record parity") != 1 \
            or coverage.count("## Live headline theorem ledger") != 1:
        raise ValueError("coverage must contain unique machine-parity delimiters")
    block = coverage.split("## Machine-record parity", 1)[1].split(
        "## Live headline theorem ledger", 1
    )[0]
    rows: list[tuple[str, str, str]] = []
    for line in block.splitlines():
        if not line.lstrip().startswith("| `"):
            continue
        cells = tuple(cell.strip() for cell in line.split("|")[1:-1])
        if len(cells) != 4 or any(
            len(cells[index]) < 2
            or not cells[index].startswith("`")
            or not cells[index].endswith("`")
            for index in range(3)
        ):
            raise ValueError(f"malformed machine-parity row: {line!r}")
        identifier, status, disposition = (
            cells[index][1:-1] for index in range(3)
        )
        _nonempty_text(identifier, "coverage identifier")
        _nonempty_text(status, "coverage status")
        _nonempty_text(disposition, "coverage disposition")
        rows.append((identifier, status, disposition))
    return tuple(rows)


def _coverage_stage_rows(coverage: str) -> tuple[tuple[int, str], ...]:
    if coverage.count("## Audit 3 stage gates") != 1 \
            or coverage.count("## Global records deliberately retained") != 1:
        raise ValueError("coverage must contain unique stage-gate delimiters")
    block = coverage.split("## Audit 3 stage gates", 1)[1].split(
        "## Global records deliberately retained", 1
    )[0]
    rows: list[tuple[int, str]] = []
    for line in block.splitlines():
        cells = tuple(cell.strip() for cell in line.split("|")[1:-1])
        if len(cells) != 4 or not cells[0].isdigit():
            continue
        work = int(cells[0])
        if not 47 <= work <= 67:
            continue
        if not cells[1] or not cells[2] or not cells[3]:
            raise ValueError(f"malformed Audit-3 stage row: {line!r}")
        rows.append((work, cells[3]))
    return tuple(rows)


def _compute_campaign_ledger_report(base: Path) -> CampaignLedgerReport:
    base = base.resolve()
    ledger = _strict_json_object(base / "theorem-ledger.json")
    coverage = (base / "audit-3-coverage.md").read_text(encoding="utf-8")
    records = ledger.get("records")
    artifact_index = ledger.get("artifact_index")
    if not isinstance(records, list) or not isinstance(artifact_index, dict):
        raise TypeError("the theorem ledger lacks records or artifact_index")

    coverage_rows = _coverage_parity_rows(coverage)
    coverage_ids = tuple(identifier for identifier, _status, _disp in coverage_rows)
    coverage_id_set = set(coverage_ids)

    schema_errors: list[str] = []
    if ledger.get("schema_version") != 1:
        schema_errors.append("schema_version must be 1")
    if ledger.get("audit3_completed_after_work") != 67:
        schema_errors.append("audit3_completed_after_work must be 67")
    if type(ledger.get("updated_after_work")) is not int \
            or ledger.get("updated_after_work") < 67:
        schema_errors.append("updated_after_work must be an integer at least 67")
    snapshot_digest = hashlib.sha256(
        "\n".join(sorted(coverage_ids)).encode()
    ).hexdigest()
    if len(coverage_ids) != 70 or len(coverage_id_set) != 70:
        schema_errors.append("Audit-3 coverage must have 70 unique identifiers")
    if len(coverage_ids) != 70 or snapshot_digest \
            != "dc343ab83cb033660cc84755d1a8d1eb308091de3396878d4d17050740d75063":
        schema_errors.append("Audit-3 identifier snapshot digest changed")
    status_vocabulary = ledger.get("status_vocabulary")
    markdown_vocabulary = ledger.get("markdown_disposition_vocabulary")
    dispositions = ledger.get("markdown_disposition_mapping")
    if not isinstance(status_vocabulary, list) \
            or any(type(status) is not str for status in status_vocabulary) \
            or len(status_vocabulary) != len(set(status_vocabulary)):
        schema_errors.append("status_vocabulary must be a unique string list")
        status_set: set[str] = set()
    else:
        status_set = set(status_vocabulary)
    if not isinstance(markdown_vocabulary, list) \
            or any(type(status) is not str for status in markdown_vocabulary) \
            or len(markdown_vocabulary) != len(set(markdown_vocabulary)):
        schema_errors.append(
            "markdown_disposition_vocabulary must be a unique string list"
        )
        markdown_set: set[str] = set()
    else:
        markdown_set = set(markdown_vocabulary)
    if not isinstance(dispositions, dict) or set(dispositions) != status_set \
            or any(type(value) is not str for value in dispositions.values()) \
            or not set(dispositions.values()) <= markdown_set:
        schema_errors.append("Markdown dispositions must map every machine status")
        dispositions = {}

    required_fields = {
        "id", "status", "object", "hypotheses", "quantifiers", "scope",
        "evidence", "permitted_wording",
    }
    record_map: dict[str, dict] = {}
    for index, record in enumerate(records):
        if not isinstance(record, dict):
            raise TypeError(f"theorem record {index} is not an object")
        identifier = record.get("id")
        if type(identifier) is not str or not identifier:
            raise TypeError("every theorem record needs a nonempty string identifier")
        if identifier in record_map:
            raise ValueError(f"duplicate theorem identifier {identifier!r}")
        record_map[identifier] = record
        if not required_fields <= set(record):
            schema_errors.append(f"record {identifier!r} lacks theorem-boundary fields")
        if record.get("status") not in status_set:
            schema_errors.append(f"record {identifier!r} has an undeclared status")
        if any(
            type(record.get(field)) is not str or not record.get(field)
            for field in ("object", "quantifiers", "scope", "permitted_wording")
        ):
            schema_errors.append(f"record {identifier!r} has malformed wording")
        hypotheses = record.get("hypotheses")
        if not isinstance(hypotheses, list) or any(
            type(item) is not str or not item for item in hypotheses
        ):
            schema_errors.append(f"record {identifier!r} has malformed hypotheses")
        evidence = record.get("evidence")
        if not isinstance(evidence, list) or not evidence \
                or any(type(item) is not str or not item for item in evidence):
            schema_errors.append(f"record {identifier!r} has malformed evidence")

    # Freeze the complete historical payload, not merely its identifier set.
    # The coverage rows are included in their documented order, while JSON
    # object keys are canonicalized.  Thus coordinated machine/Markdown drift
    # in any of the 70 records cannot evade the Audit-3 snapshot gate.
    if coverage_id_set <= set(record_map) \
            and coverage_id_set <= set(artifact_index):
        historical_payload = {
            "records": {
                identifier: record_map[identifier]
                for identifier in sorted(coverage_id_set)
            },
            "artifact_index": {
                identifier: artifact_index[identifier]
                for identifier in sorted(coverage_id_set)
            },
            "coverage_rows": coverage_rows,
        }
        historical_digest = hashlib.sha256(json.dumps(
            historical_payload, sort_keys=True, separators=(",", ":")
        ).encode()).hexdigest()
        if historical_digest \
                != "cfa9c8650028f46e52a8db96ac9ccf0edb52c4df060a27bd43e75af00efc427b":
            schema_errors.append(
                "complete Audit-3 record/artifact/coverage snapshot changed"
            )

    required = tuple(
        sorted({claim for stage in campaign_manifest() for claim in stage.claim_ids})
    )
    missing_records = tuple(claim for claim in required if claim not in record_map)
    missing_index = tuple(claim for claim in required if claim not in artifact_index)

    record_ids = set(record_map)
    artifact_ids = set(artifact_index)
    historical_record_ids = record_ids & coverage_id_set
    historical_artifact_ids = artifact_ids & coverage_id_set
    record_artifact_mismatch = tuple(sorted(
        historical_record_ids ^ historical_artifact_ids
    ))
    invalid_index: list[str] = []
    missing_paths: list[tuple[str, str]] = []
    evidence_missing_paths: list[tuple[str, str]] = []
    for identifier in sorted(coverage_id_set):
        paths = artifact_index.get(identifier)
        if type(identifier) is not str or not identifier \
                or not isinstance(paths, list) or not paths \
                or any(type(path) is not str or not path for path in paths) \
                or len(paths) != len(set(paths)):
            invalid_index.append(str(identifier))
            continue
        evidence = record_map.get(identifier, {}).get("evidence", [])
        for relative in paths:
            path = Path(relative)
            if path.is_absolute() or ".." in path.parts or not (base / path).is_file():
                missing_paths.append((identifier, relative))
            if not isinstance(evidence, list) or not any(
                relative in item
                for item in evidence if type(item) is str
            ):
                evidence_missing_paths.append((identifier, relative))

    duplicate_coverage = tuple(sorted(
        identifier for identifier in set(coverage_ids)
        if coverage_ids.count(identifier) != 1
    ))
    coverage_mismatch = tuple(sorted(
        (coverage_id_set - record_ids) | (coverage_id_set - artifact_ids)
    ))
    coverage_missing = tuple(
        claim for claim in required if coverage_ids.count(claim) != 1
    )
    status_mismatches: list[tuple[str, str, str, str, str]] = []
    for identifier, observed_status, observed_disposition in coverage_rows:
        record = record_map.get(identifier)
        if record is None:
            continue
        expected_status = record.get("status")
        expected_disposition = dispositions.get(expected_status)
        if (observed_status, observed_disposition) != (
            expected_status, expected_disposition
        ):
            status_mismatches.append((
                identifier,
                observed_status,
                observed_disposition,
                str(expected_status),
                str(expected_disposition),
            ))

    evidence_missing: list[tuple[str, str]] = []
    for stage in campaign_manifest():
        for claim in stage.claim_ids:
            if claim not in record_map or claim not in artifact_index:
                continue
            combined = tuple(record_map[claim].get("evidence", ())) + tuple(
                artifact_index[claim]
            )
            if not any(
                item == stage.log or item.startswith(stage.log + " ")
                for item in combined if type(item) is str
            ):
                evidence_missing.append((claim, stage.log))

    stage_rows = _coverage_stage_rows(coverage)
    stage_numbers = tuple(work for work, _status in stage_rows)
    expected_stages = set(range(47, 68))
    missing_stages = tuple(sorted(expected_stages - set(stage_numbers)))
    duplicate_stages = tuple(sorted(
        work for work in set(stage_numbers) if stage_numbers.count(work) != 1
    ))
    nonreviewed = tuple(
        (work, status) for work, status in stage_rows
        if status != "complete and independently reviewed"
    )

    return CampaignLedgerReport(
        str(base),
        len(historical_record_ids),
        len(historical_artifact_ids),
        len(coverage_rows),
        required,
        missing_records,
        missing_index,
        coverage_missing,
        record_artifact_mismatch,
        coverage_mismatch,
        duplicate_coverage,
        tuple(status_mismatches),
        tuple(sorted(invalid_index)),
        tuple(sorted(missing_paths)),
        tuple(sorted(evidence_missing_paths)),
        tuple(sorted(set(evidence_missing))),
        stage_rows,
        missing_stages,
        duplicate_stages,
        nonreviewed,
        tuple(schema_errors),
    )


def audit_campaign_ledger(root: str | Path) -> CampaignLedgerReport:
    """Check exact 70-row machine/human/artifact and stage-gate parity."""

    base = Path(root).resolve()
    result = _compute_campaign_ledger_report(base)
    if not result.verify():
        raise AssertionError("campaign ledger report failed independent replay")
    return result


def _strip_lean_comments_and_strings(text: str) -> str:
    """Remove nested Lean comments and strings while preserving newlines."""

    output: list[str] = []
    index = 0
    block_depth = 0
    line_comment = False
    in_string = False
    escaped = False
    while index < len(text):
        pair = text[index : index + 2]
        char = text[index]
        if line_comment:
            if char == "\n":
                line_comment = False
                output.append(char)
            else:
                output.append(" ")
            index += 1
            continue
        if block_depth:
            if pair == "/-":
                block_depth += 1
                output.extend("  ")
                index += 2
            elif pair == "-/":
                block_depth -= 1
                output.extend("  ")
                index += 2
            else:
                output.append("\n" if char == "\n" else " ")
                index += 1
            continue
        if in_string:
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == '"':
                in_string = False
            output.append("\n" if char == "\n" else " ")
            index += 1
            continue
        if pair == "--":
            line_comment = True
            output.extend("  ")
            index += 2
        elif pair == "/-":
            block_depth = 1
            output.extend("  ")
            index += 2
        elif char == '"':
            in_string = True
            output.append(" ")
            index += 1
        else:
            output.append(char)
            index += 1
    if block_depth or in_string:
        raise ValueError("unterminated Lean block comment or string")
    return "".join(output)


@dataclass(frozen=True)
class LeanTrustSurface:
    root: str
    paths: tuple[str, ...]
    declaration_counts: tuple[tuple[str, int], ...]
    forbidden_hits: tuple[tuple[str, str, int], ...]

    def verify(self) -> bool:
        if type(self.root) is not str or not self.root:
            return False
        try:
            canonical = _text_tuple(
                self.paths, "Lean trust paths", nonempty=True
            )
            replay = _compute_lean_trust_surface(Path(self.root), canonical)
        except (OSError, TypeError, ValueError):
            return False
        return self == replay

    @property
    def clean(self) -> bool:
        return (
            self.verify()
            and not self.forbidden_hits
            and len(self.paths) == len(self.declaration_counts) > 0
            and tuple(path for path, _count in self.declaration_counts)
            == self.paths
            and all(
                type(count) is int and count > 0
                for _path, count in self.declaration_counts
            )
        )


_FORBIDDEN_LEAN_DECLARATIONS = ("axiom", "sorry", "admit")


def _compute_lean_trust_surface(
    root: Path, canonical: tuple[str, ...]
) -> LeanTrustSurface:
    base = Path(root).resolve()
    counts: list[tuple[str, int]] = []
    hits: list[tuple[str, str, int]] = []
    for relative in canonical:
        path = Path(relative)
        if path.is_absolute() or ".." in path.parts or path.suffix != ".lean":
            raise ValueError("Lean trust paths must be workspace-relative .lean files")
        text = (base / path).read_text(encoding="utf-8")
        code = _strip_lean_comments_and_strings(text)
        declarations = len(
            re.findall(
                r"(?m)^\s*(?:noncomputable\s+)?(?:theorem|def|abbrev|inductive|structure)\s+",
                code,
            )
        )
        counts.append((relative, declarations))
        for token in _FORBIDDEN_LEAN_DECLARATIONS:
            for match in re.finditer(rf"\b{re.escape(token)}\b", code):
                hits.append((relative, token, code.count("\n", 0, match.start()) + 1))
    return LeanTrustSurface(str(base), canonical, tuple(counts), tuple(hits))


def audit_lean_trust_surface(
    root: str | Path, paths: Iterable[str]
) -> LeanTrustSurface:
    if not isinstance(paths, (tuple, list)):
        paths = tuple(paths)
    canonical = _text_tuple(tuple(paths), "Lean trust paths", nonempty=True)
    result = _compute_lean_trust_surface(Path(root), canonical)
    if not result.verify():
        raise AssertionError("Lean trust-surface report failed independent replay")
    return result


def theorem_scope() -> dict[str, tuple[str, ...]]:
    return {
        "unconditional": (
            "Work-48 evaluator/reifier equivalence for each exact scalar semantic-kernel hom-set",
            "separately typed replay of the fixed Work-56 ribbon, Work-57 state-sum, and Work-58 regular-boundary data",
            "quotient/fiber equality for any finite geometric presentation whose complete relation is exhaustively checked",
        ),
        "conditional": (
            "a declared geometric move quotient identifies with its semantic image if geometric-kernel completeness is supplied",
        ),
        "retained_negative_results": (
            "the displayed scalar equation panel is not used as a completeness theorem",
            "the Work-58 regular boundary ansatz specializes a=b=d_X and does not recover formal Phi",
            "Work 52 does not orient AC coherently and Work 63 is only a bounded induced classification",
        ),
        "not_claimed": (
            "one cartesian object carries the nontrivial fixed ribbon crossing as cartesian symmetry",
            "the implemented moves are exactly all universally valid geometric arithmetic relations",
            "a general algorithm for geometric kernels, realization spaces, or minimal carriers",
        ),
    }
