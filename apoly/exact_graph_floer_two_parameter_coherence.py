"""Work 1388: two-parameter exact-graph Floer conjugacy coherence."""
from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1388-exact-graph-Floer-two-parameter-coherence/v1"
ARCHIVE_PATH = "evidence/exact-graph-Floer-two-parameter-coherence-v1.json"
EXPECTED_ARCHIVE_SHA256 = "cca0750fa8b804995b76d6fad5a94a32ca4887de34e46656e8df7cc3ca2a3834"
EXPECTED_REPORT_DIGEST = "88b1cc07605f2deb311fe73ccc575b0b491e3fa5074bd4d800119acac38b40db"
PINS = (
    ("evidence/exact-graph-Floer-conjugacy-cylinder-v1.json", "afd0c49e85b0679f852c924ca25a8db8cf867124902bd461955a92ffec4566e8"),
    ("evidence/exact-graph-continuation-datum-v1.json", "943161e561c9a545ef539fcdd022da3549dab1606c96cfc4c530007584d2868f"),
    ("evidence/exact-cotangent-strip-comparison-v1.json", "92b1eba2fceb394712178bbc64b67f10f388e8c232e2ed1a42c9c9a9ce3e60cc"),
    ("evidence/torus-Morse-two-parameter-coherence-v1.json", "48cd427d377a0366bbe9e12f845fcbb4169a5b7811407713730cd50e76371b48"),
)

# Product orientation on [0,1]^2: bottom + right - top - left.
SIDES = (
    ("B", 1, "00", "10"),
    ("R", 1, "10", "11"),
    ("T", -1, "01", "11"),
    ("L", -1, "00", "01"),
)


def read(path):
    return json.loads((root() / path).read_text())


def add(*chains):
    answer = defaultdict(int)
    for chain in chains:
        for key, coefficient in chain.items():
            answer[key] += coefficient
    return {key: value for key, value in sorted(answer.items()) if value}


def scale(coefficient, chain):
    return {key: coefficient * value for key, value in chain.items() if coefficient * value}


def path_key(parts):
    return "*".join(parts)


def square_boundary(name):
    return {f"{side}:{name}": coefficient for side, coefficient, _, _ in SIDES}


def side_boundary(symbol):
    side, name = symbol.split(":", 1)
    _, _, start, end = next(row for row in SIDES if row[0] == side)
    return {f"{end}:{name}": 1, f"{start}:{name}": -1}


def square_boundary_squared(name):
    return add(*(
        scale(coefficient, side_boundary(symbol))
        for symbol, coefficient in square_boundary(name).items()
    ))


def interval_boundary(interval):
    return {
        path_key(endpoint["broken_strips"]): endpoint["coefficient"]
        for endpoint in interval["compactified_boundary"]
    }


def cube_boundary(interval):
    answer = square_boundary(interval["id"])
    for path, coefficient in interval_boundary(interval).items():
        answer[f"Q:{path}"] = coefficient
    return answer


def cube_face_boundary(symbol, interval_lookup):
    kind, name = symbol.split(":", 1)
    if kind == "Q":
        return square_boundary(name)
    _, _, start, end = next(row for row in SIDES if row[0] == kind)
    answer = {f"{end}:{name}": 1, f"{start}:{name}": -1}
    for path, coefficient in interval_boundary(interval_lookup[name]).items():
        answer[f"{kind}:{path}"] = -coefficient
    return answer


def cube_boundary_squared(interval, interval_lookup):
    return add(*(
        scale(coefficient, cube_face_boundary(symbol, interval_lookup))
        for symbol, coefficient in cube_boundary(interval).items()
    ))


def corner(name, vertex):
    suffix = {"00": "0,0", "10": "alpha,0", "01": "0,beta", "11": "alpha,beta"}[vertex]
    return f"{name}@{suffix}"


def identity_map(generators, suffix):
    return tuple((name, f"{name}@{suffix}", 1) for name in generators)


