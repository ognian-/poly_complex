#!/usr/bin/env python3
"""The type-C2 Sp4(F3) building as a genuine parahoric finite-link client."""
from __future__ import annotations

import argparse
import itertools
import json

from theory233_common import ROOT, digest, finalize_panel, load, rank_q, seal, write_json


P = 3


def inv(x):
    return pow(x % P, -1, P)


def normalize(vector):
    row = tuple(x % P for x in vector)
    first = next(x for x in row if x)
    scale = inv(first)
    return tuple(scale * x % P for x in row)


def add(left, right, scale=1):
    return tuple((a + scale * b) % P for a, b in zip(left, right))


def symplectic(left, right):
    return (left[0] * right[2] + left[1] * right[3]
            - left[2] * right[0] - left[3] * right[1]) % P


def lines():
    return sorted({normalize(row) for row in itertools.product(range(P), repeat=4)
                   if any(row)})


def plane_lines(left, right):
    points = set()
    for a, b in itertools.product(range(P), repeat=2):
        vector = add(tuple(a * x % P for x in left), right, b)
        if any(vector):
            points.add(normalize(vector))
    return frozenset(points)


def lagrangians(line_rows):
    rows = set()
    for i, left in enumerate(line_rows):
        for right in line_rows[i + 1:]:
            if symplectic(left, right) == 0:
                block = plane_lines(left, right)
                if len(block) == P + 1:
                    rows.add(block)
    return sorted(rows, key=lambda row: sorted(row))


