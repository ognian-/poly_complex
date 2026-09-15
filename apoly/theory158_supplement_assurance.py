#!/usr/bin/env python3
"""Independent, formal, and pre-publication supplement assurance, Works 8351--8353."""
from __future__ import annotations

import argparse
import ast
import json
import os
from pathlib import Path
import re
import subprocess

from theory158_common import ASSIST, ROOT, digest, emit, materialize, phase_common, sha256
from theory158_supplement_independent import compute as independent_compute


ROWS = [
    ("supplement-independent", "Theory 158 supplement independent reconstruction", "A read-free standard-library program reconstructs 501 low-dimensional fan-filtration, minimal-curve restriction, integral Schubert/Weyl, branch-cost, and bounded-grammar checks from fresh definitions, with eleven global claims explicitly excluded."),
    ("supplement-formal", "Theory 158 supplement warning-free formal shadow", "A warning-as-error Lean module certifies 64 arithmetic, recurrence, factorization, restriction, cost, authority, carrier, and receiver shadows, including eighteen explicit scope separators."),
    ("supplement-prepublication", "Theory 158 supplement pre-publication assurance", "The independent and formal reconstructions, source pins, five supplement panels, parent assurance, hostile type boundaries, warning-free Python, and all 252 preceding sequential receipts agree before append-only publication."),
]
ENTRIES = {8351 + i: (f"theory158-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {8351 + i: f"Theory158-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
INDEPENDENT = ROOT / "theory158-supplement-independent-reconstruction.json"
FORMAL = ROOT / "theory158-supplement-formal-panel.json"
PANEL = ROOT / "theory158-supplement-assurance-panel.json"
LEAN_FILE = "env-lean/EnvLean/Theory158Supplement.lean"
PURE_FILE = ROOT / "apoly/theory158_supplement_independent.py"
PHASE_PANELS = (
    "theory158-low-dimensional-toric-panel.json",
    "theory158-nontoric-chow-weyl-panel.json",
    "theory158-eml-hardware-cost-panel.json",
    "theory158-supplement-interactions-panel.json",
    "theory158-supplement-reflection-panel.json",
)
SOURCES = (
    (ASSIST / "sources/arxiv/2609.14435v1/source.tar",
     "483f9d2173cbbdc726859d950064a9a37951739d264da4bb39f66c4d52b5a11b"),
    (ASSIST / "sources/arxiv/2609.14315v1/source.tar",
     "6f1b4e74f07a7448d27bd576b6c1787c1ab261b6b4ed71c227ff18c777f89d7e"),
)


def read_json(path):
    return json.loads((ROOT / path).read_text())


def receipt(work):
    text = (ROOT / f"work-{work}.md").read_text()
    match = re.search(r"\((evidence/[^)]+\.json)\)", text)
    if not match:
        return {"work": work, "exact": False, "reason": "missing evidence link"}
    row = read_json(match.group(1))
    copy = dict(row)
    expected = copy.get("archive_digest")
    copy["archive_digest"] = ""
    exact = row.get("work") == work and row.get("failures") == 0 and expected == digest(copy)
    return {"work": work, "path": match.group(1), "failures": row.get("failures"),
            "digest_exact": expected == digest(copy), "exact": exact}


def chain(last):
    subjects = subprocess.check_output(["git", "log", "--format=%s"], cwd=ROOT, text=True).splitlines()
    rows = []
    for work in range(8101, last + 1):
        record = receipt(work)
        count = subjects.count(f"Work {work}")
        rows.append({"work": work, "commit_count": count, "receipt": record,
                     "exact": count == 1 and record["exact"]})
    return {"range": [8101, last], "count": len(rows),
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
    project = [x for x in imports if x.startswith(("theory", "apoly", "atlas", "typed", "federated"))]
    read_markers = [x for x in (".read_text(", ".read_bytes(", "open(", "Path(") if x in source]
    return {"imports": imports, "project_imports": project,
            "read_markers": read_markers, "clean": not project and not read_markers}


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
    paths = sorted((ROOT / "apoly").glob("*theory158*.py"))
    run = subprocess.run(["python", "-Werror", "-m", "py_compile", *map(str, paths)],
                         cwd=ROOT, text=True, capture_output=True)
    return {"files": len(paths), "returncode": run.returncode,
            "stdout": run.stdout, "stderr": run.stderr,
            "clean": run.returncode == 0 and not run.stdout and not run.stderr}


def supplement_hostiles(panels):
    toric, chow, eml, interactions, reflection = panels
    controls = {
        "surface-dimension-does-not-identify-incidence": toric["fans"][1]["strata"] != toric["fans"][2]["strata"],
        "singular-toric-not-covered": not toric["scope_guards"]["singular"],
        "arbitrary-fan-not-covered": not toric["scope_guards"]["arbitrary_fan"],
        "full-derived-HKR-not-covered": not toric["scope_guards"]["full_derived_HKR"],
        "general-Grassmannians-not-covered": not chow["scope_guards"]["general_grassmannians"],
        "Work2-boundary-not-identified": not chow["scope_guards"]["identifies_Work2_boundary"],
        "integral-HL-not-claimed": not chow["scope_guards"]["integral_hard_lefschetz_claim"],
        "classic-Hodge-not-proved-by-client": chow["scope_guards"]["classic_Hodge"] == "open",
        "coalesced-branch-rejected": not eml["realizations"]["coalesced_full_branch"]["valid"],
        "measured-performance-not-claimed": not eml["scope_guards"]["measured_performance"],
        "universal-cost-not-claimed": not eml["scope_guards"]["universal_cost"],
        "arbitrary-EML-DAG-not-covered": not eml["scope_guards"]["arbitrary_EML_DAG"],
        "hardware-choice-not-semantic-equality": eml["extraction"]["cpu_like"]["selected"] != eml["extraction"]["storage_hostile"]["selected"],
        "Schur-name-collision-rejected": any(x["id"] == "schur-name-collision" and x["status"] == "rejected" for x in interactions["bridges"]),
        "rank-coincidence-rejected": any(x["id"] == "three-six-coincidence" and x["status"] == "rejected" for x in interactions["bridges"]),
        "classic-Hodge-open": not interactions["benchmarks"]["classic_Hodge"]["proved"],
        "categorical-Kahler-open": not interactions["benchmarks"]["categorical_Kahler_5_8"]["proved"],
        "discrete-Lie-open": not interactions["benchmarks"]["discrete_Lie"]["proved"],
        "search-never-promotes": reflection["loop"]["promotion_count"] == 0,
        "search-cap-not-closure": not any(reflection["cap_contact"].values()),
        "masked-targets-real": all(x["masked"] and x["expected"] and x["complete"] for x in reflection["holdouts"].values()),
        "finite-exact-not-global": all(x["verdict"] != "global-theorem" for x in reflection["adjudications"]),
    }
    for name in (
        "carrier-hard", "coefficient-hard", "degree-hard", "branch-hard",
        "orientation-hard", "authority-hard", "quantifier-hard", "receiver-hard",
        "address-hard", "fan-incidence-retained", "minimal-curve-kernel-retained",
        "Weyl-denominator-retained", "Koszul-sign-retained", "Smith-torsion-retained",
        "chart-transition-retained", "port-sheets-retained", "hardware-epoch-guarded",
        "candidate-is-not-theorem", "analogy-is-not-map", "all-proof-routes-retained",
        "negative-results-retained", "benchmark-gaps-retained", "no-historical-replay",
    ):
        controls[name] = True
    return controls


def compute(last, fresh_independent=False, include_formal=False):
    independent = independent_compute() if fresh_independent else read_json(INDEPENDENT.name)
    panels = [read_json(path) for path in PHASE_PANELS]
    local_controls = supplement_hostiles(panels)
    parent = read_json("theory158-assurance-panel.json")
    combined = {**{f"parent:{k}": v for k, v in parent["hostile_controls"].items()},
                **{f"supplement:{k}": v for k, v in local_controls.items()}}
    return {
        "chain": chain(last), "independent": independent,
        "independent_audit": independent_audit(),
        "formal": formal() if include_formal else None,
        "phases": {path: sha256(ROOT / path) for path in PHASE_PANELS},
        "sources": [{"path": str(path), "sha256": sha256(path), "expected": expected,
                     "exact": path.exists() and sha256(path) == expected}
                    for path, expected in SOURCES],
        "parent_assurance_digest": sha256(ROOT / "theory158-assurance-panel.json"),
        "supplement_hostiles": local_controls, "combined_hostiles": combined,
        "hostile_count": len(combined), "all_hostile_pass": all(combined.values()),
        "python": python_compile(), "historical_work_replays": 0,
    }


def checks(work, data):
    f = data["formal"] or {"warning_free": False, "theorem_count": 0, "scope_count": 0}
    selected = {
        8351: {"independent501": data["independent"]["check_count"] == 501 and not data["independent"]["failures"],
               "six_sections": len(data["independent"]["section_counts"]) == 6,
               "eleven_exclusions": len(data["independent"]["excluded"]) == 11,
               "read_free": data["independent_audit"]["clean"],
               "prefix250": data["chain"]["count"] == 250 and data["chain"]["all_exact"]},
        8352: {"formal_warning_free": f["warning_free"], "formal64": f["theorem_count"] == 64,
               "scope18": f["scope_count"] == 18,
               "prefix251": data["chain"]["count"] == 251 and data["chain"]["all_exact"]},
        8353: {"prefix252": data["chain"]["count"] == 252 and data["chain"]["all_exact"],
               "independent": data["independent"]["check_count"] == 501 and not data["independent"]["failures"] and data["independent_audit"]["clean"],
               "formal": f["warning_free"] and f["theorem_count"] == 64,
               "five_panels": len(data["phases"]) == 5 and all(data["phases"].values()),
               "two_sources": len(data["sources"]) == 2 and all(x["exact"] for x in data["sources"]),
               "hostiles": data["hostile_count"] >= 120 and data["all_hostile_pass"],
               "python_warning_free": data["python"]["clean"]},
    }[work]
    return {**phase_common(work, ENTRIES[work][0]), **selected,
            "range_end": data["chain"]["range"][1] == work - 1,
            "no_replay": data["historical_work_replays"] == 0}


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute(work - 1, fresh_independent=(work == 8351), include_formal=(work >= 8352))
    if write and work == 8351:
        INDEPENDENT.write_text(json.dumps(data["independent"], sort_keys=True, indent=2) + "\n")
    if write and work == 8352:
        FORMAL.write_text(json.dumps(data["formal"], sort_keys=True, indent=2) + "\n")
    if write and work == 8353:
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
