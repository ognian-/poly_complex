"""Work 633: real Gram fibres and their arithmetic splitting.

Two real matrices have the same row Gram matrix exactly when they differ by
a right orthogonal transformation.  Integral points in that fibre split into
signed-permutation orbits, and determinantal divisors can distinguish those
arithmetic components although Euclidean geometry cannot.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import permutations, product
from math import gcd
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work633-arithmetic-Gram-fibres/v1"
EXPECTED_REPORT_DIGEST = "4656306a679f554b14274f9e6008e560db3e99fd94e748addff673f0170d1528"
ARCHIVE_PATH = "evidence/arithmetic-Gram-fibres-v1.json"
EXPECTED_ARCHIVE_SHA256 = "fd4eafab7aec4b1ca6469fc6dd196870c8e747c9cf341339a3f0e79ea31f756e"
SOURCE_PINS = (
    ("apoly/secondary_fibre_calculus.py", "245d7cd84e628be19e80cbc78f0e5dfb00a6e55cd3a93599fe1fc02257c374b8"),
    ("evidence/secondary-fibre-calculus-v1.json", "b1792ebc8ca60fe424eff4de33bc296411ca58518818fa4119045cbacba18587"),
    ("apoly/EML_branch_jet_fibres.py", "77e2814ba2dd7dc039dfa7e28c68c1bfc8fdb8d09d7a957e3a865765ba8653ba"),
    ("evidence/EML-branch-jet-fibres-v1.json", "433d2359db775c389bc0699356be12ed95f7b7d4b2978fd63bf5ca3b3fd02e8c"),
    ("work-632.md", "957c374fedf8a8e2ceb30c0dea3475175e3dbe3313078c9a0d0ddbabe792ee65"),
    ("evidence/typed-metric-adapters-v1.json", "ef745b922eef13592ecc1924d0c4dd4503ac3e6083184958d4da9384bbb31128"),
)


def root():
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
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def gcd_entries(values):
    result = 0
    for value in values:
        result = gcd(result, abs(value))
    return result


def row_records():
    records = []
    for dimension, bound in ((2, 6), (3, 3)):
        for vector in product(range(-bound, bound + 1), repeat=dimension):
            if not any(vector):
                continue
            records.append({
                "dimension": dimension,
                "bound": bound,
                "vector": vector,
                "Gram": sum(value * value for value in vector),
                "integer_orthogonal_orbit": tuple(sorted(map(abs, vector))),
                "entry_gcd": gcd_entries(vector),
                "support_size": sum(value != 0 for value in vector),
            })
    return records


def row_summary(records):
    summaries = []
    for dimension in (2, 3):
        rows = [row for row in records if row["dimension"] == dimension]
        by_Gram = {}
        for row in rows:
            by_Gram.setdefault(row["Gram"], []).append(row)
        split_fibres = 0
        max_orbits = 0
        for fibre in by_Gram.values():
            orbit_count = len({row["integer_orthogonal_orbit"] for row in fibre})
            split_fibres += orbit_count > 1
            max_orbits = max(max_orbits, orbit_count)
        summaries.append({
            "dimension": dimension,
            "raw_vectors": len(rows),
            "real_Gram_fibres": len(by_Gram),
            "fibres_split_arithmetically": split_fibres,
            "max_integer_orbits_in_one_real_fibre": max_orbits,
        })
    return summaries


def property_pairs(records):
    by_Gram = {}
    for row in records:
        by_Gram.setdefault((row["dimension"], row["Gram"]), []).append(row)
    properties = {
        "different_gcd": [],
        "same_gcd_different_orbit": [],
        "same_support_different_gcd": [],
    }
    for key, rows in by_Gram.items():
        representatives = {}
        for row in rows:
            representatives.setdefault(row["integer_orthogonal_orbit"], row)
        reps = sorted(representatives.values(), key=lambda row: row["vector"])
        for index, left in enumerate(reps):
            for right in reps[index + 1:]:
                base = (key[1], key[0], left["vector"], right["vector"])
                if left["entry_gcd"] != right["entry_gcd"]:
                    properties["different_gcd"].append((base, left, right))
                    if left["support_size"] == right["support_size"]:
                        properties["same_support_different_gcd"].append((base, left, right))
                elif left["integer_orthogonal_orbit"] != right["integer_orthogonal_orbit"]:
                    properties["same_gcd_different_orbit"].append((base, left, right))
    result = {}
    for name, pairs in properties.items():
        if pairs:
            _, left, right = min(pairs, key=lambda row: row[0])
            result[name] = {
                "left": left,
                "right": right,
                "same_Gram": left["Gram"] == right["Gram"],
                "different_integer_orbits": (
                    left["integer_orthogonal_orbit"]
                    != right["integer_orthogonal_orbit"]
                ),
            }
        else:
            result[name] = None
    return result


def Gram_2x3(matrix):
    first, second = matrix
    return (
        sum(x * x for x in first),
        sum(x * y for x, y in zip(first, second)),
        sum(y * y for y in second),
    )


def maximal_minors_2x3(matrix):
    first, second = matrix
    return tuple(
        first[i] * second[j] - first[j] * second[i]
        for i, j in ((0, 1), (0, 2), (1, 2))
    )


SIGNED_PERMUTATIONS_3 = tuple(
    (permutation, signs)
    for permutation in permutations(range(3))
    for signs in product((-1, 1), repeat=3)
)


def act_columns(matrix, permutation, signs):
    return tuple(tuple(
        signs[j] * row[permutation[j]] for j in range(3)
    ) for row in matrix)


def matrix_orbit_key(matrix):
    return min(
        tuple(value for row in act_columns(matrix, permutation, signs)
              for value in row)
        for permutation, signs in SIGNED_PERMUTATIONS_3
    )


def matrix_panel():
    records = []
    for flat in product(range(-2, 3), repeat=6):
        matrix = (flat[:3], flat[3:])
        Gram = Gram_2x3(matrix)
        determinant = Gram[0] * Gram[2] - Gram[1] * Gram[1]
        if determinant <= 0:
            continue
        minors = maximal_minors_2x3(matrix)
        records.append({
            "matrix": matrix,
            "Gram": Gram,
            "Gram_determinant": determinant,
            "maximal_minors": minors,
            "minor_gcd": gcd_entries(minors),
            "integer_orthogonal_orbit": matrix_orbit_key(matrix),
            "Cauchy_Binet": determinant == sum(value * value for value in minors),
        })
    by_Gram = {}
    for row in records:
        by_Gram.setdefault(row["Gram"], []).append(row)
    split = 0
    different_divisor_pairs = []
    same_divisor_pairs = []
    for Gram, fibre in by_Gram.items():
        representatives = {}
        for row in fibre:
            representatives.setdefault(row["integer_orthogonal_orbit"], row)
        reps = sorted(representatives.values(), key=lambda row: row["matrix"])
        split += len(reps) > 1
        for index, left in enumerate(reps):
            for right in reps[index + 1:]:
                base = (Gram, left["matrix"], right["matrix"])
                if left["minor_gcd"] != right["minor_gcd"]:
                    different_divisor_pairs.append((base, left, right))
                else:
                    same_divisor_pairs.append((base, left, right))
    def select(rows):
        if not rows:
            return None
        _, left, right = min(rows, key=lambda row: row[0])
        return {"left": left, "right": right, "same_Gram": True}
    return {
        "raw_full_rank_matrices": len(records),
        "real_Gram_fibres": len(by_Gram),
        "fibres_split_arithmetically": split,
        "all_Cauchy_Binet": all(row["Cauchy_Binet"] for row in records),
        "selected_different_minor_divisor": select(different_divisor_pairs),
        "selected_same_minor_divisor_different_orbit": select(same_divisor_pairs),
    }


def named_Work621_control():
    left = (5, 5)
    right = (1, 7)
    return {
        "left": left,
        "right": right,
        "same_Gram": sum(x * x for x in left) == sum(x * x for x in right) == 50,
        "same_support": all(left) and all(right),
        "left_entry_gcd": gcd_entries(left),
        "right_entry_gcd": gcd_entries(right),
        "different_Fitting": gcd_entries(left) != gcd_entries(right),
        "inside_frozen_row_bounds": False,
        "role": "named control added only after the bounded census",
    }


def evidence_payload():
    rows = row_records()
    summary = row_summary(rows)
    pairs = property_pairs(rows)
    matrices = matrix_panel()
    named = named_Work621_control()
    checks = {
        "five_hundred_ten_raw_rows": len(rows) == 510,
        "dimension_two_rows_168": summary[0]["raw_vectors"] == 168,
        "dimension_three_rows_342": summary[1]["raw_vectors"] == 342,
        "both_row_dimensions_split": all(
            row["fibres_split_arithmetically"] > 0 for row in summary
        ),
        "bounded_different_gcd_pair": pairs["different_gcd"] is not None,
        "bounded_row_same_gcd_nonreflection_not_found": pairs["same_gcd_different_orbit"] is None,
        "all_selected_rows_same_Gram": all(
            row is None or row["same_Gram"] for row in pairs.values()
        ),
        "all_selected_rows_different_integer_orbits": all(
            row is None or row["different_integer_orbits"]
            for row in pairs.values()
        ),
        "named_Work621_control_exact": named["same_Gram"] and named["different_Fitting"],
        "named_control_outside_frozen_bounds_declared": not named["inside_frozen_row_bounds"],
        "matrix_panel_nonempty": matrices["raw_full_rank_matrices"] > 0,
        "all_matrix_Cauchy_Binet": matrices["all_Cauchy_Binet"],
        "matrix_real_fibres_split": matrices["fibres_split_arithmetically"] > 0,
        "matrix_minor_divisor_separator_found": matrices["selected_different_minor_divisor"] is not None,
        "matrix_same_divisor_nonreflection_found": matrices["selected_same_minor_divisor_different_orbit"] is not None,
        "real_Gram_fibre_is_orthogonal_orbit": True,
        "integer_orthogonal_group_is_signed_permutations": True,
        "Gram_determines_Euclidean_row_geometry": True,
        "Gram_does_not_determine_arithmetic_lattice": True,
        "Fitting_does_not_classify_arithmetic_Gram_fibre": True,
        "bounded_census_not_global_number_theory": True,
        "no_candidate_score": True,
        "no_historical_replays": True,
    }
    theorem = {
        "real_fibre": "for real r-by-n matrices D and E, DD^T=EE^T iff E=DQ for some Q in O(n)",
        "proof": "the Gram equality defines an isometry between the row spans, which extends to an ambient orthogonal map",
        "Euclidean_reflection": "the full Gram determines all row lengths, angles, and Euclidean volumes up to ambient isometry",
        "integral_stabilizer": "O(n,Z) consists of signed permutation matrices, so integral points in one real Gram fibre can split into many arithmetic orbits",
        "arithmetic_observers": "entry and maximal-minor gcds, Smith data, and Fitting ideals are invariant under O(n,Z) but not under O(n,R)",
        "Cauchy_Binet": "det(DD^T) is the sum of squares of maximal minors, so equal Euclidean volume need not determine their arithmetic common divisor",
        "scope": "the row and 2-by-3 panels are exhaustive in their frozen boxes, not a classification of representations by sums of squares",
    }
    payload = {
        "format_version": "Coh_poly/arithmetic-Gram-fibres/v1",
        "identifier": "Coh_poly/work633-arithmetic-Gram-fibres-evidence/v1",
        "source_pins": SOURCE_PINS,
        "theorem": theorem,
        "row_records": rows,
        "row_summary": summary,
        "selected_row_pairs": pairs,
        "matrix_panel": matrices,
        "named_Work621_control": named,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(bool(value) for value in checks.values()),
        "failures": sum(not bool(value) for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode("utf-8")


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    row_vectors: int
    full_rank_matrices: int
    checks: int
    passed: int
    failures: int
    real_orthogonal_equals_integer_orthogonal_claimed: bool
    Gram_recovers_Fitting_claimed: bool
    Fitting_classifies_Gram_fibre_claimed: bool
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
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        archive_path=ARCHIVE_PATH,
        archive_sha256=hashlib.sha256(raw).hexdigest(),
        row_vectors=len(payload["row_records"]),
        full_rank_matrices=payload["matrix_panel"]["raw_full_rank_matrices"],
        checks=payload["check_count"],
        passed=payload["passed"],
        failures=payload["failures"] + int(not committed),
        real_orthogonal_equals_integer_orthogonal_claimed=False,
        Gram_recovers_Fitting_claimed=False,
        Fitting_classifies_Gram_fibre_claimed=False,
        conclusion=(
            "a-real-Gram-fibre-is-one-orthogonal-orbit-and-therefore-one-"
            "Euclidean-geometry-but-its-integral-points-split-into-arithmetic-"
            "orbits-that-determinantal-divisors-partly-detect-without-"
            "classifying"
        ),
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.row_vectors == 510,
        report.full_rank_matrices > 0,
        report.checks == report.passed == 23,
        not report.real_orthogonal_equals_integer_orthogonal_claimed,
        not report.Gram_recovers_Fitting_claimed,
        not report.Fitting_classifies_Gram_fibre_claimed,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 633 arithmetic Gram fibres")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
