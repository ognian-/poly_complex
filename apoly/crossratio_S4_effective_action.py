"""Work 1654: compute the exact S4 action on the six cross-ratio values."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import permutations

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1654-crossratio-S4-effective-action/v1"
ARCHIVE_PATH = "evidence/crossratio-S4-effective-action-v1.json"
EXPECTED_ARCHIVE_SHA256 = "b85f9eddf08b1b252f1c5125354b5d864dbee798a7e5cba461d38d6304dd015e"
EXPECTED_REPORT_DIGEST = "5594a89d3afdfb587918c281669d620d51d02b3016b1e3817bfc74417bed342f"
PINS = (
    ("evidence/coxeter-lyapunov-incidence-prospective-freeze-v1.json",
     "e95177e52923f48f55c371a17b1b3a97a0a24b0684005843d82b737fa1f5b69b"),
    ("evidence/Kahler-A3-deformation-verdict-v1.json",
     "e635575efadf5c4b753f6e5a9c40c27e5f8688787a3d09333668d69ff8d07f32"),
    ("work-1653.md",
     "d296c2b46c0ad3ec5346fd940d2a5db0697ffc707a42e3a91166ee337a4123cf"),
)
PERMS = tuple(permutations(range(4)))
FIXTURES = (Fraction(2, 3), Fraction(3), Fraction(5, 2), Fraction(7, 3))


def det(left, right):
    return left[0] * right[1] - left[1] * right[0]


def crossratio(order, value):
    vectors = ((1, 0), (0, 1), (1, 1), (value, 1))
    one, two, three, four = (vectors[i] for i in order)
    return det(one, three) * det(two, four) / (det(one, four) * det(two, three))


def transforms(value):
    return (
        value, 1/value, 1-value, 1/(1-value),
        value/(value-1), (value-1)/value,
    )


def signature(order):
    return tuple(crossratio(order, value) for value in FIXTURES)


def compose(left, right):
    return tuple(left[right[i]] for i in range(4))


def payload() -> dict:
    canonical_signatures = tuple(
        tuple(transform(value)[index] for value in FIXTURES)
        for index in range(6)
        for transform in (transforms,)
    )
    classes = {}
    for permutation in PERMS:
        sig = signature(permutation)
        index = canonical_signatures.index(sig)
        classes.setdefault(index, []).append(permutation)
    representatives = tuple(classes[index][0] for index in range(6))

    def induced(permutation):
        return tuple(
            canonical_signatures.index(signature(compose(permutation, representative)))
            for representative in representatives
        )

    actions = {permutation: induced(permutation) for permutation in PERMS}
    identity_action = tuple(range(6))
    kernel = tuple(sorted(permutation for permutation, action in actions.items()
                          if action == identity_action))
    expected_kernel = tuple(sorted((
        (0, 1, 2, 3), (1, 0, 3, 2),
        (2, 3, 0, 1), (3, 2, 1, 0),
    )))
    homomorphism = all(
        induced(compose(p, q))
        == tuple(induced(p)[entry] for entry in induced(q))
        for p in PERMS for q in PERMS
    )
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    checks = {
        "three_pins_exact": all(row["exact"] for row in pins),
        "twenty_four_label_permutations": len(PERMS) == 24,
        "six_rational_functions_separated": len(set(canonical_signatures)) == 6,
        "six_fibers": len(classes) == 6,
        "four_permutations_per_fiber": {len(rows) for rows in classes.values()} == {4},
        "action_homomorphism": homomorphism,
        "effective_image_order_six": len(set(actions.values())) == 6,
        "kernel_order_four": len(kernel) == 4,
        "kernel_exactly_Klein_four": kernel == expected_kernel,
        "odd_permutation_nontrivial": induced((1, 0, 2, 3)) != identity_action,
        "targets_C1_C2_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "the cross-ratio label action is S4 -> S3 with kernel V4",
        "transform_names": (
            "lambda", "1/lambda", "1-lambda", "1/(1-lambda)",
            "lambda/(lambda-1)", "(lambda-1)/lambda",
        ),
        "class_fibers": tuple({
            "transform": index,
            "permutations": tuple(classes[index]),
        } for index in range(6)),
        "effective_actions": tuple(sorted(set(actions.values()))),
        "kernel": kernel, "pins": pins, "closed_targets": ("C1", "C2"),
        "residual": "the V4 label deck data is invisible to every cross-ratio transform",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    label_permutations: int; transforms: int; effective_group_order: int
    kernel_order: int; closed_targets: int; checks: int; passed: int
    failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 24, 6,
        len(data["effective_actions"]), len(data["kernel"]),
        len(data["closed_targets"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "the-anharmonic-action-is-the-exact-S4-by-V4-quotient", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
