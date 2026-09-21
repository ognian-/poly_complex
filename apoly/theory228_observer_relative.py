#!/usr/bin/env python3
"""Observer-relative quotient certificates and exact hostile controls."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction

from theory228_common import ROOT, file_digest, finalize_panel, load, seal, tree_digest, write_json


SOURCES = {
    "matroid_condensation": "../poly-assist/sources/arxiv/2609.20903/source",
    "perfectoid_sen": "../poly-assist/sources/arxiv/2609.08287v1/source",
    "schober_stabilization": "../poly-assist/sources/arxiv/2609.19692v1/source",
    "weighted_blowdown": "../poly-assist/sources/arxiv/2609.04023v1/source",
}


def rank(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    if not a:
        return 0
    rows, cols, pivot = len(a), len(a[0]), 0
    for column in range(cols):
        found = next((i for i in range(pivot, rows) if a[i][column]), None)
        if found is None:
            continue
        a[pivot], a[found] = a[found], a[pivot]
        scale = a[pivot][column]
        a[pivot] = [x / scale for x in a[pivot]]
        for i in range(rows):
            if i != pivot and a[i][column]:
                scale = a[i][column]
                a[i] = [x - scale * y for x, y in zip(a[i], a[pivot])]
        pivot += 1
        if pivot == rows:
            break
    return pivot


def factors_through(quotient, observer):
    fibres = {}
    for item, image in quotient.items():
        fibres.setdefault(image, set()).add(observer[item])
    return all(len(values) == 1 for values in fibres.values())


def finite_certificate():
    quotient = {i: i // 2 for i in range(6)}
    observers = {
        "block": {i: i // 2 for i in range(6)},
        "block_square": {i: (i // 2) ** 2 for i in range(6)},
        "constant": {i: 1 for i in range(6)},
    }
    escape = {i: i % 2 for i in range(6)}
    return {
        "carrier": list(range(6)), "quotient": quotient,
        "declared_observers": list(observers),
        "observer_factorizations": {name: factors_through(quotient, value)
                                    for name, value in observers.items()},
        "escape_observer": "within-fibre parity",
        "escape_factors": factors_through(quotient, escape),
        "kernel_pair_witness": [0, 1],
    }


def cusp_sen_pilot(order=4):
    # In Q[t]/(t^order), du and dv pull back to 2t dt and 3t^2 dt.
    # Columns below span all multiples of these generators that survive.
    columns = []
    for power in range(order):
        column = [0] * order
        if power + 1 < order:
            column[power + 1] = 2
        columns.append(column)
    for power in range(order):
        column = [0] * order
        if power + 2 < order:
            column[power + 2] = 3
        columns.append(column)
    matrix = [[columns[j][i] for j in range(len(columns))] for i in range(order)]
    image_rank = rank(matrix)
    smooth = [[int(i == j) for j in range(order)] for i in range(order)]
    return {
        "normalization": "u=t^2, v=t^3",
        "truncation": f"Q[t]/(t^{order})",
        "pullback_generators": ["2t dt", "3t^2 dt"],
        "image_ideal": "(t)dt", "target_dimension": order,
        "image_rank": image_rank, "cokernel_dimension": order - image_rank,
        "smooth_control_rank": rank(smooth),
        "separator": "perfectoid pullback may survive while the geometric Sen/cotangent map is not surjective",
    }


def build(write=False):
    exact = load("theory228-corpus-exact.json")
    planar = load("theory228-cyclic-planar.json")
    source_pins = {}
    for name, path in SOURCES.items():
        digest, count = tree_digest(path)
        source_pins[name] = {"read_only_path": path, "tree_sha256": digest,
                             "source_file_count": count}
    finite = finite_certificate()
    cusp = cusp_sen_pilot()
    result = seal({
        "schema": "Theory228-observer-relative-quotient-v1",
        "parents": {"theory228-corpus-exact.json": exact["digest"],
                    "theory228-cyclic-planar.json": planar["digest"]},
        "construction": {
            "type": "ObserverRelativeQuotientCertificate",
            "fields": ["source carrier", "quotient/fold", "declared observer family",
                       "factorizations O=O_bar after Q", "escape counterobservers",
                       "guards", "authority"],
            "principle": "A quotient is sufficient only relative to an explicitly declared observer family; an escape observer witnesses what it forgets.",
        },
        "finite_exact_model": finite,
        "positive_matroid_client": {
            "input": "valid rank/cardinality-labelled condensation of a finite loopless, coloopless cyclic-flat lattice",
            "observer_family": "all abelian-group-valued valuative invariants, with the source's sign convention for covaluative invariants",
            "factorization": "condensed incidence inverse -> block-summed Mobius coefficients -> universal Schubert coordinates -> observer",
            "exact_pilot": exact["C032_condensed_matroids"]["golay_exact_pilot"],
            "guards": ["constant rank and cardinality on every block",
                       "uniform containment counts within target blocks",
                       "incidence matrix retained", "observer valuative or covaluative"],
            "authority": "finite Golay reconstruction exact; family-wide sufficiency theorem source-scoped",
        },
        "counterobserver_clients": {
            "perfectoid_sen": {"exact_pilot": cusp,
                "coarse_observer": "perfectoidness of pullback tower",
                "escape_observer": "cokernel of geometric Sen/cotangent map",
                "residual": "SenCokernelResidual",
                "authority": "truncated cotangent calculation exact; perfectoid theorem source-scoped"},
            "absolute_hodge": {
                "coarse_observer": "Betti product c(A)c(B)=0",
                "escape_observer": "double DB Massey / Abel-Jacobi of A.B",
                "residual": "AbelJacobiProductResidual",
                "finite_separator": exact["C031_absolute_hodge"]["finite_pilot"],
                "authority": "finite extension separator exact; geometric formula source-scoped"},
            "cyclic_cut": {
                "coarse_observer": "token necklace after forgetting addressed cuts",
                "escape_observer": "basepoint/incidence transport",
                "residual": "CyclicCutTransportResidual",
                "addressed_orbits": planar["cyclic_orbits"]["count"],
                "forgetful_orbits": planar["hostile_forgetful_quotients"]["token_necklaces"],
                "authority": "bounded exhaustive"},
            "schober": {"coarse_observer": "prelocalized spherical-monad quotient",
                "escape_observer": "Radon-compatible autoequivalence after suspension stabilization",
                "residual": "SuspensionStabilizationResidual", "authority": "source-scoped"},
            "weighted_blowdown": {"coarse_observer": "bare contraction/blowdown",
                "escape_observer": "stacky weights and scheme-theoretic exceptional fibre",
                "residual": "StackyWeightResidual", "authority": "source-scoped"},
        },
        "source_pins": source_pins,
        "search_rule": {
            "name": "CertifyObserverFamilySufficientStatistic",
            "input_sorts": ["TypedQuotient", "ObserverFamily", "CounterobserverFamily"],
            "output_sort": "ObserverFamilySufficientStatistic",
            "residual": "ObserverClassEscapeResidual",
            "promotion": "manual theorem adjudication only",
        },
        "automatic_promotions": 0,
    })
    checks = {
        "finite_family_factors": all(finite["observer_factorizations"].values()),
        "escape_does_not_factor": not finite["escape_factors"],
        "cusp_rank_three": cusp["image_rank"] == 3,
        "cusp_cokernel_one": cusp["cokernel_dimension"] == 1,
        "smooth_hostile_control_surjective": cusp["smooth_control_rank"] == 4,
        "golay_inverse_retained": result["positive_matroid_client"]["exact_pilot"]["inverse_exact"],
        "addressed_cut_strictly_richer": result["counterobserver_clients"]["cyclic_cut"]["addressed_orbits"]
            > result["counterobserver_clients"]["cyclic_cut"]["forgetful_orbits"],
        "five_counterobserver_families": len(result["counterobserver_clients"]) == 5,
        "all_sources_nonempty": all(row["source_file_count"] > 0 for row in source_pins.values()),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory228-observer-relative-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory228-observer-relative.json", result)
        write_json(ROOT / "theory228-observer-relative-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "counterobservers": len(result["counterobserver_clients"]),
                      "sen_cokernel": result["counterobserver_clients"]["perfectoid_sen"]["exact_pilot"]["cokernel_dimension"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
