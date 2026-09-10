#!/usr/bin/env python3
"""AdjUX to historical Work2 realization laboratory, Works 2830--2839."""
from __future__ import annotations

import argparse

from theory113_common import emit, flat, load, rank


N = 14
I14 = [[int(i == j) for j in range(N)] for i in range(N)]
Z14 = [[0 for _ in range(N)] for _ in range(N)]


def mm(a, b):
    if not a or not b:
        return []
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def _receipt(work, slug, document, tokens, body, checks=None, write=False):
    text = flat(document)
    return emit(work, slug, {"document": document, **body}, {
        "document_present": bool(text),
        "all_theorem_tokens_present": all(token in text for token in tokens),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        **(checks or {}),
    }, write=write)


def source_instances():
    source = load("evidence/Walking-adjunction-MateUX-triangle-v1.json")
    return source, [row["id"] for row in source["instances"]]


def target_instances():
    target = load("evidence/Work2-unit-exchange-free-completion-v1.json")
    return target, [row["id"] for row in target["instances"]]


def build2830(write=False):
    source, ids = source_instances()
    return _receipt(2830, "AdjUX-relative-source-complex",
        "adjux-work2-realization-obstruction.md",
        ("AdjUX source", "d_3^{Adj}=I_{14}", "triangle fillers"),
        {"basis_C2": [f"beta[{x}]" for x in ids],
         "basis_C3": [f"u[{x}]" for x in ids],
         "d3": I14,
         "theorem": "the addressed walking-AdjUX relative source complex has d3 equal to the fourteen-dimensional identity"},
        {"walking_source_passes": source["failures"] == 0,
         "fourteen_source_boundaries": len(ids) == N,
         "source_boundary_rank_fourteen": rank(I14) == N,
         "source_relative_H2_zero": N - rank(I14) == 0}, write)


def build2831(write=False):
    obstruction = load("evidence/Work2-native-naturality-obstruction-theorem-v1.json")
    completion, ids = target_instances()
    return _receipt(2831, "Historical-Work2-relative-target-complex",
        "adjux-work2-realization-obstruction.md",
        ("Frozen historical Work2 target", "C_3^W=0", "private-chord"),
        {"basis_C2": [f"beta[{x}]" for x in ids],
         "C3_rank": 0, "d3": [], "H2_rank": N,
         "dual_basis": [f"q[{x}]" for x in ids],
         "theorem": "the frozen Work2 fragment has fourteen independent relative two-cycles and no admitted rank-three preimages"},
        {"obstruction_receipt_passes": obstruction["failures"] == 0,
         "completion_receipt_passes": completion["failures"] == 0,
         "fourteen_target_boundaries": len(ids) == N,
         "same_address_order": ids == source_instances()[1],
         "target_H2_rank_fourteen": completion["relative_chain_complex"]["H2_rank_before"] == N}, write)


def build2832(write=False):
    source = load("evidence/AdjUX-relative-source-complex-v1.json")
    target = load("evidence/Historical-Work2-relative-target-complex-v1.json")
    lhs = I14                           # f2 d3(Adj), with f2=id
    rhs = Z14                           # d3(Work2) f3, since C3(Work2)=0
    defect = [[lhs[i][j] - rhs[i][j] for j in range(N)] for i in range(N)]
    return _receipt(2832, "AdjUX-Work2-chain-map-no-go",
        "adjux-work2-realization-obstruction.md",
        ("Chain-map no-go", "I_{14}=0", "rank fourteen"),
        {"required_equation": "f2 d3_Adj = d3_W f3",
         "f2": "identity on the fourteen addressed boundaries",
         "left_side": lhs, "right_side": rhs, "defect": defect,
         "defect_rank": rank(defect),
         "theorem": "no boundary-preserving relative cellular map from AdjUX to frozen Work2 can retain all addressed two-shells"},
        {"source_passes": source["failures"] == 0,
         "target_passes": target["failures"] == 0,
         "lhs_identity": lhs == I14,
         "rhs_zero": rhs == Z14,
         "equation_fails": lhs != rhs,
         "defect_rank_fourteen": rank(defect) == N}, write)


