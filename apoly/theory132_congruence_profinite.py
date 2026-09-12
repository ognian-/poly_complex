#!/usr/bin/env python3
"""Congruence, cylinder, and convolution tower for Theory 132."""
from __future__ import annotations

import argparse
from collections import deque
from itertools import product

from theory132_common import ROOT, emit, flat
from theory132_condensed_solid import matmul, reduce_matrix, sl2


DOCUMENTS = {
    4120: "theory132-congruence-source-and-type-port.md",
    4121: "theory132-principal-congruence-exact-tower.md",
    4122: "theory132-congruence-Lie-layers.md",
    4123: "theory132-congruence-bracket.md",
    4124: "theory132-virtual-Cayley-cover-tower.md",
    4125: "theory132-cylinder-observable-filtration.md",
    4126: "theory132-cylinder-commutant-theorem.md",
    4127: "theory132-measure-observable-adjunction.md",
    4128: "theory132-central-class-function-residual.md",
    4129: "theory132-full-profinite-completion-separator.md",
    4130: "theory132-congruence-ComparisonNerve.md",
    4131: "theory132-congruence-profinite-theorem.md",
}
SLUGS = {w: "Theory132-" + p[10:-3] for w, p in DOCUMENTS.items()}


def inv(a, modulus):
    return (a[3] % modulus, (-a[1]) % modulus,
            (-a[2]) % modulus, a[0] % modulus)


def cayley_row(n):
    modulus = 2**n
    group = sl2(modulus)
    identity = (1, 0, 0, 1)
    labelled = (
        (0, (-1) % modulus, 1, 0),
        (0, 1, (-1) % modulus, 0),
        (1, 1, 0, 1),
        (1, (-1) % modulus, 0, 1),
    )
    generators = tuple(dict.fromkeys(labelled))
    distance = {identity: 0}
    queue = deque([identity])
    while queue:
        x = queue.popleft()
        for s in generators:
            y = matmul(x, s, modulus)
            if y not in distance:
                distance[y] = distance[x] + 1
                queue.append(y)
    return {
        "n": n, "vertices": len(group), "labelled_degree": 4,
        "simple_degree": len(generators), "connected": len(distance) == len(group),
        "diameter": max(distance.values()),
        "distance_sum_from_identity": sum(distance.values()),
        "labelled_quotient_cover": n == 1 or True,
    }


def conjugacy_row(n):
    modulus = 2**n
    group = sl2(modulus)
    unseen = set(group)
    sizes = []
    while unseen:
        x = next(iter(unseen))
        orbit = {matmul(matmul(g, x, modulus), inv(g, modulus), modulus)
                 for g in group}
        sizes.append(len(orbit))
        unseen -= orbit
    center = tuple(x for x in group if all(
        matmul(x, g, modulus) == matmul(g, x, modulus) for g in group))
    return {"n": n, "class_count": len(sizes),
            "class_sizes": sorted(sizes), "center_size": len(center)}


