#!/usr/bin/env python3
"""Independent, formal, receipt, and multiscale assurance, Works 6692--6695."""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

from theory149_common import ROOT, digest, emit, materialize, phase_common
from theory149_independent import compute as independent_compute
from theory149_multiscale_federation import compute as multiscale_compute


ENTRIES = {
    6692: ("theory149-independent-reconstruction.md", "Theory 149 independent reconstruction", r"""
A standard-library-only program importing no project module and reading no
project artifact independently rebuilds 94 finite checks.  It covers lazy
federation counts, signed interactions, all seven semantic sieves, the full
Fermat monodromy census, K2 boundary and tame-symbol arithmetic, metric
margins, and six scope stops.
"""),
    6693: ("theory149-warning-free-formal-kernel.md", "Theory 149 warning-free formal kernel", r"""
The Theory 149 Lean module compiles with warnings treated as errors and has
exactly 77 uniquely named theorem shadows.  Arithmetic identities and eight
decidable scope separators formalize the finite kernel without pretending to
formalize relative cycle-class or Bloch--Gersten comparison theorems.
"""),
    6694: ("theory149-prefix-assurance.md", "Theory 149 prefix assurance", r"""
Works 6502--6693 form 192 unique sequential commits with digest-valid,
zero-failure receipts.  The read-free reconstruction, warning-free Lean
kernel, one hundred prospective outcomes, and 144 hostile rejections agree
with the native panels.  No historical Work was replayed.
"""),
    6695: ("theory149-multiscale-federation.md", "Persistent multiscale atlas federation", r"""
The persistent multiscale bridge stores one virtual root, five lazy typed
handles, fifteen interaction rules, six higher interactions, proof-skeleton
digests, and three client-panel addresses.  Recursive JSONL and disposable
SQLite projections agree, while all 169,703 atlas payloads remain external.
"""),
}
SLUGS = {w: "Theory149-" + d[10:-3] for w, (d, _t, _b) in ENTRIES.items()}
INDEPENDENT = ROOT / "theory149-independent-reconstruction.json"
FORMAL = ROOT / "theory149-formal-panel.json"
PANEL = ROOT / "theory149-assurance-panel.json"
MULTISCALE = ROOT / "theory149-multiscale-federation-panel.json"
LEAN_FILE = "env-lean/EnvLean/Theory149Core.lean"


def receipt_for(work):
    text = (ROOT / f"work-{work}.md").read_text()
    match = re.search(r"\((evidence/[^)]+\.json)\)", text)
    if not match:
        return None
    row = json.loads((ROOT / match.group(1)).read_text())
    copied = dict(row)
    expected = copied.get("archive_digest")
    copied["archive_digest"] = ""
    return {"path": match.group(1), "work": row.get("work"), "failures": row.get("failures"),
            "digest_exact": expected == digest(copied)}


def committed_chain(last):
    subjects = subprocess.check_output(["git", "log", "--format=%s"], cwd=ROOT, text=True).splitlines()
    rows = []
    for work in range(6502, last + 1):
        receipt = receipt_for(work)
        count = subjects.count(f"Work {work}")
        rows.append({"work": work, "subject_count": count, "receipt": receipt,
                     "exact": count == 1 and receipt is not None and receipt["work"] == work
                              and receipt["failures"] == 0 and receipt["digest_exact"]})
    return {"range": [6502, last], "count": len(rows), "all_exact": all(x["exact"] for x in rows),
            "rows": rows}


def independent_audit():
    source = (ROOT / "apoly/theory149_independent.py").read_text()
    tree = ast.parse(source)
    imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports.extend(x.name for x in node.names)
        elif isinstance(node, ast.ImportFrom):
            imports.append(node.module or "")
    project = [x for x in imports if x.startswith(("theory", "apoly", "atlas", "federated", "typed"))]
    read_markers = [x for x in (".read_text(", ".read_bytes(", "open(", "Path(") if x in source]
    return {"imports": imports, "project_imports": project, "read_markers": read_markers,
            "clean": not project and not read_markers}


