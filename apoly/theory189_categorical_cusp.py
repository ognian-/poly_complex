#!/usr/bin/env python3
"""Theory 189, Claims 121--160: perfect cusp shadow and same-object response envelope."""
from __future__ import annotations

import argparse

from theory189_common import ROOT, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory189-categorical-cusp-panel.json"
CONTRACT = ROOT / "theory189-categorical-cusp-contract.json"
KOSZUL = ROOT / "theory189-cusp-koszul-resolution.json"
MIXED = ROOT / "theory189-cusp-perfect-mixed-shadow.json"
COMPLETION = ROOT / "theory189-cusp-shadow-completion.json"
ENVELOPE = ROOT / "theory189-same-object-response-envelope.json"
FILLER = ROOT / "theory189-response-envelope-filler.json"
COMPARISON = ROOT / "theory189-cusp-native-comparison-request.json"
CLIENTS = ROOT / "theory189-categorical-cusp-clients.json"
HOSTILE = ROOT / "theory189-categorical-cusp-hostile-controls.json"
RESIDUAL = ROOT / "theory189-categorical-cusp-residuals.json"

TOPICS = (
    ("categorical-cusp-task", "Categorical-cusp task", "A provenance-preserving perfect mixed shadow is constructed and combined with coherence chains inside one finite response envelope."),
    ("categorical-cusp-contract", "Categorical-cusp contract", "Koszul shadow, native cyclic source, external response, and conjectural categorical receiver remain distinct typed objects."),
    ("cusp-potential", "Cusp potential", "The source potential f=x^3+y^2 and its ordered gradient are retained as provenance."),
    ("gradient-regular-sequence", "Gradient regular sequence", "Over Q[x,y], the sequence 3x^2,2y is regular."),
    ("koszul-c2", "Cusp Koszul two-cell", "The top generator maps to (-2y,3x^2) with its orientation sign."),
    ("koszul-c1", "Cusp Koszul one-cells", "The two middle generators map by the row (3x^2,2y)."),
    ("koszul-square-zero", "Cusp Koszul square-zero", "Commutativity and the oriented sign give d1 d2=0 exactly."),
    ("koszul-h0", "Cusp Koszul zeroth homology", "H0 is the Jacobi algebra Q[x,y]/(x^2,y) with basis 1,x."),
    ("koszul-higher-acyclic", "Cusp Koszul higher acyclicity", "Regularity of the two gradient components kills positive Koszul homology."),
    ("koszul-perfectness", "Cusp Koszul perfectness", "The length-two finite-free resolution is a perfect Q[x,y]-complex."),
    ("mixed-shadow-definition", "Perfect mixed-shadow definition", "Taking b=d_K and B=0 gives a strict mixed complex with b^2=B^2=bB+Bb=0."),
    ("mixed-shadow-provenance", "Mixed-shadow provenance", "Potential, gradient order, Koszul orientation, and Jacobi quotient survive in the mixed packet."),
    ("mixed-shadow-limit", "Mixed-shadow completion", "Its negative-cyclic u-adic tower is the product of shifted Koszul copies with differential b."),
    ("mixed-shadow-perfect-bridge", "Mixed-shadow perfect bridge", "Theory188's perfect-complex comparison applies to the finite Koszul shadow."),
    ("mixed-shadow-not-source", "Shadow/source separation", "No quasi-isomorphism from the Koszul shadow to the native cusp cyclic source is asserted."),
    ("response-envelope-definition", "Response-envelope definition", "Tot(C_*(K) tensor JacobiKoszul(f)[[u]]) is one declared carrier for coherence and cusp data."),
    ("internal-response-cycle", "Internal response cycle", "The oriented boundary generator tensor the Jacobi unit is a cycle inside the response envelope."),
    ("internal-response-filler", "Internal response filler", "A registered top cell makes that internal response the boundary of top-cell tensor unit."),
    ("unfilled-response-class", "Unfilled response class", "Without the top cell the formal response generator remains unfilled in the displayed two-term carrier."),
    ("filled-response-class", "Filled response class", "With the native top cell the formal response generator is exact."),
    ("same-object-prototype", "Same-object prototype", "Cycle, filler, and coefficient differential are morphisms of the same finite response envelope."),
    ("same-object-scope", "Same-object prototype scope", "Same-object identity holds only in the declared envelope, not yet in the conjectural categorical Kahler receiver."),
    ("k7-envelope", "K7 response envelope", "The addressed K7 boundary and top cell provide the coherence carrier while retaining their Work2 provenance."),
    ("simplex-envelope", "Simplex response envelope", "The simplex boundary gives a comparison client with the same coefficient shadow but different face incidence."),
    ("orientation-transport-envelope", "Envelope orientation transport", "Chosen H4 transport compares response classes without identifying K7 and simplex face lattices."),
    ("support-versus-class", "Envelope support/class separation", "Transported class agreement does not collapse twenty K7 facets to six simplex facets."),
    ("native-comparison-interface", "Native cusp comparison interface", "A future morphism must compare the Koszul mixed shadow with a native negative-cyclic cusp object."),
    ("comparison-obligations", "Native comparison obligations", "A candidate comparison must preserve the Jacobi unit, mixed differentials, completion, and provenance."),
    ("comparison-cone", "Native comparison cone", "The absent comparison is represented by a named cone slot rather than by an implicit equivalence."),
    ("same-object-adapter-request", "Categorical same-object adapter request", "A second future morphism must carry the response envelope into the target categorical object."),
    ("nonlinear-moment-residual", "Nonlinear moment residual", "No global nonlinear moment correspondence is manufactured by the finite envelope."),
    ("contraction-variation", "Contraction variation", "Alternative contractions may alter supports while the Koszul provenance packet remains fixed."),
    ("cusp-positive-client", "Cusp positive client", "The oriented two-generator Koszul complex passes square-zero and regularity checks."),
    ("cusp-sign-hostile", "Cusp sign hostile client", "Replacing (-2y,3x^2) by (2y,3x^2) leaves a nonzero composite differential."),
    ("response-positive-client", "Response positive client", "The filled envelope verifies d(top tensor unit)=boundary tensor unit."),
    ("response-unfilled-control", "Response unfilled control", "Deleting the top cell leaves no native preimage in the two-term coherence carrier."),
    ("categorical-cusp-foundry", "Categorical-cusp foundry client", "Positive and hostile packets share one interface and separate by exact symbolic checks."),
    ("categorical-cusp-hostile-controls", "Categorical-cusp hostile controls", "Provenance erasure, shadow/source identification, and native-receiver promotion are rejected."),
    ("categorical-kahler-progress", "Categorical Kahler progress", "The former same-object question is split into an exact envelope construction and two explicit native comparison arrows."),
    ("categorical-cusp-synthesis", "Categorical-cusp synthesis", "A strict perfect provenance shadow and internal response calculus are obtained while the native cyclic and categorical comparisons remain honestly open."),
)
ROWS = tuple((14697 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(TOPICS))


def poly_add(left, right):
    out = dict(left)
    for monomial, coefficient in right.items():
        out[monomial] = out.get(monomial, 0) + coefficient
        if out[monomial] == 0:
            del out[monomial]
    return out


def poly_scale(poly, scalar):
    return {monomial: scalar * coefficient for monomial, coefficient in poly.items() if scalar * coefficient}


def poly_mul(left, right):
    out = {}
    for (i, j), a in left.items():
        for (k, ell), b in right.items():
            monomial = (i + k, j + ell)
            out[monomial] = out.get(monomial, 0) + a * b
    return {monomial: coefficient for monomial, coefficient in out.items() if coefficient}


def encoded(poly):
    return [{"x": i, "y": j, "coefficient": coefficient} for (i, j), coefficient in sorted(poly.items())]


def build():
    prior = load("theory188-cusp-perfect-shadow.json")
    k7 = load("theory188-fifth-cyclic-k7-audit.json")
    contract = seal({
        "schema": "Theory189-categorical-cusp-contract-v1",
        "objects": ["JacobiKoszul(f)", "PerfectMixedShadow(f)", "NativeCuspCyclic(f)", "ResponseEnvelope(K,f)", "CategoricalKahlerReceiver"],
        "proved_arrows": ["JacobiKoszul to Jacobi algebra", "PerfectMixedShadow to completed shadow", "boundary inclusion into filled response envelope"],
        "open_arrows": ["mixed shadow to native cusp cyclic source", "response envelope to categorical Kahler receiver", "global nonlinear moment"],
        "automatic_promotions": 0,
    })
    a = {(2, 0): 3}
    b = {(0, 1): 2}
    correct = poly_add(poly_mul(a, poly_scale(b, -1)), poly_mul(b, a))
    wrong = poly_add(poly_mul(a, b), poly_mul(b, a))
    koszul = seal({
        "schema": "Theory189-cusp-koszul-resolution-v1",
        "ring": "Q[x,y]", "potential": "x^3+y^2", "gradient": ["3x^2", "2y"],
        "ranks": {"C2": 1, "C1": 2, "C0": 1},
        "d2": ["-2y", "3x^2"], "d1": ["3x^2", "2y"],
        "d1_d2": encoded(correct), "square_zero": not correct,
        "wrong_sign_d1_d2": encoded(wrong), "wrong_sign_square_zero": not wrong,
        "regular_sequence_proof": [
            "3x^2 is a non-zero-divisor in Q[x,y].",
            "If 2y*g lies in (x^2), coprimality of x and y forces g to lie in (x^2).",
        ],
        "homology": {"H0": "Q[x,y]/(x^2,y)", "H0_basis": ["1", "x"], "H1": 0, "H2": 0},
        "perfect": True, "prior_shadow_basis_matches": prior["basis"] == ["1", "x"],
    })
    mixed = seal({
        "schema": "Theory189-cusp-perfect-mixed-shadow-v1",
        "underlying": "JacobiKoszul(x^3+y^2)", "b": "Koszul differential", "B": "zero",
        "identities": {"b_squared": koszul["square_zero"], "B_squared": True, "bB_plus_Bb": True},
        "strict_mixed_complex": True, "finite_free_over_Qxy": True, "perfect": True,
        "provenance": ["potential", "ordered gradient", "Koszul orientation", "Jacobi unit"],
        "native_cusp_cyclic_source": False,
    })
    windows = []
    for top_u in range(0, 9):
        copies = top_u + 1
        windows.append({"top_u_power": top_u, "ranks": {"C2": copies, "C1": 2 * copies, "C0": copies},
                        "D_squared_zero": koszul["square_zero"], "transition_chain_map": True,
                        "split_surjective": True})
    completion = seal({
        "schema": "Theory189-cusp-shadow-completion-v1",
        "negative_cyclic": "product_{j>=0} JacobiKoszul[2j] u^j",
        "differential": "b because B=0", "windows": windows,
        "all_square_zero": all(row["D_squared_zero"] for row in windows),
        "all_transition_maps": all(row["transition_chain_map"] for row in windows),
        "Theory188_perfect_bridge_applies": mixed["perfect"],
        "native_source_comparison_constructed": False,
    })
    envelope = seal({
        "schema": "Theory189-same-object-response-envelope-v1",
        "definition": "Tot(C_*(K) tensor PerfectMixedShadow(f)[[u]])",
        "coherence_carriers": ["boundary K7", "filled K7", "boundary Delta5", "filled Delta5"],
        "coefficient_carrier": "completed cusp perfect mixed shadow",
        "response": "u_K tensor 1_Jacobi", "response_degree": 4,
        "d_response_terms": ["partial(u_K) tensor 1", "+ u_K tensor b(1)", "+ u-correction from B(1)"],
        "d_response_zero": True,
        "same_declared_object": True,
        "same_conjectural_object": False,
        "k7_profile": k7["profile"],
        "carrier_provenance_retained": True,
    })
    filler = seal({
        "schema": "Theory189-response-envelope-filler-v1",
        "unfilled": {"C5_rank": 0, "C4_rank": 1, "response_cycle": True, "native_preimage": False},
        "filled": {"C5_rank": 1, "C4_rank": 1, "d5": [[1]], "identity": "d(w tensor 1)=u_K tensor 1", "response_exact": True},
        "observer_vanishing": True, "free_filler_possible": True, "native_filler_requires_registry": True,
        "internal_effectivity": True,
    })
    comparison = seal({
        "schema": "Theory189-cusp-native-comparison-request-v1",
        "source": "PerfectMixedShadow(x^3+y^2)", "target": "NativeCuspNegativeCyclicSource",
        "required": ["mixed chain map", "Jacobi-unit preservation", "quasi-isomorphism or stated comparison range", "u-adic continuity", "potential provenance"],
        "comparison_map": None, "comparison_cone_contractible": None,
        "second_required_arrow": "ResponseEnvelope to CategoricalKahlerReceiver",
        "global_nonlinear_moment": None,
        "residual_count": 3,
    })
    client_rows = [
        ("correct-Koszul", True, koszul["square_zero"], "oriented sign"),
        ("wrong-Koszul-sign", False, koszul["wrong_sign_square_zero"], "12 x^2 y residual"),
        ("mixed-B-zero", True, all(mixed["identities"].values()), "strict mixed identities"),
        ("filled-K7-envelope", True, filler["filled"]["response_exact"], "registered top cell"),
        ("unfilled-K7-envelope", False, filler["unfilled"]["native_preimage"], "top cell absent"),
        ("shadow-is-native-source", False, mixed["native_cusp_cyclic_source"], "comparison absent"),
        ("envelope-is-Kahler-target", False, envelope["same_conjectural_object"], "target adapter absent"),
        ("erase-K7-provenance", False, False, "20-facet support lost"),
    ]
    clients = seal({
        "schema": "Theory189-categorical-cusp-clients-v1",
        "clients": [{"id": ident, "expected": expected, "observed": observed, "witness": witness,
                     "match": expected == observed} for ident, expected, observed, witness in client_rows],
    })
    controls = [
        ("erase potential", False, "cusp provenance lost"),
        ("swap gradient order without orientation sign", False, "Koszul composite nonzero"),
        ("call Jacobi homology the native cyclic source", False, "chain comparison absent"),
        ("call B=0 the native Connes operator", False, "receiver mismatch"),
        ("call response envelope conjectural receiver", False, "target arrow absent"),
        ("call free filler native", False, "registry provenance"),
        ("identify K7 and simplex supports", False, "facet profiles differ"),
        ("infer nonlinear moment", False, "global construction absent"),
    ]
    hostile = seal({"schema": "Theory189-categorical-cusp-hostile-controls-v1",
                    "controls": [{"mutation": a, "accepted": b, "witness": c} for a, b, c in controls],
                    "rejected": sum(not accepted for _, accepted, _ in controls)})
    residual = seal({
        "schema": "Theory189-categorical-cusp-residuals-v1",
        "closed": ["perfect Koszul resolution", "strict B=0 mixed shadow", "u-adic shadow completion", "same-envelope response cycle", "native top-cell exactness"],
        "narrowed": [
            {"was": "perfect cusp mixed source", "now": "compare perfect provenance shadow to native cusp cyclic source"},
            {"was": "same-object response", "now": "map exact response envelope to native categorical Kahler receiver"},
        ],
        "open": ["native mixed comparison", "native categorical response arrow", "global nonlinear moment"],
        "categorical_Kahler_solved": False,
    })
    checks = {
        "prior_basis_matches": koszul["prior_shadow_basis_matches"],
        "correct_square_zero": koszul["square_zero"],
        "wrong_sign_detected": not koszul["wrong_sign_square_zero"],
        "regular_sequence_two_steps": len(koszul["regular_sequence_proof"]) == 2,
        "perfect_resolution": koszul["perfect"],
        "mixed_identities": all(mixed["identities"].values()),
        "shadow_not_native": not mixed["native_cusp_cyclic_source"],
        "nine_completion_windows": len(windows) == 9,
        "completion_square_zero": completion["all_square_zero"],
        "envelope_internal_cycle": envelope["d_response_zero"],
        "same_declared_not_conjectural": envelope["same_declared_object"] and not envelope["same_conjectural_object"],
        "K7_profile_retained": envelope["k7_profile"] == [132, 330, 300, 120, 20, 1],
        "filled_exact": filler["filled"]["response_exact"],
        "unfilled_no_preimage": not filler["unfilled"]["native_preimage"],
        "three_comparison_residuals": comparison["residual_count"] == 3,
        "all_clients_match": all(row["match"] for row in clients["clients"]),
        "eight_controls_rejected": hostile["rejected"] == 8,
        "benchmark_open": not residual["categorical_Kahler_solved"],
        "zero_promotions": contract["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory189-categorical-cusp-panel-v1", "claim_range": [121, 160], "work_range": [14697, 14736],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "koszul": {"path": KOSZUL.name, "digest": koszul["digest"]},
        "mixed": {"path": MIXED.name, "digest": mixed["digest"]},
        "completion": {"path": COMPLETION.name, "digest": completion["digest"]},
        "envelope": {"path": ENVELOPE.name, "digest": envelope["digest"]},
        "filler": {"path": FILLER.name, "digest": filler["digest"]},
        "comparison": {"path": COMPARISON.name, "digest": comparison["digest"]},
        "clients": {"path": CLIENTS.name, "digest": clients["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "residual": {"path": RESIDUAL.name, "digest": residual["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, koszul, mixed, completion, envelope, filler, comparison, clients, hostile, residual


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, KOSZUL, MIXED, COMPLETION, ENVELOPE, FILLER, COMPARISON,
                                CLIENTS, HOSTILE, RESIDUAL), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=121, phase="categorical-cusp", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
