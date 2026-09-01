"""Work 647: intrinsic quadratic weights and exact finite Fourier transport."""
from __future__ import annotations

import cmath
from dataclasses import asdict, dataclass, replace
import hashlib
import json
import math
from pathlib import Path


IDENTIFIER = "Coh_poly/work647-intrinsic-quadratic-characters/v1"
ARCHIVE_PATH = "evidence/intrinsic-quadratic-characters-v1.json"
EXPECTED_ARCHIVE_SHA256 = "22e138a3386052c134867a1e1159826dc5c19f5ead61206ede1c39831ea3600a"
EXPECTED_REPORT_DIGEST = "a238676684865a9e6eac8f6ffff6df49837116ae738c6c06e4d73ed769b80e3f"
SOURCE_PINS = (
    ("apoly/discriminant_duality.py", "211af0b15e5d3ff445e500126adf48b33315fbdfb89c425f8fa370cee6adc182"),
    ("evidence/discriminant-duality-v1.json", "2d967147c2e467ad0ecb73ccdc357ffbafe038cc6a8e365fef5aefa0994a4fe8"),
    ("work-646.md", "76fbe130d031e55bffa811e27f39638aea375f60477e985b3dc67aa44007fcdd"),
)
EXTERNAL_REFERENCES = (
    "https://arxiv.org/abs/1108.0202",
)


def root():
    return Path(__file__).resolve().parents[1]


def load(path):
    return json.loads((root() / path).read_text())


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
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


def shifted_histogram(histogram, shift, modulus):
    answer = [0] * modulus
    for exponent, count in enumerate(histogram):
        answer[(exponent + shift) % modulus] += count
    return tuple(answer)


def complex_from_histogram(histogram):
    modulus = len(histogram)
    return sum(
        count * cmath.exp(2j * math.pi * exponent / modulus)
        for exponent, count in enumerate(histogram)
    )


def character_record(lattice):
    determinant = lattice["determinant"]
    cyclotomic_order = 2 * determinant
    q_values = tuple(
        row["q_numerator_mod_2det"] for row in lattice["elements"]
    )
    pairing = tuple(tuple(row) for row in
                    lattice["pairing_numerators_mod_det"])
    Gauss_histogram = [0] * cyclotomic_order
    for exponent in q_values:
        Gauss_histogram[exponent] += 1
    Gauss_histogram = tuple(Gauss_histogram)
    Gauss_value = complex_from_histogram(Gauss_histogram)

    complete_square = []
    magnitudes = []
    for source_index, source_q in enumerate(q_values):
        Fourier_histogram = [0] * cyclotomic_order
        for target_index, target_q in enumerate(q_values):
            exponent = (
                target_q - 2 * pairing[source_index][target_index]
            ) % cyclotomic_order
            Fourier_histogram[exponent] += 1
        Fourier_histogram = tuple(Fourier_histogram)
        predicted = shifted_histogram(
            Gauss_histogram, -source_q, cyclotomic_order,
        )
        complete_square.append(Fourier_histogram == predicted)
        magnitudes.append(abs(complex_from_histogram(Fourier_histogram)))

    weight_nonconstant = len(set(q_values)) > 1
    expected_magnitude = math.sqrt(determinant)
    return {
        "Gram": lattice["Gram"],
        "group_order": determinant,
        "Smith_torsion_invariants": lattice["Smith_torsion_invariants"],
        "cyclotomic_order": cyclotomic_order,
        "quadratic_weight_histogram": Gauss_histogram,
        "quadratic_weight_nonconstant": weight_nonconstant,
        "complete_square_all_characters": all(complete_square),
        "Fourier_coefficients_nonzero": all(value > 1e-9 for value in magnitudes),
        "Fourier_flat_magnitude": all(
            abs(value - expected_magnitude) < 1e-8 for value in magnitudes
        ),
        "Gauss_norm_squared": round(abs(Gauss_value) ** 2, 12),
        "Gauss_norm_squared_expected": determinant,
        "Gauss_norm_exact_to_tolerance": abs(
            abs(Gauss_value) ** 2 - determinant
        ) < 1e-8,
        "Fourier_transform_law": (
            "hat(w)(s)=exp(-pi i q(s)) Gauss(q)"
        ),
    }


