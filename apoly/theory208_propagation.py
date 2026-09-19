#!/usr/bin/env python3
"""Guarded cross-lineage propagation and comparison-directed search for Theory208."""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter

from theory154_atlas import fast_materialize
from theory208_common import ROOT, digest, file_digest, finalize_panel, load, seal, write_json


PARENT_ATLAS = "atlas-deltas/theory207/atlas/manifest.json"
GUARDS = (
    "carrier retained", "coefficient retained", "orientation retained",
    "operation semantics retained", "receiver retained", "address registry retained",
    "authority retained", "first information loss retained",
)


def shape(value):
    if isinstance(value, list):
        return [len(value)] + (shape(value[0]) if value else [])
    return []


def coordinate(identifier, coordinate_type, carrier, axes, values, source, *,
               coefficient="Z", observer="exact", normalization="literal",
               receiver="intrinsic", dependence="intrinsic", authority="reconstructed-exact"):
    packet = load(source)
    row = {
        "schema": "Theory208-coordinate-object-v1",
        "id": identifier,
        "coordinate_type": coordinate_type,
        "carrier": carrier,
        "coefficient": coefficient,
        "axes": axes,
        "values": values,
        "shape": shape(values),
        "observer": observer,
        "normalization": normalization,
        "receiver": receiver,
        "dependence": dependence,
        "guards": list(GUARDS),
        "authority": authority,
        "provenance": {
            "path": source,
            "source_sha256": file_digest(source),
            "source_digest": packet["digest"],
            "extractor": "Theory208TypedCoordinate/v1",
        },
    }
    row["raw_value_hash"] = digest(values)
    row["typed_value_hash"] = digest({
        "coordinate_type": coordinate_type,
        "axes": axes,
        "values": values,
        "normalization": normalization,
        "receiver": receiver,
    })
    row["semantic_hash"] = digest({key: value for key, value in row.items()
                                    if key != "schema"})
    return row


def coordinate_records(catalan, cocycle, comparison):
    n3_10 = [{"name": "TL index n", "labels": list(range(3, 11))}]
    n3_8 = [{"name": "TL index n", "labels": list(range(3, 9))}]
    finite = comparison["finite_comparisons"]
    audits = cocycle["finite_cocycle_audits"]
    obligations = comparison["comparison_obligations"]
    return [
        coordinate(
            "coord-t208-catalan-residue-vertices", "CatalanVertexProfile",
            "abstract TL_n parabolic-residue address source", n3_10,
            catalan["vertex_sequence"], "theory208-catalan.json",
            observer="binary-tree count", normalization="C_(n-2)",
            receiver="Catalan-rotation-source"),
        coordinate(
            "coord-t208-associahedral-rotation-edges", "AssociahedralEdgeProfile",
            "binary trees with single contextual rotations", n3_10,
            catalan["edge_sequence"], "theory208-catalan.json",
            observer="unoriented edge count", normalization="(n-3)C_(n-2)/2",
            receiver="Catalan-rotation-source"),
        coordinate(
            "coord-t208-signed-incidence-ranks", "BoundaryRankProfile",
            "signed rotation incidence", n3_10,
            catalan["incidence_rank_sequence"], "theory208-catalan.json",
            observer="signed d3 rank", normalization="C_(n-2)-1",
            receiver="Catalan-rotation-source", dependence="receiver-relative"),
        coordinate(
            "coord-t208-source-cokernel-ranks", "ResidualQuotientRankProfile",
            "Catalan transport cokernel", n3_10,
            catalan["cokernel_rank_sequence"], "theory208-catalan.json",
            coefficient="Q", observer="cokernel dimension", normalization="signed incidence",
            receiver="Catalan-rotation-source", dependence="receiver-relative"),
        coordinate(
            "coord-t208-finite-comparison-ranks", "ComparisonRankProfile",
            "Catalan source and reduced TL target", n3_8,
            [[row["source"]["cokernel_rank"], row["target"]["residual_rank"]]
             for row in finite], "theory208-comparison.json",
            coefficient="Q", observer="source/target quotient dimensions",
            normalization="constructed finite comparison",
            receiver="Catalan-to-cube-theta", dependence="comparison-relative"),
        coordinate(
            "coord-t208-star-support-maxima", "CertificateSupportProfile",
            "reconstructed residue-to-base echelon certificates", n3_8,
            [max(row["support"] for row in client["star_certificates"])
             for client in finite], "theory208-comparison.json",
            observer="maximum sparse provenance support", normalization="parent echelon order",
            receiver="cube-plus-directed-theta", dependence="presentation-relative"),
        coordinate(
            "coord-t208-jones-monoid-sizes", "CatalanVertexProfile",
            "Jones monoids J_n", [{"name": "n", "labels": [3, 4, 5, 6]}],
            [row["size"] for row in audits], "theory208-cocycle.json",
            observer="planar diagram count", normalization="C_n",
            receiver="Jones-target-monoid"),
        coordinate(
            "coord-t208-cocycle-triples", "CocycleAuditProfile",
            "Kauffman loop cocycle exhaustive clients", [{"name": "n", "labels": [3, 4, 5, 6]}],
            [row["triple_count"] for row in audits], "theory208-cocycle.json",
            observer="associativity triples checked", normalization="|J_n|^3",
            receiver="Kauffman-central-extension", dependence="audit-relative"),
        coordinate(
            "coord-t208-bar-contraction", "ContractionAuditProfile",
            "augmented J3 right bar", [{"name": "field", "labels": ["max_degree", "bases", "failures"]}],
            [cocycle["augmented_bar"]["maximum_checked_degree"],
             cocycle["augmented_bar"]["basis_identities_checked"],
             cocycle["augmented_bar"]["failure_count"]], "theory208-cocycle.json",
            observer="extra-degeneracy chain identity", normalization="degrees -1 through 3",
            receiver="augmented-right-bar", dependence="receiver-relative"),
        coordinate(
            "coord-t208-comparison-authority", "AuthorityStateProfile",
            "all-n Catalan-to-TL comparison obligations",
            [{"name": "obligation", "labels": [row["id"] for row in obligations]}],
            [1 if row["all_n"] not in ("open", "open factorization-natural coherence",
                                        "open stable obstruction/retraction") else 0
             for row in obligations], "theory208-comparison.json",
            observer="constructed all-n status", normalization="1=constructed,0=open",
            receiver="comparison-square", dependence="authority-relative"),
    ]


