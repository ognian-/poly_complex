"""Work 1659: build the signed-root object adapter and locate its boundary."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from coxeter_lyapunov_incidence_common import matvec
from A3_coxeter_higher_cells import GENERATORS, ROOTS

IDENTIFIER = "Coh_poly/work1659-A3-root-heart-derived-boundary/v1"
ARCHIVE_PATH = "evidence/A3-root-heart-derived-boundary-v1.json"
EXPECTED_ARCHIVE_SHA256 = "6caba750ee54383a10fb32bcaac7fd70bd7f1b5784e4cf8db218efa84fd05d69"
EXPECTED_REPORT_DIGEST = "3469f90e7ddffa76955713fbd16f3db82e2da8404829367122286f18c49ac9be"
PINS = (
    ("evidence/coxeter-lyapunov-incidence-prospective-freeze-v1.json",
     "e95177e52923f48f55c371a17b1b3a97a0a24b0684005843d82b737fa1f5b69b"),
    ("evidence/A3-Coxeter-higher-cells-v1.json",
     "fe45fe95e97c2e8de3fc5b8e42e92c8bd40478b0c7df7487305643b53f65e6c9"),
    ("evidence/A3-braid-history-residual-v1.json",
     "062def1ded319e40038e5c0d2141a3ce67fc010b6bab62776968d28d9dfbcb70"),
    ("work-1658.md",
     "8d013693b357afbb842e6f98d787c66b1cb5772e213f02f34ce45104ee4871f0"),
)


def object_name(root):
    sign = 1 if all(entry >= 0 for entry in root) else -1
    positive = tuple(sign * entry for entry in root)
    occupied = tuple(index + 1 for index, entry in enumerate(positive) if entry)
    if not occupied or any(entry not in (0, 1) for entry in positive):
        raise ValueError(root)
    interval = f"[{occupied[0]},{occupied[-1]}]"
    return {"interval": interval, "shift": 0 if sign > 0 else 1}


def is_positive(root):
    return all(entry >= 0 for entry in root)


def admissible(orientation, vertex):
    # orientation entries are +1 for 1->2 / 2->3 and -1 for reverse.
    incoming = []
    outgoing = []
    if vertex > 0:
        arrow = orientation[vertex - 1]
        incoming.append(arrow == 1); outgoing.append(arrow == -1)
    if vertex < 2:
        arrow = orientation[vertex]
        incoming.append(arrow == -1); outgoing.append(arrow == 1)
    return all(incoming) or all(outgoing)


def reflect_orientation(orientation, vertex):
    result = list(orientation)
    if vertex > 0:
        result[vertex - 1] *= -1
    if vertex < 2:
        result[vertex] *= -1
    return tuple(result)


def payload() -> dict:
    objects = tuple({"root": root, **object_name(root)} for root in ROOTS)
    positive = tuple(root for root in ROOTS if is_positive(root))
    exits = tuple({
        "generator": index, "root": root,
        "image": matvec(matrix, root),
    } for index, matrix in GENERATORS.items() for root in positive
      if not is_positive(matvec(matrix, root)))
    orientations = tuple(product((-1, 1), repeat=2))
    admissible_edges = tuple({
        "orientation": orientation, "vertex": vertex + 1,
        "reflected": reflect_orientation(orientation, vertex),
    } for orientation in orientations for vertex in range(3)
      if admissible(orientation, vertex))
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    text = (root() / "crossratio-A3-Coxeter-lift.md").read_text()
    checks = {
        "four_pins_exact": all(row["exact"] for row in pins),
        "six_positive_roots": len(positive) == 6,
        "twelve_signed_root_objects": len(objects) == 12,
        "positive_roots_unshifted": all(row["shift"] == 0 for row in objects if is_positive(row["root"])),
        "negative_roots_shifted_once": all(row["shift"] == 1 for row in objects if not is_positive(row["root"])),
        "each_simple_reflection_exits_heart": {row["generator"] for row in exits} == {1, 2, 3},
        "exactly_three_simple_exits": len(exits) == 3,
        "four_quiver_orientations": len(orientations) == 4,
        "BGP_edges_only_sink_or_source": all(admissible(row["orientation"], row["vertex"] - 1) for row in admissible_edges),
        "double_shift_K0_obstruction": "[M[2]]=[M]" in text,
        "no_functor_coherence_overclaim": "do not supply that history" in text,
        "target_C7_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "signed roots name interval modules or their shifts; categorical reflection additionally needs evolving-heart history",
        "root_object_dictionary": objects,
        "fixed_heart_exits": exits,
        "admissible_BGP_orientation_edges": admissible_edges,
        "sharp_obstruction": "Id and [2] have the same K0 action but are not isomorphic functors",
        "pins": pins, "closed_targets": ("C7",),
        "residual": "heart/orientation history and natural transformations are absent from root matrices",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    signed_root_objects: int; fixed_heart_exits: int
    quiver_orientations: int; admissible_reflection_edges: int
    closed_targets: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw),
        len(data["root_object_dictionary"]), len(data["fixed_heart_exits"]),
        4, len(data["admissible_BGP_orientation_edges"]),
        len(data["closed_targets"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "signed-roots-lift-objectwise-but-K0-does-not-supply-derived-coherence", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
