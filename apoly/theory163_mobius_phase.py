#!/usr/bin/env python3
"""Multiplicity-aware rich Mobius phase, Works 9173--9196."""
from __future__ import annotations

import argparse
from functools import lru_cache
import json
from math import comb

from theory163_common import ROOT, digest, emit, materialize, phase_common, serial
from theory163_mobius import (
    arithmetic_mobius,
    bounded_patterns,
    chart_calculus_census,
    divided_power_product,
    equitable_quotient,
    exponent_chart,
    grid,
    occurrence_mobius_census,
    omega,
    squarefree,
)


ROWS = [
    ("coloured-occurrence-carrier", "Coloured occurrence carrier",
     "A prime-exponent chart e is lifted to a labelled coloured occurrence set O_e; forgetting labels is declared as a quotient, not an identification."),
    ("occurrence-orbit-map", "Occurrence orbit map",
     "Counting occurrences colourwise defines the order-preserving orbit map from the proper Boolean occurrence poset to the proper exponent grid."),
    ("fibre-binomial-theorem", "Fibre binomial theorem",
     "The fibre over exponent state a has cardinality the product over colours of choose(e_p,a_p), including every addressed fixture and every exponent pattern of total size at most six."),
    ("occurrence-chain-map", "Occurrence-to-divisor chain map",
     "The orbit map sends strict occurrence flags to strict exponent flags and induces a surjective map of augmented simplicial chain complexes."),
    ("alternating-occurrence-cycle", "Alternating occurrence orientation cycle",
     "The signed sum of maximal occurrence flags is the primitive integral orientation cycle of the proper Boolean lattice."),
    ("squarefree-pushforward", "Squarefree orientation pushforward",
     "When every colour occurs once, the orbit map is a poset isomorphism and carries the occurrence orientation to the Theory 162 divisor orientation coefficientwise."),
    ("repeated-colour-cancellation", "Repeated-colour cancellation",
     "An equal-colour transposition pairs maximal occurrence flags with opposite signs and identical exponent images, so the integral orientation pushes to zero whenever a colour repeats."),
    ("mobius-kernel-class", "Multiplicity kernel orientation class",
     "For repeated colours the nonzero primitive Boolean orientation lies in the kernel of the orbit chain map even though the target divisor complex contracts."),
    ("determinant-isotropy", "Determinant isotropy receiver",
     "The product of equal-colour symmetric groups acts on the orientation line through the restricted sign character while acting trivially on exponent states."),
    ("characteristic-two-guard", "Characteristic-two sign guard",
     "Modulo two the sign character becomes trivial, but the repeated-colour pushforward remains zero by direct paired coefficient counting; the two explanations are not conflated."),
    ("divisor-cyclic-chain-comparison", "Divisor--cyclic chain comparison",
     "Exponent states map to divisor orders and then to the unique cyclic subgroups of those orders by order and augmented-chain isomorphisms."),
    ("repeated-prime-closure", "Repeated-prime closure contraction",
     "Raising a repeated coordinate from zero to one is an ascending idempotent closure of the proper exponent grid whose image has a minimum."),
    ("fitting-multiplicity-receiver", "Fitting multiplicity receiver",
     "For every p-primary cyclic factor the valuation of Fitt_0(Z/p^e) and its local length both recover e, retaining prime-addressed multiplicity."),
    ("divided-power-fibre-receiver", "Divided-power fibre receiver",
     "The coefficient of gamma_e in gamma_a gamma_(e-a) equals the occurrence fibre cardinality, so the quotient multiplicity is the divided-power shuffle coefficient."),
    ("equitable-occurrence-quotient", "Equitable occurrence quotient",
     "The proper occurrence cube graph is equitably partitioned by exponent state, with up multiplicity e_p-a_p and down multiplicity a_p."),
    ("weighted-self-adjoint-quotient", "Weighted self-adjoint quotient",
     "Fibre cardinalities satisfy detailed balance, making the quotient self-adjoint in the fibre measure and similar to a symmetric operator with squared edge weight q_ab q_ba."),
    ("exponent-sl2-calculus", "Exponent sl2 calculus",
     "On the full chart, U_p|a>=(e_p-a_p)|a+1> and D_p|a>=a_p|a-1> satisfy [D_p,U_p]=e_p-2N_p."),
    ("exponent-polynomial-commutator", "Exponent polynomial commutator",
     "In the binomial basis, Delta_p binom(N_p,k)=binom(N_p,k-1) and [P(N),U_p]=U_p Delta_pP(N), with the analogous backward-difference law for D_p."),
    ("prime-weighted-spectral-lens", "Prime-weighted spectral lens",
     "Assigning one positive edge weight per prime colour preserves equitability and detailed balance while retaining addressed arithmetic distinctions erased by an unweighted coordinate permutation."),
    ("four-six-fixtures", "Four--six occurrence fixtures",
     "The two-occurrence fixtures 4 and 6 separate a repeated-colour quotient with zero Mobius pushforward from a squarefree orbit isomorphism with nonzero orientation."),
    ("twelve-eighteen-hostile", "Twelve--eighteen hostile pair",
     "Twelve and eighteen have the same scalar Mobius value and unweighted quotient spectrum, while prime-addressed Fitting data and prime-weighted quotient traces distinguish them."),
    ("thirtysix-seventytwo-fixtures", "Thirty-six--seventy-two fixtures",
     "The higher-multiplicity fixtures verify nontrivial binomial fibres, determinant-kernel cancellation, closure contraction, and exact weighted orbit quotients."),
    ("omega-six-census", "Omega-at-most-six census",
     "All sixty-two ordered positive exponent patterns of total size two through six pass the fibre, augmented-chain, orientation, coefficient, quotient, and finite-calculus checks."),
    ("multiplicity-mobius-synthesis", "Multiplicity-aware Mobius synthesis",
     "The occurrence chain, exponent quotient, kernel orientation, determinant isotropy, cyclic comparison, Fitting/divided-power residual and weighted quotient form one loss-labelled packet; a complete irreducible kernel decomposition remains open."),
]

