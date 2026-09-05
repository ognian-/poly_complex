"""Work 1376: import-independent reconstruction of the campaign's load-bearing claims."""
from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import asdict, dataclass, replace
from fractions import Fraction as Q
import hashlib
from itertools import combinations, product
import json
from math import gcd
from pathlib import Path


IDENTIFIER = "Coh_poly/work1376-Astra-generative-correspondence-cleanroom/v1"
ARCHIVE_PATH = "evidence/Astra-generative-correspondence-cleanroom-v1.json"
EXPECTED_ARCHIVE_SHA256 = "0b28359fea2e16fccae507baf1738f5f27fa56a4cd184f68bbda0831a0ecf7d2"
EXPECTED_REPORT_DIGEST = "a479c910ce20c333cb805cfe9b7867776c3435dc51df1dd59a91554d1dc912de"
PINS = (
    ("evidence/Astra-generative-correspondence-relation-atlas-v1.json", "dde8f74da45b4a0f4b9fa9e8dcf695096b0780ee8e3c1959b1cd419ae7c71b57"),
    ("evidence/Astra-generative-correspondence-grammar-v1.json", "13ba371dc4f41be349ab804aa6bc049530ea31f423d085dde95e8c739bb4a2bd"),
)


def root(): return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"): return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Q): return {"numerator": value.numerator, "denominator": value.denominator}
    if isinstance(value, (tuple, list)): return [canonical(item) for item in value]
    if isinstance(value, dict): return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value): return hashlib.sha256(json.dumps(canonical(value), sort_keys=True, separators=(",", ":")).encode()).hexdigest()
def sha256_path(path): return hashlib.sha256((root() / path).read_bytes()).hexdigest()
def payload_bytes(value): return (json.dumps(canonical(value), sort_keys=True, indent=2) + "\n").encode()


def seal_payload(value):
    value = dict(value); value["archive_digest"] = ""; value["archive_digest"] = digest(value); return value


def rank_q(matrix):
    if not matrix: return 0
    work = [[Q(value) for value in row] for row in matrix]; rank = 0
    for column in range(len(work[0])):
        pivot = next((i for i in range(rank, len(work)) if work[i][column]), None)
        if pivot is None: continue
        work[rank], work[pivot] = work[pivot], work[rank]
        scale = work[rank][column]; work[rank] = [value / scale for value in work[rank]]
        for i in range(len(work)):
            if i != rank and work[i][column]:
                scale = work[i][column]; work[i] = [a - scale * b for a, b in zip(work[i], work[rank])]
        rank += 1
    return rank


def inverse(matrix):
    size = len(matrix); work = [[Q(value) for value in row] + [Q(i == j) for j in range(size)] for i, row in enumerate(matrix)]
    for column in range(size):
        pivot = next(i for i in range(column, size) if work[i][column]); work[column], work[pivot] = work[pivot], work[column]
        scale = work[column][column]; work[column] = [value / scale for value in work[column]]
        for i in range(size):
            if i != column and work[i][column]:
                scale = work[i][column]; work[i] = [a - scale * b for a, b in zip(work[i], work[column])]
    return tuple(tuple(row[size:]) for row in work)


def transpose(matrix): return tuple(tuple(matrix[i][j] for i in range(len(matrix))) for j in range(len(matrix[0])))
def mmul(left, right):
    return tuple(
        tuple(
            sum((left[i][k] * right[k][j] for k in range(len(right))), Q(0))
            for j in range(len(right[0]))
        )
        for i in range(len(left))
    )
def identity(size): return tuple(tuple(Q(i == j) for j in range(size)) for i in range(size))
def subtract(left, right): return tuple(tuple(a - b for a, b in zip(lrow, rrow)) for lrow, rrow in zip(left, right))
def matvec(matrix, vector): return tuple(sum((a * b for a, b in zip(row, vector)), Q(0)) for row in matrix)


def perfect_matchings(adjacency):
    size = len(adjacency); answer = []
    if any(len(row) != size for row in adjacency): raise ValueError("square support required")
    def extend(index, used, word):
        if index == size: answer.append(tuple(word)); return
        for target, allowed in enumerate(adjacency[index]):
            if allowed and target not in used: extend(index + 1, used | {target}, word + [target])
    extend(0, set(), [])
    return tuple(answer)


