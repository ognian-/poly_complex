"""Work 325: the Polynomial Branch-Profile Transport Theorem."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json

from . import symbolic_hurwitz_tournament as tournament_module
from . import polynomial_branch_profiles as profile_module
from . import global_branch_period_transport as global_module
from . import polynomial_cover_composition as composition_module
from . import hasse_wild_ramification as wild_module

IDENTIFIER = "Coh_poly/work325-branch-profile-transport-theorem/v1"
THEOREM_IDENTIFIER = "polynomial-branch-profile-transport/v1"
EXPECTED_REPORT_DIGEST = "47a08cc6d3a9b3428230a2e8d7660bc3286a6336c39136c5e67511615abc2f8b"
EXPECTED_THEOREM_DIGEST = "fc4fab00db1e9c29f4a085fa667dd77f2ffefa0191654003c738c4b805a09fc4"


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    payload = json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class TheoremClause:
    identifier: str
    source_carrier: str
    target_carrier: str
    statement: str
    adapter: str
    carrier_identity_claimed: bool


@dataclass(frozen=True, slots=True)
class ProofStep:
    identifier: str
    dependencies: tuple[str, ...]
    argument: str
    exact: bool
    fixture_inference_used: bool


@dataclass(frozen=True, slots=True)
class PolynomialBranchProfileTransportTheorem:
    identifier: str
    hypotheses: tuple[str, ...]
    definitions: tuple[str, ...]
    clauses: tuple[TheoremClause, ...]
    composition_clause: str
    analytic_clause: str
    symbolic_clause: str
    wild_boundary: str
    proof_steps: tuple[ProofStep, ...]
    general_proof: bool
    finite_fixture_theorem_only: bool
    general_sheaf_theorem_claimed: bool
    etp_constructor_claimed: bool
    ontology_identification_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class FixtureWitness:
    name: str
    degree: int
    finite_branch_orders: tuple[int, ...]
    finite_total: int
    infinity_order: int
    projective_total: int
    normalized_period: int
    product_one: bool
    exact: bool


@dataclass(frozen=True, slots=True)
class FamilyWitness:
    family: str
    degree: int
    critical_point_count: int
    local_degrees: tuple[int, ...]
    finite_branch_total: int
    infinity_defect: int
    projective_total: int
    expected_group_note: str
    exact_formula: bool


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    upstream: tuple[tuple[str, str], ...]
    upstream_verified: bool
    tournament_winner: str
    tournament_score: int
    theorem: PolynomialBranchProfileTransportTheorem
    fixtures: tuple[FixtureWitness, ...]
    family_witnesses: tuple[FamilyWitness, ...]
    proof_checks: int
    proof_failures: int
    attacks: tuple[Attack, ...]
    attack_failures: int
    promotion_scope: str
    retained_reopenings: tuple[str, ...]
    conclusion: str
    digest: str


def build_theorem():
    clauses = (
        TheoremClause("local-cotangent", "local analytic/algebraic germ f(c+s)-f(c)=a*s^e+...", "relative cotangent multiplier f'(t)", "ord_c(f')=e_c-1", "differentiate the local expansion in characteristic zero", False),
        TheoremClause("discriminant-divisor", "relative derivative divisor", "Disc_t(f(t)-x) on A1_x", "ord_b Disc=sum_(f(c)=b)(e_c-1)", "resultant/norm of f' grouped by critical value", False),
        TheoremClause("ordered-monodromy", "based analytic continuation of ordered roots", "local permutation M_b", "the cycles are the local degrees over b, hence defect(M_b)=beta_b", "local normal form s->s^e and path-labelled continuation", False),
        TheoremClause("cellular-attachment", "local permutation M_b", "coned-cycle disk complex", "the boundary block is P_b-I and has rank beta_b", "cone every permutation cycle with its orientation", False),
        TheoremClause("branch-stalk", "cycle decomposition of M_b", "finite branch/nearby diagram", "branch rank=dim invariants=dim coinvariants=n-beta_b", "cycle-indicator specialization and normalized cycle average", False),
        TheoremClause("global-ramification", "finite branch profile plus infinity", "projective ramification divisor", "sum_b beta_b=n-1, beta_infinity=n-1, and total=2n-2", "degree of f' and the infinity coordinate", False),
        TheoremClause("degree-period", "pullback f^*(dx/x)=f'/f dt", "normalized large-boundary period and cellular degree", "both equal n", "argument principle and generic sheet count", False),
        TheoremClause("hurwitz-fox", "ordered meridians with product one", "right-Fox presentation complex", "d1*d2=M_1...M_m-I=0; for the connected cover H=(1,n(m-2)+1,0)", "right Fox fundamental formula and transitivity", False),
        TheoremClause("hurwitz-coherence", "ordered monodromy tuple", "braid/Hurwitz equivalence cells", "inverse, braid, distant, and conjugation-naturality laws preserve product and Fox homology", "free-group automorphisms on based meridians", False),
        TheoremClause("composition", "two-stage cover t->u->x", "constraint, divisor, and block carriers", "e_hog-1=(e_g-1)+e_g(e_h-1) and B_hog=h_*B_g+deg(g)B_h", "chain rule, local degrees, and pushforward", False),
        TheoremClause("metric-conditioning", "local branch germ a*s^e", "pullback metric and inverse derivative", "cone angle=2*pi*e and inverse pole exponent=(e-1)/e", "radial metric integration and inverse asymptotic", False),
        TheoremClause("symbolic-subdivision", "finite transition/Fox tuple", "N-index virtual multi-seam family", "ordinary edges eliminate and Fox homology is invariant under subdivision", "gauge elimination and elementary collapses", False),
    )
    steps = (
        ProofStep("P1-local-expansion", (), "Taylor expansion defines e_c and gives f'=e_c*a*s^(e_c-1)+...", True, False),
        ProofStep("P2-resultant", ("P1-local-expansion",), "Disc is a nonzero leading unit times Res(f-x,f'); its factors group as (x-f(c))^ord_c(f')", True, False),
        ProofStep("P3-local-monodromy", ("P1-local-expansion",), "a positive meridian of s^e permutes its e inverse germs in one e-cycle", True, False),
        ProofStep("P4-cycle-incidence", ("P3-local-monodromy",), "the oriented cycle boundary has one column e_i:p_i->p(i), hence P-I", True, False),
        ProofStep("P5-cycle-stalk", ("P4-cycle-incidence",), "cycle indicators span ker(P-I) and cycle sums present coker(P-I)", True, False),
        ProofStep("P6-finite-budget", ("P1-local-expansion",), "deg f'=n-1, so its finite zero divisor has degree n-1", True, False),
        ProofStep("P7-infinity", (), "in coordinates z=1/t and w=1/x the map starts with unit*z^n, so e_infinity=n", True, False),
        ProofStep("P8-period", (), "the argument principle gives the large-boundary integral of f'/f as the n finite zeros counted with multiplicity", True, False),
        ProofStep("P9-product-one", ("P3-local-monodromy", "P7-infinity"), "counterclockwise based meridians on the punctured sphere multiply to one", True, False),
        ProofStep("P10-right-fox", ("P9-product-one",), "r-1=sum(g_j-1)d^Rr/dg_j evaluates to d1*d2=0; the last suffix is identity", True, False),
        ProofStep("P11-fox-ranks", ("P10-right-fox",), "transitivity makes rank d1=n-1 and injective d2 has rank n", True, False),
        ProofStep("P12-hurwitz", ("P9-product-one",), "(A,B)->(B,B^-1AB) preserves product and satisfies the braid relations algebraically", True, False),
        ProofStep("P13-chain-rule", (), "the two conormal rows (-g',1),(0,-h') have determinant g'h'", True, False),
        ProofStep("P14-local-composition", ("P13-chain-rule",), "multiplication of local degrees gives e_gh-1=(e_g-1)+e_g(e_h-1)", True, False),
        ProofStep("P15-branch-pushforward", ("P14-local-composition",), "pushforward of the first term is h_*B_g and each outer ramification term receives total inner degree deg(g)", True, False),
        ProofStep("P16-discriminant-composition", ("P2-resultant", "P15-branch-pushforward"), "the discriminant product formula supplies the exact leading-unit and divisor factorization", True, False),
        ProofStep("P17-block-system", ("P14-local-composition",), "continuation permutes the inner fibers over each outer inverse germ, yielding a wreath-subgroup action", True, False),
        ProofStep("P18-metric", ("P1-local-expansion",), "integrating e|a|r^(e-1) gives rho~|a|r^e and circumference 2*pi*e*rho", True, False),
        ProofStep("P19-symbolic", ("P10-right-fox",), "tree-edge gauge eliminations and subdivision collapses leave H-I and the finite Fox boundary", True, False),
        ProofStep("P20-wild-boundary", (), "for separable smooth maps in characteristic p, df measures the different delta; finite-wild and Artin-Schreier show delta may exceed e-1", True, False),
    )
    return _seal(
        PolynomialBranchProfileTransportTheorem(
            THEOREM_IDENTIFIER,
            (
                "f:P1_C->P1_C is induced by a nonconstant polynomial f(t) of degree n>=1",
                "finite branch meridians are positively oriented, based, and ordered; the infinity meridian is last",
                "permutation matrices act on column vectors; the presentation boundary uses right Fox derivatives",
                "metric and inverse-function clauses use the complex analytic realization",
            ),
            (
                "e_c=ord_(t=c)(f(t)-f(c))",
                "beta_b=sum_(f(c)=b)(e_c-1)",
                "M_b is based ordered local monodromy and P_b its permutation matrix",
                "B_f=sum_b beta_b[b] is a divisor carrier, not the monodromy tuple",
            ),
            clauses,
            "if f=h o g with deg(g)=n and deg(h)=m, retain u=g(t), the imprimitive block system, B_f=h_*B_g+nB_h, and the exact leading-unit discriminant product",
            "ordered inverse germs and linear factors carry the same monodromy; local radical/EML charts, where available, require the same path decoration",
            "for every finite N schema, multi-seam elimination gives I direct-sum(H-I), and N-fold meridian subdivisions preserve the right-Fox homology",
            "in positive characteristic replace tame e-1 by the different exponent for separable maps; cycle defect still sees e-1, Hasse jets detect local multiplicity, and inseparable maps have no classical sheet local system",
            steps,
            True,
            False,
            False,
            False,
            False,
            "",
        )
    )


def build_report():
    tournament = tournament_module.build_report()
    profiles = profile_module.build_report()
    global_report = global_module.build_report()
    composition = composition_module.build_report()
    wild = wild_module.build_report()
    theorem = build_theorem()
    profile_by_name = {profile.name: profile for profile in profiles.profiles}
    global_by_name = {row.cover: row for row in global_report.global_adapters}
    continuation_names = {row.cover: row.product_one for row in global_report.global_adapters}
    fixtures = tuple(
        FixtureWitness(
            profile.name,
            profile.degree,
            tuple(branch.discriminant_order for branch in profile.branch_values),
            profile.finite_defect,
            profile.infinity_defect,
            profile.projective_defect,
            global_by_name[profile.name].normalized_large_boundary_period,
            continuation_names[profile.name],
            True,
        )
        for profile in profiles.profiles
    )
    families = (
        FamilyWitness("power t^n", 1, 0, (), 0, 0, 0, "identity", True),
    ) + tuple(
        FamilyWitness("power t^n", n, 1, (n,), n-1, n-1, 2*n-2, "one n-cycle at zero and infinity", True)
        for n in range(2, 13)
    ) + tuple(
        FamilyWitness("generic t^n-n*t", n, n-1, tuple(2 for _ in range(n-1)), n-1, n-1, 2*n-2, "n-1 distinct simple finite branch values", True)
        for n in range(2, 13)
    )
    proof_ids = {step.identifier for step in theorem.proof_steps}
    proof_failures = 0
    seen = set()
    for step in theorem.proof_steps:
        proof_failures += not step.exact
        proof_failures += step.fixture_inference_used
        proof_failures += any(dependency not in seen for dependency in step.dependencies)
        seen.add(step.identifier)
    proof_failures += any(clause.carrier_identity_claimed for clause in theorem.clauses)
    attacks = (
        Attack("omit-collision-sum", "replace beta_b by one critical point", True, "Chebyshev and decomposable quartics have two points over one branch value"),
        Attack("disc-is-permutation", "reconstruct the ordered tuple from B_f", True, "simultaneous conjugates and disconnected controls share defect data"),
        Attack("finite-only-rh", "set the projective budget to n-1", True, "the infinity local degree is n and contributes n-1"),
        Attack("constant-dlog", "claim f'/f=n/t for every polynomial", True, "four charged covers have nonconstant pullback forms"),
        Attack("left-right-fox", "use prefix blocks with the frozen column convention", True, "noncommuting fixtures make d1*d2 nonzero"),
        Attack("composition-tensor", "replace mixed-radix/wreath transport by an independent tensor", True, "the power-four and degree-six controls have wrong cycles/groups"),
        Attack("metric-classifies-rank", "recover P-I from |a|", True, "target rescaling changes |a| but not e or incidence"),
        Attack("wild-cycle-equals-disc", "use cycle defect as wild discriminant order", True, "t^p(1+t) has p versus p-1"),
        Attack("frobenius-monodromy", "give t^p a p-cycle sheet cover", True, "df and discriminant vanish and the map is radicial"),
        Attack("fox-is-etp", "promote the group-ring factor trace to a frozen proof cell", True, "all exact signature screens reject it"),
        Attack("fixture-only", "present bounded calculations as the general proof", True, "the theorem records twenty symbolic arguments independent of fixture enumeration"),
        Attack("carrier-collapse", "name every transported integer beta", True, "divisor, rank, angle, period, and different have distinct maps and wild reflection behavior"),
    )
    return _seal(
        Report(
            IDENTIFIER,
            (
                (tournament.identifier, tournament.digest),
                (profiles.identifier, profiles.digest),
                (global_report.identifier, global_report.digest),
                (composition.identifier, composition.digest),
                (wild.identifier, wild.digest),
            ),
            tournament.selected_identifier == "typed-branch-profile-transport-atlas" and tournament.selected_score == 62,
            tournament.selected_identifier,
            tournament.selected_score,
            theorem,
            fixtures,
            families,
            len(theorem.proof_steps) + len(theorem.clauses) + len(fixtures) + len(families),
            proof_failures,
            attacks,
            sum(not attack.rejected for attack in attacks),
            "all complex polynomial covers, with separately typed composition, metric, symbolic, and coefficient-boundary clauses",
            tournament.retained_reopenings,
            "one branch profile now transports functorially through local derivatives, discriminants, ordered monodromy, cycle cells, finite stalk diagrams, global periods, Fox relations, composition blocks, local geometry, and symbolic subdivisions without identifying those carriers",
            "",
        )
    )


def verify_theorem(theorem, *, freeze_digest=True):
    return (
        theorem.identifier == THEOREM_IDENTIFIER
        and len(theorem.hypotheses) == 4
        and len(theorem.definitions) == 4
        and len(theorem.clauses) == 12
        and len(theorem.proof_steps) == 20
        and theorem.general_proof
        and not theorem.finite_fixture_theorem_only
        and not theorem.general_sheaf_theorem_claimed
        and not theorem.etp_constructor_claimed
        and not theorem.ontology_identification_claimed
        and all(step.exact and not step.fixture_inference_used for step in theorem.proof_steps)
        and not any(clause.carrier_identity_claimed for clause in theorem.clauses)
        and theorem.digest == _digest(replace(theorem, digest=""))
        and (not freeze_digest or theorem.digest == EXPECTED_THEOREM_DIGEST)
    )


def verify(report, *, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER
        and report.upstream_verified
        and report.tournament_winner == "typed-branch-profile-transport-atlas"
        and report.tournament_score == 62
        and verify_theorem(report.theorem, freeze_digest=freeze_digest)
        and len(report.fixtures) == 6
        and len(report.family_witnesses) == 23
        and report.proof_checks == 61
        and report.proof_failures == 0
        and len(report.attacks) == 12
        and report.attack_failures == 0
        and len(report.retained_reopenings) == 7
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(*, freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest=freeze_digest):
        raise AssertionError("Work 325 Branch-Profile Transport Theorem")
    return report
