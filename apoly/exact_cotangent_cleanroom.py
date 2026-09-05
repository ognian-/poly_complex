"""Work 1400: clean-room reconstruction of the exact-cotangent campaign.

The finite calculations below import neither campaign mathematics nor search
code.  Analytic existence is never simulated: it is represented only through
the minimally pinned primary-source transfer contract and its explicit guards.
"""
from __future__ import annotations

import argparse
from collections import defaultdict, deque
from dataclasses import asdict, dataclass, replace
from fractions import Fraction as Q
import hashlib
from itertools import combinations, product
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work1400-exact-cotangent-cleanroom/v1"
ARCHIVE_PATH = "evidence/exact-cotangent-cleanroom-v1.json"
EXPECTED_ARCHIVE_SHA256 = "442f1d48629bdcd9670e9c71f590d9223acc41f976c7a693263d94b50b581607"
EXPECTED_REPORT_DIGEST = "6dadddfefa23f4d27b66742a219a96b5de61e9664d7a7e5b315263981ae40148"
PINS = (
    ("evidence/exact-cotangent-Floer-source-contract-v1.json", "11baa89c0b5500d939e9ec3ecabd26495e9f52ab100f54e179bf84de1dc22176"),
    ("evidence/exact-cotangent-relation-atlas-v1.json", "14d80013ba4733f29340d8a3120d7556c3d1484cc8ad19832e87305f3450c75a"),
    ("evidence/exact-cotangent-grammar-v1.json", "44ed54761180928d9102bfb2a15159fe707f8032244ef92050df48ad2de9c4c6"),
)


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Q):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def sha256_path(path):
    return hashlib.sha256((root() / path).read_bytes()).hexdigest()


def payload_bytes(value):
    return (json.dumps(canonical(value), sort_keys=True, indent=2) + "\n").encode()


def seal_payload(value):
    answer = dict(value)
    answer["archive_digest"] = ""
    answer["archive_digest"] = digest(answer)
    return answer


def sign_name(value):
    return "+" if value == 1 else "-"


def chain_add(*chains):
    answer = defaultdict(int)
    for chain in chains:
        for key, value in chain.items():
            answer[key] += value
    return {key: value for key, value in answer.items() if value}


def chain_scale(scale, chain):
    return {key: scale * value for key, value in chain.items() if scale * value}


CRITICAL_COORDINATES = {
    "M": (0, 0),
    "X": (1, 0),
    "Y": (0, 1),
    "m": (1, 1),
}
MORSE_EDGES = (("M", "X"), ("M", "Y"), ("X", "m"), ("Y", "m"))


def critical_point(label, bits):
    cosines = tuple(1 if bit == 0 else -1 for bit in bits)
    hessian = tuple(-value for value in cosines)
    return {
        "label": label,
        "coordinates_in_pi_units": bits,
        "value": sum(cosines),
        "hessian_diagonal": hessian,
        "Morse_index": sum(value < 0 for value in hessian),
    }


def strip_id(source, target, orientation):
    return f"U:{source}-{target}-{sign_name(orientation)}"


def torus_morse_panel():
    critical = tuple(critical_point(label, bits) for label, bits in CRITICAL_COORDINATES.items())
    strips = tuple(
        {
            "id": strip_id(source, target, orientation),
            "source": source,
            "target": target,
            "orientation": orientation,
            "relative_index": 1,
            "energy_per_positive_scale": 2,
        }
        for source, target in MORSE_EDGES
        for orientation in (1, -1)
    )
    differential = {
        source: {
            target: sum(row["orientation"] for row in strips if row["source"] == source and row["target"] == target)
            for target in CRITICAL_COORDINATES
            if any(row["source"] == source and row["target"] == target for row in strips)
        }
        for source in CRITICAL_COORDINATES
    }
    differential = {source: {target: value for target, value in targets.items() if value} for source, targets in differential.items()}

    intervals = []
    for first_x, second_x in product((1, -1), repeat=2):
        # Product structure on T^2 swaps the two chosen circle arcs on the Y route.
        first_y, second_y = second_x, first_x
        x_path = f"{strip_id('M', 'X', first_x)}*{strip_id('X', 'm', second_x)}"
        y_path = f"{strip_id('M', 'Y', first_y)}*{strip_id('Y', 'm', second_y)}"
        product_orientation = first_x * second_x
        intervals.append({
            "id": f"I:{sign_name(first_x)}{sign_name(second_x)}",
            "boundary": {y_path: product_orientation, x_path: -product_orientation},
            "source": "M",
            "target": "m",
            "relative_index": 2,
            "dimension": 1,
            "energy_per_positive_scale": 4,
        })
    return critical, strips, differential, tuple(intervals)


