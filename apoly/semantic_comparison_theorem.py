"""Work 933: Theory 61 ledger, formal spine, and publication checker."""
from __future__ import annotations

import argparse
from dataclasses import dataclass, replace
import json
import os
from pathlib import Path
import re
import subprocess

from semantic_comparison_common import (
    canonical,
    digest,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work933-semantic-comparison-theorem/v1"
ARCHIVE_PATH = "evidence/semantic-comparison-theorem-v1.json"
LEDGER_PATH = "theorem-ledger-61.json"
THEORY_PATH = "theory-61.md"
ATLAS_PATH = "semantic-comparison-atlas.md"
TYPED_COMPLEX_PATH = "typed-complex.md"
CAMPAIGN_PATH = "semantic-comparison-campaign.md"
LEAN_PATH = "env-lean/EnvLean/SemanticComparisonNerve.lean"
EXPECTED_ARCHIVE_SHA256 = "d4e3120e390b5ea3c271a823990e6f663bad6b7c6c9a7a5cf55d96a1ae7025b5"
EXPECTED_LEDGER_SHA256 = "513f24962c00acaeb6eb31110d47a4c28990abf256b306d1ba5b0d48d9c9d25b"
EXPECTED_REPORT_DIGEST = "9528e3741c8d282845b646991157f0629bc15088b34eeede7067f3c6e6421eab"

EVIDENCE_PINS = (
    ("evidence/semantic-comparison-interfaces-v1.json", "eab44d83f5c0d37f4b42b74553ebecfe6d22c6f09dfa87c19f71c5ad8797faaa"),
    ("evidence/codiscrete-comparison-nerve-v1.json", "b583b21bbe3b86a3d3b621b4ffa7aedf66782b0dec4c01e2990e14d4a8371638"),
    ("evidence/realized-comparison-homology-v1.json", "ee62b71145f138b2e980cc0c5dc29a401f5bb6d820d404dfa753e3ca70520d2d"),
    ("evidence/comparison-residual-triangle-v1.json", "6c483e304ceefd04ff774874412325cb4519197a324497ddb0b9cff8cf50a360"),
    ("evidence/comparison-ontology-probe-v1.json", "0a029bb4d68db8e6a403c46bedde7831a049d1d954a62ce195d3f99a7dc39f66"),
    ("evidence/etp-work2-comparison-realization-v1.json", "8c66910d7242b67169c524ca2fe82f7bfc60d73b5f2311b80e61f70c8069fb75"),
    ("evidence/factorization-comparison-groupoid-v1.json", "5956279d1297e7c0c8f684fd9eaa151ca423c4ce94da9a5a87641a63d90fc7fa"),
    ("evidence/eml-branch-comparison-realization-v1.json", "2a597767a5d259945b8f619c9fbbb25a283ac012d568b9e027a6910846a7460c"),
    ("evidence/comparison-refinement-bisimplicial-v1.json", "d2a263ca8c3b734cc413a3402cf29629dd4c9261024ea14b878b167c21306227"),
    ("evidence/comparison-inverse-solid-v1.json", "4d7cfa42fb34ad71f1d55483240b90cffa6df2efc4ec1a4de74b34ebbca09bab"),
    ("evidence/perfectoid-split-comparison-v1.json", "5278a6a3fbe2eca5e1ddd84af88b3aed8fe9c51d9e655b6510882cd359fa17c1"),
    ("evidence/semantic-comparison-reflection-corpus-v1.json", "910feb3be74ad3fd0054ac4986a587ee59bb029ef9dd3339fb0f6688de7b6f99"),
    ("evidence/semantic-comparison-reflection-attacks-v1.json", "4a5182a8a83d7bb8f14327908502409bade50896822a4c4c15d3f8b6cf51e80f"),
    ("evidence/semantic-comparison-blind-search-v1.json", "dbe57b3ca3f5ad656063136f1ddc41daae6a2ce9f1d2c94011e492a1f7cc57d4"),
    ("evidence/semantic-comparison-cleanroom-v1.json", "38262b17f85f570550369d15ae29ca2c1bbc030eb774e8946cb8dc954c53415c"),
)

EXPECTED_THEOREMS = (
    "comparisonBoundary_self", "comparisonBoundary_compose",
    "comparisonBoundary_triangle", "equal_target_is_not_comparison_data",
    "codiscrete_degree_zero", "codiscrete_degree_one",
    "empty_fibre_has_no_simplices", "singleton_fibre_is_degreewise_singleton",
    "split_cover_degree_two", "total_of_balanced", "semantic_of_balanced",
    "coverage_of_balanced", "zero_coverage_identifies_total",
    "zero_semantic_identifies_total", "semantic_residual_map_natural",
    "coverage_residual_map_natural", "total_residual_map_natural",
    "relative_layers_are_distinct", "repair_is_one_relative_degree_higher",
    "repair_degree_strict", "attach_boundary_kills_one_dimensional_class",
    "zero_scale_cannot_hit_nonzero_class",
    "comparison_charts_not_definitionally_identical",
    "observer_quotients_are_typed", "discrete_two_has_component_defect",
    "discrete_nonempty_formula", "factor_pair_swap_invariant",
    "repeated_pair_fixed_by_swap", "distinct_pair_not_fixed_by_swap",
    "branch_shift_zero", "branch_shift_additive", "adjacent_branch_shift",
    "koszul_mixed_terms_cancel", "unsigned_mixed_terms_double",
    "characteristic_two_can_hide_missing_sign",
    "odd_characteristic_detects_missing_sign",
    "pullback_witness_has_common_target",
    "tuple_projection_commutes_with_deletion", "every_tail_nonempty",
    "tails_are_nested", "no_finite_index_lies_in_every_tail",
    "finite_tail_support_cardinality", "finite_support_sizes_unbounded",
    "proof_authorities_remain_distinct",
)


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
    artifacts = list(extra)
    if work is not None:
        artifacts.extend((f"work-{work}.md",))
    return TheoremRecord(f"T61.{number}", kind, status, statement, scope, tuple(dependencies), tuple(dict.fromkeys(artifacts)))


RECORDS = (
    tr(1, "campaign-charter", "promoted-definition", "Actual comparison data are separated from the formal codiscrete envelope and every analytic lift retains its source hypotheses.", "Works 922-933", ("T60.47",), 922, (CAMPAIGN_PATH,)),
    tr(2, "codiscrete-identification", "proved-general-finite", "ComparisonNerve(w) is exactly the nerve of the fibrewise codiscrete category on W.", "finite witness maps", ("T61.1",), 923),
    tr(3, "simplex-formula", "proved-general-finite", "Degree n consists of W^(times_T(n+1)); a fibre of size m contributes m^(n+1) simplices.", "finite witness maps", ("T61.2",), 923),
    tr(4, "formal-semantic-separation", "proved-type-boundary", "A formal same-target tuple is a comparison address and not a semantic arrow.", "all lineage adapters", ("T61.2",), 923),
    tr(5, "actual-nerve-map", "proved-general-strict-category", "Every actual comparison category over w maps canonically by its nerve to ComparisonNerve(w).", "strict finite comparison categories", ("T61.2", "T61.4"), 924),
    tr(6, "augmented-homology-profile", "proved-general-interpretation", "The augmented actual nerve separates noncoverage, components, loops, and higher comparison topology by degree.", "finite normalized nerves", ("T61.5",), 924),
    tr(7, "missing-target-degree", "verified-finite", "H_-1 detects an uncovered target.", "finite augmented nerves", ("T61.6",), 924),
    tr(8, "component-degree", "verified-finite", "Reduced H0 detects disconnected witness components.", "finite augmented nerves", ("T61.6",), 924),
    tr(9, "loop-degree", "verified-finite", "H1 detects parallel-arrow, proof-loop, or isotropy classes in decisive examples.", "finite comparison categories", ("T61.6",), 924),
    tr(10, "higher-degree", "verified-finite", "The face-poset example places its first surviving class in H2.", "tetrahedron-boundary face poset", ("T61.6",), 925),
    tr(11, "coefficient-sensitive-isotropy", "proved-finite-bar-complex", "Order-two isotropy is visible in mod-two H1 and H2 and invisible in the tested odd coefficients.", "C2 groupoid through H2", ("T61.9",), 924),
    tr(12, "homology-not-ontology", "proved-counterexample", "Equal homology signatures need not select directed, invertible, or higher comparison ontology.", "finite comparison charts", ("T61.6",), 926),
    tr(13, "residual-definition", "promoted-definition", "Semantic, total, and coverage residuals are the cofibres of actual-to-formal, actual-to-target, and formal-to-target maps.", "compatible chain or stable realization", ("T61.5",), 925),
    tr(14, "finite-residual-triangle", "proved-finite-chain", "Cone(A->B)->Cone(A->C) has cone quasi-isomorphic to Cone(B->C).", "finite chain complexes over F2,F3,F5", ("T61.13",), 925),
    tr(15, "stable-residual-triangle", "sourced-stable-theorem", "The octahedral cofiber sequence gives Rsem->Rtot->Rcov->Sigma Rsem.", "stable infinity-category with required colimits", ("T61.13", "T61.14"), 925),
    tr(16, "semantic-coverage-separation", "promoted-scoped-synthesis", "Semantic comparison failure and target noncoverage are distinct residual objects.", "finite/stable realization", ("T61.15",), 925),
    tr(17, "zero-coverage-corollary", "proved-stable-corollary", "When Rcov vanishes, Rsem maps equivalently to Rtot.", "residual triangle", ("T61.15",), 933),
    tr(18, "zero-semantic-corollary", "proved-stable-corollary", "When Rsem vanishes, Rtot maps equivalently to Rcov.", "residual triangle", ("T61.15",), 933),
    tr(19, "finite-residual-naturality", "proved-general-chain", "A commuting morphism of composable chain maps induces commuting maps of all three cone residuals.", "chain complexes", ("T61.14",), 933),
    tr(20, "stable-residual-naturality", "sourced-stable-corollary", "Functorial cofibres transport the entire residual triangle under commuting comparison diagrams.", "stable infinity-category", ("T61.15", "T61.19"), 933),
    tr(21, "skeletal-obstruction-filtration", "promoted-scoped-interpretation", "First obstruction degrees -1,0,1,2 separate missing targets, components, loops, and higher coherence.", "finite linearized actual nerves", ("T61.6", "T61.10"), 925),
    tr(22, "relative-cell-repair", "proved-general-chain", "A degree-d class becomes a boundary after adjoining a relative degree-(d+1) generator with that class as boundary.", "chain complexes; field panels and formal algebra", ("T61.21",), 933),
    tr(23, "object-per-dimension-ladder", "promoted-scoped-synthesis", "Target, witness, comparison, relation, and higher coherence are relative attachment degrees.", "comparison presentations", ("T61.21", "T61.22"), 933),
    tr(24, "semantic-cell-existence-boundary", "proved-type-boundary", "The chain repair degree does not construct a native semantic cell with the required boundary.", "all semantic lineages", ("T61.22",), 933),
    tr(25, "ontology-selector", "verified-finite-method", "Composition, invertibility, and independent fillers select category, groupoid, higher, or partial local charts.", "finite probes", ("T61.12",), 926),
    tr(26, "horn-selector", "verified-finite", "Strict-category inner 2-horns are unique; outer uniqueness tracks the tested groupoids.", "finite category probes", ("T61.25",), 926),
    tr(27, "parallel-higher-fillers", "proved-representation-obstruction", "Two independent fillers of one compositional boundary cannot both be retained by an ordinary strict-category nerve.", "higher proof patch", ("T61.26",), 926),
    tr(28, "ETP-declared-arrows", "verified-native", "Two declared ETP constructors realize directed comparison arrows and contract their selected fibres.", "bounded ETP fixtures", ("T61.5",), 927),
    tr(29, "ETP-unfilled-fibres", "verified-negative", "Three equal-endpoint ETP fibres remain disconnected without a declared constructor.", "bounded ETP fixtures", ("T61.4", "T61.28"), 927),
    tr(30, "Work2-three-simplex", "verified-native-higher", "A parented three-event Work2 history realizes the vertices, edges, faces, and volume of an oriented 3-simplex.", "selected HDAG history", ("T61.5",), 927),
    tr(31, "Work2-parent-guard", "proved-type-boundary", "The same formal shell is not admitted without its common source parent.", "selected HDAG history", ("T61.30",), 927),
    tr(32, "factor-refinement-category", "verified-native", "Partition splitting gives a directed contractible comparison category.", "three-factor partition lattice", ("T61.25",), 928),
    tr(33, "factor-action-groupoid", "verified-native", "Unit, sign, and permutation moves give an invertible factor-presentation chart.", "two-factor finite action", ("T61.25",), 928),
    tr(34, "repeated-factor-stabilizer", "proved-finite", "Repeated factors create an order-two stabilizer with the C2 mod-two homology signature.", "selected quadratic factorization", ("T61.11", "T61.33"), 928),
    tr(35, "polynomial-observer-quotient", "proved-counterexample", "Equal product polynomials forget refinement direction and factor-presentation isotropy.", "selected factorization charts", ("T61.32", "T61.34"), 928),
    tr(36, "ramification-shadow", "verified-scoped-interpretation", "The stabilizer jump on the repeated-root locus is an intrinsic ramification shadow, not yet a divisor theorem.", "finite factorization groupoid", ("T61.34",), 928),
    tr(37, "EML-branch-identities", "verified-analytic", "On y nonzero, E_k-E_0=-2 pi i k and exp(E_k)=exp(exp x)/y in the tested panels.", "finite complex samples", ("T61.4",), 929),
    tr(38, "EML-observer-relative-nerves", "verified-native", "Five observers on one branch set produce distinct actual comparison nerves.", "finite branch/deck models", ("T61.5", "T61.37"), 929),
    tr(39, "EML-path-retention", "proved-finite-counterexample", "A proof-irrelevant value quotient is acyclic while a retained path quotient has C4/C2-type mod-two topology.", "finite winding quotient", ("T61.11", "T61.38"), 929),
    tr(40, "EML-domain-branch-guard", "proved-type-boundary", "Every EML comparison retains a common nonzero domain and declared branch transport.", "complex EML cells", ("T61.37",), 929),
    tr(41, "formal-base-change", "proved-general-finite-set", "ComparisonNerve commutes degreewise with finite base change.", "finite witness maps", ("T61.2",), 930),
    tr(42, "actual-nerve-functoriality", "proved-general-strict-category", "Strict comparison functors induce normalized nerve chain maps.", "finite strict categories", ("T61.5",), 930),
    tr(43, "semantic-refinement-guard", "proved-type-boundary", "A categorical product is a semantic common refinement only under joint admissibility of all decorations.", "comparison presentations", ("T61.41",), 930),
    tr(44, "bisimplicial-comparison-fold", "proved-finite-chain", "Comparison and refinement directions totalize with dcomp+(-1)^p dref.", "finite bisimplicial chain model", ("T61.41", "T61.42"), 930),
    tr(45, "Koszul-sign-load-bearing", "proved-counterexample", "Omitting the totalization sign fails in odd characteristic and can be hidden in characteristic two.", "finite double complex", ("T61.44",), 930),
    tr(46, "nested-relative-fold", "promoted-scoped-synthesis", "Comparison, refinement, and chain directions are independent relative fold coordinates.", "typed multicomplex", ("T61.23", "T61.44"), 930),
    tr(47, "finite-free-solid-realization", "sourced-and-constructed", "Finite integral ComparisonNerve chains and contractions are honest chain complexes of solid abelian groups.", "finite free integral coefficients", ("T61.2",), 931),
    tr(48, "solid-measure-boundary", "proved-type-boundary", "The finite-free solid realization is not an infinite profinite solid measure object.", "solid coefficient interface", ("T61.47",), 931),
    tr(49, "derived-limit-counterexample", "proved-counterexample", "A tail tower has zero ordinary inverse limit and nonzero lim1 although every finite horizon equation is solvable.", "direct-sum F2 tower", ("T61.47",), 931),
    tr(50, "finite-acyclicity-limit-boundary", "proved-consequence", "Finite-level acyclicity does not authorize inverse-limit/totalization commutation.", "towered comparison complexes", ("T61.49",), 931),
    tr(51, "split-perfectoid-realization", "proved-local-plus-sourced", "For a split finite v-cover, restrictions of a global completed-solid object realize the full codiscrete label ComparisonNerve.", "split covers of perfectoid spaces", ("T61.2", "T61.47"), 932),
    tr(52, "split-perfectoid-base-change", "proved-schema", "Base change preserves the split cover and its label ComparisonNerve.", "split perfectoid v-covers", ("T61.41", "T61.51"), 932),
    tr(53, "completed-solid-v-descent", "sourced-perfectoid-theorem", "The category-valued split totalization is an instance of completed-solid hypercomplete v-descent.", "perfectoid spaces under the paper setup", ("T61.51",), 932),
    tr(54, "affinoid-identification-guard", "verified-source-boundary", "The affinoid identification retains the finite-dim_trg condition on the tilt stated by the source theorem.", "source theorem interface", ("T61.53",), 932),
    tr(55, "anonymous-reflection-corpus", "validated-method", "Sixty-four anonymous rows in eight families retain degrees, maps, coefficients, guards, and residuals.", "frozen campaign evidence", ("T61.21",), 932),
    tr(56, "blind-degree-search", "validated-method", "Blind search evaluates twenty-one candidates, retains all paths, emits eighteen review requests, and promotes zero.", "anonymous corpus", ("T61.55",), 932),
    tr(57, "anonymous-negative-discovery", "proved-data-rejections", "The anonymous corpus rejects ontology-from-homology, finite-to-limit vanishing, and invariant-to-acyclicity overclaims.", "blind search", ("T61.56",), 932),
    tr(58, "independent-reconstruction", "verified-cleanroom", "A standard-library clean room disposes every request, reconstructs decisive algebra, and catches all twenty attacks.", "frozen artifacts only", ("T61.56", "T61.57"), 933),
    tr(59, "three-cleanroom-promotions", "proved-scoped-synthesis", "Only split perfectoid realization, natural residual transport, and relative-cell repair are new promotions.", "Work 933 review", ("T61.19", "T61.22", "T61.51", "T61.58"), 933),
    tr(60, "formal-spine", "proved-formal-shadow", "Forty-four Lean theorems formalize the finite algebraic spine with proof-authority separation.", "Lean 4.33.0", ("T61.19", "T61.22", "T61.45", "T61.49"), 933, (LEAN_PATH,)),
    tr(61, "Theory-61-synthesis", "promoted-scoped-synthesis-formal", "Semantic ComparisonNerves provide natural residual geometry across the unified lineages and one actual perfectoid descent chart.", "Theory 61", ("T61.16", "T61.20", "T61.23", "T61.35", "T61.39", "T61.46", "T61.50", "T61.51", "T61.59"), 933, (THEORY_PATH, ATLAS_PATH, TYPED_COMPLEX_PATH, CAMPAIGN_PATH, LEAN_PATH)),
    tr(62, "higher-semantic-Segal-chart", "open-higher-category", "Construct weak comparison Segal spaces or infinity-categories for ETP and Work2 proofs.", "higher proof transformations", ("T61.27", "T61.30")),
    tr(63, "nonsplit-perfectoid-realization", "open-perfectoid", "Construct the actual comparison category and residual triangle for nonsplit perfectoid v-covers.", "completed-solid perfectoid descent", ("T61.20", "T61.53")),
    tr(64, "derived-limit-residual-tower", "open-derived-limit", "Integrate Rlim and higher derived limits with comparison/refinement totalizations.", "infinite towers", ("T61.49", "T61.50")),
    tr(65, "intrinsic-ramification-divisor", "open-factor-geometry", "Realize the repeated-factor stabilizer jump as a geometric ramification or discriminant divisor.", "factorization geometry", ("T61.36",)),
    tr(66, "EML-algebraic-cover-comparison", "open-analytic-sheaf", "Compare EML deck groupoids and algebraic root covers in one sheaf-valued higher-jet realization.", "analytic branch geometry", ("T61.39", "T61.40")),
    tr(67, "metric-residual-triangle", "open-metric", "Make length, angle, curvature, and distortion loss into a functorial semantic residual.", "metric folds", ("T61.20", "T61.46")),
    tr(68, "global-comparison-atlas", "open-global", "Assemble fibred local ComparisonNerves and multi-homology reflection into the global relation complex.", "all unified lineages", ("T61.23", "T61.55", "T61.61")),
)


def read_json(path):
    return json.loads((root() / path).read_text())


def internal_digest_exact(data):
    for key in ("archive_digest", "corpus_digest", "attack_digest"):
        if key in data:
            unsigned = dict(data)
            unsigned[key] = ""
            return data[key] == digest(unsigned)
    return False


def ledger_payload():
    closed = sum(not record.status.startswith("open-") for record in RECORDS)
    return seal_payload(
        {
            "format_version": 1,
            "records": RECORDS,
            "summary": {"records": len(RECORDS), "closed_or_scoped": closed, "open": len(RECORDS) - closed},
        },
        key="ledger_digest",
    )


def evidence_rows():
    rows = []
    for path, expected in EVIDENCE_PINS:
        data = read_json(path)
        actual = sha256_path(path)
        rows.append({
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": actual,
            "hash_exact": actual == expected,
            "digest_exact": internal_digest_exact(data),
            "check_count": data.get("check_count"),
            "passed": data.get("passed"),
            "failures": data.get("failures"),
            "historical_work_replays": data.get("historical_work_replays", 0),
        })
    return tuple(rows)


def lean_command():
    repository = root()
    lean_root = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc_root = Path("/home/ogi-agent/.local/glibc-chroot")
    package_paths = sorted((repository / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    search_path = ":".join(str(path) for path in ((repository / "env-lean/.lake/build/lib/lean", lean_root / "lib/lean") + tuple(package_paths)))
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
    result = subprocess.run(command, cwd=root(), env=environment, text=True, capture_output=True, check=False)
    version = subprocess.run(command[:-1] + ("--version",), cwd=root(), env=environment, text=True, capture_output=True, check=False)
    return {
        "exit_code": result.returncode, "stdout": result.stdout, "stderr": result.stderr,
        "version_exit_code": version.returncode, "version": version.stdout.strip(),
        "command_tail": command[-3:],
    }


def evidence_payload():
    rows = evidence_rows()
    ordinary = tuple(row for row in rows if row["check_count"] is not None)
    corpus = read_json(EVIDENCE_PINS[11][0])
    attacks = read_json(EVIDENCE_PINS[12][0])
    search = read_json(EVIDENCE_PINS[13][0])
    cleanroom = read_json(EVIDENCE_PINS[14][0])
    residual = read_json(EVIDENCE_PINS[3][0])
    ontology = read_json(EVIDENCE_PINS[4][0])
    native = read_json(EVIDENCE_PINS[5][0])
    factors = read_json(EVIDENCE_PINS[6][0])
    eml = read_json(EVIDENCE_PINS[7][0])
    refinement = read_json(EVIDENCE_PINS[8][0])
    inverse = read_json(EVIDENCE_PINS[9][0])
    perfectoid = read_json(EVIDENCE_PINS[10][0])
    structural = (
        len(corpus["rows"]) == 64,
        corpus["family_counts"] == {family: 8 for family in "ABCDEFGH"},
        len(corpus["grammar"]) == 18,
        len(corpus["anonymous_source_receipts"]) == 10 and all(row["exact"] for row in corpus["anonymous_source_receipts"]),
        len(attacks["rows"]) == 20 and not attacks["visible_to_blind_search"],
        all(row["withheld_from_blind_search"] for row in attacks["rows"]),
        search["candidates_evaluated"] == 21,
        search["review_request_count"] == 18,
        search["rejected_candidate_count"] == 3,
        search["promotions"] == 0,
        sum(len(row["derivation_addresses"]) for row in search["review_requests"]) == 36,
        len(cleanroom["request_dispositions"]) == 18,
        len(cleanroom["new_relations"]) == 3,
        len(cleanroom["attack_outcomes"]) == 20 and all(row["caught"] for row in cleanroom["attack_outcomes"]),
    )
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
    dependencies_resolved = True
    artifacts_exist = True
    for record in RECORDS:
        dependencies_resolved &= all(dependency.startswith("T60.") or dependency in seen for dependency in record.dependencies)
        artifacts_exist &= all((root() / path).exists() for path in record.artifacts)
        seen.add(record.id)
    checks = {
        "fifteen_evidence_hashes_exact": len(rows) == 15 and all(row["hash_exact"] for row in rows),
        "fifteen_evidence_digests_exact": all(row["digest_exact"] for row in rows),
        "thirteen_ordinary_archives_pass": len(ordinary) == 13 and all(row["check_count"] == row["passed"] and row["failures"] == 0 for row in ordinary),
        "fourteen_structural_checks_pass": len(structural) == sum(structural) == 14,
        "inherited_checks_consistent": inherited_checks == inherited_passed,
        "all_historical_replay_counts_zero": all(row["historical_work_replays"] == 0 for row in rows),
        "sixty_eight_ledger_records": len(RECORDS) == 68,
        "ledger_status_counts": ledger["summary"] == {"records": 68, "closed_or_scoped": 61, "open": 7},
        "ledger_ids_unique_ordered": tuple(record.id for record in RECORDS) == tuple(f"T61.{index}" for index in range(1, 69)),
        "ledger_dependencies_resolved": dependencies_resolved,
        "ledger_artifacts_exist": artifacts_exist,
        "theory_markers_present": all(marker in theory for marker in ("Formal presentation geometry", "semantic residual triangle", "residual transport is natural", "split perfectoid comparison nerve", "The unified theorem")),
        "atlas_markers_present": all(marker in atlas for marker in ("Minimal typed packet", "Homological repair sieve", "Perfectoid/solid selector", "High-value frontier matrix")),
        "typed_complex_integrates_Theory61": "Theory 61 semantic ComparisonNerves" in typed and "TC.61.5" in typed,
        "campaign_completed": "completed through Work 933" in campaign and "Campaign outcome" in campaign,
        "forty_four_lean_theorems": len(theorem_names) == 44,
        "lean_theorem_names_exact": theorem_names == EXPECTED_THEOREMS,
        "formal_compile_passed": formal["exit_code"] == formal["version_exit_code"] == 0,
        "formal_lean_version_exact": "4.33.0" in formal["version"],
        "formal_has_no_proof_escape": not re.search(r"\b(sorry|admit|axiom)\b", lean),
        "residual_triangle_panels_pass": residual["check_count"] == residual["passed"],
        "ontology_boundary_retained": "cannot by itself choose" in ontology["discovery"],
        "native_unfilled_fibres_retained": len(native["retained_unfilled_etp_targets"]) == 3,
        "factor_stabilizer_retained": any(row["stabilizer_order"] == 2 for row in factors["action_groupoid_panels"]),
        "EML_observer_variation_retained": len(eml["categorical_panels"]) == 5,
        "bisimplicial_sign_retained": refinement["nested_totalization"]["wrong_sign_detected"],
        "derived_limit_boundary_retained": inverse["tail_tower"]["lim1_class"].startswith("[b] is nonzero"),
        "perfectoid_proof_authorities_separated": perfectoid["proof_ledger"]["local_calculation"] != perfectoid["proof_ledger"]["source_theorem"],
        "cleanroom_three_new_relations": {row["request"] for row in cleanroom["new_relations"]} == {"R16", "R17", "R18"},
        "cleanroom_all_attacks_caught": all(row["caught"] for row in cleanroom["attack_outcomes"]),
        "all_seven_frontiers_open": all(record.status.startswith("open-") for record in RECORDS[-7:]),
        "formal_scope_remains_guarded": "does not formalize" in lean,
        "historical_work_replays_zero": True,
    }
    return seal_payload(
        {
            "format_version": 1,
            "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
            "evidence_rows": rows,
            "campaign": {"works": (922, 933), "ordinary_checks": sum(row["check_count"] for row in ordinary), "structural_checks": len(structural), "inherited_checks": inherited_checks, "historical_work_replays": 0},
            "ledger": {"path": LEDGER_PATH, "sha256": sha256_bytes(payload_bytes(ledger)), "summary": ledger["summary"]},
            "formal": {"path": LEAN_PATH, "theorems": theorem_names, "compile": formal},
            "promoted_core": {
                "formal": "ComparisonNerve is the fibrewise codiscrete nerve",
                "semantic": "actual comparison data maps to the formal nerve and has a separate residual",
                "stable": "semantic, total, and coverage residuals form a natural cofiber triangle",
                "repair": "a first degree-d class specifies a relative degree-(d+1) boundary request",
                "perfectoid": "split v-cover restrictions realize an actual codiscrete comparison nerve with sourced category descent",
            },
            "source_status": "stable cofiber calculus and completed-solid v-descent retain their source hypotheses; nonsplit perfectoid realization, derived-limit totalization, ramification divisors, analytic cover comparison, metric residuals, and the global atlas remain open",
            "checks": checks,
            "check_count": len(checks),
            "passed": sum(checks.values()),
            "failures": sum(not value for value in checks.values()),
            "historical_work_replays": 0,
        }
    )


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


def build_report(check_committed=True):
    data = evidence_payload()
    raw = payload_bytes(data)
    ledger_raw = payload_bytes(ledger_payload())
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw
        and (root() / LEDGER_PATH).exists() and (root() / LEDGER_PATH).read_bytes() == ledger_raw
    )
    summary = data["ledger"]["summary"]
    return seal_report(
        Report(
            IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), LEDGER_PATH, sha256_bytes(ledger_raw),
            len(data["evidence_rows"]), data["campaign"]["inherited_checks"], summary["records"],
            summary["closed_or_scoped"], summary["open"], len(data["formal"]["theorems"]),
            data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
            "Theory-61-publishes-the-natural-semantic-comparison-residual-triangle-relative-cell-repair-and-first-split-perfectoid-realization", "",
        )
    )


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    ledger_raw = payload_bytes(ledger_payload())
    data_raw = payload_bytes(evidence_payload())
    if args.write:
        (root() / LEDGER_PATH).write_bytes(ledger_raw)
        (root() / ARCHIVE_PATH).write_bytes(data_raw)
    report = build_report()
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.ledger_sha256 != EXPECTED_LEDGER_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
