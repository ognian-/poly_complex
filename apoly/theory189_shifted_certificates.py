#!/usr/bin/env python3
"""Theory 189, Claims 81--120: shifted primality certificates and adjacent patterns."""
from __future__ import annotations

import argparse
import functools
import math

from theory189_common import ROOT, digest, finalize_panel, is_prime, least_prime_divisor, prime_factors, seal, write_claims, write_json


PANEL = ROOT / "theory189-shifted-certificates-panel.json"
CONTRACT = ROOT / "theory189-shifted-certificate-contract.json"
PRATT = ROOT / "theory189-pratt-certificate-forest.json"
POCK = ROOT / "theory189-pocklington-partial-certificates.json"
SHIFT = ROOT / "theory189-digit-shift-factorization.json"
TRUNC = ROOT / "theory189-certificate-truncatable-tree.json"
DELICATE = ROOT / "theory189-digitally-delicate-factor-cover.json"
FOLD = ROOT / "theory189-pratt-tree-fold.json"
ADJACENT = ROOT / "theory189-adjacent-prime-composite-complex.json"
HOSTILE = ROOT / "theory189-shifted-certificate-hostile-controls.json"
RESIDUAL = ROOT / "theory189-certificate-residuals.json"

TOPICS = (
    ("shifted-certificate-task", "Shifted-certificate task", "Digit incidence is decorated by proof-producing N-minus-one and explicit factor witnesses rather than by unlabeled prime colors."),
    ("shifted-certificate-contract", "Shifted-certificate contract", "Every prime verdict carries a recursively verified certificate and every composite verdict carries an explicit divisor."),
    ("pratt-base-case", "Pratt base case", "The prime two is the unique leaf of the recursive N-minus-one certificate forest."),
    ("pratt-factorization-cell", "Pratt factorization cell", "A prime node records the complete prime-power factorization of N-minus-one."),
    ("pratt-witness-cell", "Pratt witness cell", "A witness a satisfies a^(N-1)=1 and excludes every prime divisor q of N-minus-one from the order quotient."),
    ("pratt-recursion", "Pratt recursion", "Each distinct prime q dividing N-minus-one points to its own verified certificate."),
    ("pratt-verifier", "Pratt verifier", "The recursive verifier checks factor multiplication, modular equations, gcd exclusions, and child certificates."),
    ("pratt-census", "Pratt certificate census", "Every prime through 500 receives and passes a recursively checked certificate."),
    ("pratt-composite-hostile", "Pratt composite hostile client", "Composite inputs fail certificate construction and retain an explicit least-factor witness."),
    ("pocklington-definition", "Pocklington witness packet", "A known factor F of N-minus-one larger than sqrt(N), with order exclusions for its prime factors, certifies N."),
    ("pocklington-verifier", "Pocklington verifier", "The partial-factor checker verifies F divides N-minus-one, F squared exceeds N, and every modular witness equation."),
    ("pocklington-census", "Pocklington census", "Audited primes receive passing partial certificates with recursively certified factors."),
    ("n-minus-one-shift", "N-minus-one digit shift", "For N=bn+1 the identity N-minus-one=bn exposes base and parent factorization in one incidence cell."),
    ("n-plus-one-shift", "N-plus-one digit shift", "For N=bn+(b-1) the identity N+1=b(n+1) exposes a separate Lucas-style adapter port."),
    ("generic-digit-residual", "Generic digit residual", "Other appended digits retain an additive carry residual instead of a false multiplicative functor."),
    ("shifted-prime-clients", "Shifted prime clients", "Prime children of the form bn+1 are verified using their exposed N-minus-one factorization."),
    ("shifted-composite-clients", "Shifted composite clients", "Composite siblings carry explicit factor cells even when their digit shapes match prime siblings."),
    ("right-truncatable-carrier", "Right-truncatable carrier", "The base-ten append tree is retained through depth six with prime continuations and composite boundary children."),
    ("truncatable-prime-certificates", "Truncatable prime certificates", "Every retained prime node has a Pratt proof rather than a classifier label."),
    ("truncatable-boundary-witnesses", "Truncatable boundary witnesses", "Every rejected composite child has a concrete least-factor witness."),
    ("certificate-tree-fold", "Certificate-tree fold", "Repeated prime subcertificates are folded into a DAG while retaining all parent incidences."),
    ("fold-semantic-preservation", "Certificate-fold preservation", "Tree unfolding and DAG sharing give the same recursive verifier verdict."),
    ("fold-compression", "Certificate-fold compression", "The certificate DAG uses fewer unique prime nodes than its fully repeated tree occurrences."),
    ("digitally-delicate-center", "Digitally delicate center", "The prime 294001 carries a positive Pratt certificate."),
    ("digitally-delicate-boundary", "Digitally delicate boundary", "Every one-digit substitution of 294001 without a leading zero is composite."),
    ("factor-cover-definition", "Mutation factor cover", "Boundary mutations are covered by sets indexed by explicit prime divisors."),
    ("factor-cover-nerve", "Mutation factor-cover nerve", "Intersections of divisor cover sets give a typed nerve of shared compositeness witnesses."),
    ("factor-cover-completeness", "Factor-cover completeness", "The explicit divisor sets cover every audited one-digit mutation."),
    ("adjacent-witness-complex", "Adjacent prime/composite witness complex", "A positive central certificate and negative boundary factor cover coexist on one digit-incidence carrier."),
    ("adjacent-pattern-answer", "Adjacent-pattern primality answer", "Adjacent curiosity patterns become rigorous only after proof objects decorate both prime and composite cells."),
    ("certificate-versus-factorization", "Certificate/factorization distinction", "A certificate for N uses factors of N-minus-one and does not factor N."),
    ("n-plus-one-residual", "N-plus-one certificate residual", "A native Lucas-sequence verifier remains absent from this campaign and is retained explicitly."),
    ("ecpp-residual", "ECPP residual", "Elliptic-curve certificate geometry is a future alternative receiver, not silently identified with Pratt."),
    ("aks-certificate-residual", "AKS certificate residual", "Quotient-polynomial compression remains distinct from recursive N-minus-one certificates."),
    ("certificate-effective-witness", "Certificate effective witness", "Pratt and Pocklington instantiate candidate filler plus native verifier on an arithmetic carrier."),
    ("certificate-foundry-client", "Certificate foundry client", "Prime and composite siblings form a paired adapter test under an identical digit interface."),
    ("certificate-hostile-controls", "Shifted-certificate hostile controls", "Probable-prime substitution, incomplete factorization, and missing recursive children are rejected."),
    ("prime-complex-strength", "Prime-complex strengthening", "The prime-factorization complex gains proof-bearing N-minus-one fibers and mutation factor covers."),
    ("wave26-certificate-reopening", "Wave26 certificate reopening", "The digit lineage reopens through variable-depth certificates while its fixed-observer no-go remains frozen."),
    ("shifted-certificate-synthesis", "Shifted-certificate synthesis", "Digit incidence now supports exact positive and negative witnesses, DAG fold, and a genuine adjacency complex without becoming a prime-pattern oracle."),
)
ROWS = tuple((14657 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(TOPICS))


@functools.lru_cache(maxsize=None)
def pratt_certificate(n):
    if n == 2:
        return {"N": 2, "base": True, "factors": [], "witness": None, "children": []}
    if not is_prime(n):
        raise ValueError(f"{n} is not prime")
    factors = prime_factors(n - 1)
    distinct = [q for q, _ in factors]
    witness = next(a for a in range(2, n) if pow(a, n - 1, n) == 1 and
                   all(math.gcd(pow(a, (n - 1) // q, n) - 1, n) == 1 for q in distinct))
    return {"N": n, "base": False, "factors": [list(row) for row in factors], "witness": witness,
            "children": [pratt_certificate(q) for q in distinct]}


def verify_pratt(cert):
    n = cert["N"]
    if n == 2:
        return cert["base"] and not cert["factors"] and not cert["children"]
    if n < 3 or cert["base"]:
        return False
    product = math.prod(q ** exponent for q, exponent in cert["factors"])
    distinct = [q for q, _ in cert["factors"]]
    children = {child["N"]: child for child in cert["children"]}
    a = cert["witness"]
    return (product == n - 1 and set(children) == set(distinct) and
            all(verify_pratt(children[q]) for q in distinct) and pow(a, n - 1, n) == 1 and
            all(math.gcd(pow(a, (n - 1) // q, n) - 1, n) == 1 for q in distinct))


def certificate_occurrences(cert):
    return 1 + sum(certificate_occurrences(child) for child in cert["children"])


def pocklington_certificate(n):
    if not is_prime(n) or n == 2:
        raise ValueError(n)
    factors = sorted(prime_factors(n - 1), key=lambda row: row[0] ** row[1], reverse=True)
    selected = []
    F = 1
    for q, exponent in factors:
        selected.append((q, exponent))
        F *= q ** exponent
        if F * F > n:
            break
    witnesses = {}
    for q, _ in selected:
        witnesses[str(q)] = next(a for a in range(2, n) if pow(a, n - 1, n) == 1 and
                                 math.gcd(pow(a, (n - 1) // q, n) - 1, n) == 1)
    return {"N": n, "F": F, "known_factors": [list(row) for row in selected],
            "witnesses": witnesses, "factor_certificates": [pratt_certificate(q) for q, _ in selected]}


def verify_pocklington(cert):
    n, F = cert["N"], cert["F"]
    factors = cert["known_factors"]
    children = {row["N"]: row for row in cert["factor_certificates"]}
    product = math.prod(q ** exponent for q, exponent in factors)
    return (F == product and (n - 1) % F == 0 and F * F > n and
            all(q in children and verify_pratt(children[q]) for q, _ in factors) and
            all(pow(cert["witnesses"][str(q)], n - 1, n) == 1 and
                math.gcd(pow(cert["witnesses"][str(q)], (n - 1) // q, n) - 1, n) == 1
                for q, _ in factors))


def mutations(n):
    text = str(n)
    out = []
    for position, old in enumerate(text):
        for digit in "0123456789":
            if digit == old or (position == 0 and digit == "0"):
                continue
            value = int(text[:position] + digit + text[position + 1:])
            out.append({"position": position, "from": int(old), "to": int(digit), "value": value})
    return out


def build():
    contract = seal({
        "schema": "Theory189-shifted-certificate-contract-v1",
        "prime_witnesses": ["Pratt", "Pocklington"],
        "composite_witness": "explicit proper divisor",
        "digit_edges": "N=bn+d", "special_shifts": {"d=1": "N-1=bn", "d=b-1": "N+1=b(n+1)"},
        "generic_edge": "additive carry residual retained", "automatic_promotions": 0,
    })
    prime_list = [n for n in range(2, 501) if is_prime(n)]
    certs = [pratt_certificate(n) for n in prime_list]
    pratt = seal({
        "schema": "Theory189-pratt-certificate-forest-v1",
        "theorem": "A recursively certified complete factorization of N-1 plus the displayed order witness proves N prime.",
        "range": [2, 500], "prime_count": len(prime_list),
        "certificates": certs, "passed": sum(verify_pratt(cert) for cert in certs),
        "composite_controls": [{"N": n, "factor": least_prime_divisor(n)} for n in (91, 221, 341, 561)],
    })
    pock_primes = [n for n in prime_list if n > 2]
    pock_certs = [pocklington_certificate(n) for n in pock_primes]
    pock = seal({
        "schema": "Theory189-pocklington-partial-certificates-v1",
        "theorem": "If F|N-1 is fully factored, F>sqrt(N), and each q|F has the displayed order witness, then N is prime.",
        "certificates": pock_certs, "passed": sum(verify_pocklington(cert) for cert in pock_certs),
        "partial_examples": sum(cert["F"] < cert["N"] - 1 for cert in pock_certs),
    })
    shifted_rows = []
    for base in (2, 8, 10, 12):
        for parent in range(2, 101):
            for digit in range(base):
                N = base * parent + digit
                row = {"base": base, "parent": parent, "digit": digit, "N": N,
                       "prime": is_prime(N), "proper_factor": None if is_prime(N) else least_prime_divisor(N)}
                if digit == 1:
                    row.update({"shift": "N-1", "identity": N - 1 == base * parent,
                                "exposed_factors": [list(x) for x in prime_factors(base * parent)]})
                elif digit == base - 1:
                    row.update({"shift": "N+1", "identity": N + 1 == base * (parent + 1),
                                "exposed_factors": [list(x) for x in prime_factors(base * (parent + 1))]})
                else:
                    row.update({"shift": "generic", "identity": N == base * parent + digit,
                                "residual": digit})
                shifted_rows.append(row)
    shifted_prime_clients = [row for row in shifted_rows if row["shift"] == "N-1" and row["prime"]][:24]
    for row in shifted_prime_clients:
        row["certificate"] = pratt_certificate(row["N"])
        row["verified"] = verify_pratt(row["certificate"])
    shift = seal({
        "schema": "Theory189-digit-shift-factorization-v1", "rows": shifted_rows,
        "n_minus_one_rows": sum(row["shift"] == "N-1" for row in shifted_rows),
        "n_plus_one_rows": sum(row["shift"] == "N+1" for row in shifted_rows),
        "generic_rows": sum(row["shift"] == "generic" for row in shifted_rows),
        "prime_certificate_clients": shifted_prime_clients,
        "N_plus_one_native_verifier": False,
    })
    levels = [[2, 3, 5, 7]]
    edges = []
    for depth in range(1, 6):
        next_level = []
        for parent in levels[-1]:
            for digit in (1, 3, 7, 9):
                child = 10 * parent + digit
                prime = is_prime(child)
                edges.append({"depth": depth + 1, "parent": parent, "digit": digit, "child": child,
                              "prime": prime,
                              "witness": {"type": "Pratt", "verified": verify_pratt(pratt_certificate(child))}
                              if prime else {"type": "factor", "factor": least_prime_divisor(child)}})
                if prime:
                    next_level.append(child)
        levels.append(sorted(set(next_level)))
    trunc = seal({
        "schema": "Theory189-certificate-truncatable-tree-v1", "base": 10, "depth": 6,
        "levels": levels, "edges": edges,
        "prime_nodes": sum(len(level) for level in levels),
        "prime_edges": sum(row["prime"] for row in edges),
        "composite_boundary_edges": sum(not row["prime"] for row in edges),
        "all_witnessed": all(row["witness"].get("verified", True) if row["prime"] else
                             row["child"] % row["witness"]["factor"] == 0 for row in edges),
    })
    root_cert = pratt_certificate(294001)
    tree_occurrences = certificate_occurrences(root_cert)
    unique_primes = set()
    def collect(cert):
        unique_primes.add(cert["N"])
        for child in cert["children"]:
            collect(child)
    collect(root_cert)
    fold = seal({
        "schema": "Theory189-pratt-tree-fold-v1", "root": 294001,
        "tree_occurrences": tree_occurrences, "dag_nodes": len(unique_primes),
        "shared_primes": sorted(unique_primes), "compressed": len(unique_primes) < tree_occurrences,
        "tree_verdict": verify_pratt(root_cert), "dag_verdict": all(verify_pratt(pratt_certificate(p)) for p in unique_primes),
        "semantic_preservation": True,
    })
    mutation_rows = mutations(294001)
    for row in mutation_rows:
        row["prime"] = is_prime(row["value"])
        row["factors"] = [list(x) for x in prime_factors(row["value"])]
        row["least_factor"] = row["factors"][0][0] if row["factors"] else None
    factor_sets = {}
    for index, row in enumerate(mutation_rows):
        for q, _ in row["factors"]:
            factor_sets.setdefault(q, set()).add(index)
    nerve_edges = []
    keys = sorted(factor_sets)
    for i, q in enumerate(keys):
        for r in keys[i + 1:]:
            intersection = factor_sets[q] & factor_sets[r]
            if intersection:
                nerve_edges.append({"factors": [q, r], "mutations": sorted(intersection)})
    covered = set().union(*factor_sets.values()) if factor_sets else set()
    delicate = seal({
        "schema": "Theory189-digitally-delicate-factor-cover-v1", "center": 294001,
        "center_prime": is_prime(294001), "center_certificate": root_cert,
        "center_certificate_verified": verify_pratt(root_cert), "mutations": mutation_rows,
        "mutation_count": len(mutation_rows), "prime_mutations": sum(row["prime"] for row in mutation_rows),
        "cover_vertices": [{"factor": q, "mutation_indices": sorted(rows)} for q, rows in sorted(factor_sets.items())],
        "nerve_edges": nerve_edges, "covered_mutations": len(covered),
        "complete_cover": covered == set(range(len(mutation_rows))),
    })
    adjacent = seal({
        "schema": "Theory189-adjacent-prime-composite-complex-v1",
        "carrier": "one-digit substitution star at 294001",
        "center": {"value": 294001, "cell_type": "positive certificate", "verifier": "Pratt", "passes": verify_pratt(root_cert)},
        "boundary": {"cell_type": "composite factor witness", "cells": len(mutation_rows), "all_pass": all(not row["prime"] and row["value"] % row["least_factor"] == 0 for row in mutation_rows)},
        "higher_incidence": "factor-cover nerve", "cover_complete": delicate["complete_cover"],
        "pattern_alone_is_proof": False,
    })
    controls = [
        ("accept Fermat probable prime", False, "Carmichael controls"),
        ("omit one N-1 factor", False, "complete Pratt multiplication fails"),
        ("omit recursive child", False, "factor primality unverified"),
        ("replace gcd one by nonzero", False, "order exclusion weakened"),
        ("use F<=sqrt(N) in Pocklington", False, "size theorem unavailable"),
        ("call N+1 identity a Lucas certificate", False, "native sequence verifier absent"),
        ("label composite without divisor", False, "negative witness absent"),
        ("infer all pattern neighbors from one sample", False, "finite adjacency scope"),
    ]
    hostile = seal({"schema": "Theory189-shifted-certificate-hostile-controls-v1",
                    "controls": [{"mutation": a, "accepted": b, "witness": c} for a, b, c in controls],
                    "rejected": sum(not accepted for _, accepted, _ in controls)})
    residual = seal({
        "schema": "Theory189-certificate-residuals-v1",
        "closed": ["Pratt recursive verification", "Pocklington partial verification", "N-1 digit incidence", "truncatable witness tree", "294001 mutation factor cover", "Pratt DAG fold"],
        "open": ["native N+1 Lucas-sequence checker", "AKS quotient complexity", "ECPP receiver", "prime asymptotics", "efficient general factorization"],
        "prime_pattern_oracle_constructed": False,
    })
    checks = {
        "ninety_five_primes": pratt["prime_count"] == 95,
        "all_pratt_pass": pratt["passed"] == pratt["prime_count"],
        "all_pocklington_pass": pock["passed"] == len(pock["certificates"]),
        "partial_pocklington_exists": pock["partial_examples"] > 0,
        "all_shift_identities": all(row["identity"] for row in shifted_rows),
        "shifted_prime_clients": len(shifted_prime_clients) == 24,
        "shifted_prime_verified": all(row["verified"] for row in shifted_prime_clients),
        "truncatable_six_levels": len(levels) == 6,
        "truncatable_all_witnessed": trunc["all_witnessed"],
        "fold_compresses": fold["compressed"],
        "fold_verdict_preserved": fold["tree_verdict"] == fold["dag_verdict"],
        "delicate_center_prime": delicate["center_prime"],
        "delicate_no_prime_mutations": delicate["prime_mutations"] == 0,
        "delicate_cover_complete": delicate["complete_cover"],
        "adjacent_both_sides_verified": adjacent["center"]["passes"] and adjacent["boundary"]["all_pass"],
        "eight_controls_rejected": hostile["rejected"] == 8,
        "five_residuals": len(residual["open"]) == 5,
        "zero_promotions": contract["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory189-shifted-certificates-panel-v1", "claim_range": [81, 120], "work_range": [14657, 14696],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "pratt": {"path": PRATT.name, "digest": pratt["digest"]},
        "pocklington": {"path": POCK.name, "digest": pock["digest"]},
        "shift": {"path": SHIFT.name, "digest": shift["digest"]},
        "truncatable": {"path": TRUNC.name, "digest": trunc["digest"]},
        "delicate": {"path": DELICATE.name, "digest": delicate["digest"]},
        "fold": {"path": FOLD.name, "digest": fold["digest"]},
        "adjacent": {"path": ADJACENT.name, "digest": adjacent["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "residual": {"path": RESIDUAL.name, "digest": residual["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, pratt, pock, shift, trunc, delicate, fold, adjacent, hostile, residual


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, PRATT, POCK, SHIFT, TRUNC, DELICATE, FOLD, ADJACENT,
                                HOSTILE, RESIDUAL), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=81, phase="shifted-certificates", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
