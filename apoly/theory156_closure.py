#!/usr/bin/env python3
"""Independent, formal, and pre-integration assurance, Works 7861--7863."""
from __future__ import annotations

import argparse
import ast
import json
import os
from pathlib import Path
import re
import subprocess

from atlas_delta_adapter import digest_file
from theory156_common import ROOT, digest, emit, materialize, phase_common, sha256
from theory156_independent import compute as independent_compute


ROWS = [
    ("independent-reconstruction", "Theory 156 independent reconstruction", "A read-free standard-library program independently reconstructs 588 finite algebraic, nearby, metric, tree/cotree, Fano-enumerative, Work2-homological, feedback, and scope checks without reading campaign artifacts or importing project code."),
    ("warning-free-formal-kernel", "Theory 156 warning-free formal kernel", "A Lean module compiles with warnings as errors and proves the campaign's finite algebraic, graph-polynomial, Catalan, winding, exchange-count, feedback-authority, and explicit type-separation shadows."),
    ("preintegration-closure", "Theory 156 pre-integration closure", "Independent and formal reconstructions, 54 hostile controls, the pinned Fano source, 194 sequential receipts, warning-free Python, append-only grammar/atlas, cumulative documents, and the current-root multiscale federation agree before final synthesis."),
]
ENTRIES = {7861 + i: (f"theory156-{slug}.md", title, body) for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {7861 + i: f"Theory156-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
INDEPENDENT = ROOT / "theory156-independent-reconstruction.json"
FORMAL = ROOT / "theory156-formal-panel.json"
PANEL = ROOT / "theory156-closure-panel.json"
LEAN_FILE = "env-lean/EnvLean/Theory156Core.lean"


def receipt(work):
    text = (ROOT / f"work-{work}.md").read_text()
    match = re.search(r"\((evidence/[^)]+\.json)\)", text)
    if not match:
        return None
    row = json.loads((ROOT / match.group(1)).read_text())
    copy = dict(row)
    expected = copy.get("archive_digest")
    copy["archive_digest"] = ""
    return {"path": match.group(1), "work": row.get("work"), "failures": row.get("failures"),
            "digest_exact": expected == digest(copy)}


def chain(last):
    subjects = subprocess.check_output(["git", "log", "--format=%s"], cwd=ROOT, text=True).splitlines()
    rows = []
    for work in range(7669, last + 1):
        record = receipt(work)
        count = subjects.count(f"Work {work}")
        rows.append({"work": work, "subjects": count, "receipt": record,
                     "exact": count == 1 and record is not None and record["work"] == work
                              and record["failures"] == 0 and record["digest_exact"]})
    return {"range": [7669, last], "count": len(rows), "all_exact": all(x["exact"] for x in rows), "rows": rows}


def independent_audit():
    source = (ROOT / "apoly/theory156_independent.py").read_text()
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
    env["LEAN_PATH"] = ":".join(str(x) for x in (ROOT / "env-lean/.lake/build/lib/lean", lean / "lib/lean", *packages))
    command = (
        str(glibc / "lib64/ld-linux-x86-64.so.2"), "--library-path",
        f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",
        str(lean / "bin/lean"), "-DwarningAsError=true", LEAN_FILE,
    )
    run = subprocess.run(command, cwd=ROOT, env=env, text=True, capture_output=True)
    source = (ROOT / LEAN_FILE).read_text()
    names = re.findall(r"^theorem\s+([A-Za-z0-9_]+)", source, re.MULTILINE)
    return {"file": LEAN_FILE, "sha256": sha256(ROOT / LEAN_FILE),
            "returncode": run.returncode, "stdout": run.stdout, "stderr": run.stderr,
            "theorems": names, "theorem_count": len(names),
            "scope_count": sum(x.endswith("_scope_stop") for x in names),
            "warning_free": run.returncode == 0 and not run.stdout and not run.stderr}


def load(name):
    return json.loads((ROOT / name).read_text())


def integration_state():
    grammar = load("atlas-deltas/theory156/grammar-manifest.json")
    manifest = load("atlas-deltas/theory156/atlas/manifest.json")
    atlas = load("theory156-atlas-integration-panel.json")["atlas"]
    documents = load("theory156-document-integration-panel.json")
    multiscale = load("theory156-multiscale-panel.json")
    source_exact = (
        digest_file(ROOT / grammar["delta_path"]) == grammar["delta_sha256"]
        and all(digest_file(ROOT / x["path"]) == x["file_sha256"] for x in manifest["deltas"].values())
    )
    return {"grammar": {"count": grammar["target_length"], "digest": grammar["target_digest"]},
            "atlas": atlas, "documents": documents, "multiscale": multiscale,
            "source_digests_exact": source_exact}


def python_compile():
    files = sorted((ROOT / "apoly").glob("*theory156*.py")) + [
        ROOT / "apoly/atlas_feedback_loop_v1.py", ROOT / "apoly/atlas_search_driver_v3.py",
        ROOT / "apoly/persistent_federated_atlas.py",
    ]
    run = subprocess.run(["python", "-Werror", "-m", "py_compile", *map(str, files)],
                         cwd=ROOT, text=True, capture_output=True)
    return {"returncode": run.returncode, "stdout": run.stdout, "stderr": run.stderr,
            "files": len(files), "clean": run.returncode == 0 and not run.stdout and not run.stderr}


def gaps():
    return {
        "closed": [
            "naive affine quotient route obstructed explicitly",
            "honest collision target half-braiding",
            "finite resolved exceptional nearby charts",
            "central response filtration detected",
            "moment Hessian tree cofactor",
            "compact/log completion separator",
            "exact Fano degree and tree point fixtures",
            "stable-tree exchange H1 closure",
            "same-graph tree-cotree-Chow-Weyl-history packet",
            "bounded orchestrated feedback loop",
        ],
        "open": [x[0] for x in __import__("theory156_atlas").OPEN],
        "classic_Hodge": False, "categorical_Kahler_5_8": False,
        "discrete_Lie_rigidity": False, "native_Work2_50": False,
    }


def source_state():
    fano = load("theory156-fano-quiver-panel.json")["source"]
    return {"archive": fano["archive"], "digest_exact": fano["sha256"] == fano["expected_sha256"],
            "inconsistencies": fano["apparent_inconsistencies"],
            "both_retained": len(fano["apparent_inconsistencies"]) == 4}


def compute(last, fresh=False, include_formal=True):
    independent = independent_compute() if fresh else load(INDEPENDENT.name)
    assurance = load("theory156-assurance-panel.json")
    return {
        "chain": chain(last), "independent": independent, "independent_audit": independent_audit(),
        "formal": formal() if include_formal else None,
        "hostile": {"controls": assurance["hostile_controls"], "count": assurance["hostile_count"],
                    "all_pass": assurance["all_hostile_pass"]},
        "source": source_state(), "integration": integration_state(), "Python": python_compile(),
        "gaps": gaps(), "historical_work_replays": 0,
    }


def checks(work, data):
    formal_data = data["formal"] or {"warning_free": False, "theorem_count": 0, "scope_count": 0}
    selected = {
        7861: {
            "independent588": data["independent"]["check_count"] == 588 and data["independent"]["failures"] == 0,
            "read_free": data["independent_audit"]["clean"], "excluded12": len(data["independent"]["excluded"]) == 12,
            "prefix192": data["chain"]["count"] == 192 and data["chain"]["all_exact"],
        },
        7862: {
            "formal_substantial": formal_data["warning_free"] and formal_data["theorem_count"] >= 100,
            "scope_substantial": formal_data["scope_count"] >= 30,
            "prefix193": data["chain"]["count"] == 193 and data["chain"]["all_exact"],
        },
        7863: {
            "prefix194": data["chain"]["count"] == 194 and data["chain"]["all_exact"],
            "independent": data["independent"]["failures"] == 0 and data["independent_audit"]["clean"],
            "formal": formal_data["warning_free"] and formal_data["theorem_count"] >= 100 and formal_data["scope_count"] >= 30,
            "hostile54": data["hostile"]["count"] == 54 and data["hostile"]["all_pass"],
            "source": data["source"]["digest_exact"] and data["source"]["both_retained"],
            "grammar7870": data["integration"]["grammar"]["count"] == 7870,
            "atlas": data["integration"]["atlas"]["prefix_exact"] and data["integration"]["source_digests_exact"],
            "documents": all(all(data["integration"]["documents"]["documents"][x].values()) for x in ("typed", "roadmap")),
            "multiscale": data["integration"]["multiscale"]["recursive_exact"] and data["integration"]["multiscale"]["SQLite_exact"] and data["integration"]["multiscale"]["default_driver"],
            "Python": data["Python"]["clean"],
            "gaps": len(data["gaps"]["closed"]) == 10 and len(data["gaps"]["open"]) == 12 and not any(data["gaps"][x] for x in ("classic_Hodge", "categorical_Kahler_5_8", "discrete_Lie_rigidity", "native_Work2_50")),
        },
    }[work]
    return {**phase_common(work, ENTRIES[work][0]), **selected,
            "no_replay": data["historical_work_replays"] == 0}


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute(work - 1, fresh=(work == 7861), include_formal=(work >= 7862))
    if write and work == 7861:
        INDEPENDENT.write_text(json.dumps(data["independent"], sort_keys=True, indent=2) + "\n")
    if write and work == 7862:
        FORMAL.write_text(json.dumps(data["formal"], sort_keys=True, indent=2) + "\n")
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(7861, 7862, 7863), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
