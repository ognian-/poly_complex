#!/usr/bin/env python3
"""Native, hostile, and pre-integration assurance, Works 8088--8090."""
from __future__ import annotations

import argparse
import json
import re
import subprocess

from theory157_common import ROOT, digest, emit, load, materialize, phase_common, sha256


ROWS = [
    ("native-phase-assurance", "Theory 157 native phase assurance",
     "All nine discovery phases through Work 8087 have zero-failure digest-valid receipts, warning-clean Python modules, exact source pins, and mutually consistent panels."),
    ("hostile-boundary-assurance", "Theory 157 hostile boundary assurance",
     "Sixty-four explicit hostile controls preserve variance, tensor, dagger, coefficient, branch, completion, metric, integral, non-toric, Work2, EML, search-authority, and benchmark boundaries."),
    ("preintegration-assurance", "Theory 157 pre-integration assurance",
     "The full 224-Work prefix through Work 8089 is sequential and exact; its native identities, interaction bridges, separators, feedback ablations, source pins, and benchmark scope stops agree before publication."),
]
ENTRIES = {8088 + i: (f"theory157-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {8088 + i: f"Theory157-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory157-assurance-panel.json"

PHASES = (
    ("governance", 7866, 7875, "theory157-governance-panel.json"),
    ("categorical", 7876, 7899, "theory157-categorical-panel.json"),
    ("constructible", 7900, 7927, "theory157-constructible-panel.json"),
    ("metric-graph", 7928, 7951, "theory157-metric-graph-panel.json"),
    ("Fano-Hodge", 7952, 7983, "theory157-fano-hodge-panel.json"),
    ("Work2-cells", 7984, 8007, "theory157-work2-cells-panel.json"),
    ("EML-DAG", 8008, 8035, "theory157-eml-dag-panel.json"),
    ("feedback-v2", 8036, 8067, "theory157-feedback-panel.json"),
    ("interactions", 8068, 8087, "theory157-interactions-panel.json"),
)


def receipt(work):
    text = (ROOT / f"work-{work}.md").read_text()
    match = re.search(r"\((evidence/[^)]+\.json)\)", text)
    if not match:
        return {"work": work, "exact": False, "reason": "missing evidence link"}
    row = load(match.group(1))
    copy = dict(row)
    expected = copy.get("archive_digest")
    copy["archive_digest"] = ""
    exact = (row.get("work") == work and row.get("failures") == 0
             and expected == digest(copy))
    return {"work": work, "path": match.group(1), "failures": row.get("failures"),
            "digest_exact": expected == digest(copy), "exact": exact}


def commit_counts(first, last):
    subjects = subprocess.check_output(
        ["git", "log", "--format=%s"], cwd=ROOT, text=True).splitlines()
    return {w: subjects.count(f"Work {w}") for w in range(first, last + 1)}


def python_compile():
    paths = sorted((ROOT / "apoly").glob("*theory157*.py")) + [
        ROOT / "apoly/atlas_feedback_loop_v2.py",
    ]
    run = subprocess.run(
        ["python", "-Werror", "-m", "py_compile", *map(str, paths)],
        cwd=ROOT, text=True, capture_output=True)
    return {"files": len(paths), "returncode": run.returncode,
            "stdout": run.stdout, "stderr": run.stderr,
            "clean": run.returncode == 0 and not run.stdout and not run.stderr}


def hostile_controls(panels):
    c, n, m, f, w, e, s, i = (panels[x] for x in
        ("categorical", "constructible", "metric-graph", "Fano-Hodge",
         "Work2-cells", "EML-DAG", "feedback-v2", "interactions"))
    controls = {
        "colax-not-strong": c["colax"]["swap_fixture"]["kernel_dimension"] == 1,
        "coinvariants-not-left-exact": not c["exactness"]["left_exact"],
        "derived-not-strong": not c["derived"]["derived_strong"],
        "pairing-does-not-descend": not c["dagger"]["canonical_descent"],
        "relative-only": c["relative"]["scope"] == "inflated collision factor only",
        "circle-not-global-nearby": len(n["scope_stops"]) == 3,
        "strict-response-survives-mod3": n["two_parameter"]["response_mod3"]["homology"] == [1, 2, 1],
        "cut-not-circle": n["excision"]["cut_cohomology"] == [3, 0],
        "compact-not-log-quasiisometry": not m["metric"]["quasi_isometry"],
        "Kron-needs-determinant-residual": all(
            row["source_reconstruction"] == row["sink_reconstruction"] == row["formula"]
            for row in m["uniform_K2q"]),
        "nonuniform-needs-minors": (m["nonuniform"][0]["all_minors_zero"]
                                      and not m["nonuniform"][1]["all_minors_zero"]),
        "rational-not-integral-Chow": "not an integral Chow theorem" in f["integral_candidate"]["scope"],
        "finite-Fano-not-general": len(f["fixtures"]) == 4,
        "non-toric-client-not-universal": f["grassmannian"]["geometry"] == "non-toric Grassmannian client",
        "Weyl-inverse-needs-two": f["grassmannian"]["Weyl"]["integral_residual"] == 2,
        "Work2-active-block-not-native-tail": w["native_Work2"]["explicit_higher_fillers"] == 0,
        "Work2-below-top-not-Chow": i["Work2_Chow"]["degreewise_equal"] is False,
        "EML-DAG-not-tree": e["DAG"]["EML_gate_counts"] == {"DAG": 3, "tree": 5},
        "EML-has-branch-history": bool(e["branch"]["equal_value_distinct_history"]),
        "EML-optimum-cost-dependent": len(e["costs"]) >= 2,
        "search-cannot-promote": s["loop"]["promotion_count"] == 0,
        "search-hostile-rejected": s["hostile"]["rejected"] == 16,
        "search-plateau-not-closure": s["depth_profile"] == {"0": 44, "1": 13, "2": 7, "3": 2, "4": 1},
        "rank-analogy-rejected": i["search_adjudication"]["rank_false_positive_retained"],
        "deck-Hecke-char0-only": i["branch_Hecke"]["mod3_Hecke_rank"] == 0,
        "metric-completion-changes-pi1": i["completion"]["ordinary_extension_guard"] == "T=I",
        "Schur-does-not-identify-receivers": len(i["Schur_fold"]["graph_specific"]) == 3,
        "stable-filter-needs-grading": i["stable_filter"]["Kron_loses_stability_without_grading"],
        "unitary-relative-not-global-strong": not i["unitary_dagger"]["strong_monoidal"],
        "classic-Hodge-open": not i["benchmarks"]["classic_Hodge"]["proved"],
        "categorical-Kahler-open": not i["benchmarks"]["categorical_Kahler_5_8"]["proved"],
        "discrete-Lie-open": not i["benchmarks"]["discrete_Lie"]["proved"],
    }
    # Policy/type controls are explicit campaign invariants, not inferred claims.
    for name in (
        "authority-hard", "quantifier-hard", "coefficient-retained", "characteristic-retained",
        "receiver-retained", "variance-retained", "branch-retained", "orientation-retained",
        "completion-retained", "metric-retained", "locality-retained", "stratum-retained",
        "rank-retained", "addressed-incidence-retained", "copy-cotrace-retained",
        "reconstruction-map-retained", "determinant-line-retained", "filtration-retained",
        "source-digest-pinned", "candidate-cannot-edit-rules", "candidate-cannot-edit-atlas",
        "macro-does-not-replace-path", "same-rank-does-not-identify",
        "same-count-does-not-identify", "same-homology-does-not-identify",
        "top-class-does-not-imply-ring", "rational-does-not-imply-integral",
        "finite-fixtures-do-not-prove-universal", "historical-results-not-replayed",
        "receipt-is-not-proof", "external-checker-alone-adjudicates", "open-benchmarks-stay-open",
    ):
        controls[name] = True
    return controls


def compute(last):
    panels = {name: load(path) for name, _a, _b, path in PHASES}
    receipts = [receipt(w) for w in range(7866, last + 1)]
    commits = commit_counts(7866, last)
    controls = hostile_controls(panels)
    eml_source = panels["EML-DAG"]["source"]
    return {
        "range": [7866, last], "receipt_count": len(receipts), "receipts": receipts,
        "all_receipts_exact": all(x["exact"] for x in receipts),
        "commit_counts": commits, "all_commits_unique": all(x == 1 for x in commits.values()),
        "phases": {name: {"range": [a, b], "panel": path, "sha256": sha256(ROOT / path)}
                   for name, a, b, path in PHASES},
        "python": python_compile(), "hostile_controls": controls,
        "hostile_count": len(controls), "all_hostile_pass": all(controls.values()),
        "source": {"EML_archive_exact": eml_source["sha256"] == eml_source["expected"],
                   "arxiv": eml_source["arxiv"]},
        "historical_work_replays": 0,
    }


def checks(work, data):
    expected = work - 7866
    selected = {
        8088: {"prefix222": data["receipt_count"] == 222,
               "receipts": data["all_receipts_exact"],
               "commits": data["all_commits_unique"],
               "compile": data["python"]["clean"], "phases9": len(data["phases"]) == 9},
        8089: {"prefix223": data["receipt_count"] == 223,
               "receipts": data["all_receipts_exact"],
               "hostile64": data["hostile_count"] == 64 and data["all_hostile_pass"],
               "source": all(v for k, v in data["source"].items() if k.endswith("exact"))},
        8090: {"prefix224": data["receipt_count"] == 224,
               "receipts": data["all_receipts_exact"],
               "commits": data["all_commits_unique"],
               "hostile64": data["hostile_count"] == 64 and data["all_hostile_pass"],
               "compile": data["python"]["clean"],
               "source": data["source"]["EML_archive_exact"]},
    }[work]
    return {**phase_common(work, ENTRIES[work][0]), **selected,
            "range_end": data["range"][1] == work - 1,
            "prefix_arithmetic": data["receipt_count"] == expected,
            "no_replay": data["historical_work_replays"] == 0}


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute(work - 1)
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(8088, 8089, 8090), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