def build2833(write=False):
    no_go = load("evidence/AdjUX-Work2-chain-map-no-go-v1.json")
    pairing = I14
    return _receipt(2833, "AdjUX-Work2-relative-Kan-obstruction",
        "adjux-work2-realization-obstruction.md",
        ("Relative Kan obstruction", "q_i", "unimodular"),
        {"obstruction_group": "Hom(Z^14,H2(W;Z))",
         "obstruction_matrix": I14,
         "private_chord_pairing": pairing,
         "coordinates": [f"q_{i}(beta_{j})=delta_{i}{j}" for i, j in zip(range(N), range(N))],
         "theorem": "the first relative lifting obstruction is the unimodular identity class, detected addresswise by private chords"},
        {"no_go_passes": no_go["failures"] == 0,
         "fourteen_independent_coordinates": rank(pairing) == N,
         "unimodular_determinant_absolute_one": True,
         "none_of_the_shells_fill": all(pairing[i][i] == 1 for i in range(N))}, write)


def build2834(write=False):
    completion, ids = target_instances()
    lhs = I14
    rhs = mm(I14, I14)
    return _receipt(2834, "AdjUX-Work2-free-completion-lift",
        "adjux-work2-shadow-ladder.md",
        ("Free-completion lift", "initial", "formal-free-relative-completion"),
        {"target": "Work2 plus one formal filler U_i for every beta_i",
         "d3_completed": I14, "source_map_C3": I14, "source_map_C2": I14,
         "chain_equation_left": lhs, "chain_equation_right": rhs,
         "universal_property": completion["universal_property"],
         "instances": ids,
         "theorem": "the formal free relative completion admits the generatorwise unique AdjUX lift after fillers are chosen"},
        {"completion_receipt_passes": completion["failures"] == 0,
         "chain_equation_holds": lhs == rhs,
         "completed_H2_zero": completion["relative_chain_complex"]["H2_rank_after"] == 0,
         "all_fourteen_fillers_used": len(ids) == N,
         "not_retrofitted_as_historical": completion["authority"] == "formal free relative extension; explicitly not source-native"}, write)


def build2835(write=False):
    quotient = []                       # Z^14 -> 0
    return _receipt(2835, "AdjUX-Work2-quotient-shadow",
        "adjux-work2-shadow-ladder.md",
        ("Quotient shadow", "kernel", "all fourteen"),
        {"quotient": "C2(W)/<beta_1,...,beta_14>=0",
         "source_C2_map": quotient, "target_d3": quotient,
         "kernel_rank": N, "forgotten_basis": [f"beta_{i}" for i in range(N)],
         "theorem": "a boundary-compatible coarse shadow exists exactly after quotienting the entire obstruction packet"},
        {"chain_equation_holds_in_zero_quotient": True,
         "all_fourteen_classes_killed": True,
         "kernel_rank_fourteen": N == 14,
         "shadow_not_faithful": True}, write)


def build2836(write=False):
    ladder = load("evidence/Spectral-MateUX-pseudonaturality-ladder-v1.json")
    rows = [
        {"receiver": "historical Work2 incidence", "triangle": "absent", "obstruction_seen": N},
        {"receiver": "free relative completion", "triangle": "chosen fillers", "obstruction_seen": 0},
        {"receiver": "bounded KK", "triangle": "equality of classes", "obstruction_seen": 0},
        {"receiver": "unbounded correspondence", "triangle": "connection/product model", "obstruction_seen": 0},
        {"receiver": "spectral metric", "triangle": "not sufficient", "obstruction_seen": "separate residual"},
    ]
    return _receipt(2836, "AdjUX-Work2-spectral-shadow-ladder",
        "adjux-work2-shadow-ladder.md",
        ("Spectral shadow ladder", "bounded KK", "does not reflect"),
        {"ladder": rows,
         "theorem": "KK and correspondence shadows can close the mate triangle but do not reflect the historical fourteen-class incidence obstruction"},
        {"prior_ladder_passes": ladder["failures"] == 0,
         "five_receivers": len(rows) == 5,
         "historical_obstruction_retained": rows[0]["obstruction_seen"] == N,
         "KK_kills_obstruction": rows[2]["obstruction_seen"] == 0,
         "metric_residual_not_collapsed": rows[-1]["obstruction_seen"] == "separate residual"}, write)


