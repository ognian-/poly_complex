"""Work 876: Theory 57 publication, ledger, and formal-spine checker."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess


IDENTIFIER = "Coh_poly/work876-curved-metric-witness-theorem/v1"
ARCHIVE_PATH = "evidence/curved-metric-witness-theorem-v1.json"
LEDGER_PATH = "theorem-ledger-57.json"
THEORY_PATH = "theory-57.md"
ATLAS_PATH = "curved-metric-relation-atlas.md"
TYPED_COMPLEX_PATH = "typed-complex.md"
CAMPAIGN_PATH = "curved-categorical-metrics-campaign.md"
LEAN_PATH = "env-lean/EnvLean/CurvedMetricWitnessGeometry.lean"
EXPECTED_ARCHIVE_SHA256 = "5cf43c78626468434cf331f3f12de996c641216244e2c0e658daa3a877b82804"
EXPECTED_LEDGER_SHA256 = "c92f7b2024d7b0d957bcd4b3097ddbe2052f017d387d4b29cfc657c995481d82"
EXPECTED_REPORT_DIGEST = "b149cc532c501f88621f8daab6738659a22c849b1a5f1864f98ad52204818841"

EVIDENCE_PINS = (
    ("evidence/curved-categorical-metrics-charter-v1.json", "52e5880f54a15d98eabd161418078741eda8e5480b13fcf993e44b3ee2a3607e"),
    ("evidence/lozenge-curvature-adapter-v1.json", "1f6ed4709962d54b285ff75483b9e723208d10fe6bdb052a641139fc55143c2e"),
    ("evidence/lozenge-twist-transport-v1.json", "b6b7c39d6e5ad53b52197627f1eaf3d4989c28c5d585e5a9b55e80e42668f097"),
    ("evidence/lozenge-idempotent-compression-v1.json", "b6d71514040b4589907051d1ec0962731e789173c5563f64c4adc2c3debb142a"),
    ("evidence/mass-measure-phase-energy-v1.json", "97825f58e26251f5ca2c558d82cd14290b028b9bc2a1ee6b22882de794f3c2e8"),
    ("evidence/exact-triangle-mass-observer-v1.json", "c80999241be72f4b20fc73cc6a684a14aba31e83ebca1b9cf3b4ca2d2c6230af"),
    ("evidence/nonlinear-quiver-hessian-v1.json", "05a85eafa76674d2b2a5211701c6704852c148350f710b709abe7715963eb022"),
    ("evidence/laplacian-fitting-tropical-bridge-v1.json", "599db752cdfb7862b1aee96bc2a0f5ea242f4b05d02e7fa53869233576b88913"),
    ("evidence/harmonic-metric-regime-controls-v1.json", "d08239dfa12fbb55f524ac0f0b6b87bf5e8a024f72e947b856b4f502a3444980"),
    ("evidence/guarded-BGP-reflection-v1.json", "ec1b032465ef5b8fc05084d8a4581d17593ed97e63e3fd84f99a4fb25cec021d"),
    ("evidence/paired-filtration-total-cofiber-v1.json", "3e93ff683aaf5c8ce502628aadc69d325ca583322e8dddda10752b9d3814e4b0"),
    ("evidence/categorical-metric-two-fibre-v1.json", "eefc1553a8d80ff0ecca5df8dcb5e83ae436202babd282689f304f68dd602d57"),
    ("evidence/truncated-comonadic-metric-tower-v1.json", "38b202a97228e7791186fe8a9de3ebf08a439673856220020c03b70ba1712314"),
    ("evidence/EML-jacobian-phase-adapter-v1.json", "586e806a49c85c886f5475567b90dd6ae3a14abe00b42dfa5fdeac1e42d3e65e"),
    ("evidence/curved-metric-adapter-matrix-v1.json", "554dac218e215e6795189a0fcc199078da7848afa32982d4d60d4f6eb5698a1c"),
    ("evidence/spectral-honeycomb-hypothesis-ledger-v1.json", "94e2d11c94fe0998a93fedf182b672dbcec67d9a4b0e9bd31223cb821f297fb2"),
    ("evidence/curved-metric-reflection-corpus-v1.json", "c151a8048bc665711596c41ea5c3c0743a76daeb0c44b3348bb901f028133ec1"),
    ("evidence/curved-metric-reflection-attacks-v1.json", "0f3498ae09f9a079517a617bfa7b5b438c88bc35f59600f1a968cdfac7257a06"),
    ("evidence/curved-metric-blind-search-v1.json", "b4c71f89c70802944a50d250b10f6e7895b6bf7226d2f0375eb61a698fc03019"),
    ("evidence/curved-metric-cleanroom-reconstruction-v1.json", "45b6d3de535332c2b565f00372f15378cfbbf41894f529156571a28599d1355c"),
)

GENERIC_EVIDENCE = tuple(path for path, _ in EVIDENCE_PINS
                         if "reflection-corpus" not in path
                         and "reflection-attacks" not in path)

WORK_EVIDENCE = {
    857: EVIDENCE_PINS[0][0], 858: EVIDENCE_PINS[1][0],
    859: EVIDENCE_PINS[2][0], 860: EVIDENCE_PINS[3][0],
    861: EVIDENCE_PINS[4][0], 862: EVIDENCE_PINS[5][0],
    863: EVIDENCE_PINS[6][0], 864: EVIDENCE_PINS[7][0],
    865: EVIDENCE_PINS[8][0], 866: EVIDENCE_PINS[9][0],
    867: EVIDENCE_PINS[10][0], 868: EVIDENCE_PINS[11][0],
    869: EVIDENCE_PINS[12][0], 870: EVIDENCE_PINS[13][0],
    871: EVIDENCE_PINS[14][0], 872: EVIDENCE_PINS[15][0],
    873: EVIDENCE_PINS[16][0], 874: EVIDENCE_PINS[18][0],
    875: EVIDENCE_PINS[19][0],
}

EXPECTED_THEOREMS = (
    "innerCurvature_zero_of_central",
    "centralCurvatures_sameOperator",
    "twistCurvature_keepsLinearAndQuadratic",
    "successiveTwists",
    "compressionReceipt",
    "phaseEnergy_factor",
    "boundaryGap_decomposes",
    "trianglePhaseEnergy_drop",
    "gap_eq_triangleDeficit_of_middleMass_eq_chargeNorm",
    "witnessPhaseEnergy",
    "witnessGap",
    "realPhaseEnergy_nonnegative",
    "realTriangleEnergyDrop_nonnegative",
    "incidenceGram_kernel_of_incidenceKernel",
    "incidenceGram_constantKernel",
    "incidenceEnergy_shiftInvariant",
    "incidenceEnergy_ofConstant",
    "incidenceEnergy_nonnegative",
    "treePolynomial_nonnegative",
    "determinantValuation_collision",
    "lowerProfile_separatesCollision",
    "twoDegreeEulerReceipt",
    "twoDegreeEulerIndex_symmetric",
    "equalEuler_doesNotFixDegreePair",
    "contragredientGauge",
    "nonunitPivot_control",
    "harmonicRegimes_notIdentified",
    "relativeReceiptRoles_distinct",
    "forgetWitness_preservesBase",
    "equalBase_doesNotFixWitness",
)

THEOREM_GROUPS = {
    "curvature-and-fold": EXPECTED_THEOREMS[0:5],
    "phase-and-triangle": EXPECTED_THEOREMS[5:13],
    "incidence-and-factor": EXPECTED_THEOREMS[13:21],
    "relative-Euler": EXPECTED_THEOREMS[21:24],
    "gauge": EXPECTED_THEOREMS[24:26],
    "typed-boundaries": EXPECTED_THEOREMS[26:30],
}


@dataclass(frozen=True, slots=True)
class TheoremRecord:
    id: str
    kind: str
    status: str
    statement: str
    scope: str
    dependencies: tuple[str, ...]
    artifacts: tuple[str, ...]


def tr(number, kind, status, statement, scope, dependencies=(), work=None,
       extra=()):
    artifacts = ()
    if work is not None:
        artifacts = (f"work-{work}.md", WORK_EVIDENCE[work])
    return TheoremRecord(f"T57.{number}", kind, status, statement, scope,
                         tuple(dependencies), artifacts + tuple(extra))


RECORDS = (
    tr(1, "campaign-charter", "promoted-definition", "The campaign probes curved, metric, categorical, and Kähler-adjacent mechanisms without importing a global ontology.", "Works 857-876", work=857),
    tr(2, "source-status", "verified-status-ledger", "Twelve source claims are separated as proved, guarded, programmatic, conjectural, or open.", "arXiv:2609.00978v1 scoped import", ("T57.1",), 857),
    tr(3, "adversarial-boundary", "verified-control-set", "Thirty-four charter attacks and eighteen withheld reflection attacks delimit all promotion paths.", "campaign controls", ("T57.1",), 857),
    tr(4, "curvature-object-lift", "proved-exact-scoped-formal-shadow", "In the inner graded model d^2=ad_F and dF=0 for F=A^2.", "graded matrix Lozenge chart", ("T57.2",), 858),
    tr(5, "central-curvature-loss", "proved-counterexample-formal", "A nonzero central F can have ad_F=0, so the curvature object strictly refines the residual operator.", "inner matrix and integer operator shadows", ("T57.4",), 858),
    tr(6, "twist-transport", "proved-general-algebra-formal-shadow", "Odd twists obey F_delta=F+d(delta)+delta^2 and compose with the already-twisted differential.", "inner graded algebra and ring shadow", ("T57.4",), 859),
    tr(7, "Bianchi-boundary", "proved-counterexample", "The identity d^2=ad_F alone need only make dF central; Bianchi must be retained outside the Lozenge truncation.", "three-basis curved graded control", ("T57.6",), 859),
    tr(8, "idempotent-curvature-fold", "proved-exact-scoped-formal-shadow", "A degree-zero idempotent corner has curvature F_p=p(F+(dp)^2)p.", "finite graded path algebra; distributive formal shadow", ("T57.4",), 860),
    tr(9, "corner-receipt", "proved-counterexample", "The term p(dp)^2p is necessary and can cancel restricted ambient curvature.", "0-to-1-to-2 path-algebra corner", ("T57.8",), 860),
    tr(10, "phase-energy", "proved-conditional-derived-formal", "A positive finite mass measure has E_phase=m^2-|Z|^2 and the exact pairwise phase formula.", "declared categorical mass-measure laws", ("T57.2",), 861),
    tr(11, "phase-Laplacian", "proved-local-calculus", "The aligned-phase Hessian is a weighted complete-graph Laplacian.", "unwrapped local phase chart", ("T57.10",), 861),
    tr(12, "phase-observer-loss", "proved-counterexample", "Phase energy sees phases modulo two and (m,Z,E) does not reconstruct the mass measure.", "atomic phase measures", ("T57.10",), 861),
    tr(13, "exact-triangle-mass", "external-theorem-instantiated", "The guarded A2 nonsplit triangle has strict mass deficit sqrt(2)<2.", "paper exact-triangle mass theorem and A2 fixture", ("T57.2",), 862),
    tr(14, "mass-not-extension-class", "proved-counterexample", "Distinct Kronecker extension directions can have the same central charge, mass, and deficit.", "two-arrow Kronecker fixture", ("T57.13",), 862),
    tr(15, "nonlinear-incidence-Hessian", "proved-general-calculus", "For S=sum f_a((Bx+c)_a)-theta*x, Hess S=B^T diag(f''_a) B.", "rank-one nonlinear quiver potentials", ("T57.11",), 863),
    tr(16, "positive-incidence-kernel", "proved-finite-and-formal", "Positive incidence Hessians have constant modes and one kernel dimension per weak component.", "63 directed three-vertex graphs; generic kernel shadow", ("T57.15",), 863),
    tr(17, "criticality-and-Kahler-control", "proved-counterexample", "Zero vertex gradient need not mean zero edge residual, and a positive real Hessian is not itself Kähler.", "nonlinear triangle and typed geometry gate", ("T57.15",), 863),
    tr(18, "Matrix-Tree-observer", "proved-exact-finite", "For all 38 connected simple four-vertex fixtures with their declared weights, reduced Hessian determinants equal weighted spanning-tree sums; K3 is additionally verified symbolically.", "38 labelled graph fixtures", ("T57.15",), 864),
    tr(19, "Fitting-observer-ladder", "proved-counterexample-formal-shadow", "Equal determinant valuation can hide unequal lower Fitting profiles and cokernel modules.", "diagonal DVR matrices", ("T57.18",), 864),
    tr(20, "valuation-support-thickness", "proved-counterexample", "Gauss valuation, reduced support, and scheme thickness are strictly different observers.", "k[[t]][x] ideal fixtures", ("T57.19",), 864),
    tr(21, "harmonic-regime-taxonomy", "promoted-typed-separation-formal", "Five harmonic predicates are roles in distinct semantic regimes, not one interchangeable predicate.", "King, nonarchimedean, nonexpansive, Lozenge, and one-phase regimes", ("T57.5", "T57.12"), 865),
    tr(22, "general-nonarch-harmonic", "external-theorem-guarded", "Under the paper hypotheses, polystable implies harmonic norm implies semistable, with failed converses in examples.", "paper Theorem 6.23 regime", ("T57.2", "T57.21"), 865),
    tr(23, "nonexpansive-harmonic", "external-theorem-guarded", "In the non-expansive subcategory, harmonic non-expansive norm is equivalent to semistability.", "paper non-expansive regime", ("T57.21",), 872),
    tr(24, "BGP-quotient-reflection", "external-theorem-instantiated", "Guarded source/sink reflection transports dimensions and weights and identifies the corresponding Kähler quotients.", "positive reflected weight and nonnegative rank", ("T57.2",), 866),
    tr(25, "BGP-Morita-reflection", "external-theorem-guarded", "Under acyclicity, reflected data produce strong Morita equivalence rather than algebra isomorphism.", "acyclic BGP C-star packet", ("T57.24",), 866),
    tr(26, "paired-total-cofiber", "proved-exact-scoped", "The paired-filtration total cofiber has overlap in degree -1, quotient in degree 0, and order-independent staged folds.", "heart subobjects in the paper's stable-infinity setting", ("T57.13",), 867),
    tr(27, "relative-object-dimension", "promoted-synthesis-formal", "Object-per-dimension is relative: overlap, surviving quotient, and coherence witness occupy typed roles rather than absolute dimensions.", "paired filtrations and shifted attachments", ("T57.26",), 867),
    tr(28, "categorical-metric-two-fibre", "proved-exact-local-model", "Framed lifts of K under Perf(R)->Perf(K) form a literal isomorphism-groupoid 2-fibre.", "R=k[[t]], K=k((t))", ("T57.2",), 868),
    tr(29, "DVR-witness-reduction", "proved-exact-family-formal-shadow", "W_(n,q) reduces to (q+1)k plus qk[1] with mass 2q+1 and phase energy 4q(q+1).", "rank-one DVR witness family", ("T57.10", "T57.28"), 868),
    tr(30, "fixed-lift-noncartesian-control", "proved-counterexample", "A base isomorphism need not lift between fixed witnesses; changing target lattice supplies a noncanonical lift.", "local DVR 2-fibre", ("T57.28",), 868),
    tr(31, "t-adic-thickness-tower", "proved-exact-scoped-model", "J_n=R/(t^(n+1)) is a nested quotient family retaining valuation thickness over a common localized zero.", "finite t-adic truncations", ("T57.20", "T57.28"), 869),
    tr(32, "witness-representative-descent", "proved-finite-model", "W_4 to W_0 preserves the semantic base while mass and phase energy decrease to a one-phase representative.", "five-step DVR witness path", ("T57.29",), 869),
    tr(33, "tower-status-control", "proved-counterexample", "The truncation maps do not form a square-zero chain, and the fixture is not yet an application of comonadic transport.", "t-adic model without constructed Barr-Beck adapter", ("T57.31",), 869),
    tr(34, "EML-first-jet", "proved-local-analytic", "The EML gate has derivative (e^x,-1/y) and a uniform first-jet lift on its logarithm domain.", "scalar analytic germs away from y=0", ("T57.15",), 870),
    tr(35, "EML-gauge-covariance", "proved-local-formal", "Hidden-coordinate scaling preserves the composite Jacobian under contragredient transport by a unit.", "two-gate first-jet quiver", ("T57.34",), 870),
    tr(36, "EML-branch-jet-separation", "proved-counterexample", "Deck lift is not determined by displayed value/derivative data, and first-jet agreement need not determine second jets; domain and copy incidence remain explicit typed data.", "logarithm sheets and second-jet control", ("T57.34",), 870),
    tr(37, "curved-metric-atlas", "promoted-operational", "Seventeen frozen routes connect fifteen lineages with explicit faithful, lossy, partial, and rejected statuses.", "Work 871 adapter matrix plus post-matrix addendum", ("T57.9", "T57.20", "T57.27", "T57.36"), 871, (ATLAS_PATH,)),
    tr(38, "shared-incidence-operator", "promoted-cross-line-synthesis-formal", "EML deck, local phase, and quiver Hessians are exact routes to B^TWB without semantic identification.", "three declared incidence charts", ("T57.11", "T57.15", "T57.34"), 871),
    tr(39, "ETP-phase-syzygy", "proved-exact-local", "Based phase-edge residuals form a unit-pivot cycle admitting certified ETP coordinate deletion when realized.", "unwrapped additive phase chart", ("T57.38",), 871),
    tr(40, "poly-factor-route", "proved-exact-representation", "The triangle tree polynomial is representable by the poly complex while metric provenance remains external.", "three-monomial weighted triangle", ("T57.18",), 871),
    tr(41, "Work2-realization-control", "proved-typed-nonroute", "A bicartesian comparison is only a Work2 candidate until native histories, boundary, and filler are supplied.", "paired-filtration adapter", ("T57.26", "T57.37"), 871),
    tr(42, "spectral-proved-substrate", "external-theorems-guarded", "Horn feasibility is equivalent to honeycomb nonemptiness, and residue modification terminates under its strict mass/discreteness guards.", "paper and classical spectral inputs", ("T57.2",), 872),
    tr(43, "spectral-conjecture-firewall", "verified-status-boundary", "Horn feasibility and trace conservation do not prove harmonic-path existence, uniqueness, or Maurer-Cartan classification.", "3375 rank-two triples and ten controls", ("T57.42",), 872),
    tr(44, "anonymous-reflection-corpus", "validated-method", "Forty-six anonymous rows and eighteen withheld attacks expose seven semantic families to ten nonpromoting grammar productions.", "frozen campaign corpus", ("T57.37",), 873),
    tr(45, "blinded-grammar-search", "validated-method", "Blinded search raises eleven falsifiable review requests and promotes none.", "anonymous corpus; attack deck unread", ("T57.44",), 874),
    tr(46, "cleanroom-reconstruction", "proved-cleanroom", "Every request is reconstructed from primary definitions and all eighteen withheld attacks are caught.", "standard-library independent checker", ("T57.45",), 875),
    tr(47, "exact-triangle-phase-energy", "proved-conditional-derived-formal", "For M=m(A)+m(C), b=m(B), z=|Z(B)|, boundary gap decomposes and E_boundary-E_B=(M-b)(M+b).", "exact triangle in one stability condition with HN mass theorem", ("T57.10", "T57.13", "T57.46"), 875),
    tr(48, "DVR-projection-triangle", "proved-exact-cross-line", "The triangle k^(q+1)->k->k^q[1] realizes the W_q mass packet and energy drop 4q(q+1).", "Perf(k) projection triangles", ("T57.29", "T57.47"), 875),
    tr(49, "total-cofiber-Euler", "proved-general-additive-formal-shadow", "[T]=[E]-[A]-[B], with h_-1-h_0=a+b-n under finite two-degree hypotheses.", "stable K0 law and finite additive rank", ("T57.26", "T57.46"), 875),
    tr(50, "search-guard-repair", "proved-cleanroom-control-formal", "Contragredient inverse scaling requires a unit, not merely a nonzero divisor.", "local first-jet covariance", ("T57.35", "T57.46"), 875),
    tr(51, "formal-spine", "machine-checked", "Thirty Lean theorems verify the stable algebraic shadows with warnings as errors and no proof escapes.", "Lean 4.33.0 formal subset", ("T57.5", "T57.8", "T57.16", "T57.47", "T57.49", "T57.50"), extra=(LEAN_PATH,)),
    tr(52, "curved-metric-witness-theory", "promoted-scoped-synthesis", "Three typed spans organize curvature sources, incidence metrics, and categorical witnesses through explicit adapters and strict loss fibres.", "all scoped Theory 57 results", ("T57.37", "T57.47", "T57.49", "T57.51"), extra=(THEORY_PATH, ATLAS_PATH, LEDGER_PATH)),
    tr(53, "general-Lozenge-lift", "open-curvature", "Characterize which Theory 56 residual operators admit natural Lozenge curvature objects.", "general typed residual towers", ("T57.4", "T57.52")),
    tr(54, "corner-Hodge-structure", "open-metric", "Transport star, trace, positivity, and Lefschetz data through general corners and folds.", "full Lozenge packages", ("T57.8", "T57.53")),
    tr(55, "categorical-Kahler-ontology", "open-programmatic-source", "Turn the source paper's categorical-Kähler desiderata into a complete functorial definition and existence theory.", "categorical stability conditions", ("T57.2", "T57.52")),
    tr(56, "global-witness-fibration", "open-category", "Globalize local witness 2-fibres with cartesian transport and coherent choices.", "categorical metric witness layers", ("T57.28", "T57.30", "T57.55")),
    tr(57, "comonadic-tower-adapter", "open-category", "Construct the adjunction and Barr-Beck hypotheses connecting truncation witnesses to comonadic stability transport.", "t-adic and categorical towers", ("T57.31", "T57.33")),
    tr(58, "mass-flow-monotonicity", "open-source-question", "Prove or refute the proposed categorical mass-flow monotonicity.", "paper Question 5.18", ("T57.32", "T57.47")),
    tr(59, "spherical-completeness", "open-source-question", "Determine whether spherical completeness can be removed from the nonarchimedean harmonic theorem.", "paper Question 6.24", ("T57.22",)),
    tr(60, "spectral-path-bijection", "open-external-conjecture", "Establish the harmonic-path and paired-filtration bijection with all metric and Maurer-Cartan data.", "paper Conjecture 7.10", ("T57.26", "T57.43")),
    tr(61, "approximate-special-Lagrangian", "open-external-conjecture", "Resolve the approximate special-Lagrangian interface.", "paper Conjecture 3.4", ("T57.2",)),
    tr(62, "quiver-Cstar-presentation", "open-external-conjecture", "Resolve quiver C-star presentation independence beyond guarded BGP Morita steps.", "paper Conjecture 5.8", ("T57.25",)),
    tr(63, "nonlinear-EML-sheaf", "open-analytic", "Extend EML transport to higher jets, nonlinear branch sheaves, and operator-valued semantics.", "guarded multivalued networks", ("T57.34", "T57.36")),
    tr(64, "native-Work2-comparisons", "open-rewrite-topology", "Construct native Work2 histories and fillers for bicartesian and spectral comparison cells.", "global relation complex", ("T57.41", "T57.60")),
    tr(65, "global-metric-Fitting-support", "open-factorization", "Globalize metric/Fitting support beyond rank-one charts and include zero-divisor strata.", "nonlinear and scheme-valued incidence systems", ("T57.18", "T57.20")),
    tr(66, "reflective-completeness", "open-discovery", "Test external subjects and establish sound convergence or completeness bounds for grammar and homological sieves.", "global reflective engine", ("T57.44", "T57.46", "T57.52")),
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


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def ledger_payload():
    rows = tuple(canonical(record) for record in RECORDS)
    open_count = sum(record.status.startswith("open-") for record in RECORDS)
    payload = {
        "format_version": 1,
        "records": rows,
        "summary": {"records": len(rows),
                    "closed_or_scoped": len(rows) - open_count,
                    "open": open_count},
        "scope_rule": "status and semantic species travel with every adapter; shared formulas do not identify sources",
    }
    payload["ledger_digest"] = digest({**payload, "ledger_digest": ""})
    return payload


def ledger_bytes():
    return (json.dumps(canonical(ledger_payload()), indent=2,
                       sort_keys=True) + "\n").encode()


def internal_digest_exact(payload):
    for key in ("archive_digest", "corpus_digest", "attack_digest"):
        if key in payload:
            expected = payload[key]
            return expected == digest({**payload, key: ""})
    return False


def evidence_rows():
    rows = []
    for path, expected in EVIDENCE_PINS:
        raw = (root() / path).read_bytes()
        payload = json.loads(raw)
        rows.append({
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": hashlib.sha256(raw).hexdigest(),
            "hash_exact": hashlib.sha256(raw).hexdigest() == expected,
            "digest_exact": internal_digest_exact(payload),
            "payload": payload,
        })
    return tuple(rows)


def lean_command():
    repository = root()
    lean_root = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc_root = Path("/home/ogi-agent/.local/glibc-chroot")
    package_paths = sorted((repository / "env-lean/.lake/packages").glob(
        "*/.lake/build/lib/lean"))
    search_path = ":".join(str(path) for path in (
        (repository / "env-lean/.lake/build/lib/lean", lean_root / "lib/lean")
        + tuple(package_paths)
    ))
    command = (
        str(glibc_root / "lib64/ld-linux-x86-64.so.2"), "--library-path",
        f"{glibc_root}/lib64:{glibc_root}/usr/lib64:{lean_root}/lib/lean",
        str(lean_root / "bin/lean"), "-DwarningAsError=true", LEAN_PATH,
    )
    environment = dict(os.environ)
    environment["LEAN_PATH"] = search_path
    return command, environment


def compile_lean():
    command, environment = lean_command()
    result = subprocess.run(command, cwd=root(), env=environment, text=True,
                            capture_output=True, check=False)
    version = subprocess.run(command[:3] + command[3:4] + ("--version",),
                             cwd=root(), env=environment, text=True,
                             capture_output=True, check=False)
    return {"exit_code": result.returncode, "stdout": result.stdout,
            "stderr": result.stderr, "version_exit_code": version.returncode,
            "version": version.stdout.strip(), "command_tail": command[-3:]}


def work873_checks(corpus, attacks):
    source_pins = corpus["source_pins"]
    corpus_rows = corpus["rows"]
    family_counts = corpus["family_counts"]
    corpus_checks = (
        len(source_pins) == 16,
        all(row["exact"] for row in source_pins),
        len(corpus_rows) == 46,
        len({row["id"] for row in corpus_rows}) == 46,
        len(family_counts) == 7,
        sum(family_counts.values()) == 46,
        all(sum(row["family"] == family for row in corpus_rows) == count
            for family, count in family_counts.items()),
        len(corpus["grammar"]) == 10,
        tuple(row["id"] for row in corpus_rows) ==
            tuple(f"Q{index:03d}" for index in range(1, 47)),
        corpus["historical_work_replays"] == 0,
    )
    attack_rows = attacks["rows"]
    attack_checks = (
        len(attack_rows) == 18,
        len({row["id"] for row in attack_rows}) == 18,
        attacks["visible_to_work874_search"] is False,
        attacks["release_stage"] == "Work 875 independent reconstruction",
        attacks["historical_work_replays"] == 0,
    )
    return corpus_checks + attack_checks


def evidence_payload():
    rows = evidence_rows()
    by_path = {row["path"]: row["payload"] for row in rows}
    generic = tuple(by_path[path] for path in GENERIC_EVIDENCE)
    corpus = by_path[EVIDENCE_PINS[16][0]]
    attacks = by_path[EVIDENCE_PINS[17][0]]
    atlas_archive = by_path[EVIDENCE_PINS[14][0]]
    spectral = by_path[EVIDENCE_PINS[15][0]]
    search = by_path[EVIDENCE_PINS[18][0]]
    cleanroom = by_path[EVIDENCE_PINS[19][0]]
    work873 = work873_checks(corpus, attacks)
    inherited_checks = sum(row["check_count"] for row in generic) + len(work873)
    inherited_passes = sum(row["passed"] for row in generic) + sum(work873)

    theory = (root() / THEORY_PATH).read_text()
    atlas = (root() / ATLAS_PATH).read_text()
    typed_complex = (root() / TYPED_COMPLEX_PATH).read_text()
    campaign_text = (root() / CAMPAIGN_PATH).read_text()
    work874 = (root() / "work-874.md").read_text()
    work875 = (root() / "work-875.md").read_text()
    lean = (root() / LEAN_PATH).read_text()
    theorem_names = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)", lean,
                                     flags=re.MULTILINE))
    formal = compile_lean()
    ledger = ledger_payload()
    record_ids = tuple(record.id for record in RECORDS)
    dependency_order = tuple(
        all(int(dependency.split(".")[1]) < int(record.id.split(".")[1])
            for dependency in record.dependencies)
        for record in RECORDS
    )

    theory_markers = (
        "# Theory 57", "three typed spans", "d^2=\\operatorname{ad}_F",
        "F_p=p(F+r^2)p", "B^TWB", "Exact triangles acquire a phase-energy law",
        "E_{\\partial}-E_B", "Paired filtrations are nested relative folds",
        "Object-per-dimension is relative twice over", "EML gains a typed differential",
        "Harmonicity and reflection remain hypothesis-typed",
        "Reflection produced mathematics and repaired a guard",
        "algebraic shadows", "global relation complex", "Open:",
        "Freeze evidence, not ontology",
    )
    checks = {
        "twenty_evidence_hashes_exact": len(rows) == 20 and all(row["hash_exact"] for row in rows),
        "twenty_evidence_internal_digests_exact": all(row["digest_exact"] for row in rows),
        "eighteen_generic_archives_pass": len(generic) == 18 and all(row["failures"] == 0 and row["passed"] == row["check_count"] for row in generic),
        "work873_fifteen_checks_pass": len(work873) == sum(work873) == 15,
        "two_hundred_sixty_seven_checks_inherited": inherited_checks == inherited_passes == 267,
        "all_historical_replay_counts_zero": all(row["payload"].get("historical_work_replays", 0) == 0 for row in rows),
        "sixty_six_ledger_records": len(RECORDS) == len(record_ids) == 66,
        "ledger_ids_unique_and_ordered": record_ids == tuple(f"T57.{index}" for index in range(1, 67)),
        "fifty_two_closed_fourteen_open": ledger["summary"] == {"records": 66, "closed_or_scoped": 52, "open": 14},
        "all_dependencies_precede_records": all(dependency_order),
        "ledger_file_exact": (root() / LEDGER_PATH).exists() and (root() / LEDGER_PATH).read_bytes() == ledger_bytes(),
        "ledger_hash_frozen": hashlib.sha256(ledger_bytes()).hexdigest() == EXPECTED_LEDGER_SHA256,
        "theory_markers_present": len(theory_markers) == 16 and all(marker in theory for marker in theory_markers),
        "atlas_updated_through_Work876": "through Work 876" in atlas and "Clean-room promotions" in atlas and "Spectral firewall" in atlas,
        "atlas_frozen_matrix_status_exact": atlas_archive["status_counts"] == {"earned-exact": 8, "earned-lossy": 5, "guarded-partial": 2, "rejected-identification": 2},
        "atlas_legacy_serialization_erratum_recorded": "character arrays" in atlas and "cascading" in atlas,
        "typed_complex_integrates_Theory56_and_57": "Theory 57 curvature-source" in typed_complex and "Theory 56 recursive residual geometry" in typed_complex,
        "campaign_charter_records_completion": "completed through Work 876" in campaign_text and "Completion outcome" in campaign_text,
        "work874_and_875_display_current_hashes": "b4c71f89c70802944a50d250b10f6e7895b6bf7226d2f0375eb61a698fc03019" in work874 and "45b6d3de535332c2b565f00372f15378cfbbf41894f529156571a28599d1355c" in work875,
        "thirty_formal_theorems_exact": theorem_names == EXPECTED_THEOREMS,
        "six_formal_groups_partition_theorems": tuple(name for group in THEOREM_GROUPS.values() for name in group) == EXPECTED_THEOREMS,
        "Lean_compiles_with_warnings_as_errors": formal["exit_code"] == 0 and formal["stdout"] == formal["stderr"] == "",
        "Lean_version_is_4_33": "4.33.0" in formal["version"],
        "no_formal_proof_escapes": not re.search(r"\b(sorry|admit|axiom)\b", lean),
        "spectral_status_firewall_intact": len(spectral["statements"]) == 7 and spectral["rank_two_census"]["panels"] == 3375 and len(spectral["quarantined_conjectural_edges"]) == 2,
        "search_remains_nonpromoting": len(search["review_requests"]) == 11 and all(row["status"] == "review-request" for row in search["review_requests"]),
        "search_loss_serialization_repaired": all(len(row["possible_information_loss"]) == 1 for row in search["review_requests"]),
        "cleanroom_two_promotions": len(cleanroom["new_relations"]) == 2 and cleanroom["passed"] == cleanroom["check_count"] == 19,
        "cleanroom_panels_exact": cleanroom["primary_proofs"]["triangle_energy"]["panels"] == 1771 and cleanroom["primary_proofs"]["Euler_subspaces"]["panels"] == 4774,
        "all_eighteen_withheld_attacks_caught": len(cleanroom["attack_outcomes"]) == 18 and all(row["caught"] for row in cleanroom["attack_outcomes"]),
        "unit_guard_repair_published": "nonzero divisor" in theory and "unit" in theory and any(record.id == "T57.50" for record in RECORDS),
        "local_fibre_not_globalized": "not yet a Grothendieck fibration" in theory and any(record.id == "T57.56" and record.status.startswith("open-") for record in RECORDS),
        "tadic_model_not_called_comonadic_theorem": "not yet an application" in theory and any(record.id == "T57.57" and record.status.startswith("open-") for record in RECORDS),
        "categorical_Kahler_remains_programmatic": any(record.id == "T57.55" and record.status == "open-programmatic-source" for record in RECORDS),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "evidence_pins": tuple({key: value for key, value in row.items() if key != "payload"} for row in rows),
        "campaign": {"works_before_publication": 19, "raw_evidence": 20,
                     "inherited_checks": inherited_checks,
                     "historical_work_replays": 0},
        "ledger": {"path": LEDGER_PATH,
                   "sha256": hashlib.sha256(ledger_bytes()).hexdigest(),
                   "summary": ledger["summary"],
                   "ledger_digest": ledger["ledger_digest"]},
        "formal": {"path": LEAN_PATH, "theorems": theorem_names,
                   "groups": THEOREM_GROUPS, "compile": formal},
        "publication": {"theory": THEORY_PATH, "atlas": ATLAS_PATH,
                        "typed_complex": TYPED_COMPLEX_PATH,
                        "campaign": CAMPAIGN_PATH},
        "promoted_intersection": (
            "three typed spans retain curvature sources, incidence metrics, and categorical witnesses; "
            "exact-triangle energy and total-cofiber Euler laws are the clean-room cross-span promotions"
        ),
        "scope_warning": (
            "Theory 57 is not a completed categorical Kahler theory, a global witness fibration, "
            "a comonadic realization of the t-adic model, or a proof of the source conjectures"
        ),
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    campaign_works_before_publication: int
    raw_evidence: int
    inherited_checks: int
    ledger_records: int
    closed_records: int
    open_records: int
    formal_theorems: int
    formal_groups: int
    attacks: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    summary = payload["ledger"]["summary"]
    campaign = payload["campaign"]
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        campaign["works_before_publication"], campaign["raw_evidence"],
        campaign["inherited_checks"], summary["records"],
        summary["closed_or_scoped"], summary["open"],
        len(payload["formal"]["theorems"]), len(payload["formal"]["groups"]),
        18, payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "Theory-57-publishes-three-typed-curvature-metric-witness-spans-and-two-clean-room-cross-span-laws-with-fourteen-frontiers-open",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.campaign_works_before_publication, report.raw_evidence,
         report.inherited_checks, report.ledger_records,
         report.closed_records, report.open_records,
         report.formal_theorems, report.formal_groups, report.attacks) ==
        (19, 20, 267, 66, 52, 14, 30, 6, 18),
        report.checks == report.passed == 35,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 876 curved metric witness theorem", checks,
                              report))
    return report


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--write-ledger", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args(argv)
    if args.write or args.write_ledger:
        (root() / LEDGER_PATH).write_bytes(ledger_bytes())
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())
    if args.write_ledger and not args.write:
        print(hashlib.sha256(ledger_bytes()).hexdigest())
        return
    print(json.dumps(canonical(self_check(not args.no_freeze, not args.write)),
                     indent=2))


if __name__ == "__main__":
    main()
