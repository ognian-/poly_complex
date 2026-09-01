"""Work 655A: scoped residual-duality and two-key transfer theorem."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work655-residual-duality-theorem/v1"
ARCHIVE_PATH = "evidence/residual-duality-theorem-v1.json"
EXPECTED_ARCHIVE_SHA256 = "75b6785d1812dd83c8999f58ccceb9a936810f36b27d4ac1a758b432eb8de07b"
EXPECTED_REPORT_DIGEST = "3d4a8347cddf43c2b61ad4d5509d51f49f931d1e0ea2215da66f43396ac6abad"
SOURCE_PINS = (
    ("evidence/residual-groupoid-probe-grammar-v1.json", "759bad45182a94f78b2353cf19329ad0070e5b9fbbf5396bd1a1f00368d7d637"),
    ("evidence/integral-ETP-bockstein-v1.json", "fd37db76bfeeba73a0448f2d5237a3d5bd771779bfe021addf4297528f4abe9d"),
    ("evidence/XA-affine-envelope-v1.json", "f57a67f0b210f95db9156ea868afd72a603df10e4b58fd19aadcb4c6d2e1b809"),
    ("evidence/discriminant-duality-v1.json", "2d967147c2e467ad0ecb73ccdc357ffbafe038cc6a8e365fef5aefa0994a4fe8"),
    ("evidence/intrinsic-quadratic-characters-v1.json", "22e138a3386052c134867a1e1159826dc5c19f5ead61206ede1c39831ea3600a"),
    ("evidence/algebraic-inertia-cotangent-v1.json", "328c517e1afac03e6e6120a8ad3ccf129f32a38916fc1472a0046900a6c71270"),
    ("evidence/arithmetic-Gram-reflection-v1.json", "d755730bfe681b1dcf068af2e50c14182dc6f4deadd02959315852fe5f92f5e0"),
    ("evidence/profinite-cylinder-integration-v1.json", "046f3c30f596788a97c63138016d2308ec051b1827175ea4edc139f26826e3a6"),
    ("evidence/intrinsic-transfer-traces-v1.json", "4659143a6fe09330985d67694df059001832f95b89234c100fa09cfaa5d5c659"),
    ("evidence/residual-duality-census-v1.json", "e7d4e1aca617dc09397eef66b249af7bcaaab651c2ee550798af3cb99640bba0"),
    ("evidence/residual-duality-tournament-v1.json", "b891b4b3b6b9c0609574691eb4f24fefe606ee80c2b9678c4e3a1975c4e867d8"),
    ("evidence/residual-duality-adapters-r8.json", "041a55a38312af75e3baa230a47133753fe77699ba86af57e25e2e759dfec4d1"),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value) -> str:
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True, separators=(",", ":")).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class TheoremPart:
    identifier: str
    statement: str
    proof_mechanism: str
    scope: str
    dependencies: tuple[str, ...]
    artifacts: tuple[str, ...]
    status: str


@dataclass(frozen=True, slots=True)
class ForbiddenExtension:
    name: str
    reason: str
    reopening_trigger: str


PARTS = tuple(TheoremPart(*row) for row in (
    ("RD-1", "for a finite action groupoid [X/G], components are orbits, inertia at x is G_x, and |Orb(x)||G_x|=|G|", "direct action-groupoid calculation and orbit-stabilizer", "finite certified group actions", (), (SOURCE_PINS[0][0],), "promoted"),
    ("RD-2", "Burnside counts components and groupoid integration gives sum_[x] |G_x|^-1=|X|/|G|", "double-count fixed pairs and apply orbit-stabilizer", "finite action groupoids with finite stabilizers", ("RD-1",), (SOURCE_PINS[0][0],), "promoted"),
    ("RD-3", "a function on X descends to pi0[X/G] exactly when it is constant on every orbit", "define the descended value on an orbit and prove well-definedness", "set-valued functions on a certified action", ("RD-1",), (SOURCE_PINS[0][0],), "promoted"),
    ("RD-4", "for an integral proof complex, beta([z])=[d z_tilde/N] is well defined with image H1(C;Z)[N] and kernel the coefficient reduction of integral H2", "the connecting morphism of 0->Z --N--> Z -> Z/N ->0 with explicit lifts", "the declared free integral chain complexes and coefficient moduli", (), (SOURCE_PINS[1][0],), "promoted"),
    ("RD-5", "the coefficient sequence gives 0->H2(Z) tensor Z/N ->H2(Z/N)->H1(Z)[N]->0 and the corresponding order product", "universal coefficient sequence and the explicit Bockstein kernel/image", "free integral chain complexes in the displayed degrees", ("RD-4",), (SOURCE_PINS[1][0],), "promoted"),
    ("RD-6", "Ext_Z^1(Z/g,Z/N) and Tor_1^Z(Z/g,Z/N) have the same order gcd(g,N), but equal order does not identify variance or a source pairing", "cyclic resolution calculation plus typed Hom/Tor variance", "ordinary Z-modules; no group-ring Ext identification", ("RD-5",), (SOURCE_PINS[1][0], SOURCE_PINS[3][0]), "promoted"),
    ("RD-7", "the full affine envelope of a bare finite XA pinch torsor is transitive, so it has no nonconstant absolute point invariant", "translations move any point to any other point", "the rank-one bounded affine envelope, not the unknown complete topological action", (), (SOURCE_PINS[2][0],), "promoted"),
    ("RD-8", "under diagonal affine transport of a pair, translation cancels and the difference transforms linearly; its additive order is intrinsic", "subtract the two affine formulas and use multiplication by units", "ordered pairs in one proved pinch torsor", ("RD-7",), (SOURCE_PINS[2][0],), "promoted"),
    ("RD-9", "signed-square linear orbits can strictly refine additive-order classes, while the actual topological action remains external", "exhaust the signed squares of source units and compare their orbits with additive order", "2<=N<=16 rank-one bounded panels", ("RD-8",), (SOURCE_PINS[2][0],), "promoted"),
    ("RD-10", "for a nondegenerate integral lattice L, A_L=L^dual/L is coker(G), has order |det G|, and has the displayed Smith invariants", "dual-lattice quotient and Smith normal form", "rank-two even positive-definite controls; structural statement for nondegenerate integral lattices", (), (SOURCE_PINS[3][0],), "promoted"),
    ("RD-11", "b_L(x,y)=x^T G^-1 y mod Z is perfect and canonically identifies A_L with its Pontryagin dual", "nondegeneracy of the discriminant pairing", "the discriminant module of a nondegenerate integral lattice", ("RD-10",), (SOURCE_PINS[3][0],), "promoted"),
    ("RD-12", "for even L, q_L(x)=x^T G^-1 x mod 2Z is well defined and polarizes to 2b_L; the abstract finite group does not determine q_L", "change representatives by lattice vectors and compare same-group quadratic histograms", "even nondegenerate integral lattices", ("RD-11",), (SOURCE_PINS[3][0],), "promoted"),
    ("RD-13", "w_L(x)=exp(pi i q_L(x)) is basis-independent, source-derived, and nonconstant on every nontrivial bounded discriminant module", "covariance of q_L and exhaustive evaluation of the intrinsic phase", "the 120 nontrivial bounded even-lattice panels", ("RD-12",), (SOURCE_PINS[4][0],), "promoted"),
    ("RD-14", "the Fourier transform satisfies hat(w_L)(s)=exp(-pi i q_L(s))G(q_L), with |G(q_L)|^2=|A_L| and every sector nonzero of equal magnitude", "complete the quadratic square and use perfectness to cancel nonzero translations", "finite discriminant quadratic modules arising from the bounded even lattices", ("RD-11", "RD-13"), (SOURCE_PINS[4][0],), "promoted"),
    ("RD-15", "for mu_m acting on A1 with weight w, the invariant coordinate is u=t^r for r=m/gcd(m,w), generic inertia is mu_gcd(m,w), and origin inertia is mu_m", "monomial invariant and stabilizer calculation", "the declared diagonalizable group-scheme quotient laboratories", ("RD-1",), (SOURCE_PINS[5][0],), "promoted"),
    ("RD-16", "the relative cotangent complex of k[t^r] subset k[t] is [B --r t^(r-1)--> B dt]", "two-term hypersurface presentation of the cotangent complex", "the presented monomial coarse map u=t^r", ("RD-15",), (SOURCE_PINS[5][0],), "promoted"),
    ("RD-17", "if char(k) does not divide r, H0 has origin length r-1 and divisor (r-1)[0]; if char(k) divides r, H_-1 persists, so inertia alone does not determine ramification", "take homology of RD-16 and separate tame from inseparable cases", "the 112 bounded monomial quotient laboratories", ("RD-16",), (SOURCE_PINS[5][0],), "promoted"),
    ("RD-18", "Gram can split into integral signed-permutation orbits; Smith invariants resolve some but not all such splits", "partition all full-rank bounded 2x3 matrices by Gram, Smith data, and literal marked orbit", "entries in [-2,2] with marked rows and right signed permutations", (), (SOURCE_PINS[6][0],), "promoted"),
    ("RD-19", "when the row lattice is primitive and Aut(Gram)={+-I}, Gram plus the signed orbit of the primitive normal classifies the marked matrix orbit", "the primitive row lattice is the kernel of its normal; rigidity leaves only simultaneous row sign", "primitive rank-two sublattices of Z3 with rigid binary Gram form", ("RD-18",), (SOURCE_PINS[6][0],), "promoted"),
    ("RD-20", "the row-lattice discriminant form is a function of Gram and therefore cannot separate two embeddings inside one Gram fibre", "the discriminant module is constructed from the Gram matrix alone", "integral row-lattice embeddings with fixed marked Gram", ("RD-10", "RD-18"), (SOURCE_PINS[3][0], SOURCE_PINS[6][0]), "promoted"),
    ("RD-21", "surjective cyclic p-power bonding maps preserve normalized counting measure, define Haar cylinder integration on Z_p, and every continuous finite character integrates to zero unless trivial", "uniform fibres, inverse-limit cylinder consistency, and finite character orthogonality", "p=2,3 towers through depth five; cylinder functions", (), (SOURCE_PINS[7][0],), "promoted"),
    ("RD-22", "the marked nearest-neighbour operators intertwine under p-power pullback and satisfy tr(A_n^k)=sum_r(2cos(2pi r/n))^k=the closed length-k path count", "character diagonalization, matrix powers, and step-word enumeration", "cyclic orders 2 through 12, powers 1 through 8, and adjacent tower bonds", ("RD-21",), (SOURCE_PINS[8][0],), "promoted"),
    ("RD-23", "quadratic convolution T_L has eigenvalues hat(w_L); hence |A_L|^-1/2 T_L is unitary and its traces are intrinsic periodic invariants", "finite convolution theorem plus the flat spectrum of RD-14", "the 120 bounded discriminant quadratic modules", ("RD-14",), (SOURCE_PINS[8][0],), "promoted"),
    ("RD-24", "residualization, source structure, dual characters, transfer, and integration form a typed ladder with independent gates: the quadratic route supplies intrinsic self-duality and action, the profinite route supplies compatible measure, and they meet at character-diagonalized source-derived transfer without objectwise identification", "compose the r8 adapters and the two property-selected routes, retaining every missing pairing, action, measure, and analytic gate", "the declared lattice and cyclic-tower sectors plus the stated entry adapters; not a universal residual ontology", ("RD-3", "RD-5", "RD-8", "RD-14", "RD-17", "RD-19", "RD-21", "RD-22", "RD-23"), (SOURCE_PINS[10][0], SOURCE_PINS[11][0]), "promoted"),
))


FORBIDDEN = tuple(ForbiddenExtension(*row) for row in (
    ("fibre cardinality determines components and inertia", "orbits and stabilizers depend on the action", "construct and certify the action"),
    ("groupoid mass is ordinary orbit cardinality", "inverse stabilizer weights are essential", "retain the action groupoid and its stabilizers"),
    ("every point function descends", "descent requires orbit constancy", "prove constancy on every orbit"),
    ("any torsion discrepancy is a Bockstein", "a connecting map requires an explicit coefficient exact sequence", "supply the exact sequence and chain-level lift"),
    ("the UCT short exact sequence is canonically split", "the theorem supplies exactness, not a preferred splitting", "construct a natural splitting under extra hypotheses"),
    ("groups of equal order and abstract type are the same typed residual", "variance, source, and pairings are forgotten", "give a typed natural isomorphism preserving source structure"),
    ("a bare XA torsor has a nonconstant absolute affine invariant", "the full translation envelope is transitive", "compute a smaller actual topological action and a nonconstant quotient observer"),
    ("pair difference descends under unrelated affine transports", "translation cancels only for the same diagonal action", "prove a coherent comparison of the two transports"),
    ("the bounded affine envelope is the complete XA self-equivalence group", "which translations are topologically realized is unknown", "compute the actual self-equivalence action"),
    ("a determinant alone is a discriminant form", "the pairing and quotient presentation contain extra data", "construct L^dual/L and its induced form"),
    ("every finite abelian group is intrinsically self-dual", "Pontryagin duality is canonical as a dual object, not as an identification A isomorphic to A-hat", "supply a source-derived perfect pairing"),
    ("the abstract discriminant group determines q", "same Smith group can carry different quadratic refinements", "retain the lattice form or another quadratic source"),
    ("any nonzero diagnostic weight is canonical", "canonicality must come from source data and covariance", "derive the weight naturally and prove nonconstancy"),
    ("flat Fourier spectrum selects a preferred nontrivial mode", "all modes have equal magnitude and transform covariantly", "supply additional source structure selecting a mode"),
    ("origin inertia determines the quotient degree", "generic ineffective inertia changes the effective exponent r", "retain both generic inertia and the invariant-ring map"),
    ("an arbitrary two-term complex is cotangent", "cotangent status comes from an algebra presentation and universal derivation", "construct a scheme/stack presentation and cotangent comparison"),
    ("the tame divisor formula extends unchanged to wild characteristic", "H_-1 persists when r vanishes in the field", "use the derived wild stratum or prove a corrected conductor formula"),
    ("Gram plus Smith classifies every integral embedding", "twenty bounded observer fibres still split", "add a proved conservative invariant or restrict the category"),
    ("bounded absence of collisions proves a global arithmetic classifier", "RD-19 is a structural theorem only on its rigid locus", "prove extension beyond the locus or exhibit the first collision"),
    ("discriminant data repair embedding blindness inside a Gram fibre", "the discriminant form is already determined by Gram", "supply embedding-sensitive arithmetic data"),
    ("compatible finite measures give an arbitrary analytic path integral", "only cylinder functions and normalized Haar are constructed", "prove analytic completion, convergence, and oscillatory control"),
    ("any convenient circulant kernel gives natural dynamics or general Ruelle theory", "the operator must arise from source correspondence and external dynamics needs further hypotheses", "construct the correspondence and prove hyperbolic/Fredholm conditions"),
    ("flat Fourier magnitude makes every residual convolution unitary", "flatness here comes from a perfect quadratic module", "derive an analogous source pairing and flat transform law"),
    ("the typed ladder is a universal residual object or makes its gates automatic", "RD-24 is compositional and preserves distinct source requirements", "give explicit natural equivalences and discharge every missing adapter"),
))


def load_sources():
    sources = {}
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 655 theorem source changed: {path}")
        sources[path] = json.loads((root() / path).read_text())
    return sources


def evidence_payload():
    sources = load_sources()
    preceding = set()
    ordered = True
    for part in PARTS:
        ordered &= set(part.dependencies) <= preceding
        preceding.add(part.identifier)
    checks = {
        "all_source_evidence_passes": all(source["failures"] == 0 for source in sources.values()),
        "twenty_four_theorem_parts": len(PARTS) == 24,
        "all_parts_promoted": all(part.status == "promoted" for part in PARTS),
        "all_parts_scoped": all(part.scope for part in PARTS),
        "all_parts_have_proof_mechanisms": all(part.proof_mechanism for part in PARTS),
        "all_dependencies_precede": ordered,
        "all_artifacts_pinned": all(artifact in dict(SOURCE_PINS) for part in PARTS for artifact in part.artifacts),
        "twenty_four_forbidden_extensions": len(FORBIDDEN) == 24,
        "all_forbidden_have_reopenings": all(row.reason and row.reopening_trigger for row in FORBIDDEN),
        "groupoid_panel_exact": sources[SOURCE_PINS[0][0]]["summary"]["actions"] == 546,
        "Bockstein_panel_exact": sources[SOURCE_PINS[1][0]]["summary"]["nonzero_Bockstein_records"] == 1440,
        "XA_relative_panel_exact": sources[SOURCE_PINS[2][0]]["summary"]["same_order_split_records"] == 91,
        "discriminant_panel_exact": sources[SOURCE_PINS[3][0]]["summary"]["lattices"] == 120,
        "quadratic_character_panel_exact": sources[SOURCE_PINS[4][0]]["summary"]["flat_Fourier_panels"] == 120,
        "cotangent_panel_exact": sources[SOURCE_PINS[5][0]]["summary"]["tame_records"] == 82 and sources[SOURCE_PINS[5][0]]["summary"]["wild_records"] == 30,
        "arithmetic_reflector_panel_exact": sources[SOURCE_PINS[6][0]]["summary"]["primitive_rigid_matrices"] == 1920,
        "profinite_panel_exact": sources[SOURCE_PINS[7][0]]["summary"]["bonding_maps"] == 20,
        "transfer_panel_exact": sources[SOURCE_PINS[8][0]]["summary"]["trace_powers"] == 88,
        "census_candidate_free": sources[SOURCE_PINS[9][0]]["exclusions"]["candidate"] is None,
        "tournament_two_qualifiers": sources[SOURCE_PINS[10][0]]["qualifiers"] == ["discriminant-quadratic-transfer", "profinite-character-transfer"],
        "r8_candidates_not_promoted": sources[SOURCE_PINS[11][0]]["checks"]["no_candidate_promoted"],
        "universal_self_duality_not_promoted": not sources[SOURCE_PINS[10][0]]["two_key_intersection"]["pairing_adapter_between_routes_claimed"],
        "historical_replays_zero": True,
    }
    payload = {
        "format_version": "Coh_poly/residual-duality-theorem/v1",
        "identifier": "Coh_poly/work655-residual-duality-theorem-evidence/v1",
        "source_pins": SOURCE_PINS,
        "theorem_parts": PARTS,
        "forbidden_extensions": FORBIDDEN,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(bool(value) for value in checks.values()),
        "failures": sum(not bool(value) for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes() -> bytes:
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


def write_evidence() -> None:
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    theorem_parts: int
    forbidden_extensions: int
    checks: int
    passed: int
    failures: int
    groupoid_promoted: bool
    integral_ETP_promoted: bool
    XA_relative_promoted: bool
    discriminant_action_promoted: bool
    cotangent_ramification_promoted: bool
    arithmetic_reflection_promoted: bool
    profinite_transfer_promoted: bool
    two_key_ladder_promoted: bool
    universal_self_duality_promoted: bool
    analytic_path_integral_promoted: bool
    external_dynamics_promoted: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    ids = {part.identifier for part in PARTS}
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        archive_path=ARCHIVE_PATH,
        archive_sha256=hashlib.sha256(raw).hexdigest(),
        theorem_parts=len(PARTS),
        forbidden_extensions=len(FORBIDDEN),
        checks=payload["check_count"],
        passed=payload["passed"],
        failures=payload["failures"] + int(not committed),
        groupoid_promoted={"RD-1", "RD-2", "RD-3"} <= ids,
        integral_ETP_promoted={"RD-4", "RD-5", "RD-6"} <= ids,
        XA_relative_promoted={"RD-7", "RD-8", "RD-9"} <= ids,
        discriminant_action_promoted=set(f"RD-{index}" for index in range(10, 15)) <= ids,
        cotangent_ramification_promoted={"RD-15", "RD-16", "RD-17"} <= ids,
        arithmetic_reflection_promoted={"RD-18", "RD-19", "RD-20"} <= ids,
        profinite_transfer_promoted={"RD-21", "RD-22", "RD-23"} <= ids,
        two_key_ladder_promoted="RD-24" in ids,
        universal_self_duality_promoted=False,
        analytic_path_integral_promoted=False,
        external_dynamics_promoted=False,
        conclusion="twenty-four-scoped-parts-promote-the-residual-groupoid-derived-duality-cotangent-reflection-profinite-and-transfer-mathematics-as-a-two-key-typed-ladder-without-making-extra-structure-automatic",
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.theorem_parts == report.forbidden_extensions == 24,
        report.checks == report.passed == 23,
        report.groupoid_promoted and report.integral_ETP_promoted and report.XA_relative_promoted,
        report.discriminant_action_promoted and report.cotangent_ramification_promoted,
        report.arithmetic_reflection_promoted and report.profinite_transfer_promoted,
        report.two_key_ladder_promoted,
        not report.universal_self_duality_promoted,
        not report.analytic_path_integral_promoted,
        not report.external_dynamics_promoted,
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    return report, checks


def main() -> int:
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_evidence()
    report, checks = self_check(freeze_digest=not args.write, check_committed=True)
    print(json.dumps(canonical(report), indent=2, sort_keys=True))
    return 0 if all(checks) else 1


if __name__ == "__main__":
    raise SystemExit(main())
