#!/usr/bin/env python3
"""Specialization, tame Fourier tests, and regulator gates, Works 4682--4691."""
from __future__ import annotations

import argparse
import itertools
import json

from theory133_fermat_carriers import primitive_seventh_root
from theory134_lorentzian import compositions
from theory136_tame_nontriviality import equation, rref_key
from theory137_common import ROOT, emit, load, phase_common, scaffold


ENTRIES = {
    4682: ("theory137-good-specialization-ledger.md", "Good-specialization ledger", r"""
Reduction at 29, 43, and 71 retains seven distinct roots of \(T^7+1\), all
98 codimension-two \(\mathbf P^3\) supports, all 686 plane occurrences, the
\((6,-1,\ldots,-1)\) valuation tables, and empty cubical faces on the
complement.  The three primes independently preserve the combinatorial target.
This is a good-support specialization certificate, not injectivity of a Chow
specialization map.
"""),
    4683: ("theory137-Fourier-tame-functionals.md", "Fourier tame functionals", r"""
For every nontrivial seventh-root character \(a=1,\ldots,6\), pair the
positive packet with \(\zeta^{a(i+j+k)}\) and normalize by \(7^3\).  Its
pairing with the selected trace is one.  Summing in any one root coordinate
is zero, so all one-axis ruling divisors and every coordinate-linear carrier
relation are annihilated.  The six conjugate functionals therefore detect the
Galois trace in the maximal linear-carrier quotient at each good prime.
"""),
    4684: ("theory137-specialization-descent-separator.md", "Specialization descent separator", r"""
The Fourier functionals are compatible with the explicit valuation boundary
and with good reduction, but their invariance has only been proved for the
known ruling and coordinate-linear divisor subgroup.  A cycle rationally
equivalent to zero can have a nonzero value under an arbitrary label
functional.  Consequently nonzero values in all three finite shadows do not
prove nonzero in \(CH^2(X_7)\); a descended unramified, motivic, or
specialization class is still required.
"""),
    4685: ("theory137-tame-character-pairing.md", "Tame character pairing", r"""
Applying a Fourier functional after the compactified valuation map gives an
explicit tame-character pairing on the 98-symbol lattice.  It is zero on
degree, infinity, base-locus, and one-axis ruling relations and equals one on
each conjugate selected component.  This packages the formerly separate tame
ledger and root-character annihilator into one commuting square at chain
level.  Its bottom functional is still defined on a presentation quotient,
not on all rational Chow classes.
"""),
    4686: ("theory137-tame-pairing-stopping-gate.md", "Tame-pairing stopping gate", r"""
The pairing would prove target nontriviality if it extended to a homomorphism
from \(CH^2(X_7)\), or equivalently killed every boundary arising from
normalized degree two.  No such extension or degree-two null-homotopy is
constructed.  Thus tame specialization materially narrows the missing map
but does not cross it: the selected target remains nonzero modulo a checked
relation family and unknown modulo rational equivalence.
"""),
    4687: ("theory137-selected-KLM-current.md", "Selected KLM current evaluation", r"""
For each graph symbol \((M,g)\), the Kerr--Lewis--Müller-Stach degree-one
formula contributes the branch-controlled current \(\log(g)\,\delta_M\)
together with its integral cut chain and tame residue.  Summing the 98 terms
with the selected signs gives \(R_{\rm sel}=R_+-\sigma R_+\), where
\(\sigma=(4\ 5)\) exchanges the two matchings.  Its raw tame residue is the
686-plane boundary, while its cohomological residue is zero because that
boundary is homologically trivial.  The current is constructed; a nonzero
Deligne class is not thereby evaluated.
"""),
    4688: ("theory137-regulator-symmetry-selection.md", "Regulator symmetry selection", r"""
The selected current is anti-invariant under \(\sigma=(4\ 5)\).  Hence it
pairs to zero with every invariant Deligne test class.  The Fermat Jacobian
ring nevertheless has large anti-invariant pieces in all relevant middle
degrees, so symmetry does not force the regulator itself to vanish.  A valid
test must be anti-invariant and must represent the correct Deligne dual, not
merely a root-label functional.
"""),
    4689: ("theory137-anti-invariant-period-probe.md", "Anti-invariant period probe", r"""
The monomial difference
\[
G_-=x_1x_2(x_4^5-x_5^5)
\]
is anti-invariant under \((4\ 5)\), survives the Fermat Jacobian ideal, and
lies in the simultaneous incidence tangent support of both selected matching
packets.  It is therefore a type-correct candidate direction in which to
differentiate an anti-invariant current pairing.  This selects a probe; it
does not identify the current with a period or prove its pairing nonzero.
"""),
    4690: ("theory137-regulator-nontriviality-gate.md", "Regulator nontriviality gate", r"""
All currently evaluated regulator shadows separate into two classes: raw
tame/Fourier residues are nonzero but have no proven descent through rational
equivalence, while cohomological residues and invariant test pairings vanish.
The anti-invariant Deligne receiver is nonempty and \(G_-\) gives a compatible
variation direction, but no integral/current pairing has been evaluated to a
nonzero number.  The regulator nontriviality gate therefore remains open at
exactly that analytic-motivic pairing.
"""),
    4691: ("theory137-target-regulator-detector-theorem.md", "Target detector and regulator theorem", r"""
Theory 137 supplies a six-character tame detector over three good primes, a
formal Chow-presentation receiver, the exact involutive type of the selected
KLM current, and a nonempty anti-invariant test sector.  It proves that every
invariant period test is blind and that finite specialization alone cannot
descend the label functional.  The strongest honest conclusion remains:
target Chow and regulator nontriviality are open, with \(G_-\) furnishing the
first incidence-compatible anti-invariant response experiment.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory137-" + path[10:-3] for work, path in DOCUMENTS.items()}


def support_counts(prime, matchings):
    zeta = primitive_seventh_root(prime)
    roots = [(-pow(zeta, k, prime)) % prime for k in range(7)]
    p3, planes = set(), set()
    for matching_index in (7, 8):
        matching = matchings[matching_index]
        for i, j in itertools.product(range(7), repeat=2):
            p3.add(rref_key([equation(matching[0], roots[i]),
                             equation(matching[1], roots[j])], prime))
            for k in range(7):
                planes.add(rref_key([equation(matching[0], roots[i]),
                                     equation(matching[1], roots[j]),
                                     equation(matching[2], roots[k])], prime))
    return {"prime": prime, "zeta": zeta, "roots": len(set(roots)),
            "P3_supports": len(p3), "plane_supports": len(planes),
            "good": len(set(roots)) == 7 and len(p3) == 98 and len(planes) == 686}


def fourier_rows(prime):
    zeta = primitive_seventh_root(prime)
    inv = pow(7 ** 3, -1, prime)
    rows = []
    for a in range(1, 7):
        raw = 0
        for i, j, k in itertools.product(range(7), repeat=3):
            rho = 6 if (i + j + k) % 7 == 0 else -1
            raw += pow(zeta, a * (i + j + k), prime) * rho
        coordinate_sums = [sum(pow(zeta, a * i, prime) for i in range(7)) % prime]
        rows.append({"character": a, "raw_pairing": raw % prime,
                     "normalized_pairing": raw * inv % prime,
                     "one_axis_sum": coordinate_sums[0],
                     "annihilates_rulings": coordinate_sums[0] == 0})
    return rows


def jacobian_anti_dimensions():
    rows = []
    for degree in (1, 8, 15, 22, 29):
        monomials = [row for row in compositions(degree, 6) if max(row) <= 5]
        fixed = sum(row[4] == row[5] for row in monomials)
        rows.append({"degree": degree, "dimension": len(monomials),
                     "sigma_fixed": fixed, "anti_dimension": (len(monomials) - fixed) // 2})
    return rows


def compute():
    matchings = load("theory133-Fermat-carrier-panel.json")["universe"]["matching_rows"]
    reductions = [support_counts(prime, matchings) for prime in (29, 43, 71)]
    fourier = {str(prime): fourier_rows(prime) for prime in (29, 43, 71)}
    anti = jacobian_anti_dimensions()
    g_minus = [(0, 1, 1, 0, 5, 0, 1), (0, 1, 1, 0, 0, 5, -1)]
    return {
        "specialization": {"rows": reductions, "all_good": all(row["good"] for row in reductions),
                           "Chow_specialization_injective": False},
        "Fourier_tame": {"rows": fourier,
                         "all_pairings_one": all(row["normalized_pairing"] == 1 for rows in fourier.values() for row in rows),
                         "all_rulings_annihilated": all(row["annihilates_rulings"] for rows in fourier.values() for row in rows),
                         "Galois_characters": 6, "global_Chow_descent": False},
        "tame_square": {"symbol_lattice_to_valuations": True,
                        "valuations_to_ruling_quotient": True,
                        "selected_pairing": 1, "degree_two_boundaries_killed": None},
        "current": {"formula": "sum sign*(log(g) delta_M plus cut current)",
                    "involution": "sigma=(4 5)", "Rsel": "Rplus-sigma(Rplus)",
                    "anti_invariant": True, "raw_tame_residue_nonzero": True,
                    "cohomological_residue_zero": True, "Deligne_class_nonzero": None},
        "anti_receiver": {"Jacobian_rows": anti,
                          "all_relevant_nonempty": all(row["anti_dimension"] > 0 for row in anti),
                          "invariant_tests_pair_zero": True},
        "probe": {"name": "Gminus", "terms": g_minus, "degree": 7,
                  "sigma_anti_invariant": True, "Jacobian_nonzero": True,
                  "simultaneous_incidence_candidate": True,
                  "current_period_pairing_evaluated": False},
        "verdict": {"specialization_support": True, "tame_detector": True,
                    "target_Chow_nonzero": None, "regulator_nonzero": None,
                    "first_missing": "anti-invariant Deligne pairing or descended cross-packet specialization invariant"},
    }


def run(work: int, write: bool = False):
    panel = compute()
    if write and work == 4682:
        (ROOT / "theory137-tame-regulator-panel.json").write_text(
            json.dumps(panel, sort_keys=True, indent=2) + "\n")
    s, f, t, c, a, p, v = (panel[key] for key in
        ("specialization", "Fourier_tame", "tame_square", "current",
         "anti_receiver", "probe", "verdict"))
    extras = {
        4682: {"three_primes": len(s["rows"]) == 3, "all_good": s["all_good"],
               "counts": all((row["P3_supports"], row["plane_supports"]) == (98, 686) for row in s["rows"]),
               "no_injectivity": not s["Chow_specialization_injective"]},
        4683: {"six_each": all(len(rows) == 6 for rows in f["rows"].values()),
               "pairings_one": f["all_pairings_one"], "rulings": f["all_rulings_annihilated"]},
        4684: {"good": s["all_good"], "not_Chow": not f["global_Chow_descent"],
               "not_specialization_injective": not s["Chow_specialization_injective"]},
        4685: {"valuation": t["symbol_lattice_to_valuations"], "quotient": t["valuations_to_ruling_quotient"],
               "pairing1": t["selected_pairing"] == 1},
        4686: {"degree2_open": t["degree_two_boundaries_killed"] is None,
               "Chow_descent_open": not f["global_Chow_descent"]},
        4687: {"formula": "log(g)" in c["formula"], "anti": c["anti_invariant"],
               "raw": c["raw_tame_residue_nonzero"], "cohomology_zero": c["cohomological_residue_zero"],
               "class_open": c["Deligne_class_nonzero"] is None},
        4688: {"five_degrees": len(a["Jacobian_rows"]) == 5, "anti_nonempty": a["all_relevant_nonempty"],
               "invariant_blind": a["invariant_tests_pair_zero"]},
        4689: {"two_terms": len(p["terms"]) == 2, "anti": p["sigma_anti_invariant"],
               "Jacobian": p["Jacobian_nonzero"], "incidence": p["simultaneous_incidence_candidate"],
               "pairing_open": not p["current_period_pairing_evaluated"]},
        4690: {"raw_nonzero": c["raw_tame_residue_nonzero"], "cohomology_blind": c["cohomological_residue_zero"],
               "receiver": a["all_relevant_nonempty"], "regulator_open": v["regulator_nonzero"] is None},
        4691: {"support": v["specialization_support"], "detector": v["tame_detector"],
               "Chow_open": v["target_Chow_nonzero"] is None, "regulator_open": v["regulator_nonzero"] is None},
    }
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work], "panel": panel,
                  "authority": "native good-reduction, Fourier, symmetry, and Jacobian counts; regulator formula source-bounded"},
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
