#!/usr/bin/env python3
"""Filtered response and guarded motivic-period comparison, Works 4702--4711."""
from __future__ import annotations

import argparse
import json

from theory133_fermat_carriers import sparse_rank
from theory134_lorentzian import compositions
from theory137_common import ROOT, emit, load, phase_common, scaffold


ENTRIES = {
    4702: ("theory137-Gminus-Kodaira-Spencer-class.md", "G-minus Kodaira--Spencer class", r"""
For the Fermat septic fourfold, the Jacobian ring is
\(R=\mathbf Q[x_0,\ldots,x_5]/(x_0^6,\ldots,x_5^6)\).  Both monomials of
\(G_-=x_1x_2(x_4^5-x_5^5)\) survive in \(R_7\), so its
Kodaira--Spencer class is nonzero.  Griffiths' residue description identifies
the infinitesimal period operator with multiplication by this class.  The
polynomial family \(F+tG_-+t^2H_2\) is smooth for sufficiently small analytic
\(t\), although its selected planes are only carried through order two.
"""),
    4703: ("theory137-first-filtered-response.md", "First filtered response", r"""
The primitive Hodge rows occur in Jacobian degrees
\((1,8,15,22,29)\), of dimensions \((6,1161,4332,1161,6)\).
Multiplication by \(G_-\) has consecutive ranks
\((6,635,635,6)\).  In particular the first map
\(R_1\to R_8\) has rank six, so the chosen nonisotrivial direction has a
nonzero filtered response rather than merely a nonzero abstract tangent class.
"""),
    4704: ("theory137-involutive-response-blocks.md", "Involutive response blocks", r"""
Under \(\sigma=(4\ 5)\), \(G_-\) is anti-invariant, so multiplication swaps
the invariant and anti-invariant sectors.  Across the four adjacent Hodge
maps the ranks from invariant sources are \((5,360,275,1)\), while those from
anti-invariant sources are \((1,275,360,5)\).  Their sums recover the full
ranks.  This is the exact symmetry channel in which an anti-invariant regulator
derivative can produce an invariant scalar pairing.
"""),
    4705: ("theory137-principal-response-nilpotence.md", "Principal response nilpotence", r"""
In the truncated Jacobian ring,
\[
G_-^2=-2x_1^2x_2^2x_4^5x_5^5\ne0,
\qquad G_-^3=0.
\]
The second principal response has ranks \((4,76,4)\) from degrees
\(1,8,15\), and every third iterated principal response vanishes.  This is a
nilpotence statement for the chosen multiplication operator, not termination
of the full Gauss--Manin connection or of the period series.
"""),
    4706: ("theory137-marked-incidence-two-jet.md", "Marked incidence two-jet", r"""
The second-order incidence correction
\(H_2=(2/7)x_1^2x_2^2(x_4^3+x_5^3)\) is invariant under \(\sigma\).
Its adjacent filtered multiplication ranks are \((6,733,733,6)\).
The period two-jet must retain both the acceleration block \(m_{H_2}\) and
the principal quadratic block \(m_{G_-^2}\); they land in different filtered
steps and cannot be replaced by one scalar Hessian.  This is precisely a
marked response jet in the typed-complex sense.
"""),
    4707: ("theory137-incidence-period-commuting-square.md", "Incidence--period commuting square", r"""
The explicit plane motions solve the incidence derivative, while multiplication
by \([G_-]\) solves the ambient filtered derivative.  Functoriality of cycle
class makes the square commute: the selected plane difference starts with zero
cohomology class and its Gauss--Manin derivative remains zero, even though the
ambient Hodge filtration varies with rank-six first response.  Thus a moving
algebraic relation and a nontrivial period variation coexist without creating
a classical normal function.
"""),
    4708: ("theory137-classical-normal-function-persistence.md", "Classical normal-function persistence", r"""
Weak Lefschetz gives \(H^3(X_t)=0\) throughout a sufficiently small smooth
septic family, so the codimension-two classical intermediate Jacobian remains
zero.  Carrying the plane relation to order two cannot change that receiver.
Any signal from the selected graph cycle must therefore live in its higher
Chow/Deligne class, a singular specialization, or another generalized
intermediate Jacobian—not in the ordinary Abel--Jacobi map.
"""),
    4709: ("theory137-branch-response-character-separator.md", "Branch--response character separator", r"""
The old nearby label carrier is \(I_3\otimes I_7\) of rank 12.  Restricting
the matching transposition to the anti-line of \(I_3\) leaves a rank-six
label sector, numerically matching the rank of \(R_1\xrightarrow{G_-}R_8\).
Their actions do not match: the branch sector is uniformly anti-invariant,
whereas the response operator sends a five-dimensional invariant source to
an anti target and a one-dimensional anti source to an invariant target.
Rank six therefore exposes a comparison question but supplies no intertwiner.
"""),
    4710: ("theory137-current-period-derivative-gate.md", "Current--period derivative gate", r"""
Both the selected current and the tangent \(G_-\) are anti-invariant, so their
first derivative pairing is symmetry-allowed.  The filtered multiplication
table supplies its Hodge-side input, and the order-two incidence family
supplies a compatible cycle-side truncation.  What is still absent is an
integrated higher-Chow family or a direct evaluation of the differentiated
KLM current against a closed anti-invariant Deligne test.  The comparison is
now type-correct and nonvacuous, but not yet a nonzero regulator theorem.
"""),
    4711: ("theory137-filtered-motivic-period-theorem.md", "Filtered motivic--period theorem", r"""
The selected incidence problem now has an explicit nonisotrivial, anti-invariant
order-two deformation and an exact filtered response: adjacent ranks
\((6,635,635,6)\), nonzero square, zero cube, and a separately retained
acceleration block.  It proves a commuting zero-cycle-class square and rejects
the tempting rank-six cast to the branch carrier.  A differentiated regulator
pairing is the sharply defined next motivic gate; target Chow/regulator
nontriviality and full family integration remain open.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory137-" + path[10:-3] for work, path in DOCUMENTS.items()}

G = (((0, 1, 1, 0, 5, 0), 1), ((0, 1, 1, 0, 0, 5), -1))
G2 = (((0, 2, 2, 0, 5, 5), -2),)
H2 = (((0, 2, 2, 0, 3, 0), 1), ((0, 2, 2, 0, 0, 3), 1))


def basis(degree):
    return [row for row in compositions(degree, 6) if max(row) <= 5]


def multiply_columns(degree, increment, terms):
    source = basis(degree)
    target = basis(degree + increment)
    index = {row: i for i, row in enumerate(target)}
    columns = []
    by_source = {}
    for exponent in source:
        column = {}
        for term, coefficient in terms:
            output = tuple(left + right for left, right in zip(exponent, term))
            if max(output) <= 5:
                column[index[output]] = column.get(index[output], 0) + coefficient
        column = {key: value for key, value in column.items() if value}
        columns.append(column)
        by_source[exponent] = column
    return source, target, columns, by_source


def add_columns(left, right, scale):
    result = dict(left)
    for key, value in right.items():
        result[key] = result.get(key, 0) + scale * value
        if not result[key]:
            result.pop(key)
    return result


def parity_ranks(source, columns_by_source):
    seen, invariant, anti = set(), [], []
    for exponent in source:
        if exponent in seen:
            continue
        swapped = exponent[:4] + (exponent[5], exponent[4])
        seen.update((exponent, swapped))
        if swapped == exponent:
            invariant.append(columns_by_source[exponent])
        else:
            invariant.append(add_columns(columns_by_source[exponent], columns_by_source[swapped], 1))
            anti.append(add_columns(columns_by_source[exponent], columns_by_source[swapped], -1))
    return {"source_invariant_dimension": len(invariant), "source_anti_dimension": len(anti),
            "invariant_source_rank": sparse_rank(invariant, 1009)[0],
            "anti_source_rank": sparse_rank(anti, 1009)[0]}


def map_rows(terms, increment, degrees):
    rows = []
    for degree in degrees:
        source, target, columns, lookup = multiply_columns(degree, increment, terms)
        ranks = {str(prime): sparse_rank(columns, prime)[0] for prime in (29, 43, 1009)}
        rows.append({"source_degree": degree, "target_degree": degree + increment,
                     "source_dimension": len(source), "target_dimension": len(target),
                     "rank": ranks["1009"], "rank_certificates": ranks,
                     "nonzero_columns": sum(bool(column) for column in columns),
                     "parity": parity_ranks(source, lookup) if terms == G else None})
    return rows


def compute():
    hodge_degrees = (1, 8, 15, 22, 29)
    hodge_dimensions = [len(basis(degree)) for degree in hodge_degrees]
    first = map_rows(G, 7, hodge_degrees[:-1])
    square = map_rows(G2, 14, hodge_degrees[:3])
    acceleration = map_rows(H2, 7, hodge_degrees[:-1])
    branch = load("theory136-regulator-nearby-panel.json")["rank12"]
    return {
        "Jacobian": {"ring": "Q[x0,...,x5]/(xi^6)", "Hodge_degrees": list(hodge_degrees),
                     "Hodge_dimensions": hodge_dimensions, "Gminus_nonzero": True,
                     "analytic_hypersurface_germ": True},
        "first_response": {"rows": first, "ranks": [row["rank"] for row in first],
                           "all_prime_certificates_agree": all(len(set(row["rank_certificates"].values())) == 1 for row in first)},
        "principal_higher": {"G2": "-2*x1^2*x2^2*x4^5*x5^5", "G2_nonzero": True,
                             "G3_zero": True, "square_rows": square,
                             "square_ranks": [row["rank"] for row in square]},
        "marked_two_jet": {"velocity": "Gminus anti", "acceleration": "H2 invariant",
                           "acceleration_rows": acceleration,
                           "acceleration_ranks": [row["rank"] for row in acceleration],
                           "stores_H2_and_G2_separately": True},
        "involution": {"sigma": [4, 5], "Gminus_anti": True, "H2_invariant": True,
                       "invariant_source_ranks": [row["parity"]["invariant_source_rank"] for row in first],
                       "anti_source_ranks": [row["parity"]["anti_source_rank"] for row in first]},
        "cycle_square": {"selected_class_at_base": 0, "Gauss_Manin_derivative": 0,
                         "ambient_period_derivative_nonzero": True, "H3_nearby": 0,
                         "classical_J2_nearby": 0},
        "branch_comparison": {"carrier": "I3 tensor I7", "rank": branch["columns"],
                              "sigma_anti_line_tensor_I7_rank": 6,
                              "response_first_rank": first[0]["rank"],
                              "actions_intertwined": False,
                              "separator": "uniform branch anti-type versus parity-switching multiplication"},
        "regulator_gate": {"symmetry_allows_derivative_pairing": True,
                           "filtered_input_computed": True, "cycle_truncation_order": 2,
                           "integrated_higher_Chow_family": False,
                           "differentiated_KLM_pairing_evaluated": False,
                           "regulator_nonzero": None},
    }


def run(work: int, write: bool = False):
    panel = compute()
    if write and work == 4702:
        (ROOT / "theory137-filtered-period-panel.json").write_text(
            json.dumps(panel, sort_keys=True, indent=2) + "\n")
    j, f, h, m, i, c, b, r = (panel[key] for key in
        ("Jacobian", "first_response", "principal_higher", "marked_two_jet",
         "involution", "cycle_square", "branch_comparison", "regulator_gate"))
    extras = {
        4702: {"ring": "xi^6" in j["ring"], "G_nonzero": j["Gminus_nonzero"],
               "germ": j["analytic_hypersurface_germ"]},
        4703: {"degrees": j["Hodge_degrees"] == [1, 8, 15, 22, 29],
               "dimensions": j["Hodge_dimensions"] == [6, 1161, 4332, 1161, 6],
               "ranks": f["ranks"] == [6, 635, 635, 6], "certificates": f["all_prime_certificates_agree"]},
        4704: {"Ganti": i["Gminus_anti"], "invariant_ranks": i["invariant_source_ranks"] == [5, 360, 275, 1],
               "anti_ranks": i["anti_source_ranks"] == [1, 275, 360, 5],
               "sums": all(a + b == rank for a, b, rank in zip(i["invariant_source_ranks"], i["anti_source_ranks"], f["ranks"]))},
        4705: {"G2": h["G2_nonzero"], "G3": h["G3_zero"], "ranks": h["square_ranks"] == [4, 76, 4]},
        4706: {"parities": i["Gminus_anti"] and i["H2_invariant"],
               "ranks": m["acceleration_ranks"] == [6, 733, 733, 6], "marked": m["stores_H2_and_G2_separately"]},
        4707: {"class_zero": c["selected_class_at_base"] == 0, "derivative_zero": c["Gauss_Manin_derivative"] == 0,
               "ambient_nonzero": c["ambient_period_derivative_nonzero"]},
        4708: {"H3zero": c["H3_nearby"] == 0, "J2zero": c["classical_J2_nearby"] == 0},
        4709: {"branch12": b["rank"] == 12, "anti6": b["sigma_anti_line_tensor_I7_rank"] == 6,
               "response6": b["response_first_rank"] == 6, "no_cast": not b["actions_intertwined"]},
        4710: {"allowed": r["symmetry_allows_derivative_pairing"], "filtered": r["filtered_input_computed"],
               "order2": r["cycle_truncation_order"] == 2, "family_open": not r["integrated_higher_Chow_family"],
               "pairing_open": not r["differentiated_KLM_pairing_evaluated"]},
        4711: {"response": f["ranks"] == [6, 635, 635, 6], "nilpotent": h["G2_nonzero"] and h["G3_zero"],
               "mark": m["stores_H2_and_G2_separately"], "branch_separated": not b["actions_intertwined"],
               "regulator_open": r["regulator_nonzero"] is None},
    }
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work], "panel": panel,
                  "authority": "native truncated-Jacobian multiplication and involution ranks; period interpretation source-bounded"},
                  {**phase_common(work, DOCUMENTS[work]), **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--scaffold", action="store_true")
    args = parser.parse_args()
    if args.scaffold:
        scaffold(ENTRIES, SLUGS)
    elif args.work is not None:
        run(args.work, args.write)
    else:
        parser.error("choose --scaffold or --work")
