"""Bounded controls for the 22657 reading; no atlas writes or proof promotion."""
from functools import lru_cache
from math import comb
import json


@lru_cache(None)
def psi(n):
    return 1 + sum(psi(d) for d in range(1, n) if n % d == 0)


def chronological_outcomes(n):
    states = [{}]
    for ticket in range(1, n + 1):
        successors = []
        for assignment in states:
            available = [seat for seat in range(ticket, n + 1, ticket)
                         if seat not in assignment.values()]
            if available:
                for seat in available:
                    successors.append({**assignment, ticket: seat})
            else:
                successors.append(assignment)
        states = successors
    return states


def main():
    controls = []
    for n in range(1, 7):
        outcomes = chronological_outcomes(n)
        controls.append({
            "n": n,
            "chronological_total": len(outcomes),
            "one_empty": sum(len(x) == n - 1 for x in outcomes),
            "source_omega_formula": sum(psi(i) for i in range(1, n + 1)) - n,
            "maximal_endpoint_chain_count":
                sum(psi(d) - 1 for d in range(n // 2 + 1, n + 1)),
        })
    assert controls[3]["one_empty"] == 4
    assert controls[3]["source_omega_formula"] == 5
    assert controls[5]["one_empty"] == 9
    assert psi(6) == 6 != psi(2) * psi(3)
    assert psi(8) == 8 != 2 * psi(4) + psi(4)
    pairs = [(a, b) for a in range(1, 6) for b in range(1, a + 1)]
    assert all(psi(2**a * 3**b) == 2**a * sum(
        comb(b, i) * comb(a + i, i) for i in range(b + 1)) for a, b in pairs)
    print(json.dumps({
        "schema": "SeptemberBoundedSourceControl-v1",
        "paper_id": "2609.22657v1",
        "phase": "PhaseEO",
        "controls": controls,
        "nonmultiplicativity": {"psi6": psi(6), "psi2_psi3": psi(2) * psi(3)},
        "missing_coprimality": {"psi8": psi(8), "printed_rhs": 2 * psi(4) + psi(4)},
        "two_prime_formula": {"checked_pairs": pairs, "all_equal": True},
        "claim": "Finite exact controls only; not a general formula proof or primality algorithm.",
        "automatic_promotions": 0,
        "native_checker_calls": 0,
    }, indent=2))


if __name__ == "__main__":
    main()
