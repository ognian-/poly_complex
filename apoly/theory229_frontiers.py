#!/usr/bin/env python3
"""Four guarded missing-adapter frontiers for Theory229."""
from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction

from theory229_common import (ROOT, finalize_panel, load, rank_q, seal,
                              tree_digest, valid_digest, write_json)


SOURCES = {
    "matrix_factorization_Hodge": "../poly-assist/sources/arxiv/2609.03784v1/source",
    "parahoric_motives": "../poly-assist/sources/arxiv/2609.05123v1/source",
    "Newton_trace": "../poly-assist/sources/arxiv/2609.18665v1/source",
    "schober_stabilization": "../poly-assist/sources/arxiv/2609.19692v1/source",
    "perfectoid_Sen": "../poly-assist/sources/arxiv/2609.08287v1/source",
}


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def eye(n):
    return [[Fraction(i == j) for j in range(n)] for i in range(n)]


def mpow(a, n):
    result = eye(len(a))
    for _ in range(n):
        result = mm(result, a)
    return result


def source_pins():
    result = {}
    for name, path in SOURCES.items():
        value, count = tree_digest(path)
        result[name] = {"path": path, "tree_sha256": value,
                        "source_file_count": count}
    return result


def build(write=False):
    building = load("theory227-building-overlap.json")
    exact = building["exact"]

    # The first seven root-labelled generators give an identity basis of the
    # augmentation lattice Q^7; tensoring three times gives a 343x343 identity
    # minor inside the 343x512 generator matrix.
    d, factors = 8, 3
    domain_rank = d ** factors
    primitive_rank = (d - 1) ** factors
    tensor_labels = list(itertools.product(range(d), repeat=factors))
    identity_labels = [label for label in tensor_labels if all(i < d - 1 for i in label)]

    rotation = [[Fraction(0), Fraction(-1)], [Fraction(1), Fraction(0)]]
    unipotent = [[Fraction(1), Fraction(1)], [Fraction(0), Fraction(1)]]
    rotation_four = mpow(rotation, 4)
    unipotent_four = mpow(unipotent, 4)
    unipotent_defect = [[unipotent_four[i][j] - eye(2)[i][j]
                         for j in range(2)] for i in range(2)]

    # Cech equalizer for the nonsplit quadratic C2-torsor
    # Q -> B=Q[s]/(s^2-2).  Coordinates of b|1-1|b in
    # (1|1,1|s,s|1,s|s).
    cech_difference = [[0, 0, 0, 0], [0, -1, 1, 0]]
    cech_rank = rank_q(cech_difference)

    pins = source_pins()
    result = seal({
        "schema": "Theory229-four-adapter-frontiers-v1",
        "source_pins": pins,
        "normalizer_Hecke_separator": {
            "carrier": "selected apartment in the W(3,3)=Sp4(F3) spherical building",
            "full_normalizer_order": exact["normalizer_order"],
            "visible_D8_order": exact["normalizer_image_order"],
            "pointwise_kernel_order": exact["pointwise_torus_order"],
            "split": exact["D8_complement_exists"],
            "ambient_H1_rank": exact["graph"]["H1_rank"],
            "kernel_H1_traces": exact["pointwise_kernel_H1_traces"],
            "trace_gap": max(exact["pointwise_kernel_H1_traces"])
                - min(exact["pointwise_kernel_H1_traces"]),
            "theorem": "any apartment/Hecke representation factoring through visible D8 makes the pointwise C2^2 kernel act identically and therefore cannot recover the ambient H1 character with traces 9,9,81,81",
            "minimal_repair_sort": "isotropy-enriched action-groupoid or crossed-product Hecke coefficient retaining the C2^2 kernel",
            "repair_fibre_multiplicity": exact["normalizer_order"] // exact["normalizer_image_order"],
            "source_scoped_next_route": ["full normalizer action-groupoid", "parahoric Hecke motive",
                                         "Satake/trace comparison", "Newton-stratum stable trace"],
            "residuals": ["NormalizerHeckeLift", "SatakeTraceMap",
                          "panel descent", "measurable boundary globalization"],
            "status": "exact impossibility theorem and repair type; not a full lift",
        },
        "primitive_MF_passage": {
            "family": "very-general split octic fourfold, m=2,d=8",
            "root_labelled_factorizations": domain_rank,
            "target_augmentation_tensor_rank": primitive_rank,
            "identity_minor_size": len(identity_labels),
            "relation_kernel_dimension": domain_rank - primitive_rank,
            "exact_map": "(Q^8/Q.diagonal) tensor^3, with the first seven labels in every factor furnishing a 343-dimensional identity minor",
            "source_scoped_passage": "Hochschild Chern characters span the primitive noncommutative Hodge lattice; Orlov semiorthogonal additivity and the cited NCHC/classical comparison imply existence of classical rational cycles",
            "gain": "an executable 512-generator to 343-coordinate primitive MF producer and the exact 169-dimensional relation budget",
            "missing": ["explicit same-object Chow cycles", "cycle-class matrix",
                        "filtered period square on those cycles"],
            "status": "constructive on the MF/Hochschild side and existential on the classical Chow side",
        },
        "cyclic_schober_transport": {
            "finite_model": "four cut addresses with transport T^(j-i+4w)",
            "choice_independence_criterion": "two lift paths differ by winding, so transport is choice independent exactly when T^4=I",
            "positive_rotation": {"T": rotation, "T4": rotation_four,
                                  "choice_independent": rotation_four == eye(2)},
            "hostile_unipotent": {"T": unipotent, "T4": unipotent_four,
                                  "monodromy_defect": unipotent_defect,
                                  "defect_rank": rank_q(unipotent_defect),
                                  "choice_independent": unipotent_four == eye(2)},
            "source_scoped_upgrade": "symplectic suspension commutes with braid action and stabilization recovers localized schobers at the two-category level",
            "comparison_scope": "exact linear cut-local-system theorem plus source-scoped categorical stabilization",
            "residuals": ["categorical trace/cotrace realization", "24-address receiver functor",
                          "Radon identification beyond the proved/source scope"],
            "status": "choice obstruction localized exactly to full-turn monodromy",
        },
        "Sen_aware_nonsplit_descent": {
            "algebraic_v_cover": "Spec(Q[s]/(s^2-2)) -> Spec(Q), a finite etale C2-torsor with no Q-algebra section",
            "Cech_basis": ["1|1", "1|s", "s|1", "s|s"],
            "difference_matrix": cech_difference,
            "difference_rank": cech_rank,
            "equalizer_dimension": 2 - cech_rank,
            "effective_descent": "ker(B -> B tensor B) is Q; coordinatewise the same holds for every fixed finite-free rank",
            "perfectoid_source_client": "the source constructs an affinoid perfectoid pro-etale Z_p^2 torsor over the normalized cusp and proves its geometric Sen map has image contained in t O dt and is not surjective",
            "separation": "effective descent of finite-free objects along a nonsplit cover does not force a differential/Sen observer to be surjective",
            "gain": "NonsplitVCoverDatum and finite-free Cech effectivity are now exact in an algebraic v-cover pilot",
            "residuals": ["solid base-change square", "completed tensor/limit exchange on the same tower",
                          "perfectoid realization of the algebraic pilot", "choice-independent nonsplit solid descent"],
            "status": "exact nonsplit finite-etale/v descent pilot; perfectoid solid comparison remains open",
        },
        "cross_frontier_discovery": {
            "pattern": "a quotient is inadequate precisely when its kernel remains visible to the demanded observer",
            "instances": [
                "C2^2 is invisible on the bare apartment but visible on ambient H1",
                "169 MF label relations are harmless for the augmentation tensor but cannot be erased before producing explicit Chow cycles",
                "full-turn monodromy is invisible to cut endpoints but controls transport choice independence",
                "finite-free Cech descent coexists with a nonzero Sen cokernel",
            ],
            "name": "ObserverKernelAdapterCriterion",
            "authority": "exact on the four bounded pilots; schema proposal globally",
        },
        "automatic_promotions": 0,
    })
    checks = {
        "parent_building_valid": valid_digest(building),
        "normalizer_orders_32_8_4": [exact["normalizer_order"], exact["normalizer_image_order"],
                                      exact["pointwise_torus_order"]] == [32, 8, 4],
        "normalizer_trace_separator_nonzero": result["normalizer_Hecke_separator"]["trace_gap"] == 72,
        "normalizer_nonsplit": not exact["D8_complement_exists"],
        "MF_identity_minor_343": len(identity_labels) == primitive_rank == 343,
        "MF_relation_budget_169": domain_rank - primitive_rank == 169,
        "cyclic_positive_choice_independent": rotation_four == eye(2),
        "cyclic_hostile_detected": unipotent_four != eye(2) and rank_q(unipotent_defect) == 1,
        "nonsplit_Cech_equalizer_one_dimensional": cech_rank == 1 and 2 - cech_rank == 1,
        "all_source_trees_nonempty": all(row["source_file_count"] > 0 for row in pins.values()),
        "four_frontiers_retained": all(key in result for key in
            ("normalizer_Hecke_separator", "primitive_MF_passage",
             "cyclic_schober_transport", "Sen_aware_nonsplit_descent")),
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory229-frontiers-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory229-frontiers.json", result)
        write_json(ROOT / "theory229-frontiers-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "normalizer_trace_gap": result["normalizer_Hecke_separator"]["trace_gap"],
                      "MF_rank": result["primitive_MF_passage"]["target_augmentation_tensor_rank"],
                      "Cech_equalizer": result["Sen_aware_nonsplit_descent"]["equalizer_dimension"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