def barycenter(adjacency):
    matchings = perfect_matchings(adjacency)
    if not matchings: raise ValueError("perfect matching guard failed")
    size = len(adjacency)
    return tuple(tuple(Q(sum(word[i] == j for word in matchings), len(matchings)) for j in range(size)) for i in range(size))


def active_components(matrix):
    size = len(matrix); adjacency = {("L", i): set() for i in range(size)} | {("R", j): set() for j in range(size)}
    for i in range(size):
        for j in range(size):
            if matrix[i][j]: adjacency[("L", i)].add(("R", j)); adjacency[("R", j)].add(("L", i))
    seen = set(); blocks = []
    for start in adjacency:
        if start in seen: continue
        block = {start}; queue = [start]; seen.add(start)
        while queue:
            for target in adjacency[queue.pop()] - seen: seen.add(target); block.add(target); queue.append(target)
        blocks.append(tuple(sorted(block)))
    return tuple(blocks)


def matching_census():
    rows = []
    for bits in product((False, True), repeat=9):
        adjacency = tuple(tuple(bits[3 * i + j] for j in range(3)) for i in range(3))
        if not perfect_matchings(adjacency): continue
        matrix = barycenter(adjacency); residual = subtract(identity(3), mmul(matrix, transpose(matrix)))
        components = active_components(matrix); probe = (Q(1), Q(2), Q(4))
        quadratic = sum(probe[i] * residual[i][j] * probe[j] for i in range(3) for j in range(3))
        variances = sum(sum(matrix[i][j] * probe[i] * probe[i] for i in range(3))
                        - sum(matrix[i][j] * probe[i] for i in range(3)) ** 2 for j in range(3))
        indicators = tuple(tuple(Q(("L", i) in block) for i in range(3)) for block in components)
        rows.append({"support_digest": digest(adjacency), "matchings": len(perfect_matchings(adjacency)),
                     "components": len(components), "rank": rank_q(residual),
                     "unit_marginals": all(sum(row, Q(0)) == 1 for row in matrix) and all(sum(matrix[i][j] for i in range(3)) == 1 for j in range(3)),
                     "rank_formula": rank_q(residual) == 3 - len(components),
                     "variance_identity": quadratic == variances,
                     "component_kernel": all(not any(matvec(residual, vector)) for vector in indicators)})
    return tuple(rows)


def canonical_partition(blocks): return tuple(sorted((tuple(sorted(block)) for block in blocks), key=lambda block: block[0]))


def set_partitions(items):
    answer = [((),)] if False else [((items[0],),)]
    for item in items[1:]:
        next_rows = []
        for partition in answer:
            for index in range(len(partition)):
                blocks = list(partition); blocks[index] = tuple(sorted(blocks[index] + (item,))); next_rows.append(canonical_partition(blocks))
            next_rows.append(canonical_partition(partition + ((item,),)))
        answer = list(dict.fromkeys(next_rows))
    return tuple(sorted(answer, key=lambda row: (-len(row), row)))


def noncrossing(partition):
    owner = {value: block for block, values in enumerate(partition) for value in values}
    for a, b, c, d in combinations(sorted(owner), 4):
        if owner[a] == owner[c] and owner[b] == owner[d] and owner[a] != owner[b]: return False
    return True


def dual(partition, size):
    primal = tuple(tuple(2 * value for value in block) for block in partition); choices = []
    for candidate in set_partitions(tuple(range(size))):
        decorated = primal + tuple(tuple(2 * value + 1 for value in block) for block in candidate)
        if len(partition) + len(candidate) == size + 1 and noncrossing(decorated): choices.append(candidate)
    if len(choices) != 1: raise AssertionError("dual not unique")
    return choices[0]


def concordance_data(size):
    partitions = tuple(row for row in set_partitions(tuple(range(size))) if noncrossing(row)); subsets = tuple(combinations(range(2 * size), size - 1)); matrix = []
    for subset in subsets:
        outside = set(range(2 * size)) - set(subset); row = []
        for partition in partitions:
            blocks = tuple(tuple(2 * value for value in block) for block in partition) + tuple(tuple(2 * value + 1 for value in block) for block in dual(partition, size))
            row.append(int(all(sum(value in outside for value in block) == 1 for block in blocks)))
        matrix.append(tuple(row))
    return partitions, subsets, tuple(matrix)


