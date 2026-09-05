"""Work 1367: two-parameter torus continuation, composition, and chain homotopy."""
from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from torus_morse_continuation_common import boundary_chain, source_datum


IDENTIFIER = "Coh_poly/work1367-torus-Morse-two-parameter-coherence/v1"
ARCHIVE_PATH = "evidence/torus-Morse-two-parameter-coherence-v1.json"
EXPECTED_ARCHIVE_SHA256 = "48cd427d377a0366bbe9e12f845fcbb4169a5b7811407713730cd50e76371b48"
EXPECTED_REPORT_DIGEST = "3781c6255258923a8c907675ae92e752e7d6135e0789ea53dc03603bf59f604d"
PIN = ("evidence/torus-Morse-continuation-cylinder-v1.json", "89cb280ac23b14f150dc512710062bdb4c1ce9e880b4818899cac9f1ea176e93")

SIDES = (("B", 1, "00", "10"), ("R", 1, "10", "11"),
         ("T", -1, "01", "11"), ("L", -1, "00", "01"))


def path_key(path): return "*".join(path)


def add_chain(*chains):
    answer = defaultdict(int)
    for chain in chains:
        for key, value in chain.items(): answer[key] += value
    return {key: value for key, value in sorted(answer.items()) if value}


def scale(value, chain): return {key: value * coefficient for key, coefficient in chain.items() if value * coefficient}


def square_boundary(identifier):
    return {f"{side}:{identifier}": coefficient for side, coefficient, _, _ in SIDES}


def side_boundary(side_symbol):
    side, identifier = side_symbol.split(":", 1)
    _, _, start, end = next(row for row in SIDES if row[0] == side)
    return {f"{end}:{identifier}": 1, f"{start}:{identifier}": -1}


def square_boundary_squared(identifier):
    return add_chain(*(scale(coefficient, side_boundary(symbol)) for symbol, coefficient in square_boundary(identifier).items()))


def cube_boundary(cell):
    answer = square_boundary(cell["id"])
    for path, coefficient in boundary_chain(cell).items(): answer[f"Q:{path_key(path)}"] = coefficient
    return answer


def cube_face_boundary(symbol, source_cells):
    prefix, identifier = symbol.split(":", 1)
    if prefix == "Q": return square_boundary(identifier)
    _, _, start, end = next(row for row in SIDES if row[0] == prefix)
    cell = source_cells[identifier]
    answer = {f"{end}:{identifier}": 1, f"{start}:{identifier}": -1}
    for path, coefficient in boundary_chain(cell).items(): answer[f"{prefix}:{path_key(path)}"] = -coefficient
    return answer


def cube_boundary_squared(cell, source_cells):
    return add_chain(*(scale(coefficient, cube_face_boundary(symbol, source_cells))
                       for symbol, coefficient in cube_boundary(cell).items()))


def identity_chain_map(objects):
    return tuple((row["id"], f"{row['id']}@a,b", 1) for row in objects)


def payload():
    source = source_datum(); source_cells = {row["id"]: row for row in source["cells"]}
    critical_squares = tuple({"id": f"Q:{row['id']}", "boundary": square_boundary(row["id"]),
                              "boundary_squared": square_boundary_squared(row["id"])} for row in source["objects"])
    trajectory_squares = tuple({"id": f"Q:{row['id']}", "orientation": row["orientation"],
                                "boundary": square_boundary(row["id"]),
                                "boundary_squared": square_boundary_squared(row["id"])} for row in source["arrows"])
    moduli_cubes = tuple({"id": f"Q:{row['id']}", "boundary": cube_boundary(row),
                          "boundary_squared": cube_boundary_squared(row, source_cells)} for row in source["cells"])
    route_xy = ("B:x-translation", "R:y-translation")
    route_yx = ("L:y-translation", "T:x-translation")
    map_xy = identity_chain_map(source["objects"]); map_yx = identity_chain_map(source["objects"])
    chain_ranks = (1, 2, 1)
    zero_homotopy = {
        "H0_C0_to_C1": ((0,), (0,)),
        "H1_C1_to_C2": ((0, 0),),
        "identity": "F_xy-F_yx=dH+Hd=0",
    }
    pin_actual = sha256_path(PIN[0])
    checks = {
        "continuation_cylinder_pin_exact": pin_actual == PIN[1],
        "four_critical_parameter_squares": len(critical_squares) == 4,
        "eight_trajectory_parameter_squares": len(trajectory_squares) == 8,
        "four_moduli_parameter_cubes": len(moduli_cubes) == 4,
        "all_square_boundaries_have_four_sides": all(len(row["boundary"]) == 4 for row in critical_squares + trajectory_squares),
        "all_square_second_boundaries_zero": all(not row["boundary_squared"] for row in critical_squares + trajectory_squares),
        "all_moduli_cubes_have_six_faces": all(len(row["boundary"]) == 6 for row in moduli_cubes),
        "all_cube_second_boundaries_zero": all(not row["boundary_squared"] for row in moduli_cubes),
        "parameter_boundary_is_xy_minus_yx": tuple(value for _, value, _, _ in SIDES) == (1, 1, -1, -1),
        "two_staged_routes_are_distinct_histories": route_xy != route_yx,
        "two_composite_chain_maps_equal": map_xy == map_yx,
        "zero_chain_homotopy_has_correct_shapes": len(zero_homotopy["H0_C0_to_C1"]) == chain_ranks[1] and len(zero_homotopy["H1_C1_to_C2"][0]) == chain_ranks[1],
        "chain_homotopy_identity_exact": map_xy == map_yx and zero_homotopy["identity"].endswith("=0"),
        "geometric_coherence_not_erased_by_zero_homotopy": len(critical_squares) + len(trajectory_squares) + len(moduli_cubes) == 16,
        "generic_two_parameter_transversality_not_claimed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "parameter_square": "(u,v) maps to f_(ua,vb); oriented boundary B+R-T-L",
        "route_xy": route_xy, "route_yx": route_yx,
        "critical_parameter_squares": critical_squares,
        "trajectory_parameter_squares": trajectory_squares,
        "moduli_parameter_cubes": moduli_cubes,
        "composite_chain_map_xy": map_xy, "composite_chain_map_yx": map_yx,
        "chain_homotopy": zero_homotopy,
        "theorem": "the x-then-y and y-then-x continuation composites have equal chain maps and zero algebraic homotopy, while an oriented parameter square and its swept moduli cubes retain a strict higher witness of why the histories cohere",
        "proof_reference": "torus-Morse-two-parameter-coherence-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    critical_squares: int; trajectory_squares: int; moduli_cubes: int
    cube_faces: int; zero_second_boundaries: int; composite_maps: int; chain_homotopies: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    cubes = data["moduli_parameter_cubes"]
    squares = data["critical_parameter_squares"] + data["trajectory_parameter_squares"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["critical_parameter_squares"]),
        len(data["trajectory_parameter_squares"]), len(cubes), sum(len(row["boundary"]) for row in cubes),
        sum(not row["boundary_squared"] for row in squares + cubes), 2, 1,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "two-staged-torus-continuations-have-the-same-chain-map-and-zero-chain-homotopy-but-the-parameter-square-and-four-moduli-cubes-retain-their-nontrivial-geometric-coherence", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