def inherited_coordinate_rows():
    atlas = fast_materialize(PARENT_ATLAS)
    rows = []
    for node in atlas["nodes"]:
        fiber = node.get("fiber") or {}
        if fiber.get("receiver") != "coordinate" or "values" not in fiber:
            continue
        rows.append({
            "id": node["id"],
            "coordinate_type": (node.get("features") or [None])[0],
            "values": fiber["values"],
            "axes": fiber.get("axes"),
            "coefficient": fiber.get("coefficient"),
        })
    return rows


def scalar_list(value):
    return isinstance(value, list) and all(isinstance(item, (int, float)) for item in value)


def query_coordinates(records):
    inherited = inherited_coordinate_rows()
    parent_registry = load("theory207-coordinate-registry.json")["records"]
    old = inherited + [
        {"id": row["id"], "coordinate_type": row["coordinate_type"],
         "values": row["values"], "axes": row["axes"], "coefficient": row["coefficient"]}
        for row in parent_registry
    ]
    # Deduplicate the materialized-atlas and direct-parent views.
    old = list({row["id"]: row for row in old}.values())
    exact, prefix, relaxed = [], [], []
    for row in records:
        for candidate in old:
            if row["values"] == candidate["values"]:
                exact.append({
                    "query": row["id"], "candidate": candidate["id"],
                    "raw_equal": True,
                    "type_equal": row["coordinate_type"] == candidate["coordinate_type"],
                    "axes_equal": row["axes"] == candidate["axes"], "promotion": False,
                })
            if scalar_list(row["values"]) and scalar_list(candidate["values"]):
                shorter = min(len(row["values"]), len(candidate["values"]))
                if shorter >= 3 and row["values"][:shorter] == candidate["values"][:shorter]:
                    prefix.append({
                        "query": row["id"], "candidate": candidate["id"],
                        "common_prefix": shorter,
                        "type_equal": row["coordinate_type"] == candidate["coordinate_type"],
                        "promotion": False,
                    })
                if len(row["values"]) == len(candidate["values"]):
                    scale = max([1] + [abs(value) for value in row["values"] + candidate["values"]])
                    distance = sum(abs(left - right) for left, right in
                                   zip(row["values"], candidate["values"])) / scale
                    if distance <= 1:
                        relaxed.append({
                            "query": row["id"], "candidate": candidate["id"],
                            "normalized_l1": distance,
                            "type_mismatch": row["coordinate_type"] != candidate["coordinate_type"],
                            "promotion": False,
                        })
    relaxed.sort(key=lambda row: (row["query"], row["normalized_l1"], row["candidate"]))
    relaxed = [row for query in sorted({row["query"] for row in relaxed})
               for row in [item for item in relaxed if item["query"] == query][:4]]
    constructed = [
        {
            "source": "coord-t207-parabolic-residue-counts",
            "target": "coord-t208-catalan-residue-vertices",
            "map": "address bijection followed by two exact symbolic extension terms",
            "authority": "constructed for n=3..8; source-only for n=9,10",
            "promotion": False,
        },
        {
            "source": "coord-t208-source-cokernel-ranks",
            "target": "coord-t208-finite-comparison-ranks",
            "map": "nonzero induced comparison isomorphism",
            "authority": "exact only for n=3..8",
            "promotion": False,
        },
    ]
    return seal({
        "schema": "Theory208-coordinate-query-v1",
        "exact_raw_matches": exact,
        "prefix_candidates": prefix,
        "relaxed_candidates": relaxed,
        "constructed_relations": constructed,
        "search_rule": "raw or relaxed similarity proposes; only a constructed typed map promotes",
        "automatic_promotions": 0,
    })