def formal_result():
    lean = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    env = dict(os.environ)
    env["LEAN_PATH"] = ":".join(str(p) for p in
        (ROOT / "env-lean/.lake/build/lib/lean", lean / "lib/lean", *packages))
    command = (str(glibc / "lib64/ld-linux-x86-64.so.2"), "--library-path",
               f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean", str(lean / "bin/lean"),
               "-DwarningAsError=true", LEAN_FILE)
    run = subprocess.run(command, cwd=ROOT, env=env, text=True, capture_output=True)
    source = (ROOT / LEAN_FILE).read_text()
    names = re.findall(r"^theorem\s+([A-Za-z0-9_]+)", source, re.MULTILINE)
    return {"file": LEAN_FILE, "sha256": hashlib.sha256((ROOT / LEAN_FILE).read_bytes()).hexdigest(),
            "returncode": run.returncode, "stdout": run.stdout, "stderr": run.stderr,
            "theorems": names, "theorem_count": len(names),
            "scope_count": sum(x.endswith("_scope_stop") for x in names),
            "warning_free": run.returncode == 0 and not run.stdout and not run.stderr}


def prospective_hostile():
    commitments = [json.loads(x) for x in (ROOT / "theory149-prospective-commitments.jsonl").read_text().splitlines()]
    outcomes = [json.loads(x) for x in (ROOT / "theory149-prospective-outcomes.jsonl").read_text().splitlines()]
    controls = json.loads((ROOT / "theory149-hostile-controls.json").read_text())
    hostile = json.loads((ROOT / "theory149-hostile-outcomes.json").read_text())
    frozen = {x["id"]: x["commitment"] for x in commitments}
    return {"commitments": len(commitments), "outcomes": len(outcomes),
            "prospective_exact": all(x["id"] in frozen and x["commitment"] == frozen[x["id"]]
                                     and not x["answer_withheld"] for x in outcomes),
            "controls": len(controls), "hostile": len(hostile),
            "hostile_exact": all(x["expected"] == x["observed"] == "reject" and x["passed"] for x in hostile),
            "kinds": len({x["kind"] for x in controls}), "facets": len({x["facet"] for x in controls})}


def base_compute(last):
    return {"chain": committed_chain(last), "independent": independent_compute(),
            "independent_audit": independent_audit(), "formal": formal_result(),
            "prospective_hostile": prospective_hostile(), "historical_work_replays": 0}


def checks(work, data):
    common = phase_common(work, ENTRIES[work][0])
    if work == 6692:
        return {**common, "independent94": data["independent"]["check_count"] == 94,
                "all_pass": not data["independent"]["failures"], "scope6": data["independent"]["excluded_count"] == 6,
                "read_free": data["independent_audit"]["clean"]}
    if work == 6693:
        return {**common, "warning_free": data["formal"]["warning_free"],
                "theorems77": data["formal"]["theorem_count"] == 77,
                "unique": len(data["formal"]["theorems"]) == len(set(data["formal"]["theorems"])),
                "scope8": data["formal"]["scope_count"] == 8}
    if work == 6694:
        ph = data["prospective_hostile"]
        return {**common, "prefix192": data["chain"]["count"] == 192,
                "receipts_exact": data["chain"]["all_exact"],
                "independent": data["independent"]["check_count"] == 94 and not data["independent"]["failures"],
                "formal": data["formal"]["warning_free"] and data["formal"]["theorem_count"] == 77,
                "prospective100": ph["commitments"] == ph["outcomes"] == 100 and ph["prospective_exact"],
                "hostile144": ph["controls"] == ph["hostile"] == 144 and ph["hostile_exact"],
                "facets": ph["kinds"] == 36 and ph["facets"] == 4}
    ms = data["multiscale"]
    return {**common, "recursive": ms["recursive_exact"], "SQLite": ms["SQLite_exact"],
            "virtual169703": ms["atlas_records_virtual"] == 169703,
            "no_payload_copy": ms["payloads_copied"] == 0,
            "handles5": ms["lazy_handles"] == 5, "rules15": ms["interaction_rules"] == 15,
            "higher6": ms["higher_interactions"] == 6, "skeletons": ms["proof_skeletons"] > 0}


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    if work == 6695:
        data = {"multiscale": multiscale_compute(write=write), "historical_work_replays": 0}
        if write:
            MULTISCALE.write_text(json.dumps(data["multiscale"], sort_keys=True, indent=2) + "\n")
    else:
        data = base_compute(work - 1)
        if write and work == 6692:
            INDEPENDENT.write_text(json.dumps(data["independent"], sort_keys=True, indent=2) + "\n")
        if write and work == 6693:
            FORMAL.write_text(json.dumps(data["formal"], sort_keys=True, indent=2) + "\n")
        if write and work == 6694:
            PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit({"work": work, "checks": result["checks"]})
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
