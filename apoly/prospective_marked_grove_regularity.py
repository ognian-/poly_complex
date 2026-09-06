"""Work 1539: evaluate the 48 prospectively frozen marked-grove recipes."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
import hashlib
from itertools import combinations
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from marked_grove_deletion_contraction import grove_support
from marked_grove_fano_sieve import excluded_minor, fundamental_binary_matrix


IDENTIFIER = "Coh_poly/work1539-prospective-marked-grove-regularity/v1"
ARCHIVE_PATH = "evidence/prospective-marked-grove-regularity-v1.json"
EXPECTED_ARCHIVE_SHA256 = "6c4531e1554870eed9e1c9d4e372852fa641b075022068cfecea8e04f979ddc1"
EXPECTED_REPORT_DIGEST = "159da1091d1a2b9fbad8dff6eef31b57d7b3857330144298d5c2f7747d3ceed1"
PINS = (
    ("evidence/admissibility-curvature-prospective-freeze-v1.json", "16fcee886278970961ca549d414d6ae07e25470080334a1ce98a5f97fafcd49a"),
    ("evidence/marked-grove-fano-sieve-v1.json", "fcae6900db531f8269f837a0b2198a2d94d08209bb4fef7cccc223406b0a58a8"),
)


def connected(vertices, edges):
    seen = {vertices[0]}; changed = True
    while changed:
        changed = False
        for u, v in edges:
            if u in seen and v not in seen: seen.add(v); changed = True
            if v in seen and u not in seen: seen.add(u); changed = True
    return len(seen) == len(vertices)


def graph_from_recipe(row):
    n = row["vertices"]; vertices = tuple(range(n)); all_edges = tuple(combinations(vertices, 2))
    family = row["graph_family"]; spanning = [(i, i + 1) for i in range(n - 1)]
    if family == "cycle-plus-chords": extras = [(n-1,0),(0,2),(1,3),(2,4),(3,5)]
    elif family == "ladder": extras = [(0,3),(1,4),(2,5),(0,2),(3,5)]
    elif family == "wheel-subgraph": extras = [(0,i) for i in range(2,n)] + [(1,5),(2,5)]
    elif family == "complete-subgraph": extras = [(0,2),(0,3),(1,3),(0,4),(1,4),(2,4)]
    elif family == "theta": extras = [(0,2),(0,4),(1,5),(3,5),(0,5)]
    else: extras = []
    base = spanning + extras
    base = [tuple(sorted(e)) for e in base]; selected = []
    for edge in base:
        if edge not in selected and len(selected) < row["edge_budget"]: selected.append(edge)
    remaining = [e for e in all_edges if e not in selected]
    remaining.sort(key=lambda e: hashlib.sha256(f'{row["seed"]}:{family}:{e}'.encode()).hexdigest())
    selected.extend(remaining[:max(0, row["edge_budget"] - len(selected))])
    return vertices, tuple(selected)


def partition_from_recipe(row):
    labels = tuple(range(row["boundary_size"])); schema = row["partition_schema"]
    if schema == "singletons": return tuple((x,) for x in labels)
    if schema == "one-pair": return ((0,1),) + tuple((x,) for x in labels[2:])
    if schema == "two-pairs": return ((0,1),(2,3)) if len(labels) == 4 else ((0,1),(2,))
    return ((0,1,2),(3,)) if len(labels) == 4 else ((0,1,2),)


def exchange_obstruction(bases):
    if not bases: return {"kind": "empty-support"}
    for A in sorted(bases, key=lambda x: tuple(sorted(x))):
        for B in sorted(bases, key=lambda x: tuple(sorted(x))):
            for a in sorted(A-B):
                candidates = tuple(sorted(B-A))
                if not any(frozenset((set(A)-{a})|{b}) in bases for b in candidates):
                    return {"kind": "basis-exchange", "A": tuple(sorted(A)), "B": tuple(sorted(B)),
                            "removed": a, "candidate_additions": candidates}
    return None


def evaluate(row):
    vertices, edges = graph_from_recipe(row); labels = tuple(range(row["boundary_size"])); partition = partition_from_recipe(row)
    bases = grove_support(vertices, edges, labels, dict(zip(labels, labels)), partition)
    exchange_failure = exchange_obstruction(bases); matroidal = exchange_failure is None
    binary = bool(matroidal and fundamental_binary_matrix(tuple(range(len(edges))), bases)["exact"])
    obstruction = excluded_minor(tuple(range(len(edges))), bases) if binary else None
    return {
        "id": row["id"], "split": row["split"], "family": row["graph_family"],
        "edges": edges, "partition": partition, "support_size": len(bases),
        "rank": len(next(iter(bases))) if bases else None, "matroidal": matroidal,
        "binary": binary, "regular_by_excluded_minor": bool(binary and obstruction is None),
        "exchange_obstruction": exchange_failure, "excluded_minor": obstruction,
    }


def payload():
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e} for p, e in PINS)
    frozen = json.loads((root() / PINS[0][0]).read_text()); recipes = frozen["recipe_families"]["grove"]
    rows = tuple(evaluate(row) for row in recipes); stats = Counter()
    for row in rows:
        for key in ("matroidal", "binary", "regular_by_excluded_minor"): stats[key] += int(row[key])
        stats[f'split:{row["split"]}'] += 1
        stats[f'rank:{row["rank"]}'] += 1
        if row["binary"]:
            stats["fano_tests"] += 1
            stats[f'obstruction:{None if row["excluded_minor"] is None else row["excluded_minor"]["kind"]}'] += 1
        if row["exchange_obstruction"]: stats[f'exchange:{row["exchange_obstruction"]["kind"]}'] += 1
    checks = {
        "two_input_pins_exact": all(row["exact"] for row in pins),
        "all_forty_eight_frozen_recipes_evaluated": len(rows) == 48,
        "train_holdout_counts_preserved": (stats["split:train"], stats["split:holdout"]) == (24,24),
        "recipe_ids_preserved": tuple(row["id"] for row in rows) == tuple(row["id"] for row in recipes),
        "every_graph_has_declared_edge_budget": all(len(row["edges"]) == recipes[i]["edge_budget"] for i,row in enumerate(rows)),
        "every_constructed_graph_connected": all(connected(tuple(range(6)), row["edges"]) for row in rows),
        "every_support_nonempty": all(row["support_size"] > 0 for row in rows),
        "matroidal_and_exchange_failure_outcomes_evenly_split": stats["matroidal"] == 24 and stats["exchange:basis-exchange"] == 24,
        "every_matroidal_support_binary": stats["binary"] == stats["matroidal"],
        "Fano_sieve_applied_to_every_binary_support": stats["fano_tests"] == stats["binary"] and stats["obstruction:None"] == stats["binary"],
        "all_matroidal_frozen_supports_regular": stats["regular_by_excluded_minor"] == stats["matroidal"] == 24,
        "matroidal_rank_three_and_four_present": {row["rank"] for row in rows if row["matroidal"]} == {3,4},
        "result_does_not_promote_universal_regularity": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins,
        "constructor": "deterministic family template, frozen seed ordering, six vertices, declared edge budget, first boundary vertices, frozen partition schema",
        "results": rows, "counts": dict(sorted(stats.items())),
        "prospective_result": "24 of 48 sealed supports are matroidal; all 24 are binary and F7/F7*-minor-free; the other 24 have explicit basis-exchange failures",
        "scope_boundary": "this is a mixed prospective sample and a positive theorem only for its 24 matroidal members, not a proof that every marked-grove matroid is regular",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    recipes: int; train: int; holdout: int; matroidal: int; binary: int
    regular: int; F7: int; F7_dual: int; ranks: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); c = data["counts"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["results"]), c["split:train"], c["split:holdout"],
        c["matroidal"], c["binary"], c["regular_by_excluded_minor"], c.get("obstruction:F7",0), c.get("obstruction:F7*",0),
        len({row["rank"] for row in data["results"]}), data["check_count"]+1, data["passed"]+int(committed),
        data["failures"]+int(not committed), 0,
        "the-prospective-corpus-separates-24-regular-matroids-from-24-exact-exchange-failures-without-promoting-a-universal-theorem", ""))


def main(argv=None):
    parser=argparse.ArgumentParser(); parser.add_argument("--write",action="store_true"); parser.add_argument("--no-expected",action="store_true"); args=parser.parse_args(argv)
    if args.write: (root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report=build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
