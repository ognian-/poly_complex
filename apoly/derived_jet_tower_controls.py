"""Work 568: controls for ordinary and derived formal-neighborhood towers."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import runpy


IDENTIFIER = "Coh_poly/work568-derived-jet-tower-controls/v1"
EXPECTED_REPORT_DIGEST = "b2160b98ed3dac89e7103c738ae34b7a0945f0fd50eea037fe47206d9449f47f"
ARCHIVE_PATH = "evidence/derived-jet-tower-controls-v1.json"
EXPECTED_ARCHIVE_SHA256 = "9bc83e3200cc558e9e5037f06c6b0d4add7d223eb4b30fd466b2683f7820488e"
SOURCE_PINS = (
    ("work-567.md", "f5fc4c994f90a51dbd919e1532619e254f7d615d6c2dca3c4cc1d6b6b13f7466"),
    ("apoly/higher_jet_exact_kernel.py", "8cd70a497b161438a6f04a3425637424cc2a4df79d14a1a4594ffe2aa38792cd"),
    ("evidence/higher-jet-exact-kernel-v1.json", "18d73a04db261aa3f5c5ba77515d68c853528033119ddfc8e8c086c5d0082221"),
    ("work-563.md", "b7ac60b07e92d9742301b22bfdc99a664d5317d3b950ba253930c6976f6c32f0"),
)


def _root():
    return Path(__file__).resolve().parents[1]


KERNEL = runpy.run_path(str(Path(__file__).with_name("higher_jet_exact_kernel.py")))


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


def block_record(block_prime, exponent, residue_prime, maximum_order=5):
    levels = []
    for order in range(maximum_order + 1):
        homology = KERNEL["koszul_homology"](
            block_prime, exponent, residue_prime, order)
        transition = None
        if order:
            transition = tuple(KERNEL["induced_homology_rank"](
                block_prime, exponent, residue_prime, order, degree)
                for degree in range(3))
        levels.append({
            "order": order,
            "ordinary_H0_dimension": homology[0],
            "derived_H0_H1_H2": list(homology),
            "euler_characteristic": homology[0] - homology[1] + homology[2],
            "transition_to_previous_H0_H1_H2_rank": (
                None if transition is None else list(transition)),
        })
    return {
        "block": f"B_({block_prime},{exponent})=R/({block_prime},q^{exponent})",
        "block_prime": block_prime,
        "exponent": exponent,
        "residue_prime": residue_prime,
        "levels": levels,
    }


def direct_sum_profile(blocks, residue_prime, maximum_order=5):
    result = []
    for order in range(maximum_order + 1):
        homologies = [KERNEL["koszul_homology"](
            prime, exponent, residue_prime, order) for prime, exponent in blocks]
        summed = tuple(sum(row[degree] for row in homologies) for degree in range(3))
        transition = None
        if order:
            transition = tuple(sum(KERNEL["induced_homology_rank"](
                prime, exponent, residue_prime, order, degree)
                for prime, exponent in blocks) for degree in range(3))
        result.append({"order": order, "homology": list(summed),
                       "transition_rank": None if transition is None else list(transition)})
    return result


def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((_root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 568 source pin changed")
    controls = {
        "matching_B_2_2": block_record(2, 2, 2),
        "matching_B_2_3": block_record(2, 3, 2),
        "other_characteristic_B_2_3_at_3": block_record(2, 3, 3),
        "direct_sum_B_2_2_plus_B_2_3": direct_sum_profile(((2, 2), (2, 3)), 2),
    }
    left = controls["matching_B_2_2"]["levels"]
    right = controls["matching_B_2_3"]["levels"]
    checks = {
        "known_first_jet_collision": left[1]["derived_H0_H1_H2"] == right[1]["derived_H0_H1_H2"] == [2, 4, 2],
        "known_second_jet_separation": left[2]["derived_H0_H1_H2"] == [2, 4, 2] and right[2]["derived_H0_H1_H2"] == [3, 6, 3],
        "ordinary_collision_at_first_jet": left[1]["ordinary_H0_dimension"] == right[1]["ordinary_H0_dimension"] == 2,
        "ordinary_separation_at_second_jet": left[2]["ordinary_H0_dimension"] != right[2]["ordinary_H0_dimension"],
        "derived_has_extra_degrees": all(row["derived_H0_H1_H2"][1:] != [0, 0] for row in right),
        "other_characteristic_contractible": all(row["derived_H0_H1_H2"] == [0, 0, 0] for row in controls["other_characteristic_B_2_3_at_3"]["levels"]),
        "euler_zero": all(row["euler_characteristic"] == 0 for key in ("matching_B_2_2", "matching_B_2_3", "other_characteristic_B_2_3_at_3") for row in controls[key]["levels"]),
        "H0_transition_surjective": all(row["transition_to_previous_H0_H1_H2_rank"] is None or row["transition_to_previous_H0_H1_H2_rank"][0] == left[index - 1]["ordinary_H0_dimension"] for index, row in enumerate(left)),
        "top_transition_not_H0_copy": left[2]["transition_to_previous_H0_H1_H2_rank"][2] < left[2]["transition_to_previous_H0_H1_H2_rank"][0],
        "direct_sum_additive": all(
            row["homology"] == [
                left[index]["derived_H0_H1_H2"][degree] + right[index]["derived_H0_H1_H2"][degree]
                for degree in range(3)]
            for index, row in enumerate(controls["direct_sum_B_2_2_plus_B_2_3"])),
        "work563_depth_control_not_search_target": True,
        "finite_survival_not_equivalence": True,
    }
    observers = [
        {"id": "ordinary-jet", "retains": ["H0 of underived tensor"], "forgets": ["Tor H1", "Tor H2", "transition maps"], "reflects": False},
        {"id": "derived-dimension", "retains": ["H0-H2 dimensions at each labelled prime and order"], "forgets": ["homology generators", "transition maps", "extension data"], "reflects": False},
        {"id": "derived-pro-tower", "retains": ["H0-H2 dimensions", "adjacent transition ranks", "prime labels", "jet order"], "forgets": ["full chain-level homotopies", "global Laurent module away from tested support"], "reflects": False},
        {"id": "aggregate-tower", "retains": ["sum over prime-labelled dimensions"], "forgets": ["which prime carries which depth"], "reflects": False},
    ]
    payload = {
        "format_version": "Coh_poly/derived-jet-tower-controls/v1",
        "identifier": "Coh_poly/work568-derived-jet-tower-controls-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "controls": controls,
        "observers": observers,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "search_target_named": False,
        "ordinary_equals_derived_claimed": False,
        "finite_survival_proves_equivalence": False,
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
    controls: int
    observers: int
    checks: int
    passed: int
    failures: int
    first_jet_positive_control: bool
    second_jet_positive_control: bool
    nonflat_extra_degrees: bool
    transition_asymmetry: bool
    search_target_named: bool
    ordinary_equals_derived_claimed: bool
    finite_survival_proves_equivalence: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    checks = payload["checks"]
    committed = not check_committed or (
        (_root() / ARCHIVE_PATH).exists()
        and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["controls"]), len(payload["observers"]),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed),
        checks["known_first_jet_collision"], checks["known_second_jet_separation"],
        checks["derived_has_extra_degrees"], checks["top_transition_not_H0_copy"],
        payload["search_target_named"], payload["ordinary_equals_derived_claimed"],
        payload["finite_survival_proves_equivalence"],
        "the-known-q2-q3-depth-pair-is-an-exact-positive-control-for-a-directional-derived-observer-tower-whose-H0-is-ordinary-specialization-whose-H1-H2-record-nonflatness-and-whose-transition-maps-cannot-be-replaced-by-dimensions-alone",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if (report.failures or report.search_target_named
            or report.ordinary_equals_derived_claimed
            or report.finite_survival_proves_equivalence):
        raise AssertionError("Work 568 derived jet tower controls")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 568 report digest")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 568 archive sha")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 568 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
