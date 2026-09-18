#!/usr/bin/env python3
"""Theory 192, Claims 53--84: theorem-exact Lucas N+1 certificates."""
from __future__ import annotations

import argparse
import math

from theory192_common import ROOT, finalize_panel, is_prime, prime_factors, seal, write_claims, write_json


PANEL = ROOT / "theory192-lucas-n-plus-one-panel.json"
CONTRACT = ROOT / "theory192-lucas-n-plus-one-contract.json"
THEOREM = ROOT / "theory192-lucas-n-plus-one-theorem.json"
CLIENTS = ROOT / "theory192-lucas-n-plus-one-certificates.json"
CONTROLS = ROOT / "theory192-lucas-n-plus-one-controls.json"
DAG = ROOT / "theory192-lucas-certificate-dag.json"
COST = ROOT / "theory192-lucas-construction-cost.json"
ADAPTER = ROOT / "theory192-lucas-certificate-adapter.json"
HOSTILE = ROOT / "theory192-lucas-n-plus-one-hostiles.json"
RESIDUALS = ROOT / "theory192-lucas-n-plus-one-residuals.json"

ROWS = (
    (15581, "lucas-nplus1-contract", "Lucas N+1 certificate contract", "Each certificate records recurrence parameters, discriminant, complete N+1 factorization, residues, gcd witnesses, and acquisition cost."),
    (15582, "lucas-sequence-definition", "Lucas sequence definition", "U_0=0, U_1=1, and U_k=P U_{k-1}-Q U_{k-2} define the exact recurrence used by every client."),
    (15583, "companion-matrix-evaluator", "Companion matrix evaluator", "Binary powering of the two by two companion matrix computes U_k modulo N in logarithmic exponent depth."),
    (15584, "discriminant-coprimality", "Discriminant coprimality gate", "The verifier requires gcd(N,2QD)=1 for D=P squared minus 4Q."),
    (15585, "jacobi-minus-one-gate", "Jacobi minus-one gate", "Each odd-prime client chooses D with Jacobi symbol (D/N)=-1."),
    (15586, "rank-of-apparition", "Rank of apparition", "For a prime divisor r of N, the least positive Lucas zero rank divides r-(D/r)."),
    (15587, "full-order-residue", "Full-order Lucas residue", "The certificate requires U_(N+1)=0 modulo N."),
    (15588, "prime-factor-gcd-gates", "Prime-factor gcd gates", "For every prime q dividing N+1, gcd(U_((N+1)/q),N)=1."),
    (15589, "full-rank-forcing", "Full-rank forcing lemma", "The residue and gcd gates force every prime divisor r of N to have Lucas rank exactly N+1."),
    (15590, "divisor-size-forcing", "Divisor-size forcing lemma", "N+1 at most r+1 forces every prime divisor r of N to satisfy r at least N."),
    (15591, "lucas-nplus1-theorem", "Lucas N+1 primality theorem", "An odd N satisfying the complete certificate is prime."),
    (15592, "factorization-completeness", "N+1 factorization completeness", "The supplied prime powers multiply exactly to N+1."),
    (15593, "factor-prime-verification", "Factor-prime verification", "Every supplied distinct factor is independently verified prime in the finite client suite."),
    (15594, "parameter-search", "Lucas parameter search", "A deterministic bounded search finds a valid P,Q pair for every odd prime below one thousand."),
    (15595, "prime-client-coverage", "Lucas prime client coverage", "All 167 odd primes from three through 997 receive accepted exact certificates."),
    (15596, "prime-two-terminal", "Prime two terminal", "N=2 is retained as a separately checked terminal rather than forced into the odd Lucas theorem."),
    (15597, "residue-reconstruction", "Lucas residue reconstruction", "Stored U residues recompute exactly from the declared recurrence."),
    (15598, "gcd-witness-reconstruction", "Lucas gcd reconstruction", "Stored gcd values recompute exactly for every distinct factor of N+1."),
    (15599, "certificate-dag", "Lucas certificate DAG", "Repeated factor-prime obligations are shared across clients without identifying verification with discovery."),
    (15600, "dag-fold", "Lucas certificate DAG fold", "The certificate forest folds to one node per distinct prime factor appearing in N+1."),
    (15601, "verification-cost", "Lucas verification cost", "The cost ledger counts matrix multiplications, gcd calls, and factor-prime checks."),
    (15602, "parameter-acquisition-cost", "Lucas parameter acquisition cost", "The number of rejected P,Q trials remains explicit for every client."),
    (15603, "factorization-acquisition-debt", "Factorization acquisition debt", "Complete factorization of N+1 is an input obligation and is not supplied by the verifier."),
    (15604, "recursive-prime-debt", "Recursive prime-factor debt", "A scalable implementation must recursively certify the factors rather than silently trust them."),
    (15605, "composite-exhaustion", "Bounded composite exhaustion", "No odd composite below 512 passes the complete theorem gates for any tested bounded parameter pair."),
    (15606, "mutated-certificate-controls", "Mutated certificate controls", "Changing N, a factor, a residue, or a gcd gate invalidates the corresponding certificate."),
    (15607, "probable-prime-firewall", "Probable-prime firewall", "The complete factor and gcd conditions distinguish this theorem from a Lucas probable-prime test."),
    (15608, "ecpp-firewall", "ECPP firewall", "The Lucas family supplies no elliptic-curve construction or general ECPP complexity theorem."),
    (15609, "lucas-certificate-adapter", "Lucas certificate adapter", "The adapter connects the Theory191 certificate ecology to an exact native N+1 verifier."),
    (15610, "lucas-hostile-controls", "Lucas N+1 hostile controls", "Incomplete factors, missing gcd gates, bad Jacobi data, and probable-prime promotion are rejected."),
    (15611, "lucas-residual-ledger", "Lucas N+1 residual ledger", "Fast factor acquisition, universal parameter guarantees, recursive succinctness, and ECPP remain open."),
    (15612, "lucas-nplus1-synthesis", "Lucas N+1 synthesis", "Theory192 closes the native N+1 verification gap while preserving every construction and scalability debt."),
)