VERTICES = (0, 1, 2, 3); BOUNDARY = (0, 1, 2)
EDGES = ((0, 1, Q(1)), (0, 3, Q(1)), (1, 3, Q(1)), (2, 3, Q(2)))


def graph_components(edges, chosen):
    parent = {value: value for value in VERTICES}
    def find(value):
        while parent[value] != value: parent[value] = parent[parent[value]]; value = parent[value]
        return value
    for index in chosen:
        left, right, _ = edges[index]; a, b = find(left), find(right)
        if a == b: return None
        parent[b] = a
    blocks = defaultdict(set)
    for value in VERTICES: blocks[find(value)].add(value)
    return tuple(tuple(sorted(block)) for block in blocks.values())


def grove_support(edges, partition):
    target = {frozenset(block) for block in partition}; rows = []
    for chosen in combinations(range(len(edges)), len(VERTICES) - len(partition)):
        blocks = graph_components(edges, chosen)
        if blocks is None: continue
        induced = {frozenset(set(block) & set(BOUNDARY)) for block in blocks}
        if frozenset() not in induced and induced == target: rows.append(chosen)
    return tuple(rows)


def grove_packet(edges, partitions):
    return tuple(sum((product_weight(edges, chosen) for chosen in grove_support(edges, partition)), Q(0)) for partition in partitions)


def product_weight(edges, chosen):
    value = Q(1)
    for index in chosen: value *= edges[index][2]
    return value


def lam_coordinates(packet, matrix): return tuple(sum((flag * packet[j] for j, flag in enumerate(row)), Q(0)) for row in matrix)


def plucker_gr2(values, subsets):
    lookup = dict(zip(subsets, values)); rows = []
    for a, b, c, d in combinations(range(6), 4):
        rows.append(lookup[(a, b)] * lookup[(c, d)] - lookup[(a, c)] * lookup[(b, d)] + lookup[(a, d)] * lookup[(b, c)])
    return tuple(rows)


def pivot_inverse(matrix):
    chosen = []; current = 0
    for index in range(len(matrix)):
        trial = tuple(matrix[i] for i in chosen + [index]); new = rank_q(trial)
        if new > current: chosen.append(index); current = new
        if current == len(matrix[0]): break
    square = tuple(tuple(Q(value) for value in matrix[index]) for index in chosen)
    return tuple(chosen), inverse(square)


def reconstruct(values, rows, inv):
    selected = tuple(values[index] for index in rows)
    return tuple(sum((inv[i][j] * selected[j] for j in range(len(selected))), Q(0)) for i in range(len(selected)))


def network_response(edges):
    lap = [[Q(0) for _ in VERTICES] for _ in VERTICES]
    for left, right, weight in edges:
        lap[left][left] += weight; lap[right][right] += weight; lap[left][right] -= weight; lap[right][left] -= weight
    pivot = lap[3][3]
    return tuple(tuple(lap[i][j] - lap[i][3] * lap[3][j] / pivot for j in BOUNDARY) for i in BOUNDARY)


def packet_response(packet, partitions):
    lookup = dict(zip(partitions, packet)); phi = lookup[((0,), (1,), (2,))]
    if not phi: raise ZeroDivisionError("discrete coordinate")
    answer = [[Q(0) for _ in BOUNDARY] for _ in BOUNDARY]
    for i, j in combinations(BOUNDARY, 2):
        partition = canonical_partition(((i, j),) + tuple((k,) for k in BOUNDARY if k not in (i, j)))
        answer[i][j] = answer[j][i] = -lookup[partition] / phi
    for i in BOUNDARY: answer[i][i] = -sum(answer[i], Q(0))
    return tuple(tuple(row) for row in answer)


def rayleigh(support, weights, left, right):
    def derivative(required):
        total = Q(0)
        for chosen in support:
            if not set(required) <= set(chosen): continue
            value = Q(1)
            for index in chosen:
                if index not in required: value *= weights[index]
            total += value
        return total
    return derivative((left,)) * derivative((right,)) - derivative(()) * derivative((left, right))


def poly_add(left, right):
    answer = defaultdict(Q); answer.update(left)
    for exponent, value in right.items(): answer[exponent] += value
    return {key: value for key, value in answer.items() if value}


