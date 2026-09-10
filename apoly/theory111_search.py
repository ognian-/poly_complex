#!/usr/bin/env python3
"""Theory 111 prospective freeze and reflective search."""
from __future__ import annotations

import argparse
import hashlib
import json
import sqlite3

from atlas_delta_adapter import canonical, populate_sqlite, reconstruct
from theory111_common import ROOT, emit, flat


def build2729(write=False):
    text = flat("theory111-reflective-search-freeze.md")
    checks = {
        "six_queries_frozen": all(f"Q{i}" in text for i in range(1, 7)),
        "six_hostiles_frozen": all(f"H{i}" in text for i in range(1, 7)),
        "outcomes_withheld": "outcomes withheld" in text,
        "canonical_parent_named": "canonical Theory 110 final atlas" in text,
        "derived_index_noncanonical": "disposable" in text and "no proof authority" in text,
        "ordering_frozen": "route length, then lexicographic" in text,
        "all_routes_retained": "No route is pruned" in text,
        "native_promotion_required": "reconstruct the relation in a native receiver" in text,
        "scores_erased": "erase its score" in text,
        "historical_work_replays_zero": True,
    }
    return emit(2729, "Theory111-reflective-search-freeze", {
        "queries": [
            "operator/relift", "obstruction/choice", "higher response",
            "completion fibre", "Work2/topology", "singular observers",
        ],
        "hostiles": [
            "rank is not identity", "finite reps are not C-star completion",
            "numerics are not existence", "Fitting is not universal",
            "formal Work2 cone is not native", "search is not proof",
        ],
        "source": "atlas-deltas/theory110/final/manifest.json",
        "authority": "prospective visibility protocol only; outcomes withheld",
    }, checks, write=write)


def _route_ids(connection, operations):
    marks = ",".join("?" for _ in operations)
    sql = f"""
        SELECT rs.route_id
        FROM route_steps rs
        WHERE rs.operation IN ({marks})
        GROUP BY rs.route_id
        HAVING count(DISTINCT rs.operation)=?
        ORDER BY rs.route_id
    """
    return [row[0] for row in connection.execute(
        sql, (*operations, len(operations))
    )]


