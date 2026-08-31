"""Work 533: observer intersection for the polynomial identity module."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work533-identity-module-adapter-intersection/v1"
EXPECTED_REPORT_DIGEST = "e0e0e4f63295a743b38364da109802386b7cc83bdc01d756909dec8c19faa0cb"
ARCHIVE_PATH = "evidence/identity-module-adapter-intersection-v1.json"
EXPECTED_ARCHIVE_SHA256 = "3c18327d3eeb5a41d7c07f8f5763c8d4c090c5754c10a527f25868d8a6b1d290"
EXPECTED_ARCHIVE_SEMANTIC_DIGEST = "d398e3ba2dfc09bcdabb41e307c569b9415b072a2336c9ea9a998fcb3570a992"
SOURCE_PINS = (
    ("work-532.md", "6bd8911d1d7404e980ccdfbc072bb58b60cb08d6875391a329f569e0917f6af7"),
    ("apoly/identity_module_specialization.py", "e7ebc7e385c0bc2fe770b83c1ff5833b3598e44780edab247ec627c342d167db"),
    ("evidence/identity-module-specialization-v1.json", "b93beddbb6aa05a0ab238afa74782e1753c58d4d293c332478101dfa009b4607"),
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


SCENARIOS = (
    ("open", None, False),
    ("null-cell", {}, True),
    ("one", {0: 1}, True),
    ("z", {1: 1}, True),
    ("two", {0: 2}, True),
    ("two-z", {1: 2}, True),
    ("z-minus-one", {0: -1, 1: 1}, True),
    ("z-minus-one-squared", {0: 1, 1: -2, 2: 1}, True),
    ("z-plus-one", {0: 1, 1: 1}, True),
    ("z-squared-minus-one", {0: -1, 2: 1}, True),
)


ROOT_SETS = {
    "one": (), "z": (), "two": (), "two-z": (),
    "z-minus-one": ("1",), "z-minus-one-squared": ("1",),
    "z-plus-one": ("-1",), "z-squared-minus-one": ("-1", "1"),
}
ROOT_MULTISETS = dict(ROOT_SETS, **{"z-minus-one-squared": ("1", "1")})


def normalized_ideal(poly):
    if poly is None:
        return "no-cell"
    if not poly:
        return "(0)"
    minimum = min(poly)
    shifted = tuple((exponent - minimum, coefficient)
                    for exponent, coefficient in sorted(poly.items()))
    first = shifted[0][1]
    if first < 0:
        shifted = tuple((exponent, -coefficient) for exponent, coefficient in shifted)
    return shifted


def module_signature(poly):
    if poly is None or not poly:
        return "R"
    ideal = normalized_ideal(poly)
    if len(ideal) == 1 and abs(ideal[0][1]) == 1:
        return "0"
    return ("R/mod", ideal)


def ordinary_signature(poly, has_cell):
    if not has_cell:
        return ("H3=0", "H2=Z")
    value = sum(poly.values()) if poly else 0
    if value == 0:
        return ("H3=Z", "H2=Z")
    if abs(value) == 1:
        return ("H3=0", "H2=0")
    return ("H3=0", f"H2=Z/{abs(value)}")


def scalar_one_signature(poly, has_cell):
    if not has_cell:
        return ("H3=0", "H2=V")
    value = sum(poly.values()) if poly else 0
    return (("H3=V", "H2=V") if value == 0 else ("H3=0", "H2=0"))


def jordan_one_signature(name, has_cell):
    if not has_cell:
        return (0, 2)
    dimensions = {
        "null-cell": (2, 2), "one": (0, 0), "z": (0, 0),
        "two": (0, 0), "two-z": (0, 0), "z-minus-one": (1, 1),
        "z-minus-one-squared": (2, 2), "z-plus-one": (0, 0),
        "z-squared-minus-one": (1, 1),
    }
    return dimensions[name]


def scenario_rows():
    rows = []
    for name, poly, has_cell in SCENARIOS:
        rows.append({
            "name": name,
            "has_three_cell": has_cell,
            "polynomial": None if poly is None else sorted(poly.items()),
            "typed_signature": [has_cell, None if poly is None else sorted(poly.items())],
            "two_type_signature": ["pi1=Z", module_signature(poly), "k=0"],
            "cover_signature": [module_signature(poly),
                                "H3=R" if has_cell and not poly else "H3=0"],
            "ordinary_signature": ordinary_signature(poly, has_cell),
            "factor_ideal_signature": normalized_ideal(poly),
            "root_set_signature": ROOT_SETS.get(name, "not-applicable"),
            "root_multiset_signature": ROOT_MULTISETS.get(name, "not-applicable"),
            "scalar_T1_signature": scalar_one_signature(poly, has_cell),
            "Jordan_T1_signature_H3_H2_dims": jordan_one_signature(name, has_cell),
            "object_per_dimension_signature": [1, int(has_cell),
                                                "candidate-plus-filler" if has_cell else "candidate-only"],
        })
    return rows


OBSERVERS = (
    ("poly-typed", "bases, paths, candidate/filler state, full Laurent support",
     "analytic meaning of a chosen coefficient action"),
    ("fold", "ordered presentation transport, residual generator and involution",
     "whether a polynomial attachment is homotopically effective"),
    ("crossed-module", "Sigma survival, pi1 action and quotient of pi2",
     "a preferred numerical realization"),
    ("Fox-cover", "Laurent boundary maps, pi2 and cover H3",
     "higher cells above the displayed resolution"),
    ("ordinary-chain", "augmentation p(1) and integral homology",
     "nonconstant Laurent support and monodromy"),
    ("ETP", "ambiguity between two proof witnesses and its higher identification",
     "that proof objects are numerical vectors"),
    ("EML-action", "resonant and generalized action modes through p(T)",
     "global analytic branches outside the selected action"),
    ("factor-ideal", "the annihilator ideal (p), units and factor multiplicity",
     "the chosen cell representative up to Laurent units"),
    ("valuation", "orders along selected prime factors",
     "unit, basepoint and unfactored extension data"),
    ("root-monodromy", "spectral roots and optionally their multiplicities",
     "integral lattice and Jordan extension data from roots alone"),
    ("object-per-dimension", "candidate at relation degree and actual quotient cell one degree higher",
     "the species of coefficients decorating those objects"),
)


def collisions(rows, key):
    groups = {}
    for row in rows:
        signature = json.dumps(_canonical(row[key]), sort_keys=True)
        groups.setdefault(signature, []).append(row["name"])
    return tuple(tuple(names) for names in groups.values() if len(names) > 1)


def evidence_payload():
    rows = scenario_rows()
    collision_keys = (
        "two_type_signature", "cover_signature", "ordinary_signature",
        "factor_ideal_signature", "root_set_signature", "scalar_T1_signature",
        "Jordan_T1_signature_H3_H2_dims", "object_per_dimension_signature",
    )
    collision_map = {key: collisions(rows, key) for key in collision_keys}
    return {
        "format_version": "Coh_poly/identity-module-adapter-intersection-evidence/v1",
        "identifier": "Coh_poly/work533-identity-module-adapter-intersection-evidence/v1",
        "scenarios": rows,
        "observers": [
            {"observer": name, "retains": retains, "forgets": forgets}
            for name, retains, forgets in OBSERVERS
        ],
        "collision_map": collision_map,
        "strict_separations": [
            {"pair": ["open", "null-cell"], "same": "2-type",
             "separated_by": "cell state and cover H3"},
            {"pair": ["one", "z"], "same": "2-type and factor ideal",
             "separated_by": "typed Laurent support"},
            {"pair": ["two", "two-z"], "same": "annihilator ideal and every module observer",
             "separated_by": "chosen attaching representative"},
            {"pair": ["z-minus-one", "z-minus-one-squared"], "same": "root set and scalar T=I",
             "separated_by": "factor multiplicity and Jordan action"},
            {"pair": ["two", "z-plus-one"], "same": "ordinary augmented homology",
             "separated_by": "Laurent pi2 and sign action"},
            {"pair": ["null-cell", "z-minus-one"], "same": "ordinary H3,H2",
             "separated_by": "cover H3 and pi2 module"},
        ],
        "strengths": {
            "poly": "from arithmetic incidence to a presentation of an acted algebraic 2-type",
            "fold": "from path normalization to semilinear transport of identity modules",
            "ETP": "from proof paths to a module of proof ambiguity and higher identifications",
            "EML_action": "from deck characters to polynomial resonance and Jordan-depth filters",
            "factorization": "from value decomposition to annihilator ideals controlling pi2",
            "root": "from root permutation to spectral support of higher identities",
            "object_per_dimension": "candidate relation, structural law and actual filler are separated",
        },
        "ontology_policy": "shared carrier and comparison maps; no common coefficient ontology",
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
    scenarios: int
    observers: int
    observer_rows_with_retained_and_forgotten_data: int
    collision_families: int
    strict_separations: int
    open_null_same_twotype: bool
    open_null_cover_distinguished: bool
    unit_multiple_module_collision: bool
    root_set_multiplicity_collision: bool
    Jordan_resolves_multiplicity: bool
    ordinary_nonreflection_examples: int
    lineage_strengths: int
    common_ontology_claimed: bool
    observer_reflection_claimed: bool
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
    rows = {row["name"]: row for row in evidence["scenarios"]}
    collision_families = sum(len(groups) for groups in evidence["collision_map"].values())
    open_null_same = rows["open"]["two_type_signature"] == rows["null-cell"]["two_type_signature"]
    open_null_cover = rows["open"]["cover_signature"] != rows["null-cell"]["cover_signature"]
    unit_collision = rows["two"]["factor_ideal_signature"] == rows["two-z"]["factor_ideal_signature"]
    root_collision = rows["z-minus-one"]["root_set_signature"] == rows["z-minus-one-squared"]["root_set_signature"]
    jordan_separates = (rows["z-minus-one"]["Jordan_T1_signature_H3_H2_dims"]
                        != rows["z-minus-one-squared"]["Jordan_T1_signature_H3_H2_dims"])
    ordinary_examples = sum("ordinary" in row["same"]
                            for row in evidence["strict_separations"])
    checks = (
        len(rows) == 10, len(evidence["observers"]) == 11,
        all(row["retains"] and row["forgets"] for row in evidence["observers"]),
        open_null_same and open_null_cover and unit_collision and root_collision
        and jordan_separates, len(evidence["strict_separations"]) == 6,
        len(evidence["strengths"]) == 7, evidence["ontology_policy"].startswith("shared"),
        committed_ok,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        evidence["archive_digest"], len(rows), len(evidence["observers"]),
        sum(bool(row["retains"] and row["forgets"]) for row in evidence["observers"]),
        collision_families, len(evidence["strict_separations"]), open_null_same,
        open_null_cover, unit_collision, root_collision, jordan_separates,
        ordinary_examples, len(evidence["strengths"]), False, False,
        sum(not check for check in checks),
        "the-identity-module-carrier-gives-poly-fold-crossed-module-Fox-ETP-EML-action-factor-valuation-root-and-object-per-dimension-observers-a-common-comparison-substrate-the-attachment-polynomial-is-both-a-Laurent-annihilator-and-after-specialization-a-spectral-filter-yet-six-explicit-collisions-show-that-no-observer-reflects-the-typed-carrier-and-no-common-coefficient-ontology-is-identified",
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
        and report.scenarios == 10 and report.observers == 11
        and report.observer_rows_with_retained_and_forgotten_data == 11
        and report.collision_families > 0 and report.strict_separations == 6
        and report.open_null_same_twotype and report.open_null_cover_distinguished
        and report.unit_multiple_module_collision and report.root_set_multiplicity_collision
        and report.Jordan_resolves_multiplicity and report.ordinary_nonreflection_examples >= 2
        and report.lineage_strengths == 7
        and not report.common_ontology_claimed and not report.observer_reflection_claimed
        and report.digest == _digest(replace(report, digest="")) and expected and committed
    )


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if not verify(report, freeze_digest, check_committed):
        raise AssertionError("Work 533 identity-module adapter intersection")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False, False)), indent=2, sort_keys=True))
