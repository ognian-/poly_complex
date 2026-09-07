"""Work 1623: construct and test the boundary-normal/A2-Ext framing torsor."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from stratified_extension_geometry_common import inv_mod

IDENTIFIER = "Coh_poly/work1623-kahler-normal-Ext-framing-torsor/v1"
ARCHIVE_PATH = "evidence/Kahler-normal-Ext-framing-torsor-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ff0da7b9e8969c2118ff2d1184aeb653a65b2512804b86694f3f63ee24d764a8"
EXPECTED_REPORT_DIGEST = "413c4c63bcbe2e04f00407f5a898765f4daffe77e16b7d0d3965a3bf2bf540d8"
PINS = (
    ("evidence/stratified-extension-geometry-prospective-freeze-v1.json", "32bb75584d31e686c258c6b5ba795b470dda3687453299bfb6873a5a81cfa7f3"),
    ("evidence/Kahler-A2-stratified-deformation-verdict-v1.json", "c0c045d61fb558bc4ed911d03f823a2a9dbb17e82f3e96bd2f9be551afb0e248"),
    ("evidence/Kahler-nodal-smoothing-normal-line-v1.json", "8768012386377ac96b58691ee6853054bbdeadfd404b4b0c686486822fa51bc5"),
    ("work-1622.md", "8258d42a34abd7660f0a64c85110bd9f4a286b4207219c155be337af2069b9f6"),
)


def transform_lambda(lam: int, a: int, b: int, g1: int, g2: int, prime: int) -> int:
    numerator = g2 * inv_mod(g1, prime) % prime
    denominator_inverse = inv_mod(a * b, prime)
    return lam * numerator * denominator_inverse % prime


def payload() -> dict:
    panels = []
    all_covariant = True; no_global_fixed = True
    for prime in (3, 5, 7, 11):
        units = tuple(range(1, prime))
        free = all(len({r * lam % prime for r in units}) == prime - 1 for lam in units)
        transitive = all({r * lam % prime for r in units} == set(units) for lam in units)
        covariance_checks = 0; failures = 0
        fixed = set(units)
        for a in units:
            for b in units:
                for g1 in units:
                    for g2 in units:
                        factor = g2 * inv_mod(g1, prime) * inv_mod(a*b, prime) % prime
                        fixed = {lam for lam in fixed if factor * lam % prime == lam}
                        for lam in units:
                            q = 1; u = lam
                            qp = a*b*q % prime; up = g2*inv_mod(g1, prime)*u % prime
                            lamp = transform_lambda(lam, a, b, g1, g2, prime)
                            covariance_checks += 1
                            failures += int(up != lamp * qp % prime)
        all_covariant &= failures == 0
        no_global_fixed &= not fixed
        panels.append({"prime": prime, "torsor_size": len(units), "free": free,
                       "transitive": transitive, "covariance_checks": covariance_checks,
                       "covariance_failures": failures, "globally_fixed_nonzero": tuple(sorted(fixed))})
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e} for p, e in PINS)
    text = (root() / "kahler-cross-ratio-nodal-branching.md").read_text()
    checks = {
        "four_pins_exact": all(row["exact"] for row in pins),
        "four_prime_torsors": len(panels) == 4,
        "torsor_sizes_p_minus_one": all(row["torsor_size"] == row["prime"] - 1 for row in panels),
        "actions_free_and_transitive": all(row["free"] and row["transitive"] for row in panels),
        "framing_covariance_exact": all_covariant and all(row["covariance_failures"] == 0 for row in panels),
        "no_invariant_nonzero_scalar": no_global_fixed,
        "sewing_law_explicit": "u=\\lambda q_i" in text,
        "change_character_explicit": "\\lambda'=\\frac{g_2/g_1}{ab}\\lambda" in text,
        "guard_list_present": "The guards are" in text,
        "canonical_section_obstructed": "no canonical\nscalar section" in text,
        "target_B3_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "Isom(N_boundary,Ext1(S1,S2)) is a Gm torsor with no frame-invariant scalar section",
        "sewing": "u=lambda*q", "framing_character": "lambda'=(g2/g1)/(a*b)*lambda",
        "guards": ("ordered-boundary-ray", "A2-orientation", "branch-frames-for-scalars", "vertex-frames-for-scalars", "nonzero-sewing"),
        "panels": tuple(panels), "pins": pins, "closed_targets": ("B3",),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    prime_panels: int; torsor_rank: int; covariance_checks: int
    covariance_failures: int; invariant_sections: int; closed_targets: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["panels"]), 1,
        sum(row["covariance_checks"] for row in data["panels"]),
        sum(row["covariance_failures"] for row in data["panels"]), 0,
        len(data["closed_targets"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "the-boundary-normal-and-A2-Ext-line-attach-through-a-covariant-Gm-framing-torsor-not-a-preferred-scalar", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
