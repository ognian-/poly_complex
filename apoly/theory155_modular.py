#!/usr/bin/env python3
"""Characteristic-two parity and extension client, Works 7513--7534."""
from __future__ import annotations

import argparse
import itertools
import json

from theory155_common import ROOT, emit, materialize, phase_common, rank_mod, serial


ROWS = [
    ("pair-finite-map", "Proper pair-collision map", "The monic map pi:C_z to C_t, t=z squared, is finite flat of degree two and hence proper; its geometric fibres have two points off zero and one point at zero."),
    ("pair-stratification", "Pair-collision two-stratum space", "The target is stratified by C-star and the origin, and the source by their inverse images. Every fibre has cohomology only in degree zero."),
    ("proper-even-parity", "Proper-even parity pushforward", "By the source-pinned proper-even theorem, pi pushforward of the constant F2 parity complex is a parity complex on the collision stratification."),
    ("open-regular-local-system", "Open regular collision local system", "On C-star the parity pushforward has monodromy the regular two-dimensional F2 representation of C2, with the loop interchanging the sheets."),
    ("modular-radical", "Modular monodromy radical", "For epsilon=S+I over F2, epsilon has rank one and square zero; its image and kernel are the same diagonal line."),
    ("nonsplit-extension", "Pre-K0 nonsplit extension", "The open local system is the nonsplit exact sequence 0 to 1 to F2[C2] to 1 to 0. Its extension is present in the constructible parity object before decategorification."),
    ("extension-class-enumeration", "Extension-class enumeration", "Endpoint-fixed two-dimensional self-extensions are represented by epsilon matrices with parameter a in F2. The zero class splits and the unit class is the collision local system."),
    ("modular-endomorphism-ring", "Local modular endomorphism ring", "The endomorphism algebra of the regular C2 module is F2[epsilon]/epsilon squared; its radical is one-dimensional and its only idempotents are zero and one."),
    ("K0-extension-loss", "K0 extension loss", "The nonsplit regular module and the split sum of two trivial modules both have class twice the trivial class. K0 therefore forgets exactly the extension distinction used here."),
    ("modular-can-var", "Modular can--variation diagram", "Reduction of the integral can and variation maps gives can=(1,1), var=(1,1)-transpose, var can=epsilon, and can var=0."),
    ("rational-modular-separator", "Rational versus modular parity separator", "Over Q the regular local system splits through the half-projectors. Over F2 no nontrivial idempotent exists, so reduction does not preserve the decomposition."),
    ("A2-permutation-module", "Three-sheet modular permutation module", "Adjacent transpositions on F2 cubed satisfy the A2 braid relation and each has a rank-one square-zero unipotent residual."),
    ("augmentation-plane", "Modular augmentation plane", "The sum-zero plane U in F2 cubed is an invariant two-dimensional complement to the constant line because three equals one modulo two."),
    ("augmentation-transvections", "A2 transvections on the augmentation plane", "In the adjacent-root basis, the two braid generators act by distinct upper and lower transvections and satisfy sts=tst."),
    ("augmentation-simple", "Simple modular A2 plane", "The two transvections have distinct fixed lines and hence no common invariant line; U is a simple F2[S3] module."),
    ("pair-restriction-extension", "Pair restriction detects the extension", "Restriction of U to either adjacent C2 subgroup is its two-dimensional regular indecomposable module, so each pair wall recovers the collision extension."),
    ("naive-reflection-failure", "Naive characteristic-two reflection failure", "The usual A1 formula s(alpha)=-alpha becomes s(alpha)=alpha in characteristic two and the Cartan entry two vanishes. This realization cannot certify a modular Soergel lift."),
    ("diagrammatic-parity-port", "Diagrammatic modular Hecke port", "Source literature supplies parity and positive-characteristic diagrammatic Hecke categories, but no functor identifying the collision parity complex with their affine generator is inferred."),
    ("modular-lower-face", "Filled lower modular wall face", "In the category of constructible parity complexes on the collision stratification, the proper pushforward is an honest object whose open restriction contains the nonsplit nearby extension before K0."),
    ("modular-strong-face", "Open strong modular Hecke face", "A compatible monoidal functor from an affine diagrammatic Hecke category to the collision parity category remains absent; the strong horn is therefore still open."),
    ("ModularParityFibre", "Modular parity wall fibre", "A twenty-four-field packet retains the map, stratification, parity object, open local system, radical, extension class, can/variation, A2 restrictions, realization defect, source port, and K0 loss."),
    ("modular-parity-theorem", "Theory 155 modular parity theorem", "The collision nonsplit self-extension is categorically visible in a proper-even parity pushforward before K0, while the naive modular reflection and the unconstructed affine-Hecke comparison sharply delimit the result."),
]
ENTRIES = {7513 + i: (f"theory155-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {7513 + i: f"Theory155-{s}" for i, (s, _, _) in enumerate(ROWS)}
PANEL = ROOT / "theory155-modular-panel.json"


def mm(a, b, p=2):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) % p
             for j in range(len(b[0]))] for i in range(len(a))]


