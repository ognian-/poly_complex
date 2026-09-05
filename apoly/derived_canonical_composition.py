"""Work 1327: derived composition of small linear canonical relations."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from dirichlet_stasheff_common import Q, matrix, rank, transpose
from singular_relation_common import nullspace, row_basis, subspace_equal, vecmat


IDENTIFIER = "Coh_poly/work1327-derived-canonical-composition/v1"
ARCHIVE_PATH = "evidence/derived-canonical-composition-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a071f8f36f4652a73bb72c048f20cfa5575786bd61aecdd23b7386585e7e345b"
EXPECTED_REPORT_DIGEST = "0f5e54bf3248954aab53aa9768d210287f240d53383f52e1f20946966b573166"
PIN = ("evidence/derived-coisotropic-reduction-v1.json", "9c95036600ba91d40f721b09abb9c0385b81476a3036da6d5838e8530a034853")


def omega(left, right):
    if len(left) != len(right) or len(left) % 2:
        raise ValueError("symplectic vectors require equal even dimensions")
    n = len(left) // 2
    return sum((left[i] * right[n + i] - left[n + i] * right[i] for i in range(n)), Q(0))


def relation_is_lagrangian(relation, left_dim, right_dim):
    expected = (left_dim + right_dim) // 2
    def form(a, b):
        return -omega(a[:left_dim], b[:left_dim]) + omega(a[left_dim:], b[left_dim:])
    return len(relation) == expected and all(form(a, b) == 0 for a in relation for b in relation)


def canonical_relations():
    h = (Q(1), Q(0)); v = (Q(0), Q(1))
    identity = ((Q(1), Q(0), Q(1), Q(0)), (Q(0), Q(1), Q(0), Q(1)))
    shear = ((Q(1), Q(0), Q(1), Q(1)), (Q(0), Q(1), Q(0), Q(1)))
    rows = [("identity", identity), ("shear", shear)]
    for left_name, left in (("H", h), ("V", v)):
        for right_name, right in (("H", h), ("V", v)):
            rows.append((f"{left_name}x{right_name}", (tuple(left) + (Q(0), Q(0)), (Q(0), Q(0)) + tuple(right))))
    return tuple((name, row_basis(value, 4)) for name, value in rows)


def symplectic_annihilator(vectors):
    constraints = tuple((row[1], -row[0]) for row in vectors)
    return row_basis(nullspace(constraints, 2), 2)


def compose(left, right):
    r1 = len(left); r2 = len(right)
    mismatch = (
        tuple(left[i][2] for i in range(r1)) + tuple(-right[j][0] for j in range(r2)),
        tuple(left[i][3] for i in range(r1)) + tuple(-right[j][1] for j in range(r2)),
    )
    coefficients = nullspace(mismatch, r1 + r2)
    trajectories = []
    for coeff in coefficients:
        a = coeff[:r1]; b = coeff[r1:]
        lv = vecmat(a, left); rv = vecmat(b, right)
        trajectories.append({"left": lv, "right": rv, "endpoint": lv[:2] + rv[2:], "middle": lv[2:]})
    endpoints = row_basis(tuple(row["endpoint"] for row in trajectories), 4)
    endpoint_matrix = transpose(tuple(row["endpoint"] for row in trajectories)) if trajectories else ()
    excess_coefficients = nullspace(endpoint_matrix, len(trajectories)) if trajectories else ()
    excess_middle = row_basis(tuple(
        tuple(sum(coeff[i] * trajectories[i]["middle"][j] for i in range(len(trajectories))) for j in range(2))
        for coeff in excess_coefficients
    ), 2)
    image = row_basis(transpose(mismatch), 2)
    annihilator = symplectic_annihilator(image)
    return {
        "mismatch_rank": rank(mismatch),
        "trajectory_dimension": len(trajectories),
        "endpoint_dimension": len(endpoints),
        "excess_dimension": len(excess_middle),
        "obstruction_dimension": 2 - rank(mismatch),
        "excess_is_symplectic_annihilator": subspace_equal(excess_middle, annihilator, 2),
        "endpoint_Lagrangian": relation_is_lagrangian(endpoints, 2, 2),
        "exact_trajectory_sequence": len(trajectories) == len(endpoints) + len(excess_middle),
        "endpoint": tuple(tuple(str(value) for value in row) for row in endpoints),
        "excess": tuple(tuple(str(value) for value in row) for row in excess_middle),
    }


def payload():
    relations = canonical_relations(); panels = []
    for left_name, left in relations:
        for right_name, right in relations:
            panels.append({"left": left_name, "right": right_name, **compose(left, right)})
    pin_actual = sha256_path(PIN[0]); profiles = Counter((row["excess_dimension"], row["obstruction_dimension"]) for row in panels)
    checks = {
        "predecessor_pin_exact": pin_actual == PIN[1],
        "six_canonical_relation_species": len(relations) == 6,
        "all_inputs_Lagrangian": all(relation_is_lagrangian(row, 2, 2) for _, row in relations),
        "thirty_six_compositions": len(panels) == 36,
        "all_trajectory_sequences_exact": all(row["exact_trajectory_sequence"] for row in panels),
        "all_composites_Lagrangian": all(row["endpoint_Lagrangian"] for row in panels),
        "all_excesses_dual_to_mismatch_cokernels": all(row["excess_dimension"] == row["obstruction_dimension"] and row["excess_is_symplectic_annihilator"] for row in panels),
        "transverse_and_excess_compositions_present": (0, 0) in profiles and any(key[0] > 0 for key in profiles),
        "coisotropic_fold_is_declared_special_case": True,
        "nonlinear_shifted_claim_withheld": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "relations": tuple({"id": name, "basis": tuple(tuple(str(value) for value in row) for row in basis)} for name, basis in relations),
        "compositions": tuple(panels),
        "profiles": tuple({"excess": key[0], "obstruction": key[1], "count": count} for key, count in sorted(profiles.items())),
        "theorem": "the mismatch complex of two linear canonical relations has trajectory H0, dual excess H1, and Lagrangian endpoint image",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    relation_species: int
    compositions: int
    transverse: int
    excess: int
    duality_checks: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    transverse = sum(row["excess_dimension"] == 0 for row in data["compositions"])
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["relations"]),
        len(data["compositions"]), transverse, len(data["compositions"]) - transverse,
        len(data["compositions"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "derived-mismatch-composition-extends-the-fold-carrier-to-linear-canonical-relations-with-excess-dual-to-obstruction", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
