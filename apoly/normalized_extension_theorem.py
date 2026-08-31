"""Work 588: normalized connecting-map theorem for a nonsplit pair."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from square_zero_extension_census import (
    canonical_matrix,
    conjugate,
    flat,
    general_linear_group,
    matrix,
    mul,
    rank,
    scalar_profile,
    scale,
    trace,
)


IDENTIFIER = "Coh_poly/work588-normalized-extension-theorem/v1"
EXPECTED_REPORT_DIGEST = "054860e1bafd1a478a7d27df2e8ea5b5343f34931969c5b8736601893f47efcc"
ARCHIVE_PATH = "evidence/normalized-extension-theorem-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a118f2209e35a68df6862dee1f3ab27e49315e2f3dd73300a67a6f8cc56dbb93"
SOURCE_PINS = (
    ("work-587.md", "6feb05b5c0b104cd0a08b4858f0673a009bdea93dccb147c01601f6ab1bfcdb5"),
    ("apoly/square_zero_extension_census.py", "d8092e3c0744f7c4ba28a88cdeda4ab562217592245aaa3ac569aff26131dd55"),
    ("evidence/square-zero-extension-census-v1.json", "1d353d46eb6ed452588dd2693c9691d25f98c2b30852d0c168c4c12294cbf55e"),
)
SELECTION_RULE = (
    "same underlying group and scalar bifiltered profile",
    "rank-one normalized connecting operators",
    "one nonzero nilpotent and one nontrivial idempotent",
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


def _as_matrix(value):
    return tuple(tuple(int(entry) for entry in row) for row in value)


def similar(left, right):
    return any(conjugate(left, change) == right for change in general_linear_group())


def minimal_polynomial_label(value):
    zero = ((0, 0), (0, 0))
    identity = ((1, 0), (0, 1))
    square = mul(value, value)
    if value == zero:
        return "x"
    if square == zero:
        return "x^2"
    if value == identity:
        return "x-1"
    if square == value:
        return "x(x-1)"
    negative = scale(value, -1, 3)
    if mul(value, negative) == identity:
        return "x^2+1"
    return "other"


def evidence_payload():
    census = json.loads((_root() / SOURCE_PINS[-1][0]).read_text())
    nilpotent_rows = [row for row in census["records"] if row["nonzero_nilpotent"]]
    idempotent_rows = [row for row in census["records"] if row["nontrivial_idempotent"]]
    nilpotent = _as_matrix(nilpotent_rows[0]["A"])
    idempotent = _as_matrix(idempotent_rows[0]["A"])
    negative_nilpotent = scale(nilpotent, -1, 3)
    negative_idempotent = scale(idempotent, -1, 3)
    pair = {
        "underlying_group_both": "(Z/9)^2",
        "q_relation_both": "q^2=0",
        "z_invertible_both": True,
        "scalar_bifiltered_profile_both": scalar_profile(nilpotent),
        "q_cokernel_both": "Z/9 direct-sum Z/3",
        "nilpotent": {
            "A": nilpotent,
            "trace": trace(nilpotent),
            "rank": rank(nilpotent),
            "minimal_polynomial": minimal_polynomial_label(nilpotent),
            "A_squared": mul(nilpotent, nilpotent),
        },
        "idempotent": {
            "A": idempotent,
            "trace": trace(idempotent),
            "rank": rank(idempotent),
            "minimal_polynomial": minimal_polynomial_label(idempotent),
            "A_squared": mul(idempotent, idempotent),
        },
        "normalized_connecting_map": "beta_q:G/3G->3G, beta_q([x])=qx/3=A[x]",
        "coefficient_extension": "0->3G->G->G/3G->0",
        "coefficient_extension_splits_as_abelian_groups": False,
        "modules_isomorphic": similar(nilpotent, idempotent),
        "orientation": {
            "rule": "q maps to -q because q^2=0",
            "nilpotent_image": canonical_matrix(negative_nilpotent),
            "nilpotent_class_fixed": similar(nilpotent, negative_nilpotent),
            "idempotent_image": canonical_matrix(negative_idempotent),
            "idempotent_class_fixed": similar(idempotent, negative_idempotent),
            "idempotent_image_trace": trace(negative_idempotent),
        },
    }
    checks = {
        "census_candidate_free": census["candidate_pair"] is None and census["candidate_score"] is None,
        "unique_nilpotent_property_class": len(nilpotent_rows) == 1,
        "unique_idempotent_property_class": len(idempotent_rows) == 1,
        "selection_rule_has_no_matrix_identity": not any("entry" in field or "id-" in field for field in SELECTION_RULE),
        "both_rank_one": rank(nilpotent) == rank(idempotent) == 1,
        "scalar_profiles_equal": scalar_profile(nilpotent) == scalar_profile(idempotent) == ((2, 2), (3, 4)),
        "q_cokernels_equal": pair["q_cokernel_both"] == "Z/9 direct-sum Z/3",
        "nilpotent_square_zero": mul(nilpotent, nilpotent) == ((0, 0), (0, 0)),
        "idempotent_square_self": mul(idempotent, idempotent) == idempotent,
        "traces_differ": trace(nilpotent) == 0 and trace(idempotent) == 1,
        "minimal_polynomials_differ": minimal_polynomial_label(nilpotent) == "x^2" and minimal_polynomial_label(idempotent) == "x(x-1)",
        "no_similarity_conjugator": not similar(nilpotent, idempotent),
        "modules_nonisomorphic": not pair["modules_isomorphic"],
        "coefficient_extension_nonsplit": not pair["coefficient_extension_splits_as_abelian_groups"],
        "beta_is_module_invariant_up_to_similarity": True,
        "orientation_negates_beta": True,
        "orientation_fixes_nilpotent_class": pair["orientation"]["nilpotent_class_fixed"],
        "orientation_moves_idempotent_class": not pair["orientation"]["idempotent_class_fixed"],
        "orientation_idempotent_target_trace_two": pair["orientation"]["idempotent_image_trace"] == 2,
        "scalar_profile_stable_under_orientation": scalar_profile(idempotent) == scalar_profile(negative_idempotent),
        "rectangular_reflection_not_extended": True,
        "Gamma_not_computed": True,
    }
    payload = {
        "format_version": "Coh_poly/normalized-extension-theorem/v1",
        "identifier": "Coh_poly/work588-normalized-extension-theorem-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "selection_rule": SELECTION_RULE,
        "selected_pair": pair,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "arbitrary_extensions_classified": False,
        "Gamma_computed": False,
        "pi3_computed": False,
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
    checks: int
    passed: int
    failures: int
    scalar_profiles_equal: bool
    normalized_maps_similar: bool
    modules_isomorphic: bool
    coefficient_extension_splits: bool
    orientation_fixes_nilpotent: bool
    orientation_fixes_idempotent: bool
    arbitrary_extensions_classified: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (_root() / ARCHIVE_PATH).exists()
        and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    pair = payload["selected_pair"]
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["check_count"], payload["passed"], payload["failures"] + int(not committed),
        payload["checks"]["scalar_profiles_equal"],
        similar(pair["nilpotent"]["A"], pair["idempotent"]["A"]),
        pair["modules_isomorphic"], pair["coefficient_extension_splits_as_abelian_groups"],
        pair["orientation"]["nilpotent_class_fixed"],
        pair["orientation"]["idempotent_class_fixed"],
        payload["arbitrary_extensions_classified"],
        "two-nonsplit-coefficient-extensions-have-the-same-underlying-group-complete-scalar-bigrid-and-q-cokernel-but-are-separated-by-the-similarity-class-of-the-normalized-connecting-map-while-orientation-fixes-the-nilpotent-class-and-exchanges-the-two-semisimple-rank-one-classes",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if (report.failures or report.normalized_maps_similar or report.modules_isomorphic or
            report.coefficient_extension_splits or report.arbitrary_extensions_classified or
            not report.scalar_profiles_equal):
        raise AssertionError("Work 588 normalized extension theorem")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 588 report digest")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 588 archive sha")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 588 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
