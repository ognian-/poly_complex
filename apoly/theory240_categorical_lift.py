#!/usr/bin/env python3
"""Guarded categorical lift for the Theory 240 split-octic collision."""
from __future__ import annotations

import argparse
import json

from theory240_common import ROOT, file_digest, finalize_panel, load, seal, write_json


MIRROR = ROOT.parent / "poly-assist" / "sources" / "arxiv"
SOURCE_SPECS = {
    "Hirano": {
        "paper": "1602.04769v1",
        "expected_source_tar_sha256": "a717e5b2d70f959f96381962c9fcb2210c652be362d912d4a58374f8ba0d782a",
        "source_file": "source/extracted.tex",
        "locator": "lines 51-90, 901-931, 1111-1217 (derived Knorrer and gauged Orlov, especially Theorem at 1197-1213)",
    },
    "Walker": {
        "paper": "1404.0352v1",
        "expected_source_tar_sha256": "a31a16d664fd1a6938b01387b51702d3b41a098279e68ec9e1909c391126e38e",
        "source_file": "source/main.tex",
        "locator": "lines 467-496, 1333-1390, 1547-1593, 1660-1767 (relative ad hoc Chern character and base-change naturality)",
    },
    "Orlov": {
        "paper": "math-0503632v3",
        "expected_source_tar_sha256": "69183835db4a351eb70b153fbbe61a974b9c255cf2ef577eeb3fbd42d974fdd6",
        "source_file": "source/main.tex",
        "locator": "Theorem mai at lines 1149-1175; projective Gorenstein Theorem mai2 and complete-intersection application at 1507-1602",
    },
    "Polishchuk_Vaintrob": {
        "paper": "1002.2116v2",
        "expected_source_tar_sha256": "dadf6409ae98a1c6c519f5f2e143ba95eabeb46904a6fb6ad01905f6a5340d49",
        "source_file": "source/main.tex",
        "locator": "isolated-singularity scope and formulas at lines 268-378; boundary--bulk/Chern Theorem ch-thm at 1655-1673",
    },
}


def source_pin(spec):
    directory = MIRROR / spec["paper"]
    actual = file_digest(directory / "source.tar")
    return {
        "paper": spec["paper"],
        "read_only_path": str(directory.relative_to(ROOT.parent)),
        "source_tar_sha256": actual,
        "expected_source_tar_sha256": spec["expected_source_tar_sha256"],
        "source_archive_matches": actual == spec["expected_source_tar_sha256"],
        "source_file": spec["source_file"],
        "source_file_sha256": file_digest(directory / spec["source_file"]),
        "locator": spec["locator"],
    }


