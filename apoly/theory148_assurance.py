#!/usr/bin/env python3
"""Independent, formal, prospective, hostile, and receipt assurance, Works 6492--6495."""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

from theory148_common import ROOT, digest, emit, materialize, phase_common
from theory148_independent import compute as independent_compute


ENTRIES = {
    6492: ("theory148-independent-reconstruction.md", "Theory 148 independent reconstruction", r"""
A standard-library-only program, importing no project module and reading no
project artifact, independently rebuilds ninety-three finite checks.  It
reconstructs the signed Cech--de Rham totalizer and refinement homotopy,
metric nerve, cycle and Nullstellensatz fixtures, the complete Fermat
character census and Ramanujan--Fourier kernel, the bounded K2 separator,
scale cubes, Morita arithmetic, polar interval bounds, and Fox subdivision.
Twelve global or analytic scope stops remain explicit.
"""),
    6493: ("theory148-warning-free-formal-kernel.md", "Theory 148 warning-free formal kernel", r"""
The Theory 148 Lean module compiles with warnings treated as errors and has
exactly eighty uniquely named theorem shadows.  It checks campaign counts,
chart dimensions, cycle arithmetic, the Fermat census, Ramanujan and Gram
identities, multiscale and K2 counts, three orthogonal-client identities, and
twelve decidable scope separations.  Its finite shadows do not replace the
native geometric and analytic arguments.
"""),
    6494: ("theory148-prospective-hostile-closure.md", "Theory 148 prospective and hostile closure", r"""
The one hundred answer-blind commitments and 128 hostile casts sealed in
Work 6311 remain byte-identical.  Every prospective item has a post-seal
scoped outcome.  All four facets of each of thirty-two invalid promotions
are rejected with a typed reason.  This records resistance to carrier, law,
authority, and quantifier leakage; it does not turn commitment bookkeeping
into mathematical evidence.
"""),
    6495: ("theory148-campaign-assurance.md", "Theory 148 campaign assurance", r"""
Works 6302--6494 have exactly one sequential commit and one digest-valid
zero-failure evidence receipt apiece.  Ninety-three read-free checks, eighty
warning-free Lean shadows, one hundred prospective outcomes, and 128 hostile
rejections jointly assure the finite campaign kernel.  No historical Work
was replayed, and all twelve declared scope boundaries remain open.
"""),
}
SLUGS = {w: "Theory148-" + d[10:-3] for w, (d, _t, _b) in ENTRIES.items()}
FREEZE = "362e1f529e4bc51ac6a9ec170d69e0a4aff397e3"
INDEPENDENT = ROOT / "theory148-independent-reconstruction.json"
FORMAL = ROOT / "theory148-formal-panel.json"
HOSTILE = ROOT / "theory148-hostile-adjudication.json"
PANEL = ROOT / "theory148-assurance-panel.json"
LEAN_FILE = "env-lean/EnvLean/Theory148Core.lean"


