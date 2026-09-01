"""Work 644: integral ETP fillers, coefficient Bocksteins, and UCT controls."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import product
from math import gcd
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work644-integral-ETP-bockstein/v1"
ARCHIVE_PATH = "evidence/integral-ETP-bockstein-v1.json"
EXPECTED_ARCHIVE_SHA256 = "fd37db76bfeeba73a0448f2d5237a3d5bd771779bfe021addf4297528f4abe9d"
EXPECTED_REPORT_DIGEST = "aea36d832dbba7660393f5f6740d7aa992ee5c13ec9a3a355e043b3b6b22f643"
SOURCE_PINS = (
    ("apoly/residual_groupoid_probe_grammar.py", "07f3d3a79a0cfd58c838c5b97323f3e7f81774920ded05e78d8e9e52fc67fe4d"),
    ("evidence/residual-groupoid-probe-grammar-v1.json", "759bad45182a94f78b2353cf19329ad0070e5b9fbbf5396bd1a1f00368d7d637"),
    ("work-643.md", "6c34cc20ce1b4a52ad289cd580def001097eb6e8a2b7229afa8e6ed09a41195c"),
)
EXTERNAL_REFERENCES = (
    "https://stacks.math.columbia.edu/tag/0F7N",
    "https://stacks.math.columbia.edu/tag/0CRB",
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


def gcd_all(values):
    answer = 0
    for value in values:
        answer = gcd(answer, abs(value))
    return answer


def integral_complexes():
    """All literal Z^(1 or 2) -> Z^2 -> Z in the frozen box."""
    rows = []
    values = range(-2, 3)
    for d2 in product(values, repeat=2):
        for rank_c3 in (1, 2):
            for flat in product(values, repeat=2 * rank_c3):
                columns = tuple(
                    (flat[2 * index], flat[2 * index + 1])
                    for index in range(rank_c3)
                )
                if any(d2[0] * col[0] + d2[1] * col[1]
                       for col in columns):
                    continue
                rows.append({
                    "d2": d2,
                    "d3_columns": columns,
                    "rank_C3": rank_c3,
                })
    return rows


def H1_data(d2):
    image_gcd = gcd_all(d2)
    if image_gcd == 0:
        return {"free_rank": 1, "torsion_invariants": (), "image_gcd": 0}
    return {
        "free_rank": 0,
        "torsion_invariants": (() if image_gcd == 1 else (image_gcd,)),
        "image_gcd": image_gcd,
    }


def H2_data(d2, columns):
    if d2 == (0, 0):
        entries = tuple(value for column in columns for value in column)
        entry_gcd = gcd_all(entries)
        determinants = tuple(
            columns[i][0] * columns[j][1]
            - columns[i][1] * columns[j][0]
            for i in range(len(columns)) for j in range(i + 1, len(columns))
        )
        determinant_gcd = gcd_all(determinants)
        if entry_gcd == 0:
            return {"free_rank": 2, "torsion_invariants": (), "image_rank": 0}
        if determinant_gcd == 0:
            torsion = () if entry_gcd == 1 else (entry_gcd,)
            return {"free_rank": 1, "torsion_invariants": torsion,
                    "image_rank": 1}
        second = determinant_gcd // entry_gcd
        torsion = tuple(value for value in (entry_gcd, second) if value > 1)
        return {"free_rank": 0, "torsion_invariants": torsion,
                "image_rank": 2}

    row_gcd = gcd_all(d2)
    primitive = (d2[1] // row_gcd, -d2[0] // row_gcd)
    multipliers = []
    for column in columns:
        if primitive[0]:
            assert column[0] % primitive[0] == 0
            multiplier = column[0] // primitive[0]
        else:
            assert primitive[1] and column[1] % primitive[1] == 0
            multiplier = column[1] // primitive[1]
        assert (primitive[0] * multiplier,
                primitive[1] * multiplier) == column
        multipliers.append(multiplier)
    image_gcd = gcd_all(multipliers)
    if image_gcd == 0:
        return {"free_rank": 1, "torsion_invariants": (), "image_rank": 0}
    return {
        "free_rank": 0,
        "torsion_invariants": (() if image_gcd == 1 else (image_gcd,)),
        "image_rank": 1,
    }


def tensor_Zmod_order(group, modulus):
    answer = modulus ** group["free_rank"]
    for invariant in group["torsion_invariants"]:
        answer *= gcd(invariant, modulus)
    return answer


def torsion_by_modulus_order(group, modulus):
    answer = 1
    for invariant in group["torsion_invariants"]:
        answer *= gcd(invariant, modulus)
    return answer


def boundary_subgroup(columns, modulus):
    subgroup = {(0, 0)}
    for column in columns:
        cyclic = {
            (coefficient * column[0] % modulus,
             coefficient * column[1] % modulus)
            for coefficient in range(modulus)
        }
        subgroup = {
            ((left[0] + right[0]) % modulus,
             (left[1] + right[1]) % modulus)
            for left in subgroup for right in cyclic
        }
    return tuple(sorted(subgroup))


def coefficient_record(complex_id, d2, columns, modulus, H1, H2):
    cycles = tuple(
        point for point in product(range(modulus), repeat=2)
        if (d2[0] * point[0] + d2[1] * point[1]) % modulus == 0
    )
    boundaries = boundary_subgroup(columns, modulus)
    assert set(boundaries) <= set(cycles)
    unseen = set(cycles)
    cosets = []
    while unseen:
        representative = min(unseen)
        coset = tuple(sorted({
            ((representative[0] + boundary[0]) % modulus,
             (representative[1] + boundary[1]) % modulus)
            for boundary in boundaries
        }))
        cosets.append(coset)
        unseen.difference_update(coset)

    H1_modulus = H1["image_gcd"]
    bockstein_values = []
    bockstein_well_defined = True
    for coset in cosets:
        values = set()
        for point in coset:
            boundary_value = d2[0] * point[0] + d2[1] * point[1]
            assert boundary_value % modulus == 0
            lifted = boundary_value // modulus
            values.add(0 if H1_modulus == 0 else lifted % H1_modulus)
        bockstein_well_defined &= len(values) == 1
        bockstein_values.append(min(values))

    image_order = len(set(bockstein_values))
    kernel_order = sum(value == 0 for value in bockstein_values)
    tensor_order = tensor_Zmod_order(H2, modulus)
    H1_torsion_order = torsion_by_modulus_order(H1, modulus)
    return {
        "complex_id": complex_id,
        "modulus": modulus,
        "cycles": len(cycles),
        "boundaries": len(boundaries),
        "H2_mod_order": len(cosets),
        "integral_H2_tensor_order": tensor_order,
        "H1_modulus_torsion_order": H1_torsion_order,
        "Bockstein_image_order": image_order,
        "Bockstein_kernel_order": kernel_order,
        "Ext1_Z_H1_Zmod_order": H1_torsion_order,
        "Bockstein_well_defined": bockstein_well_defined,
        "UCT_order_exact": len(cosets) == tensor_order * H1_torsion_order,
        "Bockstein_image_exact": image_order == H1_torsion_order,
        "Bockstein_kernel_exact": kernel_order == tensor_order,
    }


def panels():
    integral = []
    coefficients = []
    for complex_id, row in enumerate(integral_complexes()):
        H1 = H1_data(row["d2"])
        H2 = H2_data(row["d2"], row["d3_columns"])
        integral.append({
            "complex_id": complex_id,
            **row,
            "H1": H1,
            "H2": H2,
        })
        for modulus in range(2, 13):
            coefficients.append(coefficient_record(
                complex_id, row["d2"], row["d3_columns"], modulus, H1, H2,
            ))
    return integral, coefficients


def selected_controls(integral, coefficients):
    lookup = {
        (tuple(row["d2"]), tuple(tuple(col) for col in row["d3_columns"])):
        row for row in integral
    }
    bockstein_complex = lookup[((2, 0), ((0, 1),))]
    tensor_complex = lookup[((0, 0), ((2, 0),))]
    coefficient_lookup = {
        (row["complex_id"], row["modulus"]): row for row in coefficients
    }
    return {
        "pure_Bockstein": {
            "integral": bockstein_complex,
            "mod_2": coefficient_lookup[(bockstein_complex["complex_id"], 2)],
            "interpretation": "H2(Z)=0 but H2(Z/2)=Z/2 maps isomorphically to H1(Z)[2]",
        },
        "pure_tensor": {
            "integral": tensor_complex,
            "mod_2": coefficient_lookup[(tensor_complex["complex_id"], 2)],
            "interpretation": "the mod-two H2 is entirely the tensor image and the Bockstein vanishes",
        },
    }


def evidence_payload():
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        if actual != expected:
            raise AssertionError(f"Work 644 source pin changed: {path}")
    integral, coefficients = panels()
    controls = selected_controls(integral, coefficients)
    checks = (
        all(row["Bockstein_well_defined"] for row in coefficients),
        all(row["UCT_order_exact"] for row in coefficients),
        all(row["Bockstein_image_exact"] for row in coefficients),
        all(row["Bockstein_kernel_exact"] for row in coefficients),
        all(row["H2_mod_order"]
            == row["Bockstein_kernel_order"] * row["Bockstein_image_order"]
            for row in coefficients),
        controls["pure_Bockstein"]["integral"]["H2"]["free_rank"] == 0,
        controls["pure_Bockstein"]["integral"]["H2"]["torsion_invariants"] == (),
        controls["pure_Bockstein"]["mod_2"]["H2_mod_order"] == 2,
        controls["pure_Bockstein"]["mod_2"]["Bockstein_image_order"] == 2,
        controls["pure_tensor"]["mod_2"]["Bockstein_image_order"] == 1,
        controls["pure_tensor"]["mod_2"]["integral_H2_tensor_order"] == 4,
        any(row["H1_modulus_torsion_order"] > 1 for row in coefficients),
    )
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": SOURCE_PINS,
        "external_references": EXTERNAL_REFERENCES,
        "grammar": {
            "chain_shape": "Z^(1 or 2) -> Z^2 -> Z",
            "entry_alphabet": [-2, -1, 0, 1, 2],
            "coefficient_moduli": [2, 12],
            "condition": "d2 d3 = 0 over Z before base change",
            "candidate": None,
            "score": None,
            "target_property": None,
        },
        "integral_complexes": integral,
        "coefficient_records": coefficients,
        "selected_controls": controls,
        "summary": {
            "integral_complexes": len(integral),
            "coefficient_records": len(coefficients),
            "nonzero_Bockstein_records": sum(
                row["Bockstein_image_order"] > 1 for row in coefficients
            ),
            "torsion_H2_complexes": sum(
                bool(row["H2"]["torsion_invariants"]) for row in integral
            ),
        },
        "theorem": {
            "UCT_order": "|H2(C;Z/N)| = |H2(C;Z) tensor Z/N| |H1(C;Z)[N]|",
            "Bockstein": "beta([z])=[d z_tilde/N] and im beta = H1(C;Z)[N]",
            "kernel": "ker beta is the image of integral H2 tensor Z/N",
            "cyclic_Ext": "|Ext_Z^1(Z/g,Z/N)|=gcd(g,N), equal in order but not identified in variance with Tor",
            "typed_boundary": "ordinary-Z UCT does not identify the group-ring Ext defining Q_A^pinch",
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
    integral_complexes: int
    coefficient_records: int
    nonzero_Bockstein_records: int
    torsion_H2_complexes: int
    UCT_exact: bool
    Bockstein_exact: bool
    pure_Bockstein_control: bool
    pure_tensor_control: bool
    XA_group_ring_Ext_identified_with_Z_Ext: bool
    check_count: int
    passed: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    summary = payload["summary"]
    controls = payload["selected_controls"]
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        archive_path=ARCHIVE_PATH,
        archive_sha256=hashlib.sha256(raw).hexdigest(),
        integral_complexes=summary["integral_complexes"],
        coefficient_records=summary["coefficient_records"],
        nonzero_Bockstein_records=summary["nonzero_Bockstein_records"],
        torsion_H2_complexes=summary["torsion_H2_complexes"],
        UCT_exact=all(payload["checks"][index] for index in (1, 3, 4)),
        Bockstein_exact=all(payload["checks"][index] for index in (0, 2)),
        pure_Bockstein_control=(
            controls["pure_Bockstein"]["mod_2"]["Bockstein_image_order"] == 2
        ),
        pure_tensor_control=(
            controls["pure_tensor"]["mod_2"]["Bockstein_image_order"] == 1
        ),
        XA_group_ring_Ext_identified_with_Z_Ext=False,
        check_count=payload["check_count"],
        passed=payload["passed"],
        failures=payload["failures"] + int(not committed),
        conclusion=(
            "integral-ETP-filler-complexes-admit-an-exact-coefficient-UCT-"
            "whose-Bockstein-separates-integral-tensor-classes-from-torsion-"
            "born-mod-N-classes-and-supplies-a-real-Ext-adjacent-bridge-"
            "without-identifying-ordinary-Z-Ext-with-XA-group-ring-Ext"
        ),
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.integral_complexes > 0,
        report.coefficient_records == 11 * report.integral_complexes,
        report.nonzero_Bockstein_records > 0,
        report.torsion_H2_complexes > 0,
        report.UCT_exact,
        report.Bockstein_exact,
        report.pure_Bockstein_control,
        report.pure_tensor_control,
        not report.XA_group_ring_Ext_identified_with_Z_Ext,
        report.check_count == report.passed == 12,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 644 integral ETP Bockstein")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