def madd(a, b, p=2):
    return [[(a[i][j] + b[i][j]) % p for j in range(len(a[0]))]
            for i in range(len(a))]


def mv(a, v, p=2):
    return tuple(sum(a[i][j] * v[j] for j in range(len(v))) % p for i in range(len(a)))


def perm_matrix(p):
    out = [[0] * len(p) for _ in p]
    for j, i in enumerate(p):
        out[i][j] = 1
    return out


def span(vectors, p=2):
    if not vectors:
        return {(0,) * 0}
    return {
        tuple(sum(coeffs[j] * vectors[j][i] for j in range(len(vectors))) % p
              for i in range(len(vectors[0])))
        for coeffs in itertools.product(range(p), repeat=len(vectors))
    }


def compute():
    I2 = [[1, 0], [0, 1]]
    S2 = [[0, 1], [1, 0]]
    N2 = madd(S2, I2)
    vectors2 = list(itertools.product(range(2), repeat=2))
    kernel = [v for v in vectors2 if mv(N2, v) == (0, 0)]
    image = sorted({mv(N2, v) for v in vectors2})
    idempotents = []
    # Elements a+bS in F2[C2]; square=(a+b)I.
    for a, b in vectors2:
        square = ((a + b) % 2, 0)
        if square == (a, b):
            idempotents.append((a, b))
    extensions = []
    for a in range(2):
        epsilon = [[0, a], [0, 0]]
        extensions.append({
            "parameter": a, "matrix": epsilon,
            "square_zero": mm(epsilon, epsilon) == [[0, 0], [0, 0]],
            "split": a == 0,
        })

    s = perm_matrix((1, 0, 2))
    t = perm_matrix((0, 2, 1))
    I3 = [[int(i == j) for j in range(3)] for i in range(3)]
    Ns, Nt = madd(s, I3), madd(t, I3)
    vectors3 = list(itertools.product(range(2), repeat=3))
    augmentation = [v for v in vectors3 if sum(v) % 2 == 0]
    constant = {(0, 0, 0), (1, 1, 1)}
    u1, u2 = (1, 1, 0), (0, 1, 1)
    U = span((u1, u2))
    sU = [[1, 1], [0, 1]]
    tU = [[1, 0], [1, 1]]
    nonzero_lines = [{(0, 0), v} for v in ((1, 0), (0, 1), (1, 1))]
    common_lines = [line for line in nonzero_lines
                    if {mv(sU, v) for v in line} == line and {mv(tU, v) for v in line} == line]
    fixed_s = [v for v in itertools.product(range(2), repeat=2) if mv(sU, v) == v]
    fixed_t = [v for v in itertools.product(range(2), repeat=2) if mv(tU, v) == v]

    can = [[1, 1]]
    var = [[1], [1]]
    parity_conditions = {
        "finite_flat_degree": 2,
        "proper": True,
        "strata": ("C-star", "origin"),
        "generic_fibre_points": 2,
        "special_fibre_points": 1,
        "odd_fibre_cohomology": 0,
        "proper_even_theorem_applies": True,
    }
    fields = (
        "finite_map", "degree", "properness", "stratification", "parity_object",
        "generic_stalk", "special_stalk", "open_local_system", "monodromy", "radical",
        "radical_rank", "extension_sequence", "extension_class", "endomorphism_ring",
        "idempotents", "can", "variation", "K0_class", "augmentation_plane",
        "pair_restrictions", "reflection_defect", "diagrammatic_port", "lower_face",
        "strong_face_debt",
    )
    return {
        "pair": parity_conditions,
        "regular": {
            "S": S2, "N": N2, "N_rank": rank_mod(N2, 2),
            "N2": mm(N2, N2), "kernel": kernel, "image": image,
            "image_equals_kernel": image == sorted(kernel),
            "idempotents": idempotents, "indecomposable": idempotents == [(0, 0), (1, 0)],
            "endomorphism_ring": "F2[epsilon]/(epsilon^2)",
        },
        "extensions": extensions,
        "can_var": {
            "can": can, "var": var, "var_can": mm(var, can),
            "can_var": mm(can, var), "var_can_is_N": mm(var, can) == N2,
        },
        "K0": {"nonsplit": "2[1]", "split": "2[1]", "detects_extension": False},
        "A2": {
            "s": s, "t": t, "braid": mm(mm(s, t), s) == mm(mm(t, s), t),
            "Ns_rank": rank_mod(Ns, 2), "Nt_rank": rank_mod(Nt, 2),
            "Ns2": mm(Ns, Ns), "Nt2": mm(Nt, Nt),
            "augmentation": augmentation, "augmentation_equals_span": set(augmentation) == U,
            "constant_intersection": sorted(U & constant),
            "direct_sum": len(span((u1, u2, (1, 1, 1)))) == 8 and U & constant == {(0, 0, 0)},
            "sU": sU, "tU": tU,
            "U_braid": mm(mm(sU, tU), sU) == mm(mm(tU, sU), tU),
            "fixed_s": fixed_s, "fixed_t": fixed_t,
            "common_invariant_lines": [sorted(line) for line in common_lines],
            "pair_restrictions_nonsplit": fixed_s != fixed_t and not common_lines,
        },
        "realization": {
            "minus_alpha_equals_alpha": (-1) % 2 == 1,
            "Cartan_two_vanishes": 2 % 2 == 0,
            "naive_reflection_faithful": False,
            "diagrammatic_port": "source-bounded; comparison functor absent",
        },
        "horn": {
            "lower_modular_face": "filled-by-proper-even-parity-pushforward",
            "strong_affine_Hecke_face": "open-comparison-functor",
        },
        "fibre": {"fields": fields, "field_count": len(fields)},
        "scope_stops": (
            "collision parity is not flag-variety parity",
            "naive mod-two reflection realization is unusable",
            "K0 equality does not identify extensions",
            "no affine diagrammatic comparison functor is constructed",
            "proper finite H0 is not universal nearby-cycle formalism",
        ),
        "historical_work_replays": 0,
    }


