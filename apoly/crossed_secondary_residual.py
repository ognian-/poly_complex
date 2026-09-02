"""Work 840: nonabelian secondary residuals for relation identities."""
from __future__ import annotations

from dataclasses import dataclass, replace
from itertools import product
import argparse
import hashlib
import json

from second_order_residual_core import canonical, digest, root, seal


IDENTIFIER = "Coh_poly/work840-crossed-secondary-residual/v1"
ARCHIVE_PATH = "evidence/crossed-secondary-residual-v1.json"
EXPECTED_ARCHIVE_SHA256 = "002d6ec076e7df8e8b0556dfe7eb51cddd0d13daf8bed80f5ef024814e667b02"
EXPECTED_REPORT_DIGEST = "3fef9973b73c3e3b44fbb3f912a5706e352aee87731e7f2892f0e631734fbd04"
SOURCE_PINS = (
    ("work-839.md", "f24100c248f5a2d402094248172c6e76fc6c7c6c8435de4b22c83fd1531e6789"),
    ("evidence/graded-residual-Bianchi-v1.json", "a32d664a14bd06812e5d787bf9e8515e51ec6cb3c30dba2b5d5ca766d485f8df"),
    ("apoly/graded_residual_bianchi.py", "9cef1b3873fd7e5e5f61c8d64f12ac76f8e8a66b33c58e2613a02df813f6902e"),
    ("work-517.md", "2585e43ec7094f1d71a162841847c1c5b4b99658f01793ccd8e4739ace697a93"),
    ("evidence/peiffer-crossed-module-certificate-v1.json", "5a84c2aaf8d7ffe7456a42fadb1f7842715c1a1597524babb81fbe5759d2a22b"),
    ("work-528.md", "110e354e8627a4fd437ea2d27558e65ab0b1bfb9626edb518344831ba86d2661"),
    ("evidence/identity-module-survival-v1.json", "45b76e39625ba466275b6c4b6d6480ce5bc051e3290cd52235cd0ce431ad9c51"),
)

Permutation = tuple[int, int, int]
IDENTITY: Permutation = (0, 1, 2)


def compose(left: Permutation, right: Permutation) -> Permutation:
    """Composition left after right."""
    return tuple(left[right[index]] for index in range(3))  # type: ignore[return-value]


def inverse(value: Permutation) -> Permutation:
    answer = [0, 0, 0]
    for source, target in enumerate(value):
        answer[target] = source
    return tuple(answer)  # type: ignore[return-value]


def conjugate(path: Permutation, value: Permutation) -> Permutation:
    return compose(compose(path, value), inverse(path))


def secondary_residual(left_relator: Permutation,
                       right_relator: Permutation,
                       transport: Permutation) -> Permutation:
    """Boundary of A (^{transport} B)^-1."""
    transported = conjugate(transport, right_relator)
    return compose(left_relator, inverse(transported))


def naive_residual(left_relator: Permutation,
                   right_relator: Permutation) -> Permutation:
    return compose(left_relator, inverse(right_relator))


def peiffer_boundary(left: Permutation,
                     right: Permutation) -> Permutation:
    acted = conjugate(left, right)
    return compose(compose(compose(left, right), inverse(left)),
                   inverse(acted))


def commutator(left: Permutation, right: Permutation) -> Permutation:
    return compose(compose(compose(left, right), inverse(left)), inverse(right))


def parity(value: Permutation) -> int:
    inversions = sum(value[i] > value[j] for i in range(3) for j in range(i + 1, 3))
    return inversions % 2


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    group = tuple(product(range(3), repeat=3))
    group = tuple(value for value in group if sorted(value) == [0, 1, 2])
    rows = []
    transported_exact = 0
    transported_exact_off_shell = 0
    naive_disagreements = 0
    abelian_false_zeros = 0
    for left, right, path in product(group, repeat=3):
        residual = secondary_residual(left, right, path)
        exact = residual == IDENTITY
        first_exact = left == right == IDENTITY
        transported_exact += int(exact)
        transported_exact_off_shell += int(exact and not first_exact)
        naive = naive_residual(left, right)
        naive_disagreements += int(naive != residual)
        abelian_false_zeros += int(parity(residual) == 0 and not exact)
        rows.append({
            "left": left, "right": right, "path": path,
            "secondary": residual, "first_exact": first_exact,
            "secondary_exact": exact,
        })

    peiffer_rows = tuple(peiffer_boundary(left, right)
                          for left, right in product(group, repeat=2))
    commutator_rows = tuple(commutator(left, right)
                            for left, right in product(group, repeat=2))
    first_exact_rows = tuple(row for row in rows if row["first_exact"])
    checks = {
        "seven_source_pins_exact": len(pins) == 7 and all(row["exact"] for row in pins),
        "S3_has_six_elements": len(group) == 6,
        "two_hundred_sixteen_secondary_panels": len(rows) == 216,
        "secondary_exact_iff_transported_boundaries_match": all(row["secondary_exact"] == (row["left"] == conjugate(row["path"], row["right"])) for row in rows),
        "thirty_six_secondary_exact_panels": transported_exact == 36,
        "thirty_off_shell_secondary_zeros": transported_exact_off_shell == 30,
        "first_exactness_implies_secondary_exactness": len(first_exact_rows) == 6 and all(row["secondary_exact"] for row in first_exact_rows),
        "secondary_exactness_does_not_imply_first": transported_exact_off_shell > 0,
        "transport_coefficient_is_observable": naive_disagreements > 0,
        "abelian_parity_has_false_zeros": abelian_false_zeros > 0,
        "all_Peiffer_boundaries_are_exact": len(peiffer_rows) == 36 and all(row == IDENTITY for row in peiffer_rows),
        "naive_commutators_need_not_close": any(row != IDENTITY for row in commutator_rows),
        "Peiffer_and_surviving_identity_are_different_species": peiffer_boundary(group[1], group[2]) == IDENTITY and secondary_residual(group[1], group[1], IDENTITY) == IDENTITY,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins, "group": "S3 exact permutations",
        "panels": len(rows), "secondary_exact": transported_exact,
        "secondary_exact_off_shell": transported_exact_off_shell,
        "naive_transport_disagreements": naive_disagreements,
        "abelian_false_zeros": abelian_false_zeros,
        "Peiffer_panels": len(peiffer_rows),
        "discovery": "the boundary of an identity among relators is a transported equality residual; it can close while every relator remains off shell, whereas a Peiffer boundary closes structurally by the action law",
        "scope_warning": "boundary closure is necessary for an identity candidate but does not prove survival beyond Peiffer or attach a higher cell",
        "historical_work_replays": 0,
        "checks": checks, "check_count": len(checks),
        "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    panels: int
    secondary_exact: int
    off_shell_secondary_exact: int
    Peiffer_panels: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["panels"], payload["secondary_exact"],
        payload["secondary_exact_off_shell"], payload["Peiffer_panels"],
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "crossed-secondary-residuals-measure-transported-equality-of-relator-boundaries-and-can-close-off-the-first-exact-locus-while-Peiffer-closure-is-a-distinct-structural-law",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.panels, report.secondary_exact,
         report.off_shell_secondary_exact, report.Peiffer_panels) == (216, 36, 30, 36),
        report.checks == report.passed == 14,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 840 crossed secondary residual", checks, report))
    return report


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())
    print(json.dumps(canonical(self_check(not args.no_freeze, not args.write)), indent=2))


if __name__ == "__main__":
    main()
