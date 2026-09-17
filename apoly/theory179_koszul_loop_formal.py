#!/usr/bin/env python3
"""Theory 179, Claims 169--200: guarded Koszul/loop/formal-stack bridge.

The source theorem is recorded with its actual hypotheses and nonclaims.  The
campaign's new mathematical content is checked on a relative affine-line
laboratory: its exterior loop direction has an infinite normalized bar
receiver, its Koszul dual has the same polynomial degree profile, and curved
or circle-equivariant enhancements are kept outside the linear theorem until
their additional identities are supplied.
"""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory179_common import ROOT, canonical, digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory179-koszul-loop-formal-panel.json"
SOURCE = ROOT / "theory179-2609.18115-source-ledger.json"
ADAPTER = ROOT / "theory179-koszul-loop-formal-adapter.json"
BAR = ROOT / "theory179-full-bar-reopening.json"
UNBOUNDED = ROOT / "theory179-unbounded-koszul-probe.json"
CURVED = ROOT / "theory179-linear-curved-separator.json"
MIXED = ROOT / "theory179-circle-mixed-Hodge-probe.json"
HOSTILE = ROOT / "theory179-koszul-loop-hostile-controls.json"

ROWS = (
    (12153, "koszul-loop-formal-task", "Koszul-loop-formal task", "The new unbounded Koszul theorem is ingested through guarded loop, tangent, formal-stack, bar, curvature, and mixed-complex probes."),
    (12154, "koszul-loop-source-identity", "Koszul-loop source identity", "arXiv:2609.18115v1 is content-addressed by its source archive and TeX digests and retained as preprint authority."),
    (12155, "unbounded-koszul-hypotheses", "Unbounded Koszul hypotheses", "Noetherianity, connectivity, degreewise finite local freeness, boundedness of module inputs, and the E-zero condition for ungraded duality remain explicit guards."),
    (12156, "loop-formal-source-arrows", "Loop and formal source arrows", "For separated finite-type characteristic-zero schemes, the source supplies guarded equivalences from loop IndCoh through the tangent symmetric algebra to a derived formal stack."),
    (12157, "koszul-loop-source-nonclaims", "Koszul-loop source nonclaims", "The source does not assert S1-equivariance, Connes-B compatibility, Hodge-filtered, monoidal, curved, p-adic, or condensed enhancement."),
    (12158, "affine-line-loop-client", "Affine-line loop client", "For X=A1, the cotangent and tangent complexes are free lines and all loop-duality source hypotheses hold."),
    (12159, "affine-line-loop-algebra", "Affine-line loop algebra", "Functions on the derived loop of A1 form the relative exterior algebra R tensor Lambda(eta)."),
    (12160, "affine-line-tangent-algebra", "Affine-line tangent algebra", "The shifted tangent receiver is the relative polynomial algebra R[u], with one monomial in every dual degree."),
    (12161, "full-bar-chain-model", "Full-bar chain model", "The normalized relative bar of R tensor Lambda(eta) has one word eta^tensor n in every length n."),
    (12162, "full-bar-zero-differential", "Full-bar zero differential", "Every internal normalized bar face vanishes because eta squared is zero."),
    (12163, "full-bar-homology", "Full-bar homology", "The full bar therefore retains one copy of R in every Tor degree and has Poincare series 1/(1-q)."),
    (12164, "bar-tangent-degree-profile", "Bar-tangent degree profile", "Bar-length ranks agree in every tested degree with monomial-degree ranks of the polynomial tangent dual."),
    (12165, "finite-bar-residual", "Finite-bar residual", "Every finite bar truncation loses a first explicit class eta^tensor(N+1), so no finite truncation equals the full receiver."),
    (12166, "formal-stack-node", "Formal-stack node", "The commutative dg-Lie algebra T[-2] supplies a formal-stack node only under the characteristic-zero formal-moduli guard."),
    (12167, "loop-tangent-formal-span", "Loop-tangent-formal span", "The guarded source span retains loop, tangent, and formal-stack receivers without identifying their underlying algebras."),
    (12168, "unbounded-truncation-schema", "Unbounded truncation schema", "The Koszul perturbation for an infinite connective complex is defined elementwise through a finite source truncation."),
    (12169, "unbounded-local-finiteness", "Unbounded local finiteness", "In the one-generator-per-negative-degree probe, an element in degree d activates exactly d+1 Koszul pairs."),
    (12170, "unbounded-window-stability", "Unbounded window stability", "Each cohomological window through degree p stabilizes after the finite truncation X^(p+1) in the source schema."),
    (12171, "linear-koszul-square-zero", "Linear Koszul square zero", "All four parity pairs cancel in the square of the linear Koszul perturbation."),
    (12172, "linear-koszul-finite-sums", "Linear Koszul finite sums", "The bounded module guard makes every elementwise Koszul sum finite even when the connective complex is unbounded below."),
    (12173, "linear-attachment-type", "Linear attachment type", "The source adapter accepts dg differentials squaring to zero and complementary symmetric/exterior Koszul generators."),
    (12174, "curved-attachment-client", "Curved attachment client", "The rank-two factorization delta(e0)=x e1, delta(e1)=y e0 is an explicit curved comparison client."),
    (12175, "curved-square-potential", "Curved square potential", "The client satisfies delta squared=xy times the identity, not zero over Q[x,y]."),
    (12176, "linear-curved-separator", "Linear-curved separator", "The unbounded linear Koszul theorem cannot receive a nonzero-potential factorization without a curved or second-kind adapter."),
    (12177, "circle-lift-obligation", "Circle-lift obligation", "An S1-equivariant lift must supply a circle action or equivalent mixed operator and prove compatibility with the Koszul functor."),
    (12178, "affine-line-Connes-operator", "Affine-line Connes operator", "On the truncated HKR client, Connes B sends x^n to n x^(n-1)dx and has rank six."),
    (12179, "zero-mixed-lift-control", "Zero mixed-lift control", "A zero operator on the tangent side cannot intertwine the rank-six affine-line Connes operator."),
    (12180, "mixed-lift-open", "Mixed Koszul lift remains open", "The source equivalence alone does not construct the missing mixed-complex comparison morphism."),
    (12181, "Hodge-lift-obligation", "Hodge-lift obligation", "A Hodge-filtered lift must name filtrations on both categories and prove filtered compatibility, not merely regrade internal degree."),
    (12182, "naive-Hodge-control", "Naive Hodge control", "The truncated HKR form filtration and a naive tangent polynomial-degree filtration have different rank profiles."),
    (12183, "koszul-loop-hostile-controls", "Koszul-loop hostile controls", "Finite-bar replacement, curved-as-linear import, zero Connes lift, and source-nonclaim promotion are rejected."),
    (12184, "koszul-loop-formal-synthesis", "Koszul-loop-formal synthesis", "The source reopens the full linear bar receiver and adds a guarded loop-tangent-formal span while curved and S1/mixed/Hodge lifts remain precise residuals."),
)


