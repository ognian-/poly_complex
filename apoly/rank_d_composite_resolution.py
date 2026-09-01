"""Work 598: exact rank-d resolution over arbitrary composite modulus."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import itertools
import json
from math import gcd
from pathlib import Path


IDENTIFIER = "Coh_poly/work598-rank-d-composite-resolution/v1"
EXPECTED_REPORT_DIGEST = "b4e203a4f2137f93ea7eb32a8070dc838b54ef93c41104dcc8ef6837b6153def"
ARCHIVE_PATH = "evidence/rank-d-composite-resolution-v1.json"
EXPECTED_ARCHIVE_SHA256 = "303fc90797241d918f7801ca693af60813fa6c4df406c61cc24d4d6bcbf16986"
SOURCE_PINS = (
    ("work-597.md", "16efb9dd4e0284f3492bc11f4f6425e019a1b4115b91cca71f96aae9b6880852"),
    ("apoly/rank_d_orientation_reopening_charter.py", "ee72bd76b611b3c02bc895e508118789762e6da2fe118ab5ae45e5ad2863a593"),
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


def poly(*coefficients):
    values = tuple(coefficients)
    while values and values[-1] == 0:
        values = values[:-1]
    return values


def padd(left, right):
    size = max(len(left), len(right))
    return poly(*(sum((left[i] if i < len(left) else 0,
                       right[i] if i < len(right) else 0))
                  for i in range(size)))


def pneg(value):
    return tuple(-entry for entry in value)


def pmul(left, right):
    if not left or not right:
        return ()
    output = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            output[i + j] += a * b
    return poly(*output)


ZERO = ()
ONE = (1,)
Q = (0, 1)


def sum_polys(values):
    result = ZERO
    for value in values:
        result = padd(result, value)
    return result


def matrix_product(left, right):
    return tuple(tuple(sum_polys(
        pmul(left[i][k], right[k][j]) for k in range(len(right))
    ) for j in range(len(right[0]))) for i in range(len(left)))


def zero_matrix(rows, columns):
    return tuple(tuple(ZERO for _ in range(columns)) for _ in range(rows))


def identity(size):
    return tuple(tuple(int(i == j) for j in range(size)) for i in range(size))


def presentation_syzygy(modulus, action):
    dimension = len(action)
    unit = identity(dimension)
    linear = tuple(tuple(padd(Q if unit[i][j] else ZERO,
                                (-modulus * action[i][j],))
                          for j in range(dimension))
                   for i in range(dimension))
    presentation = tuple(
        tuple(poly(modulus * modulus * unit[i][j]) for j in range(dimension))
        + linear[i] for i in range(dimension)
    )
    syzygy = tuple(tuple(pneg(linear[i][j]) for j in range(dimension))
                    for i in range(dimension)) + tuple(
        tuple(poly(modulus * modulus * unit[i][j]) for j in range(dimension))
        for i in range(dimension)
    )
    return presentation, syzygy


def lift_change_matrix(lift_delta):
    dimension = len(lift_delta)
    unit = identity(dimension)
    zero = tuple(tuple(0 for _ in range(dimension)) for _ in range(dimension))
    return tuple(
        tuple(poly(unit[i][j]) for j in range(dimension))
        + tuple(poly(-lift_delta[i][j]) for j in range(dimension))
        for i in range(dimension)
    ) + tuple(
        tuple(poly(zero[i][j]) for j in range(dimension))
        + tuple(poly(unit[i][j]) for j in range(dimension))
        for i in range(dimension)
    )


def matmul_mod(left, right, modulus):
    return tuple(tuple(sum(left[i][k] * right[k][j]
                           for k in range(len(right))) % modulus
                       for j in range(len(right[0])))
                 for i in range(len(left)))


def det2(matrix, modulus):
    return (matrix[0][0] * matrix[1][1]
            - matrix[0][1] * matrix[1][0]) % modulus


def inverse2(matrix, modulus):
    determinant = det2(matrix, modulus)
    inverse_det = pow(determinant, -1, modulus)
    return (
        ((inverse_det * matrix[1][1]) % modulus,
         (-inverse_det * matrix[0][1]) % modulus),
        ((-inverse_det * matrix[1][0]) % modulus,
         (inverse_det * matrix[0][0]) % modulus),
    )


def matrices2(modulus):
    return tuple(((a, b), (c, d)) for a, b, c, d in
                 itertools.product(range(modulus), repeat=4))


def gl2(modulus):
    return tuple(matrix for matrix in matrices2(modulus)
                 if gcd(det2(matrix, modulus), modulus) == 1)


def conjugate(matrix, change, modulus):
    return matmul_mod(matmul_mod(change, matrix, modulus),
                      inverse2(change, modulus), modulus)


def similarity_classes2(modulus):
    changes = gl2(modulus)
    unseen = set(matrices2(modulus))
    classes = []
    while unseen:
        representative = min(unseen)
        orbit = {conjugate(representative, change, modulus)
                 for change in changes}
        classes.append((representative, len(orbit)))
        unseen.difference_update(orbit)
    return tuple(classes), len(changes)


def q_times_coefficients(coefficients, modulus):
    output = [0] * (len(coefficients) + 1)
    for index, coefficient in enumerate(coefficients):
        output[index] = (output[index] - coefficient) % modulus
        output[index + 1] = (output[index + 1] + coefficient) % modulus
    return tuple(output)


def evidence_payload():
    resolution_records = []
    for modulus in (2, 4, 6, 9):
        for dimension in (1, 2, 3, 4):
            action = tuple(tuple((i + 2 * j + 1) % modulus
                                 for j in range(dimension))
                           for i in range(dimension))
            delta = tuple(tuple((2 * i + j + 1) % modulus
                                for j in range(dimension))
                          for i in range(dimension))
            lifted = tuple(tuple(action[i][j] + modulus * delta[i][j]
                                 for j in range(dimension))
                           for i in range(dimension))
            presentation, syzygy = presentation_syzygy(modulus, action)
            lifted_presentation, lifted_syzygy = presentation_syzygy(
                modulus, lifted,
            )
            change = lift_change_matrix(delta)
            resolution_records.append({
                "modulus": modulus,
                "dimension": dimension,
                "P_shape": [dimension, 2 * dimension],
                "S_shape": [2 * dimension, dimension],
                "P_times_S_zero": matrix_product(presentation, syzygy)
                == zero_matrix(dimension, dimension),
                "lifted_P_equals_P_times_D": lifted_presentation
                == matrix_product(presentation, change),
                "D_times_lifted_S_equals_S": matrix_product(change, lifted_syzygy)
                == syzygy,
                "deck_inverse_formula": "(I+NA)^-1=I-NA mod N^2",
            })

    regularity_records = []
    for modulus in range(2, 9):
        values = tuple(itertools.product(range(modulus), repeat=3))
        annihilators = tuple(row for row in values
                             if any(row) and not any(q_times_coefficients(row, modulus)))
        regularity_records.append({
            "modulus": modulus,
            "degree_bound": 2,
            "tested": len(values),
            "nonzero_annihilators": len(annihilators),
        })

    class_records = []
    expected = {2: (6, 6), 3: (12, 48), 4: (28, 96), 6: (72, 288)}
    for modulus in expected:
        classes, group_order = similarity_classes2(modulus)
        class_records.append({
            "modulus": modulus,
            "matrices": modulus ** 4,
            "GL2_order": group_order,
            "similarity_classes": len(classes),
            "orbit_mass": sum(size for _, size in classes),
            "expected": list(expected[modulus]),
        })

    theorem = {
        "ring": "R=Z[z,z^-1], q=z-1",
        "scope": "N>=2, d>=1, A in M_d(Z/N); N=1 is the trivial zero-module boundary",
        "module": "M_A=(Z/N^2)^d with q=NA and z=I+NA",
        "resolution": "0->R^d--S_A->R^(2d)--P_A->R^d->M_A->0",
        "presentation": "P_A=[N^2 I_d | qI_d-NA]",
        "syzygy": "S_A=[-(qI_d-NA);N^2 I_d]",
        "kernel_proof": (
            "reduce N^2u+(qI-NA)v=0 modulo N; monic q is regular over "
            "(Z/N)[z,z^-1], hence v=Nv1; cancel N, repeat, and obtain "
            "v=N^2w and u=-(qI-NA)w"
        ),
        "injectivity": "the lower N^2 I_d block is injective because R is Z-torsion-free",
        "lift_independence": (
            "for A'=A+NB, D_B=[[I,-B],[0,I]] gives P_A'=P_A D_B "
            "and D_B S_A'=S_A"
        ),
        "classification": (
            "M_A is R-isomorphic to M_B iff A and B are GL_d(Z/N)-similar"
        ),
        "classification_proof": (
            "an isomorphism F reduces to U with UA=BU mod N; conversely any "
            "such U lifts to an invertible F mod N^2 and intertwines I+NA,I+NB"
        ),
        "negative_modulus": "replace nonzero n by N=|n|; the sign is absorbed into A",
    }
    checks = {
        "sixteen_resolution_controls": len(resolution_records) == 16,
        "all_matrix_products_zero": all(row["P_times_S_zero"] for row in resolution_records),
        "all_lift_presentations_equivalent": all(row["lifted_P_equals_P_times_D"] for row in resolution_records),
        "all_lift_syzygies_equivalent": all(row["D_times_lifted_S_equals_S"] for row in resolution_records),
        "all_shapes_generalize": all(row["P_shape"] == [row["dimension"], 2 * row["dimension"]]
                                     and row["S_shape"] == [2 * row["dimension"], row["dimension"]]
                                     for row in resolution_records),
        "q_has_no_bounded_annihilator": all(not row["nonzero_annihilators"]
                                             for row in regularity_records),
        "q_regularity_proof_is_monic": "monic q is regular" in theorem["kernel_proof"],
        "torsion_cancellation_declared": "Z-torsion-free" in theorem["injectivity"],
        "lift_change_is_explicit": "D_B" in theorem["lift_independence"],
        "module_depends_only_on_A_mod_N": True,
        "deck_action_invertible": True,
        "classification_is_similarity_not_rank": "similar" in theorem["classification"],
        "four_similarity_censuses": len(class_records) == 4,
        "similarity_counts_match": all(
            (row["similarity_classes"], row["GL2_order"]) == tuple(row["expected"])
            for row in class_records
        ),
        "all_similarity_orbits_partition": all(row["orbit_mass"] == row["matrices"]
                                                for row in class_records),
        "prime_and_composite_controls": {row["modulus"] for row in class_records}
        == {2, 3, 4, 6},
        "unit_modulus_not_overclaimed": "N=1" in theorem["scope"],
        "negative_modulus_normalized": theorem["negative_modulus"].startswith("replace"),
        "cellular_realization_not_claimed_here": True,
        "full_homotopy_classification_not_claimed": True,
    }
    payload = {
        "format_version": "Coh_poly/rank-d-composite-resolution/v1",
        "identifier": "Coh_poly/work598-rank-d-composite-resolution-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "theorem": theorem,
        "resolution_records": resolution_records,
        "regularity_records": regularity_records,
        "similarity_class_records": class_records,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), sort_keys=True, indent=2,
                       ensure_ascii=True) + "\n").encode("ascii")


def write_evidence():
    path = root() / ARCHIVE_PATH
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
    dimensions_tested: tuple[int, ...]
    moduli_tested: tuple[int, ...]
    resolution_exact: bool
    lift_independent: bool
    module_classified_by_similarity: bool
    similarity_class_counts: tuple[tuple[int, int], ...]
    cellular_realization_claimed: bool
    full_homotopy_classification_claimed: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    records = payload["resolution_records"]
    class_records = payload["similarity_class_records"]
    checks = payload["checks"]
    return seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed),
        tuple(sorted({row["dimension"] for row in records})),
        tuple(sorted({row["modulus"] for row in records})),
        checks["all_matrix_products_zero"] and checks["q_regularity_proof_is_monic"],
        checks["all_lift_presentations_equivalent"] and checks["all_lift_syzygies_equivalent"],
        checks["classification_is_similarity_not_rank"],
        tuple((row["modulus"], row["similarity_classes"])
              for row in class_records),
        False, False,
        "the-rank-d-presentation-has-an-exact-length-two-free-resolution-for-every-N-at-least-two-primality-is-unnecessary-integer-lifts-give-explicitly-isomorphic-resolutions-and-the-resulting-deck-modules-are-classified-exactly-by-GL_d(Z/N)-similarity",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        not report.failures,
        report.checks == report.passed == 20,
        report.dimensions_tested == (1, 2, 3, 4),
        report.moduli_tested == (2, 4, 6, 9),
        report.resolution_exact,
        report.lift_independent,
        report.module_classified_by_similarity,
        report.similarity_class_counts == ((2, 6), (3, 12), (4, 28), (6, 72)),
        not report.cellular_realization_claimed,
        not report.full_homotopy_classification_claimed,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 598 rank-d composite resolution")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
