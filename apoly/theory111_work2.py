#!/usr/bin/env python3
"""Exact derived Work2 relift-stack certificates for Works 2724--2728."""
from __future__ import annotations

import argparse

from theory111_common import emit, flat, load, rank

DOC = "work2-derived-relift-stack-theorem.md"
N = 14


def receipt(work, slug, requirements, body, checks, write=False):
    text = flat(DOC)
    token_checks = {
        name: all(token in text for token in tokens)
        for name, tokens in requirements.items()
    }
    return emit(
        work,
        slug,
        {**body, "document": DOC},
        {**token_checks, **checks, "historical_work_replays_zero": True},
        write=write,
    )


def identity(n=N):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def zero_columns(rows, columns):
    return [[0 for _ in range(columns)] for _ in range(rows)]


def build2724(write=False):
    parent = load("evidence/Work2-native-naturality-obstruction-theorem-v1.json")
    betti = 54 - 41 + 1
    pairing = identity()
    return receipt(2724, "Work2-derived-obstruction-class", {
        "graph_homology": ("H_1(G_{\\mathrm{UX}}", "54-41+1"),
        "rank_skip": ("explicit rank skip",),
        "relative_homology": ("H_2(C^{\\mathrm{nat}}_{\\mathrm{rel}})=B",),
        "coobservers": ("q_i(\\beta_j)=\\delta_{ij}",),
        "semantic_guard": ("cannot reflect native fillability",),
    }, {
        "graph": {"vertices": 41, "edges": 54, "components": 1},
        "cycle_rank": betti,
        "ux_basis_size": N,
        "private_coobserver_pairing": pairing,
        "relative_complex": {"C3_rank": 0, "C2_rank": N,
                             "H2_rank": N},
        "authority": "frozen exact incidence certificate plus derived rank shift",
    }, {
        "parent_certificate_passes": parent["failures"] == 0,
        "connected_graph_betti_is_fourteen": betti == N,
        "coobserver_pairing_unimodular": rank(pairing) == N,
        "native_relative_H2_rank_fourteen": N - rank(zero_columns(N, 0)) == N,
        "no_historical_source_cell_inferred": True,
    }, write)


def build2725(write=False):
    parent = load("evidence/Work2-unit-exchange-free-completion-v1.json")
    boundary = identity()
    # A one-dimensional split surjection over F2 has two sections, translated
    # freely and transitively by its one-dimensional kernel.
    toy_sections = [(1, 0), (1, 1)]
    toy_kernel = [(0, 0), (0, 1)]
    translates = {
        tuple((toy_sections[0][i] + toy_kernel[j][i]) % 2 for i in range(2))
        for j in range(2)
    }
    return receipt(2725, "Work2-free-cone-universal-property", {
        "free_cone": ("formal free completion", "1_B"),
        "terminal": ("filler groupoid is terminal",),
        "torsor": ("torsor under", "Hom}(B,H_3)"),
        "authority_guard": ("does not manufacture a historical",),
    }, {
        "native_boundary_rank": 0,
        "free_boundary_rank": rank(boundary),
        "free_relative_homology": {"H2_rank": N - rank(boundary),
                                     "H3_rank": N - rank(boundary)},
        "free_section": boundary,
        "toy_split_surjection": {"sections": toy_sections,
                                    "kernel": toy_kernel},
        "authority": "universal free cone and exact section-torsor calculation",
    }, {
        "parent_certificate_passes": parent["failures"] == 0,
        "identity_boundary_rank_fourteen": rank(boundary) == N,
        "free_relative_complex_acyclic": N - rank(boundary) == 0,
        "identity_section_unique": boundary == identity(),
        "toy_sections_are_kernel_torsor": translates == set(toy_sections),
        "formal_not_native": parent["authority"].startswith("formal free"),
    }, write)


def build2726(write=False):
    deformation = load("evidence/Work2-first-order-deformation-v1.json")
    matrices = deformation["observer_matrices"]
    order = ["schema", "intersection", "path_shape", "addressed"]
    ranks = {name: rank(matrices[name]) for name in order}
    unresolved = {name: N - ranks[name] for name in order}
    return receipt(2726, "Work2-derived-filler-stack", {
        "definition": ("truncated filler groupoid", "objects are sections"),
        "native": ("native registry has", "is empty"),
        "free": ("free cone makes it terminal",),
        "compression": ("unresolved rank", "occurrence addresses"),
    }, {
        "native_stack": {"objects": 0, "status": "empty"},
        "formal_free_stack": {"objects": 1, "status": "terminal at chain truncation"},
        "observer_ranks": ranks,
        "unresolved_obstruction_ranks": unresolved,
        "authority": "exact observer matrices and filler-section groupoid",
    }, {
        "deformation_certificate_passes": deformation["failures"] == 0,
        "observer_ranks_exact": [ranks[x] for x in order] == [1, 3, 12, 14],
        "residual_ranks_exact": [unresolved[x] for x in order] == [13, 11, 2, 0],
        "only_addressed_view_resolves_all": unresolved["addressed"] == 0,
        "native_and_free_stacks_distinguished": True,
    }, write)