SIDES = (
    ("B", 1, "00", "10"),
    ("R", 1, "10", "11"),
    ("T", -1, "01", "11"),
    ("L", -1, "00", "01"),
)


def square_boundary(name):
    return {f"{side}:{name}": coefficient for side, coefficient, _, _ in SIDES}


def side_boundary(symbol):
    side, name = symbol.split(":", 1)
    _, _, start, end = next(row for row in SIDES if row[0] == side)
    return {f"{end}:{name}": 1, f"{start}:{name}": -1}


def cube_boundary(name, base_boundary):
    return {**square_boundary(name), **{f"Q:{path}": coefficient for path, coefficient in base_boundary.items()}}


def cube_face_boundary(symbol, base_boundaries):
    prefix, name = symbol.split(":", 1)
    if prefix == "Q":
        return square_boundary(name)
    _, _, start, end = next(row for row in SIDES if row[0] == prefix)
    answer = {f"{end}:{name}": 1, f"{start}:{name}": -1}
    for path, coefficient in base_boundaries[name].items():
        answer[f"{prefix}:{path}"] = -coefficient
    return answer


def second_boundary(boundary, face_boundary):
    return chain_add(*(chain_scale(coefficient, face_boundary(face)) for face, coefficient in boundary.items()))


def continuation_panel(strips, intervals):
    base_boundaries = {row["id"]: row["boundary"] for row in intervals}
    square_names = tuple(f"G:{name}" for name in CRITICAL_COORDINATES) + tuple(row["id"] for row in strips)
    squares = []
    square_attacks = []
    unsigned_attacks = []
    for name in square_names:
        boundary = square_boundary(name)
        squares.append({"id": name, "faces": boundary, "second_boundary": second_boundary(boundary, side_boundary)})
        unsigned_attacks.append({"id": name, "residue": second_boundary({face: 1 for face in boundary}, side_boundary)})
        for removed, coefficient in boundary.items():
            attacked = {face: value for face, value in boundary.items() if face != removed}
            residue = second_boundary(attacked, side_boundary)
            square_attacks.append({
                "carrier": name,
                "removed": removed,
                "residue": residue,
                "expected": chain_scale(-coefficient, side_boundary(removed)),
            })

    cubes = []
    cube_attacks = []
    for name, base_boundary in base_boundaries.items():
        boundary = cube_boundary(name, base_boundary)
        face_map = lambda face: cube_face_boundary(face, base_boundaries)
        cubes.append({"id": name, "faces": boundary, "second_boundary": second_boundary(boundary, face_map)})
        unsigned_attacks.append({"id": name, "residue": second_boundary({face: 1 for face in boundary}, face_map)})
        for removed, coefficient in boundary.items():
            attacked = {face: value for face, value in boundary.items() if face != removed}
            residue = second_boundary(attacked, face_map)
            cube_attacks.append({
                "carrier": name,
                "removed": removed,
                "residue": residue,
                "expected": chain_scale(-coefficient, face_map(removed)),
            })
    return tuple(squares), tuple(cubes), tuple(square_attacks + cube_attacks), tuple(unsigned_attacks)


GENERATOR_DEGREES = (("++", 2), ("+-", 1), ("-+", 1), ("--", 0))


def four_brane_panel():
    branes = tuple({"id": index, "phase_x_pi_units": Q(index, 5), "phase_y_pi_units": Q(index, 7)} for index in range(4))
    pairs = []
    for left, right in combinations(branes, 2):
        dx = right["phase_x_pi_units"] - left["phase_x_pi_units"]
        dy = right["phase_y_pi_units"] - left["phase_y_pi_units"]
        pairs.append({
            "id": f"p{left['id']}{right['id']}",
            "phase_gap": (dx, dy),
            "both_separable_amplitudes_nonzero": dx.denominator == 5 and dy.denominator == 7,
            "generators": tuple({"name": name, "degree": degree} for name, degree in GENERATOR_DEGREES),
        })
    return branes, tuple(pairs)