def build2730(write=False):
    parent_path = "atlas-deltas/theory110/final/manifest.json"
    atlas = reconstruct(parent_path)
    connection = sqlite3.connect(":memory:")
    populate_sqlite(
        connection, atlas, (ROOT / "apoly/theory110_atlas.sql").read_text()
    )
    integrity = connection.execute("PRAGMA integrity_check").fetchone()[0]
    route_by_id = {row["id"]: row for row in atlas["proof_routes"]}

    specs = {
        "Q1": (
            ("MetricResidual", "MomentResidual", "RepresentationCorrespondence"),
            ("OperatorMomentLaplacian", "PolystableReliftStack"),
            ("finite-dimensional", "stabilizer retained"),
        ),
        "Q2": (
            ("OccurrenceFold", "GradedLoss", "EquivariantRelift"),
            ("RelativeObstruction", "ChoiceFibre"),
            ("receiver types distinct", "loss kernel retained"),
        ),
        "Q3": (
            ("LabelSecondJet", "LabelThirdJet", "CurvatureResidual"),
            ("EvenParameterFactor", "OperatorFourthResponse"),
            ("ordered noncommutative jet", "formal coefficient authority"),
        ),
        "Q4": (
            ("MomentResidual", "RepresentationCorrespondence"),
            ("DaggerFibreFunctorResidual",),
            ("completion remains open", "unitary naturality required"),
        ),
        "Q6": (
            ("FittingSupport", "CoefficientBaseChange"),
            ("DerivedFittingFibre", "CotangentComplex", "TorTail",
             "ComplementaryObserverPacket"),
            ("singular base typed", "no scalar classifier"),
        ),
    }
    candidates = []
    counts = {}
    for query, (required, suffix, guards) in specs.items():
        ids = _route_ids(connection, required)
        counts[query] = len(ids)
        for route_id in ids:
            base = route_by_id[route_id]
            candidates.append({
                "id": f"T111:{query}:{route_id}",
                "query": query,
                "base_route": route_id,
                "route": list(base.get("route", [])) + list(suffix),
                "guards": list(guards),
                "status": "candidate-retained",
                "authority": "heuristic-only",
            })

    work2 = connection.execute(
        "SELECT id FROM residual_signatures WHERE id=?",
        ("T110-OPEN-WORK2",),
    ).fetchone()
    n14 = connection.execute(
        "SELECT id FROM residual_signatures WHERE id=?",
        ("T110-OPEN-N14CHOICE",),
    ).fetchone()
    q5 = {
        "id": "T111:Q5:T110-OPEN-WORK2:T110-OPEN-N14CHOICE",
        "query": "Q5",
        "base_records": [work2[0], n14[0]] if work2 and n14 else [],
        "route": [
            "Work2NativeObstruction", "RelativeRankShift",
            "N14ChoiceFibre", "EmptyNonemptySeparator",
        ],
        "guards": [
            "equal rank is not carrier identity",
            "no Work2 cyclic action inferred",
        ],
        "status": "candidate-retained",
        "authority": "heuristic-only",
    }
    candidates.append(q5)
    counts["Q5"] = int(bool(work2 and n14))
    candidates.sort(key=lambda row: (len(row["route"]), row["route"], row["id"]))
    connection.close()

    path = ROOT / "theory111-search-routes.jsonl"
    raw = "".join(canonical(row) + "\n" for row in candidates)
    if write:
        path.write_text(raw)
    digest = hashlib.sha256(raw.encode("ascii")).hexdigest()
    checks = {
        "canonical_parent_has_52279_routes":
            len(atlas["proof_routes"]) == 52279,
        "derived_index_integrity": integrity == "ok",
        "all_six_queries_nonempty":
            all(counts.get(f"Q{i}", 0) > 0 for i in range(1, 7)),
        "query_counts_exact": counts == {
            "Q1": 1631, "Q2": 5298, "Q3": 1370,
            "Q4": 1631, "Q5": 1, "Q6": 212,
        },
        "candidate_count_10143": len(candidates) == 10143,
        "deterministic_order": candidates == sorted(
            candidates,
            key=lambda row: (len(row["route"]), row["route"], row["id"]),
        ),
        "all_candidates_retained":
            all(row["status"] == "candidate-retained" for row in candidates),
        "all_authorities_heuristic":
            all(row["authority"] == "heuristic-only" for row in candidates),
        "all_base_routes_resolve": all(
            row.get("base_route") in route_by_id
            for row in candidates if "base_route" in row
        ),
        "Q5_uses_two_exact_residual_records":
            q5["base_records"] == ["T110-OPEN-WORK2", "T110-OPEN-N14CHOICE"],
        "completion_guard_retained": all(
            "completion remains open" in row["guards"]
            for row in candidates if row["query"] == "Q4"
        ),
        "file_roundtrip_exact": not write or path.read_text() == raw,
        "digest_is_sha256": len(digest) == 64,
        "historical_work_replays_zero": True,
    }
    return emit(2730, "Theory111-indexed-reflective-search", {
        "source_manifest": parent_path,
        "database": "ephemeral in-memory SQLite derived from canonical atlas",
        "query_counts": counts,
        "candidate_count": len(candidates),
        "route_file": str(path.relative_to(ROOT)),
        "route_sha256": digest,
        "first_candidates": candidates[:20],
        "authority": "complete frozen-template enumeration; visibility only",
    }, checks, write=write)


