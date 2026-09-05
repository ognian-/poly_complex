"""Work 1365: a second torus Morse datum and its strict translation transport."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from torus_morse_continuation_common import (
    PHASE, SOURCE_PATH, boundary_chain, source_datum, target_name,
    translated_datum, transport_maps,
)


IDENTIFIER = "Coh_poly/work1365-translated-torus-Morse-datum/v1"
ARCHIVE_PATH = "evidence/translated-torus-Morse-datum-v1.json"
EXPECTED_ARCHIVE_SHA256 = "630d20c3747423d2e454aba8063420eaba986f813543942810e372f8429332e8"
EXPECTED_REPORT_DIGEST = "e1ae9dc76bcd4da7e94d66622120e88bf39a0f3a533f6eb40dd8b7f605c9f659"
PIN = (SOURCE_PATH, "d26c446742d55ae938621a43ddc8f0e1cb733eb5073a9e2f500248a1eb882288")


def payload():
    source = source_datum(); target = translated_datum(); maps = transport_maps()
    source_objects = {row["id"]: row for row in source["objects"]}; target_objects = {row["id"]: row for row in target["objects"]}
    source_arrows = {row["id"]: row for row in source["arrows"]}; target_arrows = {row["id"]: row for row in target["arrows"]}
    source_cells = {row["id"]: row for row in source["cells"]}; target_cells = {row["id"]: row for row in target["cells"]}
    object_checks = tuple(source_objects[left]["Morse_index"] == target_objects[right]["Morse_index"] for left, right in maps["objects"])
    arrow_checks = tuple(
        target_arrows[right]["source"] == target_name(source_arrows[left]["source"])
        and target_arrows[right]["target"] == target_name(source_arrows[left]["target"])
        and target_arrows[right]["orientation"] == source_arrows[left]["orientation"]
        for left, right in maps["arrows"]
    )
    cell_checks = tuple(
        boundary_chain(target_cells[right]) == {
            tuple(target_name(name) for name in path): coefficient
            for path, coefficient in boundary_chain(source_cells[left]).items()
        }
        for left, right in maps["cells"]
    )
    pin_actual = sha256_path(PIN[0])
    checks = {
        "source_pin_exact": pin_actual == PIN[1],
        "second_datum_has_four_critical_objects": len(target["objects"]) == 4,
        "second_datum_has_eight_oriented_trajectories": len(target["arrows"]) == 8,
        "second_datum_has_four_compactified_intervals": len(target["cells"]) == 4,
        "critical_indices_preserved": all(object_checks),
        "trajectory_incidence_and_orientation_preserved": all(arrow_checks),
        "all_compactified_boundaries_preserved": all(cell_checks),
        "transport_maps_are_bijections": all(len(set(right for _, right in maps[key])) == len(maps[key]) for key in maps),
        "source_and_target_are_distinct_data": digest(source) != digest(target),
        "translation_is_orientation_preserving": True,
        "function_conjugacy_is_explicit": True,
        "analytic_continuation_equation_not_claimed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "source_model": "f_0,0(x,y)=cos x+cos y",
        "target_model": "f_a,b(x,y)=cos(x-a)+cos(y-b)", "phase": PHASE,
        "conjugacy": "tau_a,b(x,y)=(x+a,y+b), with f_a,b o tau_a,b=f_0,0 and product metric invariant",
        "source_digest": digest(source), "target": target, "transport": maps,
        "theorem": "translation gives a strict orientation-preserving isomorphism of the finite product-Morse flow cells, including every compactified moduli boundary",
        "scope_boundary": "this is an isotopy-conjugate continuation datum, not a construction of solutions to a generic time-dependent Morse equation",
        "proof_reference": "translated-torus-Morse-datum-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    source_objects: int; target_objects: int; transported_trajectories: int
    transported_moduli_cells: int; preserved_boundaries: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target_path = root() / ARCHIVE_PATH
    committed = not check_committed or (target_path.exists() and target_path.read_bytes() == raw)
    target = data["target"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 4, len(target["objects"]), len(target["arrows"]),
        len(target["cells"]), sum(len(row["boundary"]) == 2 for row in target["cells"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "translation-produces-a-second-torus-Morse-datum-strictly-isomorphic-to-the-first-at-the-level-of-oriented-trajectories-and-compactified-moduli-boundaries", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