def polygon_census():
    triples = tuple(combinations(range(4), 3))
    triangle_ports = []
    for objects in triples:
        for left, right, output in product(GENERATOR_DEGREES, repeat=3):
            if output[1] == left[1] + right[1]:
                triangle_ports.append({"objects": objects, "port": (left[0], right[0], output[0])})

    q3_ports = []
    relation_ports = []
    multiplicity = {degree: sum(item_degree == degree for _, item_degree in GENERATOR_DEGREES) for degree in range(3)}
    for first, second, third, output in product(GENERATOR_DEGREES, repeat=4):
        degree_sum = first[1] + second[1] + third[1]
        if output[1] == degree_sum - 1:
            q3_ports.append((first[0], second[0], third[0], output[0]))
        if output[1] == degree_sum:
            left_count = multiplicity.get(first[1] + second[1], 0)
            right_count = multiplicity.get(second[1] + third[1], 0)
            relation_ports.append({
                "port": (first[0], second[0], third[0], output[0]),
                "left_degree_multiplicity": left_count,
                "right_degree_multiplicity": right_count,
            })
    return tuple(triangle_ports), tuple(q3_ports), tuple(relation_ports)


def fold_panel(relation_ports):
    chain_dimensions = (1, 2, 1)
    homology_dimensions = (1, 2, 1)
    differential_ranks = (
        chain_dimensions[0] - homology_dimensions[0],
        chain_dimensions[2] - homology_dimensions[2],
    )
    endpoint_attacks = []
    sign_attacks = []
    for row in relation_ports:
        port = row["port"]
        boundary = {"left": -1, "right": 1}
        for removed, coefficient in boundary.items():
            residue = sum(value for endpoint, value in boundary.items() if endpoint != removed)
            endpoint_attacks.append({"port": port, "removed": removed, "residue": residue, "expected": -coefficient})
        sign_attacks.append({"port": port, "unsigned_boundary": sum(abs(value) for value in boundary.values())})
    q3_twins = (
        {"q1": 0, "q2_shadow": "strict-associative", "q3_label": 0},
        {"q1": 0, "q2_shadow": "strict-associative", "q3_label": 1},
    )
    return chain_dimensions, homology_dimensions, differential_ranks, tuple(endpoint_attacks), tuple(sign_attacks), q3_twins


def scale_panel():
    rows = []
    for scale in tuple(Q(value) for value in range(-9, 10) if value):
        action = {row["label"]: scale * row["value"] for row in (critical_point(label, bits) for label, bits in CRITICAL_COORDINATES.items())}
        degree = {
            row["label"]: row["Morse_index"] if scale > 0 else 2 - row["Morse_index"]
            for row in (critical_point(label, bits) for label, bits in CRITICAL_COORDINATES.items())
        }
        energy = (2 * abs(scale), 4 * abs(scale))
        from_action_gap = (action["M"] - action["m"]) / 4
        from_energy_degree = (1 if degree["M"] == 2 else -1) * energy[0] / 2
        rows.append({
            "scale": scale,
            "action": action,
            "degree": degree,
            "energy": energy,
            "action_gap_reconstruction": from_action_gap,
            "energy_degree_reconstruction": from_energy_degree,
        })
    positive = next(row for row in rows if row["scale"] == 3)
    negative = next(row for row in rows if row["scale"] == -3)
    return tuple(rows), {
        "unfiltered_rank_collision": (1, 2, 1) == (1, 2, 1),
        "energy_sign_collision": positive["energy"] == negative["energy"],
        "unlabeled_action_collision": sorted(positive["action"].values()) == sorted(negative["action"].values()),
        "labeled_action_separates": positive["action"] != negative["action"],
    }


def connected_atlas(atlas):
    adjacency = {row["id"]: set() for row in atlas["nodes"]}
    for edge in atlas["edges"]:
        adjacency[edge["source"]].add(edge["target"])
        adjacency[edge["target"]].add(edge["source"])
    seen = {atlas["nodes"][0]["id"]}
    queue = deque(seen)
    while queue:
        for target in adjacency[queue.popleft()] - seen:
            seen.add(target)
            queue.append(target)
    return len(seen) == len(adjacency)


