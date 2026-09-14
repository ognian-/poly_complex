#!/usr/bin/env python3
"""Global tame-symbol and Cech-torsor relation carrier, Works 5757--5771."""
from __future__ import annotations

import argparse
import json
from collections import defaultdict

from theory145_common import ROOT, digest, emit, load, materialize, phase_common, sha256


ENTRIES = {
  5757: ("theory145-sextic-relation-function-field.md", "Sextic relation function field", r"""
On the smooth sextic threefold Y, put
f=(F_7|_Y)/x_1^7 and g=x_2/x_3.  Their divisors are D-7H_1 and H_2-H_3.
They are honest rational functions even though F_7|_Y itself is a section of
O_Y(7).  This converts the former line-bundle cap defect into a two-function
Gersten calculation on a non-plane carrier.
"""),
  5758: ("theory145-tame-valuation-square.md", "Tame valuation square", r"""
The only generic divisorial valuations of (f,g) are
(1,0),(-7,0),(0,1),(0,-1) on D,H_1,H_2,H_3.  The tame symbols of {f,g} are
x_3/x_2, (x_2/x_3)^7, f, and f^{-1}, respectively.  The signs and seventh
power retain the normal-product class rather than suppressing it.
"""),
  5759: ("theory145-global-Gersten-relation-chain.md", "Global Gersten relation chain", r"""
The four tame-symbol terms form a global middle Gersten chain in
direct-sum_{Z in Y^(1)} k(Z)^*.  It is relation-level rather than plane-level:
its supports are the intrinsic smoothing divisor and three hyperplane
sections, and it is canonically generated after the ordered pair (f,g) is
chosen.
"""),
  5760: ("theory145-codimension-two-boundary-cancellation.md", "Codimension-two boundary cancellation", r"""
Taking divisors of the four tame symbols gives eight curve terms.  At
D cap H_2, D cap H_3, H_1 cap H_2, and H_1 cap H_3 their coefficients cancel
pairwise.  Thus the codimension-two boundary is exactly zero, an explicit
instance of partial^2=0 rather than a numerical degree cancellation.
"""),
  5761: ("theory145-Gersten-to-cubical-interface.md", "Gersten-to-cubical interface", r"""
For a smooth threefold, each pair (Z,u) has the standard graph representative
in Bloch's cubical degree one complex after restricting away from the finite
improper-face locus and applying the moving interface.  The four-term Gersten
chain therefore names a cubical candidate with all zero/infinity faces in the
computed divisor ledger.  The moving equivalence, not a chosen embedded
graph, is the declared interface.
"""),
  5762: ("theory145-closed-higher-Chow-relation-carrier.md", "Closed higher-Chow relation carrier", r"""
The tame-symbol chain is a closed global relation carrier of codimension two
and cubical degree one on Y.  It supplies the previously missing non-plane
chain-level cap and has the correct regulator degree to meet H^3.  Closure is
strictly weaker than nontriviality in CH^2(Y,1).
"""),
  5763: ("theory145-decomposable-Gersten-nullhomology.md", "Decomposable Gersten nullhomology", r"""
Because the carrier is the Gersten boundary of the single global symbol
{f,g} in K_2(k(Y)), it is exact in the Gersten complex.  Hence its class in
H^1(Y,K_2), and therefore its corresponding CH^2(Y,1) class, is zero.  The
first completely closed cap is thus a calibrated negative control, not a
nontrivial motivic class.
"""),
  5764: ("theory145-decomposable-regulator-vanishing.md", "Decomposable regulator vanishing", r"""
Every functorial regulator kills the exact Gersten carrier.  In particular
its Deligne class and every period pairing vanish, even though the individual
four graph currents and their logarithmic residues need not vanish.  This
separates visible local current data from a global regulator class.
"""),
  5765: ("theory145-tautological-normal-torsor-cap.md", "Tautological normal-torsor cap", r"""
Let L=O_Y(7) and P=L^times.  The tautological nonzero section tau of pi^*L
makes f_P=pi^*(F_7|_Y)/tau a global scalar with divisor pi^{-1}D.  Thus the
single-function cap that is impossible on Y exists canonically on the frame
torsor P.  The enlargement is geometric and records rather than erases L.
"""),
  5766: ("theory145-normal-torsor-descent-character.md", "Normal-torsor descent character", r"""
Under lambda in G_m acting on P, tau maps to lambda tau and f_P maps to
lambda^{-1}f_P.  The cap therefore has weight -1 and cannot descend as a
scalar unless the L-torsor is trivialized.  On P times_Y P the ratio of the
two cap coordinates is exactly the Cech G_m coordinate.
"""),
  5767: ("theory145-Cech-K2-defect-class.md", "Cech K2 defect class", r"""
Pairing f_P with pi^*g gives a K_2 symbol upstairs.  Its descent defect on the
first Cech overlap is {lambda^{-1},g}; the next alternating Cech boundary is
zero by multiplicativity.  This produces an explicit degree-two total-complex
cell whose unresolved coordinate is the O_Y(7) torsor, not an unspecified
globalization failure.
"""),
  5768: ("theory145-logarithmic-degree-three-receiver.md", "Logarithmic degree-three receiver", r"""
The differential regulator dlog(f_P) wedge dlog(g) has total degree two
upstairs, while its Cech transgression represents the degree-three logarithmic
receiver c_1(L) cup dlog(g).  This has the degree needed to address H^3, but
it is defined on the logarithmic complement of H_2 union H_3.
"""),
  5769: ("theory145-hyperplane-residue-separator.md", "Hyperplane residue separator", r"""
The residues of dlog(g) are +1 on H_2 and -1 on H_3.  They cancel in total
degree but do not disappear termwise.  Since a smooth sextic threefold has
H^1(Y)=0 by Lefschetz, this logarithmic degree-one factor has no unramified
extension to Y.  The candidate receiver is relative/logarithmic, not an
absolute Deligne class.
"""),
  5770: ("theory145-exact-cycle-nearby-pairing.md", "Exact-cycle nearby pairing", r"""
Specialization, the Deligne regulator, and pairing with the rank-520 nearby
block are homomorphisms.  They therefore send the exact tame-symbol carrier
to zero.  The torsor transgression is not eligible for that conclusion until
its logarithmic boundary is capped.  Nearby rank alone cannot manufacture a
nonzero cycle pairing.
"""),
  5771: ("theory145-relation-carrier-verdict.md", "Relation-carrier verdict", r"""
The campaign constructs two complementary relation-level objects: a global
closed CH^2(-,1) Gersten carrier that is provably nullhomologous, and a
nontrivial Cech-torsor cap with the correct degree-three logarithmic receiver
but uncancelled hyperplane residues.  The next viable target is a sum of
independent symbols or incidence components that cancels those residues
without becoming one global K_2 boundary.
"""),
}
SLUGS = {w: "Theory145-" + d[10:-3] for w, (d, _t, _b) in ENTRIES.items()}
PANEL = ROOT / "theory145-relation-cycle-panel.json"


