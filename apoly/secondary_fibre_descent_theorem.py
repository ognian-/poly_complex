"""Work 639: scoped secondary-fibre and descent theorem."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work639-secondary-fibre-descent-theorem/v1"
EXPECTED_REPORT_DIGEST = "c07ce595c5c0daca5213c6e0bbc8866c7f88073d25125f63c19c380c4dda3a7e"
ARCHIVE_PATH = "evidence/secondary-fibre-descent-theorem-v1.json"
EXPECTED_ARCHIVE_SHA256 = "b21b0e710bc61588897e2957c0a9c8d8cb0069346b3714c3e560be96a80c93b1"
SOURCE_PINS = (
    ("evidence/secondary-fibre-calculus-v1.json", "b1792ebc8ca60fe424eff4de33bc296411ca58518818fa4119045cbacba18587"),
    ("evidence/XA-attaching-symmetry-v1.json", "f77280a1054d17a116424420774cdf8fcef745d3881b6ea5f57877518ce4b0db"),
    ("evidence/XA-secondary-pinch-shadow-v1.json", "cbd3fe2e0dfb03c2dfbf58de49d279b9e973da7ab44aa4e1cf8dff8e2904dc9c"),
    ("evidence/ETP-filler-fibres-v1.json", "d438cc3d6f8550171d9a01998fd72a41bbcc6b7a4e666496e85f8c54fb1e4cc6"),
    ("evidence/EML-branch-jet-fibres-v1.json", "433d2359db775c389bc0699356be12ed95f7b7d4b2978fd63bf5ca3b3fd02e8c"),
    ("evidence/arithmetic-Gram-fibres-v1.json", "fd4eafab7aec4b1ca6469fc6dd196870c8e747c9cf341339a3f0e79ea31f756e"),
    ("evidence/fibre-groupoid-descent-v1.json", "aedb5c9a2624e1b4f553a305398116959e77073838a9b77cf1a4e7f2536a7c08"),
    ("evidence/finite-torsor-path-integral-v1.json", "2246b4d09039b5152d2ba7ec0e8f14e745ab7f1dce5e46dda1d0a08bcef183ac"),
    ("evidence/secondary-fibre-census-v1.json", "3b9958e3873261fbb8928722bcdd2e3f1da0df2810d257a43d6b55ee6c7d9790"),
    ("evidence/secondary-fibre-intersection-tournament-v1.json", "914e08e819496a94724633ee0c07b80b1f8e7db3956982890f165551141d99f5"),
    ("evidence/secondary-fibre-adapters-r7.json", "9271d005f85cf4eb4b737f03be5c02ed5763401cd5bc031f458ea5c9462934da"),
)


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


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
    ("SF-1", "every nonempty fibre of a surjective homomorphism f:E->B is canonically a torsor under ker(f)", "subtract one chosen lift and use free transitive kernel translation", "homomorphisms of groups or modules; strict fibres only", (), (SOURCE_PINS[0][0],), "promoted"),
    ("SF-2", "for a surjection f, an observer on E is constant on every fibre exactly when it factors uniquely through B", "define the descended value on b by any lift and prove well-definedness", "set-valued observers on a surjective map", ("SF-1",), (SOURCE_PINS[0][0],), "promoted"),
    ("SF-3", "for a G-equivariant map, the orbit fibre over [b] is the stabilizer quotient f^{-1}(b)/G_b and the action groupoid retains its isotropy", "transport every point over the orbit to b and identify the residual ambiguity", "strict equivariant fibres and their orbit sets/groupoids", ("SF-1",), (SOURCE_PINS[0][0], SOURCE_PINS[6][0]), "promoted"),
    ("SF-4", "surjections E->B->C give an exact nested-kernel sequence 0->ker f->ker(gf)->ker g->0", "restrict f to ker(gf) and lift each element of ker g through the surjection", "composable surjective homomorphisms", ("SF-1",), (SOURCE_PINS[0][0],), "promoted"),
    ("SF-5", "a compatible affine G-action on an abelian K-torsor has an origin-independent class [c] in H1(G;K), vanishing exactly when a G-fixed origin exists", "the affine translation terms obey the cocycle law and origin change adds a coboundary", "an explicitly supplied affine action on an abelian torsor", ("SF-3",), (SOURCE_PINS[6][0],), "promoted"),
    ("SF-6", "Fourier coefficients on a finite abelian torsor transform by character phases under origin change; all nontrivial sectors vanish exactly for constant weights, and H-invariance is support in H-perp", "finite Fourier inversion and character orthogonality", "finite abelian torsor with a supplied weight and retained character lines", ("SF-2", "SF-5"), (SOURCE_PINS[0][0], SOURCE_PINS[7][0]), "promoted"),
    ("SF-7", "finite fibre pushforward satisfies q_!q^*=|K| and composes along nested quotients; cyclic convolution diagonalizes in the same character sectors", "finite Fubini and the convolution theorem", "finite quotient fibres with supplied measures/weights", ("SF-4", "SF-6"), (SOURCE_PINS[7][0],), "promoted"),
    ("SF-8", "the X_A attaching splittings with fixed Hurewicz image form Hom_R(H3,Gamma(M_A))-torsors, and compatible basis/module symmetries act affinely with linear part lambda->Gamma(P)lambda V^{-1}", "Whitehead's exact sequence and transport of splittings", "fixed Theory-43 three-skeleton and declared compatible symmetries", ("SF-1", "SF-5"), (SOURCE_PINS[1][0],), "promoted"),
    ("SF-9", "Gamma(-id_M) is the identity while reversal of the four-cell basis acts by lambda->-lambda, so module sign and cell-orientation sign are distinct layers", "the quadratic functor is degree two and precomposition by -I reverses the splitting coordinates", "the displayed Gamma modules and chosen four-cell bases", ("SF-8",), (SOURCE_PINS[1][0],), "promoted"),
    ("SF-10", "chain-identity cell pinches act on the X_A lift torsor by im(S_A^*) and their orbit fibre is Q_A^pinch=coker(S_A^*)", "pinch each 3-cell through Gamma(M_A), then precompose with H3->C3", "the certified cell-pinch subgroup; not all self-equivalences", ("SF-8",), (SOURCE_PINS[2][0],), "promoted"),
    ("SF-11", "Q_A^pinch is Ext_R^1(B2,Gamma(M_A)); in rank one it is cyclic of order N*gcd(N,a), with trivial deck action and order N for unit a", "apply Hom(-,Gamma(M_A)) to 0->H3->C3->B2->0 and compute the cyclic cokernel", "rank-one formula for 2<=N<=12 is checked exhaustively; the Ext identification is general in the displayed resolution", ("SF-10",), (SOURCE_PINS[2][0],), "promoted"),
    ("SF-12", "the Hopf component survives when no 3-cell pinch is available and is completely absorbed in the S2 wedge S3 control, proving incidence controls whether a secondary lift is genuine or removable", "compare S2 with attachment by eta to S2 wedge S3 with attachment i3+k eta", "the two laboratory controls, not a classification of all X_A lifts", ("SF-10", "SF-11"), (SOURCE_PINS[2][0],), "promoted"),
    ("SF-13", "ETP fillers of a fixed boundary form a ker(d2)-torsor and modulo higher proof boundaries form an H2=ker(d2)/im(d3)-torsor", "affine solution spaces and translation by cycles/boundaries", "the declared proof chain complex", ("SF-1",), (SOURCE_PINS[3][0],), "promoted"),
    ("SF-14", "X_A pinch Ext1, ETP H2, and EML jet kernels are homology of explicit typed incidence/truncation complexes, with degree, variance, and coefficient ring retained", "map each lineage to its displayed chain or cochain complex and take the declared homology", "typed adapters only; no group identification across lineages", ("SF-11", "SF-13"), (SOURCE_PINS[3][0], SOURCE_PINS[9][0], SOURCE_PINS[10][0]), "promoted"),
    ("SF-15", "logarithm branches form a Z-torsor translated by winding, while every positive derivative and Jacobian Gram of E(x,y;k) is branch blind", "the exponential covering and dE=e^x dx-dy/y", "complex logarithm on nonzero domains with explicit branch data", ("SF-1", "SF-2"), (SOURCE_PINS[4][0],), "promoted"),
    ("SF-16", "degree-at-most-four polynomials with fixed r-jet over F_p form an affine torsor under the higher-coefficient kernel of order p^(4-r), and successive truncations obey exact nested kernels", "coefficient truncation and direct kernel calculation", "p=2,3 and r=0,1,2,3 for the finite controls; the linear kernel statement is general", ("SF-4",), (SOURCE_PINS[4][0],), "promoted"),
    ("SF-17", "the nested EML identity E(E(x,y;k),1)=exp(e^x)/y on y nonzero descends through the entire internal logarithm branch torsor", "outer exponentiation kills the 2*pi*i*k deck translation", "the displayed EML tree and y nonzero", ("SF-15",), (SOURCE_PINS[4][0],), "promoted"),
    ("SF-18", "real matrices have the same row Gram matrix exactly when related by a right orthogonal transformation, so Gram records the complete Euclidean row geometry", "extend the induced row-span isometry to the ambient real space", "finite real matrices of the same shape", ("SF-3",), (SOURCE_PINS[5][0],), "promoted"),
    ("SF-19", "integral points in one real Gram fibre can split into signed-permutation orbits with different determinantal divisors and stabilizers; Fitting data detects but does not classify that arithmetic groupoid", "O(n,Z) is the signed-permutation group, Cauchy-Binet aggregates squared minors, and explicit controls establish both nonreflections", "the structural orbit statements plus the frozen bounded controls; no classification of integral Gram representations", ("SF-18",), (SOURCE_PINS[5][0], SOURCE_PINS[9][0]), "promoted"),
    ("SF-20", "X_A/poly-topology, ETP, EML, metric/factorization, and CRT/fold instantiate one typed loss-fibre-descent schema; residual information is measured after the certified symmetry quotient, while the participating fibres remain distinct typed objects", "compose the explicit r7 adapters and apply SF-1 through SF-7, using inertia for CRT and Gram branch strata", "only the five declared adapter families and their stated scopes", ("SF-2", "SF-3", "SF-5", "SF-10", "SF-13", "SF-17", "SF-19"), (SOURCE_PINS[6][0], SOURCE_PINS[9][0], SOURCE_PINS[10][0]), "promoted"),
))


FORBIDDEN = tuple(ForbiddenExtension(*row) for row in (
    ("every preimage is a torsor", "torsor structure needs a transitive free kernel action", "construct the missing action and prove freeness/transitivity"),
    ("sampled constancy proves factorization", "SF-2 requires constancy on every strict fibre", "a symbolic proof covering every fibre"),
    ("orbit sets retain stabilizers", "ordinary orbit sets discard automorphism groups", "work in the action groupoid or stack"),
    ("nested kernels are exact without surjectivity", "surjectivity is used to hit every element of ker g", "a corrected image term or a proved lifting condition"),
    ("every descent groupoid has an H1 class", "H1 needs an affine action on an abelian torsor", "construct the torsor module and affine action"),
    ("nontrivial Fourier coefficients are canonical scalars", "they depend on origin by a character phase", "retain a character line or supply a canonical trivialization"),
    ("path integration creates secondary information", "it only aggregates a supplied weight", "derive a natural nonconstant weight externally"),
    ("finite cyclic Fourier proves analytic path integration", "the infinite log cover and functional measures require analytic control", "an independently constructed analytic measure and convergence theorem"),
    ("Q_A^pinch is the full X_A quotient", "other self-equivalences may identify residual classes", "compute the remaining self-equivalence action"),
    ("nonzero pinch residue proves distinct homotopy type", "only vanishing gives a certified pinch equivalence", "an absolute invariant separating two residual classes"),
    ("raw X_A lift count is invariant", "origins, pinches, and other symmetries change raw coordinates", "an orbit classification under all compatible self-equivalences"),
    ("Gamma module sign equals cell orientation", "SF-9 proves the two actions differ", "a scoped comparison identifying them under extra structure"),
    ("ETP H2 is literally X_A Ext1", "degree, variance, coefficients, and semantics differ", "a concrete functor and proved natural isomorphism in a restricted category"),
    ("field ETP determines arithmetic Ext", "short exact vector-space sequences split while integral Ext may persist", "an integral proof-complex model with torsion"),
    ("finite jets determine analytic germs", "every finite truncation has a higher-coefficient kernel", "an analytic class with a finite-determinacy theorem"),
    ("finite branch quotients replace the logarithm cover", "the true branch torsor is infinite and carries winding", "a justified finite monodromy quotient for a specified observable"),
    ("real Gram classifies integral realizations", "one real orbit splits into arithmetic orbits", "an arithmetic orbit classification"),
    ("Fitting classifies the arithmetic Gram fibre", "equal divisor data can leave distinct integral orbits", "a conservative restricted subcategory theorem"),
    ("every inertia stratum is an algebraic ramification divisor", "a groupoid stabilizer jump alone has no algebraic divisor structure", "an algebraic moduli map with proved local multiplicities"),
    ("the unified schema is one universal fibre ontology", "SF-20 is a typed adapter theorem and preserves nonidentical endpoints", "a family of explicit natural equivalences, not a shared name"),
))


def evidence_payload():
    sources = {}
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        if actual != expected:
            raise AssertionError(f"Work 639 source pin changed: {path}")
        sources[path] = json.loads((root() / path).read_text())
    preceding = set()
    dependencies_ordered = True
    for row in PARTS:
        dependencies_ordered &= set(row.dependencies) <= preceding
        preceding.add(row.identifier)
    checks = {
        "all_source_evidence_passes": all(source["failures"] == 0 for source in sources.values()),
        "twenty_theorem_parts": len(PARTS) == 20,
        "all_parts_promoted": all(row.status == "promoted" for row in PARTS),
        "all_parts_scoped": all(row.scope for row in PARTS),
        "all_parts_have_mechanisms": all(row.proof_mechanism for row in PARTS),
        "all_dependencies_precede": dependencies_ordered,
        "all_artifacts_are_pinned": all(artifact in dict(SOURCE_PINS) for row in PARTS for artifact in row.artifacts),
        "twenty_forbidden_extensions": len(FORBIDDEN) == 20,
        "all_forbidden_have_reopenings": all(row.reopening_trigger for row in FORBIDDEN),
        "fibre_calculus_certified": sources[SOURCE_PINS[0][0]]["checks"]["factorization_blindness_is_if_and_only_if_for_surjections"],
        "XA_affine_symmetry_certified": sources[SOURCE_PINS[1][0]]["checks"]["splitting_action_affine_not_assumed_linear"],
        "XA_pinch_Ext_certified": sources[SOURCE_PINS[2][0]]["checks"]["cokernel_is_Ext1"],
        "ETP_H2_certified": sources[SOURCE_PINS[3][0]]["checks"]["selected_H2_separates"],
        "EML_two_fibres_certified": sources[SOURCE_PINS[4][0]]["checks"]["branch_and_jet_fibres_distinguished"],
        "Gram_arithmetic_split_certified": sources[SOURCE_PINS[5][0]]["checks"]["Gram_does_not_determine_arithmetic_lattice"],
        "groupoid_boundary_certified": sources[SOURCE_PINS[6][0]]["checks"]["H1_not_forced_on_every_subject"],
        "finite_path_boundary_certified": sources[SOURCE_PINS[7][0]]["checks"]["path_integral_not_information_creation"],
        "census_candidate_free": sources[SOURCE_PINS[8][0]]["grammar"]["candidate"] is None,
        "tournament_primary_exact": sources[SOURCE_PINS[9][0]]["primary_relation"] == "loss-fibre-descent-schema",
        "r7_candidates_not_promoted": sources[SOURCE_PINS[10][0]]["checks"]["no_candidate_promoted"],
    }
    payload = {
        "format_version": "Coh_poly/secondary-fibre-descent-theorem/v1",
        "identifier": "Coh_poly/work639-secondary-fibre-descent-theorem-evidence/v1",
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


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode("utf-8")


def write_evidence():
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
    fibre_calculus_promoted: bool
    XA_pinch_Ext_promoted: bool
    derived_triad_promoted: bool
    EML_fibres_promoted: bool
    metric_arithmetic_promoted: bool
    unified_schema_promoted: bool
    full_XA_classification_promoted: bool
    universal_weight_promoted: bool
    universal_fibre_ontology_promoted: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    ids = {row.identifier for row in PARTS}
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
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
        fibre_calculus_promoted={"SF-1", "SF-2", "SF-3", "SF-4", "SF-5", "SF-6", "SF-7"} <= ids,
        XA_pinch_Ext_promoted={"SF-8", "SF-9", "SF-10", "SF-11", "SF-12"} <= ids,
        derived_triad_promoted="SF-14" in ids,
        EML_fibres_promoted={"SF-15", "SF-16", "SF-17"} <= ids,
        metric_arithmetic_promoted={"SF-18", "SF-19"} <= ids,
        unified_schema_promoted="SF-20" in ids,
        full_XA_classification_promoted=False,
        universal_weight_promoted=False,
        universal_fibre_ontology_promoted=False,
        conclusion=(
            "the-secondary-fibre-campaign-promotes-a-scoped-loss-fibre-"
            "descent-theorem-with-XA-Ext-ETP-H2-EML-branch-and-jet-metric-"
            "arithmetic-inertia-and-finite-Fourier-pushforward-sectors-"
            "while-preserving-every-typed-boundary"
        ),
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.theorem_parts == 20,
        report.forbidden_extensions == 20,
        report.checks == report.passed == 20,
        report.fibre_calculus_promoted,
        report.XA_pinch_Ext_promoted,
        report.derived_triad_promoted,
        report.EML_fibres_promoted,
        report.metric_arithmetic_promoted,
        report.unified_schema_promoted,
        not report.full_XA_classification_promoted,
        not report.universal_weight_promoted,
        not report.universal_fibre_ontology_promoted,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 639 secondary fibre descent theorem")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
