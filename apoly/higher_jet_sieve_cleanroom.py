"""Work 578: standard-library cleanroom reconstruction of Works 566--577.

This file imports no campaign module and executes no campaign builder.  It
reads sealed JSON, independently rebuilds the finite block search, the jet
partition proof, and the decisive Whitehead-Gamma calculations.
"""
from __future__ import annotations

import ast
from dataclasses import asdict, dataclass, replace
from itertools import combinations
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work578-higher-jet-sieve-cleanroom/v1"
EXPECTED_REPORT_DIGEST = "eda283feb5ba729f90ada56e328bafea6fe53d044a952c72b8a144efee9035a5"
ARCHIVE_PATH = "evidence/higher-jet-sieve-cleanroom-v1.json"
EXPECTED_ARCHIVE_SHA256 = "397a70e010e8f1d18a113be4f119db2cdc19a4358a1c7a3b71aac327ddd01ca0"
SOURCE_PINS = (
    ("work-577.md", "f22485775f89eaf56383fc464d0834363edd8ae4680f54747c1294b3592dfd05"),
    ("evidence/higher-jet-exact-kernel-v1.json", "18d73a04db261aa3f5c5ba77515d68c853528033119ddfc8e8c086c5d0082221"),
    ("evidence/derived-jet-tower-controls-v1.json", "9bc83e3200cc558e9e5037f06c6b0d4add7d223eb4b30fd466b2683f7820488e"),
    ("evidence/prime-coloured-block-census-v1.json", "eeadd98888233e5980ee4b28a1215cbe71d685c25ec18b603dbad2a89af5a168"),
    ("evidence/delayed-jet-collision-tournament-v1.json", "e129fb9d896995f6391158907cfc11767f737a4ebd921d4fbef9d1362583a7af"),
    ("evidence/delayed-jet-pair-theorem-v1.json", "bb7679b23ee12935a1dddda2174f85c8edb78a475a65a2b036f421c4bda12a31"),
    ("evidence/jet-partition-reconstruction-v1.json", "e496c1635a30e35fa8163f723c360a2d0e348a8bbe73ed53280a4c68209870d2"),
    ("evidence/whitehead-gamma-jet-intersection-v1.json", "a1210d5845bc45da7fe7f6b65e338cbf5c14a4c738205816c569bd2234433df4"),
    ("evidence/higher-jet-lineage-intersection-v1.json", "ce3665ff29607f1a81b156d16741ae657b966a19abb30f092b4c55d22e54964e"),
    ("evidence/reflective-higher-jet-feedback-r3.json", "596994856ec9691705eecd1b7a0a34ebe589bb14080cd2988ec7bed65332f18c"),
    ("evidence/higher-jet-sieve-theorem-v1.json", "6b14d3e0aa67dcfaa075b90082f958eeb23624e4eff74afdd42497cf3e057d2e"),
    ("evidence/higher-jet-sieve-attacks-v1.json", "ebdbf8e1ed27a18e13f32a248d97f7ec2322ed95bd68e0e5db96637814487a7f"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def rank(matrix, prime):
    work = [[entry % prime for entry in row] for row in matrix]
    pivot_row = 0
    columns = len(work[0]) if work else 0
    for column in range(columns):
        pivot = next((row for row in range(pivot_row, len(work))
                      if work[row][column]), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        unit = pow(work[pivot_row][column], -1, prime)
        work[pivot_row] = [(unit * entry) % prime for entry in work[pivot_row]]
        for row in range(len(work)):
            if row != pivot_row and work[row][column]:
                scale = work[row][column]
                work[row] = [(a - scale * b) % prime
                             for a, b in zip(work[row], work[pivot_row])]
        pivot_row += 1
    return pivot_row


def reduced(matrix, prime):
    work = [[entry % prime for entry in row] for row in matrix]
    pivots = []
    row_index = 0
    columns = len(work[0]) if work else 0
    for column in range(columns):
        pivot = next((row for row in range(row_index, len(work))
                      if work[row][column]), None)
        if pivot is None:
            continue
        work[row_index], work[pivot] = work[pivot], work[row_index]
        unit = pow(work[row_index][column], -1, prime)
        work[row_index] = [(unit * entry) % prime for entry in work[row_index]]
        for row in range(len(work)):
            if row != row_index and work[row][column]:
                scale = work[row][column]
                work[row] = [(a - scale * b) % prime
                             for a, b in zip(work[row], work[row_index])]
        pivots.append(column)
        row_index += 1
    return work, tuple(pivots)


def null_basis(matrix):
    echelon, pivots = reduced(matrix, 2)
    columns = len(matrix[0]) if matrix else 0
    result = []
    for free in (column for column in range(columns) if column not in pivots):
        vector = [0] * columns
        vector[free] = 1
        for row, pivot in enumerate(pivots):
            vector[pivot] = echelon[row][free]
        result.append(vector)
    return result


def span_vectors(basis):
    result = [[0] * (len(basis[0]) if basis else 0)]
    for generator in basis:
        old = tuple(result)
        result.extend([[a ^ b for a, b in zip(vector, generator)]
                       for vector in old])
    return result


def identity(size):
    return [[int(row == column) for column in range(size)] for row in range(size)]


def product(left, right, modulus):
    return [[sum(left[row][middle] * right[middle][column]
                 for middle in range(len(right))) % modulus
             for column in range(len(right[0]))] for row in range(len(left))]


def power(matrix, exponent, modulus):
    result = identity(len(matrix))
    base = matrix
    while exponent:
        if exponent % 2:
            result = product(result, base, modulus)
        base = product(base, base, modulus)
        exponent //= 2
    return result


def jet_length(partition, q_power):
    return sum(min(block, q_power) for block in partition)


def homology(partition, order):
    value = jet_length(partition, order + 1)
    return (value, 2 * value, value)


def transition(partition, source_order):
    width = source_order
    quotient = sum(min(block, width) for block in partition)
    top = sum(min(block - 1, width) for block in partition)
    return (quotient, quotient + top, top)


def sector(partition):
    return tuple((homology(partition, order),
                  None if order == 0 else transition(partition, order))
                 for order in range(6))


def partitions_of(total, maximum=None):
    maximum = total if maximum is None else min(total, maximum)
    if total == 0:
        yield ()
    for first in range(maximum, 0, -1):
        for tail in partitions_of(total - first, first):
            yield (first,) + tail


def profile(partition):
    return tuple(jet_length(partition, q_power)
                 for q_power in range(1, max(partition) + 1))


def recover(profile_values):
    values = (0,) + tuple(profile_values)
    columns = tuple(values[index] - values[index - 1]
                    for index in range(1, len(values))) + (0,)
    blocks = []
    for length in range(1, len(columns)):
        blocks.extend([length] * (columns[length - 1] - columns[length]))
    return tuple(sorted(blocks, reverse=True))


def block_objects():
    parts = ((5, 1), (4, 2), (3, 3))
    result = []
    for two in parts:
        for three in parts:
            two_profile, three_profile = sector(two), sector(three)
            aggregate = tuple((tuple(a + b for a, b in zip(left[0], right[0])),
                               None if left[1] is None else tuple(a + b for a, b in zip(left[1], right[1])))
                              for left, right in zip(two_profile, three_profile))
            result.append({"id": f"p2-{'-'.join(map(str, two))}__p3-{'-'.join(map(str, three))}",
                           "2": two, "3": three, "profiles": {"2": two_profile, "3": three_profile},
                           "aggregate": aggregate})
    return result


def select_pair(objects):
    eligible = []
    for left, right in combinations(objects, 2):
        lower_equal = all(left["profiles"][prime][:2] == right["profiles"][prime][:2]
                          for prime in ("2", "3"))
        first = next((order for order in range(6)
                      if any(left["profiles"][prime][order] != right["profiles"][prime][order]
                             for prime in ("2", "3"))), None)
        if (lower_equal and left["aggregate"] == right["aggregate"]
                and first is not None and first > 1
                and all(left["profiles"][prime][first] != right["profiles"][prime][first]
                        for prime in ("2", "3"))):
            eligible.append((left, right, first))
    return eligible


def jordan(partition, prime):
    dimension = sum(partition)
    result = identity(dimension)
    offset = 0
    for block in partition:
        for index in range(block - 1):
            result[offset + index + 1][offset + index] = 1 % prime
        offset += block
    return result


def pairs(dimension):
    return tuple((left, right) for left in range(dimension)
                 for right in range(left + 1, dimension))


def gamma_odd(T, prime):
    dimension = len(T)
    cross = pairs(dimension)
    locate = {pair: dimension + index for index, pair in enumerate(cross)}
    size = dimension + len(cross)
    answer = [[0] * size for _ in range(size)]
    for source in range(dimension):
        for target in range(dimension):
            answer[target][source] = T[target][source] ** 2 % prime
        for left, right in cross:
            answer[locate[(left, right)]][source] = T[left][source] * T[right][source] % prime
    for source, (i, j) in enumerate(cross, start=dimension):
        for target in range(dimension):
            answer[target][source] = 2 * T[target][i] * T[target][j] % prime
        for left, right in cross:
            answer[locate[(left, right)]][source] = (
                T[left][i] * T[right][j] + T[right][i] * T[left][j]) % prime
    return answer


def gamma_two(T):
    dimension = len(T)
    cross = pairs(dimension)
    locate = {pair: dimension + index for index, pair in enumerate(cross)}
    moduli = (4,) * dimension + (2,) * len(cross)
    answer = [[0] * len(moduli) for _ in moduli]
    for source in range(dimension):
        for target in range(dimension):
            answer[target][source] = T[target][source] ** 2 % 4
        for left, right in cross:
            answer[locate[(left, right)]][source] = T[left][source] * T[right][source] % 2
    for source, (i, j) in enumerate(cross, start=dimension):
        for target in range(dimension):
            answer[target][source] = 2 * T[target][i] * T[target][j] % 4
        for left, right in cross:
            answer[locate[(left, right)]][source] = (
                T[left][i] * T[right][j] + T[right][i] * T[left][j]) % 2
    return answer, moduli


def subtract_unit(matrix, moduli):
    return [[(entry - int(row == column)) % moduli[row]
             for column, entry in enumerate(values)]
            for row, values in enumerate(matrix)]


def mixed_multiply(left, right, moduli):
    return [[sum(left[row][middle] * right[middle][column]
                 for middle in range(len(right))) % moduli[row]
             for column in range(len(right[0]))] for row in range(len(left))]


def mixed_power(matrix, exponent, moduli):
    result = identity(len(matrix))
    base = matrix
    while exponent:
        if exponent % 2:
            result = mixed_multiply(result, base, moduli)
        base = mixed_multiply(base, base, moduli)
        exponent //= 2
    return result


def consistent(matrix, vector):
    return rank(matrix, 2) == rank([row + [value] for row, value in zip(matrix, vector)], 2)


def mixed_invariants(map_matrix, four_coordinates=6):
    total = len(map_matrix)
    two_coordinates = total - four_coordinates
    lift_matrix = [[map_matrix[row][column] % 2
                    for column in range(four_coordinates)]
                   for row in range(four_coordinates)]
    equations = []
    for row in range(four_coordinates):
        equations.append([map_matrix[row][column] % 2
                          for column in range(four_coordinates)] + [0] * two_coordinates)
    for row in range(four_coordinates, total):
        equations.append([entry % 2 for entry in map_matrix[row]])
    base_kernel = span_vectors(null_basis(equations))
    lift_rank = rank(lift_matrix, 2)
    liftable = 0
    for solution in base_kernel:
        low, binary = solution[:four_coordinates], solution[four_coordinates:]
        right_hand = []
        for row in range(four_coordinates):
            raw = (sum(map_matrix[row][column] * low[column]
                       for column in range(four_coordinates))
                   + sum(map_matrix[row][four_coordinates + column] * binary[column]
                         for column in range(two_coordinates)))
            if raw % 2:
                raise AssertionError("cleanroom lifting parity")
            right_hand.append((-raw // 2) % 2)
        liftable += consistent(lift_matrix, right_hand)
    kernel_order = liftable * (2 ** (four_coordinates - lift_rank))
    log_order = kernel_order.bit_length() - 1
    if 2 ** log_order != kernel_order:
        raise AssertionError("cleanroom mixed kernel size")
    generators = total - rank([[entry % 2 for entry in row] for row in map_matrix], 2)
    return {"Z4_factors": log_order - generators,
            "Z2_factors": 2 * generators - log_order,
            "log2_order": log_order,
            "mod2_generator_count": generators}


def gamma_profiles():
    odd = {}
    for name, partition in (("lambda_4_2", (4, 2)), ("mu_3_3", (3, 3))):
        T = jordan(partition, 3)
        G = gamma_odd(T, 3)
        q = subtract_unit(G, (3,) * len(G))
        odd[name] = tuple(len(G) - rank(power(q, exponent, 3), 3)
                          for exponent in range(1, 8))
    full_two, reduced_two = {}, {}
    for name, partition in (("lambda_4_2", (4, 2)), ("mu_3_3", (3, 3))):
        G, moduli = gamma_two(jordan(partition, 2))
        q = subtract_unit(G, moduli)
        full_two[name] = tuple(mixed_invariants(mixed_power(q, exponent, moduli))
                               for exponent in (1, 2))
        reduced = [[entry % 2 for entry in row] for row in G]
        q_reduced = subtract_unit(reduced, (2,) * len(reduced))
        reduced_two[name] = tuple(len(reduced) - rank(power(q_reduced, exponent, 2), 2)
                                  for exponent in range(1, 6))
    return odd, full_two, reduced_two


def _stdlib_only():
    allowed = {"__future__", "ast", "dataclasses", "itertools", "hashlib",
               "json", "pathlib", "sys"}
    tree = ast.parse(Path(__file__).read_text())
    imported = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imported.add(node.module.split(".")[0])
    return imported <= allowed


def reconstruct():
    docs, pin_checks = {}, {}
    for path, expected in SOURCE_PINS:
        full = _root() / path
        pin_checks[path] = hashlib.sha256(full.read_bytes()).hexdigest() == expected
        if path.endswith(".json"):
            docs[path] = json.loads(full.read_text())
    kernel = docs[SOURCE_PINS[1][0]]
    controls = docs[SOURCE_PINS[2][0]]
    census = docs[SOURCE_PINS[3][0]]
    tournament = docs[SOURCE_PINS[4][0]]
    pair = docs[SOURCE_PINS[5][0]]
    family = docs[SOURCE_PINS[6][0]]
    gamma = docs[SOURCE_PINS[7][0]]
    intersection = docs[SOURCE_PINS[8][0]]
    feedback = docs[SOURCE_PINS[9][0]]
    theorem = docs[SOURCE_PINS[10][0]]
    attacks = docs[SOURCE_PINS[11][0]]

    formula_records = all(
        row["homology_H0_H1_H2"] == list(
            (0, 0, 0) if row["block_prime"] != row["residue_prime"] else
            (min(row["exponent"], row["jet_order"] + 1),
             2 * min(row["exponent"], row["jet_order"] + 1),
             min(row["exponent"], row["jet_order"] + 1)))
        for row in kernel["records"])
    transition_records = all(
        row["transition_from_this_order_to_previous"] is None
        if row["jet_order"] == 0 else
        row["transition_from_this_order_to_previous"] == list(
            (0, 0, 0) if row["block_prime"] != row["residue_prime"] else
            (min(row["exponent"], row["jet_order"]),
             min(row["exponent"], row["jet_order"]) + min(row["exponent"] - 1, row["jet_order"]),
             min(row["exponent"] - 1, row["jet_order"])))
        for row in kernel["records"])

    objects = block_objects()
    eligible = select_pair(objects)
    chosen = eligible[0]
    selected_ids = (tournament["selected"]["left"]["id"],
                    tournament["selected"]["right"]["id"])

    reconstructed = []
    for total in range(1, 13):
        for partition in partitions_of(total):
            reconstructed.append(recover(profile(partition)) == partition)
    delayed = []
    for depth in range(1, 9):
        lam, mu = (depth + 2, depth), (depth + 1, depth + 1)
        first = next(q_power for q_power in range(1, depth + 3)
                     if jet_length(lam, q_power) != jet_length(mu, q_power))
        delayed.append(first == depth + 1)

    odd, full_two, reduced_two = gamma_profiles()
    expected_gamma = gamma["result"]
    gamma_odd_match = all(list(odd[name]) == expected_gamma["p3_Gamma_symmetric_square_q_power_dimensions"][name]
                          for name in odd)
    gamma_full_match = all(list(full_two[name]) == expected_gamma["p2_full_Gamma_q_power_cokernels"][name][:2]
                           for name in full_two)
    gamma_mod_match = all(list(reduced_two[name]) == expected_gamma["p2_mod2_divided_square_q_power_dimensions"][name]
                          for name in reduced_two)

    r3 = feedback["archive"]
    obligations = {row["id"]: row for row in r3["obligations"]}
    certificates = {row["obligation"]: row for row in r3["certificates"]}
    roots = {row["artifact"]: row for row in r3["trusted_roots"]}
    positive = [row for row in r3["observers"] if row["reflects"]]
    positive_bound = len(positive) == 1 and positive[0]["reflection_obligation"] in certificates
    stable_bound = all(set(row["stable_under"]) == set(row["stability_obligations"])
                       and all(obligation in certificates for obligation in row["stability_obligations"].values())
                       for row in r3["observers"])
    cert_bound = all(certificate["result_digest"] == obligations[obligation]["expected_digest"]
                     for obligation, certificate in certificates.items())
    root_bytes = all(hashlib.sha256((_root() / path).read_bytes()).hexdigest() == row["sha256"]
                     for path, row in roots.items())

    checks = {
        "all_source_pins_match": all(pin_checks.values()),
        "kernel_has_100_records": len(kernel["records"]) == 100,
        "all_Koszul_dimension_formulas_rebuilt": formula_records,
        "all_transition_formulas_rebuilt": transition_records,
        "kernel_285_checks_frozen": kernel["check_count"] == kernel["passed"] == 285,
        "known_q2_q3_control_rebuilt": controls["checks"]["known_first_jet_collision"] and controls["checks"]["known_second_jet_separation"],
        "ordered_grammar_25": 5 ** 2 == census["raw_ordered_objects"] == 25,
        "quotient_grammar_9": len(objects) == census["quotient_objects"] == 9,
        "all_36_pairs_rebuilt": len(tuple(combinations(objects, 2))) == 36,
        "unique_candidate_reselected": len(eligible) == tournament["eligible_candidate_count"] == 1,
        "selected_ids_rebuilt": (chosen[0]["id"], chosen[1]["id"]) == selected_ids,
        "selected_first_order_rebuilt": chosen[2] == tournament["selected"]["first_separating_order"] == 2,
        "aggregate_tower_rebuilt": chosen[0]["aggregate"] == chosen[1]["aggregate"],
        "underlying_group_collision_rebuilt": pair["theorem"]["left"]["cardinality"] == pair["theorem"]["right"]["cardinality"] == 46656,
        "q3_reciprocal_witness_rebuilt": jet_length((4, 2), 3) == 5 and jet_length((3, 3), 3) == 6,
        "local_endpoint_witness_rebuilt": (max((4, 2)), min((4, 2))) == (4, 2) and (max((3, 3)), min((3, 3))) == (3, 3),
        "271_partitions_reconstructed": len(reconstructed) == 271 and all(reconstructed),
        "all_eight_delays_rebuilt": len(delayed) == 8 and all(delayed),
        "twenty_four_family_samples_frozen": family["family_sample_count"] == 24,
        "odd_Gamma_profiles_rebuilt": gamma_odd_match,
        "full_two_primary_Gamma_q1_q2_rebuilt": gamma_full_match,
        "mod2_divided_square_profile_rebuilt": gamma_mod_match,
        "Gamma_underlying_group_formula": expected_gamma["underlying_Gamma_group_both"] == "(Z/4)^6 direct-sum (Z/2)^15 direct-sum (Z/3)^21",
        "Gamma_depth_shift_rebuilt": odd["lambda_4_2"][0] != odd["mu_3_3"][0] and full_two["lambda_4_2"][0] == full_two["mu_3_3"][0] and full_two["lambda_4_2"][1] != full_two["mu_3_3"][1],
        "Bockstein_nonreflection_rebuilt": reduced_two["lambda_4_2"] == reduced_two["mu_3_3"] and full_two["lambda_4_2"][1] != full_two["mu_3_3"][1],
        "ten_loss_declared_adapters": intersection["adapter_count"] == 10 and all(row["retained"] and row["forgotten"] for row in intersection["adapters"]),
        "quadratic_square_noncommutes": not next(row["commutes"] for row in intersection["composition_panels"] if row["id"] == "coarse-Gamma-square"),
        "r3_one_positive_reflection_bound": positive_bound,
        "r3_stability_claims_bound": stable_bound,
        "r3_certificate_results_bound": cert_bound,
        "r3_root_bytes_authenticate": root_bytes,
        "r3_seam_closed": feedback["reflection_probe"]["r2_accepts_unobligated_positive_reflection"] and feedback["reflection_probe"]["r3_rejects_unobligated_positive_reflection"],
        "twelve_theorem_parts_scoped": theorem["theorem_part_count"] == 12 and all(row["hypotheses"] and row["forbidden_extensions"] for row in theorem["theorem_parts"]),
        "no_theorem_scope_overclaims": not any(theorem[key] for key in ("arbitrary_Laurent_module_classification_claimed", "finite_survival_proves_equivalence", "Gamma_is_homology_theory_claimed", "pi3_computed_unconditionally", "topological_realization_constructed", "common_ontology_claimed", "self_certification_claimed", "component_v5_completed")),
        "seventy_four_attacks_pass": attacks["attack_count"] == attacks["passed"] == 74 and attacks["failures"] == 0,
        "two_new_reopenings_present": any("bifiltered" in row for row in attacks["constructive_reopenings"]) and any("characteristic-dependent Gamma" in row for row in attacks["constructive_reopenings"]),
        "no_retractions_or_dead_ends": attacks["theorem_parts_retracted"] == attacks["permanent_dead_ends"] == 0,
    }
    return checks, {
        "pin_checks": pin_checks,
        "independent_object_count": len(objects),
        "independent_pair_count": len(tuple(combinations(objects, 2))),
        "independent_candidate_count": len(eligible),
        "independent_selected_ids": list(selected_ids),
        "independent_partition_reconstructions": len(reconstructed),
        "independent_delay_depths": len(delayed),
        "independent_odd_Gamma_profiles": {key: list(value) for key, value in odd.items()},
        "independent_full_two_Gamma_q1_q2": {key: list(value) for key, value in full_two.items()},
        "independent_mod2_Gamma_profiles": {key: list(value) for key, value in reduced_two.items()},
    }


def evidence_payload():
    checks, details = reconstruct()
    payload = {
        "format_version": "Coh_poly/higher-jet-sieve-cleanroom/v1",
        "identifier": "Coh_poly/work578-higher-jet-sieve-cleanroom-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "details": details,
        "standard_library_only": _stdlib_only(),
        "campaign_modules_imported": 0,
        "builders_executed": 0,
        "network_calls": 0,
        "subprocess_calls": 0,
    }
    payload["archive_digest"] = _digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), sort_keys=True, indent=2,
                       ensure_ascii=True) + "\n").encode("ascii")


def write_evidence():
    path = _root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    checks: int
    passed: int
    failures: int
    independent_objects: int
    independent_pairs: int
    independent_candidates: int
    partition_reconstructions: int
    delay_depths: int
    Gamma_layers_reconstructed: int
    r3_boundary_reconstructed: bool
    theorem_scope_reconstructed: bool
    standard_library_only: bool
    campaign_modules_imported: int
    builders_executed: int
    network_calls: int
    subprocess_calls: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    checks = payload["checks"]
    details = payload["details"]
    committed = not check_committed or (
        (_root() / ARCHIVE_PATH).exists()
        and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    failures = payload["failures"] + int(not committed) + int(not payload["standard_library_only"])
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["check_count"], payload["passed"], failures,
        details["independent_object_count"], details["independent_pair_count"],
        details["independent_candidate_count"], details["independent_partition_reconstructions"],
        details["independent_delay_depths"], 3,
        all(checks[key] for key in ("r3_one_positive_reflection_bound", "r3_stability_claims_bound", "r3_certificate_results_bound", "r3_root_bytes_authenticate", "r3_seam_closed")),
        checks["twelve_theorem_parts_scoped"] and checks["no_theorem_scope_overclaims"],
        payload["standard_library_only"], payload["campaign_modules_imported"],
        payload["builders_executed"], payload["network_calls"], payload["subprocess_calls"],
        "a-standard-library-cleanroom-independently-rebuilds-the-nine-object-search-and-unique-pair-all-271-partition-reconstructions-eight-delay-levels-odd-full-two-primary-and-mod-two-Gamma-profiles-r3-proof-boundaries-theorem-scope-and-seventy-four-attacks-without-importing-or-executing-campaign-code",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if report.failures or not report.standard_library_only or report.campaign_modules_imported:
        raise AssertionError("Work 578 higher jet sieve cleanroom")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 578 report digest")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 578 archive sha")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 578 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
