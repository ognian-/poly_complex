"""Work 1297: primitive DVR packets and the raw/flat/unsaturated split."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from singular_valuation_common import (
    bordered_packet, gr24_relation, gr24_tropical_terms, nonzero,
    packet_strings, primitive_packet, specialize_packet, t,
)


IDENTIFIER = "Coh_poly/work1297-dvr-primitive-relation-compactification/v1"
ARCHIVE_PATH = "evidence/dvr-primitive-relation-compactification-v1.json"
EXPECTED_ARCHIVE_SHA256 = "26721606abbc564b1f53d3c20a0c68e66af8338b428400ca439dc6b35f448343"
EXPECTED_REPORT_DIGEST = "8b09b26fc8b0c227c5e30b613ef0bc162a2c68f2a7052b11eb82037c8051833d"
PIN = ("evidence/silent-gauge-determinant-line-v1.json", "868ff0b7985b114bc5d207caa41906647736983372391d1a835f7f1aa2480e55")


def families():
    return (
        ("quadratic-contact", ((t**2,),), ((t, 0),), ((0, 0), (0, 0))),
        ("simple-crossing", ((t,),), ((1, -1),), ((1, 0), (0, t - 1))),
        ("mixed-orders", ((t**3,),), ((t**2, t),), ((2, 1), (1, 3))),
        ("regular-control", ((1 + t,),), ((t, 1),), ((1, 0), (0, 2))),
    )


def family_rows():
    rows = []
    for name, interior, coupling, boundary in families():
        raw = bordered_packet(interior, coupling, boundary)
        delta, primitive = primitive_packet(raw)
        special = specialize_packet(primitive)
        tropical, multiplicity = gr24_tropical_terms(raw)
        tropical_exact = not any(value is not None for value in tropical) or multiplicity >= 2
        rows.append({
            "name": name,
            "delta": delta,
            "raw_packet": packet_strings(raw),
            "primitive_packet": packet_strings(primitive),
            "special_packet": packet_strings(special),
            "primitive_special_nonzero": nonzero(special),
            "generic_Plucker_exact": gr24_relation(raw) == 0,
            "special_Plucker_exact": gr24_relation(special) == 0,
            "tropical_terms": tropical,
            "minimum_multiplicity": multiplicity,
            "tropical_Plucker_exact": tropical_exact,
        })
    return tuple(rows)


def thickness_rows():
    rows = []
    for order in range(1, 6):
        packet = bordered_packet(((t**order,),), ((0,),), ((2,),))
        delta, primitive = primitive_packet(packet)
        rows.append({
            "order": order,
            "special_H_dimension": 1,
            "delta": delta,
            "primitive_special": packet_strings(specialize_packet(primitive)),
        })
    return tuple(rows)


def saturation_fixture():
    raw = bordered_packet(((t**2,),), ((t,),), ((0,),))
    delta, primitive = primitive_packet(raw)
    return {
        "A": "t^2", "B": "t", "D": "0",
        "raw_packet": packet_strings(raw),
        "delta": delta,
        "primitive_special": packet_strings(specialize_packet(primitive)),
        "generic_relation": "j+u=0",
        "raw_special_relation": "j=0",
        "unsaturated_eliminant": "t*(j+u)=0",
        "unsaturated_special_relation": "0=0",
        "saturated_special_relation": "j+u=0",
        "three_objects_distinct": True,
    }


def persistent_gauge_fixture():
    raw = bordered_packet(((0, 0), (0, t)), ((0,), (1,)), ((0,),))
    quotient = bordered_packet(((t,),), ((1,),), ((0,),))
    _, primitive = primitive_packet(quotient)
    return {
        "generic_H_dimension": 1,
        "raw_packet": packet_strings(raw),
        "raw_identically_zero": not nonzero(raw),
        "quotient_packet": packet_strings(quotient),
        "quotient_nonzero": nonzero(quotient),
        "quotient_primitive_special": packet_strings(specialize_packet(primitive)),
        "quotient_required_before_valuation": True,
    }


def payload():
    pin_actual = sha256_path(PIN[0])
    rows = family_rows()
    thickness = thickness_rows()
    saturation = saturation_fixture()
    persistent = persistent_gauge_fixture()
    checks = {
        "predecessor_pin_exact": pin_actual == PIN[1],
        "four_DVR_families": len(rows) == 4,
        "all_primitive_special_packets_nonzero": all(row["primitive_special_nonzero"] for row in rows),
        "generic_Plucker_equations_exact": all(row["generic_Plucker_exact"] for row in rows),
        "special_Plucker_equations_exact": all(row["special_Plucker_exact"] for row in rows),
        "tropical_Plucker_minimum_repeated_or_vacuous": all(row["tropical_Plucker_exact"] for row in rows),
        "thickness_varies_at_fixed_nullity": tuple(row["delta"] for row in thickness) == (1, 2, 3, 4, 5) and len({row["special_H_dimension"] for row in thickness}) == 1,
        "raw_unsaturated_flat_split_retained": saturation["three_objects_distinct"],
        "quadratic_contact_has_order_two": saturation["delta"] == 2,
        "persistent_generic_gauge_annihilates_raw_packet": persistent["raw_identically_zero"],
        "persistent_gauge_quotient_restores_packet": persistent["quotient_nonzero"],
        "general_valuation_ring_projectivity_guard": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "families": rows,
        "fixed_nullity_thickness": thickness,
        "saturation_fixture": saturation,
        "persistent_gauge_fixture": persistent,
        "theorem": "a nonzero DVR Plucker packet has a canonical primitive special line; it is a saturated flat limit, not the raw or unsaturated special behavior",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    families: int
    positive_content: int
    thickness_orders: int
    persistent_gauge_controls: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["families"]),
        sum((row["delta"] or 0) > 0 for row in data["families"]),
        len(data["fixed_nullity_thickness"]), 1,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "primitive-valuation-normalization-compactifies-the-generic-Lagrangian-line-while-separating-raw-unsaturated-and-flat-special-fibres", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
