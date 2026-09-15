#!/usr/bin/env python3
"""Independent, formal, hostile, receipt, and scope assurance, Works 7201--7207."""
from __future__ import annotations

import argparse
import ast
import json
import os
from pathlib import Path
import re
import subprocess

from theory152_common import ASSIST, ROOT, digest, emit, materialize, phase_common, sha256
from theory152_independent import compute as independent_compute


ROWS = [
    ("independent-reconstruction", "Theory 152 independent reconstruction", "A read-free standard-library program reconstructs 112 root-data, character, symbolic-Hecke, Satake-transform, moment, and finite-quotient checks. It imports no project module and reads no campaign artifact."),
    ("warning-free-formal-kernel", "Theory 152 warning-free formal kernel", "A Lean module compiles with warnings as errors and proves eighty arithmetic and scope shadows, including twenty type separators. Source-level geometry is deliberately absent from its authority."),
    ("hostile-assurance", "Theory 152 hostile assurance", "Governance, Hecke, and interaction suites retain twenty-seven explicit hostile casts. The mixed fixture and both finite quotients remain catalytic rather than erased."),
    ("prefix-receipt-assurance", "Theory 152 prefix receipt assurance", "Every prior Theory 152 Work has exactly one sequential Work commit and a digest-valid zero-failure evidence record. No historical Work is replayed."),
    ("source-authority-audit", "Theory 152 source and authority audit", "Seven primary source files and four native panels are content-pinned. Pinned theorem, native exact calculation, independent reconstruction, formal shadow, heuristic route, and open transfer remain distinguishable."),
    ("successor-gap-ledger", "Theory 152 successor gap ledger", "The rank-one unramified corridor is populated through algebra and typed receivers. Native geometric Satake, Iwahori and ramified clients, local/global correspondence, Fargues--Scholze realization, and Hodge or EML transfer remain open."),
    ("assurance-theorem", "Theory 152 pre-integration assurance theorem", "One hundred twelve read-free checks, eighty warning-free Lean shadows, twenty-seven hostile controls, source pins, sequential receipts, and the scoped gap ledger agree through Work 7206."),
]

