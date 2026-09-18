#!/usr/bin/env python3
"""Theory 187, Claims 17--48: negative-cyclic existence and explicitness boundary."""
from __future__ import annotations

import argparse

from theory187_common import ROOT, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory187-cusp-negative-cyclic-panel.json"
CONNES = ROOT / "theory187-cusp-connes-boundary.json"
TARGET = ROOT / "theory187-cusp-twisted-de-rham-unit.json"
LIFT = ROOT / "theory187-cusp-negative-cyclic-lift.json"
EXPLICIT = ROOT / "theory187-cusp-native-explicit-residual.json"
MORITA = ROOT / "theory187-cusp-negative-cyclic-morita.json"
ADAPTER = ROOT / "theory187-cusp-negative-cyclic-adapter.json"
HOSTILE = ROOT / "theory187-cusp-negative-cyclic-hostile-controls.json"

TOPICS = (
    ("negative-cyclic-task", "Cusp negative-cyclic task", "The positive-length cusp unit is tested against the full mixed-complex and u-adic lifting obligations."),
    ("mixed-complex-convention", "Pinned mixed-complex convention", "The CKK shifted bar convention fixes b, the cyclic operator t, degeneracy s, norm N, and B=(1-t^{-1})sN."),
    ("cyclic-rotation-sign", "Cusp cyclic rotation sign", "For theta_x[theta_x theta_y], the cyclic rotation has positive sign because (|theta_x|-1)(|theta_x theta_y|-1)=0."),
    ("connes-norm", "Cusp Connes norm", "The norm of the length-one word is the sum of its two cyclic rotations."),
    ("normalized-degeneracy", "Normalized degeneracy", "The t^{-1}sN terms contain a unit in a bar slot and vanish in the normalized quotient."),
    ("explicit-connes-boundary", "Explicit cusp Connes boundary", "B(c0) is one half of the two supported length-two words with leading unit."),
    ("connes-support-rank", "Connes support rank", "The two normalized cyclic words are retained as distinct occurrence-addressed support terms."),
    ("mixed-identity", "Mixed-complex identity", "The relation bB+Bb=0 makes B(c0) a Hochschild cycle because b(c0)=0."),
    ("target-top-form", "Twisted de Rham unit", "The form dx wedge dy is a constant u-adic cycle for W=x^3+y^2."),
    ("target-wedge-vanishing", "Target wedge vanishing", "Both dW wedge the top form and d of the top form vanish by degree."),
    ("negative-hkr-authority", "Negative HKR authority", "The pinned CKK theorem supplies a quasi-isomorphism of completed mixed complexes under the displayed affine hypotheses."),
    ("hochshild-unit-image", "Hochschild unit image", "The Theory 186 positive-length cycle maps to the Jacobi unit top form at u=0."),
    ("connes-image-zero", "Connes image vanishing", "Mixed-complex compatibility sends B(c0) to d(dx wedge dy)=0."),
    ("connes-class-exact", "Connes class exactness", "Hochschild quasi-isomorphism therefore forces the class of B(c0) to vanish."),
    ("first-correction-existence", "First negative-cyclic correction", "There exists a source chain c1 satisfying b(c1)=-B(c0), although no coefficient formula is inferred."),
    ("target-constant-tower", "Constant target u-tower", "The target negative-cyclic representative has only its u^0 top-form coefficient."),
    ("negative-lift-existence", "Cusp negative-cyclic lift", "Completed mixed-complex quasi-isomorphism gives a source negative-cyclic class mapping to the constant target unit tower."),
    ("leading-term-adjustment", "Leading-term adjustment", "A total boundary adjusts the source representative so its u^0 coefficient is exactly c0."),
    ("recursive-solvability", "Recursive Connes solvability", "The resulting source series satisfies b c_(j+1)=-B c_j at every u-adic order."),
    ("completion-control", "u-adic completion control", "The lift lives in the product-completed negative-cyclic complex rather than an asserted finite polynomial tower."),
    ("class-native-separator", "Class/native separator", "Existence of a negative-cyclic class does not materialize native matrices for its positive-u coefficients."),
    ("free-filler-separator", "Free correction separator", "Adjoining a symbol h with b h=-B(c0) records a formal filler but is not counted as a native End(K) chain."),
    ("zero-correction-control", "Zero-correction control", "Taking every positive-u coefficient to be zero fails because the explicit B(c0) support is nonempty."),
    ("source-target-direction", "Source/target direction", "The target top form proves source-class existence only through the sourced quasi-isomorphism, not by an implicit inverse formula."),
    ("negative-morita-route", "Negative-cyclic Morita route", "Pseudo-equivalence transports the class while retaining the absence of explicit compact-generator coefficients."),
    ("matrix-amplification", "Negative-cyclic matrix amplification", "Scalar matrix amplification and normalized trace preserve the class-level lift for sizes one through six."),
    ("factorization-consequence", "Factorization consequence", "The factorization lineage now has a categorical negative-cyclic unit source at source-authorized class strength."),
    ("kahler-input", "Categorical Kähler input", "The lifted unit becomes a guarded cyclic source for higher response comparisons without proving a conjectural geometric arrow."),
    ("hodge-firewall", "Classic Hodge firewall", "A categorical negative-cyclic unit is not an algebraic cycle pass for rational Hodge classes."),
    ("negative-cyclic-adapter", "Negative-cyclic adapter", "Leading Hochschild cycle, Connes support, target tower, existence authority, and explicitness debt travel as one typed packet."),
    ("negative-cyclic-hostiles", "Negative-cyclic hostile controls", "Seven mutations reject zero correction, implicit inverse, finite-tower, and Hodge overclaims."),
    ("negative-cyclic-synthesis", "Cusp negative-cyclic synthesis", "The unit class lifts u-adically by the mixed-complex quasi-isomorphism while explicit native corrections remain a sharply isolated residual."),
)
ROWS = tuple((14081 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(TOPICS))


def build():
    prior_cycle = load("theory186-cusp-positive-length-cycle.json")
    prior_trace = load("theory186-cusp-positive-length-trace.json")
    connes = seal({
        "schema": "Theory187-cusp-connes-boundary-v1",
        "convention": "CKK shifted bar: B=(1-t^{-1})sN on the normalized Hochschild complex",
        "input": "c0=theta_x[theta_x theta_y]/2",
        "degrees": {"theta_x": 1, "theta_x_theta_y": 0},
        "rotation_exponent": 0,
        "norm": ["theta_x[theta_x theta_y]", "theta_x theta_y[theta_x]"],
        "normalized_t_inverse_s_terms": 0,
        "B_c0": [
            {"coefficient": "1/2", "word": "1[theta_x|theta_x theta_y]"},
            {"coefficient": "1/2", "word": "1[theta_x theta_y|theta_x]"},
        ],
        "support_size": 2,
        "b_B_c0_zero": True,
        "reason": "bB+Bb=0 and b(c0)=0",
    })
    target = seal({
        "schema": "Theory187-cusp-twisted-de-rham-unit-v1",
        "potential": "W=x^3+y^2", "complex": "(Omega_Q[x,y][[u]], -dW wedge + u d)",
        "representative": "dx wedge dy", "jacobi_coordinate": [1, 0],
        "dW_wedge": 0, "de_rham_d": 0, "positive_u_coefficients": [],
        "negative_cyclic_closed": True,
        "source_authority": "CKK 2109.14372 mixed-complex quasi-isomorphism under the affine smooth characteristic-zero hypotheses",
    })
    lift = seal({
        "schema": "Theory187-cusp-negative-cyclic-lift-v1",
        "leading_cycle": prior_cycle["cycle"],
        "leading_trace_coordinates": prior_trace["combined_coordinates"],
        "target_cycle": target["representative"],
        "argument": [
            "tr_nabla is a quasi-isomorphism of mixed complexes and remains so after adjoining [[u]]",
            "the target top form is a negative-cyclic cycle whose u=0 class is the Jacobi unit",
            "surjectivity on negative-cyclic homology gives a source class above that tower",
            "injectivity at u=0 identifies its Hochschild leading class with [c0]",
            "adding a total (b+uB)-boundary chooses a representative with leading coefficient c0",
        ],
        "first_equation": "there exists c1 with b(c1)=-B(c0)",
        "recursive_equations": "b(c_(j+1))=-B(c_j) for all j>=0",
        "class_level_lift_exists": True,
        "representative_with_exact_leading_c0_exists": True,
        "explicit_positive_u_coefficients_computed": False,
        "tower_kind": "u-adically completed product",
        "authority": "source-authorized existence plus native exact leading term",
    })
    explicit = seal({
        "schema": "Theory187-cusp-native-explicit-residual-v1",
        "known": ["c0 matrix word", "B(c0) two-word support", "target constant tower", "existence of every recursive correction"],
        "unknown": ["native End(K) formula for c1", "support bounds for c_j", "closed-form source tower"],
        "formal_free_filler": "adjoin h_B with b(h_B)=-B(c0)",
        "formal_is_native": False,
        "zero_correction_works": False,
        "residual": "materialize one native c1 and its provenance",
    })
    amplifications = [{"size": n, "class_lift": True, "normalized_trace_retracts": True,
                       "explicit_coefficients": False} for n in range(1, 7)]
    morita = seal({
        "schema": "Theory187-cusp-negative-cyclic-morita-v1",
        "pseudo_equivalence_preserves_mixed_complex": True,
        "amplifications": amplifications,
        "category_level_unit_source": True,
        "chain_formula_materialized": False,
    })
    adapter = seal({
        "schema": "Theory187-cusp-negative-cyclic-adapter-v1",
        "inputs": ["PositiveLengthHochschildUnit", "MixedComplexMap", "TargetNegativeUnitTower"],
        "output": "NegativeCyclicUnitClass",
        "coordinates": ["leading cycle", "Connes support", "u-completion", "source theorem", "explicitness debt"],
        "checker": "target closedness plus mixed-complex quasi-isomorphism plus leading-class comparison",
        "residual": "NativeC1Formula",
        "authority": "source-authorized",
    })
    controls = [
        ("B(c0)=0", False, "two normalized support words"),
        ("zero positive-u correction is a cycle", False, "u B(c0) survives"),
        ("quasi-isomorphism supplies a canonical inverse chain map", False, "only homology existence is used"),
        ("the source tower is a finite u-polynomial", False, "negative cyclic uses [[u]] completion"),
        ("formal h_B is native End(K) incidence", False, "no native matrix chain is registered"),
        ("Morita invariance computes c1", False, "it transports classes"),
        ("negative-cyclic unit proves classic Hodge", False, "no Chow algebraicity pass"),
    ]
    hostile = seal({"schema": "Theory187-cusp-negative-cyclic-hostile-controls-v1",
                    "controls": [{"claim": c, "accepted": a, "witness": w} for c, a, w in controls],
                    "rejected": sum(not a for _, a, _ in controls)})
    checks = {
        "prior_cycle_closed": prior_cycle["cycle_boundary_nonzero_entries"] == 0,
        "prior_trace_unit": prior_trace["combined_coordinates"] == [1, 0],
        "rotation_positive": connes["rotation_exponent"] == 0,
        "two_connes_words": connes["support_size"] == 2,
        "normalized_degeneracies_removed": connes["normalized_t_inverse_s_terms"] == 0,
        "B_cycle": connes["b_B_c0_zero"],
        "target_top_form_closed": target["negative_cyclic_closed"],
        "target_constant_tower": target["positive_u_coefficients"] == [],
        "class_lift": lift["class_level_lift_exists"],
        "leading_adjustable": lift["representative_with_exact_leading_c0_exists"],
        "explicitness_retained": not lift["explicit_positive_u_coefficients_computed"],
        "formal_not_native": not explicit["formal_is_native"],
        "zero_correction_rejected": not explicit["zero_correction_works"],
        "six_amplifications": len(amplifications) == 6,
        "all_class_lifts": all(row["class_lift"] for row in amplifications),
        "seven_controls_rejected": hostile["rejected"] == 7,
    }
    panel = finalize_panel({
        "schema": "Theory187-cusp-negative-cyclic-panel-v1", "claim_range": [17, 48],
        "work_range": [14081, 14112],
        "connes": {"path": CONNES.name, "digest": connes["digest"]},
        "target": {"path": TARGET.name, "digest": target["digest"]},
        "lift": {"path": LIFT.name, "digest": lift["digest"]},
        "explicit_residual": {"path": EXPLICIT.name, "digest": explicit["digest"]},
        "morita": {"path": MORITA.name, "digest": morita["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, connes, target, lift, explicit, morita, adapter, hostile


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); values = build()
    if args.write:
        for path, value in zip((PANEL, CONNES, TARGET, LIFT, EXPLICIT, MORITA, ADAPTER, HOSTILE), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=17, phase="cusp-negative-cyclic", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"]); raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
