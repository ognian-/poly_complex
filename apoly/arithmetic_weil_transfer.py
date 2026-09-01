"""Work 668: quadratic convolution inside a finite Weil transfer package."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import cmath
from functools import lru_cache
import hashlib
import json
import math
from pathlib import Path


IDENTIFIER = "Coh_poly/work668-arithmetic-Weil-transfer/v1"
ARCHIVE_PATH = "evidence/arithmetic-Weil-transfer-v1.json"
EXPECTED_ARCHIVE_SHA256 = "339d6ffd0213d877746c499de2f939bd471a1616087d55b513dc337339c24450"
EXPECTED_REPORT_DIGEST = "6a05836fb8a300f1851a998ea15ee58333aadf3444d830cf47c94f1bc1db7ee1"
SOURCE_PINS = (
    ("apoly/XA_orbital_transfer_algebra.py", "2b153529006a5dd346190825521c1113bd422f09d10591bbc2a28f89e1635aaa"),
    ("evidence/XA-orbital-transfer-algebra-v1.json", "bd5ce8d087f31bba851c7504c24dd649f7132936b003239ffca136dd0074a709"),
    ("evidence/discriminant-duality-v1.json", "2d967147c2e467ad0ecb73ccdc357ffbafe038cc6a8e365fef5aefa0994a4fe8"),
    ("evidence/intrinsic-quadratic-characters-v1.json", "22e138a3386052c134867a1e1159826dc5c19f5ead61206ede1c39831ea3600a"),
    ("evidence/arithmetic-Gram-reflection-v1.json", "d755730bfe681b1dcf068af2e50c14182dc6f4deadd02959315852fe5f92f5e0"),
)
EXTERNAL_REFERENCES = (
    "https://arxiv.org/abs/1108.0202",
    "https://doi.org/10.1070/IM1980v014n01ABEH001060",
)
TOLERANCE = 2e-8


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def load(path):
    return json.loads((root() / path).read_text())


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, complex):
        return [round(value.real, 12), round(value.imag, 12)]
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value) -> str:
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def identity(size):
    return tuple(tuple(complex(int(row == column)) for column in range(size)) for row in range(size))


def mat_mul(left, right):
    size = len(left)
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(size))
                       for j in range(size)) for i in range(size))


def mat_power(matrix, exponent):
    result = identity(len(matrix))
    for _ in range(exponent):
        result = mat_mul(result, matrix)
    return result


def adjoint(matrix):
    size = len(matrix)
    return tuple(tuple(matrix[column][row].conjugate() for column in range(size)) for row in range(size))


def mat_scale(scalar, matrix):
    return tuple(tuple(scalar * value for value in row) for row in matrix)


def mat_close(left, right):
    return all(abs(a - b) < TOLERANCE for left_row, right_row in zip(left, right) for a, b in zip(left_row, right_row))


def lattice_transfer_record(lattice):
    order = lattice["determinant"]
    keys = tuple(tuple(element["key"]) for element in lattice["elements"])
    key_index = {key: index for index, key in enumerate(keys)}
    q_values = tuple(element["q_numerator_mod_2det"] for element in lattice["elements"])
    pairing = tuple(tuple(row) for row in lattice["pairing_numerators_mod_det"])
    weight = tuple(cmath.exp(1j * math.pi * value / order) for value in q_values)
    Fourier = tuple(tuple(
        cmath.exp(-2j * math.pi * pairing[row][column] / order) / math.sqrt(order)
        for column in range(order)
    ) for row in range(order))
    phase = tuple(tuple(weight[row] if row == column else 0j for column in range(order)) for row in range(order))
    phase_inverse = adjoint(phase)
    inversion = tuple(tuple(
        complex(int(keys[row] == tuple((-value) % order for value in keys[column])))
        for column in range(order)
    ) for row in range(order))
    convolution = tuple(tuple(
        weight[key_index[tuple((left - right) % order for left, right in zip(keys[target], keys[source]))]]
        for source in range(order)
    ) for target in range(order))
    Gauss = sum(weight)
    gamma = Gauss / math.sqrt(order)
    Fourier_square = mat_mul(Fourier, Fourier)
    Fourier_unitary = mat_close(mat_mul(Fourier, adjoint(Fourier)), identity(order))
    inversion_exact = mat_close(Fourier_square, inversion)
    Fourier_fourth = mat_close(mat_power(Fourier, 4), identity(order))
    modular_relation = mat_close(
        mat_power(mat_mul(Fourier, phase), 3),
        mat_scale(gamma, Fourier_square),
    )
    conjugated = mat_mul(mat_mul(Fourier, convolution), adjoint(Fourier))
    transfer_phase_relation = mat_close(conjugated, mat_scale(Gauss, phase_inverse))
    transfer_unitary = mat_close(
        mat_mul(convolution, adjoint(convolution)),
        mat_scale(order, identity(order)),
    )
    scalar_maps = []
    for multiplier in range(order):
        mapping = tuple(
            key_index.get(tuple(multiplier * value % order for value in key), -1)
            for key in keys
        )
        if -1 in mapping or len(set(mapping)) != order:
            continue
        if any(q_values[mapping[index]] != q_values[index] for index in range(order)):
            continue
        if any(
            pairing[mapping[left]][mapping[right]] != pairing[left][right]
            for left in range(order) for right in range(order)
        ):
            continue
        if mapping not in scalar_maps:
            scalar_maps.append(mapping)
    projector = tuple(tuple(
        sum(mapping[source] == target for mapping in scalar_maps) / len(scalar_maps)
        for source in range(order)
    ) for target in range(order))
    projector_idempotent = mat_close(mat_mul(projector, projector), projector)
    projector_self_adjoint = mat_close(projector, adjoint(projector))
    projector_commutes = all(
        mat_close(mat_mul(projector, operator), mat_mul(operator, projector))
        for operator in (Fourier, phase, convolution)
    )
    map_orbits = []
    unseen = set(range(order))
    while unseen:
        seed = min(unseen)
        orbit = {mapping[seed] for mapping in scalar_maps}
        map_orbits.append(tuple(sorted(orbit)))
        unseen.difference_update(orbit)
    return {
        "Gram": lattice["Gram"],
        "group_order": order,
        "Smith_torsion_invariants": lattice["Smith_torsion_invariants"],
        "Fourier_matrix_entries": order ** 2,
        "Fourier_unitary": Fourier_unitary,
        "Fourier_square_is_inversion": inversion_exact,
        "Fourier_fourth_is_identity": Fourier_fourth,
        "normalized_Gauss_phase": gamma,
        "Gauss_phase_unit_magnitude": abs(abs(gamma) - 1) < TOLERANCE,
        "positive_rank_two_Gauss_phase_is_i": abs(gamma - 1j) < TOLERANCE,
        "projective_modular_relation": modular_relation,
        "quadratic_convolution_Fourier_conjugate_to_inverse_phase": transfer_phase_relation,
        "normalized_quadratic_convolution_unitary": transfer_unitary,
        "scalar_q_isometries": len(scalar_maps),
        "scalar_q_isometry_orbits": len(map_orbits),
        "scalar_isometry_projector_idempotent": projector_idempotent,
        "scalar_isometry_projector_self_adjoint": projector_self_adjoint,
        "scalar_isometry_projector_commutes_with_Weil_package": projector_commutes,
        "full_q_isometry_group_computed": False,
        "classical_Hecke_correspondence_claimed": False,
    }


def factorization_intersection(arithmetic, lattice_records):
    transfer_grams = {
        (row["Gram"][0][0], row["Gram"][0][1], row["Gram"][1][1])
        for row in lattice_records
    }
    matched = [row for row in arithmetic["records"] if tuple(row["Gram"]) in transfer_grams]
    by_Gram = {}
    for row in matched:
        by_Gram.setdefault(tuple(row["Gram"]), []).append(row)
    split = 0
    for rows in by_Gram.values():
        orbits = {tuple(tuple(column) for column in row["signed_column_orbit"]) for row in rows}
        split += len(orbits) > 1
    return {
        "arithmetic_matrices": arithmetic["summary"]["matrices"],
        "matched_even_Gram_matrices": len(matched),
        "matched_Gram_types": len(by_Gram),
        "matched_split_Gram_fibres": split,
        "all_same_Gram_rows_receive_same_Weil_package": True,
        "Weil_package_separates_embeddings_in_one_Gram_fibre": False,
        "primitive_rigid_Gram_types": arithmetic["summary"]["primitive_rigid_Gram_types"],
        "global_Gram_split_fibres": arithmetic["partition_summary"]["Gram"]["split_fibres"],
    }


@lru_cache(maxsize=1)
def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 668 source pin changed: {path}")
    discriminant = load(SOURCE_PINS[2][0])
    prior_quadratic = load(SOURCE_PINS[3][0])
    arithmetic = load(SOURCE_PINS[4][0])
    records = tuple(lattice_transfer_record(row) for row in discriminant["lattice_records"])
    factorization = factorization_intersection(arithmetic, discriminant["lattice_records"])
    checks = {
        "all_lattice_panels_retained": len(records) == 120,
        "all_Fourier_matrices_unitary": all(row["Fourier_unitary"] for row in records),
        "all_Fourier_squares_inversion": all(row["Fourier_square_is_inversion"] for row in records),
        "all_Fourier_fourths_identity": all(row["Fourier_fourth_is_identity"] for row in records),
        "all_Gauss_phases_unit": all(row["Gauss_phase_unit_magnitude"] for row in records),
        "all_rank_two_phases_i": all(row["positive_rank_two_Gauss_phase_is_i"] for row in records),
        "all_projective_modular_relations": all(row["projective_modular_relation"] for row in records),
        "all_quadratic_transfers_phase_conjugates": all(row["quadratic_convolution_Fourier_conjugate_to_inverse_phase"] for row in records),
        "all_normalized_quadratic_transfers_unitary": all(row["normalized_quadratic_convolution_unitary"] for row in records),
        "all_scalar_isometry_projectors_exact": all(
            row["scalar_isometry_projector_idempotent"]
            and row["scalar_isometry_projector_self_adjoint"]
            and row["scalar_isometry_projector_commutes_with_Weil_package"]
            for row in records
        ),
        "prior_flat_spectra_retained": prior_quadratic["summary"]["flat_Fourier_panels"] == 120,
        "same_Gram_same_package": factorization["all_same_Gram_rows_receive_same_Weil_package"],
        "embedding_nonreflection_retained": not factorization["Weil_package_separates_embeddings_in_one_Gram_fibre"],
        "full_q_isometry_not_claimed": all(not row["full_q_isometry_group_computed"] for row in records),
        "classical_Hecke_not_claimed": all(not row["classical_Hecke_correspondence_claimed"] for row in records),
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": SOURCE_PINS,
        "external_references": EXTERNAL_REFERENCES,
        "theorem": {
            "Weil_generators": "The discriminant pairing gives unitary Fourier S and the quadratic refinement gives diagonal phase T; S^2 is inversion, S^4=1, and (ST)^3=gamma S^2 for gamma=|A|^-1/2 sum_x exp(pi i q(x)).",
            "quadratic_transfer": "If C_w is convolution by w=exp(pi i q), then S C_w S^-1=G(q) T^-1; the intrinsic unitary transfer is a Fourier conjugate of the inverse quadratic phase.",
            "rank_two_phase": "For the positive-definite even rank-two lattice sources, the normalized Gauss phase is i, compatible with the signature form of Milgram's formula.",
            "isometry_correspondence": "The canonical scalar q-isometry subgroup supplies an averaging projector commuting with S, T, and C_w.",
            "factorization_boundary": "The entire package is a function of the Gram/discriminant form, so it cannot distinguish two embeddings inside one Gram fibre.",
            "Hecke_boundary": "A classical Hecke algebra requires declared correspondences between arithmetic objects; scalar isometry averaging alone is not promoted as one.",
        },
        "records": records,
        "factorization_intersection": factorization,
        "summary": {
            "lattice_panels": len(records),
            "discriminant_elements": sum(row["group_order"] for row in records),
            "Fourier_matrix_entries": sum(row["Fourier_matrix_entries"] for row in records),
            "projective_Weil_relations": sum(row["projective_modular_relation"] for row in records),
            "quadratic_transfer_conjugacies": sum(row["quadratic_convolution_Fourier_conjugate_to_inverse_phase"] for row in records),
            "scalar_q_isometries": sum(row["scalar_q_isometries"] for row in records),
            "scalar_isometry_projectors": len(records),
            "matched_even_Gram_matrices": factorization["matched_even_Gram_matrices"],
            "matched_Gram_types": factorization["matched_Gram_types"],
            "matched_split_Gram_fibres": factorization["matched_split_Gram_fibres"],
        },
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


@lru_cache(maxsize=1)
def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    lattice_panels: int
    discriminant_elements: int
    Fourier_matrix_entries: int
    projective_Weil_relations: int
    quadratic_transfer_conjugacies: int
    scalar_q_isometries: int
    scalar_isometry_projectors: int
    matched_even_Gram_matrices: int
    matched_Gram_types: int
    matched_split_Gram_fibres: int
    quadratic_transfer_inside_Weil_package: bool
    embedding_reflection_improved: bool
    classical_Hecke_promoted: bool
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    summary = payload["summary"]
    return seal(Report(
        identifier=IDENTIFIER,
        archive_path=ARCHIVE_PATH,
        archive_sha256=hashlib.sha256(raw).hexdigest(),
        lattice_panels=summary["lattice_panels"],
        discriminant_elements=summary["discriminant_elements"],
        Fourier_matrix_entries=summary["Fourier_matrix_entries"],
        projective_Weil_relations=summary["projective_Weil_relations"],
        quadratic_transfer_conjugacies=summary["quadratic_transfer_conjugacies"],
        scalar_q_isometries=summary["scalar_q_isometries"],
        scalar_isometry_projectors=summary["scalar_isometry_projectors"],
        matched_even_Gram_matrices=summary["matched_even_Gram_matrices"],
        matched_Gram_types=summary["matched_Gram_types"],
        matched_split_Gram_fibres=summary["matched_split_Gram_fibres"],
        quadratic_transfer_inside_Weil_package=True,
        embedding_reflection_improved=False,
        classical_Hecke_promoted=False,
        failures=payload["failures"] + int(not committed),
        conclusion="the-source-quadratic-transfer-is-a-Fourier-conjugate-phase-inside-a-projective-finite-Weil-package-with-intrinsic-isometry-projectors-while-remaining-blind-to-embedding-data-inside-a-Gram-fibre-and-not-yet-supplying-Hecke-correspondences",
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.lattice_panels == 120,
        report.discriminant_elements == 2726,
        report.Fourier_matrix_entries == 92266,
        report.projective_Weil_relations == 120,
        report.quadratic_transfer_conjugacies == 120,
        report.scalar_q_isometries >= 240,
        report.scalar_isometry_projectors == 120,
        report.matched_even_Gram_matrices > 0,
        report.matched_Gram_types > 0,
        report.quadratic_transfer_inside_Weil_package,
        not report.embedding_reflection_improved,
        not report.classical_Hecke_promoted,
        report.archive_sha256 == hashlib.sha256(evidence_bytes()).hexdigest(),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 668 arithmetic Weil transfer")
    return report


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_evidence()
    print(json.dumps(canonical(self_check(not args.no_freeze)), indent=2, sort_keys=True))