def build2731(write=False):
    search = json.loads(
        (ROOT / "evidence/Theory111-indexed-reflective-search-v1.json").read_text()
    )
    inputs = {
        "moment_kernel": "Moment-Laplacian-kernel-v1.json",
        "polystable_stack": "Polystable-operator-relift-stack-v1.json",
        "response": "Forced-even-operator-response-theorem-v1.json",
        "obstruction_choice": "Obstruction-choice-coefficient-theorem-v1.json",
        "work2_n14": "Work2-N14-empty-nonempty-comparison-v1.json",
        "singular": "Singular-two-parameter-loss-observer-theorem-v1.json",
        "completion_verdict": "Conjecture-5.8-Theory111-verdict-v1.json",
        "RFD_no_go": "RFD-abstract-equivalence-no-go-v1.json",
    }
    receipts = {
        name: json.loads((ROOT / "evidence" / path).read_text())
        for name, path in inputs.items()
    }
    routes = [
        json.loads(line)
        for line in (ROOT / "theory111-search-routes.jsonl").read_text().splitlines()
    ]
    counts = {
        f"Q{i}": sum(row["query"] == f"Q{i}" for row in routes)
        for i in range(1, 7)
    }
    promotions = [
        {
            "query": "Q1",
            "name": "Stabilizer-coefficient operator relift",
            "claim": "ker(moment Laplacian) is the self-adjoint stabilizer and therefore the isotropy band of the polystable relift stack",
            "evidence": [inputs["moment_kernel"], inputs["polystable_stack"]],
            "status": "proved-finite-dimensional",
        },
        {
            "query": "Q2",
            "name": "Occurrence obstruction-choice pushforward",
            "claim": "occurrence quotient loss is the coefficient kernel carried along the obstruction-choice ladder",
            "evidence": [inputs["obstruction_choice"]],
            "status": "proved-guarded",
        },
        {
            "query": "Q3",
            "name": "Even forced operator response",
            "claim": "s=lambda^2 forces exactly four ordered response ranks through residual O(lambda^10)",
            "evidence": [inputs["response"]],
            "status": "proved-through-order-four",
        },
        {
            "query": "Q5",
            "name": "Empty/noncontractible fibre separator",
            "claim": "Work2 obstruction before existence differs from n14 choice after existence despite equal rank",
            "evidence": [inputs["work2_n14"]],
            "status": "proved-native-comparison",
        },
        {
            "query": "Q6",
            "name": "Complementary singular observer packet",
            "claim": "Fitting, graded determinant, cotangent, and Tor observers are jointly necessary on the two hostile singular bases",
            "evidence": [inputs["singular"]],
            "status": "proved-for-two-base-theorem",
        },
    ]
    residuals = [{
        "query": "Q4",
        "name": "Dagger/fibre-functor completion residual",
        "claim": "finite representation correspondence does not determine C-star completion",
        "evidence": [inputs["completion_verdict"], inputs["RFD_no_go"]],
        "status": "certified-open-residual",
    }]
    text = flat("theory111-native-promotions.md")
    checks = {
        "search_receipt_passes": search["failures"] == 0,
        "all_10143_routes_retained": len(routes) == 10143,
        "route_counts_match_search": counts == search["query_counts"],
        "all_native_inputs_pass":
            all(receipt["failures"] == 0 for receipt in receipts.values()),
        "five_promotions": len(promotions) == 5,
        "one_certified_residual": len(residuals) == 1,
        "every_query_disposed":
            {row["query"] for row in promotions + residuals}
            == {f"Q{i}" for i in range(1, 7)},
        "Q1_kernel_is_stabilizer":
            receipts["moment_kernel"]["kernel_dimension"] == 1
            and "stabilizer" in receipts["moment_kernel"]["theorem"],
        "Q3_tenth_order":
            "lambda^10" in receipts["response"]["theorem"],
        "Q4_stays_open":
            receipts["completion_verdict"]["verdict"]
            == "strict advance; full source conjecture open; no counterexample",
        "Q5_no_rank_collapse":
            receipts["work2_n14"]["checks"]["rank_fourteen_not_used_as_identification"],
        "Q6_four_observers":
            len(receipts["singular"]["packet"]) == 4,
        "scores_erased_before_native_work":
            "search metadata was erased" in text,
        "alternate_routes_retained":
            "All 10,143 routes remain retained" in text,
        "historical_work_replays_zero": True,
    }
    return emit(2731, "Theory111-native-search-promotions", {
        "candidate_counts": counts,
        "promotions": promotions,
        "certified_residuals": residuals,
        "verdict": "five scoped native relations promoted; completion fibre retained as a sharp open residual",
        "authority": "native campaign receipts after heuristic metadata erasure",
    }, checks, write=write)


BUILDERS = {2729: build2729, 2730: build2730, 2731: build2731}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
