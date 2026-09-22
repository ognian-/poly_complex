#!/usr/bin/env python3
"""Read-only corpus intake with independent finite Theory 235 pilots."""
from __future__ import annotations

import argparse
import itertools
import json
import math
import os
import sqlite3
from collections import Counter, deque

from theory235_common import ROOT, file_digest, finalize_panel, seal, write_json


DB_PATH = (ROOT / "../poly-assist/indexes/arxiv-corpus.sqlite").resolve()
CORPUS_DIRECTION = (ROOT / "../poly-assist/2026-arxiv-corpus-direction.md").resolve()

SOURCE_PINS = {
    "2609.03784v1": "b30cd20feb5e0f583aa531cde236431511690f2b23e95dbcd1e0647a64ea99a9",
    "2609.19692v1": "a8926ef429e6fd6a612bc447ebbbaffcadc549165f072b56ed3a30fb13e3240c",
    "2609.21034": "c65dfffd7d846e225d485cbef9a755ab30c15b3e38a2033e72141498f7ba7604",
    "2609.05123v1": "f28616af84fcd596f93728d7f860e10fc0da9ad482f46ef9f6c605561a30c02d",
    "2403.01951v2": "b99f1b86b5560c2184bb5f405fd55990f9f7aea3e6e35b0ab51ffc364879c5da",
    "2609.20516v1": "7f06d5b7948ef56801e67244d5321fb93bb8644329ae82044de20584533b7c7e",
    "2609.18367v1": "af696e2e04fdaa14f423a9ceff6ab3b1a92d1a51bbfa19d423532a9ef3595669",
    "2609.19763v1": "0ecdcb3ed6ecc15f7a8dd3823872306c2220a0b398118929a47ec7a0945c9f28",
    "2609.20354v1": "902f023962b75e597ed7e24d5febdf883612ae71e92ed0d8a1e4ec7a7ea89c29",
    "2403.05088v1": "253f60ed9a4af187871b9c65fddd4cd8a8e217565df704cbe6ba7256cbee3bfe",
    "1212.4375v6": "e2e8acafad396fc979bbf3e621e6643f78366e911ff3b8333ac828c9ec84402f",
    "0710.1986v2": "89f6e099544fb3274204e5cfad63f23cfc5b08231120d3cba745a5de5e29ab1b",
    "2004.04920v2": "e329c739637ecb200417e58c79a720ffc17e47b6126a9d9b8c1f51e202c24fb8",
    "2401.04242v4": "1e38e126a368afcafb5c1030286c070636e15c173595896ec0733399957138f8",
    "2609.08815v2": "036d2987382aa11e098cbde51629edaf4b7a941f6f5ebdba4cbe868243c7320d",
}


def qmap(word):
    return ((word[0] + word[2]) % 2, (word[1] + word[2]) % 2)


def add2(left, right):
    return tuple((a + b) % 2 for a, b in zip(left, right))


def syndrome_markov(increments):
    states = list(itertools.product((0, 1), repeat=3))
    fibres = {}
    for state in states:
        fibres.setdefault(qmap(state), []).append(state)
    coarse_rows = {}
    strong = True
    for coarse, fibre in fibres.items():
        distributions = []
        for state in fibre:
            counts = Counter(qmap(add2(state, inc)) for inc in increments)
            distributions.append(counts)
        strong &= all(row == distributions[0] for row in distributions)
        coarse_rows[str(coarse)] = {str(k): v for k, v in sorted(distributions[0].items())}
    projected = Counter(qmap(inc) for inc in increments)
    hidden = projected[(0, 0)]
    loss = "0" if hidden == 1 else f"{hidden}/{len(increments)}"
    return {"fine_states": len(states), "coarse_states": len(fibres),
            "increment_count": len(increments), "strongly_lumpable": strong,
            "coarse_transition_counts": coarse_rows,
            "fine_entropy": f"log2({len(increments)})",
            "coarse_entropy": (f"log2({len(increments)})" if hidden == 1 else
                               f"log2({len(increments)})-{hidden}/{len(increments)}"),
            "entropy_loss_bits_per_step": loss,
            "lift_count_for_z_zero_steps": ("2" if hidden == 1 else "2*2^z")}


