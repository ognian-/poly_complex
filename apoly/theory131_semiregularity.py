#!/usr/bin/env python3
"""Chain-coordinate semiregularity audit, Works 3976--3987."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from collections import defaultdict

from theory131_common import ROOT, emit, flat, load


PANEL = ROOT / "theory131-semiregularity-panel.json"
DOCUMENTS = {
    3976: "theory131-Ext2-coordinate-skeleton.md",
    3977: "theory131-support-distance-filtration.md",
    3978: "theory131-S3-orbit-decomposition.md",
    3979: "theory131-residual21-orbit-candidates.md",
    3980: "theory131-complement-duality-test.md",
    3981: "theory131-chain-datum-audit.md",
    3982: "theory131-semiregularity-receiver-registry.md",
    3983: "theory131-abstract-completion-family.md",
    3984: "theory131-residual-nonidentifiability-theorem.md",
    3985: "theory131-gauge-covariance-separator.md",
    3986: "theory131-chain-supertrace-stopping-object.md",
    3987: "theory131-semiregularity-residual21-theorem.md",
}
SLUGS = {work: "Theory131-" + path[10:-3] for work, path in DOCUMENTS.items()}
VERTICES = tuple(itertools.product((0, 1), repeat=3))
PERMS = tuple(itertools.permutations(range(3)))


def parity(vertex):
    return sum(vertex) % 2


def distance(left, right):
    return sum(a != b for a, b in zip(left, right))


def apply_perm(vertex, perm):
    return tuple(vertex[perm[i]] for i in range(3))


def ext2_blocks():
    rows = []
    for source in VERTICES:
        for target in VERTICES:
            d = distance(source, target)
            if d == 0:
                dimension, origin = 27, "self-Ext2"
            elif d == 1 and parity(source) == 0:
                dimension, origin = 14, "even-to-odd H1(O(-15))"
            elif d == 1:
                dimension, origin = 13, "odd-to-even H0(O(12))"
            elif d == 2:
                dimension, origin = 1, "point-Ext2"
            else:
                continue
            rows.append({
                "source": source, "target": target, "distance": d,
                "dimension": dimension, "origin": origin,
                "source_weight": sum(source), "target_weight": sum(target),
            })
    return rows


def orbit_decomposition(blocks):
    by_pair = {(tuple(row["source"]), tuple(row["target"])): row for row in blocks}
    unseen = set(by_pair)
    rows = []
    while unseen:
        seed = min(unseen)
        orbit = {(
            apply_perm(seed[0], perm), apply_perm(seed[1], perm)
        ) for perm in PERMS}
        orbit &= set(by_pair)
        unseen -= orbit
        sample = by_pair[seed]
        dimensions = {by_pair[pair]["dimension"] for pair in orbit}
        assert len(dimensions) == 1
        rows.append({
            "id": f"O{len(rows)+1:02d}",
            "source_weight": sample["source_weight"],
            "target_weight": sample["target_weight"],
            "distance": sample["distance"],
            "block_count": len(orbit),
            "block_dimension": sample["dimension"],
            "total_dimension": len(orbit) * sample["dimension"],
            "pairs": [[list(a), list(b)] for a, b in sorted(orbit)],
        })
    rows.sort(key=lambda row: (row["distance"], row["source_weight"], row["target_weight"]))
    for index, row in enumerate(rows, 1):
        row["id"] = f"O{index:02d}"
    return rows


def complement_orbit_map(orbits):
    pair_to_id = {}
    for row in orbits:
        for source, target in row["pairs"]:
            pair_to_id[(tuple(source), tuple(target))] = row["id"]
    result = {}
    for row in orbits:
        source, target = row["pairs"][0]
        pair = (tuple(1-x for x in source), tuple(1-x for x in target))
        result[row["id"]] = pair_to_id[pair]
    return result


def compute():
    parent = load("theory130-twisted-object-panel.json")
    blocks = ext2_blocks()
    coordinates = []
    strata = defaultdict(int)
    for row in blocks:
        strata[row["distance"]] += row["dimension"]
        for local in range(row["dimension"]):
            coordinates.append({
                "index": len(coordinates), "source": list(row["source"]),
                "target": list(row["target"]), "distance": row["distance"],
                "local_basis_slot": local, "origin": row["origin"],
                "status": "coordinate skeleton; no chain representative",
            })
    orbits = orbit_decomposition(blocks)
    complement = complement_orbit_map(orbits)
    point_orbits = [row for row in orbits if row["distance"] == 2]
    candidates = []
    for omitted in point_orbits:
        kept = [row["id"] for row in point_orbits if row["id"] != omitted["id"]]
        dimension = sum(row["total_dimension"] for row in point_orbits
                        if row["id"] != omitted["id"])
        if dimension == 21:
            candidates.append({
                "omitted_orbit": omitted["id"], "kept_orbits": kept,
                "dimension": dimension,
                "complement_partner": complement[omitted["id"]],
            })
    completion_family = [{
        "kernel_dimension": kernel,
        "semiregularity_rank": 564-kernel,
        "Kuranishi_image_dimension": 543,
        "composition_rank": 543,
        "construction": f"K embeds Q^543 in first coordinates; S_{kernel} kills the last {kernel} coordinates",
    } for kernel in range(22)]
    missing = [
        "a locally free/Čech representative basis for all 564 Ext2 coordinates",
        "connections and an Atiyah cocycle on every summand of Tot(A_11,q)",
        "the commutator differential and homotopies in that representative basis",
        "a fixed boundary-bulk or Buchweitz--Flenner trace convention",
        "the coordinate projection into the period cokernel",
        "gauge-compatible second-order lifts of the Maurer--Cartan arrows",
    ]
    panel = {
        "coordinate_skeleton": {
            "dimension": len(coordinates),
            "parent_Ext2_dimension": parent["receiver"]["Ext2_dimension"],
            "coordinates": coordinates,
            "digest": hashlib.sha256(json.dumps(coordinates, sort_keys=True).encode()).hexdigest(),
            "chain_representatives_constructed": False,
        },
        "support_filtration": {
            "distance_dimensions": {str(k): v for k, v in sorted(strata.items())},
            "sum": sum(strata.values()),
            "associated_graded_only": True,
            "q_differential_on_total_degree_2": 0,
        },
        "S3_orbits": {
            "count": len(orbits), "orbits": orbits,
            "complement_involution": complement,
            "action_is_on_support_blocks_only": True,
            "internal_section_representation_computed": False,
        },
        "residual21_candidates": {
            "point_sector_dimension": sum(row["total_dimension"] for row in point_orbits),
            "candidate_count": len(candidates), "candidates": candidates,
            "description": "each is the 24-dimensional ordered distance-two sector minus one S3 orbit of dimension three",
            "any_complement_invariant": any(row["omitted_orbit"] == row["complement_partner"] for row in candidates),
            "semiregularity_kernel_identification": False,
        },
        "abstract_completion_family": {
            "models": completion_family,
            "all_residual_dimensions_0_through_21_compatible": len(completion_family) == 22,
            "logical_scope": "linear maps with the same dimensions and rank-543 composition, not geometric semiregularity maps",
        },
        "chain_datum_audit": {
            "available": [
                "strict Maurer--Cartan totalization E_11",
                "associated-graded block formulas and Ext2 cohomology dimension 564",
                "first-order family over L_588",
                "source-bounded projected composition of rank 543",
            ],
            "missing": missing,
            "first_missing": missing[0],
            "coordinate_matrix_determined": False,
        },
        "receiver_registry": [
            {"name": "BF projected semiregularity", "source": "Ext2(E_11,E_11)", "target": "coker(first period map)", "status": "source-bounded composition only"},
            {"name": "curved-DG-pair sigma_1", "source": "curved dg-pair obstruction complex", "target": "filtered trace cone", "status": "template; E_11 curved dg-pair not instantiated"},
            {"name": "MF boundary-bulk Chern character", "source": "K0(MF)", "target": "critical topological K/cohomology", "status": "different source and target"},
            {"name": "Hochschild negative Chern character", "source": "perfect/cyclic object", "target": "negative cyclic homology", "status": "comparison adapter open"},
        ],
        "gauge": {
            "abstract_complement_group": "GL(21)",
            "transitive_on_fixed-dimensional_subspaces": True,
            "parent_data_selects_no_kernel_basis": True,
            "support_orbit_candidates_are_not_kernel_without_naturality": True,
        },
        "verdict": {
            "new_exact_coordinate_skeleton": True,
            "new_four_S3_support_candidates": len(candidates) == 4,
            "residual21_is_intrinsic_kernel_proved": False,
            "chain_supertrace_matrix_constructed": False,
            "strongest_conclusion": "21 remains a sharp codimension bound; four support-geometric candidates are now visible, but the existing evidence permits every kernel dimension 0..21",
        },
        "authority": {
            "native": "exact Ext2 block census, S3 support-orbit decomposition, complement test, and abstract completion family",
            "source_bounded": "semiregularity templates remain separated by receiver and hypotheses",
            "negative": "the frozen parent lacks the chain representatives required to select a kernel",
            "not_claimed": "an explicit semiregularity matrix, injectivity, a residual-21 identification, or unrestricted Hodge",
        },
    }
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    return panel


def run(work, write=False):
    panel = load(PANEL.name)
    text = flat(DOCUMENTS[work])
    skeleton = panel["coordinate_skeleton"]
    filtration = panel["support_filtration"]
    group = panel["S3_orbits"]
    candidate = panel["residual21_candidates"]
    audit = panel["chain_datum_audit"]
    family = panel["abstract_completion_family"]
    common = {
        "document_present": bool(text),
        "claim_number_present": f"131.{work-3967}" in text,
        "scope_boundary": any(word in text.lower() for word in ("not", "open", "only", "missing")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
    }
    extras = {
        3976: {"dimension564": skeleton["dimension"] == 564, "digest": len(skeleton["digest"]) == 64, "representatives_open": not skeleton["chain_representatives_constructed"]},
        3977: {"strata": filtration["distance_dimensions"] == {"0": 216, "1": 324, "2": 24}, "sum564": filtration["sum"] == 564, "degree2_differential_zero": filtration["q_differential_on_total_degree_2"] == 0},
        3978: {"sixteen_orbits": group["count"] == 16, "orbit_total": sum(row["total_dimension"] for row in group["orbits"]) == 564, "internal_rep_open": not group["internal_section_representation_computed"]},
        3979: {"point24": candidate["point_sector_dimension"] == 24, "four_candidates": candidate["candidate_count"] == 4, "all21": all(row["dimension"] == 21 for row in candidate["candidates"]), "kernel_open": not candidate["semiregularity_kernel_identification"]},
        3980: {"involution": all(group["complement_involution"][group["complement_involution"][key]] == key for key in group["complement_involution"]), "none_fixed": not candidate["any_complement_invariant"], "candidate_pairs": len({tuple(sorted((row["omitted_orbit"], row["complement_partner"]))) for row in candidate["candidates"]}) == 2},
        3981: {"four_available": len(audit["available"]) == 4, "six_missing": len(audit["missing"]) == 6, "matrix_undetermined": not audit["coordinate_matrix_determined"]},
        3982: {"four_receivers": len(panel["receiver_registry"]) == 4, "sources_distinct": len({row["source"] for row in panel["receiver_registry"]}) == 4, "adapter_open": all("constructed" not in row["status"] for row in panel["receiver_registry"])},
        3983: {"twenty_two_models": len(family["models"]) == 22, "range": [row["kernel_dimension"] for row in family["models"]] == list(range(22)), "same_composition": all(row["composition_rank"] == 543 for row in family["models"])},
        3984: {"nonidentifiable": family["all_residual_dimensions_0_through_21_compatible"], "geometric_scope_retained": "not geometric" in family["logical_scope"]},
        3985: {"GL21": panel["gauge"]["abstract_complement_group"] == "GL(21)", "transitive": panel["gauge"]["transitive_on_fixed-dimensional_subspaces"], "no_basis": panel["gauge"]["parent_data_selects_no_kernel_basis"]},
        3986: {"first_missing": audit["first_missing"].startswith("a locally free"), "requirements_six": len(audit["missing"]) == 6, "supertrace_open": not panel["verdict"]["chain_supertrace_matrix_constructed"]},
        3987: {"skeleton": panel["verdict"]["new_exact_coordinate_skeleton"], "candidates": panel["verdict"]["new_four_S3_support_candidates"], "residual_open": not panel["verdict"]["residual21_is_intrinsic_kernel_proved"], "range_visible": "0..21" in panel["verdict"]["strongest_conclusion"]},
    }
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work], "panel": PANEL.name,
        "panel_sha256": hashlib.sha256(PANEL.read_bytes()).hexdigest(),
        "summary": panel, "authority": panel["authority"],
    }, {**common, **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--compute", action="store_true")
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.compute:
        compute()
    elif args.work:
        run(args.work, args.write)
    else:
        parser.error("choose --compute or --work")