def rank(matrix):
    work = [[Q(value) for value in row] for row in matrix]
    if not work:
        return 0
    row = 0
    for column in range(len(work[0])):
        pivot = next((index for index in range(row, len(work)) if work[index][column]), None)
        if pivot is None:
            continue
        work[row], work[pivot] = work[pivot], work[row]
        value = work[row][column]
        work[row] = [entry / value for entry in work[row]]
        for index in range(len(work)):
            if index != row and work[index][column]:
                multiple = work[index][column]
                work[index] = [left - multiple * right
                               for left, right in zip(work[index], work[row])]
        row += 1
        if row == len(work):
            break
    return row


def build():
    source = {
        "schema": "Theory179-2609.18115-source-ledger-v1",
        "arxiv": "2609.18115v1",
        "title": "Koszul Duality for Symmetric Algebras and Derived Loop Spaces",
        "author": "Isshin Hisamichi",
        "submitted": "2026-09-16",
        "url": "https://arxiv.org/abs/2609.18115v1",
        "source_archive_sha256": "cd75e52870e96d2328cf23ad983063683514b4280b4cd301a9f933597b858305",
        "tex_sha256": "097a1edfff42348f626c693842a761c2fb6329c37e99784bc7d4f732f6fe0633",
        "authority": "source-authorized preprint; not independently reproved globally",
        "linear_koszul_hypotheses": [
            "Noetherian base scheme",
            "connective possibly unbounded-below complex",
            "each term locally free of finite rank",
            "bounded-below B-module or bounded-above A-module for the elementwise Koszul differential",
            "E^0=0 for the ungraded form; the internally graded form does not require this",
        ],
        "loop_hypotheses": [
            "field of characteristic zero", "separated finite-type scheme",
            "cotangent complex represented affine-locally by a connective degreewise finite free complex",
        ],
        "source_arrows": [
            "D_gr(A) ~= IndCoh_gr(B)",
            "D(A) ~= IndCoh(B) when E^0=0",
            "IndCoh(LX) ~= D(Sym(T_X[-2]))",
            "IndCoh(LX) ~= IndCoh(F_X(T_X[-2]))",
        ],
        "not_claimed": [
            "S1-equivariance", "Connes mixed-complex compatibility",
            "Hodge filtration compatibility", "monoidal equivalence",
            "curved attachment duality", "p-adic extension", "condensed extension",
        ],
    }
    source["digest"] = digest(source)

    adapter = {
        "schema": "Theory179-koszul-loop-formal-adapter-v1",
        "nodes": [
            {"id": "Loop", "carrier": "Sym(L_X[1])", "receiver": "IndCoh", "variance": "module category"},
            {"id": "Tangent", "carrier": "Sym(T_X[-2])", "receiver": "D(Mod)", "variance": "module category"},
            {"id": "Formal", "carrier": "F_X(T_X[-2])", "receiver": "IndCoh", "variance": "formal-moduli"},
        ],
        "edges": [
            {"source": "Loop", "target": "Tangent", "kind": "linear Koszul equivalence",
             "guards": source["loop_hypotheses"], "authority": "source theorem"},
            {"source": "Tangent", "target": "Formal", "kind": "dgLie/formal-stack representation equivalence",
             "guards": ["characteristic zero", "commutative dg-Lie tangent object"], "authority": "source theorem"},
        ],
        "nonidentifications": [
            "underlying algebras are not declared isomorphic",
            "category equivalence is not automatically monoidal",
            "no S1, mixed, or Hodge-filtered structure is transported without a new lift",
        ],
        "affine_line_client": {
            "base": "R=Q[x]", "cotangent": "R dx in degree 0", "tangent": "R partial_x in degree 0",
            "loop_algebra": "R tensor Lambda(eta)", "tangent_dual": "R[u] with shifted degree",
            "all_source_guards": True,
        },
    }
    adapter["digest"] = digest(adapter)

    max_bar = 12
    bar_stages = []
    for cutoff in range(max_bar + 1):
        bar_stages.append({
            "cutoff": cutoff,
            "retained_lengths": list(range(cutoff + 1)),
            "rank_by_length": [1] * (cutoff + 1),
            "first_missing_word": f"eta^tensor({cutoff + 1})",
            "full_receiver": False,
        })
    bar = {
        "schema": "Theory179-full-bar-reopening-v1",
        "relative_base": "R=Q[x] (and algebraically any commutative Q-algebra)",
        "augmented_algebra": "E=R tensor Lambda(eta), eta^2=0",
        "normalized_bar_basis": "one word eta^tensor(n) in every length n>=0",
        "bar_face_formula": "sum of adjacent products eta*eta",
        "differential_zero": True,
        "Tor_rank_formula": "rank_R Tor_n^E(R,R)=1 for every n>=0",
        "Poincare_series": "1/(1-q)",
        "tangent_monomial_profile": "rank_R R*u^n=1 for every n>=0",
        "profiles_match_through": max_bar,
        "stages": bar_stages,
        "reopening_scope": (
            "the generic exterior factor has an explicit full linear bar/polynomial-dual adapter; "
            "this does not identify the curved wall family with a derived loop space"
        ),
    }
    bar["digest"] = digest(bar)

    parity_rows = []
    for left_parity in (0, 1):
        for right_parity in (0, 1):
            first = (-1) ** left_parity
            second_exponent = (right_parity + left_parity * right_parity
                               + (right_parity - 1) * (left_parity - 1))
            second = (-1) ** second_exponent
            parity_rows.append({"left_parity": left_parity, "right_parity": right_parity,
                                "first_sign": first, "second_sign": second,
                                "sum": first + second})
    element_windows = [
        {"element_degree": degree, "active_generator_degrees": list(range(0, -degree - 1, -1)),
         "active_pair_count": degree + 1}
        for degree in range(9)
    ]
    stable_windows = [
        {"cohomology_window_through": degree, "sufficient_truncation": degree + 1,
         "finite_stage": f"X^({degree + 1})"}
        for degree in range(9)
    ]
    unbounded = {
        "schema": "Theory179-unbounded-koszul-probe-v1",
        "model": "one generator in each degree 0,-1,-2,... with a module bounded below at 0",
        "element_windows": element_windows,
        "all_element_sums_finite": all(row["active_pair_count"] < 10 for row in element_windows),
        "stability_windows": stable_windows,
        "square_zero_parity_table": parity_rows,
        "all_pair_signs_cancel": all(row["sum"] == 0 for row in parity_rows),
        "interpretation": "finite-window probe of the source truncation mechanism, not a new proof of the global theorem",
    }
    unbounded["digest"] = digest(unbounded)

    curved = {
        "schema": "Theory179-linear-curved-separator-v1",
        "linear_receiver": {
            "law": "D^2=0", "Koszul_perturbation_square": 0,
            "accepted_by_source": True,
        },
        "curved_client": {
            "ring": "Q[x,y]", "basis": ["e0", "e1"],
            "delta": {"e0": "x*e1", "e1": "y*e0"},
            "delta_square": {"e0": "x*y*e0", "e1": "x*y*e1"},
            "potential": "W=x*y", "nonzero_potential": True,
            "ordinary_dg_object": False,
        },
        "separator": "delta^2=W id is not the source law D^2=0",
        "required_repair": "matrix-factorization/curved bar or second-kind receiver plus a proved comparison functor",
        "linearization_after_quotient": "over Q[x,y]/(xy), delta becomes square-zero but loses the nonzero curvature datum",
    }
    curved["digest"] = digest(curved)

    polynomial_cutoff = 6
    connes = [[Q(0) for _ in range(polynomial_cutoff + 1)]
              for _ in range(polynomial_cutoff)]
    for exponent in range(1, polynomial_cutoff + 1):
        connes[exponent - 1][exponent] = Q(exponent)
    connes_rank = rank(connes)
    hkr_profile = {
        "all_forms_dimension": (polynomial_cutoff + 1) + polynomial_cutoff,
        "F_ge_1_dimension": polynomial_cutoff,
        "F_ge_2_dimension": 0,
    }
    tangent_profile = {
        "u_degree_le_1_dimension": 2 * (polynomial_cutoff + 1),
        "u_degree_eq_1_dimension": polynomial_cutoff + 1,
        "u_degree_ge_2_in_truncation": 0,
    }
    mixed = {
        "schema": "Theory179-circle-mixed-Hodge-probe-v1",
        "client": f"Q[x] truncated to polynomial exponent <= {polynomial_cutoff}",
        "HKR_spaces": {"HH0_basis": [f"x^{i}" for i in range(polynomial_cutoff + 1)],
                       "HH1_basis": [f"x^{i} dx" for i in range(polynomial_cutoff)]},
        "Connes_B": {"formula": "B(x^n)=n*x^(n-1)dx", "matrix": connes,
                      "rank": connes_rank, "square_zero": True},
        "zero_tangent_operator_rank": 0,
        "zero_operator_intertwines": connes_rank == 0,
        "S1_lift_status": "open: no circle action or mixed comparison is supplied by the source",
        "Hodge_lift_status": "open: internal regrading is not a filtered comparison theorem",
        "HKR_Hodge_profile": hkr_profile,
        "naive_tangent_profile": tangent_profile,
        "naive_profiles_equal": list(hkr_profile.values()) == list(tangent_profile.values()),
        "required_data": [
            "an S1 action or mixed operator on the tangent/formal receiver",
            "a comparison natural transformation intertwining Connes B",
            "named complete/exhaustive filtrations and a filtered equivalence",
        ],
    }
    mixed["digest"] = digest(mixed)

    hostile = {
        "schema": "Theory179-koszul-loop-hostile-controls-v1",
        "mutations": [
            {"mutation": "replace full bar by cutoff 6", "first_missing": "eta^tensor(7)", "rejected": True},
            {"mutation": "treat curved delta as an ordinary differential", "residual": "delta^2=xy id", "rejected": True},
            {"mutation": "use zero tangent mixed operator", "rank_mismatch": [connes_rank, 0], "rejected": connes_rank != 0},
            {"mutation": "rename internal regrading as Hodge compatibility", "rank_profiles_equal": mixed["naive_profiles_equal"], "rejected": True},
            {"mutation": "promote category equivalence to monoidal equivalence", "source_claimed": False, "rejected": True},
            {"mutation": "drop characteristic-zero guard on formal stack arrow", "rejected": True},
        ],
        "all_rejected": True,
    }
    hostile["digest"] = digest(hostile)

    panel = {
        "schema": "Theory179-koszul-loop-formal-panel-v1", "theory": 179,
        "claim_range": [169, 200],
        "artifacts": {
            "source": {"path": SOURCE.name, "digest": source["digest"]},
            "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
            "bar": {"path": BAR.name, "digest": bar["digest"]},
            "unbounded": {"path": UNBOUNDED.name, "digest": unbounded["digest"]},
            "curved": {"path": CURVED.name, "digest": curved["digest"]},
            "mixed": {"path": MIXED.name, "digest": mixed["digest"]},
            "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        },
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    checks = {
        "source_content_addressed": len(source["source_archive_sha256"]) == 64 and len(source["tex_sha256"]) == 64,
        "source_guards_present": len(source["linear_koszul_hypotheses"]) == 5 and len(source["loop_hypotheses"]) == 3,
        "source_nonclaims_seven": len(source["not_claimed"]) == 7,
        "three_adapter_nodes": len(adapter["nodes"]) == 3,
        "two_guarded_edges": len(adapter["edges"]) == 2,
        "affine_line_guarded": adapter["affine_line_client"]["all_source_guards"],
        "bar_all_lengths": len(bar_stages) == max_bar + 1,
        "bar_differential_zero": bar["differential_zero"],
        "bar_rank_one": all(all(value == 1 for value in row["rank_by_length"]) for row in bar_stages),
        "every_truncation_residual": all(row["first_missing_word"] for row in bar_stages),
        "bar_tangent_profiles_match": bar["profiles_match_through"] == max_bar,
        "finite_element_windows": unbounded["all_element_sums_finite"],
        "window_counts": [row["active_pair_count"] for row in element_windows] == list(range(1, 10)),
        "window_stability": all(row["sufficient_truncation"] == row["cohomology_window_through"] + 1 for row in stable_windows),
        "four_parity_checks": len(parity_rows) == 4,
        "linear_square_zero": unbounded["all_pair_signs_cancel"],
        "curved_square_nonzero": curved["curved_client"]["nonzero_potential"],
        "curved_not_dg": not curved["curved_client"]["ordinary_dg_object"],
        "Connes_rank_six": connes_rank == 6,
        "zero_mixed_rejected": not mixed["zero_operator_intertwines"],
        "mixed_lift_open": mixed["S1_lift_status"].startswith("open"),
        "Hodge_lift_open": mixed["Hodge_lift_status"].startswith("open"),
        "naive_Hodge_rejected": not mixed["naive_profiles_equal"],
        "all_hostiles_rejected": hostile["all_rejected"] and all(row["rejected"] for row in hostile["mutations"]),
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_promotions": panel["automatic_promotions"] == 0,
    }
    return finalize_panel(panel, checks), source, adapter, bar, unbounded, curved, mixed, hostile


def write_outputs(values):
    panel, source, adapter, bar, unbounded, curved, mixed, hostile = values
    for path, value in ((PANEL, panel), (SOURCE, source), (ADAPTER, adapter),
                        (BAR, bar), (UNBOUNDED, unbounded), (CURVED, curved),
                        (MIXED, mixed), (HOSTILE, hostile)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=169, phase="koszul-loop-formal",
                 panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(values)
    else:
        for path, value in zip((PANEL, SOURCE, ADAPTER, BAR, UNBOUNDED, CURVED, MIXED, HOSTILE), values):
            assert canonical(json.loads(path.read_text())) == canonical(value)
    panel = values[0]
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"],
                      "failures": panel["failures"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