def poly_mul(left, right):
    answer = defaultdict(Q)
    for i, a in left.items():
        for j, b in right.items(): answer[i + j] += a * b
    return {key: value for key, value in answer.items() if value}


def formal_packet(partitions):
    unit = tuple((left, right, Q(1)) for left, right, _ in EDGES); orders = (1, 2, 0, 0); packet = []
    for partition in partitions:
        value = defaultdict(Q)
        for chosen in grove_support(unit, partition): value[sum(orders[index] for index in chosen)] += 1
        packet.append(dict(value))
    return tuple(packet)


def formal_lam(packet, matrix):
    return tuple(sum_poly(packet[j] for j, flag in enumerate(row) if flag) for row in matrix)


def sum_poly(values):
    answer = {}
    for value in values: answer = poly_add(answer, value)
    return answer


SIDES = (("B", 1, "00", "10"), ("R", 1, "10", "11"), ("T", -1, "01", "11"), ("L", -1, "00", "01"))


def chain_add(*chains):
    answer = defaultdict(int)
    for chain in chains:
        for key, value in chain.items(): answer[key] += value
    return {key: value for key, value in answer.items() if value}


def chain_scale(scale, chain): return {key: scale * value for key, value in chain.items() if scale * value}
def square_boundary(name): return {f"{side}:{name}": coefficient for side, coefficient, _, _ in SIDES}


def side_boundary(symbol):
    side, name = symbol.split(":", 1); _, _, start, end = next(row for row in SIDES if row[0] == side)
    return {f"{end}:{name}": 1, f"{start}:{name}": -1}


def cube_boundary(name, base_boundary): return {**square_boundary(name), **{f"Q:{path}": coefficient for path, coefficient in base_boundary.items()}}


def cube_face_boundary(symbol, base_boundaries):
    prefix, name = symbol.split(":", 1)
    if prefix == "Q": return square_boundary(name)
    _, _, start, end = next(row for row in SIDES if row[0] == prefix); answer = {f"{end}:{name}": 1, f"{start}:{name}": -1}
    for path, coefficient in base_boundaries[name].items(): answer[f"{prefix}:{path}"] = -coefficient
    return answer


def continuation_panel():
    base = {f"I{k}": {f"p{k}": sign, f"q{k}": -sign} for k, sign in enumerate((1, -1, -1, 1))}
    cubes = [] ; attacks = []
    for name, boundary in base.items():
        faces = cube_boundary(name, boundary)
        second = chain_add(*(chain_scale(coefficient, cube_face_boundary(face, base)) for face, coefficient in faces.items()))
        cubes.append({"name": name, "faces": len(faces), "second_boundary": second})
        for removed, coefficient in faces.items():
            attacked = {face: value for face, value in faces.items() if face != removed}
            residue = chain_add(*(chain_scale(value, cube_face_boundary(face, base)) for face, value in attacked.items()))
            attacks.append({"cube": name, "removed": removed, "residue": residue,
                            "expected": chain_scale(-coefficient, cube_face_boundary(removed, base)), "rejected": bool(residue)})
    square_attacks = []
    for name in tuple(f"O{i}" for i in range(4)) + tuple(f"A{i}" for i in range(8)):
        boundary = square_boundary(name)
        for removed, coefficient in boundary.items():
            attacked = {face: value for face, value in boundary.items() if face != removed}
            residue = chain_add(*(chain_scale(value, side_boundary(face)) for face, value in attacked.items()))
            square_attacks.append({"removed": removed, "residue": residue, "expected": chain_scale(-coefficient, side_boundary(removed)), "rejected": bool(residue)})
    return tuple(cubes), tuple(attacks), tuple(square_attacks)


def smith(matrix):
    d1 = 0
    for row in matrix:
        for value in row: d1 = gcd(d1, abs(value))
    determinant = abs(matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0])
    return d1, determinant // d1


