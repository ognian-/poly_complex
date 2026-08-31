"""Work 489: Higher-Incidence Holonomy Intersection charter.

The campaign constructs a new finite typed 2-complex with explicit attaching
words.  It never retrofits higher cells into the frozen Work2 graph.  A
single shared carrier is used to compare typed adapters only after ordinary,
twisted, and nested-fold gates validate independently.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json


IDENTIFIER = "Coh_poly/work489-higher-incidence-intersection-charter/v1"
EXPECTED_REPORT_DIGEST = "843971699003430741b0db22e2441060ad1fc897094f2febb9228e6038b6fd2c"
ROOT_COMMIT = "9e4e0ed2062490632b613c286513e3ac0eeeb43b"
SOURCE_PINS = (
    ("work-488.md", "e709df00b72cd1fb317122530d0717cf9ab69467276e5d5c948306a75d6ae89b"),
    ("theory-33.md", "3638b7b370db334a11b57c6356443f8ac6cc7a9497ee8a82896004e6fb63e194"),
    ("theorem-ledger-33.json", "72afe9dec007cb60fac1f62c4555c3a8d9be2bd2b12a61f81392374c57f1ffa3"),
    ("work2-twisted-descent-atlas.md", "3336bdec4e11e2982eda7955df0a0cba3253aa6b9cc48de8601006f87777b71d"),
    ("work-318.md", "2e32239621fb38ccddbce4016cf4f0e02cbb734d38093a742e2ae2ef62b6c963"),
    ("work-325.md", "9dd696c3e774c74dbe0774e80ca0669dfe5abbf6c2339f328ed60db501972c24"),
    ("apoly/hurwitz_fox_complex.py", "55843ddf4180d517cef001307c81ae7e67a969aab02e6f71c63f55d13f0d0cb7"),
)


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    payload = json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class Gate:
    name: str
    required_evidence: str
    forbidden_promotion: str


GATES = (
    Gate("new-carrier", "versioned vertices, oriented edges, based attaching words and provenance",
         "retrofit two-cells into Work2 from connector schema names"),
    Gate("ordinary-topology", "exact integral chain law, homology and presentation simplification",
         "infer pi1 or torsion from Betti numbers alone"),
    Gate("twisted-chain", "one frozen Fox convention with d1*d2=0 on every admitted representation",
         "mix left/right, path order, or action conventions"),
    Gate("nested-fold", "explicit componentwise contractions of declared choice/history whiskers",
         "collapse a cycle or identify disconnected roots"),
    Gate("holonomy", "tree gauge, cycle words, two-cell flatness and root fixed-point equations",
         "treat one zero section as trivial monodromy"),
    Gate("etp", "invertible proof transports and explicitly supplied relation cells",
         "turn directed repair edges into groupoid arrows"),
    Gate("eml-action", "integer deck/action periods satisfying every attaching relation",
         "identify exponentiated or scalar shadows with branch data"),
    Gate("factorization", "unit gauge, valuation and root-permutation representations",
         "infer monodromy from product or valuation alone"),
    Gate("intersection", "one theorem proved on the common carrier with typed forgetful maps",
         "publish a table of analogies as a common ontology"),
    Gate("attacks-review", "constructive counterfixtures and independent standard-library reconstruction",
         "publish before orientation, gauge, torsion, observer and coherence attacks"),
)


@dataclass(frozen=True, slots=True)
class CarrierRequirement:
    name: str
    realization: str


CARRIER_REQUIREMENTS = (
    CarrierRequirement("nested-fold", "seven vertices contract by four choice and one history edge to two roots"),
    CarrierRequirement("genuine-cycles", "four core loop generators survive tree contraction"),
    CarrierRequirement("killed-loop", "one based two-cell has attaching word k"),
    CarrierRequirement("free-commuting-sector", "one two-cell has attaching word [x,y]"),
    CarrierRequirement("torsion-sector", "one two-cell has attaching word t^2"),
    CarrierRequirement("disconnected-release", "one detached rooted tree remains a second component"),
    CarrierRequirement("missing-coherence-visible", "no three-cell is silently supplied"),
)


@dataclass(frozen=True, slots=True)
class WorkItem:
    number: int
    name: str
    scope: str


WORKS = tuple(WorkItem(*row) for row in (
    (489, "charter", "freeze carrier, gates, works and nonpromotion boundaries"),
    (490, "format", "canonical typed 2-complex archive and hostile validation"),
    (491, "carrier", "construct the shared nested-whisker carrier and ordinary topology"),
    (492, "twisted-fox", "twisted cellular boundaries, covariance and coefficient homology"),
    (493, "nested-holonomy", "prove tree-fold and higher-core separation"),
    (494, "etp", "instantiate proof transport and relation cells"),
    (495, "eml-action", "classify deck and action periods"),
    (496, "factor-poly", "instantiate factorization, permutation and incidence observers"),
    (497, "intersection", "prove the strongest common-carrier theorem or obstruction"),
    (498, "attacks", "attack all load-bearing hypotheses and retain reopening data"),
    (499, "clean-review", "independently reconstruct decisive results"),
    (500, "publication", "publish Theory/Ledger/Atlas 34 and capstone"),
))


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    root_commit: str
    source_pins: tuple[tuple[str, str], ...]
    gates: tuple[Gate, ...]
    carrier_requirements: tuple[CarrierRequirement, ...]
    works: tuple[WorkItem, ...]
    work2_cells_retrofitted: int
    common_coefficient_ontology_claimed: bool
    ordinary_homology_claimed_to_classify_pi1: bool
    missing_three_cells_inferred: int
    continuum_or_infinite_claims: int
    ontology_freezes_authorized: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    checks = (
        len(SOURCE_PINS) == 7,
        len(GATES) == 10 and len({row.name for row in GATES}) == 10,
        len(CARRIER_REQUIREMENTS) == 7,
        tuple(row.number for row in WORKS) == tuple(range(489, 501)),
        all(row.required_evidence and row.forbidden_promotion for row in GATES),
        all(row.realization for row in CARRIER_REQUIREMENTS),
    )
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT, SOURCE_PINS, GATES, CARRIER_REQUIREMENTS, WORKS,
        0, False, False, 0, 0, 0, sum(not check for check in checks),
        "twelve-works-construct-one-new-versioned-finite-two-complex-with-a-seven-to-three-to-two-nested-whisker-fold-and-core-presentation-k-x-y-t-relations-k-commutator-and-t-square-then-independently-test-ordinary-and-twisted-fox-chains-holonomy-etp-eml-action-factorization-poly-incidence-and-their-cross-adapter-obstruction-without-retrofitting-work2-or-freezing-one-ontology",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.work2_cells_retrofitted == 0
        and not report.common_coefficient_ontology_claimed
        and not report.ordinary_homology_claimed_to_classify_pi1
        and report.missing_three_cells_inferred == 0
        and report.continuum_or_infinite_claims == 0
        and report.ontology_freezes_authorized == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 489 higher-incidence intersection charter")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