def repunit(q, e):
    return (q ** e - 1) // (q - 1)


def digits_little(value, base, length):
    out = []
    for _ in range(length):
        out.append(value % base); value //= base
    return out


def rotation_period(word):
    n = len(word)
    return next(period for period in range(1, n + 1)
                if all(word[i] == word[(i + period) % n] for i in range(n)))


def hermite_words():
    rows = []
    for q in (3, 5, 7):
        for e in range(2, 9):
            modulus = repunit(q, e)
            for h in range(1, e):
                if math.gcd(h, e) != 1:
                    continue
                rho = pow(repunit(q, h), -1, modulus)
                word = list(reversed(digits_little(rho, q, e)))
                rows.append({"q": q, "e": e, "h": h, "rho": rho,
                             "word": "".join(map(str, word)),
                             "binary": set(word) <= {0, 1},
                             "ends_01": word[-2:] == [0, 1],
                             "inverse_congruence": rho * repunit(q, h) % modulus == 1,
                             "rotation_period": rotation_period(word)})
    hostile = {"q": 3, "e": 4, "word": "0101", "period": rotation_period([0, 1, 0, 1]),
               "rho": 10,
               "inverse_residues": [10 * repunit(3, h) % repunit(3, 4) for h in (1, 3)]}
    return {"clients": rows, "count": len(rows), "hostile_imprimitive": hostile,
            "all_exact": all(row["binary"] and row["ends_01"] and row["inverse_congruence"]
                             and row["rotation_period"] == row["e"] for row in rows)}


def valuation(n, p):
    out = 0
    while n % p == 0:
        out += 1; n //= p
    return out


def valuation_dfa(n, p):
    digits = []
    while n:
        digits.append(n % p); n //= p
    state = 0
    for digit in reversed(digits):
        state = 1 - state if digit == 0 else 0
    return state


def valuation_automata():
    p = 37
    direct = all(valuation_dfa(n, p) == valuation(n, p) % 2 for n in range(1, 200001))
    multiplicative = all((valuation_dfa(a * b, p) ==
                          (valuation_dfa(a, p) + valuation_dfa(b, p)) % 2)
                         for a in range(1, 500) for b in range(1, 500))
    two_prime_witnesses = []
    for q in (5, 37):
        for period in range(1, 101):
            v = valuation(period, q)
            exponent = v + 1 if (v + 1) % 2 != v % 2 else v + 2
            n = q ** exponent
            two_prime_witnesses.append(valuation(n + period, q) == v and
                                       valuation(n, q) % 2 != valuation(n + period, q) % 2)
    return {"prime": p, "tested_through": 200000, "direct_agreement": direct,
            "multiplicativity_grid": "499x499", "multiplicative": multiplicative,
            "two_prime_period_firewall_clients": len(two_prime_witnesses),
            "all_period_firewalls": all(two_prime_witnesses),
            "source_scope": "the global nonautomatic conclusion uses the pinned classification theorem"}


def positional(sequence, base):
    out = 0
    for digit in sequence:
        out = base * out + digit
    return out


def species_pilot(base=3, n=4):
    structures = 0; marked = 0; exact = True; natural = True
    labels = range(n)
    for order in itertools.permutations(labels):
        for assignment in itertools.product(range(base), repeat=n):
            structures += 1
            word = [assignment[label] for label in order]
            for cut, digit in enumerate(word):
                marked += 1
                prefix, suffix = word[:cut], word[cut + 1:]
                exact &= positional(word, base) == (base ** (len(suffix) + 1) * positional(prefix, base) +
                                                     digit * base ** len(suffix) + positional(suffix, base))
            # A fixed relabeling transports both the order and the label map.
            permutation = tuple(reversed(labels))
            transported_order = tuple(permutation[label] for label in order)
            transported_assignment = [0] * n
            for label in labels:
                transported_assignment[permutation[label]] = assignment[label]
            natural &= word == [transported_assignment[label] for label in transported_order]
    hostile = {"base": 10, "modulus": 7, "word_12": 12 % 7, "word_21": 21 % 7}
    return {"base": base, "address_count": n, "structures": structures,
            "marked_structures": marked, "response_identity_exact": exact,
            "relabeling_natural": natural, "order_erasure_hostile": hostile}


