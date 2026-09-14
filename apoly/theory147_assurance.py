#!/usr/bin/env python3
"""Receipt, independent, formal, and prospective assurance, Works 6292--6295."""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

from theory147_common import ROOT, digest, emit, materialize, phase_common
from theory147_independent import compute as independent_compute


ENTRIES = {
 6292: ("theory147-receipt-coverage-audit.md", "Theory 147 receipt coverage audit", r"""
The committed prefix from Work 6102 through Work 6291 contains exactly one
commit with each required subject and one digest-valid evidence receipt for
each Work.  The audit inspects the new lineage only and replays no historical
result.  It establishes archival coverage, not mathematical truth by itself.
"""),
 6293: ("theory147-independent-reconstruction.md", "Theory 147 independent reconstruction", r"""
A standard-library-only, read-free program independently reconstructs sixty-
two finite checks across the cyclotomic K2 receiver, positive observer
defects, polar first jets, bimodule spectral orientation, transverse and
excess Tor, an eight-redex interaction cube, the rank-seven Strassen tensor,
pressure covariance, and the genus-two Fox complex.  Twelve global scope
stops are retained rather than simulated.
"""),
 6294: ("theory147-warning-free-formal-kernel.md", "Theory 147 warning-free formal kernel", r"""
The Theory 147 Lean module compiles with warnings treated as errors and
contains eighty uniquely named theorem shadows.  It checks campaign counts,
cyclotomic and reciprocity arithmetic, observer cocycles, polar and spectral
separators, Tor and interaction counts, all four Strassen output identities,
pressure and surface arithmetic, and twelve decidable scope separations.
Analytic perturbation, geometric realization, and global conjectures retain
their native authority.
"""),
 6295: ("theory147-prospective-hostile-closure.md", "Theory 147 prospective and hostile closure", r"""
The one hundred answer-blind commitments frozen in Work 6111 are byte-
identical and all have scoped adjudications.  The one hundred twelve hostile
casts, spanning twenty-eight types and four facets, are all rejected.  The
assurance, atlas, and synthesis commitments are opened only by their later
native receipts; commitment labels never substitute for evidence.
"""),
}
SLUGS = {w: "Theory147-" + d[10:-3] for w, (d, _t, _b) in ENTRIES.items()}
FREEZE = "5cb113c208c8562b7ff5b102e522b5dbdc3ba1c1"
INDEPENDENT = ROOT / "theory147-independent-reconstruction.json"
FORMAL = ROOT / "theory147-formal-panel.json"
PANEL = ROOT / "theory147-assurance-panel.json"
LEAN_FILE = "env-lean/EnvLean/Theory147Core.lean"


def receipt_for(work: int):
    doc = ROOT / f"work-{work}.md"
    if not doc.exists():
        return None
    match = re.search(r"\((evidence/[^)]+\.json)\)", doc.read_text())
    if not match:
        return None
    path = ROOT / match.group(1)
    if not path.exists():
        return None
    row = json.loads(path.read_text())
    copy = dict(row)
    expected = copy.get("archive_digest")
    copy["archive_digest"] = ""
    return {"path": match.group(1), "work": row.get("work"),
            "failures": row.get("failures"), "digest_exact": expected == digest(copy)}


def committed_chain(last: int = 6291):
    subjects = subprocess.check_output(
        ["git", "log", "--format=%s"], cwd=ROOT, text=True).splitlines()
    rows = []
    for work in range(6102, last + 1):
        receipt = receipt_for(work)
        count = subjects.count(f"Work {work}")
        exact = (count == 1 and receipt is not None and receipt["work"] == work
                 and receipt["failures"] == 0 and receipt["digest_exact"])
        rows.append({"work": work, "subject_count": count, "receipt": receipt,
                     "exact": exact})
    return {"range": [6102, last], "count": len(rows),
            "all_exact": all(x["exact"] for x in rows), "rows": rows}


def independent_audit():
    source = (ROOT / "apoly/theory147_independent.py").read_text()
    tree = ast.parse(source)
    imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports.extend(x.name for x in node.names)
        elif isinstance(node, ast.ImportFrom):
            imports.append(node.module or "")
    project = [x for x in imports if x.startswith(("theory", "apoly", "atlas"))]
    markers = [x for x in (".read_text(", ".read_bytes(", "open(", "Path(") if x in source]
    return {"imports": imports, "project_imports": project, "read_markers": markers,
            "clean": not project and not markers}


def run_lean():
    lean = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    env = dict(os.environ)
    env["LEAN_PATH"] = ":".join(str(p) for p in
        (ROOT / "env-lean/.lake/build/lib/lean", lean / "lib/lean", *packages))
    command = (str(glibc / "lib64/ld-linux-x86-64.so.2"), "--library-path",
               f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",
               str(lean / "bin/lean"), "-DwarningAsError=true", LEAN_FILE)
    return subprocess.run(command, cwd=ROOT, env=env, text=True, capture_output=True)


