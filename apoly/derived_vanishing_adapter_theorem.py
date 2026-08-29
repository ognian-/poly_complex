"""Work 381b: earned Derived Vanishing Adapter Comparison Theorem.

The theorem separates a literal phase-decorated diagonal result from a
classical theorem-certified derived spine.  This distinction is part of the
statement, not a caveat appended after promotion.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json


IDENTIFIER = "Coh_poly/work381-derived-vanishing-adapter-theorem/v1"
EXPECTED_REPORT_DIGEST = "ccd458ed4272cf26898c7f40b7ad28d8bacb45f8bc2bfd0f9c666ef990e3900a"
TOURNAMENT_PIN = (
    "apoly/derived_vanishing_adapter_tournament.py",
    "7c8e3d81953083ef12c0cbe365c6c671955c75d6626b451737c9711922985caf",
    "Coh_poly/work381-derived-vanishing-adapter-tournament/v1",
    "567778d0967ccec9c908ca21dbe6c5d85153fb8c7b79a2d8bb2d6473ce31c4e9",
)


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class TheoremLevel:
    name: str
    scope: str
    source_object: str
    target_object: str
    comparison: str
    evidence_mode: str
    literal_chain_map: bool
    theorem_certified: bool
    canonical_on_bare_objects: bool
    retained_torsor_or_completion: str


LEVELS = (
    TheoremLevel(
        "phase-decorated-diagonal-realization",
        "z^n and finite Thom--Sebastiani sums of diagonal one-variable germs, n>=2 over C",
        "Jacobian top-form/Koszul cohomology",
        "reduced finite-fiber chains and their iterated joins",
        "scaled tensor Fourier character map",
        "literal chain quasi-isomorphism", True, True, False,
        "cyclic root phases, orientation, join suspension degree",
    ),
    TheoremLevel(
        "canonical-derived-spine",
        "isolated characteristic-zero complex hypersurface germs under the cited formal/analytic hypotheses",
        "matrix-factorization Hochschild/periodic-cyclic and twisted de Rham objects",
        "monodromic vanishing-cycle object",
        "MF/HP/HKR -> (Omega((u)),df wedge+u d) -> RH/V-filtered vanishing cycles",
        "classical theorem-certified derived zigzag", False, True, True,
        "u-adic/periodic completion, shifts, monodromy twist, orientation conventions",
    ),
)


@dataclass(frozen=True, slots=True)
class Clause:
    identifier: str
    hypotheses: tuple[str, ...]
    conclusion: str
    evidence_works: tuple[int, ...]
    evidence_mode: str
    exact: bool
    excluded_promotion: str


CLAUSES = (
    Clause(
        "ak-fourier-comparison",
        ("n>=2", "chosen cyclic ordering zeta^r of the fiber z^n=1",
         "Jacobian basis z^(m-1)dz, 1<=m<n"),
        "z^(m-1)dz maps to n^(-1) sum_r zeta^(-mr)[zeta^r]; this is a chain quasi-isomorphism onto the augmentation kernel, intertwines rotation monodromy, and carries residue to the scaled chain-dot pairing",
        (371, 374, 375), "literal", True,
        "no canonical map after the phase torsor is erased"),
    Clause(
        "thom-sebastiani-join",
        ("a,b>=2", "chosen phases in both finite fibers",
         "complete-bipartite join oriented from the a-fiber to the b-fiber"),
        "the tensor Fourier column (m,l) maps to (ab)^(-1) sum_(r,s) zeta_a^(-mr) zeta_b^(-ls)[r,s], giving a degree-one quasi-isomorphism to reduced join chains with product monodromy and residue pairing",
        (374, 376), "literal-to-join; classical theorem from analytic fiber to join", True,
        "the analytic Milnor-fiber-to-join arrow is not a locally constructed deformation"),
    Clause(
        "stabilization-and-associativity",
        ("the second factor is z^2 for stabilization", "or three phase-decorated finite fibers"),
        "the join map supplies the suspension degree, monodromy sign, residue factor 1/2, and oriented triple-join associator",
        (375, 376), "literal-to-join", True,
        "no general locally materialized Knorrer functor or analytic suspension map"),
    Clause(
        "object-per-degree-middle",
        ("polynomial differential forms", "df exact", "formal u parameter"),
        "df wedge and d anticommute, so D_u=df wedge+u d squares to zero and specializes at u=0 to the Koszul carrier",
        (372, 373), "literal bicomplex", True,
        "finite slices do not materialize the u-adic or Laurent completion"),
    Clause(
        "canonical-derived-comparison",
        ("isolated complex hypersurface germ", "characteristic zero",
         "formal/analytic and completion hypotheses of the cited MF/HKR and V-filtered theorems"),
        "the matrix-factorization cyclic object, completed twisted de Rham object, and monodromic vanishing-cycle object form a canonical derived zigzag with shifts, completion, and monodromy stored in its type",
        (373, 378), "external classical theorem certificates", True,
        "zero general literal bar/HKR or RH chain matrices are claimed"),
    Clause(
        "pairing-boundary",
        ("phase and volume orientation retained", "A_k or tested diagonal Fermat sector"),
        "intersection/Seifert, residue, and leading higher-residue pairings agree under the explicit comparison; full higher u-coefficients belong to the external categorical theorem",
        (374, 378), "literal leading coefficient plus theorem certificate", True,
        "full locally materialized higher-residue series"),
    Clause(
        "systems-character-stratification",
        ("transverse finite system (x^a-1,y^b-1)", "dual Cayley multipliers"),
        "the ab Fourier modes split as 1+(a-1)+(b-1)+(a-1)(b-1); the final interior sector is exactly the Thom--Sebastiani join sector and equation changes act dually on multipliers",
        (377,), "literal finite-system algebra", True,
        "singular ICIS points, whose multiplier kernel makes the naive Cayley locus nonisolated"),
    Clause(
        "characteristic-fork",
        ("positive characteristic p",),
        "matrix factorizations and mixed square-zero carriers survive; tame Fourier schemas survive after splitting when p does not divide n, while Cartier classes and inseparable degrees force a new etale/crystalline/l-adic comparison theorem",
        (379,), "literal algebraic boundary", True,
        "complex analytic EML/RH or an actual wild R Phi object"),
    Clause(
        "symbolic-and-coherent-lift",
        ("affine exponent schemas", "phase, theorem, and characteristic guards retained"),
        "the direct and join maps, carriers, system strata, proof cells, and four-literal/two-theorem comparison cubes lift coefficientwise to twelve trillion members without materialization",
        (378, 380), "virtual theorem", True,
        "a four-cell filler; five facets remain open"),
)


@dataclass(frozen=True, slots=True)
class ClassicalRoute:
    identifier: str
    certificate: str
    role: str
    locally_materialized: bool


CLASSICAL_ROUTES = (
    ClassicalRoute("MF-cyclic-HKR", "arXiv:1212.2859",
                   "matrix-factorization Hochschild/periodic cyclic to twisted forms and vanishing cohomology", False),
    ClassicalRoute("higher-residue", "arXiv:1306.4878",
                   "categorical pairing to higher residue pairing", False),
    ClassicalRoute("microlocal-twisted", "arXiv:1212.0436",
                   "formal microlocal twisted de Rham formula for vanishing cycles", False),
    ClassicalRoute("derived-v-filtered", "arXiv:2310.09979",
                   "derived V-filtered comparison of formal twisted de Rham and vanishing cycles", False),
    ClassicalRoute("Sebastiani--Thom", "classical Sebastiani--Thom theorem",
                   "analytic Milnor fiber of a sum to the join model", False),
)


@dataclass(frozen=True, slots=True)
class PriorObstructionResolution:
    predecessor: str
    predecessor_missing_weight: int
    predecessor_obstruction: str
    bounded_literal_resolution: str
    bounded_literal_obstruction_discharged: bool
    universal_direct_map_constructed: bool
    general_derived_resolution: str
    general_derived_obstruction_discharged: bool
    current_withheld_weight: int
    current_withheld_criterion: str
    same_obstruction_as_predecessor: bool


PRIOR_RESOLUTION = PriorObstructionResolution(
    "Theory 23 / Work 369", 8,
    "rank agreement without a natural geometric Jacobian-to-vanishing comparison",
    "literal phase-decorated A_k Fourier maps and their diagonal join tensors",
    True, False,
    "canonical completed derived zigzag through MF/cyclic and twisted de Rham theory",
    True, 8, "full locally materialized higher-residue pairing",
    False,
)


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    tournament_pin: tuple[str, str, str, str]
    tournament_pin_ok: bool
    theorem_name: str
    selected_mediator: str
    levels: tuple[TheoremLevel, ...]
    clauses: tuple[Clause, ...]
    classical_routes: tuple[ClassicalRoute, ...]
    prior_resolution: PriorObstructionResolution
    literal_theorem_levels: int
    theorem_certified_levels: int
    exact_clauses: int
    locally_materialized_classical_arrows: int
    universal_literal_map_claimed: bool
    general_icis_claimed: bool
    characteristic_p_rh_claimed: bool
    full_higher_residue_materialized: bool
    independent_review_complete: bool
    rule: str
    conclusion: str
    digest: str


def build_report():
    return _seal(Report(
        IDENTIFIER, TOURNAMENT_PIN, _sha(TOURNAMENT_PIN[0]) == TOURNAMENT_PIN[1],
        "Derived Vanishing Adapter Comparison Theorem",
        "canonical-derived-zigzag", LEVELS, CLAUSES, CLASSICAL_ROUTES,
        PRIOR_RESOLUTION, sum(row.literal_chain_map for row in LEVELS),
        sum(row.theorem_certified for row in LEVELS),
        sum(row.exact for row in CLAUSES),
        sum(row.locally_materialized for row in CLASSICAL_ROUTES),
        False, False, False, False, False, "freeze evidence, not ontology",
        "a literal phase-decorated Fourier/join theorem now realizes Jacobian forms as monodromic paired vanishing-chain models throughout the diagonal sector, while the general characteristic-zero statement is a canonical completed derived zigzag through matrix-factorization cyclic and twisted de Rham objects; this discharges the prior rank-without-map obstruction on the explicit sector and at derived level globally, without claiming a universal direct chain formula",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.tournament_pin_ok
        and report.theorem_name == "Derived Vanishing Adapter Comparison Theorem"
        and report.selected_mediator == "canonical-derived-zigzag"
        and len(report.levels) == 2 and report.literal_theorem_levels == 1
        and report.theorem_certified_levels == 2
        and len(report.clauses) == report.exact_clauses == 9
        and len(report.classical_routes) == 5
        and report.locally_materialized_classical_arrows == 0
        and report.prior_resolution.predecessor_missing_weight == 8
        and report.prior_resolution.bounded_literal_obstruction_discharged
        and not report.prior_resolution.universal_direct_map_constructed
        and report.prior_resolution.general_derived_obstruction_discharged
        and report.prior_resolution.current_withheld_weight == 8
        and not report.prior_resolution.same_obstruction_as_predecessor
        and not report.universal_literal_map_claimed
        and not report.general_icis_claimed
        and not report.characteristic_p_rh_claimed
        and not report.full_higher_residue_materialized
        and not report.independent_review_complete
        and report.rule == "freeze evidence, not ontology"
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 381 derived vanishing adapter theorem")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