def evidence_payload():
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        if actual != expected:
            raise AssertionError(f"Work 647 source pin changed: {path}")
    source = load("evidence/discriminant-duality-v1.json")
    rows = tuple(character_record(row) for row in source["lattice_records"])
    nontrivial = [row for row in rows if row["group_order"] > 1]
    selected_source = source["selected_controls"][
        "first_same_group_different_quadratic_form"
    ]
    by_Gram = {tuple(tuple(part) for part in row["Gram"]): row for row in rows}
    left = by_Gram[tuple(tuple(part) for part in selected_source["left"]["Gram"])]
    right = by_Gram[tuple(tuple(part) for part in selected_source["right"]["Gram"])]
    checks = (
        len(rows) == len(source["lattice_records"]),
        all(row["complete_square_all_characters"] for row in rows),
        all(row["Fourier_coefficients_nonzero"] for row in rows),
        all(row["Fourier_flat_magnitude"] for row in rows),
        all(row["Gauss_norm_exact_to_tolerance"] for row in rows),
        all(row["quadratic_weight_nonconstant"] for row in nontrivial),
        all(not row["quadratic_weight_nonconstant"]
            for row in rows if row["group_order"] == 1),
        left["Smith_torsion_invariants"] == right["Smith_torsion_invariants"],
        left["quadratic_weight_histogram"]
        != right["quadratic_weight_histogram"],
        all(row["Gauss_norm_squared_expected"] == row["group_order"]
            for row in rows),
    )
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": SOURCE_PINS,
        "external_references": EXTERNAL_REFERENCES,
        "weight_origin": {
            "formula": "w_L(x)=exp(pi i q_L(x))",
            "source": "the discriminant quadratic form of the even lattice",
            "diagnostic_character_chosen": False,
            "basis_choice_required": False,
            "preferred_nontrivial_character_chosen": False,
        },
        "records": rows,
        "selected_control": {
            "same_abstract_group": left["Smith_torsion_invariants"],
            "left": left,
            "right": right,
            "weight_histograms_differ": left["quadratic_weight_histogram"]
            != right["quadratic_weight_histogram"],
        },
        "summary": {
            "lattices": len(rows),
            "nontrivial_discriminant_groups": len(nontrivial),
            "canonical_nonconstant_weights": sum(
                row["quadratic_weight_nonconstant"] for row in rows
            ),
            "Fourier_coefficients": sum(row["group_order"] for row in rows),
            "flat_Fourier_panels": sum(row["Fourier_flat_magnitude"]
                                       for row in rows),
        },
        "theorem": {
            "intrinsic_weight": "an even lattice canonically supplies w_L(x)=exp(pi i q_L(x)) on its discriminant group",
            "complete_square": "hat(w_L)(s)=exp(-pi i q_L(s)) G(q_L)",
            "Gauss_norm": "perfectness of b_L gives |G(q_L)|^2=|A_L|",
            "nonconstant": "w_L is nonconstant on every nontrivial bounded discriminant group",
            "transport_gate": "another lineage receives this weight only through a proved pairing-preserving adapter",
            "no_preferred_mode": "the quadratic weight is canonical, but it does not select one preferred nontrivial character",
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
    lattices: int
    nontrivial_discriminant_groups: int
    canonical_nonconstant_weights: int
    Fourier_coefficients: int
    flat_Fourier_panels: int
    complete_square_exact: bool
    same_group_different_weight: bool
    diagnostic_character_chosen: bool
    weight_transported_to_XA_claimed: bool
    weight_transported_to_ETP_claimed: bool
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
        lattices=summary["lattices"],
        nontrivial_discriminant_groups=summary["nontrivial_discriminant_groups"],
        canonical_nonconstant_weights=summary["canonical_nonconstant_weights"],
        Fourier_coefficients=summary["Fourier_coefficients"],
        flat_Fourier_panels=summary["flat_Fourier_panels"],
        complete_square_exact=all(payload["checks"][index]
                                  for index in (1, 2, 3, 4)),
        same_group_different_weight=payload["selected_control"]
        ["weight_histograms_differ"],
        diagnostic_character_chosen=False,
        weight_transported_to_XA_claimed=False,
        weight_transported_to_ETP_claimed=False,
        check_count=payload["check_count"],
        passed=payload["passed"],
        failures=payload["failures"] + int(not committed),
        conclusion=(
            "the-even-lattice-discriminant-form-supplies-a-genuine-"
            "source-derived-nonconstant-quadratic-weight-whose-Fourier-"
            "transform-obeys-exact-completion-of-the-square-and-flat-Gauss-"
            "magnitude-without-transporting-that-weight-to-unpaired-lineages"
        ),
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.lattices == 120,
        report.nontrivial_discriminant_groups > 0,
        report.canonical_nonconstant_weights
        == report.nontrivial_discriminant_groups,
        report.Fourier_coefficients > report.lattices,
        report.flat_Fourier_panels == report.lattices,
        report.complete_square_exact,
        report.same_group_different_weight,
        not report.diagnostic_character_chosen,
        not report.weight_transported_to_XA_claimed,
        not report.weight_transported_to_ETP_claimed,
        report.check_count == report.passed == 10,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 647 intrinsic quadratic characters")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
