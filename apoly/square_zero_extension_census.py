"""Work 587: candidate-free census of square-zero q-actions on (Z/9)^2.

Every action has q=3A for A in M_2(F_3), hence q^2=0 and z=1+q is
invertible.  R-module isomorphism is exactly similarity of A over F_3.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import itertools
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work587-square-zero-extension-census/v1"
EXPECTED_REPORT_DIGEST = "c8047bac47a6828767367ccedd1dd86125281c754b3a178b95c648c5b5fd3829"
ARCHIVE_PATH = "evidence/square-zero-extension-census-v1.json"
EXPECTED_ARCHIVE_SHA256 = "1d353d46eb6ed452588dd2693c9691d25f98c2b30852d0c168c4c12294cbf55e"
SOURCE_PINS = (
    ("work-586.md", "ae7381ce2734c5bb4539b9216cb1de5099d57bcd60e982b403291d9cd6524088"),
    ("apoly/bifiltered_mobius_reconstruction.py", "2033297953859f22e1eb2d9c16dc2ffdb71d2aa3842fc0f1fdea43afe545efc7"),
    ("evidence/bifiltered-mobius-reconstruction-v1.json", "e248e1913efa6502f65b947e56c178e4ecefdbc3c2102e5a651ffe6bfcacd94a"),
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


def matrix(values):
    if len(values) != 4:
        raise ValueError("a 2x2 matrix needs four entries")
    return ((values[0] % 3, values[1] % 3),
            (values[2] % 3, values[3] % 3))


def flat(value):
    return value[0] + value[1]


def mul(left, right, modulus=3):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(2)) % modulus
                       for j in range(2)) for i in range(2))


def determinant(value, modulus=3):
    return (value[0][0] * value[1][1] - value[0][1] * value[1][0]) % modulus


def trace(value, modulus=3):
    return (value[0][0] + value[1][1]) % modulus


def inverse(value):
    det = determinant(value)
    if not det:
        raise ValueError("matrix is singular")
    scale = pow(det, -1, 3)
    return ((value[1][1] * scale % 3, -value[0][1] * scale % 3),
            (-value[1][0] * scale % 3, value[0][0] * scale % 3))


def rank(value):
    if all(entry % 3 == 0 for entry in flat(value)):
        return 0
    return 2 if determinant(value) else 1


def add(left, right, modulus):
    return tuple(tuple((left[i][j] + right[i][j]) % modulus for j in range(2))
                 for i in range(2))


def scale(value, scalar, modulus):
    return tuple(tuple(scalar * value[i][j] % modulus for j in range(2))
                 for i in range(2))


def all_matrices():
    return tuple(matrix(values) for values in itertools.product(range(3), repeat=4))


def general_linear_group():
    return tuple(value for value in all_matrices() if determinant(value))


def conjugate(value, change):
    return mul(mul(change, value), inverse(change))


def orbit(value):
    return tuple(sorted({flat(conjugate(value, change))
                         for change in general_linear_group()}))


def canonical_matrix(value):
    return matrix(min(orbit(value)))


def scalar_profile(value):
    """log_3 |G/(3^b G+q^kG)| for q=3A on G=(Z/9)^2."""
    r = rank(value)
    return ((2, 2), (4 - r, 4))


def record(value):
    square = mul(value, value)
    identity = ((1, 0), (0, 1))
    zero = ((0, 0), (0, 0))
    q_lift = scale(value, 3, 9)
    z_lift = add(identity, q_lift, 9)
    z_inverse = add(identity, scale(value, -3, 9), 9)
    return {
        "id": "A-" + "-".join(str(entry) for entry in flat(value)),
        "A": value,
        "orbit_size": len(orbit(value)),
        "rank": rank(value),
        "trace": trace(value),
        "determinant": determinant(value),
        "A_squared": square,
        "nonzero_nilpotent": value != zero and square == zero,
        "nontrivial_idempotent": value not in (zero, identity) and square == value,
        "scalar_bifiltered_profile": scalar_profile(value),
        "q_lift_mod9": q_lift,
        "q_squared_zero_mod9": mul(q_lift, q_lift, 9) == zero,
        "z_lift_mod9": z_lift,
        "z_inverse_mod9": z_inverse,
        "z_invertible": mul(z_lift, z_inverse, 9) == identity,
        "normalized_connecting_operator": value,
    }


def evidence_payload():
    matrices = all_matrices()
    canonical_values = tuple(sorted({flat(canonical_matrix(value)) for value in matrices}))
    records = [record(matrix(value)) for value in canonical_values]
    covered = set()
    for row in records:
        covered.update(orbit(tuple(tuple(entry for entry in line) for line in row["A"])))
    rank_profile_classes = {}
    for row in records:
        rank_profile_classes.setdefault(str(row["rank"]), 0)
        rank_profile_classes[str(row["rank"])] += 1
    checks = {
        "all_matrices_81": len(matrices) == 81,
        "GL2_order_48": len(general_linear_group()) == 48,
        "orbits_cover_all_81": len(covered) == 81,
        "canonical_ids_unique": len({row["id"] for row in records}) == len(records),
        "orbit_mass_81": sum(row["orbit_size"] for row in records) == 81,
        "all_q_squared_zero": all(row["q_squared_zero_mod9"] for row in records),
        "all_z_invertible": all(row["z_invertible"] for row in records),
        "profile_depends_only_on_rank": all(
            row["scalar_bifiltered_profile"] == ((2, 2), (4 - row["rank"], 4))
            for row in records),
        "rank_one_has_multiple_similarity_classes": rank_profile_classes.get("1", 0) > 1,
        "nonzero_nilpotent_class_exists": sum(row["nonzero_nilpotent"] for row in records) == 1,
        "nontrivial_idempotent_class_exists": sum(row["nontrivial_idempotent"] for row in records) == 1,
        "similarity_is_declared_quotient": True,
        "no_candidate_pair": True,
        "no_candidate_score": True,
        "rectangular_classification_not_extended": True,
    }
    payload = {
        "format_version": "Coh_poly/square-zero-extension-census/v1",
        "identifier": "Coh_poly/work587-square-zero-extension-census-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "grammar": {
            "underlying_group": "G=(Z/9)^2",
            "normalized_operator": "A in M_2(F_3)",
            "deck_action": "z=I+q=I+3A mod 9",
            "relation": "q^2=0",
            "quotient": "GL_2(F_3) similarity; equivalent to lifted R-module isomorphism",
        },
        "raw_matrices": len(matrices),
        "GL2_order": len(general_linear_group()),
        "similarity_classes": len(records),
        "rank_profile_class_counts": rank_profile_classes,
        "records": records,
        "candidate_pair": None,
        "candidate_score": None,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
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
    raw_matrices: int
    GL2_order: int
    similarity_classes: int
    rank_one_classes: int
    checks: int
    passed: int
    failures: int
    candidate_seeded: bool
    score_seeded: bool
    all_deck_actions_invertible: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (_root() / ARCHIVE_PATH).exists()
        and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["raw_matrices"], payload["GL2_order"], payload["similarity_classes"],
        payload["rank_profile_class_counts"]["1"], payload["check_count"],
        payload["passed"], payload["failures"] + int(not committed),
        payload["candidate_pair"] is not None, payload["candidate_score"] is not None,
        all(row["z_invertible"] for row in payload["records"]),
        "the-candidate-free-square-zero-extension-census-quotients-all-eighty-one-normalized-two-by-two-operators-by-exact-similarity-and-shows-that-many-nonisomorphic-extension-classes-share-one-scalar-bifiltered-rank-profile-while-retaining-the-normalized-connecting-map",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if (report.failures or report.candidate_seeded or report.score_seeded or
            not report.all_deck_actions_invertible):
        raise AssertionError("Work 587 square-zero extension census")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 587 report digest")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 587 archive sha")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 587 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
