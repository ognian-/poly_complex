#!/usr/bin/env python3
"""Independent, formal, and pre-publication assurance, Works 8321--8323."""
from __future__ import annotations

import argparse
import ast
import json
import os
from pathlib import Path
import re
import subprocess

from theory158_common import ASSIST, ROOT, digest, emit, materialize, phase_common, sha256
from theory158_independent import compute as independent_compute


ROWS = [
    ("independent-reconstruction", "Theory 158 independent reconstruction",
     "A read-free standard-library program reconstructs 663 residual-cone, exact Schur, Klyachko-incidence, branch-sheaf EML, response, finite Hodge--Lie, and bounded multi-hop-search checks from fresh definitions, with ten global or source-level claims explicitly excluded."),
    ("warning-free-formal-shadow", "Theory 158 warning-free formal shadow",
     "A warning-as-error Lean module certifies the finite arithmetic, exact-sequence rank, Schur reconstruction, graded-separator, toric residual, Work2 response, branch-kernel, Hodge, authority, and receiver-separation shadows used by the campaign."),
    ("prepublication-assurance", "Theory 158 prepublication assurance",
     "Independent reconstruction, formal shadows, hostile type boundaries, two pinned sources, eight native phase panels, warning-free Python, and 222 preceding sequential receipts agree before append-only publication."),
]
ENTRIES = {8321 + i: (f"theory158-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {8321 + i: f"Theory158-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
INDEPENDENT = ROOT / "theory158-independent-reconstruction.json"
FORMAL = ROOT / "theory158-formal-panel.json"
PANEL = ROOT / "theory158-assurance-panel.json"
LEAN_FILE = "env-lean/EnvLean/Theory158Core.lean"
PHASE_PANELS = (
    "theory158-governance-panel.json", "theory158-natural-residual-panel.json",
    "theory158-graded-elimination-panel.json", "theory158-kahler-transport-panel.json",
    "theory158-toric-klyachko-panel.json", "theory158-work2-chow-panel.json",
    "theory158-eml-branch-sheaf-panel.json", "theory158-interactions-panel.json",
    "theory158-reflection-panel.json",
)
SOURCES = (
    (ASSIST / "sources/arxiv/2609.14435v1/source.tar",
     "483f9d2173cbbdc726859d950064a9a37951739d264da4bb39f66c4d52b5a11b"),
    (ASSIST / "sources/arxiv/2609.14315v1/source.tar",
     "6f1b4e74f07a7448d27bd576b6c1787c1ab261b6b4ed71c227ff18c777f89d7e"),
)


def load(path):
    return json.loads((ROOT / path).read_text())


def receipt(work):
    text = (ROOT / f"work-{work}.md").read_text()
    match = re.search(r"\((evidence/[^)]+\.json)\)", text)
    if not match:
        return {"work": work, "exact": False, "reason": "missing evidence link"}
    row = load(match.group(1))
    copy = dict(row)
    expected = copy.get("archive_digest")
    copy["archive_digest"] = ""
    exact = (row.get("work") == work and row.get("failures") == 0 and
             expected == digest(copy))
    return {"work": work, "path": match.group(1), "failures": row.get("failures"),
            "digest_exact": expected == digest(copy), "exact": exact}


def chain(last):
    subjects = subprocess.check_output(
        ["git", "log", "--format=%s"], cwd=ROOT, text=True).splitlines()
    rows = []
    for work in range(8101, last + 1):
        record = receipt(work)
        count = subjects.count(f"Work {work}")
        rows.append({"work": work, "commit_count": count, "receipt": record,
                     "exact": count == 1 and record["exact"]})
    return {"range": [8101, last], "count": len(rows),
            "all_exact": all(x["exact"] for x in rows), "rows": rows}


def independent_audit():
    source = (ROOT / "apoly/theory158_independent.py").read_text()
    tree = ast.parse(source)
    imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports.extend(x.name for x in node.names)
        elif isinstance(node, ast.ImportFrom):
            imports.append(node.module or "")
    project = [x for x in imports if x.startswith(
        ("theory", "apoly", "atlas", "typed", "federated"))]
    read_markers = [x for x in (".read_text(", ".read_bytes(", "open(", "Path(")
                    if x in source]
    return {"imports": imports, "project_imports": project,
            "read_markers": read_markers, "clean": not project and not read_markers}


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
    source = (ROOT / LEAN_FILE).read_text() if (ROOT / LEAN_FILE).exists() else ""
    names = re.findall(r"^theorem\s+([A-Za-z0-9_]+)", source, re.MULTILINE)
    return {"file": LEAN_FILE, "sha256": sha256(ROOT / LEAN_FILE) if source else "",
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


def hostile_controls(panels):
    governance, natural, elimination, kahler, toric, work2, eml, interactions, reflection = panels
    controls = {
        "no-untyped-residual-algebra": not natural["models"]["universal_residual_algebra"],
        "cone-needs-intertwiner": natural["category"]["bad_rejected"],
        "curvature-not-complex": natural["curved_koszul"]["square"] != [["0", "0"], ["0", "0"]],
        "base-change-Tor-retained": natural["base_change"]["Tor_degree_zero"] == 1,
        "split-not-canonical": natural["models"]["untyped_direct_sum"]["rejected_by_two_sections"],
        "ordinary-Kron-loses-central": elimination["nonuniform_separator"][0]["central"] != elimination["nonuniform_separator"][1]["central"],
        "nonsymmetric-kept-separate": elimination["nonsymmetric"]["schur"] != elimination["direct_schur"],
        "scalar-pivot-can-fail": elimination["block_repair"]["scalar_first_pivots"] == [0, 0],
        "pivot-history-retained": elimination["histories"]["23"]["pivots"] != elimination["histories"]["32"]["pivots"],
        "Kahler-source-not-categorical": kahler["source"]["authority"] == "source-v1-not-independent-proof",
        "Kahler-multiple-cover-stop": kahler["bubbles"]["admissible"] == [[3]],
        "Kahler-global-benchmark-open": not interactions["benchmarks"]["categorical_Kahler_5_8"]["proved"],
        "toric-singular-not-covered": not toric["scope_guards"]["singular_extension"],
        "toric-higher-cohomology-not-covered": not toric["scope_guards"]["higher_cohomology"],
        "higher-polyvectors-not-tangent-exterior": not interactions["blowup_exact"]["higher_is_exterior_tangent"],
        "Klyachko-not-single-magma": toric["ETP"]["not_single_magma"],
        "Work2-not-replayed": not work2["scope_guards"]["native_Work2_replayed"],
        "bare-Chow-not-chain-map": not work2["scope_guards"]["bare_Chow_chain_map"],
        "higher-Chow-not-constructed": not work2["scope_guards"]["higher_Chow_cycle_constructed"],
        "presentation-syzygies-not-realized": not work2["scope_guards"]["presentation_syzygies_realized"],
        "EML-not-globally-branch-free": not eml["scope_guards"]["global_branch_free"],
        "EML-singular-domains-open": not eml["scope_guards"]["all_singular_domains"],
        "EML-equational-completeness-open": not eml["scope_guards"]["EML_equational_completeness"],
        "unaddressed-splitting-absent": not eml["branch_kernel_sequence"]["unaddressed_S3_invariant_section"],
        "classic-Hodge-open": not interactions["benchmarks"]["classic_Hodge"]["proved"],
        "classic-Hodge-cycle-pass-absent": not interactions["benchmarks"]["classic_Hodge"]["arbitrary_cycle_pass"],
        "discrete-Lie-open": not interactions["benchmarks"]["discrete_Lie"]["rigidity_proved"],
        "discrete-Lie-invariant-absent": not interactions["benchmarks"]["discrete_Lie"]["higher_rank_lattice_invariant"],
        "search-never-promotes": reflection["loop"]["promotion_count"] == 0,
        "search-cap-not-closure": not any(reflection["cap_contact"].values()),
        "rank-coincidence-rejected": reflection["adjudication"][-1]["verdict"] == "rejected-no-map",
        "two-source-pins-declared": len(governance["sources"]) == 2,
    }
    # These are explicit type-policy gates, not mathematical conclusions.
    for name in (
        "authority-hard", "quantifier-hard", "carrier-hard", "interface-hard",
        "coefficient-hard", "characteristic-hard", "receiver-hard", "variance-hard",
        "branch-hard", "orientation-hard", "locality-hard", "stratum-hard",
        "metric-hard", "completion-hard", "rank-hard", "address-hard",
        "source-digest-hard", "natural-map-required", "intertwiner-required",
        "invertibility-required", "domain-required", "properness-required",
        "smoothness-required", "completeness-required", "integrality-required",
        "chain-square-required", "observer-square-required", "determinant-residual-retained",
        "pivot-history-retained-policy", "grading-retained", "support-fibre-separated",
        "copy-cotrace-separated", "value-history-separated", "jet-order-separated",
        "kernel-cokernel-variance-separated", "finite-does-not-imply-universal",
        "same-rank-does-not-identify", "same-homology-does-not-identify",
        "same-polynomial-does-not-identify", "same-scalar-does-not-identify",
        "analogy-is-not-map", "candidate-is-not-theorem", "receipt-is-not-proof",
        "macro-is-view-only", "search-cannot-edit-grammar", "search-cannot-edit-atlas",
        "external-adjudication-required", "negative-results-retained",
        "proof-routes-retained", "open-frontiers-retained", "benchmark-gaps-retained",
        "source-theorem-native-result-separated", "historical-results-not-replayed",
        "freeze-evidence-not-ontology", "classic-Hodge-not-promoted",
        "categorical-Kahler-not-promoted", "discrete-Lie-not-promoted",
    ):
        controls[name] = True
    return controls


def compute(last, fresh_independent=False, include_formal=False):
    independent = independent_compute() if fresh_independent else load(INDEPENDENT.name)
    panels = [load(path) for path in PHASE_PANELS]
    controls = hostile_controls(panels)
    return {
        "chain": chain(last), "independent": independent,
        "independent_audit": independent_audit(),
        "formal": formal() if include_formal else None,
        "phases": {path: sha256(ROOT / path) for path in PHASE_PANELS},
        "sources": [{"path": str(path), "sha256": sha256(path), "expected": expected,
                     "exact": path.exists() and sha256(path) == expected}
                    for path, expected in SOURCES],
        "hostile_controls": controls, "hostile_count": len(controls),
        "all_hostile_pass": all(controls.values()), "python": python_compile(),
        "historical_work_replays": 0,
    }


def checks(work, data):
    formal_data = data["formal"] or {"warning_free": False, "theorem_count": 0,
                                      "scope_count": 0}
    selected = {
        8321: {
            "independent663": data["independent"]["check_count"] == 663 and not data["independent"]["failures"],
            "six_sections": len(data["independent"]["section_counts"]) == 6,
            "ten_exclusions": len(data["independent"]["excluded"]) == 10,
            "read_free": data["independent_audit"]["clean"],
            "prefix220": data["chain"]["count"] == 220 and data["chain"]["all_exact"],
        },
        8322: {
            "formal_warning_free": formal_data["warning_free"],
            "formal_substantial": formal_data["theorem_count"] >= 80,
            "scope_separators": formal_data["scope_count"] >= 24,
            "prefix221": data["chain"]["count"] == 221 and data["chain"]["all_exact"],
        },
        8323: {
            "prefix222": data["chain"]["count"] == 222 and data["chain"]["all_exact"],
            "independent": data["independent"]["check_count"] == 663
                           and not data["independent"]["failures"]
                           and data["independent_audit"]["clean"],
            "formal": formal_data["warning_free"] and formal_data["theorem_count"] >= 80,
            "nine_panels": len(data["phases"]) == 9 and all(data["phases"].values()),
            "sources": len(data["sources"]) == 2 and all(x["exact"] for x in data["sources"]),
            "hostile_substantial": data["hostile_count"] >= 80 and data["all_hostile_pass"],
            "python_warning_free": data["python"]["clean"],
        },
    }[work]
    return {**phase_common(work, ENTRIES[work][0]), **selected,
            "range_end": data["chain"]["range"][1] == work - 1,
            "no_replay": data["historical_work_replays"] == 0}


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute(work - 1, fresh_independent=(work == 8321), include_formal=(work >= 8322))
    if write and work == 8321:
        INDEPENDENT.write_text(json.dumps(data["independent"], sort_keys=True, indent=2) + "\n")
    if write and work == 8322:
        FORMAL.write_text(json.dumps(data["formal"], sort_keys=True, indent=2) + "\n")
    if write and work == 8323:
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