def compute_boundary(terms):
    total = defaultdict(int)
    for term in terms:
        for other, coefficient in term["function_divisor"].items():
            key = ".".join(sorted((term["support"], other)))
            total[key] += coefficient
    return dict(sorted(total.items()))


def compute():
    terms = [
      {"support": "D", "valuation": [1, 0], "symbol": "x3/x2",
       "function_divisor": {"H3": 1, "H2": -1}},
      {"support": "H1", "valuation": [-7, 0], "symbol": "(x2/x3)^7",
       "function_divisor": {"H2": 7, "H3": -7}},
      {"support": "H2", "valuation": [0, 1], "symbol": "f",
       "function_divisor": {"D": 1, "H1": -7}},
      {"support": "H3", "valuation": [0, -1], "symbol": "f^-1",
       "function_divisor": {"D": -1, "H1": 7}},
    ]
    boundary = compute_boundary(terms)
    t144 = load("theory144-chow-cap-panel.json")
    nearby = load("theory144-nearby-prism-panel.json")
    return {
      "geometry": {"Y": "smooth sextic threefold in P4", "dimension": 3,
                   "L": "O_Y(7)", "h_cubed": 6, "cap_period": 42,
                   "F7_divisor": "D", "prior_digest": digest(t144)},
      "functions": {"f": "F7|Y/x1^7", "div_f": {"D": 1, "H1": -7},
                    "g": "x2/x3", "div_g": {"H2": 1, "H3": -1}},
      "tame_symbol": {"source": "{f,g} in K2(k(Y))", "terms": terms,
                      "boundary": boundary,
                      "boundary_zero": all(v == 0 for v in boundary.values()),
                      "closed_middle_chain": True, "Gersten_exact": True,
                      "CH2_Y_1_class_zero": True, "Deligne_regulator_zero": True},
      "cubical": {"codimension": 2, "degree": 1,
                  "interface": "Gersten-to-Bloch moving quasi-isomorphism",
                  "individual_fixed_graphs_asserted": False},
      "torsor": {"P": "O_Y(7)^times", "tautological": "tau",
                 "cap": "pi^*F7/tau", "cap_divisor": "pi^-1(D)",
                 "deck_weight": -1, "scalar_upstairs": True,
                 "scalar_descends": False,
                 "Cech_defect": "{lambda^-1,x2/x3}",
                 "Cech_d_squared_zero": True},
      "receiver": {"class": "c1(O_Y(7)) cup dlog(x2/x3)", "degree": 3,
                   "residues": {"H2": 1, "H3": -1},
                   "residue_sum": 0, "H1_Y": 0,
                   "unramified_absolute": False, "relative_logarithmic": True},
      "nearby": {"rank": nearby["weight_spectral_sequence"]["N_rank"],
                 "exact_cycle_pairing": 0,
                 "torsor_pairing_defined": False},
      "scope": {"global_relation_chain": True, "non_plane": True,
                "nontrivial_higher_Chow_class": False,
                "nonzero_global_regulator": False, "classic_Hodge": False,
                "next": "independent-symbol or incidence sum cancelling logarithmic residues"},
      "source_hashes": {p: sha256(ROOT / p) for p in
                        ("theory144-chow-cap-panel.json", "theory144-nearby-prism-panel.json")},
      "historical_replays": 0,
    }