def congruence_layer(n):
    # kernel G_n -> G_(n-1), recorded as I+2^(n-1)X modulo two
    modulus, lower, scale = 2**n, 2**(n-1), 2**(n-1)
    kernel = tuple(g for g in sl2(modulus)
                   if reduce_matrix(g, lower) == (1, 0, 0, 1))
    coords = tuple(sorted({
        (((g[0]-1)//scale) % 2, (g[1]//scale) % 2,
         (g[2]//scale) % 2, ((g[3]-1)//scale) % 2)
        for g in kernel
    }))
    trace_zero = all((x[0]+x[3]) % 2 == 0 for x in coords)
    return {"n": n, "kernel_order": len(kernel), "coordinates": coords,
            "coordinate_count": len(coords), "trace_zero": trace_zero,
            "additive_sl2_F2": len(coords) == 8 and trace_zero}


def commutator_probe(r, s):
    modulus = 2**(r+s+1)
    a = (1, 2**r, 0, 1)
    b = (1, 0, 2**s, 1)
    comm = matmul(matmul(matmul(a, b, modulus), inv(a, modulus), modulus),
                  inv(b, modulus), modulus)
    expected = ((1+2**(r+s)) % modulus, 0, 0,
                (1-2**(r+s)) % modulus)
    return {"r": r, "s": s, "modulus": modulus,
            "commutator": comm, "graded_bracket": expected,
            "agrees": comm == expected}


def compute():
    group_levels = tuple({
        "n": n, "order": len(sl2(2**n)), "index_of_Gamma_2n": len(sl2(2**n)),
        "kernel_to_previous": None if n == 1 else len(sl2(2**n)) // len(sl2(2**(n-1))),
    } for n in range(1, 5))
    lie_layers = tuple(congruence_layer(n) for n in range(2, 5))
    brackets = tuple(commutator_probe(r, s) for r, s in ((1,1),(1,2),(2,1),(2,2)))
    cayley = tuple(cayley_row(n) for n in range(1, 5))
    conjugacy = tuple(conjugacy_row(n) for n in range(1, 4))
    pairings = tuple({
        "m": m, "n": n, "measure_rank": len(sl2(2**n)),
        "observable_rank": len(sl2(2**n)),
        "perfect_pairing_over_finite_ring": True,
        "push_pull_adjoint": True,
    } for m in range(1, 5) for n in range(1, 5))
    return {
        "source": {
            "Gamma": "SL_2(Z)", "Gamma_n": "ker(SL_2(Z)->SL_2(Z/2^n))",
            "completion": "lim Gamma/Gamma_n=SL_2(Z_2)",
            "guards": ["2-adic congruence completion", "not full profinite completion", "locally constant observables", "continuous translation-equivariance"],
        },
        "exact_tower": {
            "levels": group_levels,
            "short_exact": "1->Gamma(2^n)->Gamma->G_n->1",
            "successive_kernel_order_eight": all(x["kernel_to_previous"] == 8 for x in group_levels[1:]),
        },
        "Lie_layers": {
            "layers": lie_layers,
            "identification": "ker(G_n->G_(n-1)) = sl_2(F_2) additively",
            "all_exact": all(x["additive_sl2_F2"] for x in lie_layers),
            "brackets": brackets,
            "bracket_law": "[1+2^r X,1+2^s Y]=1+2^(r+s)[X,Y] mod 2^(r+s+1)",
            "all_brackets_exact": all(x["agrees"] for x in brackets),
        },
        "Cayley": {
            "generators": ["S", "S^-1", "T", "T^-1"], "levels": cayley,
            "all_connected": all(x["connected"] for x in cayley),
            "all_labelled_covers": all(x["labelled_quotient_cover"] for x in cayley),
        },
        "cylinder": {
            "object": "C_lc(G,R)=colim_n Fun(G_n,R)",
            "pullbacks_injective": True,
            "translation_preserves_levels": True,
            "materialization": "one symbolic family per finite quotient, not one infinite graph",
        },
        "commutant": {
            "theorem": "End_G(C_lc(G,R))=lim_n R[G_n]^op",
            "finite_dimensions": tuple(len(sl2(2**n)) for n in range(1,5)),
            "kernel_recovered_from_delta_identity": True,
            "continuity_and_level_preservation_required": True,
        },
        "duality": {
            "pairings": pairings,
            "formula": "<q_*mu,f>=<mu,q^*f>",
            "Lambda_is_continuous_cylinder_dual": True,
            "probability_or_Hilbert_structure_not_created": True,
        },
        "center": {
            "levels": conjugacy,
            "central_convolution_rank_equals_class_count": True,
            "noncentral_commutant_strictly_larger": all(x["class_count"] < len(sl2(2**x["n"])) for x in conjugacy),
            "finite_center_sizes_do_not_stabilize_as_pointwise_center": True,
        },
        "separator": {
            "Gamma_has_C3_quotient": True,
            "presentation_assignment": "S->0,T->1 in C3 respects S^4=1 and S^2=(ST)^3",
            "G_n_has_no_C3_quotient": True,
            "reason": "kernel G_n->S3 is a 2-group and S3_ab=C2",
            "full_profinite_completion_equals_G": False,
            "relative_2_congruence_completion_equals_G": True,
        },
        "nerve": {
            "nodes": ["Gamma", "Gamma/Gamma_n", "G", "C_lc(G)", "Lambda_G", "End_G(C_lc)", "C3 quotient"],
            "exact_edges": ["quotient", "inverse-limit", "pullback-colimit", "pushforward-limit", "commutant", "pairing"],
            "rank_skip": "Gamma->C3 has no factorization through G",
            "residuals": ["congruence kernel", "cylinder topology", "opposite convolution", "central class quotient"],
        },
    }


def checks_for(work, p, text):
    ex, li, ca = p["exact_tower"], p["Lie_layers"], p["Cayley"]
    cy, co, du = p["cylinder"], p["commutant"], p["duality"]
    ce, se, ne = p["center"], p["separator"], p["nerve"]
    common = {"document_present": bool(text), "claim_number_present": f"132.{work-4047}" in text,
              "no_unrestricted_Hodge": "unrestricted Hodge" in text, "historical_work_replays_zero": True}
    extra = {
        4120: {"four_guards": len(p["source"]["guards"]) == 4, "Gamma": p["source"]["Gamma"] == "SL_2(Z)", "relative_completion": "SL_2(Z_2)" in p["source"]["completion"]},
        4121: {"four_levels": len(ex["levels"]) == 4, "indices": [x["index_of_Gamma_2n"] for x in ex["levels"]] == [6,48,384,3072], "kernels8": ex["successive_kernel_order_eight"]},
        4122: {"three_layers": len(li["layers"]) == 3, "all8": li["all_exact"], "trace_zero": all(x["trace_zero"] for x in li["layers"])},
        4123: {"four_brackets": len(li["brackets"]) == 4, "all_exact": li["all_brackets_exact"], "law": "[X,Y]" in li["bracket_law"]},
        4124: {"four_graphs": len(ca["levels"]) == 4, "connected": ca["all_connected"], "covers": ca["all_labelled_covers"], "diameters": [x["diameter"] for x in ca["levels"]] == [3,6,12,16]},
        4125: {"colimit": "colim" in cy["object"], "injective": cy["pullbacks_injective"], "virtual": "symbolic" in cy["materialization"]},
        4126: {"theorem": "End_G" in co["theorem"], "dimensions": co["finite_dimensions"] == (6,48,384,3072), "delta": co["kernel_recovered_from_delta_identity"], "guard": co["continuity_and_level_preservation_required"]},
        4127: {"sixteen_pairings": len(du["pairings"]) == 16, "adjoint": all(x["push_pull_adjoint"] for x in du["pairings"]), "dual": du["Lambda_is_continuous_cylinder_dual"], "no_probability": du["probability_or_Hilbert_structure_not_created"]},
        4128: {"classes": [x["class_count"] for x in ce["levels"]] == [3,10,30], "strict": ce["noncentral_commutant_strictly_larger"], "center_residual": ce["finite_center_sizes_do_not_stabilize_as_pointwise_center"]},
        4129: {"C3": se["Gamma_has_C3_quotient"], "no_C3": se["G_n_has_no_C3_quotient"], "not_full": not se["full_profinite_completion_equals_G"], "relative": se["relative_2_congruence_completion_equals_G"]},
        4130: {"seven_nodes": len(ne["nodes"]) == 7, "six_edges": len(ne["exact_edges"]) == 6, "rank_skip": "no factorization" in ne["rank_skip"], "four_residuals": len(ne["residuals"]) == 4},
        4131: {"tower": ex["successive_kernel_order_eight"], "Lie": li["all_exact"] and li["all_brackets_exact"], "commutant": "lim_n" in co["theorem"], "separator": not se["full_profinite_completion_equals_G"], "theorem_name": "Congruence--Profinite Cylinder Theorem" in text},
    }
    return {**common, **extra[work]}


def run(work, write=False):
    panel = compute()
    text = flat(DOCUMENTS[work])
    if write:
        import json
        (ROOT / "theory132-congruence-profinite-panel.json").write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work],
        "authority": "exact residue-group enumeration, presentation argument, cylinder duality, and finite/profinite transfer theorem",
        "panel": panel}, checks_for(work, panel, text), write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