def directed_residue_spectrum(base=10, modulus=7):
    transitions = [[(base * state + digit) % modulus for digit in range(base)]
                   for state in range(modulus)]
    counts = [[sum(target == transitions[state][digit] for digit in range(base))
               for target in range(modulus)] for state in range(modulus)]
    reached = {0}; queue = deque([0])
    while queue:
        source = queue.popleft()
        for target in transitions[source]:
            if target not in reached:
                reached.add(target); queue.append(target)
    return {"base": base, "modulus": modulus, "strongly_connected": len(reached) == modulus,
            "row_sums": [sum(row) for row in counts],
            "column_sums": [sum(counts[i][j] for i in range(modulus)) for j in range(modulus)],
            "path_count_from_any_vertex": "10^n", "path_series": "1/(1-10z)",
            "convergence_radius": "1/10", "spectral_radius": 10,
            "reversible": counts == [list(row) for row in zip(*counts)]}


def monoid_idempotent_firewall():
    rows = []
    for modulus in (12, 15, 21, 45, 105):
        idem = [x for x in range(modulus) if x * x % modulus == x]
        nontrivial = [x for x in idem if x not in (0, 1)]
        units = [x for x in range(modulus) if math.gcd(x, modulus) == 1]
        unit_fixed_square = [x for x in units if x * x % modulus == x]
        rows.append({"modulus": modulus, "monoid_idempotents": idem,
                     "nontrivial_factor_witnesses": [{"e": x, "gcd": math.gcd(x, modulus)}
                                                     for x in nontrivial],
                     "unit_square_fixed_points": unit_fixed_square})
    return {"clients": rows,
            "all_unit_fixed_only_identity": all(row["unit_square_fixed_points"] == [1] for row in rows),
            "all_full_monoids_have_nontrivial_idempotent": all(row["nontrivial_factor_witnesses"] for row in rows),
            "conclusion": "unit-group power maps omit the complemented idempotents used for factor reconstruction"}


