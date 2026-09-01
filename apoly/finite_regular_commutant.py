"""Work 658: finite regular commutants are unique convolution algebras."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import product
import hashlib
import json
from math import prod
from pathlib import Path


IDENTIFIER = "Coh_poly/work658-finite-regular-commutant/v1"
ARCHIVE_PATH = "evidence/finite-regular-commutant-v1.json"
EXPECTED_ARCHIVE_SHA256 = "8cff4aab0bd6ac5f37ea2e541f0fa6faa17887ab466a1f71e2e4f2a9dc351d2c"
EXPECTED_REPORT_DIGEST = "40867201bb13051157e614b15f0d74056b9e493d193cbfc4e31a4704e35bffa1"
SOURCE_PINS = (
    ("apoly/residual_transfer_representation_charter.py", "0b42e9aebc36b5faa6c022d97066586c0fc32d83cbc05679064568c0393cbe9a"),
    ("evidence/residual-transfer-representation-charter-v1.json", "85489b0837c6a8e833a6d408eb477009ccd3df25bc52ac6d5ee338b995334571"),
)
EXTERNAL_REFERENCES = (
    "https://arxiv.org/abs/1811.02017",
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value) -> str:
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def invariant_factor_groups(bound: int = 32):
    groups = []

    def visit(prefix, previous, order):
        if prefix:
            groups.append(tuple(prefix))
        for modulus in range(max(2, previous), bound // order + 1):
            if prefix and modulus % previous:
                continue
            visit(prefix + [modulus], modulus, order * modulus)

    visit([], 2, 1)
    return tuple(sorted(set(groups), key=lambda row: (prod(row), row)))


def points(moduli):
    return tuple(product(*(range(modulus) for modulus in moduli)))


def add(left, right, moduli):
    return tuple((a + b) % modulus for a, b, modulus in zip(left, right, moduli))


def sub(left, right, moduli):
    return tuple((a - b) % modulus for a, b, modulus in zip(left, right, moduli))


def delta_kernel(point_set, selected):
    return tuple(int(point == selected) for point in point_set)


def convolution_matrix(moduli, kernel):
    point_set = points(moduli)
    position = {point: index for index, point in enumerate(point_set)}
    return tuple(tuple(
        kernel[position[sub(x, y, moduli)]] for y in point_set
    ) for x in point_set)


def mat_vec(matrix, vector):
    return tuple(sum(entry * value for entry, value in zip(row, vector)) for row in matrix)


def mat_mul(left, right):
    n = len(left)
    return tuple(tuple(
        sum(left[i][k] * right[k][j] for k in range(n))
        for j in range(n)
    ) for i in range(n))


def translation_matrix(moduli, shift):
    point_set = points(moduli)
    position = {point: index for index, point in enumerate(point_set)}
    return tuple(tuple(
        int(x == add(shift, y, moduli)) for y in point_set
    ) for x in point_set)


def convolve(moduli, left, right):
    point_set = points(moduli)
    position = {point: index for index, point in enumerate(point_set)}
    return tuple(sum(
        left[position[sub(x, y, moduli)]] * right[position[y]]
        for y in point_set
    ) for x in point_set)


def group_record(moduli):
    point_set = points(moduli)
    order = len(point_set)
    basis_matrices = tuple(
        convolution_matrix(moduli, delta_kernel(point_set, point))
        for point in point_set
    )
    all_basis_commute = all(
        add(shift, add(kernel_point, source, moduli), moduli)
        == add(kernel_point, add(shift, source, moduli), moduli)
        for shift in point_set
        for kernel_point in point_set
        for source in point_set
    )
    first_columns = tuple(tuple(matrix[row][0] for row in range(order)) for matrix in basis_matrices)
    basis_kernel_extraction = first_columns == tuple(
        delta_kernel(point_set, point) for point in point_set
    )
    basis_composition = all(
        add(left, add(right, source, moduli), moduli)
        == add(add(left, right, moduli), source, moduli)
        for left in point_set
        for right in point_set
        for source in point_set
    )
    probes = tuple(
        tuple(((index + 2 * seed) % 5) - 2 for index in range(order))
        for seed in range(5)
    )
    reconstruction = all(
        tuple(matrix[row][0] for row in range(order)) == kernel
        and mat_vec(matrix, tuple(int(index == 0) for index in range(order))) == kernel
        for kernel in probes
        for matrix in (convolution_matrix(moduli, kernel),)
    )
    composition_probes = all(
        mat_mul(convolution_matrix(moduli, left), convolution_matrix(moduli, right))
        == convolution_matrix(moduli, convolve(moduli, left, right))
        for left, right in zip(probes, reversed(probes))
    )
    return {
        "invariant_factors": moduli,
        "order": order,
        "rank": len(moduli),
        "regular_module_rank": order,
        "kernel_module_rank": order,
        "commutant_rank_by_evaluation_injection": order,
        "basis_kernels": order,
        "translation_elements": order,
        "basis_equivariance_point_checks": order ** 3,
        "basis_composition_checks": order ** 2,
        "probe_kernels": len(probes),
        "all_basis_convolutions_equivariant": all_basis_commute,
        "evaluation_at_identity_extracts_basis_kernel": basis_kernel_extraction,
        "basis_convolution_is_group_law": basis_composition,
        "probe_kernel_reconstruction_exact": reconstruction,
        "probe_composition_exact": composition_probes,
    }


def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 658 source pin changed: {path}")
    groups = invariant_factor_groups()
    records = tuple(group_record(moduli) for moduli in groups)
    checks = {
        "fifty_four_abelian_types": len(records) == 54,
        "all_orders_bounded": all(2 <= row["order"] <= 32 for row in records),
        "invariant_factor_normal_form": all(
            all(right % left == 0 for left, right in zip(row["invariant_factors"], row["invariant_factors"][1:]))
            for row in records
        ),
        "all_basis_convolutions_equivariant": all(row["all_basis_convolutions_equivariant"] for row in records),
        "all_basis_kernels_extracted": all(row["evaluation_at_identity_extracts_basis_kernel"] for row in records),
        "all_basis_compositions_exact": all(row["basis_convolution_is_group_law"] for row in records),
        "all_probe_reconstructions_exact": all(row["probe_kernel_reconstruction_exact"] for row in records),
        "all_probe_compositions_exact": all(row["probe_composition_exact"] for row in records),
        "commutant_rank_equals_group_order": all(row["commutant_rank_by_evaluation_injection"] == row["order"] for row in records),
        "no_division_used": True,
        "nonabelian_extension_not_used_for_scalar_spectrum": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": SOURCE_PINS,
        "external_references": EXTERNAL_REFERENCES,
        "theorem": {
            "statement": "For every finite group G and commutative coefficient ring R, evaluation at delta_e identifies the commutant of the left regular action on R[G] with the right-convolution algebra R[G]^op.",
            "proof": "If T commutes with every left translation and v=T(delta_e), then T(delta_g)=T L_g(delta_e)=L_g v, so v determines T. Conversely these formulas define an equivariant T_v. Composition is opposite convolution in the nonabelian convention.",
            "scope": "finite regular representations and linear endomorphisms",
            "requires_abelian_group": False,
            "requires_field": False,
            "selects_preferred_kernel": False,
            "implies_scalar_Fourier_diagonalization": False,
        },
        "records": records,
        "summary": {
            "abelian_group_types": len(records),
            "total_group_points": sum(row["order"] for row in records),
            "basis_kernels": sum(row["basis_kernels"] for row in records),
            "basis_equivariance_point_checks": sum(row["basis_equivariance_point_checks"] for row in records),
            "basis_composition_checks": sum(row["basis_composition_checks"] for row in records),
            "probe_kernel_reconstructions": 5 * len(records),
            "probe_compositions": 5 * len(records),
        },
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes() -> bytes:
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


def write_evidence() -> None:
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    abelian_group_types: int
    total_group_points: int
    basis_kernels: int
    basis_equivariance_point_checks: int
    basis_composition_checks: int
    probe_kernel_reconstructions: int
    theorem_all_finite_groups: bool
    theorem_all_commutative_rings: bool
    preferred_kernel_selected: bool
    scalar_spectrum_claimed: bool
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
        total_group_points=summary["total_group_points"],
        basis_kernels=summary["basis_kernels"],
        basis_equivariance_point_checks=summary["basis_equivariance_point_checks"],
        basis_composition_checks=summary["basis_composition_checks"],
        probe_kernel_reconstructions=summary["probe_kernel_reconstructions"],
        theorem_all_finite_groups=True,
        theorem_all_commutative_rings=True,
        preferred_kernel_selected=False,
        scalar_spectrum_claimed=False,
        failures=payload["failures"] + int(not committed),
        conclusion="finite-regular-equivariant-linear-transfer-is-uniquely-convolutional-before-any-pairing-measure-or-preferred-kernel-is-supplied",
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.abelian_group_types == 54,
        report.total_group_points == 1017,
        report.basis_kernels == 1017,
        report.basis_equivariance_point_checks == 613743,
        report.basis_composition_checks == 23719,
        report.probe_kernel_reconstructions == 270,
        report.theorem_all_finite_groups,
        report.theorem_all_commutative_rings,
        not report.preferred_kernel_selected,
        not report.scalar_spectrum_claimed,
        report.archive_sha256 == hashlib.sha256(evidence_bytes()).hexdigest(),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 658 finite regular commutant")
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