ENTRIES = {9173 + i: (f"theory163-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {9173 + i: f"Theory163-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory163-mobius-panel.json"
PROOFS = (
    "theory163-occurrence-quotient-proof.md",
    "theory163-mobius-cancellation-proof.md",
    "theory163-multiplicity-receivers-proof.md",
    "theory163-weighted-quotient-proof.md",
    "theory163-mobius-bounded-census.md",
)
FIXTURES = (4, 6, 12, 18, 36, 72)
PRIME_POOL = (2, 3, 5, 7, 11, 13)


def _pattern_record(exponents):
    primes = PRIME_POOL[:len(exponents)]
    mobius = occurrence_mobius_census(primes, exponents)
    quotient = equitable_quotient(exponents)
    calculus = chart_calculus_census(exponents)
    split_coefficients = []
    for state in grid(tuple(exponents)):
        complement = tuple(e - a for e, a in zip(exponents, state))
        coefficient, target = divided_power_product(state, complement)
        split_coefficients.append(coefficient == prod_comb(exponents, state) and target == tuple(exponents))
    return {
        "exponents": tuple(exponents),
        "omega": omega(exponents),
        "squarefree": squarefree(exponents),
        "fibre_formula": mobius["fibre_formula_exact"],
        "chain_surjective": mobius["chain_map"]["surjective_on_simplices"],
        "chain_map": mobius["chain_map"]["boundary_violations"] == 0,
        "orientation_cycle": mobius["occurrence_cycle_boundary_zero"] and mobius["occurrence_cycle_primitive"],
        "pushforward_law": (mobius["squarefree_pushforward_exact"] if squarefree(exponents)
                            else mobius["repeated_cancellation_exact"]),
        "euler_mobius": mobius["euler_matches_mobius"],
        "F2_guard": (True if squarefree(exponents) else mobius["F2_pushforward_zero"]),
        "closure": (True if squarefree(exponents) else mobius["closure"]["contractible"]),
        "divisor_cyclic": mobius["divisor_cyclic"]["chain_isomorphism"],
        "divided_power_fibres": all(split_coefficients),
        "equitable": quotient["equitable"] and quotient["formula_exact"],
        "detailed_balance": quotient["detailed_balance"],
        "calculus": all(calculus[key] for key in (
            "interpolation_exact", "arbitrary_reconstructs", "forward_difference_exact",
            "up_commutator_exact", "down_commutator_exact", "sl2_exact",
            "vandermonde_exact")),
    }


def prod_comb(exponents, state):
    result = 1
    for e, a in zip(exponents, state):
        result *= comb(e, a)
    return result


def _coordinate_swap_exact(left: dict, right: dict) -> bool:
    """Check the (a,b)->(b,a) conjugacy of two two-colour quotients."""
    left_states = tuple(left["states"])
    right_states = tuple(right["states"])
    right_index = {tuple(state): i for i, state in enumerate(right_states)}
    try:
        image = [right_index[(state[1], state[0])] for state in left_states]
    except (IndexError, KeyError):
        return False
    for key in ("quotient_adjacency", "quotient_laplacian"):
        a, b = left[key], right[key]
        for i in range(len(left_states)):
            for j in range(len(left_states)):
                if a[i][j] != b[image[i]][image[j]]:
                    return False
    return True


@lru_cache(maxsize=1)
def compute():
    fixtures = {}
    for n in FIXTURES:
        primes, exponents = exponent_chart(n)
        mobius = occurrence_mobius_census(primes, exponents)
        unweighted = equitable_quotient(exponents)
        addressed = equitable_quotient(exponents, primes)
        calculus = chart_calculus_census(exponents)
        fixtures[str(n)] = {
            "prime_chart": primes,
            "exponents": exponents,
            "mobius": mobius,
            "unweighted_quotient": unweighted,
            "prime_weighted_quotient": addressed,
            "chart_calculus": calculus,
        }

    patterns = tuple(_pattern_record(row) for row in bounded_patterns(6))
    twelve, eighteen = fixtures["12"], fixtures["18"]
    hostile = {
        "same_scalar_mobius": twelve["mobius"]["arithmetic_mobius"] ==
                              eighteen["mobius"]["arithmetic_mobius"] == 0,
        "same_unweighted_adjacency_traces":
            twelve["unweighted_quotient"]["adjacency_power_traces"] ==
            eighteen["unweighted_quotient"]["adjacency_power_traces"],
        "same_unweighted_laplacian_traces":
            twelve["unweighted_quotient"]["laplacian_power_traces"] ==
            eighteen["unweighted_quotient"]["laplacian_power_traces"],
        "unweighted_coordinate_swap_isomorphism":
            _coordinate_swap_exact(twelve["unweighted_quotient"],
                                   eighteen["unweighted_quotient"]),
        "prime_weighted_traces_distinguish":
            twelve["prime_weighted_quotient"]["laplacian_power_traces"] !=
            eighteen["prime_weighted_quotient"]["laplacian_power_traces"],
        "fitting_addresses_distinguish":
            twelve["mobius"]["multiplicity"]["fitting"] !=
            eighteen["mobius"]["multiplicity"]["fitting"],
    }
    panel = {
        "scope": {"theory": 163, "works": [9173, 9196], "fixtures": FIXTURES,
                  "max_omega": 6, "ordered_exponent_patterns": len(patterns)},
        "authority": {
            "proved_general": [
                "orbit-map-and-fibre-formula", "induced-augmented-chain-map",
                "squarefree-pushforward", "repeated-colour-paired-cancellation",
                "determinant-isotropy", "divisor-cyclic-order-isomorphism",
                "repeated-coordinate-closure", "divided-power-fibre-identity",
                "equitable-weighted-quotient", "detailed-balance-symmetrization",
                "chart-relative-sl2", "binomial-finite-difference-commutators",
            ],
            "proved_bounded": ["fixtures-4-6-12-18-36-72", "all-ordered-patterns-Omega<=6"],
            "definition_or_receiver": ["Fitting-length-packet", "rich-Mobius-packet"],
            "theorem_targets_not_claimed": [
                "complete-irreducible-decomposition-of-kernel-pi",
                "universal-property-of-rich-Mobius-packet",
                "arbitrary-factorization-category-extension",
                "spectral-score-as-proof-authority",
            ],
        },
        "fixtures": fixtures,
        "twelve_eighteen_hostile": hostile,
        "bounded_census": patterns,
        "bounded_all_exact": all(all(value for key, value in row.items()
                                         if key not in ("exponents", "omega", "squarefree"))
                                 for row in patterns),
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    }
    return panel


def _proof_for(work: int) -> str:
    if work <= 9176:
        return PROOFS[0]
    if work <= 9182:
        return PROOFS[1]
    if work <= 9186:
        return PROOFS[2]
    if work <= 9191:
        return PROOFS[3]
    return PROOFS[4]


def _append_proof_link(work: int) -> None:
    document = ROOT / ENTRIES[work][0]
    proof = _proof_for(work)
    text = document.read_text()
    link = f"\n## Proof and scope\n\nSee [{proof}]({proof}) for the full argument, coefficient guards, and exact boundary of the claim.\n"
    if "## Proof and scope" not in text:
        document.write_text(text + link)


def checks(work: int, panel: dict) -> dict[str, bool]:
    fixtures = panel["fixtures"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "six_fixtures": tuple(map(int, fixtures)) == FIXTURES,
        "fibres": all(row["mobius"]["fibre_formula_exact"] for row in fixtures.values()),
        "chain_maps": all(row["mobius"]["chain_map"]["boundary_violations"] == 0 and
                          row["mobius"]["chain_map"]["surjective_on_simplices"]
                          for row in fixtures.values()),
        "cycles": all(row["mobius"]["occurrence_cycle_boundary_zero"] and
                      row["mobius"]["occurrence_cycle_primitive"]
                      for row in fixtures.values()),
        "pushforward": all((row["mobius"]["squarefree_pushforward_exact"]
                            if squarefree(row["exponents"])
                            else row["mobius"]["repeated_cancellation_exact"])
                           for row in fixtures.values()),
        "F2_repeated": all(row["mobius"]["F2_pushforward_zero"]
                           for row in fixtures.values() if not squarefree(row["exponents"])),
        "cyclic": all(row["mobius"]["divisor_cyclic"]["chain_isomorphism"]
                      for row in fixtures.values()),
        "quotient": all(row["unweighted_quotient"]["equitable"] and
                        row["unweighted_quotient"]["formula_exact"] and
                        row["unweighted_quotient"]["detailed_balance"]
                        for row in fixtures.values()),
        "calculus": all(row["chart_calculus"]["sl2_exact"] and
                        row["chart_calculus"]["up_commutator_exact"] and
                        row["chart_calculus"]["down_commutator_exact"]
                        for row in fixtures.values()),
        "hostile_separates": all(panel["twelve_eighteen_hostile"].values()),
        "omega_six": len(panel["bounded_census"]) == 62 and panel["bounded_all_exact"],
        "authority_partition": len(panel["authority"]["theorem_targets_not_claimed"]) == 4,
        "no_replay": panel["historical_work_replays"] == 0,
        "no_promotion": panel["automatic_promotions"] == 0,
    }


def run(work: int, write: bool = False):
    if work not in ENTRIES:
        raise ValueError(work)
    if write:
        materialize(work, ENTRIES, SLUGS)
        _append_proof_link(work)
    panel = compute()
    if write:
        PANEL.write_text(json.dumps(serial(panel), sort_keys=True, indent=2) + "\n")
    body = {
        "claim": work - 9140,
        "document": ENTRIES[work][0],
        "panel": PANEL.name,
        "panel_digest": digest(panel),
        "proof": _proof_for(work),
        "scope": panel["scope"],
        "authority": panel["authority"],
        "source_files": [ENTRIES[work][0], PANEL.name, _proof_for(work),
                         "apoly/theory163_mobius.py", "apoly/theory163_mobius_phase.py"],
    }
    result = emit(work, SLUGS[work], body, checks(work, panel), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


def main():
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--work", type=int, choices=sorted(ENTRIES))
    group.add_argument("--all", action="store_true")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.all:
        results = [run(work, write=args.write) for work in sorted(ENTRIES)]
        print(json.dumps(serial({"works": len(results),
                                 "failures": sum(int(row["failures"]) for row in results)}),
                         sort_keys=True, indent=2))
    else:
        print(json.dumps(serial(run(args.work, write=args.write)), sort_keys=True, indent=2))


if __name__ == "__main__":
    main()


__all__ = ["ENTRIES", "SLUGS", "PANEL", "PROOFS", "FIXTURES", "compute", "checks", "run"]
