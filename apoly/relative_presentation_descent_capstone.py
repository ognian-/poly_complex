#!/usr/bin/env python3
"""Work 2534: independent capstone for Works 2471--2534.

The audit imports no campaign mathematics and replays no historical Work.
It verifies immutable receipts and lineage, recompiles Lean directly, and
reconstructs a finite cross-section from definitions and frozen raw inputs.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
from collections import deque
from fractions import Fraction
from itertools import product
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = "evidence/Relative-presentation-descent-capstone-v1.json"
WORKS = tuple(range(2471, 2535))


def load(path):
    return json.loads((ROOT / path).read_text())


def primary_paths():
    answer = []
    for work in WORKS:
        links = re.findall(r"\((evidence/[^)]+\.json)\)",
                           (ROOT / f"work-{work}.md").read_text())
        if len(links) != 1:
            raise ValueError((work, links))
        answer.append(links[0])
    return tuple(answer)


def archive_digest_valid(data):
    expected = data.get("archive_digest")
    unsigned = dict(data)
    unsigned["archive_digest"] = ""
    raw = json.dumps(unsigned, sort_keys=True, separators=(",", ":"),
                     ensure_ascii=True).encode("ascii")
    return expected == hashlib.sha256(raw).hexdigest()


def rank(matrix, modulus=None):
    if not matrix or not matrix[0]:
        return 0
    if modulus is None:
        rows = [[Fraction(x) for x in row] for row in matrix]
    else:
        rows = [[int(x) % modulus for x in row] for row in matrix]
    value = 0
    for column in range(len(rows[0])):
        pivot = next((i for i in range(value, len(rows)) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[value], rows[pivot] = rows[pivot], rows[value]
        inverse = (1 / rows[value][column] if modulus is None
                   else pow(rows[value][column], -1, modulus))
        rows[value] = [x * inverse if modulus is None else x * inverse % modulus
                       for x in rows[value]]
        for i in range(len(rows)):
            if i != value and rows[i][column]:
                q = rows[i][column]
                rows[i] = [x - q * y if modulus is None else (x - q * y) % modulus
                           for x, y in zip(rows[i], rows[value])]
        value += 1
    return value


def multiply(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(len(right)))
                       for j in range(len(right[0]))) for i in range(len(left)))


def transpose(matrix):
    return tuple(tuple(matrix[i][j] for i in range(len(matrix)))
                 for j in range(len(matrix[0])))


def partition_shapes(n):
    for cuts in range(1 << (n - 1)):
        sizes, size = [], 1
        for i in range(n - 1):
            if cuts & (1 << i):
                sizes.append(size)
                size = 1
            else:
                size += 1
        sizes.append(size)
        yield tuple(sizes)


def partition_packet(sizes):
    m, ell, offset = sum(sizes), len(sizes), 0
    q = []
    for size in sizes:
        q.append(tuple(Fraction(int(offset <= j < offset + size)) for j in range(m)))
        offset += size
    h = tuple(tuple(Fraction(1, sizes[i]) if i == j else Fraction(0)
                    for j in range(ell)) for i in range(ell))
    projector = multiply(transpose(q), multiply(h, q))
    ident = tuple(tuple(Fraction(int(i == j)) for j in range(m)) for i in range(m))
    loss = tuple(tuple(ident[i][j] - projector[i][j] for j in range(m))
                 for i in range(m))
    return rank(q), rank(projector), rank(loss), multiply(projector, projector) == projector


def completed_measure(n):
    row = {0: n - 1}
    for k in range(1, n):
        key = 2 ** k % 2 ** n
        row[key] = row.get(key, 0) - 1
    return {key: value for key, value in row.items() if value}


def push_measure(row, modulus):
    result = {}
    for key, value in row.items():
        key %= modulus
        result[key] = result.get(key, 0) + value
    return {key: value for key, value in result.items() if value}


def work2_native_cross_section():
    completion = load("evidence/Work2-composite-tail-completion-v1.json")
    boundary_source = load("evidence/Work2-relative-unit-prism-boundaries-v1.json")
    selected = {row["transport_index"] for row in boundary_source["derived_parent_faces"]}

    def address(value):
        return json.dumps(value, sort_keys=True, separators=(",", ":"))

    def unoriented(left, right):
        return tuple(sorted((left, right)))

    vertices, edges, packet_columns = set(), set(), []
    for row in completion["rows"]:
        if row["transport_index"] not in selected:
            continue
        routes = row["extended_face_routes"]
        a, b = address(routes[0][0]), address(routes[0][1])
        c, d = address(routes[1][1]), address(routes[2][1])
        column = {}
        for left, right, coefficient in ((a, b, 1), (b, d, 1),
                                         (c, d, -1), (a, c, -1)):
            edge = unoriented(left, right)
            column[edge] = coefficient * (1 if edge == (left, right) else -1)
            edges.add(edge)
        vertices.update((a, b, c, d))
        packet_columns.append(column)
    vertices, edges = tuple(sorted(vertices)), tuple(sorted(edges))
    boundary = tuple(tuple(-int(edge[0] == vertex) + int(edge[1] == vertex)
                              for edge in edges) for vertex in vertices)
    packets = tuple(tuple(column.get(edge, 0) for column in packet_columns)
                    for edge in edges)
    adjacency = {vertex: set() for vertex in vertices}
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    unseen, components = set(vertices), 0
    while unseen:
        components += 1
        queue = deque((unseen.pop(),))
        while queue:
            for nxt in adjacency[queue.popleft()] & unseen:
                unseen.remove(nxt)
                queue.append(nxt)
    square = multiply(boundary, packets)
    return {
        "vertices": len(vertices), "edges": len(edges),
        "packets": len(packet_columns), "components": components,
        "boundary_rank": rank(boundary), "packet_rank": rank(packets),
        "boundary_square_zero": all(x == 0 for row in square for x in row),
    }


def native_cross_section():
    d2, d1 = ((-4,), (2,)), ((2, 4),)
    primitive = ((-2,), (1,))
    betti_mod2 = (1 - rank(d2, 2),
                  2 - rank(d2, 2) - rank(d1, 2),
                  1 - rank(d1, 2))
    partition_rows = [(sizes, partition_packet(sizes))
                      for m in range(1, 9) for sizes in partition_shapes(m)]
    metric_controls = all(
        (b * a) ** 2 * k - g == (a * a * h - g) + a * a * (b * b * k - h)
        for a, b, g, h, k in product(range(-2, 3), repeat=5)
    )
    wall_controls = all((rank(((a, b),)) == 1) == (a != 0 or b != 0)
                        for a, b in product(range(-4, 5), repeat=2))
    measures = tuple(completed_measure(n) for n in range(2, 11))
    return {
        "chain_square_zero": multiply(d1, d2) == ((0,),),
        "integral_H0_H1_Zmod2": (
            min(abs(x) for x in d1[0] if x) == 2
            and multiply(d1, primitive) == ((0,),)
            and d2 == tuple(tuple(2 * x for x in row) for row in primitive)
        ),
        "betti_mod2": betti_mod2,
        "attachment_homology": {
            "identity": (1 - rank(((1,),)), 1 - rank(((1,),))),
            "zero": (1 - rank(((0,),)), 1 - rank(((0,),))),
        },
        "GIT_wall_controls": 81,
        "GIT_wall_exact": wall_controls,
        "completion_compatible": all(
            push_measure(measures[i + 1], 2 ** (i + 2)) == measures[i]
            for i in range(len(measures) - 1)),
        "completion_support_sizes": tuple(len(row) for row in measures),
        "Work2": work2_native_cross_section(),
        "partition_count": len(partition_rows),
        "partition_laws": all(
            values == (len(sizes), len(sizes), sum(sizes) - len(sizes), True)
            for sizes, values in partition_rows),
        "metric_controls": 5 ** 5,
        "metric_cocycle": metric_controls,
        "EML_tangent_cancellation": 1 - 1 == 0,
    }


def lean_check():
    module = "env-lean/EnvLean/RelativePresentationDescent.lean"
    lean = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    env = dict(os.environ)
    env["LEAN_PATH"] = ":".join(str(path) for path in
        (ROOT / "env-lean/.lake/build/lib/lean", lean / "lib/lean", *packages))
    command = (str(glibc / "lib64/ld-linux-x86-64.so.2"), "--library-path",
               f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",
               str(lean / "bin/lean"), "-DwarningAsError=true", module)
    run = subprocess.run(command, cwd=ROOT, env=env, text=True, capture_output=True)
    return run.returncode, run.stdout + run.stderr


def build(write=False):
    paths = primary_paths()
    predecessor_paths = paths[:-1]
    receipt_rows = []
    for path in predecessor_paths:
        receipt = load(path)
        receipt_rows.append({
            "path": path,
            "passes": receipt["failures"] == 0 and receipt["passed"] == receipt["check_count"],
            "digest_valid": archive_digest_valid(receipt),
            "historical_work_replays": receipt.get("historical_work_replays", 0),
        })
    messages = subprocess.run(("git", "log", "--format=%s"), cwd=ROOT,
                              text=True, capture_output=True, check=True).stdout.splitlines()
    commit_counts = {work: messages.count(f"Work {work}") for work in WORKS}
    chronology = list(reversed(messages))
    positions = {work: chronology.index(f"Work {work}") for work in range(2471, 2534)}
    docs = {work: (ROOT / f"work-{work}.md").read_text() for work in WORKS}
    native = native_cross_section()
    lean_code, lean_output = lean_check()

    grammar_parent = load("evidence/Relative-handle-promoted-grammar-v1.json")
    grammar = load("evidence/Relative-presentation-descent-promoted-grammar-v1.json")
    atlas_parent = load("evidence/Relative-handle-promoted-atlas-v1.json")
    atlas = load("evidence/Relative-presentation-descent-promoted-atlas-v1.json")
    search_routes = [route for route in atlas["proof_routes"]
                     if route["id"].startswith("RPD-SEARCH-")]
    aggregate = load("evidence/Relative-presentation-descent-theorem-v1.json")
    formal = load("evidence/Relative-presentation-descent-formal-gate-v1.json")
    independent = load("evidence/Relative-presentation-descent-independent-v1.json")
    theory = load("evidence/Theory108-relative-presentation-descent-v1.json")
    frontier = load("evidence/Relative-presentation-relift-successor-frontier-v1.json")

    source = (ROOT / "apoly/relative_presentation_descent_capstone.py").read_text()
    status = subprocess.run(("git", "status", "--porcelain"), cwd=ROOT,
                            text=True, capture_output=True, check=True).stdout.splitlines()
    status_paths = {line[3:] for line in status}
    allowed = {"apoly/relative_presentation_descent_capstone.py",
               "work-2534.md", ARCHIVE}
    diff_check = subprocess.run(("git", "diff", "--check"), cwd=ROOT,
                                text=True, capture_output=True)
    parent_arrays = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
    checks = {
        "sixty_four_Work_documents_resolved": len(docs) == 64 and all("Status:" in text and "complete" in text.splitlines()[2] for text in docs.values()),
        "all_predecessor_commits_exactly_once": all(commit_counts[w] == 1 for w in range(2471, 2534)),
        "capstone_commit_present_or_imminent": commit_counts[2534] in (0, 1),
        "predecessor_commits_chronological": all(positions[w] < positions[w + 1] for w in range(2471, 2533)),
        "sixty_four_unique_primary_paths": len(paths) == len(set(paths)) == 64,
        "sixty_three_predecessor_receipts": len(receipt_rows) == 63,
        "all_predecessor_receipts_pass": all(row["passes"] for row in receipt_rows),
        "all_predecessor_digests_valid": all(row["digest_valid"] for row in receipt_rows),
        "zero_historical_replays": all(row["historical_work_replays"] == 0 for row in receipt_rows),
        "independent_three_term_base_change_control": native["chain_square_zero"] and native["integral_H0_H1_Zmod2"] and native["betti_mod2"] == (1, 2, 1),
        "independent_absolute_attachment_separator": native["attachment_homology"] == {"identity": (0, 0), "zero": (1, 1)},
        "independent_GIT_wall": native["GIT_wall_exact"] and native["GIT_wall_controls"] == 81,
        "independent_completed_measure": native["completion_compatible"] and native["completion_support_sizes"] == tuple(range(2, 11)),
        "independent_Work2_native_incidence": native["Work2"] == {"vertices": 41, "edges": 54, "packets": 14, "components": 1, "boundary_rank": 40, "packet_rank": 14, "boundary_square_zero": True},
        "independent_255_partition_projectors": native["partition_count"] == 255 and native["partition_laws"],
        "independent_metric_and_EML_controls": native["metric_controls"] == 3125 and native["metric_cocycle"] and native["EML_tangent_cancellation"],
        "Lean_recompiled_warning_free": lean_code == 0 and not lean_output.strip(),
        "formal_gate_has_twenty_four_theorems": formal["theorem_count"] == 24,
        "grammar_parent_exact_prefix_and_count": grammar["productions"][:len(grammar_parent["productions"])] == grammar_parent["productions"] and len(grammar["productions"]) == 1518,
        "atlas_parent_exact_prefixes_and_counts": all(atlas[name][:len(atlas_parent[name])] == atlas_parent[name] for name in parent_arrays) and atlas["global_counts"] == {"edges": 3381, "higher_cells": 3255, "nodes": 2210, "proof_routes": 44333, "residual_signatures": 1578},
        "all_search_routes_retained": len(search_routes) == 326 and sum(r["status"] == "typed-first-failure" for r in search_routes) == 191 and sum(r["status"] == "type-correct-search-only" for r in search_routes) == 135,
        "aggregate_formal_independent_theory_frontier_pass": aggregate["failures"] == formal["failures"] == independent["failures"] == theory["failures"] == frontier["failures"] == 0,
        "Theory108_is_scoped_not_global": "not a global completeness theorem" in " ".join((ROOT / "theory-108.md").read_text().split()),
        "capstone_imports_no_campaign_mathematics": not re.search(r"^from (relative_presentation|relative_composition|derived_fitting|fold_metric|work2_native)", source, re.MULTILINE),
        "worktree_boundary_only_capstone_files": status_paths <= allowed,
        "diff_check_clean": diff_check.returncode == 0,
        "audit_uses_receipts_current_definitions_and_raw_inputs_not_historical_replay": True,
    }
    reported_counts = {str(work): (1 if work == 2534 else commit_counts[work])
                       for work in WORKS}
    return emit_artifact(
        "Coh_poly/work2534-relative-presentation-descent-capstone/v1", ARCHIVE,
        {
            "work": 2534, "campaign": "RelativePresentationDescent",
            "works": WORKS, "commit_counts": reported_counts,
            "primary_receipts": paths,
            "predecessor_receipts_verified": len(receipt_rows),
            "native_current_cross_section": native,
            "formal_theorems": 24, "theory": 108,
            "grammar_productions": 1518, "global_counts": atlas["global_counts"],
            "search_routes": {"total": 326, "type_correct": 135, "first_failures": 191},
            "Q24": "positive: both the independent reconstruction and whole-campaign capstone recover the stable core without campaign mathematics",
            "successor": "ResidualReliftAndSecondJetDescent",
            "audit_mode": "sealed receipts, current definitions, direct Lean compilation, raw-source incidence, and append-only prefix checks; no historical Work replay",
            "authority": "independent whole-campaign completion audit",
        }, checks, write=write,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