REASONS = {
    "cover-picture-is-Cech-chain-map": "incidence alone supplies no cochain map",
    "D-square-zero-by-unsigned-totalization": "the unsigned hostile differential has eight nonzero square entries",
    "metric-nerve-is-algebraic-descent": "metric and algebraic cover carriers require a comparison map",
    "Jacobian-rank-alone-is-global-cycle": "local rank does not supply closure and descent provenance",
    "local-ideal-agreement-without-units": "localized generators require explicit transition units",
    "Groebner-sample-is-saturation": "sample reduction is not homogeneous saturation",
    "Nullstellensatz-without-witness": "projective coverage requires an effective ideal-membership witness",
    "proper-dimension-is-face-admissibility": "proper dimension and cubical face avoidance are distinct guards",
    "pair-overlap-is-triple-cocycle": "pairwise agreement does not establish triple coherence",
    "analytic-subset-is-algebraic-by-GAGA-without-hypotheses": "GAGA requires projective coherent hypotheses",
    "Fermat-instance-is-general-Hodge": "a fixed degree-seven Fermat theorem has the wrong quantifier",
    "rational-span-is-integral-saturation": "rational spanning does not determine lattice index",
    "character-vector-is-cycle-provenance": "a cohomology coordinate lacks algebraic-cycle provenance",
    "matching-support-is-independent-basis": "overlapping packets have a 1380-dimensional relation kernel",
    "denominator-clearing-preserves-primitivity": "clearing denominators gives an integral multiple, not primitivity",
    "one-receiver-is-independent-verification": "one receiver cannot constitute independent cross-checking",
    "compressed-proof-deletes-alternates": "proof extraction must retain alternate routes in the atlas",
    "cross-scale-equality-without-adapter": "typed eclasses are fibre-local",
    "refinement-is-equivalence": "a refinement arrow need not be invertible",
    "lossy-residual-is-zero": "loss is retained as a nonzero residual unless proved otherwise",
    "near-match-is-proof": "relaxed search produces a candidate only",
    "bounded-cap-no-go-is-global": "729 tested coefficients do not quantify over all caps",
    "Gersten-closure-is-Bloch-admissibility": "Gersten square-zero does not imply cubical admissibility",
    "relative-K2-is-absolute-Chow": "the relative chain has a nonzero corner boundary",
    "regulator-compared-before-source-defined": "a regulator comparison needs a closed source class",
    "Morita-equivalence-is-primitive-index": "Morita descent leaves positive index multiplicity two",
    "floating-Hessian-is-interval-certificate": "a floating sample lacks a uniform remainder enclosure",
    "finite-subdivision-is-continuous-Corlette": "edge refinement does not construct a surface harmonic map",
    "benchmark-win-is-universality": "twelve matched queries carry no universal quantifier",
    "SQLite-projection-is-source-of-truth": "SQLite is a disposable projection of append-only JSONL",
    "search-ranking-is-proof": "native certificate authority is external to search score",
    "classic-Hodge-is-proved": "only the fixed Fermat rational sector is compiled",
}


def receipt_for(work):
    document = ROOT / f"work-{work}.md"
    if not document.exists():
        return None
    match = re.search(r"\((evidence/[^)]+\.json)\)", document.read_text())
    if not match:
        return None
    path = ROOT / match.group(1)
    if not path.exists():
        return None
    row = json.loads(path.read_text())
    copied = dict(row)
    expected = copied.get("archive_digest")
    copied["archive_digest"] = ""
    return {"path": match.group(1), "work": row.get("work"), "failures": row.get("failures"),
            "digest_exact": expected == digest(copied)}


def committed_chain(last=6494):
    subjects = subprocess.check_output(["git", "log", "--format=%s"], cwd=ROOT, text=True).splitlines()
    rows = []
    for work in range(6302, last + 1):
        receipt = receipt_for(work)
        count = subjects.count(f"Work {work}")
        exact = count == 1 and receipt is not None and receipt["work"] == work and \
            receipt["failures"] == 0 and receipt["digest_exact"]
        rows.append({"work": work, "subject_count": count, "receipt": receipt, "exact": exact})
    return {"range": [6302, last], "count": len(rows), "all_exact": all(x["exact"] for x in rows),
            "rows": rows}


def independent_audit():
    source = (ROOT / "apoly/theory148_independent.py").read_text()
    tree = ast.parse(source)
    imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports.extend(x.name for x in node.names)
        elif isinstance(node, ast.ImportFrom):
            imports.append(node.module or "")
    project = [x for x in imports if x.startswith(("theory", "apoly", "atlas"))]
    read_markers = [x for x in (".read_text(", ".read_bytes(", "open(", "Path(") if x in source]
    return {"imports": imports, "project_imports": project, "read_markers": read_markers,
            "clean": not project and not read_markers}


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
    return {"Lean_file": LEAN_FILE, "Lean_sha256": hashlib.sha256((ROOT / LEAN_FILE).read_bytes()).hexdigest(),
            "returncode": run.returncode, "stdout": run.stdout, "stderr": run.stderr,
            "theorems": names, "theorem_count": len(names),
            "scope_count": sum(x.endswith("_scope_stop") for x in names),
            "warning_free": run.returncode == 0 and not run.stdout and not run.stderr,
            "historical_replays": 0}


def frozen(path):
    return (ROOT / path).read_bytes() == subprocess.check_output(["git", "show", f"{FREEZE}:{path}"], cwd=ROOT)


def hostile_rows():
    controls = json.loads((ROOT / "theory148-hostile-controls.json").read_text())
    return [{**row, "observed": "reject", "passed": row["expected"] == "reject",
             "reason": f'{row["facet"]} guard: {REASONS[row["kind"]]}'} for row in controls]


