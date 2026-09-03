"""Work 909: Theory 59 ledger, formal spine, and publication checker."""
from __future__ import annotations

import argparse
from dataclasses import dataclass, replace
import json
import os
from pathlib import Path
import re
import subprocess

from proof_kahler_common import (
    canonical, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path, write_payload,
)


IDENTIFIER = "Coh_poly/work909-persistent-proof-kahler-theorem/v1"
ARCHIVE_PATH = "evidence/persistent-proof-kahler-theorem-v1.json"
LEDGER_PATH = "theorem-ledger-59.json"
THEORY_PATH = "theory-59.md"
ATLAS_PATH = "proof-geometry-kahler-atlas.md"
TYPED_COMPLEX_PATH = "typed-complex.md"
CAMPAIGN_PATH = "proof-geometry-kahler-campaign.md"
LEAN_PATH = "env-lean/EnvLean/ProofGeometryKahler.lean"
EXPECTED_ARCHIVE_SHA256 = "dd3a95ccac954deb60a4de7464a4383a973a75e63d68a675c21576cc5dd400b2"
EXPECTED_LEDGER_SHA256 = "7701a1b0bd3154c81dcc20aa75d19f9b61d52efedc41ad99487435ea42f6e54b"
EXPECTED_REPORT_DIGEST = "094a0371230615ff152f21e6d7ac7c1c840380c99b317483bb0dd6cb28f4bc7d"

EVIDENCE_PINS = (
    ("evidence/balanced-finite-map-cancellation-v1.json", "2b9c0765c98da54011e35f0c4cd9c63d8ffdff65102849019d17032d4c917e23"),
    ("evidence/factorization-defect-complex-v1.json", "d1625c99923b1740ce4c75192ab6bf71442bf0509375a0e948c38403836bd831"),
    ("evidence/persistent-proof-forest-v1.json", "2fe2202c73fc415625fc2c01a8ac7c6e0b4a633585baec31a8265b5adbc6f99d"),
    ("evidence/proof-compression-grammar-v1.json", "1c52c776a2e6115f73a700c3a727e6638a21bf2220df0a94f2f67a9b3a88c192"),
    ("evidence/kahler-conjecture-interfaces-v1.json", "15a2fd34e5c22d5777bf41242369a61c7f52c99f8532d92b3d3bf2a3431c905f"),
    ("evidence/kahler-presentation-metric-descent-v1.json", "7464c2b4a41c1d3533644fb2e303576afd4719fe8bb0289ee7d5d043e1f57d41"),
    ("evidence/rank-one-harmonic-path-bijection-v1.json", "20bdd84815048de36b894273fa4c179d17c16e3cee6d066722c2f20b92f4d46f"),
    ("evidence/pure-differential-mass-flow-v1.json", "25f436d8b88b8bc02672c537cf2daba69a039e0767b8d87885f633ade7a1d2f2"),
    ("evidence/phase-slicing-obligation-probe-v1.json", "90bd9af8abbce32787c7d783563cdf5da5915df25ecf870853b08a273f17a231"),
    ("evidence/proof-kahler-reflection-corpus-v1.json", "ad0f254b542c9b61638b8790d59ed38d6828ae246d3d29dcb0b8591f4435faf1"),
    ("evidence/proof-kahler-reflection-attacks-v1.json", "37f560ffaf11810a1423c0ee0c368c6c11173faf1b296afd0b3ad467921fa2fa"),
    ("evidence/proof-kahler-blind-search-v1.json", "91efa3cd87cfe1064ebd80aca5daedc6eff43494170672972e9e71f352ac40d4"),
    ("evidence/proof-kahler-independent-reconstruction-v1.json", "082c5ae4c0069534cfb56bc81b5abaa2c336edc3702256df6e30127905afe903"),
)