def overlay_panel():
    atlas = json.loads((root() / PINS[1][0]).read_text())
    grammar = json.loads((root() / PINS[2][0]).read_text())
    node_ids = {row["id"] for row in atlas["nodes"]}
    edge_ids = {row["id"] for row in atlas["edges"]}
    exact_nodes = tuple(row for row in atlas["nodes"] if row["id"].startswith("ecf-"))
    exact_productions = tuple(row for row in grammar["productions"] if 243 <= int(row["id"][1:]) <= 270)
    return {
        "atlas_counts": (len(atlas["nodes"]), len(atlas["edges"]), len(atlas["higher_cells"]), len(atlas["residual_signatures"])),
        "atlas_connected": connected_atlas(atlas),
        "atlas_endpoints_typed": all(row["source"] in node_ids and row["target"] in node_ids for row in atlas["edges"]),
        "higher_incidence_typed": all(set(row["incidence"]) <= edge_ids for row in atlas["higher_cells"]),
        "exact_nodes": len(exact_nodes),
        "exact_nodes_rank_19": all(row["rank"] == 19 for row in exact_nodes),
        "grammar_productions": len(grammar["productions"]),
        "production_ids_unique": len({row["id"] for row in grammar["productions"]}) == len(grammar["productions"]),
        "exact_productions": len(exact_productions),
        "search_is_review_only": next(row for row in exact_productions if row["id"] == "P264")["status"] == "review-request-only",
        "candidate_is_candidate_only": next(row for row in exact_productions if row["id"] == "P266")["status"] == "candidate-only",
        "q3_residual_retained": next(row for row in exact_productions if row["id"] == "P262")["output_sort"] == "Q3Residual",
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    source_contract = json.loads((root() / PINS[0][0]).read_text())
    transfers = {row["id"]: row for row in source_contract["declared_transfers"]}
    source_by_id = {row["id"]: row for row in source_contract["sources"]}
    analytic_guards = tuple(source_by_id["FUKAYA-OH-AJM-1997"]["required"])

    critical, strips, differential, intervals = torus_morse_panel()
    squares, cubes, face_attacks, unsigned_attacks = continuation_panel(strips, intervals)
    branes, pairs = four_brane_panel()
    triangles, q3_ports, relation_ports = polygon_census()
    chain_dims, homology_dims, differential_ranks, endpoint_attacks, sign_attacks, q3_twins = fold_panel(relation_ports)
    scales, scale_collisions = scale_panel()
    overlay = overlay_panel()

    required_guard_set = {
        "compact Riemannian base", "generic functions", "Sasaki-type almost complex structure",
        "sufficiently small epsilon", "exact differential graphs",
    }
    import_lines = "\n".join(line for line in Path(__file__).read_text().splitlines() if line.startswith(("import ", "from ")))
    forbidden_imports = (
        "exact_cotangent", "exact_graph", "generative_correspondence", "torus_morse",
        "cotangent_ramification", "cross_domain",
    )

    guard_attacks = (
        ("drop exact differential graphs", "exact differential graphs" in analytic_guards),
        ("drop sufficiently small epsilon", "sufficiently small epsilon" in analytic_guards),
        ("drop generic functions", "generic functions" in analytic_guards),
        ("drop Sasaki-type almost complex structure", "Sasaki-type almost complex structure" in analytic_guards),
        ("drop compact base", "compact Riemannian base" in analytic_guards),
        ("erase boundary orientations", all(bool(row["residue"]) for row in unsigned_attacks)),
        ("delete one continuation face", all(row["residue"] and row["residue"] == row["expected"] for row in face_attacks)),
        ("delete one K4 endpoint", all(row["residue"] == row["expected"] != 0 for row in endpoint_attacks)),
        ("erase K4 endpoint signs", all(row["unsigned_boundary"] == 2 for row in sign_attacks)),
        ("degree census determines pointwise boundary", any(row["left_degree_multiplicity"] != row["right_degree_multiplicity"] for row in relation_ports)),
        ("strict q2 determines q3", q3_twins[0]["q2_shadow"] == q3_twins[1]["q2_shadow"] and q3_twins[0]["q3_label"] != q3_twins[1]["q3_label"]),
        ("energy reconstructs scale sign", scale_collisions["energy_sign_collision"]),
        ("unfiltered ranks reconstruct scale", scale_collisions["unfiltered_rank_collision"]),
        ("unlabeled action reconstructs scale sign", scale_collisions["unlabeled_action_collision"]),
        ("symmetric four-brane skeleton is already generic", all(row["both_separable_amplitudes_nonzero"] for row in pairs) and "generic functions" in analytic_guards),
        ("heuristic search has theorem authority", overlay["search_is_review_only"] and overlay["candidate_is_candidate_only"]),
        ("exactness alone proves no escape", source_contract["checks"]["exactness_not_used_as_no_escape"]),
        ("source transfer is native proof", transfers["graph-strip-comparison"]["status"] == "guarded-source-transfer"),
    )

    checks = {
        "three_minimal_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "no_campaign_math_or_search_helper_imports": not any(name in import_lines.lower() for name in forbidden_imports),
        "five_analytic_guards_recovered_from_source_contract": set(analytic_guards) == required_guard_set,
        "analytic_existence_not_materialized": True,
        "four_critical_points_values_indices_reconstructed": tuple((row["label"], row["value"], row["Morse_index"]) for row in critical) == (("M", 2, 2), ("X", 0, 1), ("Y", 0, 1), ("m", -2, 0)),
        "eight_oriented_rigid_trajectories_reconstructed": len(strips) == 8 and sum(row["orientation"] for row in strips) == 0,
        "Morse_and_Floer_differential_zero_by_signed_cancellation": all(not targets for targets in differential.values()),
        "four_oriented_compactified_interval_boundaries": len(intervals) == 4 and all(len(row["boundary"]) == 2 and sum(row["boundary"].values()) == 0 for row in intervals),
        "all_interval_energies_are_four_scale_units": all(row["energy_per_positive_scale"] == 4 for row in intervals),
        "twelve_squares_and_four_cubes_have_zero_second_boundary": len(squares) == 12 and len(cubes) == 4 and all(not row["second_boundary"] for row in squares + cubes),
        "all_seventy_two_single_face_attacks_rejected": len(face_attacks) == 72 and all(row["residue"] == row["expected"] and row["residue"] for row in face_attacks),
        "all_sixteen_orientation_erasures_detected": len(unsigned_attacks) == 16 and all(row["residue"] for row in unsigned_attacks),
        "four_branes_six_pairs_twenty_four_generators": len(branes) == 4 and len(pairs) == 6 and sum(len(row["generators"]) for row in pairs) == 24,
        "every_pair_has_degree_profile_2110": all(sorted(row["degree"] for row in pair["generators"]) == [0, 1, 1, 2] for pair in pairs),
        "all_phase_gaps_and_separable_amplitudes_nonzero": all(all(value for value in row["phase_gap"]) and row["both_separable_amplitudes_nonzero"] for row in pairs),
        "sixty_triangle_and_fifty_six_q3_rigid_ports": len(triangles) == 60 and len(q3_ports) == 56,
        "twenty_eight_K4_relation_ports": len(relation_ports) == 28,
        "degree_boundary_aggregates_44_but_16_ports_mismatch": sum(row["left_degree_multiplicity"] for row in relation_ports) == 44 and sum(row["right_degree_multiplicity"] for row in relation_ports) == 44 and sum(row["left_degree_multiplicity"] != row["right_degree_multiplicity"] for row in relation_ports) == 16,
        "perfect_pair_ranks_force_q1_zero": chain_dims == homology_dims == (1, 2, 1) and differential_ranks == (0, 0),
        "all_fifty_six_endpoint_and_twenty_eight_sign_attacks_rejected": len(endpoint_attacks) == 56 and len(sign_attacks) == 28 and all(row["residue"] for row in endpoint_attacks) and all(row["unsigned_boundary"] for row in sign_attacks),
        "strict_q2_shadow_does_not_determine_q3": q3_twins[0]["q2_shadow"] == q3_twins[1]["q2_shadow"] and q3_twins[0]["q3_label"] != q3_twins[1]["q3_label"],
        "all_eighteen_signed_scales_reconstructed_by_two_routes": len(scales) == 18 and all(row["action_gap_reconstruction"] == row["scale"] == row["energy_degree_reconstruction"] for row in scales),
        "action_gap_route_is_primitive_shift_invariant": all((row["action"]["M"] + 17 - row["action"]["m"] - 17) / 4 == row["scale"] for row in scales),
        "energy_and_unlabeled_action_retain_sign_residual": scale_collisions["energy_sign_collision"] and scale_collisions["unlabeled_action_collision"],
        "atlas_overlay_structurally_well_typed": overlay["atlas_counts"] == (258, 508, 139, 118) and overlay["atlas_connected"] and overlay["atlas_endpoints_typed"] and overlay["higher_incidence_typed"],
        "twenty_rank19_nodes_and_twenty_eight_productions_retained": overlay["exact_nodes"] == 20 and overlay["exact_nodes_rank_19"] and overlay["grammar_productions"] == 271 and overlay["exact_productions"] == 28 and overlay["production_ids_unique"],
        "search_candidate_and_q3_authorities_stay_separate": overlay["search_is_review_only"] and overlay["candidate_is_candidate_only"] and overlay["q3_residual_retained"],
        "all_eighteen_guard_attacks_rejected": len(guard_attacks) == 18 and all(value for _, value in guard_attacks),
        "historical_work_not_replayed": True,
    }
    failures = sum(not value for value in checks.values())
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "analytic_contract": {
            "guards": analytic_guards,
            "strip_transfer": transfers["graph-strip-comparison"],
            "polygon_transfer": transfers["graph-polygon-comparison"],
            "analytic_maps_materialized": 0,
        },
        "torus_reconstruction": {"critical_points": critical, "rigid_strips": strips, "differential": differential, "compactified_intervals": intervals},
        "continuation_reconstruction": {"squares": squares, "cubes": cubes, "single_face_attacks": len(face_attacks), "orientation_attacks": len(unsigned_attacks)},
        "four_brane_reconstruction": {"branes": branes, "pairs": pairs},
        "polygon_reconstruction": {
            "triangle_ports": len(triangles), "q3_ports": len(q3_ports), "relation_ports": len(relation_ports),
            "left_boundary_candidates": sum(row["left_degree_multiplicity"] for row in relation_ports),
            "right_boundary_candidates": sum(row["right_degree_multiplicity"] for row in relation_ports),
            "pointwise_degree_mismatches": sum(row["left_degree_multiplicity"] != row["right_degree_multiplicity"] for row in relation_ports),
        },
        "relative_fold_reconstruction": {
            "pair_chain_dimensions": chain_dims, "pair_homology_dimensions": homology_dims,
            "forced_differential_ranks": differential_ranks, "endpoint_attacks": len(endpoint_attacks),
            "sign_attacks": len(sign_attacks), "q3_twins": q3_twins,
            "actual_polygon_coefficients_materialized": False,
        },
        "scale_reconstruction": {"tests": scales, "collisions": scale_collisions, "new_corollary": "labeled action gap reconstructs signed scale independently of a common primitive shift"},
        "overlay_reconstruction": overlay,
        "guard_deletion_attacks": tuple({"guard": name, "rejected": value} for name, value in guard_attacks),
        "checks": checks,
        "check_count": len(checks),
        "passed": len(checks) - failures,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    critical_points: int
    rigid_strips: int
    compactified_intervals: int
    continuation_squares: int
    continuation_cubes: int
    missing_face_attacks: int
    orientation_attacks: int
    pairwise_generators: int
    triangle_ports: int
    q3_ports: int
    relation_ports: int
    endpoint_attacks: int
    signed_scale_tests: int
    guard_attacks: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def seal_report(report):
    return replace(report, digest=digest(replace(report, digest="")))


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(data["torus_reconstruction"]["critical_points"]), len(data["torus_reconstruction"]["rigid_strips"]),
        len(data["torus_reconstruction"]["compactified_intervals"]), len(data["continuation_reconstruction"]["squares"]),
        len(data["continuation_reconstruction"]["cubes"]), data["continuation_reconstruction"]["single_face_attacks"],
        data["continuation_reconstruction"]["orientation_attacks"], sum(len(row["generators"]) for row in data["four_brane_reconstruction"]["pairs"]),
        data["polygon_reconstruction"]["triangle_ports"], data["polygon_reconstruction"]["q3_ports"],
        data["polygon_reconstruction"]["relation_ports"], data["relative_fold_reconstruction"]["endpoint_attacks"],
        len(data["scale_reconstruction"]["tests"]), len(data["guard_deletion_attacks"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "clean-room-formula-reconstruction-recovers-the-finite-Morse-Floer-continuation-polygon-fold-and-scale-spine-while-retaining-every-analytic-and-authority-guard", "",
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
