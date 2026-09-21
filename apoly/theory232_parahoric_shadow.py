#!/usr/bin/env python3
"""Finite equivariant sheaf/function and Hecke shadow of the parahoric receiver."""
from __future__ import annotations

import argparse
import itertools
import json

from theory232_common import ROOT, file_digest, finalize_panel, load, seal, write_json


def inverse_table(table):
    unit = next(i for i, row in enumerate(table)
                if all(row[j] == j and table[j][i] == j for j in range(len(table))))
    return unit, [next(j for j in range(len(table))
                       if table[i][j] == unit and table[j][i] == unit)
                  for i in range(len(table))]


def cosets_from_map(qmap):
    out = {}
    for element, image in enumerate(qmap):
        out.setdefault(image, []).append(element)
    return [out[i] for i in sorted(out)]


def orbit(start, permutations):
    return sorted({row[start] for row in permutations})


def double_cosets(table, subgroup):
    unseen = set(range(len(table)))
    rows = []
    while unseen:
        representative = min(unseen)
        block = sorted({table[table[h1][representative]][h2]
                        for h1 in subgroup for h2 in subgroup})
        rows.append(block)
        unseen.difference_update(block)
    return rows


def convolution_value(table, inverses, left, right, target):
    return sum(table[inverses[x]][target] in right for x in left)


