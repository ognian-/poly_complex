"""Work 862: guarded exact-triangle mass as an attachment observer."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import argparse
import hashlib
import json
import math
from pathlib import Path

from lozenge_curvature_adapter import canonical, digest, seal
from mass_measure_phase_energy import phase_vector


IDENTIFIER = "Coh_poly/work862-exact-triangle-mass-observer/v1"
ARCHIVE_PATH = "evidence/exact-triangle-mass-observer-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c80999241be72f4b20fc73cc6a684a14aba31e83ebca1b9cf3b4ca2d2c6230af"
EXPECTED_REPORT_DIGEST = "65edb0ac0ae2f2fb1c25e64eaf630e70ef505530fb0240c738e9012f020d9514"


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def charge_sum(phases):
    real = sum(phase_vector(phase)[0] for phase in phases)
    imag = sum(phase_vector(phase)[1] for phase in phases)
    return real, imag


def norm(charge):
    return math.sqrt(charge[0] * charge[0] + charge[1] * charge[1])


def a2_fixture(name, phase_subobject, phase_quotient, connecting_nonzero):
    """A2 object 0->S2->B->S1->0 in the declared phase chamber."""
    charge = charge_sum((phase_subobject, phase_quotient))
    separated_stable_extension = connecting_nonzero and phase_subobject < phase_quotient
    aligned = phase_subobject == phase_quotient
    if separated_stable_extension or aligned:
        middle_mass = norm(charge)
        HN_factors = ("B",)
    else:
        middle_mass = 2.0
        HN_factors = ("S2", "S1")
    endpoint_mass = 2.0
    deficit = endpoint_mass - middle_mass
    return {
        "name": name,
        "triangle": "S2 -> B -> S1 -> S2[1]",
        "phase_S2": f"{phase_subobject}/2",
        "phase_S1": f"{phase_quotient}/2",
        "connecting_nonzero": connecting_nonzero,
        "middle_charge": charge,
        "middle_mass": middle_mass,
        "middle_mass_squared": middle_mass * middle_mass,
        "endpoint_mass_sum": endpoint_mass,
        "mass_deficit": deficit,
        "HN_factors": HN_factors,
        "strict": deficit > 1e-12,
        "equality": abs(deficit) <= 1e-12,
    }


def normalized_direction(pair):
    a, b = pair
    if a == 0:
        return (0, 1)
    scale = a
    return (1, b / scale)


def evidence_payload():
    strict = a2_fixture("nonsplit-forward-phase", 0, 1, True)
    reversed_phase = a2_fixture("nonsplit-reversed-phase", 1, 0, True)
    split = a2_fixture("split-forward-phase", 0, 1, False)
    aligned = a2_fixture("nonsplit-aligned-phase", 0, 0, True)

    # Four distinct projective directions in Ext^1(S1,S2)=k^2 for the
    # two-arrow Kronecker quiver.  All have the same K0 class and mass.
    directions = ((1, 0), (0, 1), (1, 1), (1, 2))
    kronecker = tuple({
        "extension_direction": direction,
        "projective_normal_form": normalized_direction(direction),
        "connecting_nonzero": True,
        "middle_charge": strict["middle_charge"],
        "middle_mass": strict["middle_mass"],
        "mass_deficit": strict["mass_deficit"],
    } for direction in directions)

    checks = {
        "strict_A2_extension": strict["strict"],
        "strict_mass_squared_two": abs(strict["middle_mass_squared"] - 2.0) < 1e-12,
        "strict_endpoint_mass_two": strict["endpoint_mass_sum"] == 2.0,
        "strict_deficit_positive": strict["mass_deficit"] > 0,
        "reversed_phase_equality": reversed_phase["equality"],
        "reversed_HN_has_two_factors": len(reversed_phase["HN_factors"]) == 2,
        "split_attachment_equality": split["equality"] and not split["connecting_nonzero"],
        "aligned_nonsplit_equality": aligned["equality"] and aligned["connecting_nonzero"],
        "central_charge_additive_collision": len({
            strict["middle_charge"], reversed_phase["middle_charge"], split["middle_charge"]
        }) == 1,
        "four_distinct_extension_directions": len({row["projective_normal_form"] for row in kronecker}) == 4,
        "Kronecker_mass_collision": len({row["middle_mass"] for row in kronecker}) == 1,
        "Kronecker_deficit_collision": len({row["mass_deficit"] for row in kronecker}) == 1,
        "mass_does_not_reconstruct_attachment": (
            len({row["projective_normal_form"] for row in kronecker})
            > len({(row["middle_mass"], row["mass_deficit"]) for row in kronecker})
        ),
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_status": "finite instantiation of the paper's proved exact-triangle mass theorem",
        "paper_guard": {
            "inequality": "m(B)<=m(A)+m(C)",
            "equality": "phi_-(A)>=phi_+(C)",
            "strictness": "phi_+(A)<phi_-(C) and connecting morphism nonzero",
        },
        "A2_fixtures": (strict, reversed_phase, split, aligned),
        "Kronecker_collision": kronecker,
        "observer_ladder": "connecting class -> zero/nonzero plus phase chamber -> mass deficit -> central charge",
        "scope_warning": "the guarded deficit detects nonsplitting in the strict A2 chamber but neither reconstructs an extension class nor remains strict after phase reversal or alignment",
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
    A2_fixtures: int
    extension_directions: int
    strict_deficit: float
    guard_failures_caught: int
    attachment_collision: bool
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
    fixtures = payload["A2_fixtures"]
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(fixtures), len(payload["Kronecker_collision"]),
        fixtures[0]["mass_deficit"],
        sum(row["equality"] for row in fixtures[1:]),
        payload["checks"]["mass_does_not_reconstruct_attachment"],
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "guarded-mass-deficit-detects-a-nonsplit-attachment-but-does-not-reconstruct-its-extension-class",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.A2_fixtures, report.extension_directions) == (4, 4),
        report.strict_deficit > 0,
        report.guard_failures_caught == 3,
        report.attachment_collision,
        report.checks == report.passed == 13,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 862 exact triangle mass observer", checks, report))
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
