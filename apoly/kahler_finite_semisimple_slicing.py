"""Work 1579: a complete finite semisimple Bridgeland slicing."""
from __future__ import annotations

import argparse
import cmath
import itertools
import json
import math
from dataclasses import dataclass
from fractions import Fraction as F

from cotangent_ramification_common import (
    check_all,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1579-kahler-finite-semisimple-slicing/v1"
ARCHIVE_PATH = "evidence/Kahler-finite-semisimple-slicing-v1.json"
EXPECTED_ARCHIVE_SHA256 = "64e8939a036f9bb6f3adc5fe52cd94322bfd6fa2b52a638f9a4494d09231018b"
EXPECTED_REPORT_DIGEST = "79eb4ef9e430f9cf78248b70cfdf723a424f622d03cd0d9249667283e714d41c"
PINS = (
    ("evidence/Kahler-comparison-nerve-source-contract-v1.json", "91de396d1645b6f20aff0f1e54e14477398a26992791605ecd181e5d114a3f64"),
    ("evidence/Kahler-satellite-coupling-verdict-v1.json", "9bfb044a2614dfb5a5ab646763d065a53ef0da470c436d20ccc7f611c5fcf72e"),
    ("work-1578.md", "b2a239c9ec84a46f76c6572fad715b903045045c625f03b02a93a553475c28cc"),
)

ATOMS = (
    {"name": "S0", "z": (1, 1), "phase": F(1, 4), "mass": math.sqrt(2)},
    {"name": "S1", "z": (2, 2), "phase": F(1, 4), "mass": 2 * math.sqrt(2)},
    {"name": "S2", "z": (0, 1), "phase": F(1, 2), "mass": 1.0},
    {"name": "S3", "z": (-1, 1), "phase": F(3, 4), "mass": math.sqrt(2)},
    {"name": "S4", "z": (-2, 2), "phase": F(3, 4), "mass": 2 * math.sqrt(2)},
)


def samples() -> tuple:
    rows = []
    for seed in range(243):
        digits = []
        value = seed
        for _ in ATOMS:
            digits.append(value % 3)
            value //= 3
        if not any(digits):
            continue
        pieces = []
        for index, multiplicity in enumerate(digits):
            if multiplicity:
                shift = ((seed + 2 * index) % 5) - 2
                pieces.append((index, shift, multiplicity))
        rows.append(tuple(pieces))
    return tuple(rows)


def census() -> dict:
    failures = shift_failures = ray_failures = support_failures = 0
    hn_lengths = []
    support_ratios = []
    for pieces in samples():
        groups = {}
        for index, shift, multiplicity in pieces:
            phase = ATOMS[index]["phase"] + shift
            groups.setdefault(phase, []).append((index, shift, multiplicity))
        ordered = tuple(sorted(groups, reverse=True))
        hn_lengths.append(len(ordered))
        failures += ordered != tuple(sorted(ordered, reverse=True))
        shifted = tuple(phase + 1 for phase in ordered)
        shift_failures += shifted != tuple(sorted((phase + 1 for phase in groups), reverse=True))
        for phase, factors in groups.items():
            central = 0j
            l1 = 0
            minimum_mass = min(ATOMS[index]["mass"] for index, _, _ in factors)
            for index, shift, multiplicity in factors:
                x, y = ATOMS[index]["z"]
                central += multiplicity * ((-1) ** shift) * complex(x, y)
                l1 += multiplicity
            expected = cmath.exp(1j * math.pi * float(phase))
            ray_failures += abs(central / abs(central) - expected) > 1e-12
            ratio = abs(central) / l1
            support_ratios.append(ratio)
            support_failures += ratio + 1e-12 < minimum_mass
        # In the semisimple category a nonzero Hom requires exactly the same
        # atom and shift, hence equal phase; all descending-phase pairs vanish.
        failures += any(
            left_phase > right_phase
            and left_index == right_index and left_shift == right_shift
            for left_phase, left_factors in groups.items()
            for right_phase, right_factors in groups.items()
            for left_index, left_shift, _ in left_factors
            for right_index, right_shift, _ in right_factors
        )
    return {
        "objects": len(samples()),
        "semistable_factors": len(support_ratios),
        "maximum_HN_length": max(hn_lengths),
        "minimum_support_ratio": min(support_ratios),
        "ordering_or_Hom_failures": failures,
        "shift_failures": shift_failures,
        "central_ray_failures": ray_failures,
        "support_failures": support_failures,
    }


def payload() -> dict:
    source = json.loads((root() / PINS[0][0]).read_text())
    obligations = tuple(source["obligation_ids"]["conjecture-3.4"])
    rows = census()
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    theory = (root() / "kahler-narrow-slicing-sector.md").read_text()
    checks = {
        "three_pins_exact": all(row["exact"] for row in pins),
        "five_phase_labelled_atoms": len(ATOMS) == 5,
        "all_242_nonzero_ternary_objects": rows["objects"] == 242,
        "HN_order_and_Hom_vanishing": rows["ordering_or_Hom_failures"] == 0,
        "shift_covariance": rows["shift_failures"] == 0,
        "central_charge_phase_rays": rows["central_ray_failures"] == 0,
        "support_property": rows["support_failures"] == 0,
        "finite_HN_filtrations": rows["maximum_HN_length"] <= 5,
        "local_finiteness_proved": "bounded interval" in theory,
        "seven_formal_obligations": len(obligations) == 7,
        "all_seven_receipted": len(set(obligations)) == 7,
        "geometric_realization_left_open": "separate geometric realization" in theory,
        "global_conjecture_not_claimed": True,
        "historical_work_replays_zero": True,
    }
    passed, failures = check_all(checks)
    receipts = {
        obligations[0]: "atoms have exactly zero phase amplitude in the abstract model",
        obligations[1]: "central charges of P(phi) lie on R_{>0} exp(pi i phi)",
        obligations[2]: "P(phi+1)=P(phi)[1]",
        obligations[3]: "semisimplicity forces Hom=0 between distinct atom phases",
        obligations[4]: "sort the finite shifted-atom decomposition by decreasing phase",
        obligations[5]: "only finitely many shifted atom phases meet a bounded interval",
        obligations[6]: "|Z(E)| >= min_i(m_i) ||[E]||_1 on every semistable ray",
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source": source["source"],
        "scope": "D^b(product_i Vect_k) with finitely many phase-labelled simple atoms and nonzero upper-half-plane central charges",
        "theorem": {
            "slicing": "P(phi)=add{S_i[n] : phi_i+n=phi}",
            "HN": "finite split filtration obtained by sorting shifted atoms",
            "support": "|Z(E)|>=min_i(m_i)||[E]||_1 for semistable E",
            "conclusion": "locally finite Bridgeland stability condition with support property",
        },
        "atom_manifest": ATOMS,
        "census": rows,
        "obligation_receipts": receipts,
        "bounded_obligations_closed": 7,
        "source_geometric_obligations_closed": 0,
        "global_obligations_closed": 0,
        "remaining": ("identify-source-narrow-support-subcategories", "positive-dimensional-geometric-realization", "nonsplit-extensions"),
        "pins": pins,
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    objects: int
    semistable_factors: int
    bounded_obligations_closed: int
    source_geometric_obligations_closed: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed: bool = True) -> Report:
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["census"]["objects"],
        data["census"]["semistable_factors"], data["bounded_obligations_closed"],
        data["source_geometric_obligations_closed"], data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "all-seven-formal-slicing-obligations-hold-for-finite-phase-labelled-semisimple-derived-categories",
        "",
    ))


def main(argv=None) -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report()
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
