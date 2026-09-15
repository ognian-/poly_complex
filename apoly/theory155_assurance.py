#!/usr/bin/env python3
"""Independent, formal, hostile, receipt, and source assurance, Works 7659--7661."""
from __future__ import annotations

import argparse
import ast
import json
import os
from pathlib import Path
import re
import subprocess

from theory155_common import ROOT, digest, emit, materialize, phase_common, sha256
from theory155_independent import compute as independent_compute


ROWS = [
    ("independent-reconstruction", "Theory 155 independent reconstruction", "A read-free standard-library program independently reconstructs 266 finite modular, cubic, affine-projective, wonderful-metric, winding, interaction, and search-boundary checks without importing project code."),
    ("warning-free-formal-kernel", "Theory 155 warning-free formal kernel", "A Lean module compiles with warnings as errors and proves the finite algebraic, metric, winding, incidence, and explicit scope shadows used by the categorical-wall filler."),
    ("preintegration-assurance", "Theory 155 pre-integration assurance theorem", "Read-free reconstruction, warning-free formal shadows, sixty hostile or scope controls, six content-pinned sources, and all sequential digest-valid receipts agree through Work 7660, while the strong monoidal face stays open."),
]
ENTRIES = {7659 + i: (f"theory155-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {7659 + i: f"Theory155-{slug}" for i, (slug, _, _) in enumerate(ROWS)}
INDEPENDENT = ROOT / "theory155-independent-reconstruction.json"
FORMAL = ROOT / "theory155-formal-panel.json"
PANEL = ROOT / "theory155-assurance-panel.json"
LEAN_FILE = "env-lean/EnvLean/Theory155Core.lean"


def receipt(work):
    text = (ROOT / f"work-{work}.md").read_text()
    match = re.search(r"\((evidence/[^)]+\.json)\)", text)
    if not match:
        return None
    row = json.loads((ROOT / match.group(1)).read_text())
    copy = dict(row)
    expected = copy.get("archive_digest")
    copy["archive_digest"] = ""
    return {
        "path": match.group(1), "work": row.get("work"),
        "failures": row.get("failures"), "digest_exact": expected == digest(copy),
    }


def chain(last):
    subjects = subprocess.check_output(["git", "log", "--format=%s"], cwd=ROOT, text=True).splitlines()
    rows = []
    for work in range(7503, last + 1):
        record = receipt(work)
        count = subjects.count(f"Work {work}")
        rows.append({
            "work": work, "subjects": count, "receipt": record,
            "exact": count == 1 and record is not None and record["work"] == work
                     and record["failures"] == 0 and record["digest_exact"],
        })
    return {"range": [7503, last], "count": len(rows),
            "all_exact": all(x["exact"] for x in rows), "rows": rows}


def independent_audit():
    source = (ROOT / "apoly/theory155_independent.py").read_text()
    tree = ast.parse(source)
    imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports.extend(x.name for x in node.names)
        elif isinstance(node, ast.ImportFrom):
            imports.append(node.module or "")
    project = [x for x in imports if x.startswith(("theory", "apoly", "atlas", "typed", "federated"))]
    reads = [x for x in (".read_text(", ".read_bytes(", "open(", "Path(") if x in source]
    return {"imports": imports, "project_imports": project, "read_markers": reads,
            "clean": not project and not reads}


def formal():
    lean = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    env = dict(os.environ)
    env["LEAN_PATH"] = ":".join(str(x) for x in
                                (ROOT / "env-lean/.lake/build/lib/lean", lean / "lib/lean", *packages))
    command = (
        str(glibc / "lib64/ld-linux-x86-64.so.2"), "--library-path",
        f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",
        str(lean / "bin/lean"), "-DwarningAsError=true", LEAN_FILE,
    )
    run = subprocess.run(command, cwd=ROOT, env=env, text=True, capture_output=True)
    source = (ROOT / LEAN_FILE).read_text()
    names = re.findall(r"^theorem\s+([A-Za-z0-9_]+)", source, re.MULTILINE)
    return {
        "file": LEAN_FILE, "sha256": sha256(ROOT / LEAN_FILE),
        "returncode": run.returncode, "stdout": run.stdout, "stderr": run.stderr,
        "theorems": names, "theorem_count": len(names),
        "scope_count": sum(x.endswith("_scope_stop") for x in names),
        "warning_free": run.returncode == 0 and not run.stdout and not run.stderr,
    }


def load(name):
    return json.loads((ROOT / name).read_text())


def hostile():
    governance = load("theory155-governance-panel.json")["hostile_rejections"]
    modular = load("theory155-modular-panel.json")["scope_stops"]
    threepoint = load("theory155-threepoint-panel.json")["scope_stops"]
    affine = load("theory155-affine-category-panel.json")["scope_stops"]
    metric = load("theory155-metric-winding-panel.json")["scope_stops"]
    interactions = load("theory155-interactions-panel.json")["negatives"]
    search = load("theory155-search-panel.json")["acceptance"]
    counts = {
        "governance": len(governance), "modular": len(modular),
        "threepoint": len(threepoint), "affine": len(affine), "metric": len(metric),
        "interactions": len(interactions), "search": len(search),
    }
    valid = (all(governance.values()) and all(modular) and all(threepoint)
             and all(affine) and all(metric) and all(x["witness"] for x in interactions)
             and all(search.values()))
    return {"phases": counts, "total": sum(counts.values()), "all_valid": valid}


def sources():
    return load("theory155-governance-panel.json")["sources"]


def gaps():
    return {
        "closed": [
            "proper-even collision parity object before K0",
            "proper cubic three-point H0 specialization face",
            "exact H_1(F2)-to-F2[C2] module-category equivalence",
            "affine Bernstein projective receiver and spherical degeneration",
            "global finite-configuration logarithmic Kahler laboratory",
            "guarded braid-winding to affine-weight quotient",
            "digest-keyed persistent adaptive search projection",
        ],
        "open": [
            "affine diagrammatic-to-collision monoidal comparison functor",
            "categorical central half-braiding",
            "strict derived multi-parameter nearby comparison",
            "arbitrary compact stratified Kahler metric transport",
            "classic Hodge algebraic-cycle construction",
            "categorical Kahler all-Hilbert dagger comparison",
            "higher-rank discrete-Lie rigidity",
        ],
        "lower_horn": "filled-and-commuting",
        "strong_horn": "one-face-open",
        "classic_Hodge": False,
        "categorical_Kahler_5_8": False,
        "discrete_Lie_rigidity": False,
    }


def compute(last, fresh=False, include_formal=True):
    independent = independent_compute() if fresh else json.loads(INDEPENDENT.read_text())
    return {
        "chain": chain(last), "independent": independent,
        "independent_audit": independent_audit(),
        "formal": formal() if include_formal else None,
        "hostile": hostile(), "sources": sources(), "gaps": gaps(),
        "historical_work_replays": 0,
    }


def checks(work, data):
    independent = data["independent"]
    formal_data = data["formal"] or {"warning_free": False, "theorem_count": 0, "scope_count": 0}
    selected = {
        7659: {
            "independent266": independent["check_count"] == 266 and independent["failures"] == 0,
            "read_free": data["independent_audit"]["clean"],
            "excluded8": len(independent["excluded"]) == 8,
            "prefix156": data["chain"]["count"] == 156 and data["chain"]["all_exact"],
        },
        7660: {
            "formal_substantial": formal_data["warning_free"] and formal_data["theorem_count"] >= 115,
            "scope_substantial": formal_data["scope_count"] >= 30,
            "prefix157": data["chain"]["count"] == 157 and data["chain"]["all_exact"],
        },
        7661: {
            "prefix158": data["chain"]["count"] == 158 and data["chain"]["all_exact"],
            "independent": independent["failures"] == 0 and data["independent_audit"]["clean"],
            "formal": formal_data["warning_free"] and formal_data["theorem_count"] >= 115,
            "hostile60": data["hostile"]["total"] == 60 and data["hostile"]["all_valid"],
            "sources6": len(data["sources"]) == 6 and all(x["digest_exact"] for x in data["sources"]),
            "gaps": len(data["gaps"]["closed"]) == 7 and len(data["gaps"]["open"]) == 7
                    and data["gaps"]["lower_horn"] == "filled-and-commuting"
                    and data["gaps"]["strong_horn"] == "one-face-open"
                    and not any(data["gaps"][x] for x in
                                ("classic_Hodge", "categorical_Kahler_5_8", "discrete_Lie_rigidity")),
        },
    }[work]
    return {**phase_common(work, ENTRIES[work][0]), **selected,
            "no_replay": data["historical_work_replays"] == 0}


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute(work - 1, fresh=(work == 7659), include_formal=(work >= 7660))
    if write and work == 7659:
        INDEPENDENT.write_text(json.dumps(data["independent"], sort_keys=True, indent=2) + "\n")
    if write and work == 7660:
        FORMAL.write_text(json.dumps(data["formal"], sort_keys=True, indent=2) + "\n")
    if write:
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
