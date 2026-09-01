"""Work 686: scoped promotion of the effective--residual metric calculus."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work686-effective-residual-metric-theorem/v1"
ARCHIVE_PATH = "evidence/effective-residual-metric-theorem-v1.json"
EXPECTED_ARCHIVE_SHA256 = "33f849561255ded5798669bd1b6846c400a9e90c33c85a0c13bd17e9e4a195ef"
EXPECTED_REPORT_DIGEST = "43ff3d4c6c2a86647cc9fa46816f66834a6aced3bebb651f99b62ff7b7cc84ea"
SOURCE_PINS = (
    ("evidence/effective-residual-metric-charter-v1.json", "a77faa49a18faec84933dae14fd11ba8d8c40506fc2e9d7452dbac74feacf5d7"),
    ("evidence/finite-metric-correspondence-fold-v1.json", "fa048431915b7fc018d3aeaf04701b065f220457fa072efd632fcfd976117a77"),
    ("evidence/metric-provenance-transfer-v1.json", "d87436a4cb1781403552d5c184526fa098d197849373e9dd07edfa4d655f60e6"),
    ("evidence/quadratic-residual-fold-v1.json", "435d128167cbd0e2773f7d5a9a28820431224984868891fc6cdf4b877111ae6c"),
    ("evidence/nested-schur-metric-fold-v1.json", "e4f01a23273fc6b59010b8c080686609ad11d8f9cb1352aeb708b97ecbe6b681"),
    ("evidence/singular-harmonic-metric-fold-v1.json", "32ac8aaeb92f8580a9d3cf0e510e9576bcd9a030f308612d3fa779f83ed6c0de"),
    ("evidence/polyhedral-metric-response-v1.json", "b3f5c46616f9f3d6eefbe332c5e5604d3cb4a38b74da01f99dc37d5b1b143965"),
    ("evidence/local-metric-geometry-v1.json", "1700b7c399dec7e0d277a7f2e5e0e4b2cdf76d373e78392c4daf7b0c21a96aa2"),
    ("evidence/factorization-metric-fibres-v1.json", "4dbb7568afd6e1df3399e67cfd29813bb1899f1e686f2435cd940876537dc5c4"),
    ("evidence/metric-holonomy-residual-v1.json", "25a7f8b78c28b364be8ea7300a5cd98b349e201749289e21414549d63e32041e"),
    ("evidence/orbital-derived-metrics-v1.json", "80c683b0b7f20d6f3f13820581e52ab9a444f090e2595c0742a5f6200baadc61"),
    ("evidence/metric-lineage-adapters-v1.json", "b45c4ad11c3a0d2b21cb8479dd31c7ec2420c83fe759fdc0fcc64738a9ef68ae"),
    ("evidence/effective-residual-metric-census-v1.json", "cd3fceb545f63f8e3df0ea679c4ba5e56cf42dde6cd59301de8e3a8b6d4e261e"),
    ("evidence/orbital-schur-intersection-v1.json", "2c14370dbaa4be943f7c6c0490733f23e1117e35388c03c80f6ea78db1c48279"),
    ("evidence/effective-residual-metric-attacks-v1.json", "39aebf7efdb584b19d1e4cdf8e4a03c30b7bfec82d9ccbbec111ecacc7304d4d"),
    ("evidence/effective-residual-metric-cleanroom-v1.json", "8b96711e0b6c22cc49e28a01939705beefe17f0a046140ba114719eff7c42db1"),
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
    ("ERM-1", "A labelled fibre-pair distance kernel reconstructs every finite source metric exactly.", "reindex every source pair by its two quotient fibres", "finite metric space and a declared surjection", (), (SOURCE_PINS[1][0],), "promoted"),
    ("ERM-2", "Minimum fibre separation followed by path closure is a nonexpanding quotient metric, but is not conservative.", "finite min-plus closure plus explicit collision and phantom controls", "finite nonempty fibres", ("ERM-1",), (SOURCE_PINS[1][0],), "promoted"),
    ("ERM-3", "Labelled path terms with vertical switches form a compositional provenance semiring with loose and charged valuations.", "union/concatenation laws and min-plus valuation", "finite simple quotient paths; no zero-cycle completion", ("ERM-1", "ERM-2"), (SOURCE_PINS[2][0],), "promoted"),
    ("ERM-4", "Direct and nested finite folds agree at both the regrouped labelled-kernel and scalar path-metric levels.", "regrouping along composite partitions", "composable finite surjections", ("ERM-3",), (SOURCE_PINS[2][0],), "promoted"),
    ("ERM-5", "A positive block form is reconstructed by its effective Schur form, vertical form, and splitting coupling.", "completed-square block factorization", "positive form and declared retained/vertical splitting", (), (SOURCE_PINS[3][0],), "promoted"),
    ("ERM-6", "The Schur form is minimized energy; determinant and retained inverse block factor through it.", "positive completed square and block determinant/inverse identities", "same positive split form", ("ERM-5",), (SOURCE_PINS[3][0],), "promoted"),
    ("ERM-7", "Staged and direct positive Schur folds agree, including the composed coupling and determinant tower.", "block Gaussian factorization in three strata", "positive form with nested fold-preserving splitting", ("ERM-5", "ERM-6"), (SOURCE_PINS[4][0],), "promoted"),
    ("ERM-8", "Section gauge fixes effective and vertical forms while translating coupling affinely; block base change acts covariantly.", "explicit graph-section and block-congruence formulas", "section changes and fold-preserving block changes only", ("ERM-5",), (SOURCE_PINS[4][0],), "promoted"),
    ("ERM-9", "For a positive-semidefinite block form, positivity forces the range gate and the intrinsic coupling is a class modulo the vertical harmonic kernel.", "kernel/range orthogonality and generalized completed square", "positive-semidefinite form with declared splitting", ("ERM-5",), (SOURCE_PINS[5][0],), "promoted"),
    ("ERM-10", "Nested singular elimination composes at the effective level and in coupling classes, with additive harmonic nullity.", "range-compatible generalized Schur factorization", "nested range-compatible semidefinite folds", ("ERM-7", "ERM-9"), (SOURCE_PINS[5][0],), "promoted"),
    ("ERM-11", "Cellular Schur/Kron elimination preserves minimized boundary energy and graph effective resistance.", "Dirichlet principle and Schur complement", "positive-semidefinite cellular operator with retained boundary", ("ERM-6", "ERM-9"), (SOURCE_PINS[6][0],), "promoted"),
    ("ERM-12", "Morse/subdivision chain reduction requires transferred metrics to preserve Hodge response; fresh unit metrics generally fail.", "chain pullback of Gram forms and explicit path/subdivision controls", "supplied chain equivalence and degree metrics", ("ERM-8", "ERM-11"), (SOURCE_PINS[6][0],), "promoted"),
    ("ERM-13", "A nondegenerate simplex distance kernel reconstructs its Gram form, angles, face metrics, and volume, and Schur splitting factors squared volume.", "polarization, Cayley--Menger, and determinant factorization", "local Euclidean simplex", ("ERM-6",), (SOURCE_PINS[7][0],), "promoted"),
    ("ERM-14", "Metric attachment mismatch is a congruence-covariant symmetric form; cone curvature additionally requires incidence.", "pullback defect form and angle-defect sum", "typed interfaces and two-dimensional Euclidean cone fans", ("ERM-13",), (SOURCE_PINS[7][0],), "promoted"),
    ("ERM-15", "At fixed Gram and unmarked integral lattice orbit, marked factor orbits form Aut(G)/H_D.", "unique integral frame change and orbit--stabilizer", "full-rank 2-by-3 integral factors modulo ambient signed permutations", (), (SOURCE_PINS[8][0],), "promoted"),
    ("ERM-16", "The Gram-plus-lattice observer is conservative exactly when H_D=Aut(G); bounded coordinate absence does not decide this.", "homogeneous fibre criterion and explicit out-of-window partner", "same factorization category as ERM-15", ("ERM-15",), (SOURCE_PINS[8][0],), "promoted"),
    ("ERM-17", "Metric-compatible reversible edge transport gives gauge-conjugacy face holonomy independent of scalar path excess.", "closed transport product and gauge conjugation", "oriented metric fibres with isometric edge lifts", (), (SOURCE_PINS[9][0],), "promoted"),
    ("ERM-18", "Oriented face holonomies multiply under gluing, while flat outer holonomy need not imply facewise flatness.", "shared-edge cancellation in ordered nonabelian products", "declared two-cell incidence", ("ERM-17",), (SOURCE_PINS[9][0],), "promoted"),
    ("ERM-19", "For a finite isometric H-action, an invariant metric is uniquely its diagonal-orbital kernel plus the action.", "factorization through H-orbits of X times X", "finite H-set with verified isometric action", ("T46.1",), (SOURCE_PINS[10][0],), "promoted"),
    ("ERM-20", "Invariant degree metrics and equivariant incidence make adjoints, Hodge, Dirac, and harmonic objects orbital degreewise.", "metric adjoint identities in cross-degree orbital modules", "finite equivariant metric chain complex", ("ERM-19", "T46.27"), (SOURCE_PINS[10][0],), "promoted"),
    ("ERM-21", "Poly, fold, factorization, object-per-dimension, ETP, EML, and path layers admit scoped metric-shadow/residual adapters.", "explicit finite reconstructions and shadow collisions", "the seven declared source layers", ("ERM-1", "ERM-5", "ERM-9", "ERM-15", "ERM-17", "ERM-20"), (SOURCE_PINS[11][0],), "promoted"),
    ("ERM-22", "Reflection is candidate visibility followed by an external checker, not a semantic or proof adapter.", "accepted/rejected candidate controls", "the declared reflective table grammar", ("ERM-21",), (SOURCE_PINS[11][0],), "promoted-boundary"),
    ("ERM-23", "For an H-stable splitting of an invariant positive form, Schur elimination is computable entirely in the orbital relation algebra.", "invariant block inversion and orbital convolution", "finite permutation modules, invariant positive form, H-stable splitting", ("ERM-6", "ERM-19", "T46.1"), (SOURCE_PINS[13][0],), "promoted"),
    ("ERM-24", "The orbital Schur theorem extends to the range-compatible semidefinite sector while retaining the harmonic coupling class.", "invariant generalized inverse and quotient by harmonic maps", "finite permutation modules, H-stable split, range-compatible PSD form", ("ERM-9", "ERM-10", "ERM-23"), (SOURCE_PINS[13][0],), "promoted"),
))


FORBIDDEN = tuple(ForbiddenExtension(*row) for row in (
    ("scalar quotient is conservative", "effective scalar metrics have explicit source collisions", "a restricted family with a proved reflection theorem"),
    ("raw fibre minima are always a metric", "phantom controls violate triangle inequality", "an incidence-compatible section or charged path theorem"),
    ("charged paths form a completed geodesic theory", "zero-cycle completion was not constructed", "a chosen complete idempotent semiring and convergence proof"),
    ("scalar fold composition restores provenance", "composition preserves a lossy valuation, not its witnesses", "a faithful categorified valuation"),
    ("effective Schur form alone is conservative", "vertical and coupling collision fibres occur", "a proved orthogonal rigid sector"),
    ("the positive residual package is strict compression", "it is an exact recoordinatization with no size theorem", "a representation-size theorem in a declared model"),
    ("arbitrary coordinate mixing preserves a fold", "hostile retained/vertical mixing fails", "a replacement quotient object invariant under the larger group"),
    ("coupling is an absolute invariant", "section gauge translates it affinely", "a canonical section or gauge quotient"),
    ("unchecked pseudoinverse Schur", "range failure makes energy unbounded", "a proved range gate or changed optimization problem"),
    ("canonical singular coupling representative", "staged and direct pseudoinverse representatives can differ", "a functorial gauge choice proved compatible with composition"),
    ("boundary response reconstructs the interior", "many presentations share one response", "an inverse problem with additional source hypotheses"),
    ("unit metric is presentation invariant", "Morse and subdivision controls distort it", "a functorial transported metric"),
    ("local metric alone is curvature", "identical triangles give positive, flat, and negative cone defects", "declared incidence and a dimensional curvature normalization"),
    ("attachment defect is one scalar", "equal scalar norms have different inertia", "a restricted rank-one definite sector"),
    ("Gram classifies integral factors", "fixed-Gram frame fibres split", "H_D=Aut(G) or another proved rigid sector"),
    ("bounded absence is arithmetic impossibility", "a partner may lie outside the coordinate window", "an unbounded arithmetic classification proof"),
    ("edge compatibility is flatness", "compatible lifts can have nontrivial face holonomy", "a vanishing closed-cell transport condition"),
    ("outer flatness is facewise flatness", "nontrivial face defects can cancel", "retention of all face incidence and holonomies"),
    ("orbital coordinates are action-free", "a nonisometric guessed action fails reconstruction", "a supplied intrinsic isometric action"),
    ("degree metrics determine incidence", "face attachment changes harmonic objects and coefficients change Hodge strength", "retained signed cross-degree boundaries"),
    ("all lineage residuals have one type", "provenance, harmonic, arithmetic, branch, torsion, and certificates differ", "explicit functors and equivalences between declared residual categories"),
    ("reflection certifies candidates", "half of the typed table candidates fail the external metric checker", "an external proof certificate"),
    ("orbital Schur works for a noninvariant split", "block orbitals require H-stable retained and vertical modules", "an induced subgroupoid or symmetry-breaking calculus"),
    ("orbital Schur has an unrestricted singular extension", "the harmonic range gate is necessary", "a different relation-valued response retaining unbounded directions"),
))


def evidence_payload():
    sources = {}
    for path, expected in SOURCE_PINS:
        raw = (root() / path).read_bytes()
        if hashlib.sha256(raw).hexdigest() != expected:
            raise AssertionError(f"Work 686 theorem source changed: {path}")
        sources[path] = json.loads(raw)
    attacks = sources[SOURCE_PINS[14][0]]
    cleanroom = sources[SOURCE_PINS[15][0]]
    census = sources[SOURCE_PINS[12][0]]
    intersection = sources[SOURCE_PINS[13][0]]
    checks = {
        "all_sources_failure_free": all(source["failures"] == 0 for source in sources.values()),
        "twenty_four_parts": len(PARTS) == 24,
        "all_parts_promoted_or_boundary": all(row.status in ("promoted", "promoted-boundary") for row in PARTS),
        "all_parts_scoped": all(row.scope for row in PARTS),
        "all_parts_have_mechanisms": all(row.proof_mechanism for row in PARTS),
        "all_artifacts_exist": all((root() / artifact).exists() for row in PARTS for artifact in row.artifacts),
        "twenty_four_forbidden_extensions": len(FORBIDDEN) == 24,
        "all_forbidden_have_reopenings": all(row.reopening_trigger for row in FORBIDDEN),
        "attack_claim_count_matches": attacks["checks"]["twenty_four_claims"],
        "all_144_attacks_rejected": attacks["checks"]["all_attacks_rejected"],
        "cleanroom_43_checks": cleanroom["check_count"] == cleanroom["passed"] == 43,
        "cleanroom_independent": cleanroom["campaign_modules_imported"] == cleanroom["predecessor_builders_called"] == cleanroom["historical_work_replays"] == 0,
        "census_precedes_query": census["summary"]["property_queries"] == 0 and intersection["checks"]["query_after_seal"],
        "orbital_Schur_positive": intersection["checks"]["Schur_internal_to_orbitals"],
        "orbital_Schur_singular": intersection["checks"]["singular_range_exact"] and intersection["checks"]["harmonic_coupling_class_exact"],
        "no_universal_winner": intersection["checks"]["no_universal_winner"],
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": SOURCE_PINS,
        "theorem_parts": PARTS,
        "forbidden_extensions": FORBIDDEN,
        "campaign_summary": {
            "works": 15,
            "charter_levels": 12,
            "candidate_free_families": census["summary"]["typed_families"],
            "literal_records": census["summary"]["literal_records"],
            "promoted_parts": len(PARTS),
            "explicit_boundaries": len(FORBIDDEN),
            "adversarial_attacks": len(attacks["attacks"]),
            "cleanroom_checks": cleanroom["check_count"],
            "cleanroom_panels": cleanroom["orbital_schur"]["positive_panels"]
            + cleanroom["orbital_schur"]["singular_panels"],
            "historical_work_replays": 0,
        },
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    theorem_parts: int
    forbidden_extensions: int
    attacks: int
    cleanroom_checks: int
    checks: int
    passed: int
    failures: int
    orbital_Schur_promoted: bool
    unrestricted_metric_ontology_promoted: bool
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
    summary = payload["campaign_summary"]
    ids = {row.identifier for row in PARTS}
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(PARTS), len(FORBIDDEN), summary["adversarial_attacks"],
        summary["cleanroom_checks"], payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed),
        {"ERM-23", "ERM-24"} <= ids, False, 0,
        "the-effective-residual-metric-calculus-is-promoted-in-twenty-four-scoped-parts-with-orbital-Schur-as-its-compressed-equivariant-intersection-and-with-no-universal-metric-or-residual-ontology",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.theorem_parts == report.forbidden_extensions == 24,
        report.attacks == 144,
        report.cleanroom_checks == 43,
        report.checks == report.passed == 16,
        report.orbital_Schur_promoted,
        not report.unrestricted_metric_ontology_promoted,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 686 effective-residual metric theorem")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
