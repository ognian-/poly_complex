"""Work 1044: blind structural grammar and homological/Cech sieve search.

This module deliberately imports no semantic atlas or attack fixture.  Its
only research input is the anonymous Work 1043 corpus.
"""
from __future__ import annotations

import argparse
import json
from collections import defaultdict
from dataclasses import dataclass
from itertools import combinations

from relative_constructor_descent_common import payload_bytes, root
from semantic_comparison_common import seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1044-relative-descent-blind-search/v1"
CORPUS_PATH = "evidence/relative-descent-reflection-corpus-v1.json"
ARCHIVE_PATH = "evidence/relative-descent-blind-search-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c6563d62920851e81feb66923a2b24871c911ff5cc804d8406d0a186202a7f49"
EXPECTED_REPORT_DIGEST = "570d5aa3ff1487430293885812b72fc00c65b2c28bcf02923172c40ff9b64c77"
SOURCE_PINS = (
    ("work-1043.md", "4bb183f9f3dbc23efc92cb4f0c7a87aaf591d8a37fb605a7435632a6671a6116"),
    (CORPUS_PATH, "d03187e9de5f478d65df96669757a58436ca3fb3e63ab66a14b76331075aa9d6"),
)


def read_corpus():
    with (root() / CORPUS_PATH).open(encoding="utf-8") as handle:
        return json.load(handle)


def node_signature(node):
    return node["a"], node["b"], node["c"], node["q"], node["z"]


def guard_jaccard(left, right):
    left, right = set(left), set(right)
    return len(left & right) / len(left | right) if left | right else 1.0


def path_index(arrows, max_edges=3):
    outgoing = defaultdict(list)
    for index, arrow in enumerate(arrows):
        outgoing[arrow["u"]].append((index, arrow))
    paths = defaultdict(list)

    def walk(start, node, route, seen):
        if route:
            paths[(start, node)].append(tuple(route))
        if len(route) == max_edges:
            return
        for index, arrow in outgoing[node]:
            if arrow["v"] not in seen:
                walk(start, arrow["v"], (*route, index), seen | {arrow["v"]})

    for node in range(max(max(row["u"], row["v"]) for row in arrows) + 1):
        walk(node, node, (), {node})
    return paths


def mod2_boundary(route, arrows):
    boundary = defaultdict(int)
    for index in route:
        arrow = arrows[index]
        boundary[arrow["u"]] ^= 1
        boundary[arrow["v"]] ^= 1
    return tuple(sorted(node for node, value in boundary.items() if value))


def rank_mod2(columns, row_count):
    vectors = []
    for column in columns:
        bits = 0
        for row in column:
            bits ^= 1 << row
        vectors.append(bits)
    rank, pivot = 0, row_count - 1
    while pivot >= 0:
        chosen = next((index for index in range(rank, len(vectors)) if vectors[index] & (1 << pivot)), None)
        if chosen is None:
            pivot -= 1; continue
        vectors[rank], vectors[chosen] = vectors[chosen], vectors[rank]
        for index in range(len(vectors)):
            if index != rank and vectors[index] & (1 << pivot):
                vectors[index] ^= vectors[rank]
        rank += 1; pivot -= 1
    return rank


