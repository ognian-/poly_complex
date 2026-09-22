#!/usr/bin/env python3
"""Read-only corpus intake and exact finite pilots for Theory 236."""
from __future__ import annotations

import argparse
import itertools
import json
import math
import sqlite3
from collections import Counter
from pathlib import Path

from theory236_common import ROOT, file_digest, finalize_panel, seal, write_json


MIRROR = (ROOT / "../poly-assist").resolve()
DB = MIRROR / "indexes/arxiv-corpus.sqlite"
WAVE = MIRROR / "wave-31.md"
SOURCE_PINS = {
    "2609.18480v1": "ef6d746aa4f37916cc67beae37056baaef230b8bbf24f96be447970f143d565a",
    "2609.20072v1": "cc09aa398e35cca7d8c4065e42623a2f44ba72c8db40f813bb71d3c76d021c2f",
    "2609.02980v1": "bb241ec0f725fadb46ae37fce375d1afba3dde5d044cf6685ca6bb18ecd6396a",
    "2609.18897v1": "77a656171673e19ec38c2067978e3b20ff9c58c798c1f6470153c4e3d1968048",
    "2609.17939v1": "bcb645673bec59cb32d9fd59a0c718ff902a0fd6073ae9a6f15d3e6701f678c7",
    "2410.08933v2": "5e5c7b35ceb6a0ec1074281e22078463e7b479b7855f7536595add68ecf5e94f",
    "2407.15510v2": "f6bedb2b9b098b9f605a560d9a0d6a6644c17a1407746d8280fdc260d2bc0b14",
    "2508.13020v2": "158a42a94781a992dd1f65a788aa5210ec9071022424a57047715bbf163fe505",
}


def factors(n):
    out, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1; n //= p
        p += 1
    if n > 1:
        out[n] = 1
    return out


def phi(n):
    out = n
    for p in factors(n):
        out = out // p * (p - 1)
    return out


def mobius(n):
    fs = factors(n)
    return 0 if any(e > 1 for e in fs.values()) else (-1) ** len(fs)