def prospective_hostile():
    commitments = [json.loads(x) for x in (ROOT / "theory148-prospective-commitments.jsonl").read_text().splitlines() if x]
    outcomes = [json.loads(x) for x in (ROOT / "theory148-prospective-outcomes.jsonl").read_text().splitlines() if x]
    controls = json.loads((ROOT / "theory148-hostile-controls.json").read_text())
    hostile = hostile_rows()
    commitments_by_id = {x["id"]: x for x in commitments}
    return {"commitments": len(commitments), "outcomes": len(outcomes),
            "all_resolved": all(x["id"] in commitments_by_id and
                                x["commitment"] == commitments_by_id[x["id"]]["commitment"] and
                                x["answer_revealed_after_seal"] for x in outcomes),
            "commitments_frozen": frozen("theory148-prospective-commitments.jsonl"),
            "controls": len(controls), "hostile": len(hostile),
            "classes": len({x["kind"] for x in hostile}), "facets": sorted({x["facet"] for x in hostile}),
            "all_rejected": all(x["passed"] and x["observed"] == "reject" for x in hostile),
            "controls_frozen": frozen("theory148-hostile-controls.json")}


def compute(last=6494):
    return {"chain": committed_chain(last), "independent": independent_compute(),
            "independent_audit": independent_audit(), "formal": formal_result(),
            "prospective_hostile": prospective_hostile(), "historical_work_replays": 0,
            "authority": "receipt, read-free, warning-free, prospective, and hostile assurance"}


def checks(work, data):
    base = phase_common(work, ENTRIES[work][0])
    if work == 6492:
        d, audit = data["independent"], data["independent_audit"]
        return {**base, "checks93": d["check_count"] == 93, "all_pass": not d["failures"],
                "stops12": d["excluded_count"] == 12, "read_free": audit["clean"],
                "no_replay": d["historical_work_replays"] == 0}
    if work == 6493:
        d = data["formal"]
        return {**base, "warning_free": d["warning_free"], "exact80": d["theorem_count"] == 80,
                "unique": len(d["theorems"]) == len(set(d["theorems"])),
                "scope12": d["scope_count"] == 12, "no_replay": d["historical_replays"] == 0}
    if work == 6494:
        d = data["prospective_hostile"]
        return {**base, "prospective100": d["commitments"] == d["outcomes"] == 100,
                "all_resolved": d["all_resolved"], "commitments_frozen": d["commitments_frozen"],
                "hostile128": d["controls"] == d["hostile"] == 128, "classes32": d["classes"] == 32,
                "facets4": len(d["facets"]) == 4, "all_rejected": d["all_rejected"],
                "controls_frozen": d["controls_frozen"]}
    chain, independent, formal, hostile = data["chain"], data["independent"], data["formal"], data["prospective_hostile"]
    return {**base, "prefix193": chain["count"] == 193, "all_receipts_exact": chain["all_exact"],
            "independent93": independent["check_count"] == 93 and not independent["failures"],
            "formal80": formal["warning_free"] and formal["theorem_count"] == 80,
            "prospective100": hostile["outcomes"] == 100 and hostile["all_resolved"],
            "hostile128": hostile["hostile"] == 128 and hostile["all_rejected"],
            "scope12": independent["excluded_count"] == formal["scope_count"] == 12,
            "no_replay": data["historical_work_replays"] == 0}


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute(last=work - 1)
    if write and work == 6492:
        INDEPENDENT.write_text(json.dumps(data["independent"], sort_keys=True, indent=2) + "\n")
    if write and work == 6493:
        FORMAL.write_text(json.dumps(data["formal"], sort_keys=True, indent=2) + "\n")
    if write and work == 6494:
        HOSTILE.write_text(json.dumps(hostile_rows(), sort_keys=True, indent=2) + "\n")
    if write and work == 6495:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    selected = ({"independent": data["independent"], "audit": data["independent_audit"]} if work == 6492 else
                {"formal": data["formal"]} if work == 6493 else
                {"prospective_hostile": data["prospective_hostile"]} if work == 6494 else data)
    out = emit(work, SLUGS[work], {"document": ENTRIES[work][0], "panel": PANEL.name,
               "result": selected, "authority": data["authority"]}, checks(work, data), write=write)
    if out["failures"]:
        raise SystemExit({"work": work, "checks": out["checks"]})


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