WORK_EVIDENCE = {
    897: EVIDENCE_PINS[0][0], 898: EVIDENCE_PINS[1][0],
    899: EVIDENCE_PINS[2][0], 900: EVIDENCE_PINS[3][0],
    901: EVIDENCE_PINS[4][0], 902: EVIDENCE_PINS[5][0],
    903: EVIDENCE_PINS[6][0], 904: EVIDENCE_PINS[7][0],
    905: EVIDENCE_PINS[8][0], 906: EVIDENCE_PINS[9][0],
    907: EVIDENCE_PINS[11][0], 908: EVIDENCE_PINS[12][0],
}

EXPECTED_THEOREMS = (
    "fibre_ambiguity_balance", "fibre_homology_profile",
    "witness_euler_balance_list", "zero_euler_hides_two_degrees",
    "unique_fibre_acyclic", "balanced_correction_A",
    "balanced_correction_V", "balanced_signed_index",
    "correction_hidden_by_index", "path_defect_unique",
    "duplicate_reference_H1", "missing_reference_H0",
    "exact_view_composition", "endpoint_separation", "endpoint_center",
    "endpoint_roundtrip", "reverse_endpoint_roundtrip", "branch_rate",
    "opposite_branch_rate", "mass_derivative_nonpositive",
    "mass_derivative_strict", "zero_receipt_stationary",
    "two_by_two_det_real", "two_by_two_det_imag",
    "gram_trace_balanced_collision", "gram_residual_nonzero_collision",
    "phase_collision_real_positive", "phase_observer_not_reflective",
    "gram_zero_of_orthogonal", "macro_roundtrip",
    "proof_view_retains_source", "obligation_complement",
    "proof_statuses_distinct", "analytic_shell_species_distinct",
    "source_frontiers_distinct",
)

