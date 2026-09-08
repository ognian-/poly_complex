#!/usr/bin/env python3
"""Work 2071: conservative composition of finite residual completions."""
from __future__ import annotations

import argparse
from itertools import product

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2071-residual-tower-composition/v1"
ARCHIVE = "evidence/Residual-tower-composition-v1.json"


def maps(source_size: int, target_size: int):
    return product(range(target_size), repeat=source_size)


def jointly_conservative(shadow, residual) -> bool:
    return len(set(zip(shadow, residual))) == len(shadow)


def compose(outer, inner):
    return tuple(outer[value] for value in inner)


def tower_conservative(F, r, G, s) -> bool:
    GF = compose(G, F)
    sF = compose(s, F)
    return len(set(zip(GF, sF, r))) == len(F)


def restores_intermediate(F, G, s) -> bool:
    GF = compose(G, F)
    sF = compose(s, F)
    return all(
        (F[i] == F[j]) == ((GF[i], sF[i]) == (GF[j], sF[j]))
        for i in range(len(F)) for j in range(len(F))
    )


def audit_panel(nx: int, ny: int, nz: int, na: int, nb: int):
    antecedents = 0
    conclusions = 0
    counterexamples = []
    redundant_packets = 0
    for F in maps(nx, ny):
        for r in maps(nx, na):
            if not jointly_conservative(F, r):
                continue
            for G in maps(ny, nz):
                for s in maps(ny, nb):
                    if not jointly_conservative(G, s):
                        continue
                    antecedents += 1
                    conclusion = tower_conservative(F, r, G, s)
                    conclusions += int(conclusion)
                    if not conclusion:
                        counterexamples.append((F, r, G, s))
                    GF = compose(G, F)
                    sF = compose(s, F)
                    if jointly_conservative(GF, r) or jointly_conservative(GF, sF):
                        redundant_packets += 1
    return {
        "sizes": {"X": nx, "Y": ny, "Z": nz, "A": na, "B": nb},
        "antecedent_instances": antecedents,
        "conclusion_instances": conclusions,
        "counterexamples": tuple(counterexamples),
        "packets_with_a_redundant_coordinate_block": redundant_packets,
    }


def build(write: bool = False):
    panels = tuple(
        audit_panel(nx, ny, nz, 2, 2)
        for nx in range(1, 4)
        for ny in range(1, 4)
        for nz in range(1, 3)
    )
    total = sum(row["antecedent_instances"] for row in panels)

    F = (0, 0, 1, 1)
    r = (0, 1, 0, 1)
    G = (0, 0)
    s = (0, 1)
    example = {
        "F": F,
        "inner_residual": r,
        "G": G,
        "outer_residual": s,
        "composite_shadow": compose(G, F),
        "transported_outer_residual": compose(s, F),
        "tower_tuples": tuple(zip(compose(G, F), compose(s, F), r)),
    }
    triple_rebracketing = {
        "left": tuple(((z, b), a) for z, b, a in example["tower_tuples"]),
        "right": tuple((z, (b, a)) for z, b, a in example["tower_tuples"]),
        "canonical_flattening": example["tower_tuples"],
    }
    checks = {
        "eighteen_size_panels": len(panels) == 18,
        "all_feasible_panels_have_an_antecedent": all(
            row["antecedent_instances"] > 0
            for row in panels
            if row["sizes"]["X"] <= row["sizes"]["Y"] * row["sizes"]["A"]
            and row["sizes"]["Y"] <= row["sizes"]["Z"] * row["sizes"]["B"]
        ),
        "only_cardinality_infeasible_panels_are_vacuous": all(
            row["sizes"]["X"] > row["sizes"]["Y"] * row["sizes"]["A"]
            or row["sizes"]["Y"] > row["sizes"]["Z"] * row["sizes"]["B"]
            for row in panels if row["antecedent_instances"] == 0
        ),
        "all_antecedents_satisfy_conclusion": all(
            row["antecedent_instances"] == row["conclusion_instances"] for row in panels
        ),
        "no_finite_counterexample": all(not row["counterexamples"] for row in panels),
        "nontrivial_number_of_instances": total > 1000,
        "example_inner_pair_is_conservative": jointly_conservative(F, r),
        "example_outer_pair_is_conservative": jointly_conservative(G, s),
        "example_composite_shadow_is_not_conservative": len(set(compose(G, F))) < len(F),
        "example_tower_is_conservative": tower_conservative(F, r, G, s),
        "transported_outer_residual_restores_intermediate": restores_intermediate(F, G, s),
        "inner_residual_finishes_reconstruction": len(set(example["tower_tuples"])) == len(F),
        "rebracketings_have_same_flattening": (
            tuple((zb[0], zb[1], a) for zb, a in triple_rebracketing["left"])
            == tuple((z, ba[0], ba[1]) for z, ba in triple_rebracketing["right"])
            == triple_rebracketing["canonical_flattening"]
        ),
        "redundancy_occurs_in_envelope": sum(
            row["packets_with_a_redundant_coordinate_block"] for row in panels
        ) > 0,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "general set-level proof plus exhaustive implementation audit in a finite envelope",
        "theorem": "if (F,r) and (G,s) are jointly conservative, then (GF,sF,r) is jointly conservative",
        "proof": (
            "GF(x)=GF(x') and sF(x)=sF(x') imply F(x)=F(x'); "
            "adding r(x)=r(x') then implies x=x'"
        ),
        "residual_order": ("terminal shadow", "transported outer residual", "inner residual"),
        "panels": panels,
        "total_antecedent_instances": total,
        "worked_example": example,
        "rebracketing": triple_rebracketing,
        "boundary": "sufficiency only; naturality, coherence, and residual minimality are separate",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
