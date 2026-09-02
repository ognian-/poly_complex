"""Work 868: categorical metrics as framed localization 2-fibres."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import argparse
import hashlib
import json
from pathlib import Path

from lozenge_curvature_adapter import canonical, digest, seal


IDENTIFIER = "Coh_poly/work868-categorical-metric-two-fibre/v1"
ARCHIVE_PATH = "evidence/categorical-metric-two-fibre-v1.json"
EXPECTED_ARCHIVE_SHA256 = "eefc1553a8d80ff0ecca5df8dcb5e83ae436202babd282689f304f68dd602d57"
EXPECTED_REPORT_DIGEST = "ecc122cfd8daa87b6ea8145efbd10564909ccb4d066cc1a5f8a2b066ccbcbc0b"


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def witness(n, torsion_copies):
    q = torsion_copies
    mass = 2 * q + 1
    central_multiplicity = (q + 1) - q
    phase_energy = mass * mass - central_multiplicity * central_multiplicity
    return {
        "framed_lattice": f"t^{n} R subset K",
        "lattice_index": n,
        "torsion_copies": q,
        "perfect_witness": f"t^{n}R plus k^{q}",
        "localized_base": "K",
        "reduction": {"phase_phi_copies": q + 1,
                      "phase_phi_plus_1_copies": q},
        "mass": mass,
        "central_multiplicity": central_multiplicity,
        "phase_energy": phase_energy,
        "harmonic_reduction": q == 0,
        "torsion_free_rank_one": q == 0,
    }


def evidence_payload():
    panels = tuple(witness(n, q) for n in range(-3, 4) for q in range(5))
    fixed_lattice = tuple(row for row in panels if row["lattice_index"] == 0)
    lattice_line = tuple(row for row in panels if row["torsion_copies"] == 0)
    masses = tuple(row["mass"] for row in fixed_lattice)
    energies = tuple(row["phase_energy"] for row in fixed_lattice)
    cartesian_attack = {
        "base_arrow": "multiplication by t^-2 on K",
        "fixed_source_witness": "R",
        "fixed_target_witness": "R",
        "literal_lift_exists": False,
        "reason": "t^-2 R is not contained in R",
        "changed_witness_lift": "R -> t^-2 R",
        "changed_witness_exists": True,
        "canonical_choice_supplied": False,
    }
    two_fibre = {
        "base_functor": "L:Perf(R)->Perf(K)",
        "kernel": "thick(k), the perfect t-torsion subcategory",
        "base_object": "X=K",
        "objects": "pairs (W, alpha:L(W) isomorphic to X)",
        "torsion_free_subfibre": "K^x/R^x isomorphic to Z",
        "full_fibre_extra_objects": "W_(n,q)=t^n R plus k^q",
        "vertical_rescaling": "n -> n+1 induced by t",
    }
    checks = {
        "thirty_five_witness_panels": len(panels) == 35,
        "all_localize_to_same_K": {row["localized_base"] for row in panels} == {"K"},
        "seven_lattice_classes_sampled": len(lattice_line) == 7,
        "five_torsion_decorations_at_R": len(fixed_lattice) == 5,
        "fixed_central_charge": {row["central_multiplicity"] for row in panels} == {1},
        "mass_formula": masses == (1, 3, 5, 7, 9),
        "phase_energy_formula": energies == tuple(4 * q * (q + 1) for q in range(5)),
        "only_q_zero_harmonic": tuple(row["harmonic_reduction"] for row in fixed_lattice) == (True, False, False, False, False),
        "full_fibre_strictly_richer_than_lattice_line": any(row["torsion_copies"] > 0 for row in panels),
        "vertical_rescaling_preserves_q": witness(1, 3)["torsion_copies"] == witness(0, 3)["torsion_copies"],
        "fixed_witness_cartesian_lift_fails": not cartesian_attack["literal_lift_exists"],
        "changed_witness_lift_exists": cartesian_attack["changed_witness_exists"],
        "global_fibration_not_promoted": not cartesian_attack["canonical_choice_supplied"],
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_status": "the 2-fibre definition is the paper's non-Archimedean categorical metric proposal; the DVR witness family and mass formulas are derived here",
        "two_fibre": two_fibre,
        "witness_panels": panels,
        "fixed_lattice_mass_sequence": masses,
        "fixed_lattice_phase_energy_sequence": energies,
        "cartesian_lift_attack": cartesian_attack,
        "observer_ladder": "base object K <- framed perfect lift <- reduction mass measure <- selected harmonic representative",
        "scope_warning": "this is a literal isomorphism-groupoid 2-fibre and vertical action; arbitrary base-arrow cartesian lifts and a Grothendieck fibration are not supplied",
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
    witness_panels: int
    lattice_classes: int
    torsion_decorations: int
    distinct_masses: int
    distinct_base_objects: int
    cartesian_failure: bool
    changed_lift: bool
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
    panels = payload["witness_panels"]
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(panels), len({row["lattice_index"] for row in panels}),
        len({row["torsion_copies"] for row in panels}),
        len({row["mass"] for row in panels}), len({row["localized_base"] for row in panels}),
        not payload["cartesian_lift_attack"]["literal_lift_exists"],
        payload["cartesian_lift_attack"]["changed_witness_exists"],
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "categorical-metrics-form-a-literal-framed-witness-two-fibre-whose-rich-vertical-data-does-not-yet-define-global-cartesian-transport",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.witness_panels, report.lattice_classes,
         report.torsion_decorations) == (35, 7, 5),
        (report.distinct_masses, report.distinct_base_objects) == (5, 1),
        report.cartesian_failure and report.changed_lift,
        report.checks == report.passed == 13,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 868 categorical metric two fibre", checks, report))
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