THEOREM_GROUPS = {
    "finite-witness-defect": EXPECTED_THEOREMS[0:5],
    "balanced-composition": EXPECTED_THEOREMS[5:13],
    "endpoint-fold": EXPECTED_THEOREMS[13:17],
    "flow-sign": EXPECTED_THEOREMS[17:22],
    "Gram-phase": EXPECTED_THEOREMS[22:29],
    "proof-views": EXPECTED_THEOREMS[29:32],
    "typed-boundaries": EXPECTED_THEOREMS[32:35],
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


def tr(number, kind, status, statement, scope, dependencies=(), work=None, extra=()):
    artifacts = () if work is None else (f"work-{work}.md", WORK_EVIDENCE[work])
    return TheoremRecord(f"T59.{number}", kind, status, statement, scope,
                         tuple(dependencies), artifacts + tuple(extra))


RECORDS = (
    tr(1, "campaign-charter", "promoted-definition", "Proof compression is a non-destructive observer over a persistent route carrier, and Kähler probes close only typed source obligations.", "Works 897-909", ("T58.60",), 897),
    tr(2, "composition-exact-sequence", "proved-general-linear", "Composable finite linear maps have the seven-term kernel-cokernel exact sequence.", "finite-dimensional vector spaces", ("T58.21",), 897),
    tr(3, "balanced-correction", "proved-general-formal", "Kernel and cokernel dimensions of a composite subtract the same connecting-map rank C.", "finite-dimensional vector spaces", ("T59.2",), 897),
    tr(4, "signed-index-composition", "proved-general-formal", "The common correction disappears from the signed defect.", "finite-dimensional vector spaces", ("T59.3",), 897),
    tr(5, "balanced-cancellation-census", "verified-exhaustive-finite", "All 133300 finite map pairs and 399900 field panels satisfy the balanced formula.", "nonempty set sizes at most four over F2,F3,F5", ("T59.3",), 897),
    tr(6, "positive-cancellation", "proved-counterexample-finite", "Kernel and cokernel defects are not separately additive under composition.", "finite maps", ("T59.3",), 897),
    tr(7, "factorization-defect-complex", "proved-general-fibre-decomposition", "The path-to-direct-lift map has H1 equal to alternative factorizations and H0 equal to missing factorizations.", "finite witnessed factorization paths", ("T58.6", "T58.21"), 898),
    tr(8, "factorization-acyclicity", "proved-general", "The factorization complex is acyclic exactly when every direct lift factors uniquely.", "finite witness maps", ("T59.7",), 898),
    tr(9, "Euler-false-zero", "proved-counterexample-finite", "Positive ambiguity and noncoverage can coexist with zero Euler defect.", "finite witness maps", ("T59.7",), 898),
    tr(10, "torsor-augmentation", "proved-general-linear-profile", "A finite torsor fibre linearizes to its augmentation module.", "finite group torsors over fields", ("T58.23", "T59.7"), 898),
    tr(11, "torsor-average-guard", "proved-finite-field", "Invariant averaging exists exactly when group order is invertible in the coefficient field.", "orders at most eight over four prime fields", ("T59.10",), 898),
    tr(12, "persistent-proof-forest", "proved-exact-finite-construction", "A complete finite proof language admits exact minimal acyclic shared-forest packing.", "finite token languages", ("T59.1",), 899),
    tr(13, "stable-proof-address", "proved-exact-finite", "Forest digest, ordinal, and exact token word give deterministic reconstructible proof addresses.", "4120 fresh proof paths", ("T59.12",), 899),
    tr(14, "exponential-packing", "proved-exact-finite", "A depth-twelve binary language packs 4096 routes into thirteen states without route loss.", "binary finite proof family", ("T59.12",), 899),
    tr(15, "typed-proof-fibres", "verified-separation", "Certified, candidate, and obstructed paths remain in distinct guard/status fibres.", "persistent forest keys", ("T59.12",), 899),
    tr(16, "higher-cell-path-retention", "proved-design-invariant", "A comparison cell relates parallel paths without deleting their addresses.", "finite proof geometry", ("T58.50", "T59.13"), 899),
    tr(17, "transparent-proof-macro", "proved-exact-finite", "A macro is registered only after exact expansion, boundary, and guard checking.", "source-isolated abbreviation checker", ("T59.12",), 900),
    tr(18, "nondestructive-extraction", "proved-design-invariant", "Shortest, Pareto, and diverse proofs are views of one append-only ledger.", "96 fresh proof paths", ("T59.13", "T59.17"), 900),
    tr(19, "compression-defect", "proved-general-specialization", "H1 of views-to-source detects duplicate references and H0 detects omitted source proofs.", "finite compression maps", ("T59.7",), 900),
    tr(20, "lossless-compression-composition", "proved-general-formal", "Exact forest addressing and transparent compression compose as bijective finite witness maps.", "finite proof families", ("T59.12", "T59.17", "T59.19"), 908),
    tr(21, "Kahler-interface-ledger", "verified-source-boundary", "Three conjectures and two questions are decomposed into 29 typed obligations.", "arXiv:2609.00978v1 interfaces", ("T59.1",), 901),
    tr(22, "presentation-obligations", "verified-source-boundary", "Presentation independence requires moment, star, seminorm, and completion descent.", "Conjecture 5.8", ("T59.21",), 901),
    tr(23, "harmonic-obligations", "verified-source-boundary", "Harmonic-path correspondence splits into construction, reconstruction, filtration, area, and completeness obligations.", "Conjecture 7.10", ("T59.21",), 901),
    tr(24, "slicing-obligations", "verified-source-boundary", "Narrow phase is only one of seven slicing obligations.", "Conjecture 3.4", ("T59.21",), 901),
    tr(25, "mass-source-obligation", "verified-source-boundary", "Question 5.18 must use the source mass and source flow rather than a surrogate.", "Question 5.18", ("T59.21",), 901),
    tr(26, "completeness-hold", "verified-open-boundary", "Finite DVR evidence does not remove spherical completeness.", "Question 6.24", ("T59.21",), 901),
    tr(27, "moment-metric-covariance", "proved-general-finite-matrix-algebra", "For B=UA, metric U^-T U^-1 restores the source quadratic moment packet.", "invertible real parallel-arrow frames", ("T57.8", "T59.22"), 902),
    tr(28, "unitary-frame-invariance", "proved-general-specialization", "The canonical arrow metric is invariant under unitary frame changes.", "parallel-arrow finite matrix sector", ("T59.27",), 902),
    tr(29, "Gram-presentation-receipt", "proved-exact-scoped", "General canonical frame change carries residual U*U-I.", "parallel-arrow finite matrix sector", ("T59.27",), 902),
    tr(30, "relation-list-invariance", "proved-exact-finite", "Invertible changes of relation generators preserve their span.", "96 rational relation panels", ("T59.22",), 902),
    tr(31, "zero-arrow-Tietze-sector", "proved-exact-finite", "A relation-forced zero arrow contributes zero to the moment packet.", "admissible elementary presentation move", ("T59.27",), 902),
    tr(32, "rank-skip-metric-receipt", "proved-exact-finite", "Duplicating an arrow has Gram 2 and half weighting restores its source moment.", "rectangular duplication incidence", ("T59.27",), 902),
    tr(33, "presentation-global-firewall", "verified-status-boundary", "The elementary metric-descent sector does not prove Conjecture 5.8.", "arbitrary quiver presentations and completions", ("T59.22", "T59.32"), 902),
    tr(34, "harmonic-area-coordinate", "proved-source-model-calculus", "The explicit rank-one harmonic position maps bijectively to s=pi asinh(x).", "one-vertex harmonic-line family", ("T59.23",), 903),
    tr(35, "endpoint-linear-fold", "proved-general-algebra-formal", "Center and separation are linearly equivalent to two oriented endpoints.", "rational and real endpoint pairs", ("T59.34",), 903),
    tr(36, "rank-one-endpoint-bijection", "proved-scoped", "The explicit harmonic-line endpoint map has zero H1 and H0.", "one-vertex rank-one source family", ("T59.7", "T59.34", "T59.35"), 903),
    tr(37, "endpoint-loss-controls", "proved-counterexample-finite", "Forgetting center creates ambiguity and enlarging the target creates noncoverage.", "finite endpoint grids", ("T59.36",), 903),
    tr(38, "harmonic-global-firewall", "verified-status-boundary", "The explicit endpoint bijection does not prove general Conjecture 7.10.", "general harmonic paths and filtrations", ("T59.23", "T59.36"), 903),
    tr(39, "pure-differential-Omega", "proved-source-specialization", "The source curvature packet is z exp(-beta) and -z exp(-beta) on the two degrees.", "diagonal two-term pure differentials", ("T59.25",), 904),
    tr(40, "pure-differential-flow", "proved-exact-ODE", "Continuous degree branches give beta(t)=beta0 exp(pi t).", "diagonal two-term pure differentials", ("T59.39",), 904),
    tr(41, "source-mass-monotonicity-sector", "proved-scoped-formal-sign", "The source mass is nonincreasing and strictly decreases on nonzero diagonal differential coordinates.", "1440 diagonal flow panels plus calculus", ("T59.40",), 904),
    tr(42, "mass-branch-control", "proved-counterexample", "The opposite logarithm branch reverses mass derivative sign.", "rank-one source flow", ("T59.41",), 904),
    tr(43, "mass-fold-receipt", "proved-exact-scoped", "Negative log normalized coordinate mass recovers beta.", "diagonal pure differential sector", ("T59.41",), 904),
    tr(44, "mass-global-firewall", "verified-status-boundary", "The diagonal result does not settle general noncommutative Question 5.18.", "general metric flow", ("T59.25", "T59.41"), 904),
    tr(45, "Hessian-minor-polynomial", "proved-general-finite-dimensional-algebra", "det(I+i epsilon H) has elementary-symmetric Hessian-minor coefficients.", "symmetric finite Hessians", ("T57.9",), 905),
    tr(46, "exact-graph-phase-bound", "proved-general-calculus", "Bounded Hessian trace norm bounds exact-graph phase amplitude by 2 epsilon M.", "compact exact graph families", ("T59.45",), 905),
    tr(47, "narrow-phase-sector", "proved-scoped", "Scaling bounded-Hessian exact graphs yields arbitrarily narrow local phase.", "declared exact-graph family", ("T59.46",), 905),
    tr(48, "slicing-sixfold-defect", "verified-obligation-cokernel", "Six categorical slicing obligations remain after local phase concentration.", "Conjecture 3.4 interface", ("T59.24", "T59.47"), 905),
    tr(49, "slicing-global-firewall", "verified-status-boundary", "Narrow exact-graph phase and a semisimple control do not prove Conjecture 3.4.", "source microlocal category", ("T59.48",), 905),
    tr(50, "anonymous-reflection-corpus", "validated-method", "Eighty-four anonymous rows and 24 withheld attacks expose nine typed families.", "fresh campaign evidence", ("T59.21",), 906),
    tr(51, "blinded-proof-search", "validated-method", "Blind search retains 27 heuristic paths, emits 20 requests, and promotes zero theorems.", "anonymous corpus only", ("T59.50",), 907),
    tr(52, "finite-witness-defect-theorem", "proved-general-cleanroom-formal", "Every finite witness map has ambiguity H1 and noncoverage H0 under free linearization.", "finite sets over a field", ("T59.7", "T59.19", "T59.51"), 908),
    tr(53, "obligation-witness-cokernel", "promoted-finite-grammar", "Verified finite witness-to-obligation maps use the same H1/H0 audit.", "finite typed theorem interfaces", ("T59.21", "T59.52"), 908),
    tr(54, "Gram-to-phase-adapter", "proved-exact-cleanroom-formal", "U maps through H=U*U-I to a quadratic exact graph and its determinant phase.", "invertible real 2-frames", ("T59.29", "T59.45", "T59.51"), 908),
    tr(55, "Gram-phase-strict-loss", "proved-counterexample-formal", "A nonzero trace-balanced Gram residual can have zero exact-graph phase.", "U=diag(7/5,1/5)", ("T59.54",), 908),
    tr(56, "analytic-shell-algebraic-core", "promoted-three-realizations", "Harmonic endpoints, differential mass, and exact-graph phase isolate analytic shells around exact cores.", "three guarded campaign sectors", ("T59.34", "T59.43", "T59.45"), 908),
    tr(57, "adversarial-review", "verified-cleanroom", "Independent reconstruction catches all 24 withheld attacks and holds two analogy-only requests.", "Works 897-908", ("T59.51",), 908),
    tr(58, "persistent-proof-Kahler-synthesis", "promoted-scoped-synthesis-formal", "Persistent witness geometry supports guarded Kähler sectors without collapsing source statuses or proof paths.", "Theory 59 finite and diagonal laboratories", ("T59.20", "T59.33", "T59.38", "T59.44", "T59.49", "T59.54", "T59.57"), extra=(THEORY_PATH, ATLAS_PATH, TYPED_COMPLEX_PATH, LEAN_PATH)),
    tr(59, "homotopy-witness-defect", "open-higher-category", "Extend finite witness-map homology to groupoids, chain complexes, and coherent witness spaces.", "global relation complex", ("T59.52",)),
    tr(60, "universal-presentation-descent", "open-Cstar", "Generate arbitrary quiver presentations and descend star, seminorm, and completion with metric receipts.", "Conjecture 5.8", ("T59.33", "T59.54")),
    tr(61, "noncommutative-mass-flow", "open-analysis", "Extend source mass monotonicity beyond simultaneously diagonal pure differentials.", "Question 5.18", ("T59.44",)),
    tr(62, "categorical-slicing", "open-stability", "Construct Hom vanishing, HN filtrations, local finiteness, and support control from source objects.", "Conjecture 3.4", ("T59.48",)),
    tr(63, "general-harmonic-bijection", "open-harmonic-geometry", "Construct and reconstruct general harmonic paths with paired filtrations and area control.", "Conjecture 7.10", ("T59.38", "T59.52")),
    tr(64, "remove-spherical-completeness", "open-nonarchimedean", "Find a replacement intersection or descent mechanism without spherical completeness.", "Question 6.24", ("T59.26",)),
    tr(65, "incremental-cyclic-proof-forest", "open-reflective-computation", "Extend exact persistent forests to incremental cyclic proof languages.", "reflective grammar", ("T59.12", "T59.18")),
    tr(66, "global-proof-geometric-envelope", "open-category", "Construct a global relation complex whose semantic witnesses, proof paths, metrics, and higher comparisons satisfy coherent descent.", "all unified lineages", ("T59.58", "T59.59")),
)


def internal_digest_exact(payload):
    for key in ("archive_digest", "corpus_digest", "attack_digest"):
        if key in payload:
            unsigned = dict(payload)
            unsigned[key] = ""
            return payload[key] == digest(unsigned)
    return False


def ledger_payload():
    closed = sum(not record.status.startswith("open-") for record in RECORDS)
    return seal_payload({
        "format_version": 1, "records": RECORDS,
        "summary": {"records": len(RECORDS), "closed_or_scoped": closed,
                    "open": len(RECORDS) - closed},
    }, key="ledger_digest")


def ledger_bytes():
    return payload_bytes(ledger_payload())


def evidence_rows():
    rows = []
    for path, expected in EVIDENCE_PINS:
        payload = read_json(path)
        actual = sha256_path(path)
        rows.append({
            "path": path, "expected_sha256": expected, "actual_sha256": actual,
            "hash_exact": actual == expected, "digest_exact": internal_digest_exact(payload),
            "check_count": payload.get("check_count"), "passed": payload.get("passed"),
            "failures": payload.get("failures"), "historical_work_replays": payload.get("historical_work_replays", 0),
        })
    return tuple(rows)


def read_json(path):
    return json.loads((root() / path).read_text())


def corpus_structural_checks(corpus, attacks):
    return (
        len(corpus["source_pins"]) == 9 and all(row["exact"] for row in corpus["source_pins"]),
        len(corpus["rows"]) == 84,
        len(corpus["family_counts"]) == 9,
        sum(corpus["family_counts"].values()) == 84,
        len(corpus["grammar"]) == 14,
        len({row["id"] for row in corpus["rows"]}) == 84,
        all(row["sort"] and row["guard"] for row in corpus["rows"]),
        len(attacks["rows"]) == 24,
        len({row["id"] for row in attacks["rows"]}) == 24,
        all(row["withheld_from_work907"] for row in attacks["rows"]),
        attacks["visible_to_work907"] is False,
        corpus["historical_work_replays"] == attacks["historical_work_replays"] == 0,
        corpus["promotion_policy"].endswith("no theorem promotion"),
    )


def lean_command():
    repository = root()
    lean_root = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc_root = Path("/home/ogi-agent/.local/glibc-chroot")
    package_paths = sorted((repository / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    search_path = ":".join(str(path) for path in ((repository / "env-lean/.lake/build/lib/lean", lean_root / "lib/lean") + tuple(package_paths)))
    command = (str(glibc_root / "lib64/ld-linux-x86-64.so.2"), "--library-path",
               f"{glibc_root}/lib64:{glibc_root}/usr/lib64:{lean_root}/lib/lean",
               str(lean_root / "bin/lean"), "-DwarningAsError=true", LEAN_PATH)
    environment = dict(os.environ)
    environment["LEAN_PATH"] = search_path
    return command, environment


def compile_lean():
    command, environment = lean_command()
    result = subprocess.run(command, cwd=root(), env=environment, text=True, capture_output=True, check=False)
    version = subprocess.run(command[:-1] + ("--version",), cwd=root(), env=environment, text=True, capture_output=True, check=False)
    return {
        "exit_code": result.returncode, "stdout": result.stdout, "stderr": result.stderr,
        "version_exit_code": version.returncode, "version": version.stdout.strip(),
        "command_tail": command[-3:],
    }


def evidence_payload():
    rows = evidence_rows()
    row_map = {row["path"]: row for row in rows}
    ordinary = tuple(row for row in rows if row["check_count"] is not None)
    corpus = read_json(EVIDENCE_PINS[9][0])
    attacks = read_json(EVIDENCE_PINS[10][0])
    structural = corpus_structural_checks(corpus, attacks)
    inherited_checks = sum(row["check_count"] for row in ordinary) + len(structural)
    inherited_passed = sum(row["passed"] for row in ordinary) + sum(structural)
    theory = (root() / THEORY_PATH).read_text()
    atlas = (root() / ATLAS_PATH).read_text()
    typed = (root() / TYPED_COMPLEX_PATH).read_text()
    campaign = (root() / CAMPAIGN_PATH).read_text()
    lean = (root() / LEAN_PATH).read_text()
    theorem_names = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)", lean, flags=re.MULTILINE))
    formal = compile_lean()
    ledger = ledger_payload()
    seen = set()
    dependencies = True
    artifacts = True
    for record in RECORDS:
        dependencies &= all(dependency.startswith(("T57.", "T58.")) or dependency in seen for dependency in record.dependencies)
        artifacts &= all((root() / path).exists() for path in record.artifacts)
        seen.add(record.id)
    checks = {
        "thirteen_evidence_hashes_exact": len(rows) == 13 and all(row["hash_exact"] for row in rows),
        "thirteen_evidence_digests_exact": all(row["digest_exact"] for row in rows),
        "eleven_ordinary_archives_pass": len(ordinary) == 11 and all(row["check_count"] == row["passed"] and row["failures"] == 0 for row in ordinary),
        "work906_thirteen_structural_checks_pass": len(structural) == sum(structural) == 13,
        "one_hundred_fifty_seven_checks_inherited": inherited_checks == inherited_passed == 157,
        "all_historical_replay_counts_zero": all(row["historical_work_replays"] == 0 for row in rows),
        "sixty_six_ledger_records": len(RECORDS) == 66,
        "ledger_status_counts": ledger["summary"] == {"records": 66, "closed_or_scoped": 58, "open": 8},
        "ledger_ids_unique_ordered": tuple(record.id for record in RECORDS) == tuple(f"T59.{index}" for index in range(1, 67)),
        "ledger_dependencies_resolved": dependencies,
        "ledger_artifacts_exist": artifacts,
        "theory_markers_present": all(marker in theory for marker in ("Scoped persistent-witness theorem", "Presentation independence becomes metric descent", "New adapter: presentation Gram residual", "Open frontier")),
        "atlas_markers_present": all(marker in atlas for marker in ("Core witness map", "Proof-carrier routing", "Kähler source routing", "Current global verdict")),
        "typed_complex_integrates_Theory59": "Theory 59 persistent proof geometry" in typed and "TC.59.3" in typed,
        "campaign_completed": "completed through Work 909" in campaign and "Campaign outcome" in campaign,
        "thirty_five_lean_theorems": len(theorem_names) == 35,
        "lean_theorem_names_exact": theorem_names == EXPECTED_THEOREMS and sum(len(group) for group in THEOREM_GROUPS.values()) == 35,
        "formal_compile_passed": formal["exit_code"] == formal["version_exit_code"] == 0,
        "formal_lean_version_exact": "4.33.0" in formal["version"],
        "formal_has_no_proof_escape": not re.search(r"\b(sorry|admit|axiom)\b", lean),
        "all_five_source_frontiers_open": all(row["global_status"] == "open" for row in read_json(EVIDENCE_PINS[12][0])["source_status_review"]),
        "presentation_metric_defects_witnessed": read_json(EVIDENCE_PINS[5][0])["arrow_frame_census"]["strict_nonunitary_defects"] > 0,
        "harmonic_explicit_map_acyclic": read_json(EVIDENCE_PINS[6][0])["factorization_defect_controls"]["exact_H1"] == read_json(EVIDENCE_PINS[6][0])["factorization_defect_controls"]["exact_H0"] == 0,
        "mass_sector_has_strict_panels": read_json(EVIDENCE_PINS[7][0])["rank_one_census"]["strictly_decreasing_panels"] > 0,
        "slicing_six_obligations_open": read_json(EVIDENCE_PINS[8][0])["source_slicing_defect"]["H0_missing"] == 6,
        "independent_review_catches_attacks": read_json(EVIDENCE_PINS[12][0])["released_attack_review"]["caught"] == 24,
        "four_grammar_extensions_scoped": sum(row["state"].startswith("promoted-") for row in read_json(EVIDENCE_PINS[12][0])["grammar_extension_review"]) == 4,
        "blind_search_promotes_zero": read_json(EVIDENCE_PINS[11][0])["theorem_promotions"] == 0,
        "persistent_forest_retains_4120": read_json(EVIDENCE_PINS[2][0])["total_path_addresses"] == 4_120,
        "proof_ledger_retains_96": read_json(EVIDENCE_PINS[3][0])["ledger"]["path_count"] == 96,
        "factorization_census_complete": read_json(EVIDENCE_PINS[1][0])["factorization_census"]["typed_configurations"] == 15_547,
        "balanced_census_complete": read_json(EVIDENCE_PINS[0][0])["census"]["composable_pairs"] == 133_300,
        "source_version_retained": read_json(EVIDENCE_PINS[4][0])["primary_source"]["arxiv"] == "2609.00978v1",
        "formal_scope_remains_guarded": "does not formalize" in lean,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "evidence_rows": rows,
        "campaign": {"works": (897, 908), "ordinary_checks": sum(row["check_count"] for row in ordinary),
                     "structural_checks": len(structural), "inherited_checks": inherited_checks,
                     "historical_work_replays": 0},
        "ledger": {"path": LEDGER_PATH, "sha256": sha256_bytes(ledger_bytes()), "summary": ledger["summary"]},
        "formal": {"path": LEAN_PATH, "theorems": theorem_names,
                   "groups": THEOREM_GROUPS, "compile": formal},
        "source_status": "all three conjectures and both questions remain globally open",
        "checks": checks, "check_count": len(checks),
        "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    ledger_path: str
    ledger_sha256: str
    evidence_archives: int
    inherited_checks: int
    ledger_records: int
    closed_or_scoped: int
    open_records: int
    formal_theorems: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = payload_bytes(payload)
    ledger_raw = ledger_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw
        and (root() / LEDGER_PATH).exists() and (root() / LEDGER_PATH).read_bytes() == ledger_raw
    )
    summary = payload["ledger"]["summary"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), LEDGER_PATH, sha256_bytes(ledger_raw),
        len(payload["evidence_rows"]), payload["campaign"]["inherited_checks"], summary["records"],
        summary["closed_or_scoped"], summary["open"], len(payload["formal"]["theorems"]),
        payload["check_count"], payload["passed"], payload["failures"] + int(not committed), 0,
        "Theory-59-publishes-persistent-finite-witness-geometry-and-guarded-Kahler-sectors-with-exact-proof-provenance-and-open-global-frontiers", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0, report.evidence_archives == 13,
        report.inherited_checks == 157,
        (report.ledger_records, report.closed_or_scoped, report.open_records) == (66, 58, 8),
        report.formal_theorems == 35, report.checks == report.passed == 34,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.ledger_sha256 == EXPECTED_LEDGER_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 909 publication", checks, canonical(report)))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.write:
        (root() / LEDGER_PATH).write_bytes(ledger_bytes())
        write_payload(ARCHIVE_PATH, evidence_payload())
    print(json.dumps(canonical(self_check(not args.write, not args.write)), indent=2, sort_keys=True))
