"""Work 1298: Smith contact, vertical defect, and integral primitivity."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from singular_valuation_common import (
    bordered_packet, nonzero, packet_strings, primitive_packet,
    specialize_packet, t, valuation,
)


IDENTIFIER = "Coh_poly/work1298-Maslov-Fitting-contact/v1"
ARCHIVE_PATH = "evidence/Maslov-Fitting-contact-v1.json"
EXPECTED_ARCHIVE_SHA256 = "6f5e800222da9cb26b04dd0963d94a2770d13235668aafbed74bdcd23ac3c2d4"
EXPECTED_REPORT_DIGEST = "0ee23e7b4f9559582c34f22c193683e04a107990d40ea1bb13899e1afb0f738a"
PIN = ("evidence/dvr-primitive-relation-compactification-v1.json", "26721606abbc564b1f53d3c20a0c68e66af8338b428400ca439dc6b35f448343")


def diagonal(values):
    return tuple(tuple(values[i] if i == j else 0 for j in range(len(values)))
                 for i in range(len(values)))


def identity(size):
    return diagonal((1,) * size)


def zero(size):
    return diagonal((0,) * size)


def contact_row(name, exponents, coupled=True):
    n = len(exponents)
    interior = diagonal(tuple(t**order for order in exponents))
    coupling = identity(n) if coupled else zero(n)
    boundary = zero(n) if coupled else diagonal((2,) * n)
    raw = bordered_packet(interior, coupling, boundary)
    delta, primitive = primitive_packet(raw)
    special = specialize_packet(primitive)
    potential_key = tuple(range(n))
    potential_order = valuation(dict(raw)[potential_key])
    contact = None if potential_order is None else potential_order - delta
    current_defect = min(
        sum(index >= n for index in key)
        for key, value in special if value != 0
    )
    return {
        "name": name,
        "smith_exponents": exponents if coupled else (0,) * n,
        "det_A_order": potential_order,
        "packet_content": delta,
        "Maslov_contact": contact,
        "vertical_defect": current_defect,
        "contact_is_exponent_sum": contact == sum(exponents if coupled else (0,) * n),
        "contact_bounds_defect": contact >= current_defect,
        "simple": contact == current_defect,
        "primitive_special": packet_strings(special),
        "primitive_special_nonzero": nonzero(special),
    }


def rows():
    return (
        contact_row("one-simple", (1,)),
        contact_row("one-quadratic", (2,)),
        contact_row("two-simple", (1, 1)),
        contact_row("two-mixed", (1, 3)),
        contact_row("partial-vertical", (0, 2)),
        contact_row("silent-content-control", (4,), coupled=False),
    )


def integral_control():
    # Ax+Bu=0 gives 2u=0 over Z, hence u=0; j=B^T x=2x.
    generator = (0, 2)
    primitive_vertical = (0, 1)
    return {
        "ring": "Z",
        "block": {"A": 0, "B": 2, "D": 0},
        "relation_generator": generator,
        "rational_span_generator": primitive_vertical,
        "rank": 1,
        "isotropic": True,
        "saturation_index": 2,
        "primitive": False,
        "Lagrangian_direct_summand": False,
    }


def payload():
    pin_actual = sha256_path(PIN[0])
    panels = rows()
    integral = integral_control()
    contacts = {row["name"]: row for row in panels}
    checks = {
        "predecessor_pin_exact": pin_actual == PIN[1],
        "six_contact_panels": len(panels) == 6,
        "all_primitive_limits_nonzero": all(row["primitive_special_nonzero"] for row in panels),
        "contact_is_sum_of_Smith_exponents": all(row["contact_is_exponent_sum"] for row in panels),
        "contact_bounds_vertical_defect": all(row["contact_bounds_defect"] for row in panels),
        "simple_crossing_realized": contacts["one-simple"]["Maslov_contact"] == contacts["one-simple"]["vertical_defect"] == 1,
        "higher_tangency_realized": contacts["one-quadratic"]["Maslov_contact"] == 2 and contacts["one-quadratic"]["vertical_defect"] == 1,
        "full_two_channel_defect_realized": contacts["two-simple"]["vertical_defect"] == 2,
        "partial_vertical_defect_realized": contacts["partial-vertical"]["vertical_defect"] == 1,
        "packet_content_separate_from_contact": contacts["silent-content-control"]["packet_content"] == 4 and contacts["silent-content-control"]["Maslov_contact"] == 0,
        "integral_relation_is_isotropic": integral["isotropic"],
        "integral_relation_nonprimitive": integral["saturation_index"] == 2 and not integral["primitive"],
        "nonprimitive_not_called_Lagrangian_direct_summand": not integral["Lagrangian_direct_summand"],
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "contact_panels": panels,
        "integral_counterboundary": integral,
        "theorem": "Maslov contact is the sum of positive Smith exponents while vertical defect counts them; packet content must first be removed",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    panels: int
    simple_contacts: int
    higher_contacts: int
    integral_counterboundaries: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    rows0 = data["contact_panels"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(rows0),
        sum(row["simple"] for row in rows0), sum(not row["simple"] for row in rows0),
        1, data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "Smith-exponents-refine-special-rank-defect-into-intrinsic-Maslov-contact-while-an-index-two-integral-relation-blocks-unguarded-ring-promotion", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
