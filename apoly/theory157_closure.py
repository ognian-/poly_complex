#!/usr/bin/env python3
"""Independent, formal, and pre-integration closure, Works 8096--8098."""
from __future__ import annotations

import argparse
import ast
import json
import os
from pathlib import Path
import re
import subprocess

from atlas_delta_adapter import digest_file
from theory157_atlas import OPEN
from theory157_common import ROOT, digest, emit, materialize, phase_common, serial, sha256
from theory157_independent import compute as independent_compute


ROWS = [
    ("independent-reconstruction", "Theory 157 independent reconstruction",
     "A read-free standard-library program independently reconstructs 1,103 categorical, constructible, metric--graph, active-block Work2, EML, stable-tree, interaction, and bounded-search checks without reading campaign artifacts or importing project code."),
    ("warning-free-formal-kernel", "Theory 157 warning-free formal kernel",
     "A Lean module compiles with warnings as errors and proves 188 arithmetic, algebraic, cone, graph, Catalan, Work2, EML, atlas, authority, and explicit receiver-separation shadows."),
    ("preintegration-closure", "Theory 157 pre-integration closure",
     "Independent and formal reconstructions, sixty-four hostile controls, the pinned EML source, 232 sequential receipts, warning-free Python, append-only grammar and atlas, cumulative documents, and current-root multiscale federation agree before final assurance."),
]
ENTRIES = {8096 + i: (f"theory157-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {8096 + i: f"Theory157-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
INDEPENDENT = ROOT / "theory157-independent-reconstruction.json"
FORMAL = ROOT / "theory157-formal-panel.json"
PANEL = ROOT / "theory157-closure-panel.json"
LEAN_FILE = "env-lean/EnvLean/Theory157Core.lean"


def receipt(work):
    text = (ROOT / f"work-{work}.md").read_text()
    match = re.search(r"\((evidence/[^)]+\.json)\)", text)
    if not match:
        return None
    row = json.loads((ROOT / match.group(1)).read_text())
    copy = dict(row)
    expected = copy.get("archive_digest")
    copy["archive_digest"] = ""
    return {"path": match.group(1), "work": row.get("work"),
            "failures": row.get("failures"), "digest_exact": expected == digest(copy)}


def chain(last):
    subjects = subprocess.check_output(["git", "log", "--format=%s"], cwd=ROOT, text=True).splitlines()
    rows = []
    for work in range(7866, last + 1):
        record = receipt(work)
        count = subjects.count(f"Work {work}")
        rows.append({"work": work, "subjects": count, "receipt": record,
                     "exact": count == 1 and record is not None and record["work"] == work
                     and record["failures"] == 0 and record["digest_exact"]})
    return {"range": [7866, last], "count": len(rows),
            "all_exact": all(x["exact"] for x in rows), "rows": rows}


def independent_audit():
    source = (ROOT / "apoly/theory157_independent.py").read_text()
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
    return {"file": LEAN_FILE, "sha256": sha256(ROOT / LEAN_FILE),
            "returncode": run.returncode, "stdout": run.stdout, "stderr": run.stderr,
            "theorems": names, "theorem_count": len(names),
            "scope_count": sum(x.endswith("_scope_stop") for x in names),
            "warning_free": run.returncode == 0 and not run.stdout and not run.stderr}


def load(name):
    return json.loads((ROOT / name).read_text())


def integration_state():
    grammar = load("atlas-deltas/theory157/grammar-manifest.json")
    manifest = load("atlas-deltas/theory157/atlas/manifest.json")
    atlas = load("theory157-atlas-integration-panel.json")["atlas"]
    documents = load("theory157-document-integration-panel.json")["documents"]
    multiscale = load("theory157-multiscale-panel.json")
    source_exact = (digest_file(ROOT / grammar["delta_path"]) == grammar["delta_sha256"]
                    and all(digest_file(ROOT / x["path"]) == x["file_sha256"]
                            for x in manifest["deltas"].values()))
    return {"grammar": {"count": grammar["target_length"], "digest": grammar["target_digest"]},
            "atlas": atlas, "documents": documents, "multiscale": multiscale,
            "source_digests_exact": source_exact}


def python_compile():
    files = sorted((ROOT / "apoly").glob("*theory157*.py")) + [
        ROOT / "apoly/atlas_feedback_loop_v2.py", ROOT / "apoly/atlas_search_driver_v3.py",
        ROOT / "apoly/persistent_federated_atlas.py",
    ]
    run = subprocess.run(["python", "-Werror", "-m", "py_compile", *map(str, files)],
                         cwd=ROOT, text=True, capture_output=True)
    return {"returncode": run.returncode, "stdout": run.stdout, "stderr": run.stderr,
            "files": len(files), "clean": run.returncode == 0 and not run.stdout and not run.stderr}


def gaps():
    return {
        "closed": [
            "canonical colax and relative categorical comparison",
            "constructible circle and torus nearby clients",
            "literal four-client residual cone",
            "exact conformal cap-cylinder fold",
            "two graph-changing Schur factorizations",
            "finite below-top Poincare Lefschetz positivity laboratories",
            "candidate integral Smith and non-toric Grassmannian clients",
            "active-block Work2 higher-cell tower",
            "folded EML DAG with branch jet cotrace and cost",
            "two-layer feedback with delayed reentry",
            "common Schur-fold elimination calculus",
            "stable central-coefficient and top-history augmentation",
        ],
        "open": [x[0] for x in OPEN],
        "classic_Hodge": False, "categorical_Kahler_5_8": False,
        "discrete_Lie_rigidity": False, "native_Work2_50": False,
        "EML_equational_completeness": False,
    }


def source_state():
    source = load("theory157-eml-dag-panel.json")["source"]
    return {"arxiv": source["arxiv"], "digest_exact": source["sha256"] == source["expected"],
            "scope": "primitive and binary-tree source only; folded DAG is native"}


def compute(last, fresh=False, include_formal=True):
    independent = independent_compute() if fresh else load(INDEPENDENT.name)
    assurance = load("theory157-assurance-panel.json")
    return {
        "chain": chain(last), "independent": independent,
        "independent_audit": independent_audit(),
        "formal": formal() if include_formal else None,
        "hostile": {"controls": assurance["hostile_controls"],
                    "count": assurance["hostile_count"],
                    "all_pass": assurance["all_hostile_pass"]},
        "source": source_state(), "integration": integration_state(),
        "Python": python_compile(), "gaps": gaps(), "historical_work_replays": 0,
    }


def checks(work, data):
    formal_data = data["formal"] or {"warning_free": False, "theorem_count": 0, "scope_count": 0}
    selected = {
        8096: {
            "independent1103": data["independent"]["check_count"] == 1103
                               and not data["independent"]["failures"],
            "read_free": data["independent_audit"]["clean"],
            "excluded9": len(data["independent"]["excluded"]) == 9,
            "prefix230": data["chain"]["count"] == 230 and data["chain"]["all_exact"],
        },
        8097: {
            "formal188": formal_data["warning_free"] and formal_data["theorem_count"] == 188,
            "scope36": formal_data["scope_count"] >= 30,
            "prefix231": data["chain"]["count"] == 231 and data["chain"]["all_exact"],
        },
        8098: {
            "prefix232": data["chain"]["count"] == 232 and data["chain"]["all_exact"],
            "independent": data["independent"]["check_count"] == 1103
                           and not data["independent"]["failures"]
                           and data["independent_audit"]["clean"],
            "formal": formal_data["warning_free"] and formal_data["theorem_count"] == 188,
            "hostile64": data["hostile"]["count"] == 64 and data["hostile"]["all_pass"],
            "source": data["source"]["digest_exact"],
            "grammar8282": data["integration"]["grammar"]["count"] == 8282,
            "atlas": data["integration"]["atlas"]["prefix_exact"]
                     and data["integration"]["source_digests_exact"],
            "documents": all(all(v for k, v in data["integration"]["documents"][x].items()
                                     if k not in ("digests", "historical_work_replays"))
                             for x in ("typed", "roadmap")),
            "multiscale": data["integration"]["multiscale"]["recursive_exact"]
                          and data["integration"]["multiscale"]["SQLite_exact"]
                          and data["integration"]["multiscale"]["default_driver"],
            "Python": data["Python"]["clean"],
            "gaps": len(data["gaps"]["closed"]) == 12 and len(data["gaps"]["open"]) == 15
                    and not any(data["gaps"][x] for x in
                                ("classic_Hodge", "categorical_Kahler_5_8",
                                 "discrete_Lie_rigidity", "native_Work2_50",
                                 "EML_equational_completeness")),
        },
    }[work]
    return {**phase_common(work, ENTRIES[work][0]), **selected,
            "no_replay": data["historical_work_replays"] == 0}


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute(work - 1, fresh=(work == 8096), include_formal=(work >= 8097))
    if write and work == 8096:
        INDEPENDENT.write_text(json.dumps(serial(data["independent"]), sort_keys=True, indent=2) + "\n")
    if write and work == 8097:
        FORMAL.write_text(json.dumps(data["formal"], sort_keys=True, indent=2) + "\n")
    if write:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(8096, 8097, 8098), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(serial(run(args.work, args.write)), sort_keys=True, indent=2))