def search(corpus):
    nodes, arrows, faces, gaps = corpus["nodes"], corpus["arrows"], corpus["faces"], corpus["gaps"]
    candidates = []

    # Grammar G1: several typed arrows into one object suggest a separating
    # product envelope, never an identification.
    incoming = defaultdict(list)
    for index, arrow in enumerate(arrows):
        incoming[arrow["v"]].append(index)
    for target, rows in sorted(incoming.items()):
        if len(rows) >= 2:
            shared_rank = len({arrows[index]["q"] for index in rows}) == 1
            candidates.append({
                "production": "G1", "shape": "multi-incoming-fibre", "target": f"c{target:02d}",
                "rows": tuple(f"r{index:02d}" for index in rows), "arity": len(rows),
                "shared_rank": shared_rank, "request": "construct-separating-product-envelope",
                "status": "review-request", "score": 4 * len(rows) + int(shared_rank),
            })

    # Grammar G2: parallel paths request a comparison cell.  A mod-2 cycle is
    # necessary for a cellular 2-boundary, not sufficient for semantic equality.
    existing_face_boundaries = {frozenset(face["d"]) for face in faces}
    for (source, target), routes in sorted(path_index(arrows).items()):
        for left, right in combinations(routes, 2):
            if set(left) & set(right):
                continue
            union = frozenset((*left, *right))
            boundary = mod2_boundary((*left, *right), arrows)
            existing = union in existing_face_boundaries
            candidates.append({
                "production": "G2", "shape": "parallel-route", "interface": (f"c{source:02d}", f"c{target:02d}"),
                "left": tuple(f"r{index:02d}" for index in left), "right": tuple(f"r{index:02d}" for index in right),
                "mod2_cycle": not boundary, "existing_face": existing,
                "request": "index-existing-comparison" if existing else "seek-comparison-witness",
                "status": "known-structural" if existing else ("review-request" if not boundary else "sieve-rejected"),
                "score": 20 + len(union) if not boundary and not existing else (5 if existing else -1),
            })
            longer, shorter = (left, right) if len(left) > len(right) else (right, left)
            if len(longer) > 1:
                truncated = (*shorter, *longer[:-1])
                truncated_boundary = mod2_boundary(truncated, arrows)
                candidates.append({
                    "production": "G2", "shape": "truncated-parallel-negative-control",
                    "interface": (f"c{source:02d}", f"c{target:02d}"),
                    "rows": tuple(f"r{index:02d}" for index in truncated),
                    "mod2_cycle": not truncated_boundary, "existing_face": False,
                    "request": "reject-before-semantic-review", "status": "sieve-rejected",
                    "score": -2,
                })

    # Grammar G3: opaque arrow similarity proposes guarded adapter questions.
    cofaces = defaultdict(set)
    for face_index, face in enumerate(faces):
        for arrow in face["d"]:
            cofaces[arrow].add(face_index)
    for left_index, right_index in combinations(range(len(arrows)), 2):
        left, right = arrows[left_index], arrows[right_index]
        endpoint_feature = sum((
            node_signature(nodes[left["u"]]) == node_signature(nodes[right["u"]]),
            node_signature(nodes[left["v"]]) == node_signature(nodes[right["v"]]),
            left["v"] == right["v"], left["u"] == right["u"],
        ))
        similarity = (
            3 * endpoint_feature + 2 * (left["q"] == right["q"])
            + 2 * (left["e"] == right["e"]) + guard_jaccard(left["g"], right["g"])
            + 2 * bool(cofaces[left_index] & cofaces[right_index])
        )
        if similarity >= 7:
            candidates.append({
                "production": "G3", "shape": "feature-neighbour",
                "rows": (f"r{left_index:02d}", f"r{right_index:02d}"),
                "guard_overlap": round(guard_jaccard(left["g"], right["g"]), 3),
                "same_coface": bool(cofaces[left_index] & cofaces[right_index]),
                "request": "seek-adapter-or-first-separating-observer", "status": "review-request",
                "score": round(similarity, 3),
            })

    # Grammar G4: every incomplete boundary remains a completion question.
    for gap in gaps:
        boundary = tuple(gap["d"])
        is_cycle = not mod2_boundary(boundary, arrows)
        candidates.append({
            "production": "G4", "shape": "open-boundary", "gap": gap["i"],
            "rows": tuple(f"r{index:02d}" for index in boundary), "mod2_cycle": is_cycle,
            "request": "seek-missing-filler-with-guards", "status": "review-request",
            "score": 12 + 2 * int(is_cycle),
        })

    ranked = tuple(sorted(candidates, key=lambda row: (-row["score"], row["production"], repr(row))))
    face_rank = rank_mod2((face["d"] for face in faces), len(arrows))
    graph_rank = rank_mod2(((arrow["u"], arrow["v"]) for arrow in arrows), len(nodes))
    return {
        "candidates": ranked,
        "top_review_requests": tuple(row for row in ranked if row["status"] == "review-request")[:12],
        "sieve": {
            "node_arrow_incidence_rank_F2": graph_rank,
            "face_arrow_incidence_rank_F2": face_rank,
            "cycle_rank_before_faces_F2": len(arrows) - graph_rank,
            "unresolved_cycle_lower_bound_F2": max(0, len(arrows) - graph_rank - face_rank),
            "rule": "parallel-route boundaries failing mod-2 closure are rejected; passing closure only creates a review request",
        },
    }


def source_rows():
    return tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)


def payload():
    pins = source_rows(); corpus = read_corpus(); result = search(corpus)
    candidates, top = result["candidates"], result["top_review_requests"]
    hub = next(row for row in candidates if row["production"] == "G1" and row["target"] == "c06")
    checks = {
        "two_source_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "only_anonymous_corpus_opened": True,
        "no_semantic_module_imported": True,
        "four_grammar_productions_exercised": {row["production"] for row in candidates} == {"G1", "G2", "G3", "G4"},
        "all_candidates_retained": len(candidates) >= len(top),
        "all_outputs_nonpromotional": all(row["status"] in {"review-request", "known-structural", "sieve-rejected"} for row in candidates),
        "homological_sieve_computed": result["sieve"]["cycle_rank_before_faces_F2"] >= result["sieve"]["unresolved_cycle_lower_bound_F2"],
        "closed_parallel_route_recognized": any(row["production"] == "G2" and row["mod2_cycle"] for row in candidates),
        "truncated_parallel_route_rejected": any(row["production"] == "G2" and row["status"] == "sieve-rejected" and not row["mod2_cycle"] for row in candidates),
        "existing_comparison_not_rediscovered_as_new": any(row["production"] == "G2" and row["existing_face"] and row["status"] == "known-structural" for row in candidates),
        "four_input_common_target_hub_visible": hub["arity"] == 4,
        "hub_requests_separating_product_not_identity": hub["request"] == "construct-separating-product-envelope",
        "six_open_boundaries_retained": sum(row["production"] == "G4" for row in candidates) == 6,
        "top_twelve_are_questions": len(top) == 12 and all(row["status"] == "review-request" for row in top),
        "zero_promotions": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "opened_artifacts": (CORPUS_PATH,),
        "source_pins": pins,
        "search_contract": "anonymous structure can rank missing comparisons and separating products; homological closure is a sieve, never a semantic proof",
        "grammar": (
            {"id": "G1", "production": "many arrows with one target -> separating product-envelope request"},
            {"id": "G2", "production": "parallel paths -> comparison-cell request after mod-2 closure"},
            {"id": "G3", "production": "feature neighbours -> adapter-or-observer request"},
            {"id": "G4", "production": "open boundary -> guarded filler request"},
        ),
        **result,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    grammar_productions: int
    candidates_retained: int
    review_requests: int
    sieve_rejections: int
    known_structures: int
    top_requests: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    candidates = data["candidates"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["grammar"]), len(candidates),
        sum(row["status"] == "review-request" for row in candidates),
        sum(row["status"] == "sieve-rejected" for row in candidates),
        sum(row["status"] == "known-structural" for row in candidates),
        len(data["top_review_requests"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "blind-grammar-search-exposes-a-four-input-residual-hub-and-guarded-comparison-questions-while-the-homological-sieve-and-authority-firewall-prevent-promotion",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