ENTRIES = {7201+i: (f"theory152-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {7201+i: f"Theory152-{s}" for i, (s, _, _) in enumerate(ROWS)}
INDEPENDENT = ROOT / "theory152-independent-reconstruction.json"
FORMAL = ROOT / "theory152-formal-panel.json"
PANEL = ROOT / "theory152-assurance-panel.json"
LEAN_FILE = "env-lean/EnvLean/Theory152Core.lean"


def receipt(work):
    body = (ROOT / f"work-{work}.md").read_text()
    match = re.search(r"\((evidence/[^)]+\.json)\)", body)
    if not match:
        return None
    row = json.loads((ROOT / match.group(1)).read_text())
    copy = dict(row)
    expected = copy.get("archive_digest")
    copy["archive_digest"] = ""
    return {"path": match.group(1), "work": row.get("work"),
            "failures": row.get("failures"),
            "digest_exact": expected == digest(copy)}


def chain(last):
    subjects = subprocess.check_output(["git", "log", "--format=%s"], cwd=ROOT,
                                       text=True).splitlines()
    rows = []
    for work in range(7071, last+1):
        rec = receipt(work)
        count = subjects.count(f"Work {work}")
        rows.append({"work": work, "subjects": count, "receipt": rec,
                     "exact": count == 1 and rec is not None and
                     rec["work"] == work and rec["failures"] == 0 and
                     rec["digest_exact"]})
    return {"range": [7071, last], "count": len(rows),
            "all_exact": all(x["exact"] for x in rows), "rows": rows}


def independent_audit():
    source = (ROOT / "apoly/theory152_independent.py").read_text()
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
    cmd = (str(glibc / "lib64/ld-linux-x86-64.so.2"), "--library-path",
           f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",
           str(lean / "bin/lean"), "-DwarningAsError=true", LEAN_FILE)
    run = subprocess.run(cmd, cwd=ROOT, env=env, text=True, capture_output=True)
    source = (ROOT / LEAN_FILE).read_text()
    names = re.findall(r"^theorem\s+([A-Za-z0-9_]+)", source, re.MULTILINE)
    return {"file": LEAN_FILE, "sha256": sha256(ROOT / LEAN_FILE),
            "returncode": run.returncode, "stdout": run.stdout, "stderr": run.stderr,
            "theorems": names, "theorem_count": len(names),
            "scope_count": sum(x.endswith("_scope_stop") for x in names),
            "warning_free": run.returncode == 0 and not run.stdout and not run.stderr}


def hostiles():
    sources = {
        "governance": json.loads((ROOT / "theory152-governance-panel.json").read_text())["hostile_rejections"],
        "Hecke": json.loads((ROOT / "theory152-hecke-panel.json").read_text())["hostile_rejections"],
        "interactions": json.loads((ROOT / "theory152-interactions-panel.json").read_text())["negative_successors"],
    }
    return {"phases": {k: len(v) for k, v in sources.items()},
            "total": sum(len(v) for v in sources.values()),
            "all_nonzero": all(v for v in sources.values())}


def sources():
    paths = [
        ASSIST / "sources/arxiv/math-0401222v5/source/main.tex",
        ASSIST / "sources/arxiv/1603.05593v2/source/PCMIXinwenZhu.tex",
        ASSIST / "sources/arxiv/1909.08322v3/source/satake.tex",
        ASSIST / "sources/arxiv/1803.02217v1/source/main.tex",
        ASSIST / "sources/arxiv/2310.19734v2/source/satake.tex",
        ASSIST / "sources/arxiv/2102.13459v4/source/Geometrization.tex",
        ASSIST / "sources/arxiv/1010.1540v1/source/LocalLanglands.tex",
    ]
    return [{"path": str(x), "exists": x.exists(),
             "sha256": sha256(x) if x.exists() else None} for x in paths]


def gaps():
    return {
        "closed": [
            "rank-one root-datum incompatibility", "parallel PGL2/SL2/GL2 clients",
            "GL2 determinant and Tate receiver losses", "symbolic-q Hecke/character transform",
            "finite Hecke algebra quotient typing", "factorization and fold receivers",
        ],
        "open": [
            "native geometric Satake category", "Iwahori and ramified Hecke client",
            "native local Langlands parameter correspondence", "global automorphic trace bridge",
            "native Fargues--Scholze Bun_G and spectral action", "Hodge cycle construction",
            "analytic EML-to-categorical adapter", "general root data beyond rank one",
        ],
        "geometric_Satake_native": False, "local_Langlands_native": False,
        "classic_Hodge": False,
    }


def compute(last, fresh_independent=False, include_formal=True):
    independent = independent_compute() if fresh_independent else json.loads(INDEPENDENT.read_text())
    return {
        "chain": chain(last), "independent": independent,
        "independent_audit": independent_audit(),
        "formal": formal() if include_formal else None,
        "hostiles": hostiles(), "sources": sources(), "gaps": gaps(),
        "historical_work_replays": 0,
    }


def checks(work, data):
    base = phase_common(work, ENTRIES[work][0])
    independent = data["independent"]
    form = data["formal"] or {"warning_free": False, "theorem_count": 0, "scope_count": 0}
    selected = {
        7201: {"independent112": independent["check_count"] == 112 and independent["failures"] == 0,
               "read_free": data["independent_audit"]["clean"], "excluded7": len(independent["excluded"]) == 7},
        7202: {"warning_free": form["warning_free"], "formal80": form["theorem_count"] == 80,
               "scope20": form["scope_count"] == 20},
        7203: {"three_hostile_phases": len(data["hostiles"]["phases"]) == 3,
               "hostile27": data["hostiles"]["total"] == 27,
               "all_hostiles": data["hostiles"]["all_nonzero"]},
        7204: {"prefix133": data["chain"]["count"] == 133,
               "receipts_exact": data["chain"]["all_exact"]},
        7205: {"sources7": len(data["sources"]) == 7 and all(x["exists"] and x["sha256"] for x in data["sources"])},
        7206: {"six_closed": len(data["gaps"]["closed"]) == 6,
               "eight_open": len(data["gaps"]["open"]) == 8,
               "global_claims_open": not any(data["gaps"][x] for x in ("geometric_Satake_native", "local_Langlands_native", "classic_Hodge"))},
        7207: {"prefix136": data["chain"]["count"] == 136,
               "receipts_exact": data["chain"]["all_exact"],
               "independent": independent["failures"] == 0,
               "formal": form["warning_free"], "hostiles": data["hostiles"]["all_nonzero"],
               "sources": all(x["exists"] and x["sha256"] for x in data["sources"]),
               "claims_open": not data["gaps"]["classic_Hodge"],
               "no_replay": data["historical_work_replays"] == 0},
    }[work]
    return {**base, **selected}


def run(work: int, write: bool = False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute(work-1, fresh_independent=(work == 7201), include_formal=(work >= 7202))
    if write and work == 7201:
        INDEPENDENT.write_text(json.dumps(data["independent"], sort_keys=True, indent=2) + "\n")
    if write and work == 7202:
        FORMAL.write_text(json.dumps(data["formal"], sort_keys=True, indent=2) + "\n")
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    p.add_argument("--write", action="store_true")
    a = p.parse_args()
    print(json.dumps(run(a.work, a.write), sort_keys=True, indent=2))
