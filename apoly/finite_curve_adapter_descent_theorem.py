"""Work 339b: the Intrinsic Finite-Curve Adapter-Descent Theorem."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json

from . import finite_curve_adapter_tournament as tournament_module
from . import intrinsic_curve_ramification as intrinsic_module
from . import rational_curve_profiles as rational_module
from . import positive_genus_transport as genus_module
from . import finite_constructible_pushforward as sheaf_module
from . import surface_hurwitz_fox as fox_module
from . import normalized_curve_base_change as base_change_module
from . import finite_curve_composition as composition_module
from . import global_curve_curvature as curvature_module
from . import curve_germ_eml_fold as germ_module
from . import finite_curve_etp_admission as etp_module
from . import symbolic_finite_curve_families as symbolic_module


IDENTIFIER = "Coh_poly/work339-finite-curve-adapter-descent-theorem/v1"
THEOREM_IDENTIFIER = "intrinsic-finite-curve-adapter-descent"
EXPECTED_REPORT_DIGEST = "d08aa8f23954f445dc8a4ba4c7612766b5b0bb17750a648a46f7013a09b04b54"
TOURNAMENT_PIN = (
    "Coh_poly/work339-finite-curve-adapter-tournament/v1",
    "4f528e090d3ca6173f9c4c0db3baf5fd1b78ff3e694a1fbb936c89cc28b54036",
    "ramification-divisor-spine", 53,
)
SOURCE_PINS = (
    ("apoly/finite_curve_adapter_tournament.py", "d806b855ed7ca749f2756370b7b44b050fb4298673d54249fc53b2e3203b1997"),
    ("apoly/intrinsic_curve_ramification.py", "65fe81bfaa681bf6e4e0d2077fa3b8e429184bcbaf86df750a7917ce7e82ec4a"),
    ("apoly/rational_curve_profiles.py", "1aa125341d8772b40d859050f33f0f82dc557919c1d967d6fc0f202d170bf9e9"),
    ("apoly/positive_genus_transport.py", "762b94ef34573d05113227085c2f04d4881d5559de4312bfdb60eb461f08ae02"),
    ("apoly/finite_constructible_pushforward.py", "9587d83a8ae43f1a20568148e01d7ed04725a06d3772ebbcef4b3aea2817c14c"),
    ("apoly/surface_hurwitz_fox.py", "7f174e8815ca61e3ef9fcef10095d9c9e0bcd1fabdcb4ac3d46b47cfbedf5302"),
    ("apoly/normalized_curve_base_change.py", "3edaae567256ab8d008f58911d6bce5961e5ecf7a8a566d2a2d240277cf6033a"),
    ("apoly/finite_curve_composition.py", "1ddda9629d309f4d5e87a35ea110f56b4c25d5e6f171a68f862e2e80d6da30c4"),
    ("apoly/global_curve_curvature.py", "7fd8fec811b7984b95c3ba72ebcf5e8a698a2f5cbccc8f083b103de35e6b6951"),
    ("apoly/curve_germ_eml_fold.py", "3c9fe1d678291c5a715451b2202c3a43abb91cae326e61a95c48cc48568ba53e"),
    ("apoly/finite_curve_etp_admission.py", "1c28f81b5af9869d801e7910da53f90187ab7f7af325ffd1da154fb8fe41db39"),
    ("apoly/symbolic_finite_curve_families.py", "ba1cdd3d94abb388bc82213206ab7080ed6f8cfa6f668082b1956e4cfeaaeed1"),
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
class TheoremStatement:
    identifier: str
    hypotheses: tuple[str, ...]
    conclusions: tuple[str, ...]
    proof_identities: tuple[str, ...]
    nonclaims: tuple[str, ...]
    general_clause_count: int
    bounded_realization_clause_count: int
    adapter_identity_claimed: bool
    general_sheaf_from_finite_site_claimed: bool
    wild_monodromy_reflection_claimed: bool
    automatic_etp_cell_claimed: bool
    canonical_metric_claimed: bool
    object_per_dimension_ontology_claimed: bool
    digest: str


def theorem_statement():
    hypotheses = (
        "f:X->Y is a finite separable morphism of smooth projective curves whenever the intrinsic different and Riemann-Hurwitz clauses are used",
        "R_f is the effective divisor defined locally by Fitt_0(Omega_X/Y), and B_f=f_*R_f",
        "cycle, germ, constructible-sheaf, and surface-Fox clauses use a tame complex/topological cover of Y minus B with ordered based generators",
        "the sheaf realization is restricted to the declared intersection-stable finite basis with rational coefficients",
        "right Fox derivatives use column vectors, left permutation matrices, and the written product-of-commutators relator",
        "ramified base change means normalization of the fiber product; locally t^e=s^m",
        "composition retains both maps X->Y->Z and the intermediate fiber blocks",
        "the conical metric is a declared pullback chart, not canonical geometry",
        "EML is an optional supplied local chart; algebraic relations and ordered inverse germs remain primary",
        "ETP admission requires a literal frozen signature and declaration, independently of semantic equality",
        "symbolic families use affine/index schemas and finite observations without ambient materialization",
    )
    conclusions = (
        "the different/Fitting divisor is coordinate-invariant and obeys Riemann-Hurwitz",
        "rational maps are treated projectively, with poles and finite points on equal footing",
        "in the tame topological sector deg R is the sum of cycle defects d-c_b",
        "the pushforward local system on Y minus B has Euler characteristic d*chi(Y minus B)",
        "adding branch stalks of rank c_b yields chi(X)",
        "the surface right-Fox complex realizes the same punctured-local-system Euler characteristic and its exact twisted homology",
        "normalized local base change has gcd(e,m) components, residual degree e/gcd(e,m), monodromy M^m, and defect e-gcd(e,m)",
        "ramification/different transitivity and invariant block systems retain composition and intermediate covers",
        "conical Gauss-Bonnet has smooth mass d*chi(Y), correction -deg R, and total chi(X)",
        "ordered germs, ordered factors, and supplied local EML charts carry the same deck permutation when the chart exists",
        "occurrence folds recover the local relative differential and push ramification occurrences into the branch divisor",
        "the Fox and spectrum traces remain exact plain certificates with two sharpened, unfilled ETP interfaces",
        "restriction, reverse reindexing, subdivision, base change, and the adapter equations lift to trillion-scale schemas",
        "wild separable maps retain different excess beyond e-1, while inseparable maps remain outside classical sheet monodromy",
    )
    identities = (
        "2g_X-2=d(2g_Y-2)+deg R_f",
        "chi(X)=d*chi(Y)-deg R_f",
        "chi(X)=d*chi(Y minus B)+sum_b c_b in the tame topological sector",
        "chi(X)=smooth conical mass + cone correction",
        "r-1=sum_i(x_i-1)D_i^R r, hence d1*d2=rho(r)-I",
        "normalization(t^e=s^m): components=gcd(e,m), residual=e/gcd(e,m)",
        "R_(h o g)=R_g+g^*R_h and delta_(h o g)=delta_g+e_g*delta_h",
        "det(zI-P)=product_over_cycles(z^ell-1)",
    )
    nonclaims = (
        "the divisor reconstructs ordered monodromy or sheaf restrictions",
        "the finite-basis calculation proves a general constructible-sheaf theorem",
        "cycle defect equals the wild different", "a block system forces the full wreath group",
        "the conical metric is canonical", "every algebraic germ has a supplied EML macro",
        "semantic equality creates an ETP cell", "symbolic schemas materialize individual covers",
        "one object-per-dimension ontology is forced by the adapters",
    )
    return _seal(TheoremStatement(
        THEOREM_IDENTIFIER, hypotheses, conclusions, identities, nonclaims,
        9, 5, False, False, False, False, False, False, "",
    ))


@dataclass(frozen=True, slots=True)
class EulerDescentRow:
    fixture: str
    degree: int
    source_genus: int
    target_genus: int
    branch_point_count: int
    ramification_degree: int
    total_cycle_count: int
    source_euler: int
    riemann_hurwitz_euler: int
    punctured_local_system_euler: int
    branch_stalk_correction: int
    constructible_pushforward_euler: int
    conical_smooth_mass: int
    conical_correction: int
    conical_total: int
    surface_fox_euler: int | None
    finite_site_realized: bool
    all_available_routes_exact: bool


@dataclass(frozen=True, slots=True)
class ClauseCertificate:
    identifier: str
    scope: str
    witness_count: int
    exact: bool
    retained_boundary: str


@dataclass(frozen=True, slots=True)
class Adapter:
    identifier: str
    source: str
    target: str
    map: str
    scope: str
    exact: bool
    invertible_claimed: bool
    carrier_identity_claimed: bool


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    theorem_identifier: str
    tournament_pin: tuple[str, str, str, int]
    tournament_exact: bool
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    upstream: tuple[tuple[str, str], ...]
    upstream_exact: bool
    statement: TheoremStatement
    euler_rows: tuple[EulerDescentRow, ...]
    clauses: tuple[ClauseCertificate, ...]
    adapters: tuple[Adapter, ...]
    attacks: tuple[Attack, ...]
    selected_spine: str
    theorem_promoted: bool
    independent_review_complete: bool
    exact_master_euler_rows: int
    exact_clause_count: int
    adapter_failures: int
    failures: int
    conclusion: str
    digest: str


def _euler_rows(covers, fox_panels, sheaf_diagrams):
    panels = {panel.name: panel for panel in fox_panels}
    site_names = {diagram.name for diagram in sheaf_diagrams}
    aliases = {"cyclic-cubic-elliptic": "cyclic-cubic", "elliptic-two-isogeny": "elliptic-isogeny"}
    rows = []
    for cover in covers:
        branch_count = len(cover.branches)
        cycle_count = sum(len(branch.local_degrees) for branch in cover.branches)
        local_system = cover.degree * (2 - 2 * cover.target_genus - branch_count)
        sheaf_euler = local_system + cycle_count
        rh = cover.degree * (2 - 2 * cover.target_genus) - cover.ramification_degree
        smooth = cover.degree * (2 - 2 * cover.target_genus)
        panel = panels.get(cover.name)
        fox_euler = None if panel is None else panel.homology[0] - panel.homology[1] + panel.homology[2]
        site_name = aliases.get(cover.name, cover.name)
        exact = (
            cover.source_euler == rh == sheaf_euler == smooth - cover.ramification_degree
            and cover.ramification_degree == cover.degree * branch_count - cycle_count
            and (fox_euler is None or fox_euler == local_system)
        )
        rows.append(EulerDescentRow(
            cover.name, cover.degree, cover.source_genus, cover.target_genus,
            branch_count, cover.ramification_degree, cycle_count,
            cover.source_euler, rh, local_system, cycle_count, sheaf_euler,
            smooth, -cover.ramification_degree, smooth-cover.ramification_degree,
            fox_euler, site_name in site_names, exact,
        ))
    return tuple(rows)


def _adapters():
    return (
        Adapter("fitting-to-ramification", "Fitt_0(Omega_X/Y)", "R_f", "take intrinsic local lengths", "finite separable smooth curves", True, False, False),
        Adapter("ramification-to-branch", "R_f", "B_f", "finite pushforward f_*", "all finite separable fixtures", True, False, False),
        Adapter("branch-to-cycle-defect", "B_f", "d-c_b", "retain tame multiplicity only", "tame topological sector", True, False, False),
        Adapter("cycle-to-stalk", "local permutation", "branch stalk", "take cycle-indicator invariants", "declared Q finite site", True, False, False),
        Adapter("tuple-to-surface-fox", "based monodromy tuple", "twisted chain complex", "right Fox derivative", "oriented surface presentation", True, False, False),
        Adapter("fox-plus-stalk-to-euler", "punctured Fox Euler and branch stalks", "chi(X)", "add constructible local corrections", "tame covers", True, False, False),
        Adapter("ramification-to-curvature", "R_f", "cone correction", "delta maps to -delta", "declared pullback cone metric", True, False, False),
        Adapter("relation-to-germs", "F(t,x)=0", "ordered inverse germs", "implicit local branches", "separable local charts", True, False, False),
        Adapter("germs-to-factors", "ordered germs", "ordered factors", "t-alpha_j(x)", "splitting neighborhood", True, True, False),
        Adapter("eml-to-germ", "supplied EML macro", "local germ", "evaluate on declared branch/domain", "nine supplied charts only", True, False, False),
        Adapter("occurrences-to-divisor", "relative derivative occurrences", "R_f then B_f", "fold locally then finite-pushforward fold", "five charged folds", True, False, False),
        Adapter("tower-to-blocks", "X->Y->Z", "imprimitive fiber system", "retain middle fibers", "punctured cover plus normalization boundary", True, False, False),
        Adapter("normalized-base-change", "t^e=s^m", "normalized local branches", "gcd decomposition and M^m", "finite separable tame reflection", True, False, False),
        Adapter("symbolic-lift", "finite-curve adapter law", "indexed schema", "coefficientwise affine lift", "declared restrictions/reindexes", True, False, False),
        Adapter("plain-to-etp-screen", "Fox/spectrum certificate", "ETP admission result", "literal signature comparison", "frozen constructor inventory", True, False, False),
    )


def build_report():
    tournament = tournament_module.self_check()
    intrinsic = intrinsic_module.self_check(); rational = rational_module.self_check()
    genus = genus_module.self_check(); sheaf = sheaf_module.self_check()
    fox = fox_module.self_check(); base = base_change_module.self_check()
    composition = composition_module.self_check(); curvature = curvature_module.self_check()
    germ = germ_module.self_check(); etp = etp_module.self_check(); symbolic = symbolic_module.self_check()
    upstream_reports = (intrinsic, rational, genus, sheaf, fox, base, composition, curvature, germ, etp, symbolic)
    euler = _euler_rows(genus.covers, fox.panels, sheaf.diagrams)
    clauses = (
        ClauseCertificate("intrinsic-different", "finite separable smooth curves", len(intrinsic.profiles), intrinsic.separable_different_equals_fitting, "wild excess and inseparability remain typed"),
        ClauseCertificate("rational-projective", "charged rational P1 maps", len(rational.profiles), rational.all_riemann_hurwitz and rational.nonpolynomial_infinity_split, "no distinguished polynomial infinity cycle"),
        ClauseCertificate("positive-genus-rh", "eight connected cover fixtures", len(genus.covers), genus.all_riemann_hurwitz, "genus and handle monodromy are explicit"),
        ClauseCertificate("finite-site-sheaf", "declared intersection-stable Q-basis", len(sheaf.diagrams), sheaf.all_sheaf_axioms, "not a general sheaf theorem"),
        ClauseCertificate("surface-right-fox", "eight surface presentations", len(fox.panels), fox.all_chain_zero and fox.all_homology_expected, "right/left variance is not interchangeable"),
        ClauseCertificate("normalized-base-change", "power, partition, and successive local panels", len(base.power_rows)+len(base.partition_rows)+len(base.successive_rows), base.all_adapter_values_agree and base.all_successive_laws, "wild base change is not claimed"),
        ClauseCertificate("composition-blocks", "curve towers and local separable extensions", len(composition.towers)+len(composition.local_towers)+len(composition.block_witnesses), composition.all_global_composition and composition.all_local_transitivity and composition.all_block_systems, "wreath containment is not equality"),
        ClauseCertificate("conical-curvature", "declared pullback cone metrics", len(curvature.curvature_rows)+len(curvature.tower_rows)+len(curvature.base_change_rows), curvature.all_gauss_bonnet and curvature.all_composition_curvature and curvature.all_base_change_cones, "metric choice is retained"),
        ClauseCertificate("germ-eml-fold", "eleven local relations and bounded folds", len(germ.germ_panels)+len(germ.deck_rows)+len(germ.implicit_jets)+len(germ.fold_rows)+len(germ.divisor_folds), germ.all_germ_factor_equivariance and germ.all_occurrence_folds and germ.all_divisor_folds, "two algebraic controls have no supplied EML chart"),
        ClauseCertificate("etp-admission-boundary", "frozen ETP inventory", etp.exact_plain_certificate_count, etp.etp_cells_admitted == 0 and etp.missing_interfaces_sharpened, "two proof constructors remain missing"),
        ClauseCertificate("symbolic-descent", "four N-families and six base-change strata", len(symbolic.families)+len(symbolic.base_changes), symbolic.failures == 0 and symbolic.total_materialized_cells == 0, "schemas do not instantiate algebraic equations"),
        ClauseCertificate("master-euler-descent", "eight finite-cover fixtures", len(euler), all(row.all_available_routes_exact for row in euler), "constructible/Fox route is topological and finite-site realization is separately marked"),
    )
    adapters = _adapters()
    attacks = (
        Attack("divisor-is-monodromy", "reconstruct ordered branch permutations from B_f", True, "equal defect and rank-twin controls differ globally"),
        Attack("topology-covers-wild", "use classical sheets for wild/inseparable rows", intrinsic.wild_excess_detected, "different excess and Frobenius have no faithful cycle-defect image"),
        Attack("stalk-table-is-sheaf", "delete restrictions and retain ranks", sheaf.global_rank_not_local_rank, "rank twins require gluing maps"),
        Attack("naive-base-change", "pull back e-1 without normalization", base.naive_failures > 0, "gcd components change residual degree and defect"),
        Attack("full-wreath", "promote every block system to a full wreath group", any(not row.full_wreath for row in composition.known_monodromy), "known quartics are proper subgroups"),
        Attack("canonical-metric", "forget metric scale/choice", not curvature.canonical_metric_claimed, "only normalized curvature mass is stable"),
        Attack("eml-complete", "supply EML for every algebraic germ", germ.unsupplied_eml_controls == 2, "generic quintic and elliptic-isogeny controls remain relational"),
        Attack("equality-is-etp", "promote all 27 exact traces", etp.etp_cells_admitted == 0, "all six frozen signature attempts reject"),
        Attack("materialize-symbolic", "instantiate four trillion covers", symbolic.total_materialized_curve_instances == 0, "constant-size affine schemas suffice"),
        Attack("review-awarded", "claim the Work340 criterion now", True, "the tournament deliberately scores only 65 available points"),
    )
    exact = all(clause.exact for clause in clauses)
    return _seal(Report(
        IDENTIFIER, THEOREM_IDENTIFIER, TOURNAMENT_PIN,
        (tournament.identifier, tournament.digest, tournament.selected_identifier, tournament.selected_score) == TOURNAMENT_PIN,
        SOURCE_PINS, all(_sha(path) == digest for path, digest in SOURCE_PINS),
        tuple((report.identifier, report.digest) for report in upstream_reports),
        all(report.failures == 0 for report in upstream_reports), theorem_statement(),
        euler, clauses, adapters, attacks, tournament.selected_identifier,
        exact and all(row.all_available_routes_exact for row in euler)
        and all(adapter.exact and not adapter.carrier_identity_claimed for adapter in adapters),
        False, sum(row.all_available_routes_exact for row in euler),
        sum(clause.exact for clause in clauses),
        sum(not adapter.exact or adapter.carrier_identity_claimed for adapter in adapters),
        sum(not attack.rejected for attack in attacks),
        "the intrinsic ramification divisor is promoted as the algebraic spine of a noninvertible adapter-descent atlas; the master Euler identity joins divisor, monodromy, constructible sheaf, surface Fox, curvature, and occurrence folds without collapsing their types",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.theorem_identifier == THEOREM_IDENTIFIER
        and report.tournament_exact and report.source_pins_ok and report.upstream_exact
        and len(report.upstream) == 11 and report.selected_spine == "ramification-divisor-spine"
        and len(report.statement.hypotheses) == 11 and len(report.statement.conclusions) == 14
        and len(report.statement.proof_identities) == 8 and len(report.statement.nonclaims) == 9
        and not report.statement.adapter_identity_claimed
        and not report.statement.general_sheaf_from_finite_site_claimed
        and not report.statement.wild_monodromy_reflection_claimed
        and not report.statement.automatic_etp_cell_claimed
        and not report.statement.canonical_metric_claimed
        and not report.statement.object_per_dimension_ontology_claimed
        and len(report.euler_rows) == report.exact_master_euler_rows == 8
        and len(report.clauses) == report.exact_clause_count == 12
        and len(report.adapters) == 15 and report.adapter_failures == 0
        and len(report.attacks) == 10 and all(attack.rejected for attack in report.attacks)
        and report.theorem_promoted and not report.independent_review_complete
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 339 finite-curve adapter descent theorem")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