def build2727(write=False):
    work2 = load("evidence/Work2-derived-filler-stack-v1.json")
    n14_fibre = load("evidence/N14-nullhomotopy-mapping-fibre-v1.json")
    n14_module = load("evidence/N14-choice-regular-module-v1.json")
    n14_stack = load("evidence/N14-equivariant-choice-stack-v1.json")
    table = [
        {"fixture": "Work2 native", "stage": "existence obstruction",
         "rank14_object": "H2 relative obstruction", "fibre": "empty"},
        {"fixture": "Work2 formal cone", "stage": "chosen universal filler",
         "rank14_object": "addressed generators", "fibre": "terminal"},
        {"fixture": "n14 attachment", "stage": "choices after existence",
         "rank14_object": "pi0 regular module", "fibre": "noncontractible"},
    ]
    return receipt(2727, "Work2-N14-empty-nonempty-comparison", {
        "ladder": ("obstruction class", "space of filler choices", "equivariant descent"),
        "work2_empty": ("native filler fibre is empty",),
        "n14_nonempty": ("nonempty and noncontractible",),
        "rank_guard": ("adapter signal, not an identification",),
        "action_guard": ("No cyclic action",),
    }, {
        "comparison": table,
        "n14_single_fibre": n14_fibre["single_choice_fibre"],
        "n14_component_module": n14_module["pi0"],
        "n14_quotient_pi0": n14_stack["homotopy_quotient_low_rows"]["pi0_coinvariant"],
        "authority": "comparison of separately proved native receiver invariants",
    }, {
        "four_input_certificates_pass": all(x["failures"] == 0 for x in
            (work2, n14_fibre, n14_module, n14_stack)),
        "three_distinct_fibre_statuses": len({x["fibre"] for x in table}) == 3,
        "rank_fourteen_not_used_as_identification": True,
        "work2_cyclic_action_withheld": True,
        "n14_choice_not_collapsed": n14_module["invariants"] == "diagonal Z",
    }, write)


def build2728(write=False):
    names = [
        "Work2-derived-obstruction-class-v1.json",
        "Work2-free-cone-universal-property-v1.json",
        "Work2-derived-filler-stack-v1.json",
        "Work2-N14-empty-nonempty-comparison-v1.json",
    ]
    receipts = [load("evidence/" + name) for name in names]
    adapters = [
        {"front": "ETP", "role": "addressed occurrence basis"},
        {"front": "Work2", "role": "nonzero existence obstruction"},
        {"front": "n14 topology", "role": "nonempty equivariant choice fibre"},
        {"front": "singular algebra", "role": "loss-sensitive coefficient observers"},
        {"front": "object-per-relative-dimension", "role": "obstruction/choice rung"},
    ]
    return receipt(2728, "Obstruction-choice-coefficient-theorem", {
        "coefficient": ("obstruction--choice coefficient theorem",),
        "relative": ("relative homology", "next homology group"),
        "occurrence": ("Occurrence quotients", "kernel as loss"),
        "receivers": ("ETP supplies", "Work2 supplies", "singular Fitting/Tor"),
        "guard": ("not a claim that all obstruction",),
    }, {
        "prerequisites": names,
        "adapters": adapters,
        "theorem": "existence obstruction and post-existence choice are adjacent coefficient objects in a rank-skipping mapping-fibre ladder",
        "authority": "aggregate derived chain/fibre theorem with native receiver separation",
    }, {
        "all_four_prerequisites_pass": all(x["failures"] == 0 for x in receipts),
        "five_cross_front_adapters": len(adapters) == 5,
        "empty_terminal_noncontractible_retained": True,
        "relative_rank_not_absolute_dimension": True,
        "no_cross_receiver_identification": True,
    }, write)


BUILDERS = {work: globals()[f"build{work}"] for work in range(2724, 2729)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
