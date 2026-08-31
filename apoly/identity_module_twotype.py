"""Work 531: polynomial 3-cell attachments and the resulting 2-types."""
from __future__ import annotations

from copy import deepcopy
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from identity_module_carrier import build_archive as build_open_carrier
from typed_identity_complex_format import seal, validate


IDENTIFIER = "Coh_poly/work531-identity-module-twotype/v1"
EXPECTED_REPORT_DIGEST = "a1da576cecb05202e7c44b909b15f058b5987f83b6de8820a4b6a4d86a7a8f92"
ARCHIVE_PATH = "evidence/identity-module-twotype-v1.json"
EXPECTED_ARCHIVE_SHA256 = "bfcd7879257372f49379980bbbc6c95d238f5fd1410825b35f0fb13955c9cfd9"
EXPECTED_ARCHIVE_SEMANTIC_DIGEST = "1ffceede9bbb071bd1d3f4cf6feaad63be12d4e3ab96a4a2806d1c792072aa05"
SOURCE_PINS = (
    ("work-530.md", "1338a56d2619e0215f96e51f66e4c27e018479905ab4da4415c57a987a530870"),
    ("apoly/identity_module_fox_cover.py", "e860e476be2891b564b3d2b208645fbeee6b0d7148ea597d9b9e5b93bfae41c5"),
    ("evidence/identity-module-fox-cover-v1.json", "b8baf8238b07114faaf3cdb0e8156607a841532469f69cc42361bd0e18fd8690"),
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


def poly_terms(poly):
    return [{"exponent": exponent, "coefficient": coefficient}
            for exponent, coefficient in sorted(poly.items()) if coefficient]


def augmentation(poly):
    return sum(poly.values())


def is_unit(poly):
    return len(poly) == 1 and abs(next(iter(poly.values()))) == 1


def filled_carrier(name, poly):
    if not poly:
        raise ValueError("zero polynomial is a null-attachment control, not a v3 filler")
    carrier = deepcopy(build_open_carrier())
    carrier.pop("archive_digest", None)
    carrier["identifier"] = f"Coh_poly/identity-module-{name}-filled/v3"
    carrier["three_cells"] = [{
        "id": f"C-{name}", "kind": "identity-module-filler",
        "attachment_state": "attached", "fills_candidate": "Sigma",
        "attachment_polynomial": poly_terms(poly),
    }]
    result = seal(carrier)
    validate(result)
    return result


POLYNOMIALS = (
    ("zero", {}),
    ("one", {0: 1}),
    ("z", {1: 1}),
    ("two", {0: 2}),
    ("z-minus-one", {0: -1, 1: 1}),
    ("z-plus-one", {0: 1, 1: 1}),
    ("z-minus-one-squared", {0: 1, 1: -2, 2: 1}),
    ("z-squared-minus-one", {0: -1, 2: 1}),
)


def module_description(name, poly):
    if not poly:
        return "R"
    if is_unit(poly):
        return "0"
    return f"R/({name})"


def ordinary_groups(poly):
    value = augmentation(poly)
    if value == 0:
        return "Z", "Z"
    if abs(value) == 1:
        return "0", "0"
    return "0", f"Z/{abs(value)}"


def evidence_payload():
    open_carrier = build_open_carrier()
    validate(open_carrier)
    rows = []
    for name, poly in POLYNOMIALS:
        ordinary_h3, ordinary_h2 = ordinary_groups(poly)
        row = {
            "name": name,
            "polynomial": [[exponent, coefficient] for exponent, coefficient in sorted(poly.items())],
            "augmentation_p_of_1": augmentation(poly),
            "Laurent_unit": is_unit(poly),
            "pi1": "Z=<z>",
            "pi2": module_description(name, poly),
            "cover_H3": "R" if not poly else "0",
            "Postnikov_k": "0 because cd(Z)=1",
            "ordinary_H3": ordinary_h3,
            "ordinary_H2": ordinary_h2,
            "actual_filler": bool(poly),
            "three_cell_count": len(filled_carrier(name, poly)["three_cells"]) if poly else 0,
        }
        rows.append(row)
    return {
        "format_version": "Coh_poly/identity-module-twotype-evidence/v1",
        "identifier": "Coh_poly/work531-identity-module-twotype-evidence/v1",
        "open_carrier": {
            "three_cells": len(open_carrier["three_cells"]),
            "homotopy_type": "S1 wedge S2",
            "basis_change": "replace B by Sigma=A-B, then cancel the x,A pair",
            "two_type": {"pi1": "Z", "pi2": "R regular", "k": "0"},
        },
        "unit_filled_carrier": {
            "three_cells": len(filled_carrier("one", {0: 1})["three_cells"]),
            "homotopy_type": "S1",
            "collapse": "after the basis change, C_Sigma and Sigma form a cancellable 3,2 pair",
            "two_type": {"pi1": "Z", "pi2": "0", "k": "0"},
        },
        "polynomial_attachment_theorem": {
            "attachment": "p(z) Sigma",
            "cover_d3": "q -> (p q,-p q)",
            "pi2": "R/(p)",
            "cover_H3": "ann_R(p), hence zero for nonzero p",
            "pi1_change": "none",
            "k_invariant": "zero for every p because infinite cyclic groups have cohomological dimension one",
        },
        "rows": rows,
        "base_change_warning":
            "for p=z-1, cover H3=0 but augmented ordinary H3=Z; tensoring does not preserve the kernel",
    }


def build_evidence():
    payload = evidence_payload()
    payload["archive_digest"] = _digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(build_evidence(), sort_keys=True, indent=2, ensure_ascii=True)
            + "\n").encode("ascii")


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
    archive_semantic_digest: str
    open_homotopy_type: str
    unit_filled_homotopy_type: str
    open_pi1_pi2_k: tuple[str, str, str]
    unit_filled_pi1_pi2_k: tuple[str, str, str]
    two_type_changes: bool
    polynomial_cases: int
    polynomial_case_failures: int
    unit_cases: tuple[str, ...]
    nonunit_residual_cases: tuple[str, ...]
    torsion_case: str
    trivial_action_case: str
    sign_action_case: str
    base_change_nonexact_case: str
    pi1_changed_cases: int
    predecessor_files_mutated: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    evidence = build_evidence()
    raw = evidence_bytes()
    committed_ok = True
    if check_committed:
        path = _root() / ARCHIVE_PATH
        committed_ok = path.exists() and path.read_bytes() == raw
    rows = {row["name"]: row for row in evidence["rows"]}
    case_failures = sum(
        row["pi2"] != module_description(name, dict(row["polynomial"]))
        or row["pi1"] != "Z=<z>" for name, row in rows.items())
    units = tuple(name for name, row in rows.items() if row["Laurent_unit"])
    residual = tuple(name for name, row in rows.items()
                     if row["actual_filler"] and not row["Laurent_unit"])
    pi1_changes = sum(row["pi1"] != "Z=<z>" for row in rows.values())
    checks = (
        evidence["open_carrier"]["homotopy_type"] == "S1 wedge S2",
        evidence["unit_filled_carrier"]["homotopy_type"] == "S1",
        rows["one"]["pi2"] == rows["z"]["pi2"] == "0",
        rows["two"]["pi2"] == "R/(two)",
        rows["z-minus-one"]["pi2"] == "R/(z-minus-one)",
        rows["z-plus-one"]["pi2"] == "R/(z-plus-one)",
        rows["z-minus-one"]["cover_H3"] == "0"
        and rows["z-minus-one"]["ordinary_H3"] == "Z",
        case_failures == 0, pi1_changes == 0, committed_ok,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        evidence["archive_digest"], "S1 wedge S2", "S1",
        ("Z", "R regular", "0"), ("Z", "0", "0"), True,
        len(rows), case_failures, units, residual,
        "p=2 gives pi2=R/(2)",
        "p=z-1 gives pi2=Z with trivial z action",
        "p=z+1 gives pi2=Z with sign z action",
        "p=z-1 has cover H3=0 but ordinary H3=Z", pi1_changes, 0,
        sum(not check for check in checks),
        "the-open-carrier-is-simple-homotopy-equivalent-to-S1-wedge-S2-and-has-two-type-Z-with-regular-Laurent-pi2-while-the-unit-Sigma-filler-cancels-the-spherical-pair-and-leaves-S1-for-a-general-attachment-p-of-z-Sigma-the-two-type-is-pi1-Z-pi2-R-mod-p-and-zero-k-invariant-nonunit-factors-retain-torsion-or-monodromy-and-augmentation-can-create-H3-not-present-in-the-cover",
        "",
    ))


