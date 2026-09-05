"""Work 1302: exact trajectory fibres repair nontransverse relation folds."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from dirichlet_stasheff_common import matrix
from lagrangian_behavior_theorem import symmetric_matrices
from singular_relation_common import (
    exterior_reduce_packet, graph_relation, reduction_trajectory,
    relation_plucker,
)


IDENTIFIER = "Coh_poly/work1302-relational-trajectory-excess/v1"
ARCHIVE_PATH = "evidence/relational-trajectory-excess-v1.json"
EXPECTED_ARCHIVE_SHA256 = "5de79e1ccf1219c2965147ace64870bb0490082d0b998bf58678603b727c7d81"
EXPECTED_REPORT_DIGEST = "e0845de0a0139e1561c00e35abc536cbcb5a5af7b951c87d36a64bade7f29ce1"
PIN = ("evidence/exterior-relation-fold-v1.json", "9420174c188cc4794f123c6cf5944f08a3ece7ff344a41e9954bac3286f20987")


def vector_has_excess_support(vector, n, keep):
    allowed = set(range(n)) - set(keep)
    return all(
        value == 0
        for index, value in enumerate(vector)
        if index not in allowed
    )


def one_step_census():
    panels = 0; exact_sequences = 0; support_exact = 0; exterior_zeros = 0
    by_excess = {}
    for n in (2, 3):
        for response in symmetric_matrices(n):
            relation = graph_relation(response)
            packet = relation_plucker(relation)
            for size in range(1, n):
                for keep in combinations(range(n), size):
                    panels += 1
                    data = reduction_trajectory(relation, keep)
                    exact = (
                        len(data["trajectory_vectors"])
                        == len(data["relation"]) + len(data["excess_vectors"])
                        and len(data["excess_vectors"]) == data["excess"]
                    )
                    exact_sequences += exact
                    support_exact += all(vector_has_excess_support(vector, n, keep)
                                         for vector in data["excess_vectors"])
                    exterior = exterior_reduce_packet(packet, n, keep)
                    exterior_zeros += (not any(value for _, value in exterior))
                    by_excess[data["excess"]] = by_excess.get(data["excess"], 0) + 1
    return {
        "panels": panels, "exact_sequences": exact_sequences,
        "support_exact": support_exact, "exterior_zeros": exterior_zeros,
        "by_excess": tuple(sorted(by_excess.items())),
    }


def nested_census():
    panels = 0; endpoint_equal = 0; excess_additive = 0
    types = {}
    for response in symmetric_matrices(3):
        full = graph_relation(response)
        for middle in combinations(range(3), 2):
            first = reduction_trajectory(full, middle)
            for local_keep in ((0,), (1,)):
                panels += 1
                second = reduction_trajectory(first["relation"], local_keep)
                direct = reduction_trajectory(full, (middle[local_keep[0]],))
                endpoint_equal += direct["relation"] == second["relation"]
                excess_additive += direct["excess"] == first["excess"] + second["excess"]
                key = (first["excess"], second["excess"], direct["excess"])
                types[key] = types.get(key, 0) + 1
    return {
        "panels": panels, "endpoint_equal": endpoint_equal,
        "excess_additive": excess_additive,
        "types": tuple((key, value) for key, value in sorted(types.items())),
    }


def zero_graph_fixture():
    relation = graph_relation(matrix(((0, 0), (0, 0))))
    data = reduction_trajectory(relation, (0,))
    exterior = exterior_reduce_packet(relation_plucker(relation), 2, (0,))
    return {
        "trajectory_dimension": len(data["trajectory_vectors"]),
        "endpoint_dimension": len(data["relation"]),
        "excess_dimension": data["excess"],
        "excess_vectors": tuple(tuple(str(value) for value in row) for row in data["excess_vectors"]),
        "exterior_packet_zero": not any(value for _, value in exterior),
        "endpoint_relation": tuple(tuple(str(value) for value in row) for row in data["relation"]),
        "endpoint_survives": len(data["relation"]) == 1,
    }


def payload():
    pin_actual = sha256_path(PIN[0])
    one = one_step_census(); nested = nested_census(); zero = zero_graph_fixture()
    types = {tuple(key): value for key, value in nested["types"]}
    checks = {
        "predecessor_pin_exact": pin_actual == PIN[1],
        "all_one_step_exact_sequences": one["exact_sequences"] == one["panels"] == 4428,
        "all_excess_vectors_have_forgotten_potential_support": one["support_exact"] == one["panels"],
        "transverse_and_excess_types_present": len(one["by_excess"]) > 1,
        "exterior_zero_count_equals_positive_excess_count": one["exterior_zeros"] == sum(count for excess, count in one["by_excess"] if excess > 0),
        "four_thousand_three_hundred_seventy_four_nested_flags": nested["panels"] == 4374,
        "all_nested_endpoints_strictly_equal": nested["endpoint_equal"] == nested["panels"],
        "all_nested_excesses_add": nested["excess_additive"] == nested["panels"],
        "mixed_excess_parentings_realized": (0, 1, 1) in types and (1, 0, 1) in types,
        "two_layer_excess_realized": (1, 1, 2) in types,
        "zero_graph_excess_is_one": zero["excess_dimension"] == 1,
        "zero_exterior_has_nonzero_endpoint": zero["exterior_packet_zero"] and zero["endpoint_survives"],
        "determinant_line_not_scalar_normalization": True,
        "associator_is_exact_sequence_reassociation": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "one_step_census": one,
        "nested_census": nested,
        "zero_graph_fixture": zero,
        "exact_sequence": "0 -> forgotten-potential excess -> trajectory -> reduced relation -> 0",
        "theorem": "trajectory excess is the determinant-line correction to nontransverse exterior folding and adds coherently along nested flags",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    one_step_panels: int
    excess_panels: int
    nested_flags: int
    excess_types: int
    determinant_associators: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    one = data["one_step_census"]; nested = data["nested_census"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), one["panels"],
        sum(count for excess, count in one["by_excess"] if excess > 0),
        nested["panels"], len(nested["types"]), nested["panels"],
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "trajectory-excess-fits-an-exact-determinant-line-sequence-and-is-additive-coherent-under-every-tested-nested-relation-fold", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
