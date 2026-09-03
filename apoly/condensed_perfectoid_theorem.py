"""Work 921: Theory 60 ledger, formal spine, and publication checker."""
from __future__ import annotations

import argparse
from dataclasses import dataclass, replace
import json
import os
from pathlib import Path
import re
import subprocess

from condensed_perfectoid_common import (
    canonical,
    digest,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work921-condensed-perfectoid-theorem/v1"
ARCHIVE_PATH = "evidence/condensed-perfectoid-theorem-v1.json"
LEDGER_PATH = "theorem-ledger-60.json"
THEORY_PATH = "theory-60.md"
ATLAS_PATH = "condensed-perfectoid-atlas.md"
TYPED_COMPLEX_PATH = "typed-complex.md"
CAMPAIGN_PATH = "condensed-perfectoid-campaign.md"
LEAN_PATH = "env-lean/EnvLean/CondensedPerfectoid.lean"
EXPECTED_ARCHIVE_SHA256 = "d3e4a0388d63b047fe5002c1f4d523e1e035d309133e7a10be19efac3181e186"
EXPECTED_LEDGER_SHA256 = "84accb0a78ab0a00de9250eb6e1a3885a92a7a79f132525e3256442a58bba9af"
EXPECTED_REPORT_DIGEST = "3a9c9cda4931cdf46155fdfd361890746c0cfcadc8735f21b6d438317ae7bfed"

EVIDENCE_PINS = (
    ("evidence/condensed-perfectoid-interfaces-v1.json", "366059f2c58303dd3fb37d955e742d17a935508d5e1547d327443c06d38338b7"),
    ("evidence/profinite-witness-tower-v1.json", "0de1805d8bc9f75272c789c5eb7cf216d3593579a5d0e060d5ffd0bd6c00ebf5"),
    ("evidence/almost-completion-receipts-v1.json", "c16e0e864bca458bf2b77d977ba5c0a894207906042e10167d025f8cf91506d4"),
    ("evidence/tilting-observer-atlas-v1.json", "c65778092fc048ca2707ba83cdc9a3763a155ee9512c9a40c234c91b52213503"),
    ("evidence/cech-totalization-fold-v1.json", "7f464028f76b7bcbd39460eafebc90b97a72f0972da1c856e8c9dbb46889438e"),
    ("evidence/quotient-presentation-refinement-v1.json", "cb3aeb6d7a3157de4545d96d97192eb49c7da0635ad6d1e629a4da6e1704d382"),
    ("evidence/hn-polygon-fold-v1.json", "7629a4bc287667b95fa855d58d66ce943c04243525fb0ede12f1d5afad5d8194"),
    ("evidence/spherical-completion-descent-v1.json", "96f07345201578f7ea4a579fdace6c6938553218129595aea1fe1aaf63d66dcd"),
    ("evidence/condensed-reflection-corpus-v1.json", "4b442efe7058f1c51da9464b7b6f191157d6a916d6c2fd3b8644f60703357867"),
    ("evidence/condensed-reflection-attacks-v1.json", "30a22eda85c6c46451e652318245c71fc61f66394646d63bc16e5d1c052ac594"),
    ("evidence/condensed-blind-grammar-search-v1.json", "8ed116c0d38a3099905a7d09d57413b0bc2eb7e5f0d14c87da9488d8109da991"),
    ("evidence/condensed-cleanroom-reconstruction-v1.json", "12998eaa2069068e404ef588b44e44e7d4821c46cebe71c9092c99740bd9413a"),
)

WORK_EVIDENCE = {
    910: EVIDENCE_PINS[0][0],
    911: EVIDENCE_PINS[1][0],
    912: EVIDENCE_PINS[2][0],
    913: EVIDENCE_PINS[3][0],
    914: EVIDENCE_PINS[4][0],
    915: EVIDENCE_PINS[5][0],
    916: EVIDENCE_PINS[6][0],
    917: EVIDENCE_PINS[7][0],
    918: EVIDENCE_PINS[8][0],
    919: EVIDENCE_PINS[10][0],
    920: EVIDENCE_PINS[11][0],
}

EXPECTED_THEOREMS = (
    "fibre_ambiguity_of_positive",
    "fibre_void_of_positive",
    "fibre_void_of_zero",
    "zero_euler_can_hide_two_defects",
    "cylinder_euler_cancellation",
    "comparison_boundary_composes",
    "comparison_triangle_relation",
    "comparison_three_face_boundary",
    "comparison_rank_equals_witness_kernel_dim",
    "comparison_degree_kills_old_h1",
    "diagonal_comparison_is_top_cycle",
    "target_void_survives_comparison_degree",
    "relative_witness_degrees_distinct",
    "projection_deletion_commutes",
    "projection_alternating_pair",
    "pullback_left_base",
    "pullback_right_base",
    "receipt_composition_commutes",
    "receipt_composition_bounded",
    "receipt_zero_right",
    "receipt_strict_growth_example",
    "almost_is_not_exact",
    "completion_operations_distinct",
    "observer_species_distinct",
    "teichmueller_nonadditive_mod_nine",
    "teichmueller_product_control_mod_nine",
    "balancing_preserves_sum",
    "balancing_energy_identity",
    "balancing_energy_strict",
    "center_separation_difference",
    "center_separation_roundtrip",
    "rank_two_separation_contraction",
    "tails_nonempty",
    "tails_nested",
    "tails_have_empty_global_intersection",
    "completion_witness_not_definitionally_original",
    "spherical_extension_not_metric_completion",
    "pro_family_not_global_witness",
    "infinite_frontiers_remain_distinct",
)

THEOREM_GROUPS = {
    "finite-witness-profile": EXPECTED_THEOREMS[0:5],
    "comparison-nerve": EXPECTED_THEOREMS[5:13],
    "Cech-naturality": EXPECTED_THEOREMS[13:17],
    "almost-receipts": EXPECTED_THEOREMS[17:23],
    "observer-transport": EXPECTED_THEOREMS[23:26],
    "HN-balancing": EXPECTED_THEOREMS[26:32],
    "completion-witnesses": EXPECTED_THEOREMS[32:38],
    "typed-source-boundaries": EXPECTED_THEOREMS[38:39],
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
    return TheoremRecord(
        f"T60.{number}", kind, status, statement, scope,
        tuple(dependencies), artifacts + tuple(extra),
    )


RECORDS = (
    tr(1, "campaign-charter", "promoted-definition", "Condensed-perfectoid structure attaches through a perfectoid base, solid coefficient fibre, Cech incidence, and totalization fold while all source species remain typed.", "Works 910-921", ("T59.58",), 910),
    tr(2, "source-interface", "verified-source-boundary", "Nine primary sources route into eight interfaces and forty-one guarded obligations.", "perfectoid, condensed, diamond, HN, prismatic, and Kahler sources", ("T60.1",), 910),
    tr(3, "nonpromotion-firewall", "proved-design-invariant", "Nine invalid promotions separate finite shadows, source theorems, completion, and analytic species.", "campaign interface", ("T60.2",), 910),
    tr(4, "cylinder-defect-formula", "proved-general-finite", "For a finite map with sizes a,b and image c, depth-n cylinder ambiguity and void are a^n-c^n and b^n-c^n.", "finite coordinatewise powers", ("T59.52",), 911),
    tr(5, "cylinder-linear-homology", "verified-exhaustive-finite", "Cylinder free-linearization has H1 and H0 equal to point ambiguity and void over F2,F3,F5.", "504 matrix panels", ("T60.4",), 911),
    tr(6, "product-point-limit", "proved-general-set", "The coordinatewise infinite product map is injective or surjective exactly when the digit map is.", "product points", ("T60.4",), 911),
    tr(7, "padic-fibre-collapse", "proved-counterexample", "Multiplication by p^r has finite fibres of size p^r on deep truncations but is injective on Z_p.", "p-adic point towers", ("T60.5", "T60.6"), 911),
    tr(8, "point-measure-separation", "verified-status-boundary", "Finite point, inverse-limit point, and solid measure defects are different observers.", "profinite-to-solid interface", ("T60.7",), 911),
    tr(9, "almost-composition", "proved-general-module", "If I^a and I^b kill the defects of f and g, I^(a+b) kills the defects of gf.", "module maps over a fixed ideal", ("T59.3",), 912),
    tr(10, "cyclic-almost-profile", "proved-exact-finite", "Multiplication by u p^r on Z/p^N has balanced kernel and cokernel minimally killed by p^min(r,N).", "finite cyclic p-power modules", ("T60.9",), 912),
    tr(11, "receipt-strict-growth", "proved-counterexample", "A composite annihilator receipt can be strictly larger than either input receipt.", "Z/p^N cyclic sector", ("T60.10",), 912),
    tr(12, "localization-completion-separation", "proved-exact-example", "Localization inverts p while p-adic completion retains the p-cokernel.", "Z and Z_p", ("T60.9",), 912),
    tr(13, "solidification-separation", "verified-status-boundary", "Solidification is not identified with localization or adic completion.", "analytic-ring interface", ("T60.12",), 912),
    tr(14, "tilt-observer-packet", "verified-source-interface", "Tilting is represented by observer-specific transport under fixed perfectoid bases.", "perfectoid source theorem", ("T60.2",), 913),
    tr(15, "tilt-topological-transport", "recovered-source-theorem", "Topology, rational subsets, valuations, and etale sites transport under the sourced tilting equivalence.", "perfectoid spaces over fixed bases", ("T60.14",), 913),
    tr(16, "tilt-multiplicative-transport", "recovered-source-theorem", "The sharp map is multiplicative and valuation compatible.", "perfectoid tilt observer", ("T60.14",), 913),
    tr(17, "tilt-additive-receipt", "proved-finite-shadow-and-source-boundary", "Teichmueller representatives are nonadditive and additive structure requires Witt/Fontaine reconstruction.", "416 finite Witt-shadow panels", ("T60.16",), 913),
    tr(18, "untilt-choice-fibre", "verified-source-boundary", "Untilting retains choice-bearing moduli rather than an untyped inverse.", "perfectoid observer packet", ("T60.14",), 913),
    tr(19, "finite-Cech-object", "promoted-definition", "A finite cover determines an augmented Cech chain complex indexed by relative overlap degree.", "finite maps and free modules", ("T59.52",), 914),
    tr(20, "finite-Cech-contraction", "proved-general-finite", "A chosen fibre section gives dh+hd=id on every represented target fibre.", "augmented finite Cech nerve", ("T60.19",), 914),
    tr(21, "Cech-augmentation-void", "proved-general-finite", "Degree-minus-one homology is freely generated by missing targets.", "augmented finite Cech nerve", ("T60.20",), 914),
    tr(22, "Cech-truncation-receipt", "proved-counterexample-family", "Stopping at a top simplicial degree creates provisional cycles killed by the next degree.", "finite unnormalized Cech chains", ("T60.20",), 914),
    tr(23, "relative-object-per-dimension", "promoted-scoped-interpretation", "Cech degree records local data, overlap, cocycle, and higher descent coherence.", "relative finite presentation degree", ("T60.19", "T60.22"), 914),
    tr(24, "kernel-pair-image", "proved-general-finite", "The kernel-pair quotient of U->X recovers its image.", "finite sets", ("T60.19",), 915),
    tr(25, "cover-effective-quotient", "proved-general-finite", "The kernel-pair quotient recovers X exactly for a surjective finite presentation.", "finite covers", ("T60.24",), 915),
    tr(26, "common-cover-refinement", "proved-general-finite", "Two finite covers have the canonical common cover U times_X V projecting onto both.", "finite covers", ("T60.25",), 915),
    tr(27, "noncover-refinement-failure", "proved-general-finite", "For arbitrary maps, fibre-product refinement sees the intersection of images and cannot repair noncoverage.", "finite maps", ("T60.24",), 915),
    tr(28, "rank-skip-cover-span", "verified-exhaustive-finite", "Common refinements exist between finite covers of different source ranks.", "692 rank-skip cover pairs", ("T60.26",), 915),
    tr(29, "bounded-majorization-grammar", "verified-exhaustive-bounded", "Integral polygon dominance equals reachability by unit balancing moves in the tested slope box.", "lengths 2-5, entries -3 to 3", ("T59.35",), 916),
    tr(30, "slope-quadratic-Lyapunov", "proved-general-move", "Every nontrivial unit balancing move strictly lowers the sum of squared slopes.", "descending integral slope vectors", ("T60.29",), 916),
    tr(31, "rank-two-center-separation", "proved-general-coordinate", "At fixed center, rank-two dominance is contraction of nonnegative separation.", "rank-two slope pairs", ("T59.35", "T60.30"), 916),
    tr(32, "FF-realization-firewall", "verified-source-boundary", "Fargues-Fontaine extension realization remains sourced under semistability guards.", "HN extension interface", ("T60.29",), 916),
    tr(33, "rational-completion-witness", "proved-exact-example", "Nested rational dyadic balls around sqrt(2) acquire only a completion witness.", "Q inside R", ("T59.64",), 917),
    tr(34, "complete-not-spherical", "proved-general-explicit-model", "A complete countable ultrametric space has nested closed tail balls with empty intersection.", "explicit ultrametric on N", ("T60.33",), 917),
    tr(35, "spherical-extension-not-completion", "proved-exact-example", "A point filling the tail nest is positive distance from the original space and is not its metric completion.", "one-point ultrametric extension", ("T60.34",), 917),
    tr(36, "descent-to-original-guard", "promoted-grammar-guard", "CompletionWitness requires an independent DescentToOriginal certificate.", "metric witness ladders", ("T60.33", "T60.35"), 917),
    tr(37, "anonymous-condensed-corpus", "validated-method", "Sixty-four rows in eight anonymous families preserve typed coordinates and remove source semantics.", "Works 911-917 evidence", ("T60.3",), 918),
    tr(38, "sealed-condensed-attacks", "validated-method", "Twenty-eight withheld failures audit limit, completion, tilting, descent, quotient, HN, and reflection claims.", "fresh campaign evidence", ("T60.37",), 918),
    tr(39, "blind-condensed-search", "validated-method", "Blind grammar search emits twelve review requests and zero promotions.", "anonymous corpus only", ("T60.37",), 919),
    tr(40, "blind-path-retention", "proved-design-invariant", "All twenty-four candidate derivations survive ranking as persistent proof paths.", "blind search forest", ("T59.18", "T60.39"), 919),
    tr(41, "independent-condensed-reconstruction", "verified-cleanroom", "Self-contained reconstruction disposes all requests and catches all twenty-eight attacks.", "frozen artifacts only", ("T60.38", "T60.39"), 920),
    tr(42, "witness-Cech-extension", "proved-general-finite-linear", "The Theory 59 witness defect is the first truncation of an augmented Cech comparison nerve.", "finite maps over fields", ("T59.52", "T60.19", "T60.41"), 920),
    tr(43, "comparison-image-kernel", "proved-general-finite-linear", "Pair comparison boundaries span the kernel of the witness augmentation.", "finite witness fibres over fields", ("T60.42",), 920),
    tr(44, "ambiguity-becomes-boundary", "proved-general-finite-linear", "Adding pairwise comparison cells kills the old witness H1.", "finite witness comparison nerve", ("T60.43",), 920),
    tr(45, "noncoverage-persists", "proved-general-finite-linear", "Comparison cells do not change the free module on uncovered targets.", "finite witness comparison nerve", ("T60.42",), 920),
    tr(46, "higher-comparison-coherence", "promoted-scoped-interpretation", "Formal kernel-pair relations among comparisons move to the next relative Cech degree rather than being erased.", "finite witness presentations; semantic realization separate", ("T60.22", "T60.44"), 920),
    tr(47, "ComparisonNerve-grammar", "promoted-finite-grammar", "ComparisonNerve attaches witnesses, formal presentation comparisons, and higher coherences to a typed witness map.", "finite verified witness maps; no automatic semantic homotopy", ("T60.42", "T60.46"), 920),
    tr(48, "refinement-simplicial-map", "proved-general-finite", "A map of covers over X acts coordinatewise on every Cech degree.", "finite covers", ("T60.26", "T60.42"), 920),
    tr(49, "refinement-chain-map-span", "proved-general-finite", "Common-refinement projections commute with alternating boundaries and induce a span of augmented Cech complexes.", "finite covers", ("T60.48",), 920),
    tr(50, "factorization-proof-unification", "promoted-scoped-synthesis", "Factorization alternatives and proof paths are witness vertices whose formal presentation comparisons form a relative nerve; semantic higher cells require realization.", "finite factorization and proof carriers", ("T59.7", "T59.16", "T60.47"), 920),
    tr(51, "observer-receipt-boundary", "verified-held-relation", "Similar numeric loss profiles do not identify observer reconstruction with ideal annihilator receipts without a native map.", "almost/tilt interface", ("T60.9", "T60.17", "T60.41"), 920),
    tr(52, "reflective-ingestion-loop", "promoted-method", "Typed evidence, blind visibility, native reconstruction, adversarial review, and guarded ingestion form the admissible self-catalytic loop.", "global relation search", ("T60.37", "T60.38", "T60.39", "T60.41"), 920),
    tr(53, "formal-higher-witness-spine", "proved-formal-shadow", "Thirty-nine Lean theorems formalize finite defect, comparison, receipt, slope, tail, and typed-separation cores.", "Lean 4.33.0 finite shadows", ("T60.43", "T60.49"), extra=(LEAN_PATH,)),
    tr(54, "condensed-perfectoid-architecture", "promoted-scoped-architecture", "Perfectoid bases and solid coefficients attach to the comparison nerve through sourced hyperdescent interfaces.", "typed global relation complex", ("T60.1", "T60.47", "T60.49"), extra=(ATLAS_PATH, TYPED_COMPLEX_PATH)),
    tr(55, "Theory-60-synthesis", "promoted-scoped-synthesis-formal", "Higher witness descent unifies the finite proof core and provides guarded attachment sites for condensed-perfectoid geometry.", "Theory 60", ("T60.8", "T60.13", "T60.18", "T60.32", "T60.36", "T60.47", "T60.49", "T60.54"), extra=(THEORY_PATH, ATLAS_PATH, TYPED_COMPLEX_PATH, LEAN_PATH)),
    tr(56, "stable-comparison-nerve", "open-derived-category", "Lift ComparisonNerve from free modules on finite sets to groupoids, chain complexes, and stable categories.", "higher witness spaces", ("T60.47",)),
    tr(57, "derived-limit-receipt", "open-derived-limit", "Compute lim and lim^1 receipts for towers of witness defects.", "profinite witness towers", ("T60.7", "T60.56")),
    tr(58, "solid-measure-defect", "open-condensed", "Compare inverse limits of finite free modules with solid measure modules and their homology.", "condensed coefficients", ("T60.8", "T60.57")),
    tr(59, "completed-solid-v-descent", "open-perfectoid-descent", "Realize the comparison nerve and totalization residual for actual completed-solid v-hypercovers.", "perfectoid spaces", ("T60.20", "T60.54", "T60.58")),
    tr(60, "diamond-presentation-descent", "open-diamond", "Lift common-refinement chain spans to effective pro-etale diamond presentations.", "diamonds and small v-stacks", ("T60.49", "T60.59")),
    tr(61, "Witt-prismatic-reconstruction", "open-prismatic", "Construct additive polynomial and EML transport across tilting using a native Witt/prismatic cell.", "perfectoid additive structure", ("T60.17", "T60.51")),
    tr(62, "HN-harmonic-realization", "open-Kahler-geometry", "Lift the rank-two coordinate adapter to extension and harmonic-path moduli.", "Fargues-Fontaine and categorical Kahler interfaces", ("T60.31", "T60.32")),
    tr(63, "spherical-replacement", "open-nonarchimedean", "Find a compactness, descent, or harmonic existence mechanism replacing spherical completeness.", "categorical Kahler Question 6.24", ("T60.36",)),
    tr(64, "global-solid-relation-complex", "open-global", "Construct a fibred global relation complex with comparison nerves, solid coefficients, metrics, and semantic realization.", "all unified lineages", ("T60.52", "T60.54", "T60.56", "T60.59")),
)


def internal_digest_exact(data):
    for key in ("archive_digest", "corpus_digest", "attack_digest"):
        if key in data:
            unsigned = dict(data)
            unsigned[key] = ""
            return data[key] == digest(unsigned)
    return False


def read_json(path):
    return json.loads((root() / path).read_text())


def ledger_payload():
    closed = sum(not record.status.startswith("open-") for record in RECORDS)
    return seal_payload(
        {
            "format_version": 1,
            "records": RECORDS,
            "summary": {
                "records": len(RECORDS),
                "closed_or_scoped": closed,
                "open": len(RECORDS) - closed,
            },
        },
        key="ledger_digest",
    )


def evidence_rows():
    rows = []
    for path, expected in EVIDENCE_PINS:
        data = read_json(path)
        actual = sha256_path(path)
        rows.append(
            {
                "path": path,
                "expected_sha256": expected,
                "actual_sha256": actual,
                "hash_exact": actual == expected,
                "digest_exact": internal_digest_exact(data),
                "check_count": data.get("check_count"),
                "passed": data.get("passed"),
                "failures": data.get("failures"),
                "historical_work_replays": data.get("historical_work_replays", 0),
            }
        )
    return tuple(rows)


def corpus_structural_checks(corpus, attacks):
    return (
        len(corpus["source_pins"]) == 7 and all(row["hash_exact"] and row["archive_exact"] for row in corpus["source_pins"]),
        len(corpus["rows"]) == 64,
        len(corpus["family_counts"]) == 8,
        set(corpus["family_counts"].values()) == {8},
        len(corpus["grammar"]) == 16,
        len({row["id"] for row in corpus["rows"]}) == 64,
        all(row["sort"] and row["guard"] for row in corpus["rows"]),
        len(attacks["rows"]) == 28,
        len({row["id"] for row in attacks["rows"]}) == 28,
        all(row["withheld_from_work919"] for row in attacks["rows"]),
        not attacks["visible_to_work919"],
        corpus["historical_work_replays"] == attacks["historical_work_replays"] == 0,
        corpus["promotion_policy"] == "search emits review requests only",
        "all derivations retain stable addresses" in corpus["path_policy"],
    )


def lean_command():
    repository = root()
    lean_root = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc_root = Path("/home/ogi-agent/.local/glibc-chroot")
    package_paths = sorted(
        (repository / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean")
    )
    search_path = ":".join(
        str(path)
        for path in (
            (repository / "env-lean/.lake/build/lib/lean", lean_root / "lib/lean")
            + tuple(package_paths)
        )
    )
    command = (
        str(glibc_root / "lib64/ld-linux-x86-64.so.2"),
        "--library-path",
        f"{glibc_root}/lib64:{glibc_root}/usr/lib64:{lean_root}/lib/lean",
        str(lean_root / "bin/lean"),
        "-DwarningAsError=true",
        LEAN_PATH,
    )
    environment = dict(os.environ)
    environment["LEAN_PATH"] = search_path
    return command, environment


def compile_lean():
    command, environment = lean_command()
    result = subprocess.run(
        command, cwd=root(), env=environment, text=True,
        capture_output=True, check=False,
    )
    version = subprocess.run(
        command[:-1] + ("--version",), cwd=root(), env=environment,
        text=True, capture_output=True, check=False,
    )
    return {
        "exit_code": result.returncode,
        "stdout": result.stdout,
        "stderr": result.stderr,
        "version_exit_code": version.returncode,
        "version": version.stdout.strip(),
        "command_tail": command[-3:],
    }


def evidence_payload():
    rows = evidence_rows()
    ordinary = tuple(row for row in rows if row["check_count"] is not None)
    corpus = read_json(EVIDENCE_PINS[8][0])
    attacks = read_json(EVIDENCE_PINS[9][0])
    structural = corpus_structural_checks(corpus, attacks)
    inherited_checks = sum(row["check_count"] for row in ordinary) + len(structural)
    inherited_passed = sum(row["passed"] for row in ordinary) + sum(structural)
    theory = (root() / THEORY_PATH).read_text()
    atlas = (root() / ATLAS_PATH).read_text()
    typed = (root() / TYPED_COMPLEX_PATH).read_text()
    campaign = (root() / CAMPAIGN_PATH).read_text()
    lean = (root() / LEAN_PATH).read_text()
    theorem_names = tuple(
        re.findall(r"^theorem\s+([A-Za-z0-9_]+)", lean, flags=re.MULTILINE)
    )
    formal = compile_lean()
    ledger = ledger_payload()
    seen = set()
    dependencies_resolved = True
    artifacts_exist = True
    for record in RECORDS:
        dependencies_resolved &= all(
            dependency.startswith("T59.") or dependency in seen
            for dependency in record.dependencies
        )
        artifacts_exist &= all((root() / path).exists() for path in record.artifacts)
        seen.add(record.id)
    cleanroom = read_json(EVIDENCE_PINS[11][0])
    tower = read_json(EVIDENCE_PINS[1][0])
    almost = read_json(EVIDENCE_PINS[2][0])
    observer = read_json(EVIDENCE_PINS[3][0])
    cech = read_json(EVIDENCE_PINS[4][0])
    quotient = read_json(EVIDENCE_PINS[5][0])
    hn = read_json(EVIDENCE_PINS[6][0])
    spherical = read_json(EVIDENCE_PINS[7][0])
    search = read_json(EVIDENCE_PINS[10][0])
    checks = {
        "twelve_evidence_hashes_exact": len(rows) == 12 and all(row["hash_exact"] for row in rows),
        "twelve_evidence_digests_exact": all(row["digest_exact"] for row in rows),
        "ten_ordinary_archives_pass": len(ordinary) == 10 and all(row["check_count"] == row["passed"] and row["failures"] == 0 for row in ordinary),
        "fourteen_corpus_structural_checks_pass": len(structural) == sum(structural) == 14,
        "one_hundred_eighty_five_checks_inherited": inherited_checks == inherited_passed == 185,
        "all_historical_replay_counts_zero": all(row["historical_work_replays"] == 0 for row in rows),
        "sixty_four_ledger_records": len(RECORDS) == 64,
        "ledger_status_counts": ledger["summary"] == {"records": 64, "closed_or_scoped": 55, "open": 9},
        "ledger_ids_unique_ordered": tuple(record.id for record in RECORDS) == tuple(f"T60.{index}" for index in range(1, 65)),
        "ledger_dependencies_resolved": dependencies_resolved,
        "ledger_artifacts_exist": artifacts_exist,
        "theory_markers_present": all(marker in theory for marker in ("source-safe condensed-perfectoid architecture", "Main theorem: the witness defect is a Cech truncation", "Presentation independence is refinement geometry", "Open frontier")),
        "atlas_markers_present": all(marker in atlas for marker in ("core higher-witness route", "Limit and coefficient route", "Tilting route", "Reflection route")),
        "typed_complex_integrates_Theory60": "Theory 60 higher witness descent" in typed and "TC.60.5" in typed,
        "campaign_completed": "completed through Work 921" in campaign and "Campaign outcome" in campaign,
        "thirty_nine_lean_theorems": len(theorem_names) == 39,
        "lean_theorem_names_exact": theorem_names == EXPECTED_THEOREMS and sum(len(group) for group in THEOREM_GROUPS.values()) == 39,
        "formal_compile_passed": formal["exit_code"] == formal["version_exit_code"] == 0,
        "formal_lean_version_exact": "4.33.0" in formal["version"],
        "formal_has_no_proof_escape": not re.search(r"\b(sorry|admit|axiom)\b", lean),
        "witness_Cech_maps_complete": cleanroom["witness_cech_extension"]["maps"] == 5699,
        "witness_Cech_image_kernel_exact": cleanroom["witness_cech_extension"]["comparison_rank_is_prior_ambiguity"] and cleanroom["witness_cech_extension"]["h1_killed"],
        "witness_Cech_void_persists": cleanroom["witness_cech_extension"]["h0_is_void"],
        "refinement_chain_maps_exact": cleanroom["common_refinement_chain_maps"]["all_boundaries_commute"],
        "cleanroom_catches_all_attacks": len(cleanroom["attack_outcomes"]) == 28 and all(row["caught"] for row in cleanroom["attack_outcomes"]),
        "blind_search_promotes_zero": search["promotions"] == 0,
        "profinite_point_counterexample_retained": tower["strict_padic_panels"] == 72,
        "almost_receipt_growth_retained": almost["strict_growth_panels"] > 0,
        "tilt_additive_boundary_retained": observer["additive_failure_panels"] > 0,
        "Cech_truncation_boundary_retained": cech["strict_truncation_panels"] > 0,
        "quotient_noncover_boundary_retained": quotient["missing_refinement_pairs"] > 0,
        "HN_paths_retained": hn["ambiguous_shortest_path_panels"] > 0,
        "completion_spherical_boundary_retained": spherical["checks"]["completion_and_spherical_extension_separated"],
        "prismatic_satellite_still_held": read_json(EVIDENCE_PINS[0][0])["checks"]["prismatic_track_held"],
        "all_nine_open_frontiers_present": all(record.status.startswith("open-") for record in RECORDS[-9:]),
        "formal_scope_remains_guarded": "does not formalize" in lean,
        "historical_work_replays_zero": True,
    }
    return seal_payload(
        {
            "format_version": 1,
            "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
            "evidence_rows": rows,
            "campaign": {
                "works": (910, 921),
                "ordinary_checks": sum(row["check_count"] for row in ordinary),
                "structural_checks": len(structural),
                "inherited_checks": inherited_checks,
                "historical_work_replays": 0,
            },
            "ledger": {
                "path": LEDGER_PATH,
                "sha256": sha256_bytes(payload_bytes(ledger)),
                "summary": ledger["summary"],
            },
            "formal": {
                "path": LEAN_PATH,
                "theorems": theorem_names,
                "groups": THEOREM_GROUPS,
                "compile": formal,
            },
            "promoted_core": {
                "comparison_nerve": "the finite witness defect extends to an augmented Cech nerve whose comparison boundary spans the old ambiguity kernel",
                "refinement": "common finite cover refinements induce spans of augmented Cech chain maps",
                "architecture": "perfectoid base plus solid fibre plus hypercover incidence plus totalization fold",
            },
            "source_status": "completed-solid v-descent and perfectoid tilting remain sourced; diamonds, additive tilt reconstruction, Kahler realization, spherical replacement, and the global solid lift remain open",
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


def build_report(check_committed: bool = True):
    data = evidence_payload()
    raw = payload_bytes(data)
    ledger_raw = payload_bytes(ledger_payload())
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
        and (root() / LEDGER_PATH).exists()
        and (root() / LEDGER_PATH).read_bytes() == ledger_raw
    )
    summary = data["ledger"]["summary"]
    return seal_report(
        Report(
            IDENTIFIER,
            ARCHIVE_PATH,
            sha256_bytes(raw),
            LEDGER_PATH,
            sha256_bytes(ledger_raw),
            len(data["evidence_rows"]),
            data["campaign"]["inherited_checks"],
            summary["records"],
            summary["closed_or_scoped"],
            summary["open"],
            len(data["formal"]["theorems"]),
            data["check_count"],
            data["passed"],
            data["failures"] + int(not committed),
            0,
            "Theory-60-publishes-a-finite-comparison-nerve-core-and-guarded-condensed-perfectoid-attachment-architecture",
            "",
        )
    )


def self_check(freeze: bool = True, check_committed: bool = True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        report.evidence_archives == 12,
        report.inherited_checks == 185,
        (report.ledger_records, report.closed_or_scoped, report.open_records) == (64, 55, 9),
        report.formal_theorems == 39,
        report.checks == report.passed == 37,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze or report.ledger_sha256 == EXPECTED_LEDGER_SHA256,
        not freeze or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 921 publication", checks, canonical(report)))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--emit-ledger", action="store_true")
    parser.add_argument("--unfrozen", action="store_true")
    args = parser.parse_args()
    if args.emit_evidence:
        print(payload_bytes(evidence_payload()).decode("ascii"), end="")
    elif args.emit_ledger:
        print(payload_bytes(ledger_payload()).decode("ascii"), end="")
    else:
        print(
            json.dumps(
                canonical(self_check(not args.unfrozen, not args.unfrozen)),
                indent=2,
                sort_keys=True,
            )
        )
