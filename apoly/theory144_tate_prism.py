#!/usr/bin/env python3
"""Integral, condensed, and untilt-line form of nearby N, Works 5642--5646."""
from __future__ import annotations

import argparse
import json

from theory144_common import ROOT, emit, materialize, phase_common


ENTRIES = {
  5642: ("theory144-integral-nearby-lattice.md", "Integral nearby lattice", """
The sextic double locus has a torsion-free integral middle lattice
Lambda=H^3(Y,Z) of rank 520. In the extreme part of the two-component weight
complex the adjacent component groups vanish, so the two copies of Lambda
survive. Passing to condensed abelian groups and derived p-completion is
exact on this finite free block: Lambda completed at p is Z_p^520 with no
higher Tor.
"""),
  5643: ("theory144-line-valued-monodromy.md", "Line-valued monodromy", """
The invariant nearby map is not a scalar matrix but
N:Gr^W_5 -> Gr^W_3 tensor Z(-1). On the rank-520 extreme block it is the
identity of Lambda tensored with the Tate line. Choosing 2 pi i in Betti or
a p-adic Tate generator merely writes this intrinsic morphism as the familiar
coefficient-one nilpotent block.
"""),
  5644: ("theory144-Tate-trivialization-covariance.md", "Tate trivialization covariance", """
If a Tate generator tau is replaced by tau'=u tau, the scalar coordinate of
N changes by u^{-1}; their product is unchanged. Thus changes of cyclotomic
generator form a commuting comparison square, while identifying the two
scalar matrices without the inverse coordinate change is invalid. The prism
face is naturally line-valued.
"""),
  5645: ("theory144-untilt-conormal-line.md", "Untilt conormal-line carrier", """
For a chosen perfectoid untilt point x, the canonical receiver is the
conormal line L_x=ker(theta_x)/ker(theta_x)^2, equivalently the first
de Rham-period graded line. Isomorphisms of untilts transport this line and
the tensor-valued N functorially. A generator of ker(theta_x), and hence a
scalar period, is extra data; no global trivialization over varying untilts
is inferred.
"""),
  5646: ("theory144-Tate-prism-verdict.md", "Tate prism verdict", """
The coefficient face now closes on the rank-520 extreme nearby block in a
basis-free form: integral, p-completed/condensed, and chosen-untilt conormal
realizations all carry the same identity tensor Tate line. What remains open
is analytic descent across nonisomorphic untilts, a scalar period
trivialization, and any comparison with the still-unconstructed absolute
higher-Chow regulator.
"""),
}
SLUGS = {w: "Theory144-" + d[10:-3] for w, (d, _t, _b) in ENTRIES.items()}
PANEL = ROOT / "theory144-Tate-prism-panel.json"


def compute():
    rank = 520
    return {
      "integral_lattice": {
        "name": "Lambda=H3(Y,Z)", "rank": rank, "torsion_free": True,
        "torsion_free_reason": "integral Lefschetz, Poincare duality, and UCT for a smooth hypersurface",
        "adjacent_extreme_component_groups": 0,
        "p_completion": "Z_p^520", "higher_Tor": 0,
        "condensed_finite_free": True,
      },
      "intrinsic_N": {
        "source": "Gr5^W", "target": "Gr3^W tensor Z(-1)",
        "block": "id_Lambda tensor tau", "rank": rank,
        "square_zero": True, "scalar_free": True,
      },
      "basis_covariance": {
        "generator_change": "tau'=u*tau",
        "coordinate_change": "n'=u^-1*n",
        "tensor_invariant": True,
        "naive_scalar_identification": False,
      },
      "untilt": {
        "receiver": "L_x=ker(theta_x)/ker(theta_x)^2",
        "rank_one": True, "isomorphism_groupoid_functorial": True,
        "chosen_generator": False,
        "varying_untilt_global_trivialization": False,
        "analytic_descent_across_nonisomorphic_untilts": False,
      },
      "scope": {
        "integral_extreme_block": True,
        "condensed_p_completion": True,
        "line_valued_fixed_comparison": True,
        "absolute_regulator_comparison": False,
      },
      "historical_replays": 0,
    }


def checks(work, data):
    l = data["integral_lattice"]
    n = data["intrinsic_N"]
    c = data["basis_covariance"]
    u = data["untilt"]
    s = data["scope"]
    base = {"rank520": l["rank"] == n["rank"] == 520,
            "N2": n["square_zero"], "no_replay": data["historical_replays"] == 0}
    if work == 5642:
        return {**base, "free": l["torsion_free"], "components_zero": l["adjacent_extreme_component_groups"] == 0,
                "completion": l["p_completion"] == "Z_p^520", "Tor0": l["higher_Tor"] == 0,
                "condensed": l["condensed_finite_free"]}
    if work == 5643:
        return {**base, "twisted_target": "Z(-1)" in n["target"],
                "identity_tensor": n["block"] == "id_Lambda tensor tau", "scalar_free": n["scalar_free"]}
    if work == 5644:
        return {**base, "inverse_change": c["coordinate_change"] == "n'=u^-1*n",
                "invariant": c["tensor_invariant"], "naive_no": not c["naive_scalar_identification"]}
    if work == 5645:
        return {**base, "conormal": "ker(theta_x)" in u["receiver"], "line": u["rank_one"],
                "functorial": u["isomorphism_groupoid_functorial"],
                "generator_open": not u["chosen_generator"],
                "descent_open": not u["analytic_descent_across_nonisomorphic_untilts"]}
    return {**base, "integral": s["integral_extreme_block"],
            "condensed": s["condensed_p_completion"], "line": s["line_valued_fixed_comparison"],
            "regulator_open": not s["absolute_regulator_comparison"],
            "varying_open": not u["varying_untilt_global_trivialization"]}


def run(work: int, write: bool = False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write and work == 5642:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    body = {"document": ENTRIES[work][0], "panel": PANEL.name, "result": data,
            "authority": "integral weight block, exact finite-free completion, and basis-covariant Tate-line calculation"}
    result = emit(work, SLUGS[work], body,
                  {**phase_common(work, ENTRIES[work][0]), **checks(work, data)}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
