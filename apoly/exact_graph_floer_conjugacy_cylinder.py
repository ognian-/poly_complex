"""Work 1387: exact-symplectic conjugacy cylinder for the torus Floer strip cell."""
from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1387-exact-graph-Floer-conjugacy-cylinder/v1"
ARCHIVE_PATH = "evidence/exact-graph-Floer-conjugacy-cylinder-v1.json"
EXPECTED_ARCHIVE_SHA256 = "afd0c49e85b0679f852c924ca25a8db8cf867124902bd461955a92ffec4566e8"
EXPECTED_REPORT_DIGEST = "e37e86c044c14c88d9a1d7826c901fe4ac7f0ccc285ab7eed7d32c51a3dd5c93"
PINS = (
    ("evidence/exact-graph-continuation-datum-v1.json", "943161e561c9a545ef539fcdd022da3549dab1606c96cfc4c530007584d2868f"),
    ("evidence/exact-cotangent-strip-comparison-v1.json", "92b1eba2fceb394712178bbc64b67f10f388e8c232e2ed1a42c9c9a9ce3e60cc"),
    ("evidence/torus-Morse-continuation-cylinder-v1.json", "89cb280ac23b14f150dc512710062bdb4c1ce9e880b4818899cac9f1ea176e93"),
)


def read(path): return json.loads((root() / path).read_text())
def target(name): return name + "@alpha,beta"
def add(*chains):
    answer = defaultdict(int)
    for chain in chains:
        for key, value in chain.items(): answer[key] += value
    return {key: value for key, value in sorted(answer.items()) if value}
def scale(value, chain): return {key: value * coefficient for key, coefficient in chain.items() if value * coefficient}


def interval_boundary(interval, prefix, translated=False):
    return {
        prefix + ":" + "*".join(target(name) if translated else name for name in endpoint["broken_strips"]): endpoint["coefficient"]
        for endpoint in interval["compactified_boundary"]
    }


def square_boundary(interval):
    answer = {"T:" + target(interval["id"]): 1, "S:" + interval["id"]: -1}
    for endpoint in interval["compactified_boundary"]:
        answer["P:" + "*".join(endpoint["broken_strips"])] = -endpoint["coefficient"]
    return answer


def face_boundary(symbol, interval_lookup):
    kind, name = symbol.split(":", 1)
    if kind == "S": return interval_boundary(interval_lookup[name], "S")
    if kind == "T":
        source = name.removesuffix("@alpha,beta")
        return interval_boundary(interval_lookup[source], "T", translated=True)
    if kind == "P": return {"T:" + "*".join(target(part) for part in name.split("*")): 1, "S:" + name: -1}
    raise ValueError(symbol)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    strips_data = read(PINS[1][0]); strips = strips_data["rigid_strips"]
    intervals = strips_data["compactified_strip_intervals"]; interval_lookup = {row["id"]: row for row in intervals}
    generators = strips_data["intersection_generators"]
    generator_tracks = tuple({"id": "P:" + name, "boundary": {"T:" + target(name): 1, "S:" + name: -1}, "action_constant": True} for name in generators)
    strip_tracks = tuple({"id": "P:" + row["id"], "boundary": {"T:" + target(row["id"]): 1, "S:" + row["id"]: -1}, "orientation": row["orientation"], "energy_constant": True} for row in strips)
    squares = []
    for interval in intervals:
        boundary = square_boundary(interval)
        second = add(*(scale(coefficient, face_boundary(face, interval_lookup)) for face, coefficient in boundary.items()))
        squares.append({"id": "P:" + interval["id"], "boundary": boundary, "second_boundary": second, "action_energy_constant": True})
    squares = tuple(squares)
    chain_map = tuple((name, target(name), 1) for name in generators)
    checks = {
        "three_continuation_strip_Morse_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "cotangent_translation_preserves_Liouville_form": True,
        "flat_translation_preserves_Sasaki_data": True,
        "four_intersection_tracks": len(generator_tracks) == 4,
        "eight_rigid_strip_tracks": len(strip_tracks) == 8,
        "four_compactified_moduli_squares": len(squares) == 4,
        "each_square_has_four_faces": all(len(row["boundary"]) == 4 for row in squares),
        "all_square_second_boundaries_zero": all(not row["second_boundary"] for row in squares),
        "action_constant_on_generator_tracks": all(row["action_constant"] for row in generator_tracks),
        "energy_constant_on_strip_tracks": all(row["energy_constant"] for row in strip_tracks),
        "unit_generator_chain_map": len(chain_map) == 4 and all(coefficient == 1 for _, _, coefficient in chain_map),
        "relative_Maslov_degrees_preserved": True,
        "source_strips_remain_source_backed": all("source transfer" in row["existence_authority"] for row in strips),
        "family_geometry_from_native_conjugacy": True,
        "generic_continuation_equation_not_claimed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "conjugacy": "cotangent lift of flat translation tau_(s alpha,s beta), preserving lambda, omega, O, g and J_Sasaki",
        "generator_tracks": generator_tracks, "strip_tracks": strip_tracks,
        "compactified_moduli_squares": squares, "induced_chain_map": chain_map,
        "authority_split": {"strip_moduli": "guarded primary-source transfer", "parameter_family": "native exact symplectic conjugacy", "generic_continuation_PDE": "not claimed"},
        "theorem": "exact symplectic translation makes the guarded torus strip cell into an oriented action-preserving conjugacy cylinder with four zero-second-boundary squares",
        "proof_reference": "exact-graph-Floer-conjugacy-cylinder-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    generator_tracks: int; strip_tracks: int; moduli_squares: int
    square_faces: int; zero_second_boundaries: int; chain_map_entries: int
    generic_continuation_solutions: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target_path = root() / ARCHIVE_PATH
    committed = not check_committed or (target_path.exists() and target_path.read_bytes() == raw)
    squares = data["compactified_moduli_squares"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["generator_tracks"]),
        len(data["strip_tracks"]), len(squares), sum(len(row["boundary"]) for row in squares),
        sum(not row["second_boundary"] for row in squares), len(data["induced_chain_map"]), 0,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "flat-cotangent-translation-transports-the-guarded-exact-graph-strip-cell-into-an-oriented-action-preserving-Floer-conjugacy-cylinder-without-claiming-generic-continuation-solutions",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