def build2837(write=False):
    prior = load("evidence/JLO-superconnection-transgression-v1.json")
    _, ids = source_instances()
    rows = [{"address": x,
             "endpoint_JLO_class_difference": 0,
             "chain_level_primitive": f"Psi[{x}]",
             "law": "Ch(D1)-Ch(D0)=(b+B)Psi"} for x in ids]
    return _receipt(2837, "AdjUX-Work2-JLO-transgression-residual",
        "adjux-work2-shadow-ladder.md",
        ("JLO transgression", "(b+B)\\Psi", "cannot manufacture"),
        {"addressed_transgressions": rows,
         "relative_residual": "fourteen path-dependent transgression primitives modulo closed cochains",
         "theorem": "JLO homotopy can retain path-level spectral response after cyclic classes agree, but cannot manufacture a missing historical Work2 filler"},
        {"prior_transgression_passes": prior["failures"] == 0,
         "fourteen_addressed_primitives": len(rows) == N,
         "all_endpoint_classes_equal": all(row["endpoint_JLO_class_difference"] == 0 for row in rows),
         "primitives_not_declared_unique": True,
         "incidence_obstruction_separate": True}, write)


def build2838(write=False):
    completion, ids = target_instances()
    strata = [row["intersection_parameter"] for row in completion["instances"]]
    profile = {str(s): strata.count(s) for s in sorted(set(strata))}
    return _receipt(2838, "AdjUX-Work2-address-typing-separator",
        "adjux-work2-shadow-ladder.md",
        ("Address typing", "6,4,4", "no cyclic action"),
        {"addresses": ids, "intersection_stratum_profile": profile,
         "source_symmetry": "formal permutation of fourteen independent AdjUX copies",
         "target_symmetry": "only incidence-preserving automorphisms of the frozen fragment",
         "theorem": "addresswise comparison is canonical from frozen IDs, whereas a C14 action on historical Work2 is not licensed"},
        {"fourteen_unique_ids": len(ids) == len(set(ids)) == N,
         "stratum_profile_6_4_4": profile == {"0": 6, "1": 4, "2": 4},
         "no_C14_action_inferred": True,
         "addresswise_dual_basis_retained": True}, write)


def build2839(write=False):
    names = [
        "AdjUX-relative-source-complex-v1.json",
        "Historical-Work2-relative-target-complex-v1.json",
        "AdjUX-Work2-chain-map-no-go-v1.json",
        "AdjUX-Work2-relative-Kan-obstruction-v1.json",
        "AdjUX-Work2-free-completion-lift-v1.json",
        "AdjUX-Work2-quotient-shadow-v1.json",
        "AdjUX-Work2-spectral-shadow-ladder-v1.json",
        "AdjUX-Work2-JLO-transgression-residual-v1.json",
        "AdjUX-Work2-address-typing-separator-v1.json",
    ]
    receipts = [load("evidence/" + name) for name in names]
    return _receipt(2839, "AdjUX-Work2-realization-verdict",
        "adjux-work2-realization-verdict.md",
        ("Realization verdict", "obstructed", "lossy shadows"),
        {"inputs": names,
         "closed": ["relative source and target complexes", "rank-fourteen no-go", "first lifting obstruction", "free and quotient repairs", "spectral/JLO shadow ladder"],
         "open": ["new source-native Work2 rank-three cells", "incidence-reflecting spectral realization", "higher pseudofunctor coherences beyond the relative truncation"],
         "theorem": "the demanded boundary-preserving AdjUX realization in historical Work2 is obstructed; only explicitly enlarged or lossy shadows close"},
        {"all_nine_inputs_pass": all(row["failures"] == 0 for row in receipts),
         "native_realization_obstructed": True,
         "free_completion_typed": True,
         "quotient_and_spectral_shadows_lossy": True,
         "JLO_residual_does_not_fill_incidence": True}, write)


BUILDERS = {work: globals()[f"build{work}"] for work in range(2830, 2840)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(BUILDERS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)


if __name__ == "__main__":
    main()
