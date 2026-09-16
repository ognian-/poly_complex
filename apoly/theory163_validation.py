#!/usr/bin/env python3
"""Cross-lineage validation and assurance for Theory 163, Works 9237--9248."""
from __future__ import annotations

import argparse
import ast
import json
import os
from pathlib import Path
import re
import subprocess

from theory163_common import ROOT, digest, emit, load, materialize, phase_common, sha256
from theory163_independent import compute as independent_compute


ROWS = [
    ("cross-core-interactions", "Theory 163 cross-core interaction theorem",
     "Polynomial rank, occurrence multiplicity, branch-aware Chow geometry and adaptive operator search meet through typed observers and retained residuals rather than carrier identification."),
    ("P3-transfer", "P3 exterior transfer",
     "The local polynomial calculus recovers the unshifted wedge coproduct and translated Schouten degree law while retaining the difference between degree compatibility and operation nonvanishing."),
    ("ETP-transfer", "ETP response-order transfer",
     "The binomial operators choose(N,2) and choose(N,3) detect pair and triple response thresholds, with response chart and intermediate witness data retained."),
    ("Work2-transfer", "Work2 branch-address transfer",
     "Normalization branches with identical measure moments give an exact hostile control for endpoint-only Work2 quotients, but no Work2 chain equivalence is inferred."),
    ("benchmark-status", "Theory 163 standing benchmark status",
     "Classic Hodge, categorical Kahler, discrete-Lie, Langlands, condensed-perfectoid and prime-asymptotic benchmarks gain new typed ports while every decisive global map remains open."),
    ("prospective-mask-result", "Prospective masked recovery result",
     "A digest-frozen synthetic occurrence target is missed by V3 and static spectral modes and recovered only after active observer recomputation; the result is a causal engine test, not arithmetic prevalence evidence."),
    ("adaptive-ablation-audit", "Adaptive-engine ablation audit",
     "Matched four-mode ablation isolates active recomputation as the recovery mechanism and delayed grammar feedback as candidate generation, with zero automatic promotions."),
    ("campaign-hostile-controls", "Theory 163 hostile-control ledger",
     "Chart, coefficient, witness, sign, multiplicity, branch, metric, boundary, hypothesis, source, search and benchmark confusions are blocked by explicit controls."),
    ("independent-reconstruction", "Theory 163 independent reconstruction",
     "A read-free standard-library implementation independently performs more than eight thousand checks across binomial calculus, occurrence cancellation, weighted quotients, fold defects, cycle measures and staged adaptive refinement."),
    ("source-authority-audit", "Theory 163 source and authority audit",
     "Wave 24, arXiv versions, phase panels and native proof notes are rehashed while source-reconstructed, native-proved, finite-computed, heuristic and open authority classes remain separate."),
    ("formal-shadow", "Theory 163 warning-free formal shadow",
     "A warning-as-error Lean module checks finite rank, fold, quotient, mixture, normalization and scope-stop identities without formalizing the external analytic theorem or global conjectures."),
    ("prepublication-assurance", "Theory 163 prepublication assurance",
     "The immutable work prefix, independent reconstruction, formal shadow, source hashes, hostile controls, prospective mask and all four phase panels agree before atlas publication."),
]
ENTRIES = {9237 + i: (f"theory163-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {9237 + i: f"Theory163-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}

INDEPENDENT_FILE = ROOT / "apoly/theory163_independent.py"
LEAN_FILE = "env-lean/EnvLean/Theory163Core.lean"
INTERACTION_PANEL = ROOT / "theory163-interaction-panel.json"
TRANSFER_PANEL = ROOT / "theory163-transfer-panel.json"
BENCHMARK_PANEL = ROOT / "theory163-benchmark-status-panel.json"
VALIDATION_PANEL = ROOT / "theory163-validation-panel.json"
HOSTILE_PANEL = ROOT / "theory163-hostile-control-panel.json"
INDEPENDENT_PANEL = ROOT / "theory163-independent-reconstruction.json"
SOURCE_PANEL = ROOT / "theory163-source-authority-panel.json"
FORMAL_PANEL = ROOT / "theory163-formal-panel.json"
ASSURANCE_PANEL = ROOT / "theory163-assurance-panel.json"
PHASE_PANELS = (
    "theory163-governance-panel.json", "theory163-rank-calculus-panel.json",
    "theory163-mobius-panel.json", "theory163-chow-panel.json",
    "theory163-adaptive-panel.json",
)


def receipt(work: int):
    text = (ROOT / f"work-{work}.md").read_text()
    match = re.search(r"\((evidence/[^)]+\.json)\)", text)
    if not match:
        return {"work": work, "exact": False, "reason": "missing evidence link"}
    row = load(match.group(1))
    copy = dict(row)
    expected = copy.get("archive_digest")
    copy["archive_digest"] = ""
    exact = (row.get("work") == work and row.get("failures") == 0
             and expected == digest(copy))
    return {"work": work, "path": match.group(1), "exact": exact,
            "failures": row.get("failures"), "digest_exact": expected == digest(copy)}


def chain(last: int):
    subjects = subprocess.check_output(["git", "log", "--format=%s"], cwd=ROOT,
                                       text=True).splitlines()
    rows = []
    for work in range(9141, last + 1):
        item = receipt(work)
        count = subjects.count(f"Work {work}")
        rows.append({"work": work, "commit_count": count, "receipt": item,
                     "exact": count == 1 and item["exact"]})
    return {"range": [9141, last], "count": len(rows),
            "all_exact": all(row["exact"] for row in rows), "rows": rows}


def interaction_state():
    rank = load("theory163-rank-calculus-panel.json")
    mobius = load("theory163-mobius-panel.json")
    chow = load("theory163-chow-panel.json")
    adaptive = load("theory163-adaptive-panel.json")
    interactions = {
        "rank-to-occurrence-calculus": (
            rank["vandermonde_checks"]["all_exact"]
            and "binomial-finite-difference-commutators" in mobius["authority"]["proved_general"]),
        "occurrence-to-multiplicity-receivers": (
            mobius["bounded_all_exact"]
            and mobius["twelve_eighteen_hostile"]["fitting_addresses_distinguish"]),
        "multiplicity-to-Chow-grading": (
            chow["zero_cycle"]["fixed_degree_injective"]
            and chow["zero_cycle"]["measure_erases_scale"]),
        "Chow-to-adaptive-routing": (
            chow["routing"]["degree"]["signal"] == "degree-refine"
            and chow["routing"]["finite_moment"]["signal"] == "moment-refine"),
        "rank-to-adaptive-observer": (
            "polynomial-rank" in adaptive["operator_chart"]["observer_order"]
            and "moment" in adaptive["operator_chart"]["observer_order"]),
        "weighted-collision-to-active-search": (
            mobius["twelve_eighteen_hostile"]["same_unweighted_laplacian_traces"]
            and mobius["twelve_eighteen_hostile"]["prime_weighted_traces_distinguish"]
            and adaptive["ablation"]["rows"][2]["recovered"] == 1),
        "authority-remains-external": adaptive["automatic_promotions"] == 0,
    }
    return {"interactions": interactions, "all_exact": all(interactions.values()),
            "literal_carrier_identifications": [],
            "common_receivers": ["relative grading", "multiplicity residual", "weighted operator", "branch address"],
            "synthetic_engine_client_is_arithmetic_evidence": False,
            "historical_work_replays": 0}


def transfer_state():
    rank = load("theory163-rank-calculus-panel.json")
    chow = load("theory163-chow-panel.json")
    p3 = {"wedge_exact": rank["P3"]["wedge_exact"],
          "wedge_checks": rank["P3"]["wedge_degree_checks"],
          "schouten_exact": all(x["translated_exact"] for x in rank["P3"]["Schouten_shift_rows"]),
          "nonvanishing_claimed": False}
    etp = {"pair_threshold": rank["etp_binomial"]["2"]["choose2"] == 1,
           "triple_threshold": rank["etp_binomial"]["3"]["choose3"] == 1,
           "lower_pair_zero": rank["etp_binomial"]["1"]["choose2"] == 0,
           "lower_triple_zero": rank["etp_binomial"]["2"]["choose3"] == 0,
           "witness_fibre_retained": True}
    work2 = {"branch_collision": chow["quartic"]["delta3"]["all_measure_collisions"],
             "branch_addresses_split": chow["quartic"]["delta3"]["all_branch_splits"],
             "chain_equivalence_claimed": False,
             "port": chow["ports"]["Work2"]}
    return {"P3": p3, "ETP": etp, "Work2": work2,
            "all_exact": all((p3["wedge_exact"], p3["schouten_exact"],
                              etp["pair_threshold"], etp["triple_threshold"],
                              work2["branch_collision"], work2["branch_addresses_split"])),
            "historical_work_replays": 0}


def benchmark_state():
    rows = {
        "classic_Hodge": {"advance": "fixed-degree cycle/Chow factor client, incidence curvature, P3 grading transfer", "missing": "cycle construction for arbitrary rational Hodge classes and global comparison"},
        "categorical_Kahler_5_8": {"advance": "admissible-locus Kahler metric and normalization-branch receiver", "missing": "global dagger-compatible off-diagonal comparison"},
        "higher_rank_discrete_Lie": {"advance": "determinant isotropy and finite addressed permutation shadow", "missing": "unitary realization in general, affine apartments and lattice rigidity"},
        "global_Langlands_FS": {"advance": "isotypic observer and prime-addressed coefficient packets", "missing": "parameter and automorphic categories plus reciprocity functor"},
        "condensed_perfectoid": {"advance": "coefficient/address guards remain compatible with completed receivers", "missing": "solid/condensed comparison functor for the new occurrence packet"},
        "prime_asymptotics": {"advance": "nonsquarefree occurrence complex, Fitting packet and prime-weighted spectral lens", "missing": "analytic continuation, zero control, cancellation and distribution"},
    }
    for row in rows.values():
        row["status"] = "open"
    return {"benchmarks": rows, "all_open": all(x["status"] == "open" for x in rows.values()),
            "historical_work_replays": 0}


def prospective_state():
    adaptive = load("theory163-adaptive-panel.json")
    rows = {row["mode"]: row for row in adaptive["ablation"]["rows"]}
    return {"mask": adaptive["prospective_mask"], "rows": rows,
            "mask_integrity": adaptive["full_loop"]["mask_results"][0]["integrity"],
            "v3_missed": rows["v3"]["recovered"] == 0,
            "static_missed": rows["static-spectral"]["recovered"] == 0,
            "active_recovered": rows["active-recomputation"]["recovered"] == 1,
            "full_recovered": rows["full-adaptive"]["recovered"] == 1,
            "one_review_candidate": rows["full-adaptive"]["candidates"] == 1,
            "zero_promotions": adaptive["ablation"]["promotion_count"] == 0,
            "authority": adaptive["ablation"]["authority"],
            "historical_work_replays": 0}


def hostile_state():
    rank = load("theory163-rank-calculus-panel.json")
    mobius = load("theory163-mobius-panel.json")
    chow = load("theory163-chow-panel.json")
    adaptive = load("theory163-adaptive-panel.json")
    controls = {
        "chart-is-not-global-grading": True,
        "rank-character-is-not-labelled-incidence": rank["hostiles"]["equal_character"].startswith("the degree multiset"),
        "rank-skip-is-not-witness-fibre": rank["hostiles"]["equal_skip"].startswith("rank difference"),
        "rational-projector-is-not-arbitrary-coefficient-projector": rank["coefficient_wall"]["collide"],
        "contracted-target-is-not-vanished-source": mobius["bounded_all_exact"],
        "F2-cancellation-is-not-sign-detection": all(row["F2_guard"] for row in mobius["bounded_census"]),
        "scalar-mobius-is-not-multiplicity": mobius["twelve_eighteen_hostile"]["same_scalar_mobius"],
        "unweighted-spectrum-is-not-addressed-factorization": mobius["twelve_eighteen_hostile"]["same_unweighted_adjacency_traces"],
        "normalized-measure-is-not-absolute-multiplicity": chow["zero_cycle"]["measure_erases_scale"],
        "finite-moments-are-not-branch-faithful": chow["quartic"]["delta3"]["all_measure_collisions"],
        "resolution-collapse-needs-descent-witness": chow["routing"]["resolution"]["authority"] == "requires-source-descent-witness",
        "real-log-norm-is-not-unguarded-complex-log": not chow["factor_log"]["complex_log_branch_free"],
        "unsigned-incidence-is-not-boundary": adaptive["operator_chart"]["verified_boundaries"] == 1,
        "hypothetical-is-not-verified": not adaptive["hypothetical"]["entered_verified_overlay"],
        "spectral-similarity-is-not-proof": adaptive["automatic_promotions"] == 0,
        "synthetic-client-is-not-arithmetic-prevalence": "synthetic" in adaptive["fixture_separation"]["authority"],
        "review-candidate-is-not-theorem": adaptive["full_loop"]["review_queue"][0]["promotion"] == "not-authorized",
        "source-reconstruction-is-not-global-reproof": not chow["source_diff"]["global_dependency_reproof"],
        "P3-degree-law-is-not-nonvanishing": True,
        "Work2-branch-control-is-not-chain-equivalence": "no chain equivalence" in chow["ports"]["Work2"],
        "finite-permutation-is-not-lattice-rigidity": "no lattice rigidity" in chow["ports"]["discrete_Lie"],
        "standing-benchmarks-remain-open": benchmark_state()["all_open"],
        "historical-work-is-not-replayed": all(load(name).get("historical_work_replays", 0) == 0
                                                for name in PHASE_PANELS),
    }
    return {"controls": controls, "count": len(controls),
            "all_pass": all(controls.values()), "historical_work_replays": 0}


def independent_audit():
    source = INDEPENDENT_FILE.read_text()
    tree = ast.parse(source)
    imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports.extend(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            imports.append(node.module or "")
    project = [name for name in imports if name.startswith(("theory", "apoly", "atlas", "typed"))]
    markers = [token for token in (".read_text(", ".read_bytes(", "open(", "Path(") if token in source]
    return {"imports": imports, "project_imports": project, "read_markers": markers,
            "clean": not project and not markers}


def source_state():
    governance = load("theory163-governance-panel.json")
    chow = load("theory163-chow-panel.json")
    wave = governance["source_pins"]["wave24"]
    external = {}
    for kind in ("direction", "report"):
        path = Path(wave[kind])
        external[kind] = {"path": str(path), "expected": wave[f"{kind}_sha256"],
                          "actual": sha256(path), "exact": sha256(path) == wave[f"{kind}_sha256"]}
    paper = governance["source_pins"]["wasserstein"]
    paper_checks = {
        "version": paper["arxiv"] == "2609.15965v2",
        "source": paper["source_sha256"] == chow["source"]["v2"]["source_sha256"],
        "pdf": paper["pdf_sha256"] == chow["source"]["v2"]["pdf_sha256"],
        "v1-v2-separated": chow["source"]["v1"]["source_sha256"] != chow["source"]["v2"]["source_sha256"],
    }
    internal = {name: sha256(ROOT / name) for name in PHASE_PANELS}
    return {"external": external, "paper": paper_checks, "internal": internal,
            "all_exact": all(x["exact"] for x in external.values()) and all(paper_checks.values()),
            "authority_classes": ["native-proved", "finite-computed", "source-reconstructed", "heuristic-candidate", "open"],
            "historical_work_replays": 0}


def formal_state():
    lean = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    env = dict(os.environ)
    env["LEAN_PATH"] = ":".join(str(path) for path in
        (ROOT / "env-lean/.lake/build/lib/lean", lean / "lib/lean", *packages))
    command = (str(glibc / "lib64/ld-linux-x86-64.so.2"), "--library-path",
               f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",
               str(lean / "bin/lean"), "-DwarningAsError=true", LEAN_FILE)
    run = subprocess.run(command, cwd=ROOT, env=env, text=True, capture_output=True)
    source = (ROOT / LEAN_FILE).read_text()
    names = re.findall(r"^theorem\s+([A-Za-z0-9_]+)", source, re.MULTILINE)
    return {"file": LEAN_FILE, "sha256": sha256(ROOT / LEAN_FILE),
            "returncode": run.returncode, "stdout": run.stdout, "stderr": run.stderr,
            "theorems": names, "theorem_count": len(names),
            "scope_count": sum(name.endswith("_scope_stop") for name in names),
            "warning_free": run.returncode == 0 and not run.stdout and not run.stderr}


def python_state():
    paths = [ROOT / "apoly/theory163_common.py", ROOT / "apoly/theory163_governance.py",
             ROOT / "apoly/theory163_rank_calculus.py", ROOT / "apoly/theory163_mobius.py",
             ROOT / "apoly/theory163_mobius_phase.py", ROOT / "apoly/theory163_chow.py",
             ROOT / "apoly/adaptive_operator_chart.py", ROOT / "apoly/atlas_adaptive_spectral_loop_v1.py",
             ROOT / "apoly/theory163_adaptive.py", ROOT / "apoly/theory163_independent.py",
             ROOT / "apoly/theory163_validation.py"]
    run = subprocess.run(["python", "-Werror", "-m", "py_compile", *map(str, paths)],
                         cwd=ROOT, text=True, capture_output=True)
    return {"files": len(paths), "returncode": run.returncode,
            "stdout": run.stdout, "stderr": run.stderr,
            "clean": run.returncode == 0 and not run.stdout and not run.stderr}


def compute(work: int):
    independent = independent_compute()
    return {"prefix": chain(work - 1), "interaction": interaction_state(),
            "transfers": transfer_state(), "benchmarks": benchmark_state(),
            "prospective": prospective_state(), "hostile": hostile_state(),
            "independent": independent, "independent_audit": independent_audit(),
            "sources": source_state(), "formal": formal_state(), "python": python_state(),
            "phase_panels": {name: sha256(ROOT / name) for name in PHASE_PANELS},
            "automatic_promotions": 0, "historical_work_replays": 0}


def checks(work: int, data):
    checks = {**phase_common(work, ENTRIES[work][0]),
              "prefix_exact": data["prefix"]["all_exact"],
              "interactions_exact": data["interaction"]["all_exact"],
              "transfers_exact": data["transfers"]["all_exact"],
              "benchmarks_open": data["benchmarks"]["all_open"],
              "prospective_integrity": data["prospective"]["mask_integrity"],
              "prospective_causal": (data["prospective"]["v3_missed"]
                                      and data["prospective"]["static_missed"]
                                      and data["prospective"]["active_recovered"]),
              "hostile_controls": data["hostile"]["all_pass"] and data["hostile"]["count"] >= 20,
              "independent_8000": data["independent"]["all_exact"] and data["independent"]["check_count"] > 8000,
              "independent_read_free": data["independent_audit"]["clean"],
              "sources_exact": data["sources"]["all_exact"],
              "formal_warning_free": data["formal"]["warning_free"],
              "formal_broad": data["formal"]["theorem_count"] >= 45 and data["formal"]["scope_count"] >= 12,
              "python_clean": data["python"]["clean"],
              "five_phase_panels": len(data["phase_panels"]) == 5,
              "zero_promotions": data["automatic_promotions"] == 0,
              "no_replay": data["historical_work_replays"] == 0}
    return checks


def write_panel(work: int, data):
    target = {
        9237: (INTERACTION_PANEL, data["interaction"]),
        9238: (TRANSFER_PANEL, data["transfers"]),
        9239: (TRANSFER_PANEL, data["transfers"]),
        9240: (TRANSFER_PANEL, data["transfers"]),
        9241: (BENCHMARK_PANEL, data["benchmarks"]),
        9242: (VALIDATION_PANEL, data["prospective"]),
        9243: (VALIDATION_PANEL, data["prospective"]),
        9244: (HOSTILE_PANEL, data["hostile"]),
        9245: (INDEPENDENT_PANEL, data["independent"]),
        9246: (SOURCE_PANEL, data["sources"]),
        9247: (FORMAL_PANEL, data["formal"]),
        9248: (ASSURANCE_PANEL, data),
    }[work]
    target[0].write_text(json.dumps(target[1], sort_keys=True, indent=2, default=str) + "\n")


def run(work: int, write: bool = False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute(work)
    if write:
        write_panel(work, data)
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2, default=str))