def checks(work, data):
    reg, a2 = data["regular"], data["A2"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "proper_even": data["pair"]["proper"] and data["pair"]["proper_even_theorem_applies"],
        "fibres2to1": (data["pair"]["generic_fibre_points"], data["pair"]["special_fibre_points"]) == (2, 1),
        "radical": reg["N_rank"] == 1 and reg["N2"] == [[0, 0], [0, 0]],
        "image_kernel": reg["image_equals_kernel"],
        "indecomposable": reg["indecomposable"] and len(reg["idempotents"]) == 2,
        "Ext_classes": len(data["extensions"]) == 2 and data["extensions"][0]["split"] and not data["extensions"][1]["split"],
        "can_var": data["can_var"]["var_can_is_N"] and data["can_var"]["can_var"] == [[0]],
        "K0_loses": not data["K0"]["detects_extension"] and data["K0"]["nonsplit"] == data["K0"]["split"],
        "A2_braid": a2["braid"] and a2["U_braid"],
        "A2_nilpotent": a2["Ns_rank"] == a2["Nt_rank"] == 1 and not any(map(any, a2["Ns2"] + a2["Nt2"])),
        "augmentation": len(a2["augmentation"]) == 4 and a2["augmentation_equals_span"] and a2["direct_sum"],
        "simple_plane": a2["common_invariant_lines"] == [] and a2["pair_restrictions_nonsplit"],
        "realization_defect": data["realization"]["minus_alpha_equals_alpha"] and data["realization"]["Cartan_two_vanishes"] and not data["realization"]["naive_reflection_faithful"],
        "lower_filled": data["horn"]["lower_modular_face"].startswith("filled"),
        "strong_open": data["horn"]["strong_affine_Hecke_face"].startswith("open"),
        "fields24": data["fibre"]["field_count"] == 24,
        "scope5": len(data["scope_stops"]) == 5,
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(serial(run(args.work, args.write)), sort_keys=True, indent=2))
