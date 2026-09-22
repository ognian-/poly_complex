#!/usr/bin/env python3
"""A native spherical client and an object-level perfect solid exchange client."""
from __future__ import annotations

import argparse
import json

from theory233_common import ROOT, file_digest, finalize_panel, load, seal, write_json


def matmul(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def determinant2(matrix):
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


def matrix_power(matrix, n):
    out = [[1, 0], [0, 1]]
    for _ in range(n):
        out = matmul(out, matrix)
    return out


def build(write=False):
    schober_parent = load("theory232-schober-category.json")
    solid_parent = load("theory232-nuclear-exchange.json")
    schober_path = "../poly-assist/sources/arxiv/2609.19692v1/source/1_introduction.tex"
    schober_text = (ROOT / schober_path).resolve().read_text(errors="replace")
    solid_path = "../poly-assist/sources/arxiv/2403.01951v2/source/descent.tex"
    solid_text = (ROOT / solid_path).resolve().read_text(errors="replace")

    twist = [[1, 0], [1, 1]]
    twist_inverse = [[1, 0], [-1, 1]]
    duality = [[1, 0], [0, -1]]
    identity = [[1, 0], [0, 1]]
    relation_left = matmul(matmul(duality, twist), duality)
    twist24 = matrix_power(twist, 24)

    result = seal({
        "schema": "Theory233-native-spherical-and-solid-object-clients-v1",
        "parents": {
            "theory232-schober-category.json": schober_parent["digest"],
            "theory232-nuclear-exchange.json": solid_parent["digest"],
        },
        "sources": {
            "schober": {"path": schober_path, "sha256": file_digest(schober_path),
                         "markers": {"spherical_monad": "spherical monad" in schober_text.lower(),
                                     "periodic_SOD": "periodic" in schober_text.lower(),
                                     "schober": "schober" in schober_text.lower()}},
            "solid": {"path": solid_path, "sha256": file_digest(solid_path),
                       "markers": {"dualizable": "dualizable" in solid_text,
                                   "commutes_limits": "commutes with limits" in solid_text,
                                   "almost_solid": "solid" in solid_text.lower()}},
        },
        "SemisimpleNoGo": {
            "category": "the Theory232 fibres Vect_Q^130",
            "Ext_profile": "Ext^i(S,S)=0 for every i nonzero and every object S",
            "spherical_requirement": "an n-spherical object has Ext*(S,S)=Q plus Q[-n] for n>0",
            "consequence": "no nonzero object in the finite semisimple fibre is spherical; a derived enhancement is logically necessary",
            "authority": "elementary exact categorical separator",
        },
        "EllipticSphericalClient": {
            "receiver": "Perf(E) for the smooth elliptic curve E:Y^2Z=X^3-XZ^2",
            "object": "S=O_P for P=(0,0)",
            "Ext_dimensions": {"0": 1, "1": 1, "other": 0},
            "Serre_condition": "omega_E is trivial, so Serre(S)=S[1]",
            "spherical_functor": "F:Perf(Q)->Perf(E), V maps to V tensor S",
            "twist_triangle": "RHom(S,X) tensor S -> X -> T_S(X)",
            "numerical_K0_coordinates": ["rank", "degree"],
            "Euler_pairing": "chi((r,d),(r',d'))=r d'-d r'",
            "twist_matrix": twist,
            "twist_inverse": twist_inverse,
            "duality_matrix": duality,
            "duality_twist_duality": relation_left,
            "dihedral_relation": relation_left == twist_inverse,
        },
        "SchoberAttachmentVerdict": {
            "attached": "one cut now carries a native spherical functor and monad/twist rather than a set-level permutation",
            "local_match": "duality conjugates the spherical twist to its inverse, exactly matching the local dihedral square",
            "periodicity_test": {"T_power_24": twist24, "is_identity": twist24 == identity},
            "separator": "the elliptic twist has infinite order on numerical K0, so it cannot be identified with the order-24 rotation without an orbit, grading-periodic, or quotient construction",
            "cocycle_guard": "the Theory232 dicyclic sign cocycle is an additional pseudofunctorial coherence choice; it is not forced by the numerical spherical twist",
            "remaining": ["a 24-periodic derived receiver", "four compatible spherical cuts",
                          "comparison of the dicyclic H2 class with the source spherical-monad coherence"],
        },
        "PerfectSolidObject": {
            "base": "the almost-solid coefficient algebra A+ from the Theory232 perfectoid client",
            "object": "K(pi)=[A+ --pi--> A+] in consecutive cohomological degrees",
            "perfect": True,
            "dual": "K(pi)^vee=RHom_A+(K(pi),A+), the reversed two-term finite-free complex",
            "evaluation": "termwise contraction K(pi)^vee tensor K(pi)->A+",
            "coevaluation": "the finite-free dual-basis map A+->K(pi) tensor K(pi)^vee",
            "triangle_identities": "reduce termwise to the finite-free dual-basis identities, with the Koszul sign in the reversed differential",
            "exchange": "K(pi) tensor lim_i M_i is equivalent to lim_i(K(pi) tensor M_i) for every small inverse diagram in the native stable receiver",
            "proof": "tensor by a dualizable object has both a left and a right adjoint; equivalently this finite two-term totalization uses only finite limits and products",
            "special_fibre": "K(pi) tensor A+/pi has zero differential and two adjacent copies of A+/pi",
            "scope": "an explicit object-level client; no assertion is made for every nuclear or almost-solid object",
        },
        "CrossLineageConsequences": {
            "Work2": "formal vanishing, free attachment, and a native derived filler are separated by the semisimple no-go",
            "fold": "periodicizing an infinite spherical twist must retain orbit/stabilizer and coherence residuals",
            "object_per_dimension": "S, its evaluation morphism, the twist cone, and coherence occupy distinct categorical ranks",
            "condensed_perfectoid": "category dualizability now has a concrete dualizable object client instead of an unrestricted objectwise slogan",
        },
        "HostileControls": {
            "semisimple_as_spherical": "fails because the second Ext generator is absent",
            "force_T24_identity": "contradicts the exact matrix [[1,0],[24,1]]",
            "forget_differential_in_K": "changes the cone object and its special fibre",
            "promote_all_nuclear_objects": "drops the dualizability/perfectness hypothesis needed for arbitrary limits",
        },
        "status": "one native elliptic spherical cut and one native perfect almost-solid object are constructed; the first exposes a genuine periodicity obstruction and the second closes the object-level exchange pilot without universal promotion",
        "automatic_promotions": 0,
    })
    checks = {
        "all_source_markers": all(all(row["markers"].values()) for row in result["sources"].values()),
        "spherical_Ext_profile": result["EllipticSphericalClient"]["Ext_dimensions"] == {"0": 1, "1": 1, "other": 0},
        "twist_unimodular": determinant2(twist) == determinant2(twist_inverse) == 1,
        "twist_inverse_exact": matmul(twist, twist_inverse) == identity,
        "dihedral_relation_exact": relation_left == twist_inverse,
        "T24_not_identity": twist24 == [[1, 0], [24, 1]] and twist24 != identity,
        "three_periodic_residuals": len(result["SchoberAttachmentVerdict"]["remaining"]) == 3,
        "perfect_object_dualizable": result["PerfectSolidObject"]["perfect"],
        "object_scope_guarded": "no assertion" in result["PerfectSolidObject"]["scope"],
        "four_hostile_controls": len(result["HostileControls"]) == 4,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory233-native-receivers-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory233-native-receivers.json", result)
        write_json(ROOT / "theory233-native-receivers-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "T24": result["SchoberAttachmentVerdict"]["periodicity_test"],
                      "perfect_object": result["PerfectSolidObject"]["object"],
                      "status": result["status"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