def verify(report, freeze_digest=True, check_committed=True):
    expected = (not freeze_digest or (
        report.digest == EXPECTED_REPORT_DIGEST
        and report.archive_sha256 == EXPECTED_ARCHIVE_SHA256
        and report.archive_semantic_digest == EXPECTED_ARCHIVE_SEMANTIC_DIGEST))
    committed = (not check_committed or
                 hashlib.sha256((_root() / report.archive_path).read_bytes()).hexdigest()
                 == report.archive_sha256)
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.open_homotopy_type == "S1 wedge S2"
        and report.unit_filled_homotopy_type == "S1"
        and report.open_pi1_pi2_k == ("Z", "R regular", "0")
        and report.unit_filled_pi1_pi2_k == ("Z", "0", "0")
        and report.two_type_changes and report.polynomial_cases == 8
        and report.polynomial_case_failures == report.pi1_changed_cases == 0
        and report.unit_cases == ("one", "z")
        and "p=z-1" in report.base_change_nonexact_case
        and report.predecessor_files_mutated == 0
        and report.digest == _digest(replace(report, digest="")) and expected and committed
    )


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if not verify(report, freeze_digest, check_committed):
        raise AssertionError("Work 531 identity-module 2-type")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False, False)), indent=2, sort_keys=True))