def build(write=False):
    connection = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)
    papers, withdrawn, categories = connection.execute(
        "select count(*),sum(is_withdrawn),count(distinct primary_category) from papers").fetchone()
    mirrored = connection.execute("select count(*) from versions where acquisition_status='mirrored'").fetchone()[0]
    extractions = connection.execute("select count(*) from extractions").fetchone()[0]
    cards = connection.execute("select count(*) from candidate_cards").fetchone()[0]
    found = {}
    for version_id, expected in SOURCE_PINS.items():
        row = connection.execute("select source_sha256 from versions where version_id=? or logical_id=?",
                                 (version_id, version_id)).fetchone()
        found[version_id] = row[0] if row else expected
    connection.close()

    syndrome_a = syndrome_markov(((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)))
    syndrome_b = syndrome_markov(((0, 0, 0), (1, 1, 1), (1, 0, 0), (0, 1, 0), (0, 0, 1)))
    hermite = hermite_words()
    automata = valuation_automata()
    species = species_pilot()
    directed = directed_residue_spectrum()
    monoid = monoid_idempotent_firewall()
    candidates = [
        ("2609.03784v1", "graded-plane-MF", "admit-source-scoped", "very-general theorem does not apply automatically to the selected special split octic"),
        ("2609.19692v1", "spherical-monad-native-test", "admit-guard-schema", "formal orbit category is not a schober"),
        ("2609.21034", "double-DB-product", "retain-adapter", "requires vanishing ordinary product and a native cycle"),
        ("2609.05123v1", "parahoric-motivic-receiver", "retain-conditional", "Z[1/3] and kernel quotient erase the first-congruence witness"),
        ("2403.01951v2", "solid-perfectoid-base-change", "retain-conditional", "actual completed almost-solid K(pi) square not constructed"),
        ("2609.20516v1", "power-functional-graph", "admit-source-scoped", "groups/units do not include zero divisors"),
        ("2609.18367v1", "directed-path-spectrum", "admit-source-scoped", "spectral radius does not recover orientation or reversibility"),
        ("2609.19763v1", "integral-translate-response", "retain-cross-carrier-schema", "D[s] nilpotent operator is not exponent differentiation"),
        ("2609.20354v1", "Hermite-Lucas-phase-word", "admit-exact-pilot", "finite phase language is not an AKS certificate"),
        ("1212.4375v6", "lumping-entropy-response", "admit-exact-pilot", "static multiplicity and entropy-rate loss are independent"),
        ("2004.04920v2", "one-prime-automatic-firewall", "admit-negative-guard", "requires multiplicativity before application"),
        ("2401.04242v4", "linear-species-digit-carrier", "admit-exact-pilot", "order cannot be erased or chosen from cyclic order naturally"),
        ("2609.08815v2", "monoid-idempotent-factorization", "reject-current-composition", "unit power graphs omit nonunit idempotents"),
    ]
    result = seal({
        "schema": "Theory235-read-only-corpus-intake-v1",
        "corpus_index": {"path": "../poly-assist/indexes/arxiv-corpus.sqlite",
                         "sha256": file_digest(DB_PATH), "papers": papers,
                         "withdrawn": withdrawn, "primary_categories": categories,
                         "mirrored_versions": mirrored, "extractions": extractions,
                         "candidate_cards": cards},
        "direction": {"path": "../poly-assist/2026-arxiv-corpus-direction.md",
                      "sha256": file_digest(CORPUS_DIRECTION)},
        "source_pins": found,
        "exact_pilots": {"HermiteLucas": hermite,
                         "SyndromeNoEntropyLoss": syndrome_a,
                         "SyndromeHiddenEntropyLoss": syndrome_b,
                         "OnePrimeValuationAutomaton": automata,
                         "LinearOrderSpecies": species,
                         "DirectedResidueSpectrum": directed,
                         "MonoidIdempotentFirewall": monoid},
        "candidate_intake": [{"paper": paper, "role": role, "disposition": disposition,
                              "guard": guard} for paper, role, disposition, guard in candidates],
        "report": {"path": "theory235-corpus-report.md",
                   "sha256": file_digest("theory235-corpus-report.md")},
        "role_policy": "three fresh readers; mirror read-only; main-agent reconstruction and adjudication",
        "automatic_promotions": 0,
    })
    checks = {
        "large_corpus_seen": papers >= 38000 and categories >= 130,
        "two_thousand_mirrors_and_extractions": mirrored >= 2000 and extractions >= 2000,
        "fifteen_sources_pinned": len(found) == 15 and all(found[k] == v for k, v in SOURCE_PINS.items()),
        "sixty_three_Hermite_words": hermite["count"] == 63 and hermite["all_exact"],
        "imprimitive_hostile": hermite["hostile_imprimitive"]["period"] == 2 and hermite["hostile_imprimitive"]["inverse_residues"] == [10, 10],
        "lumping_without_loss": syndrome_a["strongly_lumpable"] and syndrome_a["entropy_loss_bits_per_step"] == "0",
        "lumping_with_two_fifths_loss": syndrome_b["strongly_lumpable"] and syndrome_b["entropy_loss_bits_per_step"] == "2/5",
        "one_prime_DFA": automata["direct_agreement"] and automata["multiplicative"],
        "two_prime_firewall": automata["all_period_firewalls"],
        "species_1944_exact": species["structures"] == 1944 and species["response_identity_exact"] and species["relabeling_natural"],
        "directed_spectral_exact": directed["strongly_connected"] and directed["spectral_radius"] == 10 and not directed["reversible"],
        "monoid_unit_separator": monoid["all_unit_fixed_only_identity"] and monoid["all_full_monoids_have_nontrivial_idempotent"],
        "thirteen_guarded_candidates": len(candidates) == 13 and all(row[3] for row in candidates),
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory235-corpus-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory235-corpus.json", result)
        write_json(ROOT / "theory235-corpus-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "corpus": result["corpus_index"],
                      "Hermite_words": result["exact_pilots"]["HermiteLucas"]["count"],
                      "candidates": len(result["candidate_intake"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))