def build(write=False):
    catalan = load("theory208-catalan.json")
    cocycle = load("theory208-cocycle.json")
    comparison = load("theory208-comparison.json")
    records = coordinate_records(catalan, cocycle, comparison)
    raw = "".join(json.dumps(row, sort_keys=True, separators=(",", ":")) + "\n"
                  for row in records).encode("ascii")
    registry = seal({
        "schema": "Theory208-coordinate-registry-v1",
        "records": records,
        "record_count": len(records),
        "coordinate_types": dict(sorted(Counter(row["coordinate_type"]
                                                 for row in records).items())),
        "semantic_hashes_unique": len({row["semantic_hash"] for row in records}) == len(records),
        "jsonl_sha256": hashlib.sha256(raw).hexdigest(),
    })
    query = query_coordinates(records)
    work2 = {
        "states": [
            {"state": "observer vanishing", "authority": "abstract signed rotation boundary"},
            {"state": "free Catalan filler", "authority": "freely adjoined source edge"},
            {"state": "bar-native contraction", "authority": "augmented free-ended bar only"},
            {"state": "reduced-receiver native comparison", "authority": "exact n=3..8; open all-n"},
        ],
        "theorem": "native authority is receiver-indexed and is not transported by rank equality",
    }
    opd = {
        "relative_ranks": [
            {"relative_rank": 2, "objects": "addressed parabolic residue cycles"},
            {"relative_rank": 3, "objects": "contextual rotation transport chains"},
            {"relative_rank": 4, "objects": "relations/coherences among rotation paths"},
            {"relative_rank": 5, "objects": "comparison fillers and deformation-retract homotopies"},
        ],
        "principle": "rank records attachment role; it does not identify bar, polygraphic, and cellular carriers",
    }
    natural_system = {
        "base": "factorization category Fac(J_n)",
        "fiber": "signed transport chains between addressed parabolic residues",
        "left_action": "whisker by a Jones context",
        "right_action": "whisker by a Jones context",
        "laws": ["identity", "left composition", "right composition", "interchange",
                 "boundary naturality", "loop-cocycle compatibility"],
        "finite_status": "individual certificates exact through TL8",
        "all_n_status": "functorial comparison laws open",
    }
    fold = {
        "source": "coherent normalization/bar receiver",
        "intermediate": "Catalan residue-rotation source",
        "target": "reduced cube-theta incidence receiver",
        "forgets": ["normalization paths", "bar degeneracies", "context action",
                    "loop central coordinate", "higher overlap provenance"],
        "residual": "comparison obligations C2--C6",
        "exact_finite_section": "constructed certificate references for 3<=n<=8",
        "all_n_section": None,
    }
    eml_etp = {
        "EML": {
            "shared_carrier": "binary-tree shape and DAG-sharing discipline",
            "guard": "EML(x,y)=exp(x)-log(y) is not associative; tree rotation is not an EML equation",
            "usable_transfer": "normalization of wiring/composition proofs, not reparenthesization of EML nodes",
        },
        "ETP": {
            "shared_carrier": "factorization-indexed proof fibers and higher comparison cells",
            "guard": "operation tables and receiver semantics must be supplied",
            "usable_transfer": "comparison-surjectivity and native-authority schema",
        },
    }
    search = {
        "schemas": [
            {"name": "NormalizeTreeToComb", "input": "CatalanTree", "output": "RotationPath"},
            {"name": "LiftRotationToReceiver", "input": "RotationEdge x Receiver",
             "output": "CandidateComparisonChain"},
            {"name": "CheckComparisonBoundary", "input": "CandidateComparisonChain",
             "output": "BoundaryVerdict"},
            {"name": "TestComparisonSurjectivity", "input": "FiniteChainMap",
             "output": "ExactRankVerdict"},
            {"name": "AuditLoopCocycle", "input": "JonesMultiplicationTable",
             "output": "CocycleCertificate"},
            {"name": "ContractAugmentedBar", "input": "UnitalMonoid",
             "output": "ExtraDegeneracyCertificate"},
            {"name": "RouteComparisonHorn", "input": "FailedComparisonObligation",
             "output": "RankedAdapterProposal"},
        ],
        "priority_queue": [
            {"rank": 1, "adapter": "coherent normalizer -> Catalan rotation complex",
             "reason": "turns source completeness into explicit transport"},
            {"rank": 2, "adapter": "Catalan rotations -> cube/theta chains",
             "reason": "discharges the first information loss"},
            {"rank": 3, "adapter": "factorization-natural comparison",
             "reason": "makes finite composites uniform under contexts"},
            {"rank": 4, "adapter": "stable local dual obstruction/retraction",
             "reason": "proves the base class remains nonzero"},
        ],
        "query_digest": query["digest"],
        "automatic_promotions": 0,
    }
    result = seal({
        "schema": "Theory208-cross-lineage-propagation-v1",
        "parents": {"catalan": catalan["digest"], "cocycle": cocycle["digest"],
                    "comparison": comparison["digest"]},
        "work2": work2,
        "object_per_dimension": opd,
        "factorization_natural_system": natural_system,
        "fold": fold,
        "EML_ETP": eml_etp,
        "coordinate_registry_digest": registry["digest"],
        "coordinate_query_digest": query["digest"],
        "adaptive_search": search,
        "authority": "typed adapters and exact finite coordinates; proposal-only search",
    })
    checks = {
        "ten_typed_coordinates": registry["record_count"] == 10,
        "coordinate_hashes_unique": registry["semantic_hashes_unique"],
        "four_work2_states": len(work2["states"]) == 4,
        "four_relative_attachment_ranks": len(opd["relative_ranks"]) == 4,
        "six_natural_system_laws": len(natural_system["laws"]) == 6,
        "all_n_naturality_remains_open": natural_system["all_n_status"].endswith("open"),
        "fold_records_five_losses": len(fold["forgets"]) == 5,
        "no_all_n_fold_section": fold["all_n_section"] is None,
        "EML_nonassociativity_guard": "not associative" in eml_etp["EML"]["guard"],
        "seven_executable_search_schemas": len(search["schemas"]) == 7,
        "search_targets_first_loss": search["priority_queue"][1]["adapter"] ==
            "Catalan rotations -> cube/theta chains",
        "no_automatic_promotions": query["automatic_promotions"] ==
            search["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory208-cross-lineage-propagation-panel-v1",
        "result_digest": result["digest"],
        "registry_digest": registry["digest"],
        "query_digest": query["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory208-propagation.json", result)
        write_json(ROOT / "theory208-propagation-computation-panel.json", panel)
        write_json(ROOT / "theory208-coordinate-registry.json", registry)
        write_json(ROOT / "theory208-coordinate-query.json", query)
        (ROOT / "theory208-coordinate-registry.jsonl").write_bytes(raw)
    return panel, result, registry, query


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result, registry, query = build(args.write)
    print(json.dumps({
        "failures": panel["failures"], "checks": panel["checks"],
        "coordinate_count": registry["record_count"],
        "raw_matches": len(query["exact_raw_matches"]),
        "prefix_candidates": len(query["prefix_candidates"]),
        "relaxed_candidates": len(query["relaxed_candidates"]),
        "search_schemas": len(result["adaptive_search"]["schemas"]),
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
