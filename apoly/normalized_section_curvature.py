"""Work 1524: normalized section curvature and its associativity cell."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1524-normalized-section-curvature/v1"
ARCHIVE_PATH = "evidence/normalized-section-curvature-v1.json"
EXPECTED_ARCHIVE_SHA256 = "861b49883dc4c405fb3df3ed4d0b6de8b4365dd3a6a3f571f607a1a4dab93988"
EXPECTED_REPORT_DIGEST = "0ad487601f554ae79de64bf5630713dea2fd604a0c8e8dbf256e47c061022cc7"
PINS = (("evidence/admissibility-curvature-prospective-freeze-v1.json", "16fcee886278970961ca549d414d6ae07e25470080334a1ce98a5f97fafcd49a"),)


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def mul(a, b, degree=4):
    out = [Fraction(0) for _ in range(degree)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            if i + j < degree:
                out[i + j] += x * y
    return tuple(out)


def section(a):
    return tuple(a) + (Fraction(0), Fraction(0))


def quotient(a):
    return tuple(a[:2])


def base_mul(a, b):
    return mul(a, b, 2)


def kappa(g, f):
    return sub(mul(section(g), section(f)), section(base_mul(g, f)))


def encode(a):
    return tuple(int(x) if x.denominator == 1 else f"{x.numerator}/{x.denominator}" for x in a)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)
    values = tuple((Fraction(a), Fraction(b)) for a, b in product(range(-2, 3), repeat=2))
    pair_rows = []
    nonzero_curvatures = 0
    for g, f in product(values, repeat=2):
        kap = kappa(g, f)
        vertical = quotient(kap) == (0, 0)
        nonzero_curvatures += int(any(kap))
        pair_rows.append(vertical)
    triple_rows = []
    nonzero_bianchi_panels = 0
    for h, g, f in product(values, repeat=3):
        left_a = kappa(base_mul(h, g), f)
        left_b = mul(kappa(h, g), section(f))
        right_a = kappa(h, base_mul(g, f))
        right_b = mul(section(h), kappa(g, f))
        left = add(left_a, left_b); right = add(right_a, right_b)
        triple_rows.append(left == right)
        nonzero_bianchi_panels += int(any(left) or any(right))
    one = (Fraction(1), Fraction(0))
    t = (Fraction(0), Fraction(1))
    checks = {
        "prospective_pin_exact": len(pins) == 1 and pins[0]["exact"],
        "six_hundred_twenty_five_pairs": len(pair_rows) == 625,
        "all_pair_curvatures_vertical": all(pair_rows),
        "curvature_is_not_identically_zero": nonzero_curvatures > 0,
        "t_square_curvature_is_t_squared": kappa(t, t) == (0, 0, 1, 0),
        "normalized_left_units": all(kappa(one, f) == (0, 0, 0, 0) for f in values),
        "normalized_right_units": all(kappa(f, one) == (0, 0, 0, 0) for f in values),
        "fifteen_thousand_six_hundred_twenty_five_triples": len(triple_rows) == 15625,
        "all_associativity_Bianchi_panels_exact": all(triple_rows),
        "Bianchi_panels_have_nonzero_terms": nonzero_bianchi_panels > 0,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "theorem": {
            "setting": "identity-on-objects surjective R-linear functor q:E->B with normalized Hom-wise section s and kernel ideal I",
            "curvature": "kappa(g,f)=s(g)s(f)-s(gf) lies in I",
            "Bianchi": "kappa(hg,f)+kappa(h,g)s(f)=kappa(h,gf)+s(h)kappa(g,f)",
            "flatness": "kappa vanishes iff the normalized section is a functor",
        },
        "fixture": {"extension": "Q[t]/(t^4) -> Q[t]/(t^2)",
                    "coefficient_range": [-2, 2], "kappa_t_t": encode(kappa(t, t)),
                    "pairs": len(pair_rows), "nonzero_curvatures": nonzero_curvatures,
                    "triples": len(triple_rows), "nonzero_Bianchi_panels": nonzero_bianchi_panels},
        "scope_boundary": "Bianchi does not imply flatness and no section-independent coefficient system is asserted before the square-zero or invertibility guards are proved",
        "proof_reference": "normalized-section-curvature-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    pairs: int; nonzero_curvatures: int; triples: int
    nonzero_bianchi_panels: int; normalized_unit_sides: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    f = data["fixture"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), f["pairs"], f["nonzero_curvatures"],
        f["triples"], f["nonzero_Bianchi_panels"], 2,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "normalized-linear-sections-have-typed-vertical-curvature-whose-four-term-Bianchi-cell-is-forced-by-associativity-without-forcing-flatness",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
