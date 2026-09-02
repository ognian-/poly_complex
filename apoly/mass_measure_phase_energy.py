"""Work 861: exact atomic mass-measure phase energy and observer loss."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import argparse
import hashlib
import itertools
import json
from pathlib import Path

from lozenge_curvature_adapter import canonical, digest, seal


IDENTIFIER = "Coh_poly/work861-mass-measure-phase-energy/v1"
ARCHIVE_PATH = "evidence/mass-measure-phase-energy-v1.json"
EXPECTED_ARCHIVE_SHA256 = "97825f58e26251f5ca2c558d82cd14290b028b9bc2a1ee6b22882de794f3c2e8"
EXPECTED_REPORT_DIGEST = "8b072b1b6f220dc7eee9bb3b117fd0ca8c970e721d001f26482f7e5b43fd2b0a"


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def phase_vector(half_phase):
    """Exact exp(pi*i*phi) for phi=half_phase/2."""
    return ((1, 0), (0, 1), (-1, 0), (0, -1))[half_phase % 4]


def measure_record(atoms):
    """Atoms are (positive integer mass, half-phase integer)."""
    mass = sum(weight for weight, _ in atoms)
    real = sum(weight * phase_vector(phase)[0] for weight, phase in atoms)
    imag = sum(weight * phase_vector(phase)[1] for weight, phase in atoms)
    energy = mass * mass - real * real - imag * imag
    pair_energy = 0
    for i, (left_weight, left_phase) in enumerate(atoms):
        left = phase_vector(left_phase)
        for right_weight, right_phase in atoms[i + 1:]:
            right = phase_vector(right_phase)
            cosine = left[0] * right[0] + left[1] * right[1]
            pair_energy += 2 * left_weight * right_weight * (1 - cosine)
    return {
        "atoms": tuple({"weight": weight, "phase": f"{phase}/2"}
                       for weight, phase in atoms),
        "mass": mass,
        "central_charge": (real, imag),
        "phase_energy": energy,
        "pair_energy": pair_energy,
        "identity_exact": energy == pair_energy,
        "BPS_nonnegative": energy >= 0,
        "single_support_mod_two": len({phase % 4 for _, phase in atoms}) == 1,
        "literal_single_support": len({phase for _, phase in atoms}) == 1,
    }


def laplacian(weights):
    mass = sum(weights)
    return tuple(tuple(
        mass * weights[i] - weights[i] * weights[j] if i == j
        else -weights[i] * weights[j]
        for j in range(len(weights))) for i in range(len(weights)))


def mat_vec(matrix, vector):
    return tuple(sum(row[j] * vector[j] for j in range(len(vector)))
                 for row in matrix)


def evidence_payload():
    panels = 0
    identity_passes = 0
    nonnegative_passes = 0
    zero_panels = 0
    zero_mod_two = 0
    unwrapped_zero_panels = 0
    unwrapped_literal = 0
    phases = (-2, -1, 0, 1, 2, 3)
    for length in (1, 2, 3):
        for phase_tuple in itertools.product(phases, repeat=length):
            for weights in itertools.product((1, 2, 3), repeat=length):
                row = measure_record(tuple(zip(weights, phase_tuple)))
                panels += 1
                identity_passes += int(row["identity_exact"])
                nonnegative_passes += int(row["BPS_nonnegative"])
                if row["phase_energy"] == 0:
                    zero_panels += 1
                    zero_mod_two += int(row["single_support_mod_two"])
                if max(phase_tuple) - min(phase_tuple) < 4 and row["phase_energy"] == 0:
                    unwrapped_zero_panels += 1
                    unwrapped_literal += int(row["literal_single_support"])

    two_atom = measure_record(((1, 0), (1, 1)))
    wrapped = measure_record(((1, 0), (1, 4)))
    collision_left = measure_record(((1, 0), (1, 2)))
    collision_right = measure_record(((1, 1), (1, 3)))
    weights = (1, 2, 3)
    L = laplacian(weights)
    constant_kernel = mat_vec(L, (1, 1, 1))
    quadratic = sum((1, -1, 2)[i] * L[i][j] * (1, -1, 2)[j]
                    for i in range(3) for j in range(3))

    checks = {
        "all_atomic_identities_exact": identity_passes == panels,
        "all_atomic_BPS_energies_nonnegative": nonnegative_passes == panels,
        "six_thousand_one_hundred_seventy_four_panels": panels == 6174,
        "all_zero_energies_single_mod_two": zero_panels == zero_mod_two,
        "unwrapped_zero_forces_literal_single_phase": unwrapped_zero_panels == unwrapped_literal,
        "two_atom_fixture_energy_two": two_atom["phase_energy"] == two_atom["pair_energy"] == 2,
        "wrapped_false_harmonic_zero": wrapped["phase_energy"] == 0 and not wrapped["literal_single_support"],
        "wrapped_phase_is_mod_two_single": wrapped["single_support_mod_two"],
        "mass_Z_collision": (
            collision_left["mass"] == collision_right["mass"]
            and collision_left["central_charge"] == collision_right["central_charge"]
        ),
        "collision_measures_distinct": collision_left["atoms"] != collision_right["atoms"],
        "collision_energy_also_equal": collision_left["phase_energy"] == collision_right["phase_energy"],
        "weighted_Laplacian_constant_kernel": constant_kernel == (0, 0, 0),
        "weighted_Laplacian_positive_probe": quadratic > 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_status": "derived conditional identity for any positive mass measure satisfying the paper's proposed moment formulas",
        "law": {
            "energy": "E_phase=m^2-|Z|^2",
            "measure_form": "integral integral (1-cos(pi(phi-psi))) dmu(phi)dmu(psi)",
            "atomic_form": "4 sum_(i<j) a_i a_j sin^2(pi(phi_i-phi_j)/2)",
            "local_Hessian": "2*pi^2*(m*diag(a)-a*a^T) along an aligned phase chart",
        },
        "enumeration": {
            "panels": panels,
            "identity_passes": identity_passes,
            "nonnegative_passes": nonnegative_passes,
            "zero_energy_panels": zero_panels,
            "zero_single_mod_two": zero_mod_two,
            "unwrapped_zero_panels": unwrapped_zero_panels,
            "unwrapped_literal_single_phase": unwrapped_literal,
        },
        "two_atom_fixture": two_atom,
        "wrapped_false_harmonic": wrapped,
        "mass_central_charge_collision": (collision_left, collision_right),
        "local_weighted_Laplacian": {"weights": weights, "matrix": L,
                                       "constant_kernel": constant_kernel,
                                       "positive_probe": quadratic},
        "scope_warning": "E_phase is a derived observer, not a paper-defined flow energy; without an unwrapped phase window it detects alignment only modulo two and it does not reconstruct the mass measure",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    atomic_panels: int
    zero_energy_panels: int
    wrapped_false_zero: bool
    mass_Z_collision: bool
    local_Laplacian_kernel: bool
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    enumeration = payload["enumeration"]
    checks = payload["checks"]
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        enumeration["panels"], enumeration["zero_energy_panels"],
        checks["wrapped_false_harmonic_zero"], checks["mass_Z_collision"],
        checks["weighted_Laplacian_constant_kernel"],
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "mass-measures-carry-a-phase-Laplacian-observer-that-strictly-refines-mass-and-central-charge-only-with-based-phase-guards",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        report.atomic_panels == 6174,
        report.zero_energy_panels > 0,
        report.wrapped_false_zero and report.mass_Z_collision,
        report.local_Laplacian_kernel,
        report.checks == report.passed == 13,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 861 mass measure phase energy", checks, report))
    return report


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())
    print(json.dumps(canonical(self_check(not args.no_freeze, not args.write)), indent=2))


if __name__ == "__main__":
    main()