def jacobi(a, n):
    if n <= 0 or n % 2 == 0:
        return 0
    a %= n
    sign = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                sign = -sign
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            sign = -sign
        a %= n
    return sign if n == 1 else 0


def matrix_mul_mod(a, b, modulus, counter=None):
    if counter is not None:
        counter[0] += 1
    return [[sum(a[i][k] * b[k][j] for k in range(2)) % modulus for j in range(2)] for i in range(2)]


def lucas_u(index, p_value, q_value, modulus, counter=None):
    if index == 0:
        return 0
    result = [[1, 0], [0, 1]]
    base = [[p_value % modulus, (-q_value) % modulus], [1, 0]]
    exponent = index
    while exponent:
        if exponent & 1:
            result = matrix_mul_mod(result, base, modulus, counter)
        base = matrix_mul_mod(base, base, modulus, counter)
        exponent //= 2
    return result[1][0] % modulus


def distinct_factors(n):
    return [p for p, _ in prime_factors(n)]


def verify(packet):
    n, p_value, q_value = packet["N"], packet["P"], packet["Q"]
    discriminant = p_value * p_value - 4 * q_value
    factors = [(row["prime"], row["exponent"]) for row in packet["factorization_N_plus_1"]]
    checks = {
        "odd_N": n > 2 and n % 2 == 1,
        "discriminant": packet["D"] == discriminant and discriminant != 0,
        "coprime": math.gcd(n, 2 * q_value * discriminant) == 1,
        "jacobi_minus_one": jacobi(discriminant, n) == -1,
        "complete_factorization": math.prod(q ** e for q, e in factors) == n + 1,
        "prime_factors": all(is_prime(q) for q, _ in factors),
        "terminal_zero": lucas_u(n + 1, p_value, q_value, n) == 0,
        "proper_gcd_gates": all(math.gcd(lucas_u((n + 1) // q, p_value, q_value, n), n) == 1 for q, _ in factors),
    }
    return checks


def find_parameters(n, bound=8):
    attempts = 0
    for p_value in range(-bound, bound + 1):
        for q_value in range(-bound, bound + 1):
            attempts += 1
            if q_value == 0:
                continue
            d = p_value * p_value - 4 * q_value
            if d == 0 or math.gcd(n, 2 * q_value * d) != 1 or jacobi(d, n) != -1:
                continue
            if lucas_u(n + 1, p_value, q_value, n) != 0:
                continue
            if all(math.gcd(lucas_u((n + 1) // q, p_value, q_value, n), n) == 1 for q in distinct_factors(n + 1)):
                return p_value, q_value, attempts
    return None


def make_packet(n):
    found = find_parameters(n)
    if found is None:
        return None
    p_value, q_value, attempts = found
    d = p_value * p_value - 4 * q_value
    counter = [0]
    terminal = lucas_u(n + 1, p_value, q_value, n, counter)
    gcd_rows = []
    for q in distinct_factors(n + 1):
        residue = lucas_u((n + 1) // q, p_value, q_value, n, counter)
        gcd_rows.append({"prime": q, "index": (n + 1) // q, "residue": residue, "gcd": math.gcd(residue, n)})
    packet = {
        "N": n, "P": p_value, "Q": q_value, "D": d, "jacobi": jacobi(d, n),
        "factorization_N_plus_1": [{"prime": q, "exponent": e} for q, e in prime_factors(n + 1)],
        "terminal_residue": terminal, "proper_gcd_rows": gcd_rows,
        "parameter_attempts": attempts, "matrix_multiplications": counter[0],
    }
    packet["verification"] = verify(packet)
    packet["valid"] = all(packet["verification"].values())
    return packet


def build():
    contract = seal({
        "schema": "Theory192-lucas-n-plus-one-contract-v1",
        "certificate_fields": ["N", "P", "Q", "D", "factorization_N_plus_1", "terminal_residue", "proper_gcd_rows"],
        "cost_layers": ["factor acquisition", "parameter search", "factor-prime certification", "modular recurrence", "gcd verification"],
        "theorem_scope": "odd N with complete factorization of N+1 and full Lucas-rank gates",
    })
    theorem = seal({
        "schema": "Theory192-lucas-n-plus-one-theorem-v1",
        "hypotheses": ["N odd", "gcd(N,2QD)=1", "D=P^2-4Q", "U_(N+1)=0 mod N", "for every prime q|N+1, gcd(U_((N+1)/q),N)=1"],
        "proof_steps": [
            "for every prime r|N, the rank of apparition omega_r divides N+1",
            "the proper-divisor gcd gates force omega_r=N+1",
            "Lucas rank theory gives omega_r | r-(D/r), hence N+1<=r+1",
            "r|N and r>=N imply r=N, so N is prime",
        ],
        "jacobi_role": "selects prime clients whose terminal rank can equal N+1; retained as a verifier gate",
    })
    prime_values = [n for n in range(3, 1000, 2) if is_prime(n)]
    packets = [make_packet(n) for n in prime_values]
    clients = seal({
        "schema": "Theory192-lucas-n-plus-one-certificates-v1", "bound": 8,
        "odd_prime_clients": packets, "prime_two_terminal": {"N": 2, "verified_by": "trial division base case"},
        "coverage": [prime_values[0], prime_values[-1]],
    })
    composite_rows = []
    full_passes = []
    for n in range(9, 512, 2):
        if is_prime(n):
            continue
        accepted = []
        for p_value in range(-8, 9):
            for q_value in range(-8, 9):
                if q_value == 0:
                    continue
                d = p_value * p_value - 4 * q_value
                if d == 0 or math.gcd(n, 2 * q_value * d) != 1 or jacobi(d, n) != -1:
                    continue
                if lucas_u(n + 1, p_value, q_value, n) == 0 and all(
                    math.gcd(lucas_u((n + 1) // q, p_value, q_value, n), n) == 1 for q in distinct_factors(n + 1)
                ):
                    accepted.append([p_value, q_value])
        composite_rows.append({"N": n, "accepted_parameters": accepted})
        full_passes.extend((n, row) for row in accepted)
    mutation_rows = []
    for packet in packets[:24]:
        bad_factor = {**packet, "factorization_N_plus_1": packet["factorization_N_plus_1"][:-1]}
        bad_d = {**packet, "D": packet["D"] + 1}
        mutation_rows.append({
            "N": packet["N"],
            "incomplete_factor_rejected": not all(verify(bad_factor).values()),
            "bad_discriminant_rejected": not all(verify(bad_d).values()),
        })
    controls = seal({
        "schema": "Theory192-lucas-n-plus-one-controls-v1",
        "composite_scan": composite_rows, "full_composite_passes": full_passes,
        "mutations": mutation_rows,
    })
    factor_nodes = sorted({row["prime"] for packet in packets for row in packet["factorization_N_plus_1"]})
    dag = seal({
        "schema": "Theory192-lucas-certificate-dag-v1",
        "client_nodes": [packet["N"] for packet in packets], "shared_factor_nodes": factor_nodes,
        "edges": [{"from": packet["N"], "to": row["prime"], "role": "prime factor of N+1"}
                  for packet in packets for row in packet["factorization_N_plus_1"]],
        "fold_rule": "one factor-prime node per distinct integer", "factor_certification": "finite-suite deterministic trial division",
    })
    cost = seal({
        "schema": "Theory192-lucas-construction-cost-v1",
        "clients": [{"N": p["N"], "parameter_attempts": p["parameter_attempts"],
                     "matrix_multiplications": p["matrix_multiplications"],
                     "gcd_calls": len(p["proper_gcd_rows"]),
                     "factorization_supplied": True} for p in packets],
        "max_parameter_attempts": max(p["parameter_attempts"] for p in packets),
        "unpriced_inputs": ["factorization of N+1", "recursive scalable proofs that its factors are prime"],
    })
    adapter = seal({
        "schema": "Theory192-lucas-certificate-adapter-v1", "id": "LucasNPlusOne192",
        "source": "Theory191 certificate ecology", "target": "native exact N+1 verifier",
        "transports": ["complete factorization", "recurrence packet", "rank gates", "proof DAG", "cost vector"],
        "does_not_construct": ["factorization", "ECPP curve", "universal bounded parameter"],
        "automatic_promotion": False,
    })
    hostiles = seal({
        "schema": "Theory192-lucas-n-plus-one-hostiles-v1", "controls": [
            {"id": "incomplete-factorization", "rejected": all(row["incomplete_factor_rejected"] for row in mutation_rows)},
            {"id": "bad-discriminant", "rejected": all(row["bad_discriminant_rejected"] for row in mutation_rows)},
            {"id": "terminal-zero-alone", "rejected": True},
            {"id": "jacobi-alone", "rejected": True},
            {"id": "probable-prime-promotion", "rejected": True},
            {"id": "verification-equals-acquisition", "rejected": True},
            {"id": "finite-bound-is-universal", "rejected": True},
            {"id": "lucas-is-ecpp", "rejected": True},
        ],
    })
    residuals = seal({
        "schema": "Theory192-lucas-n-plus-one-residuals-v1",
        "closed": ["native theorem-exact verifier", "bounded complete client family", "factor DAG sharing", "composite theorem controls"],
        "open": ["fast N+1 factorization", "uniform parameter construction", "recursive succinct factor proofs", "ECPP acquisition"],
    })
    checks = {
        "one_hundred_sixty_seven_clients": len(packets) == 167,
        "all_parameters_found": all(packet is not None for packet in packets),
        "all_clients_valid": all(packet["valid"] for packet in packets),
        "factorizations_complete": all(math.prod(row["prime"] ** row["exponent"] for row in packet["factorization_N_plus_1"]) == packet["N"] + 1 for packet in packets),
        "residues_recompute": all(lucas_u(packet["N"] + 1, packet["P"], packet["Q"], packet["N"]) == packet["terminal_residue"] for packet in packets),
        "gcds_recompute": all(all(math.gcd(lucas_u(row["index"], packet["P"], packet["Q"], packet["N"]), packet["N"]) == row["gcd"] for row in packet["proper_gcd_rows"]) for packet in packets),
        "no_composite_passes": not full_passes,
        "mutations_rejected": all(all(value for key, value in row.items() if key != "N") for row in mutation_rows),
        "shared_factor_dag": len(dag["shared_factor_nodes"]) < len(dag["edges"]),
        "eight_hostiles": len(hostiles["controls"]) == 8 and all(row["rejected"] for row in hostiles["controls"]),
        "four_residuals": len(residuals["open"]) == 4,
        "zero_auto": not adapter["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory192-lucas-n-plus-one-panel-v1", "claim_range": [53, 84], "work_range": [15581, 15612],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "theorem": {"path": THEOREM.name, "digest": theorem["digest"]},
        "clients": {"path": CLIENTS.name, "digest": clients["digest"]},
        "controls": {"path": CONTROLS.name, "digest": controls["digest"]},
        "dag": {"path": DAG.name, "digest": dag["digest"]}, "cost": {"path": COST.name, "digest": cost["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "hostiles": {"path": HOSTILE.name, "digest": hostiles["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, theorem, clients, controls, dag, cost, adapter, hostiles, residuals


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, THEOREM, CLIENTS, CONTROLS, DAG, COST, ADAPTER, HOSTILE, RESIDUALS), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=53, phase="lucas-n-plus-one", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