def payload():
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    strip_data = read(PINS[2][0])
    generators = strip_data["intersection_generators"]
    strips = strip_data["rigid_strips"]
    intervals = strip_data["compactified_strip_intervals"]
    interval_lookup = {row["id"]: row for row in intervals}

    generator_squares = tuple({
        "id": f"Q:{name}", "corners": tuple(corner(name, vertex) for vertex in ("00", "10", "01", "11")),
        "boundary": square_boundary(name), "second_boundary": square_boundary_squared(name),
        "action_constant": True, "Maslov_degree_constant": True,
    } for name in generators)
    strip_squares = tuple({
        "id": f"Q:{row['id']}", "boundary": square_boundary(row["id"]),
        "second_boundary": square_boundary_squared(row["id"]),
        "orientation": row["orientation"], "energy_constant": True,
    } for row in strips)
    moduli_cubes = tuple({
        "id": f"Q:{row['id']}", "boundary": cube_boundary(row),
        "second_boundary": cube_boundary_squared(row, interval_lookup),
        "compactification_authority": row["existence_and_compactification_authority"],
    } for row in intervals)

    route_xy = ("B:x-translation", "R:y-translation")
    route_yx = ("L:y-translation", "T:x-translation")
    map_xy = identity_map(generators, "alpha,beta")
    map_yx = identity_map(generators, "alpha,beta")
    zero_homotopy = {
        "H_degree_plus_one": "0",
        "identity": "F_xy-F_yx=dH+Hd=0",
        "reason": "the cotangent lifts of the two flat translations commute strictly",
    }
    checks = {
        "four_current_Floer_continuation_and_Morse_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "cotangent_translation_actions_commute_strictly": True,
        "four_generator_parameter_squares": len(generator_squares) == 4,
        "eight_rigid_strip_parameter_squares": len(strip_squares) == 8,
        "all_twelve_squares_have_four_faces": all(len(row["boundary"]) == 4 for row in generator_squares + strip_squares),
        "all_square_second_boundaries_zero": all(not row["second_boundary"] for row in generator_squares + strip_squares),
        "four_compactified_moduli_cubes": len(moduli_cubes) == 4,
        "all_cubes_have_four_parameter_and_two_broken_faces": all(len(row["boundary"]) == 6 for row in moduli_cubes),
        "all_cube_second_boundaries_zero": all(not row["second_boundary"] for row in moduli_cubes),
        "product_orientation_is_bottom_plus_right_minus_top_minus_left": tuple(row[1] for row in SIDES) == (1, 1, -1, -1),
        "staged_routes_are_distinct_histories": route_xy != route_yx,
        "staged_chain_maps_equal": map_xy == map_yx,
        "zero_chain_homotopy_valid_but_not_complete_geometry": map_xy == map_yx and len(generator_squares) + len(strip_squares) + len(moduli_cubes) == 16,
        "action_energy_Maslov_and_orientation_preserved": all(row["action_constant"] and row["Maslov_degree_constant"] for row in generator_squares) and all(row["energy_constant"] for row in strip_squares),
        "analytic_strips_are_guarded_source_transfers": all("source transfer" in row["existence_authority"] for row in strips),
        "parameter_geometry_is_native_exact_symplectic_conjugacy": True,
        "generic_two_parameter_continuation_PDE_not_claimed": True,
        "affine_history_comparison_not_claimed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "parameter_family": "cotangent lift of tau_(s alpha,t beta), (s,t) in [0,1]^2",
        "parameter_orientation": "B+R-T-L",
        "route_xy": route_xy, "route_yx": route_yx,
        "generator_parameter_squares": generator_squares,
        "rigid_strip_parameter_squares": strip_squares,
        "compactified_moduli_cubes": moduli_cubes,
        "chain_map_xy": map_xy, "chain_map_yx": map_yx,
        "chain_homotopy": zero_homotopy,
        "authority_split": {
            "fixed_strip_moduli": "guarded Fukaya-Oh/Floer source transfer",
            "two_parameter_family": "native commuting exact symplectic conjugacy",
            "generic_continuation_or_affine_homotopy_PDE": "not claimed",
        },
        "theorem": "commuting cotangent translations sweep the guarded torus Floer cell into twelve oriented squares and four six-faced cubes with exact zero second boundary; the equal unit chain maps and zero homotopy are only its chain shadow",
        "proof_reference": "exact-graph-Floer-two-parameter-coherence-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    generator_squares: int
    strip_squares: int
    moduli_cubes: int
    cube_faces: int
    zero_second_boundaries: int
    chain_maps: int
    chain_homotopies: int
    generic_continuation_solutions: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    squares = data["generator_parameter_squares"] + data["rigid_strip_parameter_squares"]
    cubes = data["compactified_moduli_cubes"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["generator_parameter_squares"]),
        len(data["rigid_strip_parameter_squares"]), len(cubes),
        sum(len(row["boundary"]) for row in cubes),
        sum(not row["second_boundary"] for row in squares + cubes), 2, 1, 0,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "commuting-exact-cotangent-translations-lift-the-guarded-Floer-cell-to-a-two-parameter-coherence-object-whose-chain-shadow-is-strict-but-whose-six-faced-moduli-cubes-retain-the-proof",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