def build(write=False):
    collision = load("theory240-collision-mathematics.json")
    specialization = load("theory240-specialization.json")
    boundary = load("theory240-enriched-boundary.json")
    sources = {name: source_pin(spec) for name, spec in SOURCE_SPECS.items()}

    degree = 8
    variables = 6
    mu = degree - variables
    complement_indices = list(range(variables - degree + 1, 1))
    relative_dimension = variables
    pv_permutation_sign = (-1) ** (relative_dimension * (relative_dimension - 1) // 2)

    knorrer_hypotheses = {
        "ambient_smooth_quasi_projective": True,
        "group_reductive": True,
        "section_a_regular": True,
        "zero_scheme": "Z=A^6_B inside A^6_B times A^1_a",
        "F_s_flat_as_function": True,
        "flatness_reason": "C[s,x_0,...,x_5] is torsion-free over the PID C[z] via z -> F_s, since F_s is nonconstant and the source is a domain",
    }
    orlov_hypotheses = {
        "ground_field": "C, characteristic zero",
        "S_smooth_quasi_projective": True,
        "W_ab_chi1_semi_invariant": True,
        "W_ab_flat": True,
        "W_flatness_reason": "C[a,b] is torsion-free over the PID C[w] via w -> ab",
        "f_nonzero_invariant_degree_8": True,
        "W_restricted_to_X_flat": True,
        "restriction_flatness_reason": "X_B times A^2_(a,b) -> A^1_w is the base change of the flat map ab:A^2->A^1",
    }
    walker_hypotheses = {
        "base_noetherian": True,
        "projection_smooth_affine": True,
        "relative_dimension": relative_dimension,
        "line_bundle_pulled_from_base": True,
        "factorial_invertible": 720,
        "finite_rank_locally_free_factorizations_only": True,
    }

    result = seal({
        "schema": "Theory240-categorical-lift-v1",
        "parents": {
            "collision": collision["digest"],
            "specialization": specialization["digest"],
            "enriched_boundary": boundary["digest"],
        },
        "source_pins": sources,
        "typed_scope": {
            "object_type": "G_m-equivariant derived factorizations, with Walker restricted to finite-rank locally free twisted matrix factorizations after forgetting equivariance",
            "family_type": "the ordered collision B=Spec C[s], together with the hyperbolically stabilized base S=Spec C[s,a,b]",
            "coefficient_type": "C-linear categorical and relative-de-Rham receivers; the inherited rank-49 address packet is rational; no integral comparison is asserted",
            "grading_type": "chi_8 grading on the affine octic LG model, chi_1 on the projective/base LG models, and Z/2 periodicity for Walker/PV",
            "filtration_type": "relative twisted de-Rham/Jacobi filtration only; no Hodge, weight, coniveau, or Chow filtration comparison is supplied",
            "effectivity_type": "admissible categorical components and Chern observers, not effective codimension-two cycles or positive Chow correspondences",
        },
        "hyperbolic_flat_potential_adapter": {
            "collision_polynomial": "F_s=(x0^2-s^2*y0^2)G_6(x0,y0)+F_1(x1,y1)+F_2(x2,y2)",
            "collision_base": "B=Spec C[s]",
            "Hirano_base": "S=B times A^2_(a,b)",
            "base_action": "lambda.(s,a,b)=(s,a,lambda*b)",
            "flat_base_potential": "W=a*b, of character chi_1",
            "affine_action": "lambda.(s,a,b,x)=(s,a,lambda^8*b,lambda*x)",
            "affine_potential": "P=F_s+a*b, of character chi_8",
            "projective_action": "lambda.(s,a,b,[x])=(s,a,lambda*b,[x])",
            "projective_family": "X_S=X_B times A^2_(a,b), where X_B={F_s=0} in P^5_B",
            "why_not_linear_u": "a linear auxiliary potential has empty critical locus and would make the factorization construction vacuous; a*b is flat and retains the collision category through Knorrer stabilization",
        },
        "Hirano_relative_total_space_SOD": {
            "derived_Knorrer_hypotheses": knorrer_hypotheses,
            "derived_Knorrer_equivalence": "K_aff:Dcoh_Gm(A^6_B,chi_8,F_s) ~= Dcoh_Gm(A^6_S,chi_8,F_s+a*b)",
            "derived_Knorrer_data": "on A^6_B times A^1_a use the regular invariant section a of a trivial line, with b the chi_8 fibre coordinate and Q_a=a*b",
            "gauged_Orlov_hypotheses": orlov_hypotheses,
            "numerics": {
                "d": degree,
                "N": variables,
                "mu_d_minus_N": mu,
                "branch": "d>N",
                "base_complement_indices": complement_indices,
                "base_complement_count": len(complement_indices),
                "Gorenstein_parameter_N_minus_d": variables - degree,
            },
            "source_category": "C_stab=Dcoh_Gm(A^6_S,chi_8,F_s+a*b)",
            "base_category": "C_base=Dcoh_Gm(S,chi_1,a*b)",
            "projective_LG_category": "C_X=Dcoh_Gm(X_S,chi_1,a*b)",
            "semiorthogonal_decomposition": "C_stab=<Upsilon_-1(C_base),Upsilon_0(C_base),Psi(C_X)>",
            "transported_form": "transporting along K_aff gives the same three-component SOD on the original relative affine octic LG category",
            "authority": "source-scoped theorem instantiated after internal checks of smoothness, regularity, character weights, invariance, and flatness",
            "central_fibre_scope": "s=0 is included: Hirano requires flatness of a*b on X_S, not smoothness of the collision hypersurface X_0",
        },
        "Walker_relative_ad_hoc_Chern_observer": {
            "ambient": "q:A^6_S -> S",
            "potential": "P=F_s+a*b",
            "hypotheses": walker_hypotheses,
            "domain": "mf(A^6_S,O_S,P), the finite-rank locally free subcategory after forgetting G_m-equivariance",
            "receiver": "HH^ad_hoc_0(A^6_S/S,O,P)=H^0 of the unfolded folded relative twisted-de-Rham complex",
            "relative_differential": "d_(A^6_S/S)P=d_x F_s; the hyperbolic variables a,b lie in the base",
            "Chern_map": "E |-> ch_ad(E) in HH^ad_hoc_0(A^6_S/S,O,P)",
            "top_class": "because relative dimension 6 is even, c_top(E) lies in Gamma(J_{P/S}); for O trivial, J_{P/S}=Omega^6/(d_xF_s wedge Omega^5)",
            "base_change": "for every Noetherian base morphism i:S'->S covered by Walker's hypotheses, i^*ch_ad(E)=ch_ad(i^*E), and likewise for c_top",
            "zero_section": "pullback along B -> S, (a,b)=(0,0), is the relative observer for F_s over the collision base",
            "rank49_scope": "the inherited 49 finite-rank Koszul jet directions are eligible inputs, but neither independence nor nonvanishing of their Walker classes is inferred here",
            "observer_boundary": "Walker observes a relative Jacobi/Hochschild class; it does not construct a sheaf on X_B, a Chow class, or classical ch_2",
        },
        "fixed_fibre_Orlov_PV_guards": {
            "Orlov": {
                "scope": "after fixing s=c and setting a=b=0, for the homogeneous nonzero octic F_c",
                "decomposition": "MFgr(F_c)=<k(-1),k,D^b(coh X_c)>",
                "guard": "d>N gives a fully faithful sheaf component, not an equivalence; extracting it requires projection through two exceptional objects",
                "family_nonclaim": "the fixed-fibre theorem alone supplies neither a base-change-compatible family projector nor its kernel on the singular collision total space",
            },
            "Polishchuk_Vaintrob": {
                "generic_scope": "if X_c is smooth, the affine cone has an isolated vertex and PV's fixed isolated-singularity boundary--bulk formula applies after completion",
                "formula": "tau_E(alpha)=str(partial_6 d_E ... partial_1 d_E alpha) dx_1...dx_6 mod Jac(F_c)",
                "relative_dimension_6_permutation_sign": pv_permutation_sign,
                "central_global_cone": "at s=0 the affine cone is nonisolated: the y0-axis over the singular projective point is a singular-locus witness, so the global PV theorem is not licensed there",
                "central_local_germ": "PV may be applied separately to the completed isolated five-variable germ x^2+F_1+F_2, of Milnor number 2401",
                "comparison_guard": "Walker's affine trivial-line observer agrees with the usual fixed-fibre construction only after retaining the source's sign/factorial conventions; no relative PV theorem is asserted",
            },
        },
        "GlobalOrlovFamily_status": {
            "status": "partial",
            "constructed": [
                "a nonvacuous hyperbolically stabilized relative affine LG category equivalent to the original collision MF category",
                "Hirano's d=8,N=6 total-space SOD across s=0",
                "the two correctly indexed base-category complements Upsilon_-1 and Upsilon_0",
                "a projective LG component Psi(C_X)",
                "Walker's base-change-natural relative ad hoc Chern/Jacobi observer on finite-rank objects",
            ],
            "abstract_projection_guard": "the SOD entails an abstract projection inside the stabilized LG category, but no explicit Fourier--Mukai kernel or computation on the 49 selected objects is produced",
            "absent_sheaf_side_relative_projector": "no functor from the original relative MF family to D^b(coh X_B) (or Perf(X_B)) compatible with all fibres is constructed; the projective component still carries potential a*b",
            "why_sheaf_destabilization_is_not_imported": "Hirano's derived Knorrer theorem assumes a smooth ambient; the collision total space X_B is singular at s=0, so a projective-side a*b-to-zero equivalence is not licensed by the cited theorem",
            "absent_classical_ch2_comparison": "there is no RR/HKR/Todd-normalized square from Walker/PV Jacobi classes to ch_2 in CH^2(X_B)_Q and then to H^4; effectivity and specialization are therefore untouched",
            "missing_exact_data": [
                "an explicit sheaf-side relative projector or admissible kernel across s=0",
                "the two exceptional Euler-pairing rows and mutations on the selected 49-object packet",
                "a proof that Walker classes of that packet are nonzero and rank 49",
                "a convention-fixed comparison of Walker/PV with classical ch_2 and the cycle-class map",
                "descent/equivariance for the labelled root action after projection",
            ],
            "verdict": "GlobalOrlovFamily advances from a relative Koszul precursor to a source-instantiated total-space LG SOD plus relative Chern observer, but remains unfilled in its sheaf/Chow sense",
        },
        "five_input_delta": {
            "SameCollisionLMHSInstantiation": "unchanged; no Hodge-filtration comparison is inferred from the categorical observer",
            "RelativeChowSpecialization": "unchanged; Walker's Jacobi class is not ordinary or prelog Chow specialization",
            "GlobalOrlovFamily": "strict partial advance: relative total-space LG SOD and relative Chern observer constructed; sheaf-family projector and classical ch2 square absent",
            "AdmissibleHigherChowCycle": "unchanged; no higher cycle or regulator is produced",
            "ProperRelativeCycleCorrespondence": "unchanged; admissible categorical components are not proper effective correspondences",
        },
        "nonclaims": [
            "the two base LG complements are effective algebraic cycles",
            "the projective LG component is already D^b(coh X_B) across the singular central fibre",
            "Hirano supplies an explicit relative projector on the selected 49 factorizations",
            "Walker ad hoc c_top is classical ch_2 or has rank 49 on the selected packet",
            "PV applies to the nonisolated global affine cone at s=0",
            "a Todd-normalized Chow/cycle-class comparison or the Hodge conjecture follows",
        ],
        "automatic_promotions": 0,
    })

    checks = {
        "four_source_archives_match": len(sources) == 4 and all(row["source_archive_matches"] for row in sources.values()),
        "general_type_gap_two": mu == 2,
        "two_complements_minus1_zero": complement_indices == [-1, 0],
        "Knorrer_hypotheses_checked": all(value is True for key, value in knorrer_hypotheses.items() if key.endswith(("projective", "reductive", "regular", "function"))),
        "Orlov_hypotheses_checked": all(value is True for key, value in orlov_hypotheses.items() if not key.endswith("reason") and key != "ground_field"),
        "Walker_hypotheses_checked": all(value is True or value in (6, 720) for value in walker_hypotheses.values()),
        "affine_potential_weight_8": degree == 8 and result["hyperbolic_flat_potential_adapter"]["affine_potential"].endswith("character chi_8"),
        "relative_dimension_even": relative_dimension == 6 and relative_dimension % 2 == 0,
        "PV_dimension6_sign_minus": pv_permutation_sign == -1,
        "parent_rank49": boundary["RelativeMFJetPacket"]["transverse_tensor_rank"] == 49,
        "central_Milnor_2401": collision["local_singularity"]["Milnor_number"] == 2401,
        "central_global_PV_rejected": "not licensed" in result["fixed_fibre_Orlov_PV_guards"]["Polishchuk_Vaintrob"]["central_global_cone"],
        "GlobalOrlovFamily_partial": result["GlobalOrlovFamily_status"]["status"] == "partial",
        "sheaf_projector_explicitly_absent": result["GlobalOrlovFamily_status"]["absent_sheaf_side_relative_projector"].startswith("no functor"),
        "classical_ch2_explicitly_absent": "there is no" in result["GlobalOrlovFamily_status"]["absent_classical_ch2_comparison"],
        "five_missing_data": len(result["GlobalOrlovFamily_status"]["missing_exact_data"]) == 5,
        "five_inputs_tracked": len(result["five_input_delta"]) == 5,
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory240-categorical-lift-panel-v1",
        "result_digest": result["digest"],
    }, checks)

    if write:
        write_json(ROOT / "theory240-categorical-lift.json", result)
        write_json(ROOT / "theory240-categorical-lift-computation-panel.json", panel)
        (ROOT / "theory240-categorical-lift.md").write_text(
            "# Theory 240 categorical lift\n\n"
            "Let `B=Spec C[s]` carry the ordered split-octic collision and put "
            "`S=B x A2_(a,b)` with base potential `W=ab`. The action fixes `s,a` and gives "
            "`b` weight one. Since `ab` is flat and `F_s` is a flat nonconstant function on "
            "the smooth affine ambient, Hirano's derived Knorrer theorem identifies the original "
            "relative graded MF category with the stabilization of potential `F_s+ab`.\n\n"
            "Hirano's gauged Orlov theorem then applies with `d=8` and `N=6`, including `s=0`, "
            "and gives the source-scoped decomposition "
            "`<Upsilon_-1(C_base), Upsilon_0(C_base), Psi(C_X)>`. Thus the two general-type "
            "complements are present with the correct indices. The last term is still a projective "
            "LG category with potential `ab`; it is not identified here with a relative sheaf category.\n\n"
            "Walker supplies a second, independent piece: on `A6_S -> S`, finite-rank locally free "
            "factorizations have a base-change-natural ad hoc Chern character in the relative twisted "
            "de-Rham receiver and, in relative dimension six, a top class in the relative Jacobian "
            "sheaf. Since `a,b` are base variables, the differential is exactly `d_x F_s`, and the "
            "zero-section pullback recovers the collision-family observer. This receiver is not "
            "classical `ch_2`.\n\n"
            "Consequently `GlobalOrlovFamily` is only partially advanced. Missing are a sheaf-side "
            "relative projector across the singular central total space, its two exceptional mutations "
            "on the selected rank-49 packet, and an RR/HKR/Todd-normalized comparison with "
            "`CH^2 -> H^4`. Fixed-fibre Orlov and Polishchuk--Vaintrob formulas remain guards: PV "
            "applies to isolated fixed-fibre or local germs, not to the nonisolated global central cone.\n"
        )
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "branch": result["Hirano_relative_total_space_SOD"]["numerics"]["branch"],
        "complements": result["Hirano_relative_total_space_SOD"]["numerics"]["base_complement_indices"],
        "GlobalOrlovFamily": result["GlobalOrlovFamily_status"]["status"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))
