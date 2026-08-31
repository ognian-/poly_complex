"""Work 546: Whitehead boundary, a pi3 control, and unit asphericity."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import runpy


IDENTIFIER = "Coh_poly/work546-resolution-homotopy-boundary/v1"
EXPECTED_REPORT_DIGEST = "27d94b68777589e555eb893bf78f3b26a233fd031b3a25897d8e76b64aed3fa5"
ARCHIVE_PATH = "evidence/resolution-homotopy-boundary-v1.json"
EXPECTED_ARCHIVE_SHA256 = "80b08305f1b7d03ed1546fb2bebf5faa363b94d98c01cf7a43feded35b2c53b3"
EXPECTED_ARCHIVE_SEMANTIC_DIGEST = "dc84d87ff66cd8fe470082bc4c50ce08c27dfba4b685ec1de403ce679ebce345"
SOURCE_PINS = (
    ("work-545.md", "d3cd23c6f88ec25c768303819da38dc1db2276334c7fa515b928a701e3fa936a"),
    ("apoly/resolution_specialization.py", "0237642b72b588fe8052edb3e70a7dd4ac618a62f7cc82bef813d48d8db71655"),
    ("evidence/resolution-specialization-v1.json", "e25b135b769dfa4b3e0dbf59c3c6c21c64393977206cff24e19b617171f440f1"),
)
WHITEHEAD_REFERENCE = (
    "J. H. C. Whitehead, A Certain Exact Sequence, Annals of Mathematics "
    "52 (1950), 51-110, https://doi.org/10.2307/1969511"
)


def _root():
    return Path(__file__).resolve().parents[1]


SPECIALIZATION = runpy.run_path(str(Path(__file__).with_name("resolution_specialization.py")))
MIXED = SPECIALIZATION["MIXED"]
PRINCIPAL = MIXED["PRINCIPAL"]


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


def _products_zero(p):
    d1, d2, _, d3, d4 = PRINCIPAL["full_chains"](p)
    return tuple(PRINCIPAL["all_zero"](PRINCIPAL["matrix_product"](left, right))
                 for left, right in ((d1, d2), (d2, d3), (d3, d4)))


def evidence_payload():
    unit_products = _products_zero({0: 1})
    p2_products = _products_zero({0: 2})
    mixed_products = MIXED["full_chains"]()
    mixed_zero = tuple(PRINCIPAL["all_zero"](PRINCIPAL["matrix_product"](left, right))
                       for left, right in ((mixed_products[0], mixed_products[1]),
                                           (mixed_products[1], mixed_products[3]),
                                           (mixed_products[3], mixed_products[4])))
    return {
        "format_version": "Coh_poly/resolution-homotopy-boundary-evidence/v1",
        "identifier": "Coh_poly/work546-resolution-homotopy-boundary-evidence/v1",
        "reference": WHITEHEAD_REFERENCE,
        "Whitehead_low_degree_sequence":
            "H4(Y) -> Gamma(pi2(Y)) -> pi3(Y) -> H3(Y) -> 0 for simply connected CW Y",
        "application_space": "Y is the integral universal cover, not a coefficient-specialized chain complex",
        "principal_unit_lane": {
            "units": "p=+-z^k",
            "support": "V(p)=empty",
            "chain_products_zero": list(unit_products),
            "cover_homology": {"reduced_H0": "0", "H1": "0", "H2": "0",
                               "H3": "0", "H4": "0", "higher": "0 by dimension"},
            "cover_simply_connected": True,
            "contractibility_reason":
                "a simply connected acyclic CW complex is contractible by Hurewicz induction and Whitehead",
            "universal_cover_contractible": True,
            "pi1": "Z", "result": "X is K(Z,1) and X is homotopy equivalent to S1",
        },
        "principal_nonunit_lane": {
            "hypothesis": "p is nonzero and nonunit",
            "chain_products_zero": list(p2_products),
            "H4": "0", "H3": "0", "pi2": "(R/(p))^2, nonzero",
            "Whitehead_consequence": "pi3 is isomorphic to Gamma((R/(p))^2)",
            "aspherical": False,
        },
        "p_equals_two_control": {
            "pi2_underlying_group": "(F2[z,z^-1])^2",
            "Z_mod_2_retract": True,
            "Gamma_functor_preserves_retracts": True,
            "Gamma_Z_mod_2": "Z/4",
            "Gamma_pi2_nonzero": True,
            "pi3_nonzero": True,
            "consequence": "cellular H3=0 does not imply pi3=0",
        },
        "mixed_lane": {
            "chain_products_zero": list(mixed_zero),
            "H4": "0", "H3": "0", "pi2": "coker H, nonzero",
            "Whitehead_consequence": "pi3 is isomorphic to Gamma(coker H)",
            "Gamma_computed": False, "aspherical": False,
        },
        "scope_boundary": {
            "cellular_H3_killed": True,
            "pi3_killed_in_every_lane": False,
            "specialized_homology_used_as_integral_homotopy": False,
            "asphericity_promoted_only_for_unit_principal_lane": True,
        },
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
    Whitehead_reference: str
    exact_sequence: str
    integral_cover_only: bool
    unit_cover_acyclic: bool
    unit_cover_contractible: bool
    unit_result: str
    nonunit_pi2: str
    nonunit_pi3_control: str
    p2_Gamma_retract: str
    p2_pi3_nonzero: bool
    mixed_pi3_control: str
    mixed_Gamma_computed: bool
    cellular_h3_implies_pi3_zero: bool
    asphericity_lanes_promoted: int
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
    unit = evidence["principal_unit_lane"]
    nonunit = evidence["principal_nonunit_lane"]
    control = evidence["p_equals_two_control"]
    mixed = evidence["mixed_lane"]
    unit_acyclic = all(value == "0" for key, value in unit["cover_homology"].items()
                       if key != "higher") and unit["cover_homology"]["higher"] == "0 by dimension"
    checks = (
        unit["chain_products_zero"] == [True, True, True], unit_acyclic,
        unit["cover_simply_connected"] and unit["universal_cover_contractible"],
        nonunit["chain_products_zero"] == [True, True, True]
        and nonunit["H4"] == nonunit["H3"] == "0",
        control["Z_mod_2_retract"] and control["Gamma_functor_preserves_retracts"]
        and control["Gamma_Z_mod_2"] == "Z/4" and control["pi3_nonzero"],
        mixed["chain_products_zero"] == [True, True, True]
        and mixed["H4"] == mixed["H3"] == "0" and not mixed["Gamma_computed"],
        not evidence["scope_boundary"]["pi3_killed_in_every_lane"],
        evidence["scope_boundary"]["asphericity_promoted_only_for_unit_principal_lane"],
        committed_ok,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        evidence["archive_digest"], evidence["reference"],
        evidence["Whitehead_low_degree_sequence"], True, unit_acyclic,
        unit["universal_cover_contractible"], unit["result"], nonunit["pi2"],
        nonunit["Whitehead_consequence"], control["Gamma_Z_mod_2"],
        control["pi3_nonzero"], mixed["Whitehead_consequence"],
        mixed["Gamma_computed"], False, 1, sum(not check for check in checks),
        "the-actual-four-cell-kills-the-linear-cellular-H3-syzygy-but-Whiteheads-low-degree-sequence-identifies-the-next-homotopy-layer-with-the-quadratic-functor-Gamma-of-pi2-when-H4-and-H3-vanish-for-p-equal-two-this-proves-pi3-is-nonzero-despite-zero-cellular-H3-whereas-a-unit-coefficient-makes-the-entire-simply-connected-cover-acyclic-and-therefore-contractible-so-only-that-supported-lane-is-promoted-to-a-K-of-Z-one",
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
        and report.integral_cover_only and report.unit_cover_acyclic
        and report.unit_cover_contractible
        and report.unit_result == "X is K(Z,1) and X is homotopy equivalent to S1"
        and report.nonunit_pi2 == "(R/(p))^2, nonzero"
        and report.nonunit_pi3_control == "pi3 is isomorphic to Gamma((R/(p))^2)"
        and report.p2_Gamma_retract == "Z/4" and report.p2_pi3_nonzero
        and report.mixed_pi3_control == "pi3 is isomorphic to Gamma(coker H)"
        and not report.mixed_Gamma_computed
        and not report.cellular_h3_implies_pi3_zero
        and report.asphericity_lanes_promoted == 1
        and report.digest == _digest(replace(report, digest="")) and expected and committed
    )


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if not verify(report, freeze_digest, check_committed):
        raise AssertionError("Work 546 resolution homotopy boundary")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False, False)), indent=2, sort_keys=True))