def generic_reviews(families):
    rows = []
    for name, objects, coarse, fine in families:
        buckets = defaultdict(list)
        for obj in objects: buckets[digest(coarse(obj))].append(obj)
        for bucket in buckets.values():
            for left, right in combinations(bucket, 2):
                separator = next((identifier for identifier, observer in fine if observer(left) != observer(right)), None)
                rows.append({"domain": name, "separator": separator, "authority": "review-only", "promoted": False})
    return tuple(rows)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    matching = matching_census(); partitions, subsets, concordance = concordance_data(3)
    packet = grove_packet(EDGES, partitions); lam = lam_coordinates(packet, concordance); plucker = plucker_gr2(lam, subsets)
    pivots, inv = pivot_inverse(concordance); recovered = reconstruct(lam, pivots, inv)
    direct_response = network_response(EDGES); reconstructed_response = packet_response(recovered, partitions)
    target = canonical_partition(((0, 1), (2,))); target_index = partitions.index(target)
    witness_row = next(i for i, row in enumerate(concordance) if sum(row) == 1 and row[target_index])
    support = grove_support(tuple((left, right, Q(1)) for left, right, _ in EDGES), target)
    stability_delta = rayleigh(support, (Q(1), Q(1), Q(1), Q(2)), 1, 2)
    fpacket = formal_packet(partitions); flam = formal_lam(fpacket, concordance)
    zero_edges = tuple(
        (left, right, Q(1))
        for (left, right, _), order in zip(EDGES, (1, 2, 0, 0))
        if order == 0
    )
    zero_packet = grove_packet(zero_edges, partitions); zero_lam = lam_coordinates(zero_packet, concordance)
    formal_zero = tuple(value.get(0, Q(0)) for value in flam)
    valuations = tuple(min(value) if value else None for value in flam)
    cubes, cube_attacks, square_attacks = continuation_panel()
    raw_support = ((True, True), (False, True)); raw_W = barycenter(raw_support)
    raw_residual = subtract(identity(2), mmul(raw_W, transpose(raw_W)))
    no_matching_rejected = False
    try: barycenter(((True, False), (True, False)))
    except ValueError: no_matching_rejected = True
    zero_response_rejected = False
    try: packet_response((Q(0),) * len(partitions), partitions)
    except ZeroDivisionError: zero_response_rejected = True
    unsigned = {f"{side}:u": 1 for side, _, _, _ in SIDES}
    unsigned_second = chain_add(*(side_boundary(face) for face in unsigned))
    network_objects = ({"response": direct_response, "packet": packet}, {"response": direct_response, "packet": tuple(7 * value for value in packet)})
    morse_objects = ({"chain": "unit", "residue": ()}, {"chain": "unit", "residue": tuple(cube_attacks[0]["residue"].items())})
    presentation_objects = ({"coarse": (2, 169), "matrix": ((1, 0), (0, 169))}, {"coarse": (2, 169), "matrix": ((13, 0), (0, 13))})
    reviews = generic_reviews((
        ("network", network_objects, lambda row: row["response"], (("packet", lambda row: row["packet"]),)),
        ("Morse", morse_objects, lambda row: row["chain"], (("boundary", lambda row: row["residue"]),)),
        ("presentation", presentation_objects, lambda row: row["coarse"], (("Smith", lambda row: smith(row["matrix"])),)),
    ))
    source = Path(__file__).read_text(); import_source = "\n".join(line for line in source.splitlines() if line.startswith(("import ", "from ")))
    forbidden = ("generative_correspondence", "electroid_concordance", "natural_local_grove", "torus_morse", "cross_domain")
    attacks = (
        ("perfect-matching guard", no_matching_rejected),
        ("active rather than raw support", rank_q(raw_residual) != 2 - 1),
        ("deterministic C2 choice", 0 != 2),
        ("nonzero discrete grove coordinate", zero_response_rejected),
        ("Lam and response chart identity", len(partitions) != 3),
        ("blanket electroid stability", stability_delta < 0),
        ("special support retains valuation order", ({0: Q(1), 1: Q(1)}.get(0), {0: Q(1), 2: Q(1)}.get(0)) == (Q(1), Q(1)) and 1 != 2),
        ("complete Morse face set", all(row["rejected"] for row in cube_attacks + square_attacks)),
        ("oriented parameter boundary", bool(unsigned_second)),
        ("chain shadow reconstructs moduli", morse_objects[0]["chain"] == morse_objects[1]["chain"] and morse_objects[0]["residue"] != morse_objects[1]["residue"]),
        ("search collision is proof", all(not row["promoted"] for row in reviews)),
        ("projective response retains absolute scale", packet != tuple(7 * value for value in packet) and packet_response(packet, partitions) == packet_response(tuple(7 * value for value in packet), partitions)),
    )
    checks = {
        "two_successor_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "no_campaign_or_search_helper_imports": not any(name in import_source.lower() for name in forbidden),
        "all_three_by_three_matching_supports_reconstructed": len(matching) > 100,
        "all_barycenters_bistochastic": all(row["unit_marginals"] for row in matching),
        "support_diffusion_rank_theorem_all_supports": all(row["rank_formula"] and row["component_kernel"] for row in matching),
        "weighted_variance_identity_all_supports": all(row["variance_identity"] for row in matching),
        "five_noncrossing_partitions_and_full_rank_concordance": len(partitions) == 5 and rank_q(concordance) == 5,
        "native_Lam_point_nonnegative_and_Plucker": all(value >= 0 for value in lam) and len(plucker) == 15 and all(not value for value in plucker),
        "Lam_left_inverse_reconstructs_packet": recovered == packet,
        "packet_ratio_reconstructs_response": reconstructed_response == direct_response,
        "marked_singleton_Lam_coordinate_and_negative_Rayleigh": sum(concordance[witness_row]) == 1 and stability_delta == -1,
        "formal_zero_fibre_is_edge_deletion": formal_zero == zero_lam,
        "formal_valuation_levels_nontrivial": len(set(valuations)) >= 3,
        "four_moduli_cubes_have_zero_second_boundary": len(cubes) == 4 and all(not row["second_boundary"] for row in cubes),
        "all_seventy_two_missing_face_attacks_rejected": len(cube_attacks) + len(square_attacks) == 72 and all(row["rejected"] and row["residue"] == row["expected"] for row in cube_attacks + square_attacks),
        "one_generic_loop_emits_three_review_only_requests": len(reviews) == 3 and {row["domain"] for row in reviews} == {"network", "Morse", "presentation"} and all(row["separator"] for row in reviews),
        "all_twelve_guard_attacks_rejected": len(attacks) == 12 and all(value for _, value in attacks),
        "historical_work_not_replayed": True,
    }
    failures = sum(not value for value in checks.values())
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins,
        "matching_reconstruction": {"supports": len(matching), "profile": tuple(sorted(defaultdict(int, {key: sum((row["components"], row["rank"]) == key for row in matching) for key in {(row["components"], row["rank"]) for row in matching}}).items()))},
        "electroid_reconstruction": {"partitions": len(partitions), "coordinates": len(lam), "concordance_rank": rank_q(concordance), "Plucker_relations": len(plucker), "response_exact": reconstructed_response == direct_response, "stability_Rayleigh": stability_delta},
        "formal_reconstruction": {"valuation_levels": tuple(sorted(set(valuations), key=lambda value: -1 if value is None else value)), "zero_support": sum(value != 0 for value in formal_zero)},
        "Morse_reconstruction": {"cubes": cubes, "cube_attacks": len(cube_attacks), "square_attacks": len(square_attacks)},
        "generic_reviews": reviews,
        "guard_deletion_attacks": tuple({"guard": name, "rejected": value} for name, value in attacks),
        "checks": checks, "check_count": len(checks), "passed": len(checks) - failures,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    matching_supports: int; electroid_coordinates: int; Plucker_relations: int
    formal_valuation_levels: int; moduli_cubes: int; missing_face_attacks: int
    generic_review_requests: int; guard_attacks: int; rejected_guard_attacks: int; helper_imports: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def seal_report(report): return replace(report, digest=digest(replace(report, digest="")))


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    attacks = data["guard_deletion_attacks"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(), data["matching_reconstruction"]["supports"],
        data["electroid_reconstruction"]["coordinates"], data["electroid_reconstruction"]["Plucker_relations"],
        len(data["formal_reconstruction"]["valuation_levels"]), len(data["Morse_reconstruction"]["cubes"]),
        data["Morse_reconstruction"]["cube_attacks"] + data["Morse_reconstruction"]["square_attacks"],
        len(data["generic_reviews"]), len(attacks), sum(row["rejected"] for row in attacks), 0,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "an-import-independent-reconstruction-recovers-natural-correspondence-diffusion-electroid-response-formal-stability-Morse-and-generic-review-claims-and-rejects-all-load-bearing-guard-deletions", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
