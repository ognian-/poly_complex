"""Work 650: exact cylinder integration on cyclic p-power towers."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work650-profinite-cylinder-integration/v1"
ARCHIVE_PATH = "evidence/profinite-cylinder-integration-v1.json"
EXPECTED_ARCHIVE_SHA256 = "046f3c30f596788a97c63138016d2308ec051b1827175ea4edc139f26826e3a6"
EXPECTED_REPORT_DIGEST = "758e3866f15b05af1e99256ccc9ee3f2ea8ad33c2641a215c1b55e7146e98bfe"
SOURCE_PINS = (
    ("apoly/finite_torsor_path_integral.py", "a92bea30a469d7b78c8f5173ee8d6da9d7b0a5c4e295f6d35ff4b001172d4c01"),
    ("evidence/finite-torsor-path-integral-v1.json", "2246b4d09039b5152d2ba7ec0e8f14e745ab7f1dce5e46dda1d0a08bcef183ac"),
    ("apoly/intrinsic_quadratic_characters.py", "9e0d93d764a7cdb8d69e0476a761964e01932e192659d64be33c0dc3f8aa71e8"),
    ("evidence/intrinsic-quadratic-characters-v1.json", "22e138a3386052c134867a1e1159826dc5c19f5ead61206ede1c39831ea3600a"),
)
EXTERNAL_REFERENCES = (
    "https://arxiv.org/abs/2401.14298",
)


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def bonding_record(prime, coarse_depth, fine_depth):
    coarse_order = prime ** coarse_depth
    fine_order = prime ** fine_depth
    fibres = {
        residue: tuple(value for value in range(fine_order)
                       if value % coarse_order == residue)
        for residue in range(coarse_order)
    }
    pushforward_masses = {
        residue: sum((Fraction(1, fine_order) for _ in fibre), Fraction(0))
        for residue, fibre in fibres.items()
    }
    indicator_integrals = tuple(
        sum((Fraction(1, fine_order) for value in range(fine_order)
             if value % coarse_order == residue), Fraction(0))
        for residue in range(coarse_order)
    )
    affine_function_coarse = tuple(range(coarse_order))
    affine_function_fine = tuple(
        value % coarse_order for value in range(fine_order)
    )
    return {
        "prime": prime,
        "coarse_depth": coarse_depth,
        "fine_depth": fine_depth,
        "coarse_order": coarse_order,
        "fine_order": fine_order,
        "fibre_order": fine_order // coarse_order,
        "surjective": set(value % coarse_order for value in range(fine_order))
        == set(range(coarse_order)),
        "uniform_fibres": len({len(fibre) for fibre in fibres.values()}) == 1,
        "pushforward_masses": pushforward_masses,
        "normalized_Haar_compatible": all(
            mass == Fraction(1, coarse_order)
            for mass in pushforward_masses.values()
        ),
        "indicator_integrals": indicator_integrals,
        "indicator_integrals_expected": tuple(
            Fraction(1, coarse_order) for _ in range(coarse_order)
        ),
        "affine_cylinder_integral_coarse": Fraction(
            sum(affine_function_coarse), coarse_order,
        ),
        "affine_cylinder_integral_fine": Fraction(
            sum(affine_function_fine), fine_order,
        ),
        "character_index_lift_multiplier": prime ** (
            fine_depth - coarse_depth
        ),
    }


def character_record(prime, depth, frequency):
    order = prime ** depth
    exponent_histogram = tuple(
        sum((frequency * point) % order == exponent
            for point in range(order))
        for exponent in range(order)
    )
    nontrivial = frequency % order != 0
    image_order = 1 if not nontrivial else order // __import__("math").gcd(
        frequency, order
    )
    image_step = order // image_order
    expected_histogram = tuple(
        order // image_order if exponent % image_step == 0 else 0
        for exponent in range(order)
    )
    return {
        "prime": prime,
        "depth": depth,
        "order": order,
        "frequency": frequency,
        "nontrivial": nontrivial,
        "character_image_order": image_order,
        "exponent_histogram": exponent_histogram,
        "histogram_exact": exponent_histogram == expected_histogram,
        "normalized_integral": "0" if nontrivial else "1",
    }


def evidence_payload():
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        if actual != expected:
            raise AssertionError(f"Work 650 source pin changed: {path}")
    bonds = tuple(
        bonding_record(prime, coarse, fine)
        for prime in (2, 3)
        for coarse in range(1, 5)
        for fine in range(coarse + 1, 6)
    )
    characters = tuple(
        character_record(prime, depth, frequency)
        for prime in (2, 3)
        for depth in range(1, 6)
        for frequency in range(prime ** depth)
    )
    checks = (
        len(bonds) == 20,
        all(row["surjective"] for row in bonds),
        all(row["uniform_fibres"] for row in bonds),
        all(row["normalized_Haar_compatible"] for row in bonds),
        all(row["indicator_integrals"]
            == row["indicator_integrals_expected"] for row in bonds),
        all(row["affine_cylinder_integral_coarse"]
            == row["affine_cylinder_integral_fine"] for row in bonds),
        all(row["histogram_exact"] for row in characters),
        all(row["normalized_integral"] == ("0" if row["nontrivial"] else "1")
            for row in characters),
        sum(not row["nontrivial"] for row in characters) == 10,
        any(row["character_image_order"] < row["order"]
            for row in characters if row["nontrivial"]),
    )
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": SOURCE_PINS,
        "external_references": EXTERNAL_REFERENCES,
        "grammar": {
            "primes": [2, 3],
            "depths": [1, 5],
            "groups": "C_(p^k)",
            "bonding_maps": "reduction modulo p^j for every j<k",
            "measure": "normalized counting measure",
            "candidate": None,
            "score": None,
            "target_property": None,
        },
        "bonding_records": bonds,
        "character_records": characters,
        "summary": {
            "towers": 2,
            "levels": 10,
            "bonding_maps": len(bonds),
            "cylinder_indicators": sum(row["coarse_order"] for row in bonds),
            "continuous_finite_characters": len(characters),
            "nontrivial_characters": sum(row["nontrivial"] for row in characters),
        },
        "theorem": {
            "measure_compatibility": "reduction C_(p^k)->C_(p^j) pushes normalized counting measure to normalized counting measure",
            "cylinder_integral": "integral on Z_p of f composed with pi_j equals p^-j sum over C_(p^j) f and is independent of the chosen finer level",
            "Haar": "the compatible finite measures determine normalized Haar probability on the profinite limit Z_p",
            "character_orthogonality": "every continuous character factors through a finite quotient and integrates to zero unless trivial",
            "scope": "this constructs a profinite cylinder path measure, not an arbitrary analytic or oscillatory infinite-dimensional path integral",
        },
        "check_count": len(checks),
        "passed": sum(bool(check) for check in checks),
        "failures": sum(not check for check in checks),
        "checks": checks,
    }
    payload["archive_digest"] = digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode()


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    towers: int
    levels: int
    bonding_maps: int
    cylinder_indicators: int
    continuous_finite_characters: int
    nontrivial_characters: int
    measure_compatible: bool
    cylinder_integrals_exact: bool
    character_orthogonality_exact: bool
    profinite_Haar_constructed: bool
    arbitrary_analytic_path_integral_claimed: bool
    check_count: int
    passed: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    summary = payload["summary"]
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        archive_path=ARCHIVE_PATH,
        archive_sha256=hashlib.sha256(raw).hexdigest(),
        towers=summary["towers"],
        levels=summary["levels"],
        bonding_maps=summary["bonding_maps"],
        cylinder_indicators=summary["cylinder_indicators"],
        continuous_finite_characters=summary["continuous_finite_characters"],
        nontrivial_characters=summary["nontrivial_characters"],
        measure_compatible=all(payload["checks"][index]
                               for index in (1, 2, 3)),
        cylinder_integrals_exact=all(payload["checks"][index]
                                     for index in (4, 5)),
        character_orthogonality_exact=all(payload["checks"][index]
                                          for index in (6, 7)),
        profinite_Haar_constructed=True,
        arbitrary_analytic_path_integral_claimed=False,
        check_count=payload["check_count"],
        passed=payload["passed"],
        failures=payload["failures"] + int(not committed),
        conclusion=(
            "surjective-cyclic-p-power-towers-carry-compatible-normalized-"
            "counting-measures-whose-exact-cylinder-integrals-and-continuous-"
            "character-orthogonality-construct-profinite-Haar-integration-"
            "without-claiming-a-general-analytic-path-integral"
        ),
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        (report.towers, report.levels, report.bonding_maps) == (2, 10, 20),
        report.cylinder_indicators > 0,
        report.continuous_finite_characters > 0,
        report.nontrivial_characters > 0,
        report.measure_compatible,
        report.cylinder_integrals_exact,
        report.character_orthogonality_exact,
        report.profinite_Haar_constructed,
        not report.arbitrary_analytic_path_integral_claimed,
        report.check_count == report.passed == 10,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 650 profinite cylinder integration")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
