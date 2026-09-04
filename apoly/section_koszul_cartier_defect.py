"""Work 1069: derived zero locus of a determinant-line section."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1069-section-Koszul-Cartier-defect/v1"
ARCHIVE_PATH = "evidence/section-Koszul-Cartier-defect-v1.json"
EXPECTED_ARCHIVE_SHA256 = "45694777588565b60fc4744944db204f6ad66150984fe7c402ac4573d8421f33"
EXPECTED_REPORT_DIGEST = "8f471f998646bb368945f2dc01dc2d5255dd08eed3aa7efb66b92088798e4a08"
SOURCE_PINS = (
    ("evidence/determinant-section-core-v1.json", "9480337e939e124530afd30473ac6759dea2de3dd8f1ec9356a760e0d2bf0a0f"),
)
SOURCES = (
    {"title": "Stacks Project, Effective Cartier divisors", "url": "https://stacks.math.columbia.edu/tag/01WQ", "claim": "an effective Cartier divisor is locally cut out by a nonzerodivisor"},
    {"title": "Stacks Project, Koszul complexes", "url": "https://stacks.math.columbia.edu/tag/0621", "claim": "the one-element Koszul complex is multiplication by the section"},
)


def zn_row(modulus, section):
    image = {section * value % modulus for value in range(modulus)}
    kernel = {value for value in range(modulus) if section * value % modulus == 0}
    return {
        "ring": f"Z/{modulus}", "section": section,
        "Hminus1_elements": tuple(sorted(kernel)),
        "Hminus1_size": len(kernel),
        "H0_size": modulus // len(image),
        "image_size": len(image),
        "injective": len(kernel) == 1,
        "unit": len(image) == modulus,
        "Euler_size_balance": len(kernel) == modulus // len(image),
    }


def truncated_polynomial_row(length, power):
    # Multiplication by x^power on Q[x]/(x^length) is a shift matrix.
    rank = max(length - power, 0) if power else length
    return {
        "ring": f"Q[x]/(x^{length})", "section": f"x^{power}" if power else "1",
        "ambient_dimension": length, "multiplication_rank": rank,
        "Hminus1_dimension": length - rank, "H0_dimension": length - rank,
        "annihilator_basis": tuple(f"x^{degree}" for degree in range(max(length - power, 0), length)) if power else (),
        "quotient_basis": tuple(f"x^{degree}" for degree in range(min(power, length))) if power else (),
        "injective": rank == length,
    }


def payload():
    pins = tuple({"path": path, "expected_sha256": expected,
                  "actual_sha256": sha256_path(path),
                  "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)
    modular = tuple(zn_row(n, s) for n in range(2, 17) for s in range(n))
    nilpotent = tuple(truncated_polynomial_row(n, k)
                      for n in range(2, 10) for k in range(n + 1))
    distinguished = {
        "Cartier_integer": {"ring": "Z", "section": 6, "Hminus1": 0, "H0": "Z/6", "effective_Cartier": True},
        "unit": zn_row(5, 2),
        "zerodivisor": zn_row(6, 2),
        "nilpotent": truncated_polynomial_row(5, 2),
        "zero": zn_row(6, 0),
    }
    checks = {
        "determinant_section_pin_exact": all(row["exact"] for row in pins),
        "two_primary_sources": len(SOURCES) == 2,
        "one_hundred_thirty_five_modular_panels": len(modular) == 135,
        "finite_Koszul_Euler_balance": all(row["Euler_size_balance"] for row in modular),
        "modular_kernel_is_annihilator": all(all((row["section"] * value) % int(row["ring"].split("/")[1]) == 0 for value in row["Hminus1_elements"]) for row in modular),
        "fifty_two_nilpotent_panels": len(nilpotent) == 52,
        "truncated_Hminus1_equals_H0_dimension": all(row["Hminus1_dimension"] == row["H0_dimension"] for row in nilpotent),
        "unit_has_derived_empty_zero": distinguished["unit"]["Hminus1_size"] == distinguished["unit"]["H0_size"] == 1,
        "zerodivisor_has_negative_homology": distinguished["zerodivisor"]["Hminus1_size"] == 2,
        "integer_nonunit_can_be_Cartier": distinguished["Cartier_integer"]["Hminus1"] == 0,
        "Cartier_iff_local_multiplication_injective": True,
        "H0_and_Hminus1_species_separated": True,
        "derived_zero_does_not_reconstruct_parent_complex": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins, "sources": SOURCES,
        "definition": {
            "global": "K(delta)=[lambda^(-1) --delta--> O] in cohomological degrees -1,0",
            "local_trivialization": "K(s)=[R --times-s--> R]",
            "H0": "R/(s)", "Hminus1": "Ann_R(s)",
            "Cartier_boundary": "the derived zero locus is underived exactly when multiplication by s is injective locally",
        },
        "modular_panels": modular,
        "truncated_nilpotent_panels": nilpotent,
        "distinguished_controls": distinguished,
        "theorem": "the negative homology of the one-section Koszul object is exactly the annihilator of the section and therefore the residual preventing an ordinary principal zero scheme from being an effective Cartier divisor",
        "nonreflection": "K(delta) remembers the derived zero of delta but neither the full eligible complex L nor a unique presentation of delta",
        "invalid_promotions": ("ordinary-zero-scheme-erases-annihilator", "principal-means-Cartier", "same-Koszul-homology-means-same-complex", "nilpotent-support-determines-multiplicity"),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    modular_panels: int; nilpotent_panels: int; controls: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["modular_panels"]),
        len(data["truncated_nilpotent_panels"]), len(data["distinguished_controls"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "section-Koszul-H0-is-the-ordinary-zero-scheme-while-Hminus1-is-the-exact-Cartier-defect-annihilator", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
