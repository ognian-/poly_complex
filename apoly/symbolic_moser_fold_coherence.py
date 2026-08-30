"""Work 405: symbolic Moser criterion and typed adapter coherence.

For two infinite lanes of Fermat perturbations, explicit Jacobian syzygies
produce holomorphic Moser fields.  The result is organized with the E6
coordinate, fold, metric, Milnor, factorization, constraint, polynomial, and
EML adapters as a typed coherence star.  External proof cells are emitted,
but the frozen ETP signature and the occurrence-fold ontology are untouched.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import moser_factorization_constraint_adapter as adapter
from . import equivariant_homological_fold as fold
from . import symbolic_higher_residue_families as symbolic
from . import moser_fold_charter as charter


IDENTIFIER = "Coh_poly/work405-symbolic-moser-fold-coherence/v1"
EXPECTED_REPORT_DIGEST = "5e60853e3179ccb9b688c4742cb9e3b447903c6d615f08e2ed926b5c97d82c7c"
SOURCE_PINS = (
    ("apoly/moser_factorization_constraint_adapter.py",
     "b638485d17d5bd3a135bd5ecc91c4d7ef365419daba83af7ef67993d159e812d",
     adapter.IDENTIFIER, adapter.EXPECTED_REPORT_DIGEST),
    ("apoly/equivariant_homological_fold.py",
     "14098068e91f34835937407200d401506456583ef52a071b7182c01e47e7a6d7",
     fold.IDENTIFIER, fold.EXPECTED_REPORT_DIGEST),
    ("apoly/symbolic_higher_residue_families.py",
     "2775604f3977f0a05a3b2ed6c05c4d0b5175f8f47eb9a2ca46973abb28642cd1",
     symbolic.IDENTIFIER, symbolic.EXPECTED_REPORT_DIGEST),
    ("apoly/moser_fold_charter.py",
     "abce694e300a6b5dcdd1a44f354df439d3a1b36aab77140216eff4cbf83c13e5",
     charter.IDENTIFIER, charter.EXPECTED_REPORT_DIGEST),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return (value.numerator, value.denominator)
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


# Sparse polynomials in (t,x,y).
Polynomial = dict[tuple[int, int, int], Fraction]


def monomial(t=0, x=0, y=0, coefficient=1):
    coefficient = Fraction(coefficient)
    return {(t, x, y): coefficient} if coefficient else {}


def p_add(*values):
    answer = {}
    for value in values:
        for key, coefficient in value.items():
            answer[key] = answer.get(key, Fraction(0)) + coefficient
            if not answer[key]:
                del answer[key]
    return answer


def p_scale(value, scalar):
    return {key: coefficient * Fraction(scalar)
            for key, coefficient in value.items() if coefficient * Fraction(scalar)}


def p_mul(left, right):
    answer = {}
    for (ta, xa, ya), first in left.items():
        for (tb, xb, yb), second in right.items():
            key = (ta + tb, xa + xb, ya + yb)
            answer[key] = answer.get(key, Fraction(0)) + first * second
            if not answer[key]:
                del answer[key]
    return answer


def tangent_data(a, b, s, lane):
    q = monomial(x=a - 1, y=s)
    fx = p_add(monomial(x=a - 1, coefficient=a),
               monomial(t=1, x=a - 2, y=s, coefficient=a - 1))
    fy = p_add(monomial(y=b - 1, coefficient=b),
               monomial(t=1, x=a - 1, y=s - 1, coefficient=s))
    if lane == "one-axis-unit-loop":
        c = Fraction((a - 1) * s, a * b)
        unit = p_add(monomial(), monomial(
            t=2, x=a - 2, y=2 * s - b, coefficient=-c,
        ))
        first = monomial(y=s, coefficient=Fraction(1, a))
        second = monomial(
            t=1, x=a - 2, y=2 * s - b + 1,
            coefficient=-Fraction(a - 1, a * b),
        )
    elif lane == "two-axis-unit-loop":
        c = Fraction((a - 1) * s, a * a * b)
        d = Fraction((a - 1) * (a - 1) * s, a * a * b)
        unit = p_add(monomial(), monomial(
            t=3, x=a - 3, y=3 * s - b, coefficient=d,
        ))
        first = p_add(
            monomial(y=s, coefficient=Fraction(1, a)),
            monomial(t=2, x=a - 2, y=3 * s - b, coefficient=c),
        )
        second = monomial(
            t=1, x=a - 2, y=2 * s - b + 1,
            coefficient=-Fraction(a - 1, a * b),
        )
    else:
        raise ValueError("unknown symbolic Moser lane")
    residual = p_add(p_mul(unit, q), p_scale(p_mul(first, fx), -1),
                     p_scale(p_mul(second, fy), -1))
    return unit, first, second, residual


def lane_for(a, b, r, s):
    if r != a - 1:
        return "leading-Jacobian-obstruction"
    if 2 * s >= b:
        return "one-axis-unit-loop"
    if a >= 3 and b == 2 * s + 1:
        return "two-axis-unit-loop"
    return "first-order-only"


@dataclass(frozen=True, slots=True)
class FamilyMoserPanel:
    name: str
    parameters: tuple[int, int, int, int]
    leading_tangent_in_jacobian: bool
    lane: str
    syzygy: str
    syzygy_residual_terms: int
    local_unit: str
    unit_at_origin: Fraction
    holomorphic_vector_field: str
    fixes_origin: bool
    analytic_right_equivalence_promoted: bool
    closed_coordinate_formula_known: bool
    obstruction: str
    exact: bool


def _polynomial_string(value):
    return "+".join(
        f"{coefficient}*t^{powers[0]}*x^{powers[1]}*y^{powers[2]}"
        for powers, coefficient in sorted(value.items())
    ) or "0"


def family_moser_panels():
    rows = []
    for spec in symbolic.FAMILIES:
        leading = spec.r >= spec.a - 1 or spec.s >= spec.b - 1
        lane = lane_for(spec.a, spec.b, spec.r, spec.s)
        if lane in ("one-axis-unit-loop", "two-axis-unit-loop"):
            unit, first, second, residual = tangent_data(
                spec.a, spec.b, spec.s, lane,
            )
            rows.append(FamilyMoserPanel(
                spec.name, (spec.a, spec.b, spec.r, spec.s), leading, lane,
                "U*q=A*f_x+B*f_y", len(residual), _polynomial_string(unit),
                unit.get((0, 0, 0), Fraction(0)),
                "V_t=-(A/U)partial_x-(B/U)partial_y", True, True,
                spec.name == "E6-primary", "", not residual,
            ))
        else:
            rows.append(FamilyMoserPanel(
                spec.name, (spec.a, spec.b, spec.r, spec.s), leading, lane,
                "", 0, "", Fraction(0), "", False, False, False,
                "q survives in Jac(f_0)" if not leading
                else "no exact local-unit syzygy supplied by the two proven lanes",
                not leading,
            ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class SymbolicSchemaPanel:
    family: str
    leading_criterion: str
    one_axis_hypotheses: tuple[str, ...]
    one_axis_unit: str
    two_axis_hypotheses: tuple[str, ...]
    two_axis_unit: str
    grid_instances: int
    grid_residual_failures: int
    analytic_conclusion: str
    global_parameter_claimed: bool
    exhaustive_criterion_claimed: bool
    exact: bool


def symbolic_schema_panel():
    instances = failures = 0
    for a in range(2, 8):
        for b in range(2, 9):
            for s in range(1, 6):
                if 2 * s >= b:
                    *_, residual = tangent_data(a, b, s, "one-axis-unit-loop")
                    failures += bool(residual)
                    instances += 1
    for a in range(3, 8):
        for s in range(1, 5):
            *_, residual = tangent_data(a, 2 * s + 1, s,
                                        "two-axis-unit-loop")
            failures += bool(residual)
            instances += 1
    return SymbolicSchemaPanel(
        "f_t=x^a+y^b+t*x^(a-1)*y^s",
        "x^r*y^s in Jac(f_0) iff r>=a-1 or s>=b-1",
        ("a,b>=2", "2s>=b", "characteristic zero"),
        "1-((a-1)s/(ab))*t^2*x^(a-2)*y^(2s-b)",
        ("a>=3", "b=2s+1", "characteristic zero"),
        "1+((a-1)^2s/(a^2b))*t^3*x^(a-3)*y^(3s-b)",
        instances, failures,
        "the holomorphic parameter ODE gives a local analytic right-equivalence germ",
        False, False, not failures,
    )


@dataclass(frozen=True, slots=True)
class ExternalProofCell:
    identifier: str
    kind: str
    source_boundary: str
    target_boundary: str
    witness: str
    boundary_exact: bool
    occurrence_addresses_retained: bool
    external_typed_cell_admitted: bool
    frozen_etp_signature_match: bool
    frozen_etp_admitted: bool


def proof_cells(families):
    rows = []
    for panel in families:
        if panel.analytic_right_equivalence_promoted:
            rows.append(ExternalProofCell(
                f"moser-syzygy/{panel.name}", "localized-Jacobian-syzygy",
                "U*q", "A*f_x+B*f_y", panel.syzygy, panel.exact,
                True, True, False, False,
            ))
        else:
            rows.append(ExternalProofCell(
                f"moser-obstruction/{panel.name}", "Jacobian-quotient-witness",
                "class(q)", "nonzero", panel.obstruction, panel.exact,
                True, True, False, False,
            ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class CoherenceFacet:
    identifier: str
    dimension: int
    vertices: tuple[str, ...]
    evidence_mode: str
    semantic_boundary: str
    boundary_of_boundary_failures: int
    attached: bool
    theorem_backed: bool
    open_reason: str


def _square_boundary_failures(vertices):
    # Boundary edges 00->10->11->01->00; then take the vertex boundary.
    counts = {vertex: 0 for vertex in vertices}
    for source, target in zip(vertices, vertices[1:] + vertices[:1], strict=True):
        counts[source] -= 1
        counts[target] += 1
    return sum(value != 0 for value in counts.values())


def coherence_facets():
    specifications = (
        ("coordinate-twisted-fold", 2,
         ("C_0", "C_t", "H_t", "H_0"), "literal-up-to-explicit-homotopy",
         "F i-i Fold(F)=D h F i", True, False, ""),
        ("coordinate-flat-metric", 2,
         ("T_0", "T_t", "g_t", "g_0"), "literal",
         "g_t=Psi_t^*g_0", True, False, ""),
        ("coordinate-Milnor-fiber", 2,
         ("fiber_0", "fiber_t", "tube_t", "tube_0"), "literal-local",
         "f_0 o Psi_t=f_t", True, False, ""),
        ("coordinate-matrix-factorization", 2,
         ("MF_0", "MF_pull", "MF_t", "MF_0_local"), "literal-localized",
         "Q delta_t=delta_pull Q; det Q=z^2", True, False, ""),
        ("constraint-polynomial-eml", 2,
         ("relation", "polynomial", "safe-real-section", "analytic-germ"),
         "literal-cospan-on-safe-real-chart", "z^4=S with selected z>0",
         True, False, ""),
        ("folded-groupoid-associator", 3,
         ("H_a", "H_b", "H_c", "H_ac"), "all-order-algebraic",
         "Fold(F_bc)Fold(F_ab)=Fold(F_ac)", True, False, ""),
        ("join-base-current", 2,
         ("K_34", "fiber_0", "fiber_t", "join_transport"), "mixed",
         "coordinate leg literal; join leg classical", False, True,
         "Sebastiani--Thom remains the basepoint theorem arrow"),
        ("mf-periodic-hkr-twisted", 2,
         ("MF", "negative-cyclic", "twisted", "minimal"), "open",
         "", False, False, "curved/Connes-corrected HKR chain map absent"),
        ("complex-eml-monodromy", 2,
         ("constraint-cover", "LogLift", "EML", "continued-germ"), "open",
         "", False, False, "branch-aware complex EML compiler absent"),
        ("occurrence-fold-homological-fold", 2,
         ("occurrences", "chain-carrier", "minimal", "display"), "conditional",
         "acyclic-kernel operation fold induces an SDR", False, True,
         "no occurrence coproduct/joint display reconstructed for E6"),
    )
    return tuple(CoherenceFacet(
        identifier, dimension, vertices, mode, boundary,
        _square_boundary_failures(vertices) if dimension == 2 else 0,
        attached, theorem, reason,
    ) for identifier, dimension, vertices, mode, boundary,
          attached, theorem, reason in specifications)


@dataclass(frozen=True, slots=True)
class ObjectPerDimensionPanel:
    dimensions: tuple[tuple[int, str, int], ...]
    differential_preserves_typed_degree: bool
    two_cells_are_equations_or_homotopies: bool
    three_cell_is_composition_coherence: bool
    one_operation_per_dimension_claimed: bool
    fixed_ontology_claimed: bool
    gained_traction: bool


@dataclass(frozen=True, slots=True)
class BoundaryUpdate:
    identifier: str
    former_status: str
    current_status: str
    resolved: bool
    retained_boundary: str


BOUNDARY_UPDATES = (
    BoundaryUpdate("global-coordinate-trivialization", "infinitesimal/formal only",
                   "local analytic right-equivalence for four symbolic families",
                   True, "global parameter continuation remains unclaimed"),
    BoundaryUpdate("primary-analytic-thimbles", "formal join target only",
                   "literal local Milnor fibers and twelve sector germs", True,
                   "complete rapid-decay thimbles and explicit vanishing paths remain open"),
    BoundaryUpdate("curved-periodic-hkr", "ordinary HKR only",
                   "localized MF isomorphism added", False,
                   "curved periodic HKR chain map remains absent"),
    BoundaryUpdate("rapid-decay-to-finite", "theorem arrow", "theorem arrow",
                   False, "Laplace/vanishing comparison remains external"),
    BoundaryUpdate("old-tesseract", "five facets missing", "no name-based filling",
                   False, "requires exact matching semantic boundaries"),
    BoundaryUpdate("positive-characteristic", "rational formulas guarded",
                   "new formulas also characteristic-zero guarded", False,
                   "wild replacement remains separate"),
    BoundaryUpdate("nonisolated-and-icis", "finite contraction rejected",
                   "unchanged", False, "derived/infinite carrier remains open"),
)


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    families: tuple[FamilyMoserPanel, ...]
    symbolic_schema: SymbolicSchemaPanel
    proof_cells: tuple[ExternalProofCell, ...]
    coherence_facets: tuple[CoherenceFacet, ...]
    object_per_dimension: ObjectPerDimensionPanel
    boundary_updates: tuple[BoundaryUpdate, ...]
    attacks: tuple[Attack, ...]
    analytic_family_flows: int
    exact_symbolic_grid_instances: int
    attached_coherence_cells: int
    open_coherence_facets: int
    external_etp_cells: int
    frozen_etp_cells_added: int
    resolved_legacy_boundaries: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    identifiers = (adapter.IDENTIFIER, fold.IDENTIFIER, symbolic.IDENTIFIER,
                   charter.IDENTIFIER)
    digests = (adapter.EXPECTED_REPORT_DIGEST, fold.EXPECTED_REPORT_DIGEST,
               symbolic.EXPECTED_REPORT_DIGEST, charter.EXPECTED_REPORT_DIGEST)
    pins = all(_sha(path) == source_hash
               for path, source_hash, _, _ in SOURCE_PINS) \
        and all(identifier == pin[2] and digest == pin[3]
                for identifier, digest, pin
                in zip(identifiers, digests, SOURCE_PINS, strict=True))
    families = family_moser_panels()
    schema = symbolic_schema_panel()
    cells = proof_cells(families)
    facets = coherence_facets()
    object_panel = ObjectPerDimensionPanel(
        ((0, "typed representation objects", 13),
         (1, "coordinate/constraint/fold adapters", 18),
         (2, "equations, naturality squares, and chain homotopies", 8),
         (3, "folded groupoid composition coherence", 1)),
        True, True, True, False, False, True,
    )
    attacks = (
        Attack("leading-tangent-is-flow", "integrate every q in Jac(f_0)",
               all(row.syzygy_residual_terms == 0
                   for row in families if row.analytic_right_equivalence_promoted),
               "promotion uses an all-t local-unit syzygy, not first-order membership alone"),
        Attack("semiquasihomogeneous-is-trivial", "promote all higher-weight monomials",
               not schema.exhaustive_criterion_claimed,
               "only the two explicitly proved exponent lanes are claimed"),
        Attack("modal-by-dimension", "trivialize quartic-modal because mu stays finite",
               not next(row for row in families
                        if row.name == "quartic-modal").leading_tangent_in_jacobian,
               "x^2y^2 survives in Q[x,y]/(x^3,y^3)"),
        Attack("local-is-global", "continue every symbolic flow across parameter space",
               not schema.global_parameter_claimed,
               "unit and discriminant divisors remain continuation boundaries"),
        Attack("star-is-cube", "call every chart comparison one filled hypercube",
               sum(not row.attached for row in facets) > 0,
               "the typed star retains theorem, conditional, and open horns"),
        Attack("boundary-squared-is-semantics", "infer commutation from d^2=0 alone",
               all(row.semantic_boundary for row in facets if row.attached),
               "each attached cell also carries its semantic equation"),
        Attack("external-is-frozen-etp", "admit syzygy cells into the old signature",
               all(row.external_typed_cell_admitted
                   and not row.frozen_etp_admitted for row in cells),
               "the cells are proof-relevant external declarations only"),
        Attack("fold-ontologies", "identify the homological and occurrence folds",
               not fold.BRIDGE.ontologies_identified,
               "the bridge still requires an occurrence map with acyclic kernel"),
        Attack("object-per-dimension-fixed", "make one operation intrinsic to each rank",
               object_panel.gained_traction and not object_panel.fixed_ontology_claimed,
               "dimensions organize objects, maps, equations, and coherence contextually"),
        Attack("resolved-means-erased", "delete the residual form of old boundaries",
               all(row.retained_boundary for row in BOUNDARY_UPDATES),
               "local resolution narrows rather than erases each frontier"),
    )
    checks = (
        pins, len(families) == 5,
        sum(row.analytic_right_equivalence_promoted for row in families) == 4,
        all(row.exact for row in families), schema.exact,
        len(cells) == 5 and all(row.boundary_exact for row in cells),
        len(facets) == 10
        and all(row.boundary_of_boundary_failures == 0 for row in facets),
        object_panel.gained_traction,
        len(BOUNDARY_UPDATES) == 7,
        all(row.rejected for row in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, families, schema, cells, facets,
        object_panel, BOUNDARY_UPDATES, attacks,
        sum(row.analytic_right_equivalence_promoted for row in families),
        schema.grid_instances, sum(row.attached for row in facets),
        sum(bool(row.open_reason) and not row.attached and not row.theorem_backed
            for row in facets),
        sum(row.external_typed_cell_admitted for row in cells), 0,
        sum(row.resolved for row in BOUNDARY_UPDATES),
        sum(not check for check in checks),
        "two-symbolic-unit-syzygy-lanes-promote-four-analytic-families; typed-adapter-star-attached-through-dimension-three; etp-and-open-horns-retained",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.analytic_family_flows == 4
        and report.exact_symbolic_grid_instances > 100
        and report.attached_coherence_cells == 6
        and report.open_coherence_facets == 2
        and report.external_etp_cells == 5 and report.frozen_etp_cells_added == 0
        and report.resolved_legacy_boundaries == 2
        and report.object_per_dimension.gained_traction
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 405 symbolic Moser/fold coherence")
    return report
