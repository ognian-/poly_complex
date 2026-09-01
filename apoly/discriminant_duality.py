"""Work 646: exact discriminant forms and the boundary of intrinsic duality."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from math import gcd
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work646-discriminant-duality/v1"
ARCHIVE_PATH = "evidence/discriminant-duality-v1.json"
EXPECTED_ARCHIVE_SHA256 = "2d967147c2e467ad0ecb73ccdc357ffbafe038cc6a8e365fef5aefa0994a4fe8"
EXPECTED_REPORT_DIGEST = "73eef90e94363c72408741b6a7e9953e852a5f6981d9ef03fa249084046ef8a9"
SOURCE_PINS = (
    ("apoly/XA_affine_envelope.py", "23cf7279c64119a98c3e2b6548834ab2081e65f541e79ac4dd4044d06c7e0208"),
    ("evidence/XA-affine-envelope-v1.json", "f57a67f0b210f95db9156ea868afd72a603df10e4b58fd19aadcb4c6d2e1b809"),
    ("apoly/integral_ETP_bockstein.py", "8a59ca2327e67781031a9004485f74e0b48c7dc3fdee903fb09cb7c3fe447a66"),
    ("evidence/integral-ETP-bockstein-v1.json", "fd37db76bfeeba73a0448f2d5237a3d5bd771779bfe021addf4297528f4abe9d"),
)
EXTERNAL_REFERENCES = (
    "https://doi.org/10.1070/IM1980v014n01ABEH001060",
    "https://arxiv.org/abs/1108.0202",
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


def mat_vec(matrix, vector):
    return (
        matrix[0][0] * vector[0] + matrix[0][1] * vector[1],
        matrix[1][0] * vector[0] + matrix[1][1] * vector[1],
    )


def dot(left, matrix, right):
    image = mat_vec(matrix, right)
    return left[0] * image[0] + left[1] * image[1]


def quotient_representatives(Gram):
    a, b = Gram[0]
    _, c = Gram[1]
    determinant = a * c - b * b
    adjugate = ((c, -b), (-b, a))
    representatives = {}
    for x in range(determinant):
        for y in range(determinant):
            key_raw = mat_vec(adjugate, (x, y))
            key = (key_raw[0] % determinant, key_raw[1] % determinant)
            representatives.setdefault(key, (x, y))
    assert len(representatives) == determinant
    return determinant, adjugate, tuple(sorted(representatives.items()))


def lattice_record(Gram):
    determinant, adjugate, keyed = quotient_representatives(Gram)
    keys = tuple(key for key, _ in keyed)
    representatives = {key: representative for key, representative in keyed}
    pairing_rows = []
    q_values = {}
    for left_key in keys:
        left = representatives[left_key]
        pairing_rows.append(tuple(
            dot(left, adjugate, representatives[right_key]) % determinant
            for right_key in keys
        ))
        q_value = dot(left, adjugate, left) % (2 * determinant)
        q_values[left_key] = q_value
    q_histogram = {}
    for value in q_values.values():
        q_histogram[str(value)] = q_histogram.get(str(value), 0) + 1

    q_well_defined = True
    for key, representative in keyed:
        for shift in ((1, 0), (0, 1), (1, -1)):
            Gram_shift = mat_vec(Gram, shift)
            moved = (representative[0] + Gram_shift[0],
                     representative[1] + Gram_shift[1])
            q_well_defined &= (
                dot(moved, adjugate, moved) % (2 * determinant)
                == q_values[key]
            )

    polarization_exact = True
    for left_key in keys:
        for right_key in keys:
            sum_key = ((left_key[0] + right_key[0]) % determinant,
                       (left_key[1] + right_key[1]) % determinant)
            left = representatives[left_key]
            right = representatives[right_key]
            bilinear = dot(left, adjugate, right) % determinant
            polarization_exact &= (
                q_values[sum_key] - q_values[left_key] - q_values[right_key]
            ) % (2 * determinant) == 2 * bilinear % (2 * determinant)

    entry_gcd = gcd(gcd(abs(Gram[0][0]), abs(Gram[0][1])),
                     abs(Gram[1][1]))
    smith = tuple(value for value in
                  (entry_gcd, determinant // entry_gcd) if value > 1)
    return {
        "Gram": Gram,
        "determinant": determinant,
        "group_order": len(keys),
        "Smith_torsion_invariants": smith,
        "elements": tuple({"key": key, "representative": representative,
                           "q_numerator_mod_2det": q_values[key]}
                          for key, representative in keyed),
        "pairing_numerators_mod_det": tuple(pairing_rows),
        "q_histogram": q_histogram,
        "pairing_perfect": len(set(pairing_rows)) == determinant,
        "q_well_defined": q_well_defined,
        "polarization_exact": polarization_exact,
    }


def lattice_records():
    rows = []
    for diagonal_left in (2, 4, 6, 8):
        for diagonal_right in (2, 4, 6, 8):
            for off_diagonal in range(-4, 5):
                Gram = ((diagonal_left, off_diagonal),
                        (off_diagonal, diagonal_right))
                if diagonal_left * diagonal_right - off_diagonal ** 2 <= 0:
                    continue
                rows.append(lattice_record(Gram))
    return tuple(rows)


DUALITY_SOURCES = (
    {
        "source": "even integral lattice L",
        "residual_group": "L^dual/L",
        "extra_structure": "canonical nondegenerate discriminant bilinear and quadratic form",
        "self_duality": "canonical after the lattice pairing is supplied",
        "preferred_element": False,
    },
    {
        "source": "integral ETP chain complex",
        "residual_group": "torsion H2 or Bockstein target H1[N]",
        "extra_structure": "coefficient exact sequence and connecting map",
        "self_duality": "not supplied by a generic chain complex",
        "preferred_element": False,
    },
    {
        "source": "rank-one X_A pinch difference torsor",
        "residual_group": "cyclic Q_A^pinch",
        "extra_structure": "affine envelope and relative additive order",
        "self_duality": "a cyclic coordinate gives a presentation pairing, not yet an absolute topological choice",
        "preferred_element": False,
    },
)


def selected_controls(rows):
    by_signature = {}
    for row in rows:
        by_signature.setdefault(tuple(row["Smith_torsion_invariants"]), []).append(row)
    different_forms = []
    for signature, family in by_signature.items():
        histograms = {}
        for row in family:
            histogram = tuple(sorted(row["q_histogram"].items()))
            histograms.setdefault(histogram, row)
        if len(histograms) > 1:
            witnesses = sorted(histograms.values(), key=lambda row: row["Gram"])
            different_forms.append({
                "Smith_torsion_invariants": signature,
                "left": witnesses[0],
                "right": witnesses[1],
                "q_histograms_differ": witnesses[0]["q_histogram"]
                != witnesses[1]["q_histogram"],
            })
    return {
        "first_same_group_different_quadratic_form": min(
            different_forms,
            key=lambda row: (row["left"]["determinant"], row["left"]["Gram"],
                             row["right"]["Gram"]),
        ),
        "unimodular": tuple(row for row in rows if row["determinant"] == 1),
        "largest_discriminant": max(rows, key=lambda row: row["determinant"]),
    }


def evidence_payload():
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        if expected != "TO_BE_PINNED" and actual != expected:
            raise AssertionError(f"Work 646 source pin changed: {path}")
    rows = lattice_records()
    controls = selected_controls(rows)
    checks = (
        len(DUALITY_SOURCES) == 3,
        all(row["group_order"] == row["determinant"] for row in rows),
        all(row["pairing_perfect"] for row in rows),
        all(row["q_well_defined"] for row in rows),
        all(row["polarization_exact"] for row in rows),
        all(sum(row["q_histogram"].values()) == row["determinant"]
            for row in rows),
        controls["first_same_group_different_quadratic_form"]
        ["q_histograms_differ"],
        all(row["group_order"] == 1 for row in controls["unimodular"]),
        not any(row["preferred_element"] for row in DUALITY_SOURCES),
        DUALITY_SOURCES[0]["self_duality"].startswith("canonical"),
        "not supplied" in DUALITY_SOURCES[1]["self_duality"],
        "not yet" in DUALITY_SOURCES[2]["self_duality"],
    )
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": SOURCE_PINS,
        "external_references": EXTERNAL_REFERENCES,
        "grammar": {
            "rank": 2,
            "even_diagonal_entries": [2, 4, 6, 8],
            "off_diagonal_entries": [-4, 4],
            "condition": "positive definite",
            "candidate": None,
            "score": None,
            "target_property": None,
        },
        "duality_sources": DUALITY_SOURCES,
        "lattice_records": rows,
        "selected_controls": controls,
        "summary": {
            "lattices": len(rows),
            "discriminant_elements": sum(row["group_order"] for row in rows),
            "abstract_group_signatures": len({
                tuple(row["Smith_torsion_invariants"]) for row in rows
            }),
            "quadratic_histograms": len({
                (tuple(row["Smith_torsion_invariants"]),
                 tuple(sorted(row["q_histogram"].items()))) for row in rows
            }),
        },
        "theorem": {
            "discriminant_group": "A_L=L^dual/L has order |det G| and Smith invariants from coker G",
            "perfect_pairing": "b(x,y)=x^T G^-1 y mod Z identifies A_L with its Pontryagin dual",
            "quadratic_refinement": "for even L, q(x)=x^T G^-1 x mod 2Z is well defined and polarizes to 2b",
            "nonreflection": "the abstract finite group does not determine its discriminant quadratic form",
            "duality_boundary": "ETP torsion and X_A pinch groups do not acquire this self-pairing merely from an abstract group isomorphism",
        },
        "check_count": len(checks),
        "passed": sum(bool(check) for check in checks),
        "failures": sum(not check for check in checks),
        "checks": checks,
    }
    payload["archive_digest"] = digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode()


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    lattices: int
    discriminant_elements: int
    abstract_group_signatures: int
    quadratic_histograms: int
    perfect_pairings: int
    same_group_different_form: bool
    lattice_self_duality_intrinsic: bool
    generic_ETP_self_duality_claimed: bool
    absolute_XA_self_duality_claimed: bool
    preferred_character_claimed: bool
    check_count: int
    passed: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    summary = payload["summary"]
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        archive_path=ARCHIVE_PATH,
        archive_sha256=hashlib.sha256(raw).hexdigest(),
        lattices=summary["lattices"],
        discriminant_elements=summary["discriminant_elements"],
        abstract_group_signatures=summary["abstract_group_signatures"],
        quadratic_histograms=summary["quadratic_histograms"],
        perfect_pairings=sum(row["pairing_perfect"]
                             for row in payload["lattice_records"]),
        same_group_different_form=payload["selected_controls"]
        ["first_same_group_different_quadratic_form"]["q_histograms_differ"],
        lattice_self_duality_intrinsic=True,
        generic_ETP_self_duality_claimed=False,
        absolute_XA_self_duality_claimed=False,
        preferred_character_claimed=False,
        check_count=payload["check_count"],
        passed=payload["passed"],
        failures=payload["failures"] + int(not committed),
        conclusion=(
            "even-integral-lattices-supply-a-perfect-discriminant-self-"
            "duality-and-quadratic-refinement-while-an-abstract-torsion-"
            "group-does-not-determine-that-form-and-neither-generic-ETP-"
            "torsion-nor-XA-pinch-residues-inherit-it-without-source-data"
        ),
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.lattices > 0,
        report.discriminant_elements >= report.lattices,
        report.abstract_group_signatures > 1,
        report.quadratic_histograms > report.abstract_group_signatures,
        report.perfect_pairings == report.lattices,
        report.same_group_different_form,
        report.lattice_self_duality_intrinsic,
        not report.generic_ETP_self_duality_claimed,
        not report.absolute_XA_self_duality_claimed,
        not report.preferred_character_claimed,
        report.check_count == report.passed == 12,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 646 discriminant duality")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
