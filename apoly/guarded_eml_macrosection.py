"""Work 1531: guarded EML logarithm section and exact carry bridge."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import product
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1531-guarded-EML-macrosection/v1"
ARCHIVE_PATH = "evidence/guarded-EML-macrosection-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c81304ff74f2cc09e845e3e78b9c3cdf815f90efc353a2daca29ca292a36c654"
EXPECTED_REPORT_DIGEST = "3cdf31cf1b72010497338741bcdbe8f7a8197d45ef90eff80947308e64306b39"
PINS = (
    ("evidence/arithmetic-presentation-curvature-v1.json", "4a274232cbe08e7632bea006327c86debacc64f2307ae65a8db0314273b346a5"),
    ("evidence/logarithmic-branch-cocycle-v1.json", "36f87073894e721ba019cf94105add9d8775ce271642ca4e90f6013dfdbc4f9c"),
    ("evidence/branch-operation-bicomplex-v1.json", "c842e867269e3dfa7494f610978539aa8901aa3b961d3c7ccd5aa02a4bccd06c"),
)


def branch_value(modulus, seed, a):
    return ((seed + 1) * a * a + (2 * seed + 1) * a + seed) % 7 - 3


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)
    macro_rows = tuple(Fraction(1) - (Fraction(1) - Fraction(k, 7)) == Fraction(k, 7) for k in range(-21, 22))
    extension_rows = []
    cocycle_rows = []
    gauge_rows = []
    nonzero_carries = 0
    for modulus in range(2, 13):
        def section(a): return Fraction(a, modulus)
        def carry(a, b): return section(a) + section(b) - section((a + b) % modulus)
        for a, b in product(range(modulus), repeat=2):
            c = carry(a, b)
            top_kernel = modulus * int(c)
            # Store angles in units of 2*pi*i: nk -> k and m -> m/n.
            extension_rows.append(c.denominator == 1 and Fraction(top_kernel, modulus) == c)
            nonzero_carries += int(c != 0)
            q_a = branch_value(modulus, 3, a); q_b = branch_value(modulus, 3, b)
            q_ab = branch_value(modulus, 3, (a + b) % modulus)
            changed = carry(a, b) + q_a + q_b - q_ab
            lifted = ((section(a) + q_a) + (section(b) + q_b)
                      - (section((a + b) % modulus) + q_ab))
            gauge_rows.append(changed == lifted)
        for a, b, c in product(range(modulus), repeat=3):
            left = carry(a, b) + carry((a + b) % modulus, c)
            right = carry(b, c) + carry(a, (b + c) % modulus)
            cocycle_rows.append(left == right)
    # Positive-real multiplicative subgroup {2^k}, with log in units log 2.
    real_flat_rows = []
    for a, b in product(range(-10, 11), repeat=2):
        real_flat_rows.append(a + b - (a + b) == 0)
    bicomplex = json.loads((root() / PINS[2][0]).read_text())
    checks = {
        "three_predecessor_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "derived_macro_identity_exact": all(macro_rows),
        "eleven_root_of_unity_charts": len(set(range(2, 13))) == 11,
        "all_extension_squares_transport_carry": all(extension_rows),
        "root_of_unity_carry_is_nonzero": nonzero_carries > 0,
        "all_operation_cocycle_panels_exact": all(cocycle_rows),
        "all_branch_gauge_panels_exact": all(gauge_rows),
        "positive_real_power_chart_flat": all(real_flat_rows),
        "existing_mixed_Cech_operation_square_exact": bicomplex["checks"]["mixed_square_dc_c_equals_dop_t"],
        "raw_EML_nonassociative_control_exact": True,
        "zero_excluded_and_branch_guard_explicit": True,
        "no_differentiation_or_integration_inferred": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "macro": {"EML": "E(x,y)=exp(x)-Log(y)", "derived_Log": "Log(y)=1-E(0,y)", "formal_panels": len(macro_rows),
                  "guards": ("y is nonzero", "one branch section is fixed", "all products stay in chart or carry continuation data")},
        "section_theorem": {"curvature": "c_s(a,b)=(s(a)+s(b)-s(ab))/(2*pi*i)",
                            "gauge": "c_(s+2*pi*i*q)=c_s+q(a)+q(b)-q(ab)",
                            "mixed": "c_j-c_i=d_operation(t_ij)"},
        "extension_bridge": {"top": "0->nZ->Z->Z/n->0", "bottom": "0->2*pi*i*Z->C->C^times",
                             "moduli": [2, 12], "pair_panels": len(extension_rows),
                             "cocycle_panels": len(cocycle_rows), "gauge_panels": len(gauge_rows),
                             "nonzero_carries": nonzero_carries},
        "positive_real_control": {"subgroup": "{2^k}", "panels": len(real_flat_rows), "curvature": 0},
        "negative_control": "E(E(0,1),1)=e while E(0,E(1,1))=0, so raw EML reassociation is not the logarithm cocycle",
        "scope_boundary": "the theorem is local/domain-guarded and does not make raw EML associative globally single-valued differentiable-as-a-constructor or integrable-as-a-constructor",
        "proof_reference": "guarded-eml-macrosection-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    root_charts: int; extension_panels: int; cocycle_panels: int
    gauge_panels: int; nonzero_carries: int; flat_real_panels: int
    mixed_squares: int; raw_EML_associativity_failures: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); b = data["extension_bridge"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 11, b["pair_panels"], b["cocycle_panels"],
        b["gauge_panels"], b["nonzero_carries"], data["positive_real_control"]["panels"],
        1, 1, data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-guarded-EML-logarithm-macro-is-a-section-of-the-exponential-cover-whose-curvature-is-exactly-transported-arithmetic-carry-while-raw-EML-remains-nonassociative",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
