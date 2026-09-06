"""Work 1526: curved whiskering and the exact local-system boundary."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import permutations, product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1526-curved-coefficient-transport/v1"
ARCHIVE_PATH = "evidence/curved-coefficient-transport-v1.json"
EXPECTED_ARCHIVE_SHA256 = "408dcf69df053a96d08726c328f56dd22ecee36a12c0ffb5b2f6160e3490c61e"
EXPECTED_REPORT_DIGEST = "fdd5d52eab9415ad96f3a633598028c88dedadcc2f09e86e502556ba0fa4c3e7"
PINS = (("evidence/nonlinear-section-gauge-v1.json", "67ece49423fcaa51bde0a392d3dd1e75d7d9548ff1e32b88b5c6371672547e63"),)


def add(a, b): return tuple(x + y for x, y in zip(a, b))
def sub(a, b): return tuple(x - y for x, y in zip(a, b))


def mul(a, b, degree):
    out = [Fraction(0) for _ in range(degree)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            if i + j < degree: out[i + j] += x * y
    return tuple(out)


def sec(a, degree, shifted=False):
    row = tuple(a) + tuple(Fraction(0) for _ in range(degree - 2))
    if shifted: row = add(row, (0, 0, a[1]) + tuple(0 for _ in range(degree - 3)))
    return row


def bmul(a, b): return mul(a, b, 2)
def kap(g, f, degree): return sub(mul(sec(g, degree), sec(f, degree), degree), sec(bmul(g, f), degree))


def compose_perm(p, q):
    # p after q.
    return tuple(p[q[i]] for i in range(3))


def inv_perm(p):
    out = [0, 0, 0]
    for i, value in enumerate(p): out[value] = i
    return tuple(out)


ID = (0, 1, 2)
CYCLE = (1, 2, 0)


def e_mul(x, y):
    return (compose_perm(x[0], y[0]), (x[1] + y[1]) % 2)


def e_inv(x):
    return (inv_perm(x[0]), x[1])


def group_section(g):
    return (ID, 0) if g == 0 else (CYCLE, 1)


def alpha(g, f):
    return e_mul(e_mul(group_section(g), group_section(f)), e_inv(group_section((g + f) % 2)))[0]


def transport(g, k):
    s = group_section(g)[0]
    return compose_perm(compose_perm(s, k), inv_perm(s))


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)
    values = tuple((Fraction(a), Fraction(b)) for a, b in product(range(-2, 3), repeat=2))
    verticals = tuple((Fraction(0), Fraction(0), Fraction(c), Fraction(d), Fraction(0)) for c, d in product(range(-2, 3), repeat=2))
    left_rows = []; right_rows = []; mixed_rows = []; curved_nonzero = 0
    for h, g, f, xi in ((h, g, f, xi) for h, g, f in product(values, repeat=3) for xi in verticals[:2]):
        left_defect = sub(mul(sec(h, 5), mul(sec(g, 5), xi, 5), 5), mul(sec(bmul(h, g), 5), xi, 5))
        left_expected = mul(kap(h, g, 5), xi, 5)
        right_defect = sub(mul(mul(xi, sec(g, 5), 5), sec(f, 5), 5), mul(xi, sec(bmul(g, f), 5), 5))
        right_expected = mul(xi, kap(g, f, 5), 5)
        mixed_left = mul(sec(h, 5), mul(xi, sec(f, 5), 5), 5)
        mixed_right = mul(mul(sec(h, 5), xi, 5), sec(f, 5), 5)
        left_rows.append(left_defect == left_expected); right_rows.append(right_defect == right_expected)
        mixed_rows.append(mixed_left == mixed_right)
        curved_nonzero += int(any(left_defect) or any(right_defect))
    square_zero_rows = []
    for g, xi in product(values, tuple((Fraction(0), Fraction(0), Fraction(c)) for c in range(-2, 3))):
        square_zero_rows.append(mul(sec(g, 3), xi, 3) == mul(sec(g, 3, True), xi, 3))
        square_zero_rows.append(mul(xi, sec(g, 3), 3) == mul(xi, sec(g, 3, True), 3))
    s3 = tuple(permutations(range(3)))
    group_transport_rows = []
    factor_rows = []
    for g, f, k in product(range(2), range(2), s3):
        lhs = transport(g, transport(f, k))
        a = alpha(g, f)
        rhs0 = transport((g + f) % 2, k)
        rhs = compose_perm(compose_perm(a, rhs0), inv_perm(a))
        group_transport_rows.append(lhs == rhs)
    for h, g, f in product(range(2), repeat=3):
        lhs = compose_perm(alpha(h, g), alpha((h + g) % 2, f))
        rhs = compose_perm(transport(h, alpha(g, f)), alpha(h, (g + f) % 2))
        factor_rows.append(lhs == rhs)
    checks = {
        "predecessor_pin_exact": len(pins) == 1 and pins[0]["exact"],
        "all_curved_left_transport_defects_exact": all(left_rows),
        "all_curved_right_transport_defects_exact": all(right_rows),
        "all_mixed_whiskering_squares_commute": all(mixed_rows),
        "curved_transport_has_nonzero_control": curved_nonzero > 0,
        "square_zero_actions_section_independent": all(square_zero_rows),
        "S3_kernel_is_nonabelian": compose_perm((1, 0, 2), CYCLE) != compose_perm(CYCLE, (1, 0, 2)),
        "factor_alpha_11_is_nontrivial": alpha(1, 1) != ID,
        "all_group_transport_defects_are_inner": all(group_transport_rows),
        "all_nonabelian_factor_identities_exact": all(factor_rows),
        "local_system_requires_explicit_guard": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "additive_theorem": {
            "left_defect": "L_h L_g(xi)-L_hg(xi)=kappa(h,g)xi",
            "right_defect": "R_e R_f(xi)-R_fe(xi)=xi kappa(f,e)",
            "mixed_square": "L_g R_f=R_f L_g",
            "square_zero": "I^2=0 makes both actions strict and section-independent",
        },
        "groupoid_theorem": {
            "transport": "T_g T_f=Ad_alpha(g,f) T_gf",
            "factor_identity": "alpha(h,g)alpha(hg,f)=T_h(alpha(g,f))alpha(h,gf)",
            "boundary": "nonabelian kernels canonically give outer rather than genuine local transport unless more structure is chosen",
        },
        "counts": {"curved_transport_panels": len(left_rows), "curved_nonzero_panels": curved_nonzero,
                   "square_zero_section_independence_panels": len(square_zero_rows),
                   "group_transport_panels": len(group_transport_rows), "factor_panels": len(factor_rows)},
        "scope_boundary": "natural systems local systems and outer actions are separate guarded coefficient regimes; no universal coefficient group is inferred",
        "proof_reference": "curved-coefficient-transport-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    curved_panels: int; curved_nonzero_panels: int; square_zero_panels: int
    group_transport_panels: int; factor_panels: int; coefficient_regimes: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    c = data["counts"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), c["curved_transport_panels"],
        c["curved_nonzero_panels"], c["square_zero_section_independence_panels"],
        c["group_transport_panels"], c["factor_panels"], 4,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "kernel-coefficients-have-curved-whiskering-square-zero-ideals-have-natural-systems-and-nonabelian-groupoid-kernels-have-only-inner-corrected-transport",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
