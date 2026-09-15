#!/usr/bin/env python3
"""Independent, formal, hostile, receipt, and source assurance, Works 7493--7495."""
from __future__ import annotations

import argparse
import ast
import json
import os
from pathlib import Path
import re
import subprocess

from theory154_common import ROOT, digest, emit, materialize, phase_common, sha256
from theory154_independent import compute as independent_compute


ROWS = [
    ("independent-reconstruction", "Theory 154 independent reconstruction", "A read-free standard-library program reconstructs 126 cubical, collision, modular-extension, metric-wall, affine-Bernstein, interaction, and search-boundary checks without importing project code."),
    ("warning-free-formal-kernel", "Theory 154 warning-free formal kernel", "A Lean module compiles with warnings as errors and proves 102 finite arithmetic and scope shadows, including twenty-five explicit carrier, coefficient, receiver, metric, authority, and wall separators."),
    ("preintegration-assurance", "Theory 154 pre-integration assurance theorem", "One hundred twenty-six read-free checks, 102 warning-free Lean theorems, fifty-one hostile or scope controls, six source pins, sequential receipts, and the explicit open-filler ledger agree through Work 7494."),
]
ENTRIES = {7493 + i: (f"theory154-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {7493 + i: f"Theory154-{s}" for i, (s, _, _) in enumerate(ROWS)}
INDEPENDENT = ROOT / "theory154-independent-reconstruction.json"
FORMAL = ROOT / "theory154-formal-panel.json"
PANEL = ROOT / "theory154-assurance-panel.json"
LEAN_FILE = "env-lean/EnvLean/Theory154Core.lean"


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
        "failures": row.get("failures"),
        "digest_exact": expected == digest(copy),
    }


def chain(last):
    subjects = subprocess.check_output(["git", "log", "--format=%s"], cwd=ROOT, text=True).splitlines()
    rows = []
    for work in range(7359, last + 1):
        record = receipt(work)
        count = subjects.count(f"Work {work}")
        rows.append({
            "work": work, "subjects": count, "receipt": record,
            "exact": count == 1 and record is not None and record["work"] == work
                     and record["failures"] == 0 and record["digest_exact"],
        })
    return {"range": [7359, last], "count": len(rows), "all_exact": all(x["exact"] for x in rows), "rows": rows}


def independent_audit():
    source = (ROOT / "apoly/theory154_independent.py").read_text()
    tree = ast.parse(source)
    imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports.extend(x.name for x in node.names)
        elif isinstance(node, ast.ImportFrom):
            imports.append(node.module or "")
    project = [x for x in imports if x.startswith(("theory", "apoly", "atlas", "typed", "federated"))]
    reads = [x for x in (".read_text(", ".read_bytes(", "open(", "Path(") if x in source]
    return {"imports": imports, "project_imports": project, "read_markers": reads, "clean": not project and not reads}


def formal():
    lean = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    env = dict(os.environ)
    env["LEAN_PATH"] = ":".join(str(x) for x in (ROOT / "env-lean/.lake/build/lib/lean", lean / "lib/lean", *packages))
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
    governance = load("theory154-governance-panel.json")["hostile_rejections"]
    categorical = load("theory154-categorical-panel.json")["negatives"]
    collision = load("theory154-collision-panel.json")["scope_stops"]
    metric = load("theory154-metric-panel.json")["scope_stops"]
    affine = load("theory154-affine-panel.json")["scope_stops"]
    interactions = load("theory154-interactions-panel.json")["negatives"]
    search = load("theory154-search-panel.json")["acceptance"]
    counts = {
        "governance": len(governance), "categorical": len(categorical),
        "collision": len(collision), "metric": len(metric), "affine": len(affine),
        "interactions": len(interactions), "search": len(search),
    }
    valid = (
        all(governance.values()) and all(x["witness"] for x in categorical)
        and all(collision) and all(metric) and all(affine)
        and all(x["witness"] for x in interactions) and all(search.values())
    )
    return {"phases": counts, "total": sum(counts.values()), "all_valid": valid}


def sources():
    return load("theory154-governance-panel.json")["sources"]


def gaps():
    return {
        "closed": [
            "source-bounded finite Rouquier A2 braid client",
            "exact pair-collision can/variation model",
            "characteristic-two collision--Hecke Ext1 bridge",
            "real-oriented b-metric wall receiver",
            "rank-one affine Bernstein algebra control",
            "four-input masked adaptive proposal search",
        ],
        "open": [
            "native Soergel chain maps rather than source theorem",
            "nearby-cycle base change beyond normalized pair slice",
            "affine Hecke categorical face",
            "global stratified Kahler metric",
            "natural winding--Bernstein-weight adapter",
            "ramified local-Langlands parameter correspondence",
            "classic Hodge cycle construction",
        ],
        "categorical_mod2_equivalence": False,
        "affine_category": False,
        "classic_Hodge": False,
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
        7493: {
            "independent126": independent["check_count"] == 126 and independent["failures"] == 0,
            "read_free": data["independent_audit"]["clean"], "excluded7": len(independent["excluded"]) == 7,
            "prefix134": data["chain"]["count"] == 134 and data["chain"]["all_exact"],
        },
        7494: {
            "formal102": formal_data["warning_free"] and formal_data["theorem_count"] == 102,
            "scope25": formal_data["scope_count"] == 25,
            "prefix135": data["chain"]["count"] == 135 and data["chain"]["all_exact"],
        },
        7495: {
            "prefix136": data["chain"]["count"] == 136 and data["chain"]["all_exact"],
            "independent": independent["failures"] == 0 and data["independent_audit"]["clean"],
            "formal": formal_data["warning_free"],
            "hostile51": data["hostile"]["total"] == 51 and data["hostile"]["all_valid"],
            "sources6": len(data["sources"]) == 6 and all(x.get("sha256", x.get("source_sha256")) for x in data["sources"]),
            "gaps": len(data["gaps"]["closed"]) == 6 and len(data["gaps"]["open"]) == 7
                    and not data["gaps"]["categorical_mod2_equivalence"] and not data["gaps"]["classic_Hodge"],
        },
    }[work]
    return {**phase_common(work, ENTRIES[work][0]), **selected, "no_replay": data["historical_work_replays"] == 0}


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute(work - 1, fresh=(work == 7493), include_formal=(work >= 7494))
    if write and work == 7493:
        INDEPENDENT.write_text(json.dumps(data["independent"], sort_keys=True, indent=2) + "\n")
    if write and work == 7494:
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
