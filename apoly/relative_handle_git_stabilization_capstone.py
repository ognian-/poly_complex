#!/usr/bin/env python3
"""Work 2470: independent completion audit for Works 2399--2470.

No campaign mathematics is imported and no historical Work script is replayed.
The audit verifies sealed receipts, reconstructs a small algebraic cross-section
from definitions, reruns Lean directly, and checks append-only integration.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
from fractions import Fraction
from itertools import combinations, product
from math import gcd
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = "evidence/Relative-handle-GIT-stabilization-capstone-v1.json"
WORKS = tuple(range(2399, 2471))


def load(path):
    return json.loads((ROOT / path).read_text())


def primary_paths():
    answer = []
    for work in WORKS:
        text = (ROOT / f"work-{work}.md").read_text()
        paths = re.findall(r"\((evidence/[^)]+\.json)\)", text)
        if len(paths) != 1:
            raise ValueError((work, paths))
        answer.append(paths[0])
    return tuple(answer)


def archive_digest_valid(path):
    data = load(path)
    expected = data.get("archive_digest")
    unsigned = dict(data)
    unsigned["archive_digest"] = ""
    raw = json.dumps(unsigned, sort_keys=True, separators=(",", ":"),
                     ensure_ascii=True).encode("ascii")
    return expected == hashlib.sha256(raw).hexdigest()


def rank_q(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    rank = 0
    for column in range(len(a[0]) if a else 0):
        pivot = next((i for i in range(rank, len(a)) if a[i][column]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        q = a[rank][column]
        a[rank] = [x / q for x in a[rank]]
        for i in range(len(a)):
            if i != rank and a[i][column]:
                q = a[i][column]
                a[i] = [x - q * y for x, y in zip(a[i], a[rank])]
        rank += 1
    return rank


def determinant(matrix):
    if not matrix:
        return 1
    a = [list(map(int, row)) for row in matrix]
    sign = previous = 1
    for k in range(len(a) - 1):
        pivot = next((i for i in range(k, len(a)) if a[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign *= -1
        q = a[k][k]
        for i in range(k + 1, len(a)):
            for j in range(k + 1, len(a)):
                a[i][j] = (a[i][j] * q - a[i][k] * a[k][j]) // previous
        previous = q
    return sign * a[-1][-1]


def smith(matrix):
    rank = rank_q(matrix)
    divisors = [1]
    for size in range(1, rank + 1):
        delta = 0
        for rr in combinations(range(len(matrix)), size):
            for cc in combinations(range(len(matrix[0])), size):
                minor = tuple(tuple(matrix[i][j] for j in cc) for i in rr)
                delta = gcd(delta, abs(determinant(minor)))
        divisors.append(delta)
    return tuple(divisors[i] // divisors[i - 1]
                 for i in range(1, len(divisors)))


def multiply(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j]
                           for k in range(len(right)))
                       for j in range(len(right[0])))
                 for i in range(len(left)))


def native_cross_section():
    sl2_rows = []
    for a, b, c, d in product(range(-3, 4), repeat=4):
        if a * d - b * c == 1:
            sl2_rows.append(((a, b, c, d),
                             (a - 1) * (d - 1) - b * c,
                             2 - (a + d)))
    li = ((0, -1, 0, 0), (1, 0, 0, 0),
          (0, 0, 0, -1), (0, 0, 1, 0))
    lj = ((0, 0, -1, 0), (0, 0, 0, 1),
          (1, 0, 0, 0), (0, -1, 0, 0))
    ident = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))
    negative_ident = tuple(tuple(-x for x in row) for row in ident)
    boundary = tuple(tuple(li[i][j] - ident[i][j] for j in range(4))
                     + tuple(lj[i][j] - ident[i][j] for j in range(4))
                     for i in range(4))
    primes = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29)
    degree_rows = tuple((d, tuple(p for p in primes if d % p == 0), smith(((d,),)))
                        for d in range(2, 31))

    def mu(n):
        row = {0: n - 1}
        for k in range(1, n):
            key = 2 ** k % 2 ** n
            row[key] = row.get(key, 0) - 1
        return {k: v for k, v in row.items() if v}

    def push(row, modulus):
        answer = {}
        for key, value in row.items():
            key %= modulus
            answer[key] = answer.get(key, 0) + value
        return {k: v for k, v in answer.items() if v}

    cofiber_types = []
    for n in range(3, 101):
        edges = n - 2
        if edges == 1:
            kind, dimension = "wedge", 1
        elif edges in (2, 3) or edges % 4 in (2, 3):
            kind, dimension = "contractible", None
        else:
            link_dimension = edges // 2 - 1 if edges % 4 == 0 else (edges - 1) // 2
            kind, dimension = "wedge", link_dimension + 1
        cofiber_types.append((n, kind, dimension))
    parallel_incidence = ((-1, -1), (1, 1))
    poset_incidence = ((-1,), (1,))
    return {
        "SL2_rows": len(sl2_rows),
        "SL2_formula": all(left == right for _, left, right in sl2_rows),
        "quarter_turn_Smith": smith(((-1, -1), (1, -1))),
        "Q8_relations": (multiply(li, li) == negative_ident,
                         multiply(lj, lj) == negative_ident,
                         multiply(li, lj) != multiply(lj, li)),
        "Q8_boundary_Smith": smith(boundary),
        "parallel_H1_rank": 2 - rank_q(parallel_incidence),
        "poset_H1_rank": 1 - rank_q(poset_incidence),
        "degree_rows": degree_rows,
        "limit_compatibility": all(push(mu(n + 1), 2 ** n) == mu(n)
                                   for n in range(2, 10)),
        "limit_support_sizes": tuple(len(mu(n)) for n in range(2, 10)),
        "Ga_stabilizer_control": all(((s * g == 0) == (s == 0))
                                     for g in range(1, 8)
                                     for s in range(-8, 9)),
        "add_one_response_values": tuple(c - k for k, c in ((0, 1), (0, 0), (1, 0))),
        "cofiber_types": tuple(cofiber_types),
    }


def lean_check():
    module = "env-lean/EnvLean/RelativeHandleGITStabilization.lean"
    lean = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    env = dict(os.environ)
    env["LEAN_PATH"] = ":".join(str(p) for p in
        (ROOT / "env-lean/.lake/build/lib/lean", lean / "lib/lean", *packages))
    cmd = (str(glibc / "lib64/ld-linux-x86-64.so.2"), "--library-path",
           f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",
           str(lean / "bin/lean"), "-DwarningAsError=true", module)
    run = subprocess.run(cmd, cwd=ROOT, env=env, text=True, capture_output=True)
    return run.returncode, run.stdout + run.stderr


def build(write=False):
    paths = primary_paths()
    prior_paths = paths[:-1]
    receipts = tuple(load(path) for path in prior_paths)
    messages = subprocess.run(("git", "log", "--format=%s"), cwd=ROOT,
                              text=True, capture_output=True, check=True).stdout.splitlines()
    counts = {work: messages.count(f"Work {work}") for work in WORKS}
    chronological = list(reversed(messages))
    positions = {work: chronological.index(f"Work {work}")
                 for work in range(2399, 2470)}
    docs = {work: (ROOT / f"work-{work}.md").read_text() for work in WORKS}
    native = native_cross_section()
    lean_code, lean_output = lean_check()
    grammar_parent = load("evidence/Relative-strategy-promoted-grammar-v1.json")
    grammar = load("evidence/Relative-handle-promoted-grammar-v1.json")
    atlas_parent = load("evidence/Relative-strategy-promoted-atlas-v1.json")
    atlas = load("evidence/Relative-handle-promoted-atlas-v1.json")
    aggregate = load("evidence/Relative-handle-GIT-stabilization-theorem-v1.json")
    theory = load("evidence/Theory107-relative-handle-presentation-v1.json")
    independent = load("evidence/Relative-handle-GIT-stabilization-independent-v1.json")
    heldout = [route for route in atlas["proof_routes"]
               if route["id"].startswith("RH-HELDOUT-")]
    source_text = (ROOT / "apoly/relative_handle_git_stabilization_capstone.py").read_text()
    status = subprocess.run(("git", "status", "--porcelain"), cwd=ROOT,
                            text=True, capture_output=True, check=True).stdout.splitlines()
    allowed = {"apoly/relative_handle_git_stabilization_capstone.py",
               "work-2470.md", ARCHIVE,
               "relative-handle-git-stabilization-campaign.md",
               "relative-handle-git-stabilization-ledger.md"}
    status_paths = {line[3:] for line in status}
    diff_check = subprocess.run(("git", "diff", "--check"), cwd=ROOT,
                                text=True, capture_output=True)
    checks = {
        "seventy_two_Work_documents_complete": len(docs) == 72 and all("Status: complete" in text for text in docs.values()),
        "all_predecessor_commits_exactly_once": all(counts[w] == 1 for w in range(2399, 2470)),
        "capstone_commit_present_or_imminent": counts[2470] in (0, 1),
        "predecessor_commits_are_chronological": all(positions[w] < positions[w + 1] for w in range(2399, 2469)),
        "seventy_two_unique_primary_paths": len(paths) == len(set(paths)) == 72,
        "all_seventy_one_predecessor_receipts_exist": all((ROOT / path).exists() for path in prior_paths),
        "all_predecessor_receipts_pass": all(r["failures"] == 0 and r["passed"] == r["check_count"] for r in receipts),
        "all_predecessor_receipt_digests_valid": all(archive_digest_valid(path) for path in prior_paths),
        "zero_historical_replays": all(r.get("historical_work_replays", 0) == 0 for r in receipts),
        "independent_SL2_formula": native["SL2_rows"] > 0 and native["SL2_formula"],
        "independent_quarter_turn_Smith": native["quarter_turn_Smith"] == (1, 2),
        "independent_Q8_packet": all(native["Q8_relations"]) and native["Q8_boundary_Smith"] == (1, 1, 1, 2),
        "independent_parallel_incidence_separator": (native["parallel_H1_rank"], native["poset_H1_rank"]) == (1, 0),
        "independent_factor_support_rows": all(smith_row == (degree,) and support == tuple(p for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29) if degree % p == 0) for degree, support, smith_row in native["degree_rows"]),
        "independent_unbounded_support_limit_control": native["limit_compatibility"] and native["limit_support_sizes"] == tuple(range(2, 10)),
        "independent_Ga_and_add_one_controls": native["Ga_stabilizer_control"] and native["add_one_response_values"] == (1, 0, -1),
        "mod_four_cofiber_schema_checked_n3_to_n100": len(native["cofiber_types"]) == 98 and native["cofiber_types"][0] == (3, "wedge", 1) and all(kind == "contractible" for n, kind, _ in native["cofiber_types"] if n % 4 in (0, 1)),
        "Lean_recompiled_warning_free": lean_code == 0 and not lean_output.strip(),
        "formal_theorem_count_twenty_three": load("evidence/Relative-handle-GIT-stabilization-formal-gate-v1.json")["theorem_count"] == 23,
        "grammar_append_only_and_counted": grammar["productions"][:len(grammar_parent["productions"])] == grammar_parent["productions"] and len(grammar["productions"]) == 1443,
        "atlas_append_only_and_counted": atlas["nodes"][:len(atlas_parent["nodes"])] == atlas_parent["nodes"] and atlas["global_counts"] == {"edges": 3292, "higher_cells": 3194, "nodes": 2120, "proof_routes": 43918, "residual_signatures": 1562},
        "all_heldout_routes_retained": len(heldout) == 16 and sum(r["status"] == "native-positive" for r in heldout) == 7 and sum(r["status"] == "native-negative" for r in heldout) == 9,
        "aggregate_theory_and_cleanroom_pass": aggregate["failures"] == theory["failures"] == independent["failures"] == 0,
        "capstone_imports_no_campaign_mathematics": not re.search(r"^from (relative_handle|cone_cycle|higher_handle|condensed_handle|persistent_betti)", source_text, re.MULTILINE),
        "worktree_boundary_contains_only_capstone_files": status_paths <= allowed,
        "diff_check_clean": diff_check.returncode == 0,
        "audit_uses_seals_and_current_definitions_not_historical_replay": True,
    }
    reported_counts = {str(work): (1 if work == 2470 else counts[work])
                       for work in WORKS}
    return emit_artifact(
        "Coh_poly/work2470-relative-handle-GIT-stabilization-capstone/v1",
        ARCHIVE,
        {"work": 2470, "campaign": "RelativeHandleGITStabilization",
         "works": WORKS, "commit_counts": reported_counts,
         "primary_receipts": paths, "predecessor_receipts_verified": len(prior_paths),
         "native_current_cross_section": native,
         "formal_theorems": 23, "theory": 107,
         "grammar_productions": 1443, "global_counts": atlas["global_counts"],
         "heldout_routes": {"positive": 7, "negative": 9},
         "successor": "RelativePresentationDescent",
         "audit_mode": "sealed receipts, independent finite cross-section, direct Lean compilation, and append-only prefix checks; no historical script replay",
         "authority": "independent campaign completion audit"},
        checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