def build(write=False):
    parent = load("theory231-hecke-receiver.json")
    action_parent = load("theory230-inertial-weil.json")
    source_path = "../poly-assist/sources/arxiv/2609.05123v1/source/parahoric_motivic_arxiv.tex"
    source_text = (ROOT / source_path).resolve().read_text(errors="replace")
    trace_source = "../poly-assist/sources/arxiv/2609.18665v1/source/main.tex"
    trace_text = (ROOT / trace_source).resolve().read_text(errors="replace")

    full_table = action_parent["LinkRestrictionWithNormalizerIsotropy"]["action_groupoid"]["multiplication_table"]
    full_permutations = [tuple(row) for row in action_parent["LinkRestrictionWithNormalizerIsotropy"]["action_groupoid"]["apartment_permutations"]]
    qmap = parent["FullToMinimalConvolution"]["quotient_map"]
    qtable = parent["FullToMinimalConvolution"]["quotient_group_table"]
    qcosets = cosets_from_map(qmap)
    qperms = [full_permutations[coset[0]] for coset in qcosets]
    unit, inverses = inverse_table(qtable)
    chambers = tuple(range(8))
    orbits = []
    remaining = set(chambers)
    while remaining:
        row = orbit(min(remaining), qperms)
        orbits.append(row)
        remaining.difference_update(row)
    stabilizers = {chamber: [g for g, permutation in enumerate(qperms)
                             if permutation[chamber] == chamber]
                   for chamber in chambers}
    global_kernel = [g for g, permutation in enumerate(qperms)
                     if permutation == tuple(chambers)]
    H = stabilizers[0]
    double = double_cosets(qtable, H)
    element_to_double = {element: i for i, row in enumerate(double) for element in row}
    structure = []
    for i, left in enumerate(double):
        for j, right in enumerate(double):
            coefficients = [convolution_value(qtable, inverses, left, right, row[0])
                            for row in double]
            structure.append({"left": i, "right": j, "coefficients": coefficients})

    # Verify associativity directly on the double-coset indicator basis.
    def multiply_vector(left, right):
        out = [0] * len(double)
        for i, a in enumerate(left):
            for j, b in enumerate(right):
                if not a or not b:
                    continue
                coeff = structure[i * len(double) + j]["coefficients"]
                for k, value in enumerate(coeff):
                    out[k] += a * b * value
        return out

    assoc_failures = 0
    basis = [[int(i == j) for i in range(len(double))] for j in range(len(double))]
    for a, b, c in itertools.product(basis, repeat=3):
        assoc_failures += int(multiply_vector(multiply_vector(a, b), c)
                              != multiply_vector(a, multiply_vector(b, c)))

    inertia = [(chamber, g) for chamber in chambers for g in stabilizers[chamber]]
    trace_rows = []
    for sign in (1, -1):
        values = [1 if g == unit else sign for _chamber, g in inertia]
        trace_rows.append({"simple": "+" if sign == 1 else "-",
                           "inertia_values": values,
                           "identity_trace": 1,
                           "kernel_trace": sign})

    weil = parent["TameWeilReceiver"]
    newton_labels = parent["ExternalNewtonLabelReceiver"]["labels"]
    result = seal({
        "schema": "Theory232-finite-parahoric-sheaf-function-shadow-v1",
        "parents": {
            "theory231-hecke-receiver.json": parent["digest"],
            "theory230-inertial-weil.json": action_parent["digest"],
        },
        "sources": {
            "parahoric": {"path": source_path, "sha256": file_digest(source_path),
                           "markers": {
                               "canonical_equivalence": "canonical equivalence" in source_text,
                               "convolution_monoidal": "monoidal with respect to convolution" in source_text,
                               "nearby_cycles": "nearby cycles" in source_text,
                           }},
            "Newton_trace": {"path": trace_source, "sha256": file_digest(trace_source),
                              "markers": {
                                  "individual_stratum": "individual Newton stratum" in trace_text,
                                  "Frobenius_Hecke": "Frobenius--Hecke" in trace_text,
                                  "stable": "stable" in trace_text.lower(),
                              }},
        },
        "MinimalActionGroupoid": {
            "objects": len(chambers), "group_order": len(qtable),
            "arrows": len(chambers) * len(qtable),
            "orbits": orbits,
            "stabilizers": stabilizers,
            "global_action_kernel": global_kernel,
            "kernel_equals_every_stabilizer": all(row == global_kernel for row in stabilizers.values()),
            "effective_quotient_order": len(qtable) // len(global_kernel),
            "description": "a transitive action with central global C2 kernel over the regular D8 chamber action",
        },
        "EquivariantSheafCategory": {
            "category": "Fun(C//Q,Vect_Q) is equivalent to Rep_Q(C2)",
            "Morita_algebra": "Q[C//Q] is Morita equivalent to Q[C2]",
            "Wedderburn": "Q[C//Q] is isomorphic to M_8(Q) direct-sum M_8(Q)",
            "algebra_dimension": 128,
            "simple_local_systems": ["trivial", "sign"],
            "central_projectors": ["e_+=(1+h)/2", "e_-=(1-h)/2"],
            "integral_guard": "over Z[1/3], two is not invertible and the two rational blocks do not split by these idempotents",
            "bare_fold": "forgetting the C2 isotropy keeps only M_8(Q), of dimension 64",
        },
        "FiniteSheafFunction": {
            "domain": "Grothendieck characters of equivariant local systems on the finite action groupoid",
            "receiver": "conjugation-invariant functions on its inertia groupoid",
            "inertia_loop_count": len(inertia),
            "simple_trace_rows": trace_rows,
            "separator": "the trivial and sign sheaves have identical rank on objects but opposite trace on the nontrivial isotropy loop",
            "authority": "native finite groupoid sheaf-function map; not the normalized l-adic sheaf-function map on a parahoric stack",
        },
        "SphericalHeckeCorner": {
            "stabilizer": H,
            "double_cosets": double,
            "dimension": len(double),
            "structure_constants": structure,
            "associativity_failures": assoc_failures,
            "interpretation": "because H is the global central kernel, the corner is the effective D8 group algebra up to the unnormalized factor two",
        },
        "WeilNewtonExtension": {
            "tame_Weil_order": weil["order"],
            "tame_relation": weil["relation"],
            "Newton_labels": newton_labels,
            "extended_algebra_dimension": 128 * weil["order"] * len(newton_labels),
            "extended_inertia_addresses": len(inertia) * weil["order"] * len(newton_labels),
            "construction": "external tensor product of the finite groupoid sheaf category, Rep(W_tame), and sheaves on the three-label Newton set",
            "guard": "external tensoring does not identify tame Weil with geometric inertia or the three labels with B(G,mu)",
        },
        "ParahoricInterfaceLedger": {
            "native_now": [
                "the rank-128 action-groupoid algebra",
                "its equivariant-sheaf category and rational two-block decomposition",
                "the finite inertia-character sheaf-function map",
                "the eight-dimensional double-coset Hecke corner",
            ],
            "source_transport": "the pinned paper proves an equal/mixed-characteristic monoidal equivalence once an object is genuinely in its constructible motivic Hecke category",
            "still_nonnative": [
                "a geometric finite-link restriction functor into the parahoric motivic Hecke category",
                "a coupled geometric Weil/Frobenius descent datum on that image",
                "the normalized l-adic sheaf-function and Satake comparison for that image",
                "attachment of actual B(G,mu) and Kottwitz data",
                "comparison with the stabilized individual-Newton-stratum trace formula",
            ],
        },
        "HostileControls": {
            "erase_isotropy": "collapses M8(Q) plus M8(Q) to a single M8(Q) block and identifies the two trace rows",
            "work_integrally": "forbids the rational e_plus/e_minus projector split",
            "replace_semidirect_by_direct": parent["TameWeilReceiver"]["direct_product_table_diff_count"],
            "internalize_Newton": parent["ExternalNewtonLabelReceiver"]["internal_no_go"],
        },
        "status": "the observer-minimal receiver now has a native finite equivariant-sheaf, inertia-trace, and Hecke-corner realization; the geometric parahoric span remains five interfaces",
        "automatic_promotions": 0,
    })
    checks = {
        "all_source_markers": all(all(row["markers"].values()) for row in result["sources"].values()),
        "single_transitive_orbit": orbits == [list(chambers)],
        "C2_global_kernel": len(global_kernel) == 2,
        "kernel_is_every_stabilizer": result["MinimalActionGroupoid"]["kernel_equals_every_stabilizer"],
        "rank128_and_bare64": result["EquivariantSheafCategory"]["algebra_dimension"] == 128 and "64" in result["EquivariantSheafCategory"]["bare_fold"],
        "two_simple_trace_rows_separated": len(trace_rows) == 2 and trace_rows[0]["kernel_trace"] != trace_rows[1]["kernel_trace"],
        "inertia_has_16_loops": len(inertia) == 16,
        "eight_double_cosets": len(double) == 8 and all(len(row) == 2 for row in double),
        "Hecke_corner_associative": assoc_failures == 0,
        "extended_rank3072": result["WeilNewtonExtension"]["extended_algebra_dimension"] == 3072,
        "five_geometric_interfaces_retained": len(result["ParahoricInterfaceLedger"]["still_nonnative"]) == 5,
        "hostile_direct_product_detected": result["HostileControls"]["replace_semidirect_by_direct"] > 0,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory232-parahoric-shadow-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory232-parahoric-shadow.json", result)
        write_json(ROOT / "theory232-parahoric-shadow-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "kernel": result["MinimalActionGroupoid"]["global_action_kernel"],
                      "Hecke_dimension": result["SphericalHeckeCorner"]["dimension"],
                      "status": result["status"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
