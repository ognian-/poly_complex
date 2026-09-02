"""Work 858: finite Lozenge curvature-object adapter for Theory 56."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import argparse
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work858-lozenge-curvature-adapter/v1"
ARCHIVE_PATH = "evidence/lozenge-curvature-adapter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "1f6ed4709962d54b285ff75483b9e723208d10fe6bdb052a641139fc55143c2e"
EXPECTED_REPORT_DIGEST = "13793364c3f345a4926e5b3b27328606e77f19348abcdcf83476804f9d70c0c3"


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def zero(n):
    return tuple(tuple(0 for _ in range(n)) for _ in range(n))


def eye(n, scale=1):
    return tuple(tuple(scale if i == j else 0 for j in range(n)) for i in range(n))


def basis(n, i, j, scale=1):
    return tuple(tuple(scale if (r, c) == (i, j) else 0
                       for c in range(n)) for r in range(n))


def add(a, b):
    return tuple(tuple(x + y for x, y in zip(ar, br))
                 for ar, br in zip(a, b))


def sub(a, b):
    return tuple(tuple(x - y for x, y in zip(ar, br))
                 for ar, br in zip(a, b))


def neg(a):
    return tuple(tuple(-x for x in row) for row in a)


def mul(a, b):
    n = len(a)
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(n))
                       for j in range(n)) for i in range(n))


def nonzero(a):
    return any(value != 0 for row in a for value in row)


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def frobenius_sq(a):
    return sum(value * value for row in a for value in row)


def parity(i, split):
    return 0 if i < split else 1


def homogeneous_basis(n=4, split=2):
    rows = []
    for i in range(n):
        for j in range(n):
            degree = (parity(i, split) - parity(j, split)) % 2
            rows.append((degree, basis(n, i, j)))
    return tuple(rows)


def odd_inner_d(A, degree, value):
    """Supercommutator [A,value]_s for odd A and homogeneous value."""
    right = mul(value, A)
    return sub(mul(A, value), right if degree == 0 else neg(right))


def even_ad(F, value):
    return sub(mul(F, value), mul(value, F))


def block_odd(x, y):
    n = len(x)
    z = zero(n)
    return tuple(
        tuple((z if bi == bj else (x if (bi, bj) == (0, 1) else y))[i][j]
              for bj in range(2) for j in range(n))
        for bi in range(2) for i in range(n)
    )


def fixture(A, split):
    F = mul(A, A)
    basis_rows = homogeneous_basis(len(A), split)
    identities = []
    residual_nonzero = 0
    d_nonzero = 0
    for degree, value in basis_rows:
        first = odd_inner_d(A, degree, value)
        second = odd_inner_d(A, 1 - degree, first)
        target = even_ad(F, value)
        identities.append(second == target)
        residual_nonzero += int(nonzero(target))
        d_nonzero += int(nonzero(first))
    bianchi = odd_inner_d(A, 0, F)
    return {
        "dimension": len(A),
        "split": split,
        "A": A,
        "F": F,
        "F_nonzero": nonzero(F),
        "F_trace": trace(F),
        "F_frobenius_sq": frobenius_sq(F),
        "basis_elements": len(basis_rows),
        "d_nonzero_basis": d_nonzero,
        "adF_nonzero_basis": residual_nonzero,
        "d2_equals_adF": all(identities),
        "bianchi_dF_zero": not nonzero(bianchi),
    }


def evidence_payload():
    # Noncentral curvature in M_{2|2}(Z).
    x = ((1, 1), (0, 1))
    y = ((1, 0), (1, 2))
    noncentral = fixture(block_odd(x, y), 2)

    # A=[[0,1],[2,0]] gives F=2I.  Its curvature is nonzero while ad_F=0.
    central = fixture(((0, 1), (2, 0)), 1)
    flat = fixture(((0, 0), (0, 0)), 1)

    central_collision = {
        "left_curvature": central["F"],
        "right_curvature": flat["F"],
        "curvatures_distinct": central["F"] != flat["F"],
        "left_residual_nonzero_basis": central["adF_nonzero_basis"],
        "right_residual_nonzero_basis": flat["adF_nonzero_basis"],
        "same_zero_residual_operator": (
            central["adF_nonzero_basis"] == flat["adF_nonzero_basis"] == 0
        ),
        "harmonic_states_distinct": central["F_nonzero"] and not flat["F_nonzero"],
    }
    checks = {
        "noncentral_curvature_nonzero": noncentral["F_nonzero"],
        "noncentral_residual_detected": noncentral["adF_nonzero_basis"] > 0,
        "noncentral_d2_is_adF": noncentral["d2_equals_adF"],
        "noncentral_bianchi": noncentral["bianchi_dF_zero"],
        "central_curvature_nonzero": central["F_nonzero"],
        "central_derivation_nontrivial": central["d_nonzero_basis"] > 0,
        "central_residual_operator_zero": central["adF_nonzero_basis"] == 0,
        "central_d2_is_adF": central["d2_equals_adF"],
        "central_bianchi": central["bianchi_dF_zero"],
        "flat_fixture_zero": not flat["F_nonzero"],
        "central_kernel_collision": central_collision["same_zero_residual_operator"],
        "collision_retains_harmonic_difference": central_collision["harmonic_states_distinct"],
        "all_basis_panels_covered": (
            noncentral["basis_elements"], central["basis_elements"], flat["basis_elements"]
        ) == (16, 4, 4),
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_status": "derived exact matrix realization of the paper's Lozenge curvature law",
        "typed_adapter": {
            "curvature_object": "F=A^2 in the even part of a Z/2-graded matrix algebra",
            "residual_operator": "ad_F=d^2 on homogeneous elements",
            "Bianchi": "dF=[A,A^2]=0",
            "harmonicity": "F=0",
            "flat_residual": "ad_F=0",
            "forgotten_fibre": "central curvature objects",
        },
        "noncentral_fixture": noncentral,
        "central_fixture": central,
        "zero_fixture": flat,
        "central_kernel_collision": central_collision,
        "scope_warning": "the fixture proves a strict observer loss and exact inner-superderivation laws; it does not axiomatize all Lozenge algebras or categorical Kahler metrics",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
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
    noncentral_basis_panels: int
    central_basis_panels: int
    detected_noncentral_residuals: int
    central_false_zero: bool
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
        payload["noncentral_fixture"]["basis_elements"],
        payload["central_fixture"]["basis_elements"],
        payload["noncentral_fixture"]["adF_nonzero_basis"],
        payload["central_kernel_collision"]["same_zero_residual_operator"],
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "theory56-residual-curvature-is-the-adjoint-shadow-of-a-strictly-richer-curvature-object",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.noncentral_basis_panels, report.central_basis_panels) == (16, 4),
        report.detected_noncentral_residuals > 0,
        report.central_false_zero,
        report.checks == report.passed == 13,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 858 Lozenge curvature adapter", checks, report))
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