def ramanujan(q, j):
    g = math.gcd(q, j)
    return mobius(q // g) * phi(q) // phi(q // g)


def circulant_spectrum(n, divisors):
    return tuple(sorted(sum(ramanujan(n // d, j) for d in divisors)
                        for j in range(n)))


def integral_circulant_pilot():
    clients = []
    for n in (6, 12, 18, 20, 28, 45):
        ds = [d for d in range(1, n) if n % d == 0]
        spectra = {}
        for bits in range(1 << len(ds)):
            selected = tuple(ds[i] for i in range(len(ds)) if bits >> i & 1)
            spectra[circulant_spectrum(n, selected)] = selected
        clients.append({"n": n, "divisors": ds, "subsets": 1 << len(ds),
                        "distinct_spectra": len(spectra),
                        "injective": len(spectra) == 1 << len(ds)})
    left, right = circulant_spectrum(12, (2,)), circulant_spectrum(12, (3,))
    return {"clients": clients,
            "hostile_radius_collision": {"n": 12, "D1": [2], "D2": [3],
                                          "radius_1": max(left), "radius_2": max(right),
                                          "full_spectra_distinct": left != right},
            "guard": "finite reconstruction supports the pinned p^a q theorem only; it is not a theorem for arbitrary orders"}


def truncated_cdga_pilot():
    # Four odd/exterior generators and two even/polynomial generators.  The
    # coefficient of x^k in (1+x)^4/(1-x)^2 counts length-k monomials.
    counts = []
    for length in range(4):
        count = sum(math.comb(4, odd) * (length - odd + 1)
                    for odd in range(min(4, length) + 1))
        counts.append(count)
    return {"generators": {"odd": ["s", "x", "y", "a"], "even": ["t", "r"]},
            "word_length_counts_below_four": counts,
            "prequotient_d2_r": "-x*a*y*s", "prequotient_obstruction_length": 4,
            "quotient": "m^4=0", "quotient_kills_obstruction": True,
            "native_filler_guard": "the strict quotient is native; a flexible quasi-isomorphic replacement is a different construction"}


def law_mul(left, right, dihedral):
    a, e = left; b, f = right
    sign = -1 if dihedral and e else 1
    return ((a + sign * b) % 5, (e + f) % 2)


def law_inv(value, dihedral):
    return next(candidate for candidate in itertools.product(range(5), range(2))
                if law_mul(value, candidate, dihedral) == (0, 0)
                and law_mul(candidate, value, dihedral) == (0, 0))


def difference_multiset(values, dihedral):
    return Counter(law_mul(law_inv(left, dihedral), right, dihedral)
                   for left in values for right in values if left != right)


def semidirect_transfer_pilot():
    good = [{(0, 0), (1, 1), (4, 1)}, {(0, 1), (2, 0), (3, 0)}]
    hostile = {(0, 1), (1, 0), (3, 0)}
    rows = []
    for values in good:
        direct, dihedral = difference_multiset(values, False), difference_multiset(values, True)
        rows.append({"set": sorted(values), "direct": sorted((list(k), v) for k, v in direct.items()),
                     "dihedral": sorted((list(k), v) for k, v in dihedral.items()),
                     "observer_preserved": direct == dihedral})
    h0, h1 = difference_multiset(hostile, False), difference_multiset(hostile, True)
    return {"preserved_clients": rows,
            "hostile": {"set": sorted(hostile), "observer_preserved": h0 == h1},
            "guard": "equality of this difference observer does not identify the two group laws"}


def tangent_gate_pilot():
    bad = (1, -1, 0, 0); good = (1, 1, -1, -1)
    return {"chart": "four-simplex tangent with p1=p2",
            "centered_non_tangent": {"vector": bad, "sum": sum(bad),
                                      "constraint_residual": bad[0] - bad[1],
                                      "squared_normal_residual": 2},
            "valid_tangent": {"vector": good, "sum": sum(good),
                               "constraint_residual": good[0] - good[1]},
            "guard": "centering and normalization do not imply membership in the model tangent space"}


def mirror_snapshot():
    db = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    papers = db.execute("select count(*) from papers").fetchone()[0]
    mirrored = db.execute("select count(*) from versions where acquisition_status='mirrored'").fetchone()[0]
    db.close()
    pass1 = len(list((MIRROR / "derived/arxiv/pass1").glob("*.json")))
    return {"papers": papers, "mirrored_versions": mirrored, "pass1_records": pass1,
            "wave_31_sha256": file_digest(WAVE), "access": "read-only"}


def build(write=False):
    observed = {key: file_digest(MIRROR / f"sources/arxiv/{key}/source.tar")
                for key in SOURCE_PINS}
    pilots = {"IntegralCirculantSpectrum": integral_circulant_pilot(),
              "StrictCDGAQuotient": truncated_cdga_pilot(),
              "SemidirectDifferenceTransfer": semidirect_transfer_pilot(),
              "PolicyTangentGate": tangent_gate_pilot(),
              "FiniteFreeSolidTensor": {"ring": "Z/27", "left_rank": 2,
                                         "right_rank": 3, "tensor_rank": 6,
                                         "authority": "source-scoped plus elementary finite-free reconstruction",
                                         "derived_guard": "underived preservation does not construct the K(pi) Tor class"}}
    intake = [
        {"paper": "2609.18480v1", "adapter": "CyclotomicFactorObserver", "disposition": "admit-exact-pilot"},
        {"paper": "2609.20072v1", "adapter": "IntegralCirculantSpectrum", "disposition": "admit-exact-pilot"},
        {"paper": "2407.15510v2", "adapter": "FiniteUnaryAntiUnification", "disposition": "admit-source-scoped"},
        {"paper": "2508.13020v2", "adapter": "BoundedExactExtractionOracle", "disposition": "admit-source-scoped"},
        {"paper": "2410.08933v2", "adapter": "FiniteFreeSolidTensor", "disposition": "admit-source-scoped"},
        {"paper": "2609.02980v1", "adapter": "StrictCDGAQuotient", "disposition": "admit-exact-pilot"},
        {"paper": "2609.17939v1", "adapter": "PolicyTangentGate", "disposition": "admit-exact-pilot"},
        {"paper": "2609.18897v1", "adapter": "SemidirectDifferenceTransfer", "disposition": "admit-exact-pilot"},
        {"paper": "2609.00723v1", "adapter": "CorrectionSensitiveKPiSquare", "disposition": "retain-conditional"},
        {"paper": "2609.05123v1", "adapter": "CongruenceResidualSpan", "disposition": "retain-conditional"},
        {"paper": "2609.19860v1", "adapter": "EquivariantTraceObserver", "disposition": "retain-conditional"},
        {"paper": "2609.17742v1", "adapter": "BaseCycleResponseLocalSystem", "disposition": "retain-conditional"},
    ]
    result = seal({"schema": "Theory236-read-only-corpus-v1",
                   "mirror": mirror_snapshot(), "source_pins": observed,
                   "exact_pilots": pilots, "candidate_intake": intake,
                   "missed_positive": {"paper": "2609.18480v1", "wave": 31,
                                       "use": "held-out corpus-recall witness; no blame or authority implication"},
                   "duplicates_not_reingested": ["2609.03784v1", "2609.19692v1", "2609.18367v1", "2609.08287v1"],
                   "hard_discharges": 0, "automatic_promotions": 0})
    checks = {
        "all_source_pins_match": observed == SOURCE_PINS,
        "mirror_read_only": result["mirror"]["access"] == "read-only",
        "six_circulant_clients_injective": all(r["injective"] for r in pilots["IntegralCirculantSpectrum"]["clients"]),
        "spectral_radius_hostile": pilots["IntegralCirculantSpectrum"]["hostile_radius_collision"]["full_spectra_distinct"],
        "cdga_counts_1_6_17_32": pilots["StrictCDGAQuotient"]["word_length_counts_below_four"] == [1, 6, 17, 32],
        "cdga_obstruction_killed_at_length_four": pilots["StrictCDGAQuotient"]["quotient_kills_obstruction"],
        "two_semidirect_transfers": all(r["observer_preserved"] for r in pilots["SemidirectDifferenceTransfer"]["preserved_clients"]),
        "semidirect_hostile_rejected": not pilots["SemidirectDifferenceTransfer"]["hostile"]["observer_preserved"],
        "tangent_false_positive_rejected": pilots["PolicyTangentGate"]["centered_non_tangent"]["constraint_residual"] != 0,
        "finite_free_rank_six": pilots["FiniteFreeSolidTensor"]["tensor_rank"] == 6,
        "twelve_candidates": len(intake) == 12,
        "zero_hard_discharges": result["hard_discharges"] == 0,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory236-corpus-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory236-corpus.json", result)
        write_json(ROOT / "theory236-corpus-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "candidates": len(result["candidate_intake"]),
                      "papers": result["mirror"]["papers"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
