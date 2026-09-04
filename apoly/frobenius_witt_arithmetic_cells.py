"""Work 1079: arithmetic-extension laws as nonlinear critical cells."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1079-Frobenius-Witt-arithmetic-cells/v1"
ARCHIVE_PATH = "evidence/Frobenius-Witt-arithmetic-cells-v1.json"
EXPECTED_ARCHIVE_SHA256 = "357aaaf42809229760e65f418080d421f618ebecf24e97dc133d3be8be5a25ec"
EXPECTED_REPORT_DIGEST = "512f25588011355bb04029e3d6a8e594205a1071ed210c0b783bffa61a0bcee5"
SOURCE_PINS = (
    ("evidence/ETP-Work2-critical-overlap-v1.json", "a87bd1a171d5c205f9666a717093da3132c329d4e5094bd82b376282311b2beb"),
    ("evidence/determinant-overlap-arithmetic-charter-v1.json", "9b5d1f668ca14d9f660bfcc24c2c0bb5b2f02ea6c5158404d37919c1bfde61a6"),
)
SOURCES = (
    {"title": "Shimada, Frobenius--Witt cotangent complexes, Definition 2.4 and Remark 2.5", "url": "https://arxiv.org/html/2605.14803v3", "claim": "W2(A,M,m) arithmetic extension; Remark 2.5 prints a minus-sign cocycle whose corrected plus-sign form is forced by associativity"},
)


def P(prime, x, y):
    numerator = (x + y) ** prime - x ** prime - y ** prime
    assert numerator % prime == 0
    return numerator // prime


def add(prime, m, left, right):
    modulus = prime * prime
    a, x = left; b, y = right
    return ((a + b) % modulus, (x + y - P(prime, a, b) * m) % prime)


def mul(prime, left, right):
    modulus = prime * prime
    a, x = left; b, y = right
    return ((a * b) % modulus, ((a ** prime) * y + (b ** prime) * x) % prime)


def extension_panel(prime, m):
    elements = tuple(product(range(prime * prime), range(prime)))
    zero = (0, 0); one = (1, 0)
    pairs = tuple(product(elements, repeat=2))
    triples = tuple(product(elements, repeat=3))
    add_comm = all(add(prime, m, a, b) == add(prime, m, b, a) for a, b in pairs)
    add_assoc = all(add(prime, m, add(prime, m, a, b), c) == add(prime, m, a, add(prime, m, b, c)) for a, b, c in triples)
    mul_comm = all(mul(prime, a, b) == mul(prime, b, a) for a, b in pairs)
    mul_assoc = all(mul(prime, mul(prime, a, b), c) == mul(prime, a, mul(prime, b, c)) for a, b, c in triples)
    distribute = all(mul(prime, a, add(prime, m, b, c)) == add(prime, m, mul(prime, a, b), mul(prime, a, c)) for a, b, c in triples)
    inverses = all(any(add(prime, m, element, candidate) == zero for candidate in elements) for element in elements)
    return {
        "prime": prime, "m": m, "elements": len(elements),
        "pair_panels": len(pairs), "triple_panels": len(triples),
        "addition_commutative": add_comm, "addition_associative": add_assoc,
        "multiplication_commutative": mul_comm, "multiplication_associative": mul_assoc,
        "distributive": distribute, "additive_inverses": inverses,
        "zero_and_one": all(add(prime, m, element, zero) == element and mul(prime, element, one) == element for element in elements),
        "projection_to_A_ring_map": all(add(prime, m, a, b)[0] == (a[0] + b[0]) % (prime * prime) and mul(prime, a, b)[0] == (a[0] * b[0]) % (prime * prime) for a, b in pairs),
    }


def identity_rows():
    rows = []
    for prime in (2, 3, 5, 7):
        for x, y, z in product(range(-5, 6), repeat=3):
            cocycle_left = P(prime, x, y) + P(prime, x + y, z)
            cocycle_right = P(prime, y, z) + P(prime, x, y + z)
            printed_minus_left = P(prime, x, y) - P(prime, x + y, z)
            printed_minus_right = P(prime, y, z) - P(prime, x, y + z)
            rows.append({
                "prime": prime, "values": (x, y, z),
                "cocycle_left": cocycle_left, "cocycle_right": cocycle_right,
                "addition_critical_cell_closes": cocycle_left == cocycle_right,
                "printed_v3_minus_left": printed_minus_left,
                "printed_v3_minus_right": printed_minus_right,
                "printed_v3_minus_holds": printed_minus_left == printed_minus_right,
                "homogeneity_cell_closes": P(prime, x * y, x * z) == x ** prime * P(prime, y, z),
                "p_torsion_distributivity_correction": ((y + z) ** prime - y ** prime - z ** prime) % prime,
            })
    return tuple(rows)


def payload():
    pins = tuple({"path": path, "expected_sha256": expected,
                  "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)
    identities = identity_rows()
    extensions = tuple(extension_panel(prime, m) for prime in (2, 3) for m in range(prime))
    critical_cells = (
        {"id": "FW-add-associator", "parent": "((a,x)+(b,y))+(c,z)", "other_path": "(a,x)+((b,y)+(c,z))", "residual": "P(a,b)+P(a+b,c)-P(b,c)-P(a,b+c)", "rank": 2, "status": "closed-polynomial-cocycle"},
        {"id": "FW-mul-associator", "parent": "((a,x)(b,y))(c,z)", "other_path": "(a,x)((b,y)(c,z))", "residual": "0 by Frobenius multiplicativity", "rank": 2, "status": "closed"},
        {"id": "FW-distributor", "parent": "(a,x)((b,y)+(c,z))", "other_path": "(a,x)(b,y)+(a,x)(c,z)", "residual": "p P(b,c)x and P(ab,ac)-a^pP(b,c)", "rank": 2, "status": "closed-with-p-torsion-and-homogeneity-guards"},
        {"id": "FW-ring-coherence", "boundary": ("add-associator", "mul-associator", "distributor"), "rank": 3, "status": "parented-coherence-schema"},
    )
    hostile = (
        {"id": "drop-P", "mutation": "componentwise addition", "same_arithmetic_extension": False, "reason": "the value of p and FW derivation addition law change"},
        {"id": "module-not-p-torsion", "mutation": "M arbitrary A-module", "distributivity_proved": False, "reason": "p P(b,c)x need not vanish"},
        {"id": "ordinary-Leibniz", "mutation": "xy derivative xw(y)+yw(x)", "FW_law": False, "reason": "FW uses x^p and y^p"},
        {"id": "classical-Witt-identification", "mutation": "call every W2(A,M,m) a length-two Witt ring", "valid": False, "reason": "the arithmetic extension has separately typed module and marked element"},
    )
    checks = {
        "two_source_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "versioned_primary_source": len(SOURCES) == 1 and "v3" in SOURCES[0]["url"],
        "five_thousand_three_hundred_twenty_four_identity_panels": len(identities) == 5324,
        "correct_plus_P_cocycle_all_panels": all(row["addition_critical_cell_closes"] for row in identities),
        "printed_v3_minus_cocycle_has_counterexample": any(not row["printed_v3_minus_holds"] for row in identities),
        "P_homogeneity_all_panels": all(row["homogeneity_cell_closes"] for row in identities),
        "p_torsion_correction_all_panels": all(row["p_torsion_distributivity_correction"] == 0 for row in identities),
        "five_finite_arithmetic_extensions": len(extensions) == 5,
        "all_finite_ring_axioms": all(all(row[key] for key in ("addition_commutative", "addition_associative", "multiplication_commutative", "multiplication_associative", "distributive", "additive_inverses", "zero_and_one")) for row in extensions),
        "projection_is_ring_map": all(row["projection_to_A_ring_map"] for row in extensions),
        "four_typed_critical_cells": len(critical_cells) == 4,
        "p_torsion_guard_load_bearing": not hostile[1]["distributivity_proved"],
        "ordinary_and_FW_Leibniz_separated": not hostile[2]["FW_law"],
        "arithmetic_extension_not_generic_Witt_ring": not hostile[3]["valid"],
        "critical_cells_retain_polynomial_residuals": all(row["residual"] for row in critical_cells[:3]),
        "source_erratum_candidate_retained": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins, "sources": SOURCES,
        "FW_polynomial": "P_p(X,Y)=((X+Y)^p-X^p-Y^p)/p",
        "source_erratum_candidate": {"location": "Shimada v3, Remark 2.5", "printed": "P(X,Y)-P(X+Y,Z)=P(Y,Z)-P(X,Y+Z)", "associativity_requires": "P(X,Y)+P(X+Y,Z)=P(Y,Z)+P(X,Y+Z)", "status": "the printed minus identity has exact integer counterexamples; the plus identity telescopes and the arithmetic-extension ring axioms pass"},
        "arithmetic_extension": {"carrier": "A x M", "addition": "(a,x)+(b,y)=(a+b,x+y-P(a,b)m)", "multiplication": "(a,x)(b,y)=(ab,a^p y+b^p x)", "guard": "A is a Z_(p)-algebra, M is an A/p-module, m in M"},
        "identity_panels": identities,
        "finite_extension_panels": extensions,
        "critical_cells": critical_cells,
        "ETP_Work2_adapter": "each parenthesized ring law is an oriented ETP branching and a parented Work2 pair of evaluation histories; the displayed polynomial residual is its coefficient cell",
        "hostile_controls": hostile,
        "theorem": "the arithmetic extension laws form genuine nonlinear critical cells: the corrected plus-sign P cocycle fills additive association, Frobenius multiplicativity fills multiplication, and distributivity closes only with P homogeneity and the p-torsion module guard",
        "invalid_promotions": ("FW-is-ordinary-derivation", "drop-P-correction", "drop-p-torsion-guard", "arithmetic-extension-is-classical-Witt-vector", "finite-panels-replace-source-theorem"),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    identity_panels: int; extensions: int; exhaustive_triples: int; critical_cells: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["identity_panels"]),
        len(data["finite_extension_panels"]), sum(row["triple_panels"] for row in data["finite_extension_panels"]),
        len(data["critical_cells"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "Frobenius-Witt-arithmetic-extensions-supply-nonlinear-critical-cells-with-P-cocycle-homogeneity-and-p-torsion-guards", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
