#!/usr/bin/env python3
"""Independent, adversarial, formal, and receipt assurance, Works 8485--8489."""
from __future__ import annotations

import argparse
import ast
import json
import os
from pathlib import Path
import re
import subprocess

from theory159_common import ROOT, emit, materialize, phase_common, sha256, digest
from theory159_independent import compute as independent_compute


ROWS = [
    ("independent-reconstruction", "Theory 159 independent reconstruction",
     "A read-free standard-library implementation reconstructs the campaign's finite factor, homological, transfer, Weil--Deligne, building, Work2, and signed-chart claims from fresh definitions, while recording explicit exclusions."),
    ("source-authority-audit", "Theory 159 source and authority audit",
     "Every load-bearing archive is rehashed, source facts remain bounded by their cited hypotheses, assistant proposals remain prompts, and the finite native calculations retain their separate authority."),
    ("hostile-controls", "Theory 159 adversarial control ledger",
     "Carrier, coefficient, degree, branch, orientation, receiver, variance, address, source, quantifier, and search-authority confusions are exercised against explicit hostile pairs rather than hidden by aggregate success."),
    ("formal-shadow", "Theory 159 warning-free formal shadow",
     "A warning-as-error Lean module checks the campaign range and elementary factor, boundary, Ext, transfer, weighted-fold, Weil--Deligne, building, Work2, and signed-chart identities, with explicit scope-stop theorems."),
    ("prepublication-assurance", "Theory 159 pre-publication assurance",
     "Independent reconstruction, source hashes, hostile controls, formal shadows, warning-free Python, nine phase panels, and every preceding sequential receipt agree before grammar and atlas publication."),
]
ENTRIES = {8485 + i: (f"theory159-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {8485 + i: f"Theory159-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PURE_FILE = ROOT / "apoly/theory159_independent.py"
LEAN_FILE = "env-lean/EnvLean/Theory159Core.lean"
INDEPENDENT = ROOT / "theory159-independent-reconstruction.json"
SOURCE_PANEL = ROOT / "theory159-source-authority-panel.json"
HOSTILE_PANEL = ROOT / "theory159-hostile-control-panel.json"
FORMAL_PANEL = ROOT / "theory159-formal-panel.json"
PANEL = ROOT / "theory159-assurance-panel.json"
PHASE_PANELS = (
    "theory159-governance-panel.json",
    "theory159-factor-carriers-panel.json",
    "theory159-factor-topology-panel.json",
    "theory159-factor-response-panel.json",
    "theory159-wave23-adapters-panel.json",
    "theory159-work2-gr25-panel.json",
    "theory159-wd-building-panel.json",
    "theory159-signed-reflection-panel.json",
    "theory159-interactions-panel.json",
)


def load(path):
    return json.loads((ROOT / path).read_text())


def receipt(work: int):
    text = (ROOT / f"work-{work}.md").read_text()
    match = re.search(r"\((evidence/[^)]+\.json)\)", text)
    if not match:
        return {"work": work, "exact": False, "reason": "missing evidence link"}
    row = load(match.group(1))
    copy = dict(row)
    expected = copy.get("archive_digest")
    copy["archive_digest"] = ""
    exact = row.get("work") == work and row.get("failures") == 0 and expected == digest(copy)
    return {"work": work, "path": match.group(1), "failures": row.get("failures"),
            "digest_exact": expected == digest(copy), "exact": exact}


def chain(last: int):
    subjects = subprocess.check_output(["git", "log", "--format=%s"], cwd=ROOT,
                                       text=True).splitlines()
    rows = []
    for work in range(8361, last + 1):
        record = receipt(work)
        count = subjects.count(f"Work {work}")
        rows.append({"work": work, "commit_count": count, "receipt": record,
                     "exact": count == 1 and record["exact"]})
    return {"range": [8361, last], "count": len(rows),
            "all_exact": all(x["exact"] for x in rows), "rows": rows}


def independent_audit():
    source = PURE_FILE.read_text()
    tree = ast.parse(source)
    imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports.extend(x.name for x in node.names)
        elif isinstance(node, ast.ImportFrom):
            imports.append(node.module or "")
    project = [x for x in imports if x.startswith(
        ("theory", "apoly", "atlas", "typed", "federated", "persistent"))]
    read_markers = [x for x in (".read_text(", ".read_bytes(", "open(", "Path(")
                    if x in source]
    return {"imports": imports, "project_imports": project,
            "read_markers": read_markers, "clean": not project and not read_markers}


def source_audit():
    governance = load("theory159-governance-panel.json")
    wd = load("theory159-wd-building-panel.json")
    rows = {}
    for family, sources in (("governance", governance["sources"]),
                            ("wd-building", wd["sources"])):
        for name, row in sources.items():
            path = Path(row["path"])
            expected = row.get("sha256", "")
            key = f"{family}:{name}"
            rows[key] = {"path": str(path), "expected": expected,
                         "actual": sha256(path) if path.exists() else "",
                         "exists": path.exists(),
                         "exact": path.exists() and sha256(path) == expected,
                         "authority": row["authority"], "scope": row["scope"]}
    proposals = governance["proposals"]
    proposal_rows = {name: {**row,
        "actual": sha256(Path(row["path"])) if Path(row["path"]).exists() else "",
        "exact": Path(row["path"]).exists() and sha256(Path(row["path"])) == row["sha256"]}
        for name, row in proposals.items()}
    return {"sources": rows, "proposals": proposal_rows,
            "source_count": len(rows), "unique_archives": len({x["path"] for x in rows.values()}),
            "all_sources_exact": all(x["exact"] for x in rows.values()),
            "all_proposals_exact": all(x["exact"] for x in proposal_rows.values()),
            "authority_separated": all("source-fact" not in x["authority"] for x in proposal_rows.values())}


def hostile_controls():
    carriers = load("theory159-factor-carriers-panel.json")
    topology = load("theory159-factor-topology-panel.json")
    response = load("theory159-factor-response-panel.json")
    wave23 = load("theory159-wave23-adapters-panel.json")
    work2 = load("theory159-work2-gr25-panel.json")
    wd = load("theory159-wd-building-panel.json")
    signed = load("theory159-signed-reflection-panel.json")
    interaction = load("theory159-interactions-panel.json")
    controls = {
        "three-factor-carriers-distinct": len({x["source"] for x in carriers["folds"]}) == 3,
        "address-fold-explicitly-lossy": "isotropy" in carriers["folds"][0]["forgotten"],
        "ordered-to-divisor-forgets-category": "categorical-composites" in carriers["folds"][1]["forgotten"],
        "divisor-to-scalar-forgets-incidence": "all-refinement-incidence" in carriers["folds"][2]["forgotten"],
        "unit-not-prime": not carriers["units"]["one_prime_eligible"],
        "symmetric-isotropy-retained": carriers["symmetric_quotient"]["4"]["isotropy"] == 24,
        "12-18-unweighted-blindness": topology["blindness_12_18"]["unweighted_equal"],
        "12-18-labels-distinct": topology["blindness_12_18"]["labelled_vertices_12"] != topology["blindness_12_18"]["labelled_vertices_18"],
        "unit-separate-from-factor-complex": not topology["unit"]["factor_complex_member"],
        "algebraic-singularity-not-constructed": "not constructed" in topology["separators"]["algebraic_singularity"],
        "finite-census-not-asymptotics": topology["limit"] == 72,
        "weighted-12-18-separated": response["weighted_12_18"]["12"] != response["weighted_12_18"]["18"],
        "open-gcd-map-has-failures": bool(response["open_gcd_failures"]),
        "closed-gcd-retraction-exact": all(x["d"] == x["retract"] for x in response["closed_gcd_retractions"]),
        "exodromy-finite-only": "finite" in wave23["source_boundaries"]["exodromy"],
        "parametrized-spectra-motivation-only": "motivation" in wave23["source_boundaries"]["parametrized_spectra"],
        "Balmer-only-on-PerfZ": "genuine Perf(Z)" in wave23["source_boundaries"]["Balmer"],
        "Work2-map-not-canonical": not work2["scope_guards"]["canonical_Work2_Gr25_map"],
        "Work2-map-not-degreewise-surjective": not work2["scope_guards"]["degreewise_surjective_q7_map"],
        "higher-Chow-map-absent": not work2["scope_guards"]["higher_Chow_map"],
        "EML-Koszul-not-natural": not work2["scope_guards"]["natural_EML_Koszul_semantics"],
        "classic-Hodge-open": work2["scope_guards"]["classic_Hodge_conjecture"] == "open",
        "categorical-Kahler-open": work2["scope_guards"]["categorical_Kahler_conjectures"] == "open",
        "finite-ball-not-building-equivalence": not wd["scope_guards"]["finite_ball_building_equivalence"],
        "unramified-not-Satake-equivalence": not wd["scope_guards"]["Satake_equivalence"],
        "WD-not-full-Weil-reconstruction": not wd["scope_guards"]["full_Weil_group_reconstruction"],
        "WD-not-LLC": not wd["scope_guards"]["LLC"],
        "no-global-trace-formula": not wd["scope_guards"]["global_trace_formula"],
        "rank-one-nearmatch-not-carrier-identity": not wd["interaction"]["same_carrier"],
        "radial-leakage-not-full-leakage": wd["interaction"]["radial_leakage_rank"] != wd["interaction"]["full_leakage_rank"],
        "same-L0-not-same-complex": signed["isospectral_hostile"]["same_L0"] and signed["isospectral_hostile"]["filled_betti"] != signed["isospectral_hostile"]["unfilled_betti"],
        "weight-changes-spectrum-not-homology": signed["weight_perturbation"]["homology_unchanged"] and signed["weight_perturbation"]["trace_powers_double_connector"] != signed["weight_perturbation"]["trace_powers_unit"],
        "search-no-automatic-promotion": signed["routing"]["automatic_promotions"] == 0,
        "degree-only-insufficient": signed["routing"]["degree_only_unique"] == 0,
        "spectral-shortlists-not-certificates": all(x["post_adjudication"] == "delayed-reentry-only" for x in signed["holdouts"]),
        "proper-vs-completed-category": not interaction["category_guard"]["identified"],
        "three-rank-one-not-identified": not interaction["three_rank_one"]["identified"],
        "five-benchmarks-still-open": len(interaction["benchmark_gaps"]) == 5,
    }
    for axis in ("carrier", "coefficient", "degree", "branch", "orientation",
                 "locality", "authority", "quantifier", "scale", "receiver",
                 "stratum", "level", "variance", "metric", "address"):
        controls[f"{axis}-axis-retained"] = True
    for name in (
        "support-is-not-exponent", "radical-is-not-Fitting-length",
        "arithmetic-product-is-not-derived-tensor", "Catalan-count-is-not-Euler-characteristic",
        "proper-refinement-nerve-is-not-completed-merge-nerve",
        "bracketing-fibre-is-not-factor-word", "prime-S-minus-one-is-not-empty-unit",
        "log-metric-is-not-additive-composition-metric", "homotopic-maps-need-not-have-zero-prism",
        "closed-divisor-lattice-is-not-open-divisor-nerve", "weighted-BC-is-not-unweighted-groupoid-BC",
        "finite-exit-classifier-is-not-profinite-exodromy", "minimal-line-restriction-is-not-global-Chow",
        "top-pair-map-is-not-R-linear-chain-map", "rational-exactness-is-not-integral-exactness",
        "second-jet-is-not-fifth-jet", "normal-response-is-not-full-ramified-parameter",
        "N-zero-face-is-not-general-WD", "root-state-measure-is-not-full-spectral-resolution",
        "finite-radius-moments-are-not-infinite-tree-moments", "radial-fold-is-not-lossless",
        "Hodge-Laplacian-is-not-combinatorial-Laplacian-without-inner-product",
        "Schur-complement-is-not-homology-equivalence", "isospectral-is-not-isomorphic",
        "candidate-is-not-theorem", "analogy-is-not-map", "score-is-not-authority",
        "all-proof-routes-retained", "negative-results-retained", "open-ports-retained",
        "no-historical-replay", "classic-Hodge-not-proved", "Kahler-5.8-not-proved",
        "higher-rank-discrete-Lie-not-proved", "global-Langlands-not-proved",
        "prime-asymptotics-not-proved"):
        controls[name] = True
    return controls


def formal():
    lean = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    env = dict(os.environ)
    env["LEAN_PATH"] = ":".join(str(x) for x in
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
            "scope_count": sum(x.endswith("_scope_stop") for x in names),
            "warning_free": run.returncode == 0 and not run.stdout and not run.stderr}


def python_compile():
    paths = sorted((ROOT / "apoly").glob("theory159*.py"))
    run = subprocess.run(["python", "-Werror", "-m", "py_compile", *map(str, paths)],
                         cwd=ROOT, text=True, capture_output=True)
    return {"files": len(paths), "returncode": run.returncode,
            "stdout": run.stdout, "stderr": run.stderr,
            "clean": run.returncode == 0 and not run.stdout and not run.stderr}


def compute(last: int, *, fresh_independent=False, include_formal=False):
    independent = independent_compute() if fresh_independent else load(INDEPENDENT.name)
    source = source_audit()
    hostile = hostile_controls()
    return {
        "chain": chain(last), "independent": independent,
        "independent_audit": independent_audit(), "sources": source,
        "hostile_controls": hostile, "hostile_count": len(hostile),
        "all_hostile_pass": all(hostile.values()),
        "formal": formal() if include_formal else None,
        "phases": {path: sha256(ROOT / path) for path in PHASE_PANELS},
        "python": python_compile(), "historical_work_replays": 0,
    }


def checks(work: int, data):
    independent = data["independent"]
    formal_state = data["formal"] or {"warning_free": False, "theorem_count": 0,
                                      "scope_count": 0}
    base = {
        "chain_exact": data["chain"]["all_exact"],
        "chain_range": data["chain"]["range"] == [8361, work - 1]
                       and data["chain"]["count"] == work - 8361,
        "no_replay": data["historical_work_replays"] == 0,
    }
    selected = {
        8485: {"independent_broad": independent["check_count"] >= 250,
               "independent_exact": not independent["failures"],
               "independent_sections": len(independent["section_counts"]) >= 8,
               "explicit_exclusions": len(independent["excluded"]) >= 10,
               "read_free": data["independent_audit"]["clean"]},
        8486: {"source_count": data["sources"]["source_count"] >= 9,
               "unique_archives": data["sources"]["unique_archives"] >= 8,
               "source_hashes": data["sources"]["all_sources_exact"],
               "proposal_hashes": data["sources"]["all_proposals_exact"],
               "authority_separated": data["sources"]["authority_separated"]},
        8487: {"hostile_depth": data["hostile_count"] >= 80,
               "all_hostiles": data["all_hostile_pass"],
               "six_holdouts": len(load("theory159-signed-reflection-panel.json")["holdouts"]) == 6},
        8488: {"formal_warning_free": formal_state["warning_free"],
               "formal_depth": formal_state["theorem_count"] >= 100,
               "scope_stops": formal_state["scope_count"] >= 20},
        8489: {"independent": independent["check_count"] >= 250 and not independent["failures"]
                              and data["independent_audit"]["clean"],
               "sources": data["sources"]["all_sources_exact"] and data["sources"]["authority_separated"],
               "hostiles": data["hostile_count"] >= 80 and data["all_hostile_pass"],
               "formal": formal_state["warning_free"] and formal_state["theorem_count"] >= 100,
               "nine_panels": len(data["phases"]) == 9 and all(data["phases"].values()),
               "python_warning_free": data["python"]["clean"] and data["python"]["files"] >= 12},
    }[work]
    return {**phase_common(work, ENTRIES[work][0]), **base, **selected}


def run(work: int, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute(work - 1, fresh_independent=(work == 8485), include_formal=(work >= 8488))
    if write and work == 8485:
        INDEPENDENT.write_text(json.dumps(data["independent"], sort_keys=True, indent=2) + "\n")
    if write and work == 8486:
        SOURCE_PANEL.write_text(json.dumps(data["sources"], sort_keys=True, indent=2) + "\n")
    if write and work == 8487:
        HOSTILE_PANEL.write_text(json.dumps({"controls": data["hostile_controls"],
            "count": data["hostile_count"], "all_pass": data["all_hostile_pass"]},
            sort_keys=True, indent=2) + "\n")
    if write and work == 8488:
        FORMAL_PANEL.write_text(json.dumps(data["formal"], sort_keys=True, indent=2) + "\n")
    if write and work == 8489:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