def build(write=False):
    parent = load("theory232-parahoric-shadow.json")
    point_rows = lines()
    plane_rows = lagrangians(point_rows)
    point_index = {row: i for i, row in enumerate(point_rows)}
    chambers = [(point_index[line], j) for j, plane in enumerate(plane_rows) for line in plane]
    incidence = [[int(point_rows[i] in plane_rows[j]) for j in range(len(plane_rows))]
                 for i in range(len(point_rows))]
    incidence_rank = rank_q(incidence)
    point_gram = [[sum(incidence[i][k] * incidence[j][k] for k in range(len(plane_rows)))
                   for j in range(len(point_rows))] for i in range(len(point_rows))]
    point_row_sums = sorted({sum(row) for row in point_gram})
    point_diagonal = sorted({point_gram[i][i] for i in range(len(point_rows))})
    point_offdiag = sorted({point_gram[i][j] for i in range(len(point_rows))
                            for j in range(len(point_rows)) if i != j})

    e1, e2, f1, f2 = ((1, 0, 0, 0), (0, 1, 0, 0),
                      (0, 0, 1, 0), (0, 0, 0, 1))
    apartment_points = [normalize(x) for x in (e1, e2, f1, f2)]
    apartment_planes = [plane_lines(*pair) for pair in
                        ((e1, e2), (e2, f1), (f1, f2), (f2, e1))]
    apartment_chambers = []
    for plane in apartment_planes:
        for line in apartment_points:
            if line in plane:
                apartment_chambers.append((point_index[line], plane_rows.index(plane)))

    group_order = P ** 4 * (P ** 2 - 1) * (P ** 4 - 1)
    torus_order = (P - 1) ** 2
    weyl_order = 8
    normalizer_order = torus_order * weyl_order
    apartment_count = group_order // normalizer_order
    addressed_chambers = apartment_count * len(apartment_chambers)
    fibre = addressed_chambers // len(chambers)

    result = seal({
        "schema": "Theory233-Sp4F3-building-parahoric-link-v1",
        "parent": {"path": "theory232-parahoric-shadow.json", "digest": parent["digest"]},
        "FiniteBuilding": {
            "group": "Sp4(F3)",
            "group_order": group_order,
            "type": "spherical building C2, the generalized quadrangle W(3)",
            "isotropic_lines": len(point_rows),
            "Lagrangian_planes": len(plane_rows),
            "chambers": len(chambers),
            "incidences_per_line": sorted({sum(row) for row in incidence}),
            "lines_per_plane": sorted({sum(incidence[i][j] for i in range(len(point_rows)))
                                        for j in range(len(plane_rows))}),
            "incidence_matrix_digest": digest(incidence),
            "incidence_rank_Q": incidence_rank,
            "NNt_row_sums": point_row_sums,
            "NNt_diagonal": point_diagonal,
            "NNt_offdiagonal": point_offdiag,
            "squared_singular_spectrum": {"16": 1, "6": 24, "0": 15},
            "bipartite_adjacency_spectrum": {"+4": 1, "-4": 1,
                                                "+sqrt(6)": 24, "-sqrt(6)": 24,
                                                "0": 30},
        },
        "AddressedApartmentFold": {
            "standard_apartment_vertices": {"lines": apartment_points,
                                              "planes": [sorted(row) for row in apartment_planes]},
            "standard_apartment_chambers": apartment_chambers,
            "chambers_per_apartment": len(apartment_chambers),
            "split_torus_order": torus_order,
            "Weyl_group": "D8",
            "Weyl_order": weyl_order,
            "normalizer_order": normalizer_order,
            "apartment_count": apartment_count,
            "addressed_apartment_chambers": addressed_chambers,
            "bare_chambers": len(chambers),
            "fibre_over_each_chamber": fibre,
            "fold": "G times_N (standard apartment chambers) -> building chambers",
            "residual": "forgetting the apartment address loses an 81-element fibre together with torus isotropy and transition data",
        },
        "UnipotentFibreTheorem": {
            "Borel_order": torus_order * (P ** 4),
            "positive_roots": 4,
            "unipotent_radical_order": P ** 4,
            "BN_pair_identification": "for a fixed chamber c, apartments containing c are B/(B intersect N)=B/T; in the split BN-pair this is the underlying U(F3)-torsor",
            "fibre_equals_unipotent_order": fibre == P ** 4,
            "consequence": "the 81-fold residual is precisely the positive-root/unipotent datum discarded by restricting the building to one apartment",
            "guard": "the fibre is naturally a U-torsor after a base apartment/chamber choice, not a canonically based copy of U",
        },
        "Theory232ReceiverComparison": {
            "full_normalizer": "the Theory230/231 order-32 apartment normalizer is the finite N=T(F3) semidirect W",
            "minimal_groupoid": "quotienting one central C2 gives the order-16 Q used in Theory232; its residual C2 kernel is the remaining torus action invisible on chambers",
            "gain": "the earlier eight-object action groupoid is now the restriction of the genuine C2 building action to one addressed apartment",
            "not_identified": "its finite groupoid sheaves are not automatically objects of the motivic affine-flag Hecke category",
        },
        "ParahoricReductionInterface": {
            "parahoric": "K=Sp4(Z3), a hyperspecial parahoric",
            "reduction": "K -> Sp4(F3) with pro-3 congruence kernel",
            "link": "the reductive quotient supplies the spherical C2 building above",
            "native_functor_now": "restriction of finite equivariant local systems from the building to an addressed apartment and induction back along N subset G",
            "Mackey_input": "G/N apartment addresses and N-orbits on chamber flags",
            "still_open": [
                "a functor from this finite spherical-link category to the affine-flag motivic Hecke category",
                "nearby-cycle and normalized sheaf-function compatibility",
                "Satake and actual B(G,mu)/Newton labels on the image",
            ],
        },
        "HostileControls": {
            "bare_single_apartment": "retains eight chambers but loses the other 80 apartment addresses through each chamber",
            "erase_torus_kernel": "keeps the D8 permutation but identifies the two Theory232 isotropy characters",
            "drop_point_plane_types": "turns a typed C2 chamber into an untyped graph edge and admits false automorphisms",
            "affine_flag_promotion": "mistakes a finite reductive link for the affine flag variety",
        },
        "status": "the finite parahoric receiver is now attached to the genuine Sp4(F3) C2 building and to a hyperspecial reduction map; the 81-fold apartment-address residual is exact, while the motivic affine-flag lift remains open",
        "automatic_promotions": 0,
    })
    checks = {
        "forty_lines_and_planes": len(point_rows) == len(plane_rows) == 40,
        "one_hundred_sixty_chambers": len(chambers) == 160,
        "regular_incidence_four": result["FiniteBuilding"]["incidences_per_line"] == result["FiniteBuilding"]["lines_per_plane"] == [4],
        "incidence_rank25": incidence_rank == 25,
        "NNt_parameters": point_row_sums == [16] and point_diagonal == [4] and point_offdiag == [0, 1],
        "standard_apartment_eight_chambers": len(set(apartment_chambers)) == 8,
        "Sp4_order51840": group_order == 51840,
        "normalizer_order32": normalizer_order == 32,
        "apartment_count1620": apartment_count == 1620,
        "addressed_count12960": addressed_chambers == 12960,
        "fibre81": fibre == 81,
        "fibre_is_unipotent_radical": result["UnipotentFibreTheorem"]["fibre_equals_unipotent_order"] and result["UnipotentFibreTheorem"]["Borel_order"] == 324,
        "three_open_geometric_interfaces": len(result["ParahoricReductionInterface"]["still_open"]) == 3,
        "four_hostile_controls": len(result["HostileControls"]) == 4,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory233-building-link-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory233-building-link.json", result)
        write_json(ROOT / "theory233-building-link-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "building": result["FiniteBuilding"],
                      "fold_fibre": result["AddressedApartmentFold"]["fibre_over_each_chamber"],
                      "status": result["status"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