def formal_result():
    run = run_lean()
    source = (ROOT / LEAN_FILE).read_text()
    names = re.findall(r"^theorem\s+([A-Za-z0-9_]+)", source, re.MULTILINE)
    groups = {
      "governance": [x for x in names if x.startswith(("campaign_", "commitment_", "hostile_", "independent_"))],
      "Hodge": [x for x in names if x.startswith("Hodge_")],
      "observer": [x for x in names if x.startswith("observer_")],
      "polar": [x for x in names if x.startswith("polar_")],
      "spectral": [x for x in names if x.startswith("spectral_")],
      "equipment": [x for x in names if x.startswith("equipment_")],
      "interaction": [x for x in names if x.startswith("interaction_")],
      "Strassen": [x for x in names if x.startswith("Strassen_")],
      "pressure_surface": [x for x in names if x.startswith(("pressure_", "surface_"))],
      "scope": [x for x in names if x.endswith("_scope_stop")],
    }
    return {"Lean_file": LEAN_FILE,
            "Lean_sha256": hashlib.sha256((ROOT / LEAN_FILE).read_bytes()).hexdigest(),
            "returncode": run.returncode, "stdout": run.stdout, "stderr": run.stderr,
            "theorems": names, "theorem_count": len(names), "groups": groups,
            "warning_free": run.returncode == 0 and not run.stdout and not run.stderr,
            "historical_replays": 0}


def frozen(path: str) -> bool:
    return (ROOT / path).read_bytes() == subprocess.check_output(
        ["git", "show", f"{FREEZE}:{path}"], cwd=ROOT)


def prospective_hostile():
    commitments = [json.loads(x) for x in
                   (ROOT / "theory147-prospective-commitments.jsonl").read_text().splitlines() if x]
    prospective = json.loads((ROOT / "theory147-prospective-adjudication.json").read_text())
    controls = json.loads((ROOT / "theory147-hostile-controls.json").read_text())
    hostile = json.loads((ROOT / "theory147-hostile-adjudication.json").read_text())
    return {"commitments": len(commitments), "prospective": len(prospective),
            "all_resolved": all(x["resolved"] for x in prospective),
            "commitments_frozen": frozen("theory147-prospective-commitments.jsonl"),
            "controls": len(controls), "hostile": len(hostile),
            "classes": len({x["kind"] for x in hostile}),
            "facets": sorted({x["facet"] for x in hostile}),
            "all_rejected": all(x["passed"] and x["observed"] == "reject" for x in hostile),
            "controls_frozen": frozen("theory147-hostile-controls.json")}


def checks(work: int, data: dict):
    base = phase_common(work, ENTRIES[work][0])
    if work == 6292:
        return {**base, "prefix190": data["chain"]["count"] == 190,
                "all_exact": data["chain"]["all_exact"]}
    if work == 6293:
        a, d = data["independent_audit"], data["independent"]
        return {**base, "checks62": d["check_count"] == 62, "all_pass": not d["failures"],
                "stops12": d["excluded_count"] == 12, "no_project_import": not a["project_imports"],
                "no_reads": not a["read_markers"], "no_replay": d["historical_work_replays"] == 0}
    if work == 6294:
        d = data["formal"]
        return {**base, "warning_free": d["warning_free"], "exact80": d["theorem_count"] == 80,
                "unique": len(d["theorems"]) == len(set(d["theorems"])),
                "scope12": len(d["groups"]["scope"]) == 12, "no_replay": d["historical_replays"] == 0}
    d = data["prospective_hostile"]
    return {**base, "prospective100": d["commitments"] == d["prospective"] == 100,
            "all_resolved": d["all_resolved"], "commitments_frozen": d["commitments_frozen"],
            "hostile112": d["controls"] == d["hostile"] == 112,
            "classes28": d["classes"] == 28, "facets4": len(d["facets"]) == 4,
            "all_rejected": d["all_rejected"], "controls_frozen": d["controls_frozen"]}


def compute():
    return {"chain": committed_chain(), "independent": independent_compute(),
            "independent_audit": independent_audit(), "formal": formal_result(),
            "prospective_hostile": prospective_hostile(), "historical_work_replays": 0,
            "authority": "receipt, read-free, warning-free, prospective, and hostile assurance"}


def run(work: int, write: bool = False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        if work == 6293:
            INDEPENDENT.write_text(json.dumps(data["independent"], sort_keys=True, indent=2) + "\n")
        if work == 6294:
            FORMAL.write_text(json.dumps(data["formal"], sort_keys=True, indent=2) + "\n")
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    body = {"document": ENTRIES[work][0], "panel": PANEL.name,
            "result": ({"chain": data["chain"]} if work == 6292 else
                       {"independent": data["independent"], "audit": data["independent_audit"]} if work == 6293 else
                       {"formal": data["formal"]} if work == 6294 else
                       {"prospective_hostile": data["prospective_hostile"]}),
            "authority": data["authority"]}
    out = emit(work, SLUGS[work], body, checks(work, data), write=write)
    if out["failures"]:
        raise SystemExit({"work": work, "checks": out["checks"]})


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--work", type=int, choices=sorted(ENTRIES), required=True)
    p.add_argument("--write", action="store_true")
    a = p.parse_args()
    run(a.work, a.write)
