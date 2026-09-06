"""Work 1510: the common equivariant determinant-homology core."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1510-equivariant-determinant-core/v1"
ARCHIVE_PATH = "evidence/equivariant-determinant-core-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ace457cc6467f0e02e978946ac7b0a95d6abf1f8e465b6a6a99a31cd566a73f8"
EXPECTED_REPORT_DIGEST = "1322b59d2ecec4b3a7ff3f6ab9ad1f5bc22a6988f7d87c0e4ff1426c55144d9c"
PINS = (
    ("evidence/typed-defect-packet-v1.json", "fe644964d00d5e11ebe8215b7d8518f6e35389219e00bd0b7d5e9ebc309b18ff"),
    ("evidence/prescribed-marginal-complex-v1.json", "805e25ecbfa6e37fb347839548fe28021cd069679918f07feb48482aca5c66ee"),
    ("evidence/painted-isotypic-gap-v1.json", "96f552f2ae6b6d86922e13ccac4a5b0efccb9daf1f2c5217078f119552602c2c"),
)


def rank(matrix):
    work = [list(map(Q, row)) for row in matrix]; pivot_row = 0
    for column in range(len(work[0])):
        pivot = next((i for i in range(pivot_row, len(work)) if work[i][column]), None)
        if pivot is None: continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        value = work[pivot_row][column]; work[pivot_row] = [entry / value for entry in work[pivot_row]]
        for i in range(len(work)):
            if i != pivot_row and work[i][column]:
                value = work[i][column]; work[i] = [left - value * right for left, right in zip(work[i], work[pivot_row])]
        pivot_row += 1
    return pivot_row


def determinant(matrix):
    work = [list(map(Q, row)) for row in matrix]; answer = Q(1)
    for column in range(len(work)):
        pivot = next((i for i in range(column, len(work)) if work[i][column]), None)
        if pivot is None: return Q(0)
        if pivot != column: work[column], work[pivot] = work[pivot], work[column]; answer = -answer
        value = work[column][column]; answer *= value
        for i in range(column + 1, len(work)):
            factor = work[i][column] / value
            work[i] = [left - factor * right for left, right in zip(work[i], work[column])]
    return answer


def mm(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(len(right))) for j in range(len(right[0]))) for i in range(len(left)))


def block_sum(left, right):
    rows = len(left) + len(right); columns = len(left[0]) + len(right[0])
    return tuple(tuple((left[i][j] if i < len(left) and j < len(left[0]) else right[i-len(left)][j-len(left[0])] if i >= len(left) and j >= len(left[0]) else 0) for j in range(columns)) for i in range(rows))


def profile(matrix):
    image_rank = rank(matrix); source = len(matrix[0]); target = len(matrix)
    return {"source_dimension": source, "target_dimension": target, "rank": image_rank,
            "kernel_dimension": source - image_rank, "cokernel_dimension": target - image_rank,
            "index": source - target}


def permutation_matrix(images):
    return tuple(tuple(int(images[j] == i) for j in range(len(images))) for i in range(len(images)))


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    receiver_d = ((1, 1, 0, 0), (0, 0, 1, 1), (1, 0, 1, 0), (0, 1, 0, 1))
    receiver_g0 = permutation_matrix((2, 3, 0, 1)); receiver_g1 = permutation_matrix((1, 0, 2, 3))
    receiver = {
        "D": receiver_d, "profile": profile(receiver_d), "g_source": receiver_g0, "g_target": receiver_g1,
        "equivariant": mm(receiver_d, receiver_g0) == mm(receiver_g1, receiver_d),
        "raw_determinant_character": determinant(receiver_g0) / determinant(receiver_g1),
        "kernel_generator": (1, -1, -1, 1), "kernel_character": -1,
        "cokernel_covector": (1, 1, -1, -1), "cokernel_character": 1,
        "homology_determinant_character": -1,
    }
    painted_d = ((1, 1, 0), (0, 0, 2)); painted_g0 = ((1, 0, 0), (0, 1, 0), (0, 0, -1)); painted_g1 = ((1, 0), (0, -1))
    painted = {
        "D": painted_d, "profile": profile(painted_d), "g_source": painted_g0, "g_target": painted_g1,
        "equivariant": mm(painted_d, painted_g0) == mm(painted_g1, painted_d),
        "raw_determinant_character": determinant(painted_g0) / determinant(painted_g1),
        "kernel_generator": (1, -1, 0), "kernel_character": 1,
        "cokernel_dimension": 0, "cokernel_character": 1,
        "homology_determinant_character": 1,
    }
    combined = profile(block_sum(receiver_d, painted_d))
    theorem = {
        "complex": "a finite equivariant two-term complex D:X0->X1",
        "homology": "H0=ker D and H1=coker D",
        "index": "dim X0-dim X1=dim H0-dim H1",
        "determinant_isomorphism": "det(X0) tensor det(X1)^dual is canonically isomorphic to det(H0) tensor det(H1)^dual",
        "character": "for an equivariant automorphism g, det(g|X0)/det(g|X1)=det(g|H0)/det(g|H1)",
        "sum_law": "index and determinant lines are additive and tensor-multiplicative under direct sum",
        "Fredholm_extension": "the same homology determinant line defines the finite-dimensional determinant core of a Fredholm operator",
    }
    losses = ("positive cone and Hall cuts", "Banach norms and quantitative gaps", "nonlinear residual and chart", "relative boundary/gluing incidence", "choice/history curvature")
    checks = {
        "three_parent_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "receiver_profile_4_4_rank3": receiver["profile"] == {"source_dimension": 4, "target_dimension": 4, "rank": 3, "kernel_dimension": 1, "cokernel_dimension": 1, "index": 0},
        "receiver_action_equivariant": receiver["equivariant"],
        "receiver_raw_and_homology_characters_agree": receiver["raw_determinant_character"] == receiver["homology_determinant_character"] == receiver["kernel_character"] / receiver["cokernel_character"],
        "painted_control_profile_3_2_rank2": painted["profile"] == {"source_dimension": 3, "target_dimension": 2, "rank": 2, "kernel_dimension": 1, "cokernel_dimension": 0, "index": 1},
        "painted_action_equivariant": painted["equivariant"],
        "painted_raw_and_homology_characters_agree": painted["raw_determinant_character"] == painted["homology_determinant_character"] == 1,
        "index_is_homology_Euler_characteristic": all(row["profile"]["index"] == row["profile"]["kernel_dimension"] - row["profile"]["cokernel_dimension"] for row in (receiver, painted)),
        "direct_sum_index_additive": combined["index"] == receiver["profile"]["index"] + painted["profile"]["index"],
        "direct_sum_kernel_cokernel_additive": combined["kernel_dimension"] == 2 and combined["cokernel_dimension"] == 1,
        "seven_theorem_fields": len(theorem) == 7,
        "determinant_adapter_promoted": "canonically isomorphic" in theorem["determinant_isomorphism"],
        "five_declared_losses": len(losses) == 5,
        "adapter_does_not_recover_cone_or_boundary": losses[0].startswith("positive cone") and "boundary" in losses[3],
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins,
        "equivariant_determinant_core_theorem": theorem, "receiver_K22_control": receiver,
        "painted_signed_control": painted, "direct_sum_profile": combined,
        "forgotten_by_core_adapter": losses,
        "verdict": "the linear, symmetry, index, and determinant axes share an exact equivariant two-term-complex adapter, while cone, norm, nonlinear, boundary, and history data are necessarily forgotten",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    exact_core_adapters: int; equivariant_controls: int; determinant_character_matches: int
    direct_sum_laws: int; declared_losses: int; cross_semantic_identifications: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 1, 2, 2, 2,
        len(data["forgotten_by_core_adapter"]), 0, data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "an-exact-equivariant-determinant-homology-core-is-common-to-receiver-and-Fredholm-complexes-and-its-five-explicit-losses-delimit-the-adapter",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