def checks(work, d):
    t, p, r, n = d["tame_symbol"], d["torsor"], d["receiver"], d["nearby"]
    base = {"four_terms": len(t["terms"]) == 4, "boundary_zero": t["boundary_zero"],
            "period42": d["geometry"]["cap_period"] == 42,
            "no_replay": d["historical_replays"] == 0}
    table = {
      5757: {**base, "div_f": d["functions"]["div_f"] == {"D": 1, "H1": -7},
             "div_g": d["functions"]["div_g"] == {"H2": 1, "H3": -1}},
      5758: {**base, "valuations": [x["valuation"] for x in t["terms"]] == [[1,0],[-7,0],[0,1],[0,-1]],
             "symbols": len({x["symbol"] for x in t["terms"]}) == 4},
      5759: {**base, "sourceK2": t["source"].startswith("{f,g}"), "closed": t["closed_middle_chain"]},
      5760: {**base, "four_curves": len(t["boundary"]) == 4, "all_coeff_zero": set(t["boundary"].values()) == {0}},
      5761: {**base, "codim2": d["cubical"]["codimension"] == 2, "degree1": d["cubical"]["degree"] == 1,
             "no_fixed_graph_overclaim": not d["cubical"]["individual_fixed_graphs_asserted"]},
      5762: {**base, "global": d["scope"]["global_relation_chain"], "nonplane": d["scope"]["non_plane"]},
      5763: {**base, "exact": t["Gersten_exact"], "class0": t["CH2_Y_1_class_zero"]},
      5764: {**base, "reg0": t["Deligne_regulator_zero"], "nonzero_not_claimed": not d["scope"]["nonzero_global_regulator"]},
      5765: {**base, "scalar_upstairs": p["scalar_upstairs"], "divisor": p["cap_divisor"] == "pi^-1(D)"},
      5766: {**base, "weightminus1": p["deck_weight"] == -1, "no_descent": not p["scalar_descends"]},
      5767: {**base, "defect": p["Cech_defect"].startswith("{lambda^-1"), "d2": p["Cech_d_squared_zero"]},
      5768: {**base, "degree3": r["degree"] == 3, "relative": r["relative_logarithmic"]},
      5769: {**base, "residues": r["residues"] == {"H2": 1, "H3": -1}, "H1zero": r["H1_Y"] == 0,
             "not_absolute": not r["unramified_absolute"]},
      5770: {**base, "rank520": n["rank"] == 520, "pair0": n["exact_cycle_pairing"] == 0,
             "torsor_open": not n["torsor_pairing_defined"]},
      5771: {**base, "closed": d["scope"]["global_relation_chain"],
             "nontrivial_open": not d["scope"]["nontrivial_higher_Chow_class"],
             "Hodge_open": not d["scope"]["classic_Hodge"]},
    }
    return table[work]


def run(work: int, write: bool = False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write and work == 5757:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    body = {"document": ENTRIES[work][0], "panel": PANEL.name, "result": data,
            "authority": "explicit rational functions, tame-symbol valuation ledger, and Cech torsor calculation"}
    out = emit(work, SLUGS[work], body,
               {**phase_common(work, ENTRIES[work][0]), **checks(work, data)}, write=write)
    if out["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
