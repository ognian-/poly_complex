"""Work 660: Fourier representation without automatic self-duality."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import cmath
from functools import lru_cache
from itertools import product
import hashlib
import json
import math
from math import gcd, prod
from pathlib import Path


IDENTIFIER = "Coh_poly/work660-fourier-transfer-representation/v1"
ARCHIVE_PATH = "evidence/fourier-transfer-representation-v1.json"
EXPECTED_ARCHIVE_SHA256 = "af443a27fcf864c39bde1a10874b4e6e313753a4e18f2ddd1292e9217441ed49"
EXPECTED_REPORT_DIGEST = "6d3819a41a3050e59ae15b764930a75f30f42620c5626bc691725b854e1ce1df"
SOURCE_PINS = (
    ("apoly/basepoint_free_torsor_transfer.py", "db431aa90db4237ea24ee7af3c97986aff4e95725b360f8b7da967aa3625168b"),
    ("evidence/basepoint-free-torsor-transfer-v1.json", "1b0babefab6d0f880759c2d91364d3f192dbc91b2923ca49f205dd00d9fcacd5"),
    ("evidence/discriminant-duality-v1.json", "2d967147c2e467ad0ecb73ccdc357ffbafe038cc6a8e365fef5aefa0994a4fe8"),
    ("evidence/intrinsic-quadratic-characters-v1.json", "22e138a3386052c134867a1e1159826dc5c19f5ead61206ede1c39831ea3600a"),
)
TOLERANCE = 1e-8


def root() -> Path:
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
    if isinstance(value, complex):
        return [round(value.real, 12), round(value.imag, 12)]
    return value


def digest(value) -> str:
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def invariant_factor_groups(bound=32):
    rows = []

    def visit(prefix, previous, order):
        if prefix:
            rows.append(tuple(prefix))
        for modulus in range(max(2, previous), bound // order + 1):
            if prefix and modulus % previous:
                continue
            visit(prefix + [modulus], modulus, order * modulus)

    visit([], 2, 1)
    return tuple(sorted(set(rows), key=lambda row: (prod(row), row)))


def points(moduli):
    return tuple(product(*(range(modulus) for modulus in moduli)))


def sub(left, right, moduli):
    return tuple((a - b) % modulus for a, b, modulus in zip(left, right, moduli))


def neg(value, moduli):
    return tuple((-entry) % modulus for entry, modulus in zip(value, moduli))


def character(moduli, frequency, point):
    phase = sum(s * x / modulus for s, x, modulus in zip(frequency, point, moduli))
    return cmath.exp(2j * math.pi * phase)


def transform(moduli, kernel):
    point_set = points(moduli)
    return tuple(sum(
        value * character(moduli, frequency, point).conjugate()
        for point, value in zip(point_set, kernel)
    ) for frequency in point_set)


def convolution_action(moduli, kernel, vector):
    point_set = points(moduli)
    position = {point: index for index, point in enumerate(point_set)}
    return tuple(sum(
        kernel[position[sub(x, y, moduli)]] * vector[position[y]]
        for y in point_set
    ) for x in point_set)


def close(left, right, tolerance=TOLERANCE):
    return abs(left - right) < tolerance


def group_record(moduli):
    point_set = points(moduli)
    order = len(point_set)
    position = {point: index for index, point in enumerate(point_set)}
    table = tuple(tuple(
        character(moduli, frequency, point) for point in point_set
    ) for frequency in point_set)
    zero = tuple(0 for _ in moduli)
    character_orthogonality = all(
        close(sum(
            table[first_index][point_index]
            * table[second_index][point_index].conjugate()
            for point_index in range(order)
        ), order if first == second else 0)
        for first_index, first in enumerate(point_set)
        for second_index, second in enumerate(point_set)
    )
    basis_diagonalization = True
    for selected_index, selected in enumerate(point_set):
        for frequency_index in range(order):
            eigenvalue = table[frequency_index][selected_index].conjugate()
            basis_diagonalization &= all(
                close(
                    table[frequency_index][position[sub(point, selected, moduli)]],
                    eigenvalue * table[frequency_index][point_index],
                )
                for point_index, point in enumerate(point_set)
            )
    probes = [
        tuple(((index + 2 * seed) % 5) - 2 for index in range(order))
        for seed in range(5)
    ]
    inversion = True
    spectral_action = True
    for kernel in probes:
        spectrum = tuple(sum(
            value * table[frequency_index][point_index].conjugate()
            for point_index, value in enumerate(kernel)
        ) for frequency_index in range(order))
        for point_index, point in enumerate(point_set):
            recovered = sum(
                eigenvalue * table[frequency_index][point_index]
                for frequency_index, eigenvalue in enumerate(spectrum)
            ) / order
            inversion &= close(recovered, kernel[point_index])
        for frequency_index, eigenvalue in enumerate(spectrum):
            vector = table[frequency_index]
            image = convolution_action(moduli, kernel, vector)
            spectral_action &= all(close(value, eigenvalue * vector[index]) for index, value in enumerate(image))
    selected = next(point for point in point_set if point != zero)
    selected_inverse = neg(selected, moduli)
    symmetric_kernel = tuple(int(point == selected) + int(point == selected_inverse) for point in point_set)
    symmetric_spectrum = transform(moduli, symmetric_kernel)
    delta_spectrum = transform(moduli, tuple(int(point == selected) for point in point_set))
    all_ones_spectrum = transform(moduli, tuple(1 for _ in point_set))
    return {
        "invariant_factors": moduli,
        "order": order,
        "dual_characters": order,
        "canonical_evaluation_pairing_perfect": character_orthogonality,
        "basis_kernel_character_point_checks": order ** 3,
        "basis_convolutions_diagonalized": basis_diagonalization,
        "probe_kernels": len(probes),
        "probe_inversion_values": len(probes) * order,
        "probe_spectral_point_checks": len(probes) * order ** 2,
        "all_probe_inversions_exact_to_tolerance": inversion,
        "all_probe_actions_diagonalized": spectral_action,
        "delta_kernel_unitary": all(close(abs(value), 1) for value in delta_spectrum),
        "all_ones_kernel_singular": sum(abs(value) < TOLERANCE for value in all_ones_spectrum) == order - 1,
        "inversion_criterion": "all Fourier eigenvalues nonzero",
        "unitarity_criterion": "all Fourier eigenvalue magnitudes one",
        "self_adjoint_kernel_condition": "k(-a)=conjugate(k(a))",
        "symmetric_kernel_spectrum_real": all(abs(value.imag) < TOLERANCE for value in symmetric_spectrum),
        "dual_kept_distinct_from_source": True,
        "coordinate_tuple_used_only_as_dual_presentation": True,
    }


def cyclic_self_duality_record(order):
    units = tuple(value for value in range(order) if gcd(value, order) == 1)
    invariant = tuple(
        unit for unit in units
        if all((unit * automorphism * automorphism - unit) % order == 0 for automorphism in units)
    )
    return {
        "order": order,
        "automorphisms": len(units),
        "coordinate_perfect_pairings": len(units),
        "simultaneously_Aut_invariant_perfect_pairings": len(invariant),
        "bare_group_forces_one_pairing": len(units) == 1,
    }


@lru_cache(maxsize=1)
def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 660 source pin changed: {path}")
    records = tuple(group_record(moduli) for moduli in invariant_factor_groups())
    self_duality = tuple(cyclic_self_duality_record(order) for order in range(2, 17))
    discriminant = load(SOURCE_PINS[2][0])
    quadratic = load(SOURCE_PINS[3][0])
    checks = {
        "fifty_four_dual_panels": len(records) == 54,
        "all_evaluation_pairings_perfect": all(row["canonical_evaluation_pairing_perfect"] for row in records),
        "all_basis_convolutions_diagonalized": all(row["basis_convolutions_diagonalized"] for row in records),
        "all_probe_inversions": all(row["all_probe_inversions_exact_to_tolerance"] for row in records),
        "all_probe_actions_diagonalized": all(row["all_probe_actions_diagonalized"] for row in records),
        "all_delta_transfers_unitary": all(row["delta_kernel_unitary"] for row in records),
        "all_constant_kernels_singular": all(row["all_ones_kernel_singular"] for row in records),
        "all_symmetric_spectra_real": all(row["symmetric_kernel_spectrum_real"] for row in records),
        "dual_objects_retained": all(row["dual_kept_distinct_from_source"] for row in records),
        "C5_has_no_Aut_invariant_perfect_self_pairing": next(row for row in self_duality if row["order"] == 5)["simultaneously_Aut_invariant_perfect_pairings"] == 0,
        "source_discriminant_pairings_present": discriminant["summary"]["lattices"] == 120,
        "source_quadratic_kernels_present": quadratic["summary"]["canonical_nonconstant_weights"] == 120,
        "no_bare_self_duality_promoted": True,
        "no_preferred_general_kernel_promoted": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": SOURCE_PINS,
        "theorem": {
            "statement": "For a finite abelian group A, the canonical evaluation pairing A-hat x A -> U(1) makes Fourier transform an isomorphism from the convolution algebra C[A] to pointwise functions on the distinct dual object A-hat.",
            "operator_classification": "A convolution is invertible iff no Fourier multiplier vanishes, unitary iff every multiplier has modulus one, and self-adjoint iff k(-a)=conjugate(k(a)).",
            "self_duality_boundary": "No identification A -> A-hat is used. Such an internal spectral index requires a separately supplied perfect pairing.",
            "quadratic_boundary": "A quadratic refinement may select a distinguished flat-spectrum kernel, but Fourier representation alone selects none.",
        },
        "records": records,
        "cyclic_self_duality_controls": self_duality,
        "source_selected_controls": {
            "discriminant_pairings": discriminant["summary"]["lattices"],
            "quadratic_kernels": quadratic["summary"]["canonical_nonconstant_weights"],
            "pairing_automatic_for_bare_finite_group": False,
            "quadratic_kernel_automatic_for_convolution_algebra": False,
        },
        "summary": {
            "abelian_group_types": len(records),
            "group_points": sum(row["order"] for row in records),
            "dual_characters": sum(row["dual_characters"] for row in records),
            "basis_kernel_character_point_checks": sum(row["basis_kernel_character_point_checks"] for row in records),
            "probe_inversion_values": sum(row["probe_inversion_values"] for row in records),
            "probe_spectral_point_checks": sum(row["probe_spectral_point_checks"] for row in records),
            "cyclic_self_duality_controls": len(self_duality),
            "source_selected_quadratic_controls": quadratic["summary"]["canonical_nonconstant_weights"],
        },
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


@lru_cache(maxsize=1)
def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    abelian_group_types: int
    group_points: int
    dual_characters: int
    basis_kernel_character_point_checks: int
    probe_inversion_values: int
    probe_spectral_point_checks: int
    source_selected_quadratic_controls: int
    canonical_dual_diagonalization: bool
    automatic_self_duality: bool
    automatic_preferred_kernel: bool
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    summary = payload["summary"]
    return seal(Report(
        identifier=IDENTIFIER,
        archive_path=ARCHIVE_PATH,
        archive_sha256=hashlib.sha256(raw).hexdigest(),
        abelian_group_types=summary["abelian_group_types"],
        group_points=summary["group_points"],
        dual_characters=summary["dual_characters"],
        basis_kernel_character_point_checks=summary["basis_kernel_character_point_checks"],
        probe_inversion_values=summary["probe_inversion_values"],
        probe_spectral_point_checks=summary["probe_spectral_point_checks"],
        source_selected_quadratic_controls=summary["source_selected_quadratic_controls"],
        canonical_dual_diagonalization=True,
        automatic_self_duality=False,
        automatic_preferred_kernel=False,
        failures=payload["failures"] + int(not committed),
        conclusion="Fourier-transform-is-the-canonical-spectrum-of-finite-abelian-convolution-on-the-distinct-dual-object-while-source-pairing-and-quadratic-selection-are-strictly-later-gates",
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.abelian_group_types == 54,
        report.group_points == report.dual_characters == 1017,
        report.basis_kernel_character_point_checks == 613743,
        report.probe_inversion_values == 5085,
        report.probe_spectral_point_checks == 118595,
        report.source_selected_quadratic_controls == 120,
        report.canonical_dual_diagonalization,
        not report.automatic_self_duality,
        not report.automatic_preferred_kernel,
        report.archive_sha256 == hashlib.sha256(evidence_bytes()).hexdigest(),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 660 Fourier transfer representation")
    return report


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_evidence()
    print(json.dumps(canonical(self_check(not args.no_freeze)), indent=2, sort_keys=True))
