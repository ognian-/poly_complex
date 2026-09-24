#!/usr/bin/env python3
"""Exact finite receivers for the three Batch 011 manual questions.

This is intentionally not a general toric, stack, or derived-category engine.
It checks a new two-term arrow-cone construction on the existing finite toric
fixture and an ordered kernel filtration on the local rational stack observer.
"""

from __future__ import annotations

from fractions import Fraction
from hashlib import sha256
from itertools import product
from math import comb
import json
from pathlib import Path

from theory158_toric import exterior_basis, in_span

ROOT = Path(__file__).resolve().parents[1]


def load(path: str) -> dict:
    return json.loads((ROOT / path).read_text())


def rank(matrix: list[list[int]]) -> int:
    if not matrix:
        return 0
    a = [[Fraction(x) for x in row] for row in matrix]
    width = len(a[0])
    assert all(len(row) == width for row in a)
    pivot_row = 0
    for column in range(width):
        pivot = next((j for j in range(pivot_row, len(a)) if a[j][column]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        scale = a[pivot_row][column]
        a[pivot_row] = [entry / scale for entry in a[pivot_row]]
        for j in range(len(a)):
            if j != pivot_row and a[j][column]:
                factor = a[j][column]
                a[j] = [x - factor * y for x, y in zip(a[j], a[pivot_row])]
        pivot_row += 1
        if pivot_row == len(a):
            break
    return pivot_row


def arrow_cone(source_dim: int, target_dim: int, matrix: list[list[int]]) -> dict:
    """C(f): C_1=source -> C_0=target; no map is inferred from incidence."""
    if matrix is None:
        raise ValueError("an actual differential matrix is required")
    assert len(matrix) == target_dim and all(len(row) == source_dim for row in matrix)
    r = rank(matrix)
    return {"degree_1_kernel": source_dim - r,
            "degree_0_cokernel": target_dim - r, "rank": r}


def toric() -> dict:
    panel = load("theory158-toric-klyachko-panel.json")
    old = {tuple(row["u"]): row for row in panel["P3"]["points"]}
    new = {tuple(row["u"]): row for row in panel["blowup"]["points"]}
    common = sorted(old.keys() & new.keys())
    deleted = sorted(old.keys() - new.keys())

    def local(row: dict) -> list[int]:
        # Recompute active-normal rank over Q instead of copying panel rank.
        r = rank(row["normals"])
        assert r == row["rank"]
        return [comb(3-r, k-r) if r <= k else 0 for k in range(4)]

    deletion = [sum(local(old[u])[k] for u in deleted) for k in range(4)]
    fibre = [sum(local(old[u])[k] - local(new[u])[k] for u in common)
             for k in range(4)]
    nested = all(set(old[u]["active"]) <= set(new[u]["active"]) for u in common)
    monotone = all(local(old[u])[k] >= local(new[u])[k]
                   for u in common for k in range(4))
    # Compute explicit exterior bases in the *same ambient* wedge^k Q^3;
    # every new basis vector must belong to the old subspace. This checks
    # the actual inclusion rather than guessing it from nested ray names.
    cone_h1 = [0, 0, 0, 0]
    cone_h0 = [0, 0, 0, 0]
    inclusion_tests = 0
    for u in common:
        old_rays = dict(zip(old[u]["active"], old[u]["normals"]))
        new_rays = dict(zip(new[u]["active"], new[u]["normals"]))
        assert all(old_rays[name] == new_rays[name] for name in old_rays)
        for k in range(4):
            old_basis = exterior_basis(old[u]["normals"], k)
            new_basis = exterior_basis(new[u]["normals"], k)
            assert len(old_basis) == local(old[u])[k]
            assert len(new_basis) == local(new[u])[k]
            assert all(in_span(vector, old_basis, k) for vector in new_basis)
            inclusion_tests += 1
            cone_h0[k] += len(old_basis) - len(new_basis)
    assert cone_h0 == fibre
    total = [x+y for x, y in zip(deletion, fibre)]
    assert nested and monotone
    assert len(common) == 31 and len(deleted) == 4
    assert deletion == [0, 0, 3, 4]
    assert fibre == [0, 3, 6, 0]
    assert total == [0, 3, 9, 4] == panel["residual"]["total"]
    # Equal underlying one-dimensional spaces do not determine T-I:
    # T=1 has the zero differential, whereas T=2 has the identity.
    identity_monodromy = arrow_cone(1, 1, [[0]])
    doubling_monodromy = arrow_cone(1, 1, [[1]])
    assert identity_monodromy != doubling_monodromy
    horn = next(row["payload"] for row in
                map(json.loads, (ROOT / "atlas-deltas/theory158/atlas/higher_cells.jsonl").read_text().splitlines())
                if row["payload"]["id"] == "t158-h-toriccone")
    horn_declares_filler = horn["status"] == "native-filled" and "filler_map" in horn
    assert horn["status"] == "proposal-horn" and not horn_declares_filler
    return {"common_weights": len(common), "deleted_weights": len(deleted),
            "explicit_exterior_basis_inclusion_tests": inclusion_tests,
            "deletion_packet": deletion, "surviving_fibre_packet": fibre,
            "total_cokernel_character": total, "common_weight_arrow_cone_H1": cone_h1,
            "common_weight_arrow_cone_H0": cone_h0,
            "monodromy_hostile_T_equals_1": identity_monodromy,
            "monodromy_hostile_T_equals_2": doubling_monodromy,
            "horn_declares_native_filler": horn_declares_filler,
            "missing": "declared endomorphism and intertwining chain map into C(T-I)"}


def toric_p2_transfer() -> dict:
    """Independent two-dimensional fan enumeration under the cited formula."""
    old_rays = {"e1": (1, 0), "e2": (0, 1), "minus": (-1, -1)}
    new_rays = {**old_rays, "exceptional": (1, 1)}
    for cyclic in (("e1", "e2", "minus"),
                   ("e1", "exceptional", "e2", "minus")):
        rays = old_rays if len(cyclic) == 3 else new_rays
        assert all(rays[a][0]*rays[b][1] - rays[a][1]*rays[b][0] == 1
                   for a, b in zip(cyclic, cyclic[1:] + cyclic[:1]))

    def points(rays: dict) -> dict:
        answer = {}
        for u in product(range(-4, 5), repeat=2):
            pairings = {name: sum(a*b for a, b in zip(u, vector))
                        for name, vector in rays.items()}
            if min(pairings.values()) >= -1:
                active = {name: rays[name] for name, value in pairings.items()
                          if value == -1}
                answer[u] = {"active": active, "rank": rank(list(active.values()))}
        return answer

    def factor(r: int) -> list[int]:
        return [comb(2-r, k-r) if r <= k else 0 for k in range(3)]

    old, new = points(old_rays), points(new_rays)
    common = sorted(old.keys() & new.keys())
    deleted = sorted(old.keys() - new.keys())
    assert len(old) == 10 and len(new) == 9
    assert deleted == [(-1, -1)]
    for u in common:
        assert set(old[u]["active"]) <= set(new[u]["active"])
        assert all(old[u]["active"][name] == new[u]["active"][name]
                   for name in old[u]["active"])
        assert old[u]["rank"] <= new[u]["rank"]
        # In degree one an old/new rank-one space is the shared ray line;
        # a new rank-two space is zero. In degree two both are the ambient
        # one-dimensional wedge^2 Q^2. These verify the actual inclusions.
        if old[u]["rank"] == new[u]["rank"] == 1:
            assert rank(list(old[u]["active"].values()) +
                        list(new[u]["active"].values())) == 1
    old_total = [sum(factor(row["rank"])[k] for row in old.values())
                 for k in range(3)]
    new_total = [sum(factor(row["rank"])[k] for row in new.values())
                 for k in range(3)]
    deletion = [sum(factor(old[u]["rank"])[k] for u in deleted)
                for k in range(3)]
    fibre = [sum(factor(old[u]["rank"])[k] - factor(new[u]["rank"])[k]
                 for u in common) for k in range(3)]
    shifted = [list(u) for u in common if old[u]["rank"] != new[u]["rank"]]
    assert old_total == [1, 8, 10] and new_total == [1, 6, 9]
    assert deletion == [0, 0, 1] and fibre == [0, 2, 0]
    assert shifted == [[-1, 0], [0, -1]]
    return {"old_dimensions": old_total, "blowup_dimensions": new_total,
            "smooth_complete_cone_counts": [3, 4],
            "deleted_weights": [list(u) for u in deleted],
            "surviving_rank_shift_weights": shifted,
            "deletion_packet": deletion, "surviving_fibre_packet": fibre,
            "total_loss": [x+y for x, y in zip(deletion, fibre)],
            "scope": "fixed smooth complete P2 fan and its one-ray point subdivision"}


def stacky() -> dict:
    source = load("evidence/Stacky-subdivision-residual-v1.json")
    atlas = load("evidence/Relative-presentation-descent-promoted-atlas-v1.json")
    generated = [next(row for row in atlas["edges"] if row["id"] == ident)
                 for ident in ("cnl-e00018", "cnl-e00019")]
    production = next(row for row in atlas["higher_cells"]
                      if row["id"] == "cnl-production-h00012")
    assert production["incidence"] == [row["id"] for row in generated]
    assert all(row["kind"] == "typed-ConstructStackySubdivisionResidual"
               and row["reflects"] is False for row in generated)
    assert all("dimension_matrix" not in row and "root_order" not in row
               for row in generated)
    first = source["representation_residual"]["dimension_matrix"]
    generator = source["representation_residual"]["kernel_generator"]
    assert first == [[1, 1]] and generator == [1, -1]
    assert sum(first[0][j]*generator[j] for j in range(2)) == 0
    assert source["geometric_residual"]["exceptional_homology"]["2"] == 1
    c_first = arrow_cone(2, 1, first)
    c_second = arrow_cone(1, 0, [])
    c_composite = arrow_cone(2, 0, [])
    alternative_first = arrow_cone(2, 0, [])
    alternative_second = arrow_cone(0, 0, [])
    same_composite_different_stage_order = (
        c_composite["degree_1_kernel"] == alternative_first["degree_1_kernel"]
        and (c_first["degree_1_kernel"], c_second["degree_1_kernel"])
        != (alternative_first["degree_1_kernel"], alternative_second["degree_1_kernel"]))
    assert same_composite_different_stage_order
    # f is surjective, so 0 -> ker f -> ker(gf) -> ker g -> 0.
    assert [c_first["degree_1_kernel"], c_composite["degree_1_kernel"],
            c_second["degree_1_kernel"]] == [1, 2, 1]
    return {"first_coarse_dimension_map": first,
            "first_isotropy_kernel_generator": generator,
            "first_arrow_cone": c_first,
            "second_exceptional_arrow_cone": c_second,
            "composite_arrow_cone": c_composite,
            "ordered_kernel_filtration_ranks": [1, 2, 1],
            "generated_input_edge_ids": [row["id"] for row in generated],
            "hostile_collapsed_stage_has_lost_order": same_composite_different_stage_order,
            "generated_grammar_edges_are_geometric_maps": any(
                "dimension_matrix" in row or "root_order" in row for row in generated)}


def stabilizers() -> dict:
    evidence = load("evidence/Theory128-stabilizers-and-invariants-v1.json")
    edge_lines = (ROOT / "atlas-deltas/theory128/atlas/edges.jsonl").read_text().splitlines()
    edge = next(row["payload"] for row in map(json.loads, edge_lines)
                if row["payload"]["id"] == "t128-e-work-3745")
    chars = evidence["summary"]["characters"]
    class_sizes = (1, 3, 2)
    numerators = {name: sum(size * value for size, value in zip(class_sizes, char))
                  for name, char in chars.items() if name != "class_order"}
    assert all(value % 6 == 0 for value in numerators.values())
    dims = {name: value // 6 for name, value in numerators.items()}
    panel = ROOT / evidence["panel"]
    assert sha256(panel.read_bytes()).hexdigest() == evidence["panel_sha256"]
    panel_data = json.loads(panel.read_text())
    field_guard = panel_data["interfaces"]["common_field_guard"]
    assert "characteristic zero or characteristic not 2 or 3" in field_guard
    assert dims == {"C_L": 5, "M": 5, "N": 4}
    assert chars["M"] != chars["N"]
    assert edge["kind"] == "evidence-ingestion" and edge["reflects"] is False
    assert edge["strength"] == "scoped receipt"
    assert evidence["failures"] == 0 and evidence["check_count"] == 8
    return {"S3_invariant_dimensions": dims,
            "M_N_characters_differ": chars["M"] != chars["N"],
            "field_guard": field_guard,
            "edge_kind": edge["kind"], "edge_reflects": edge["reflects"],
            "receipt_failures": evidence["failures"],
            "edge_is_coefficient_bearing_map": any(
                key in edge for key in ("matrix", "chain_map", "linear_map", "equivariant_map")),
            "missing": "geometrically defined lower-rank N-to-M incidence map"}


def main() -> dict:
    t, p2, s, r = toric(), toric_p2_transfer(), stacky(), stabilizers()
    try:
        arrow_cone(1, 1, None)
        missing_map_rejected = False
    except ValueError:
        missing_map_rejected = True
    hostiles = {
        "cone-word-does-not-supply-map": missing_map_rejected and not t["horn_declares_native_filler"],
        "monodromy-not-determined-by-carrier":
            t["monodromy_hostile_T_equals_1"] != t["monodromy_hostile_T_equals_2"],
        "two-generated-input-edges-not-forgetful-maps":
            not s["generated_grammar_edges_are_geometric_maps"],
        "composite-residual-does-not-preserve-stage-order":
            s["hostile_collapsed_stage_has_lost_order"],
        "evidence-ingestion-not-semantic-arrow":
            r["edge_kind"] == "evidence-ingestion" and
            not r["edge_reflects"] and not r["edge_is_coefficient_bearing_map"],
    }
    assert all(hostiles.values())
    return {"schema": "Theory255-finite-receiver-check-v1",
            "toric": t, "toric_P2_transfer": p2,
            "stacky": s, "theory128": r,
            "hostile_checks": hostiles,
            "hostiles_passed": [name for name, passed in hostiles.items() if passed],
            "automatic_promotions": 0}


if __name__ == "__main__":
    print(json.dumps(main(), sort_keys=True, indent=2))
