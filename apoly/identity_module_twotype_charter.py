"""Work 525: charter for the identity-module and 2-type campaign."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json


IDENTIFIER = "Coh_poly/work525-identity-module-twotype-charter/v1"
EXPECTED_REPORT_DIGEST = "493a2f5617e26b7b565acf6afd0593de9b5eeac9ea8184516e9d749b58d22b0f"
ROOT_COMMIT = "d6941bf9931c0054bb01cb0716d1333e11b8aa1f"
SOURCE_PINS = (
    ("theory-36.md", "7c4b901c48bc9ad4ca1c84c93739b602ff0e8e12ac0206b94a31deb7f336abb1"),
    ("theorem-ledger-36.json", "9fbf1bd416d8180fc5534652c6d74fafe50f6e385644f1fa3ffc54f2c91bbcd4"),
    ("nested-peiffer-coherence-atlas.md", "6cf39a9cfbe406f4a79b33613c43fdd79236e4cc3988c4482ed0b297caacbf7d"),
    ("typed-complex.md", "1eddc87441de32594ffd4f64c4f66e6298a6354b61cd1f8c30072cd291812d6d"),
    ("operation-fold-geometry.md", "207c24cba89e1e1dbac621f7076acacdcefc3ed270c495cfe595528937ecc4ec"),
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
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class Gate:
    name: str
    required_evidence: str
    forbidden_shortcut: str


GATES = (
    Gate("attachment-state", "candidate and attached 3-cell are serialized separately",
         "infer a filler merely from a boundary-cancelling identity"),
    Gate("kernel", "the based face word has trivial edge boundary",
         "infer kernel membership from exponent sums only"),
    Gate("Peiffer-survival", "a crossed-module morphism sends the class nontrivially",
         "call every zero boundary a nonzero identity class"),
    Gate("module-generator", "universal-cover/Fox chains identify the full Laurent kernel",
         "generalize from a finite translate window alone"),
    Gate("nested-transport", "staged and direct forest collapse agree before reduction",
         "delete forest letters without basepoint and whisker data"),
    Gate("two-type", "pi1, pi2 action and 3-cell quotient are all computed",
         "equate an ordinary Betti-number change with a full 2-type"),
    Gate("specialization", "ker and coker of p(T) are derived in one convention",
         "assume coefficient base change preserves homology"),
    Gate("controls", "cycle and nonunit lanes are typed and tested separately",
         "silently invert a directed nonunit arrow"),
    Gate("adapters", "each observer states its retained and forgotten data",
         "identify ETP, EML, factor and chain coefficient ontologies"),
    Gate("attacks", "failures retain explicit hypotheses and reopenings",
         "freeze excluded cases as permanent dead ends"),
    Gate("clean-room", "decisive results are rebuilt from sealed JSON with stdlib only",
         "replay campaign modules as independent evidence"),
    Gate("publication", "only attacked scoped theorems enter Theory 37",
         "promote the fixture as a general crossed-resolution theorem"),
)


@dataclass(frozen=True, slots=True)
class WorkItem:
    number: int
    name: str
    scope: str


WORKS = tuple(WorkItem(*row) for row in (
    (525, "charter", "freeze fixture, distinctions, gates and work sequence"),
    (526, "typed-format-v3", "separate identity candidates from attached fillers"),
    (527, "carrier", "build the nested redundant-presentation carrier and controls"),
    (528, "identity-module", "certify Peiffer survival and Laurent generation"),
    (529, "nested-transport", "compare staged and direct transport including deck action"),
    (530, "Fox-cover", "compute universal-cover and Laurent cellular chains"),
    (531, "two-type", "measure open, filled and polynomially filled 2-types"),
    (532, "specialization", "derive p(T) twisted shadows and covariance"),
    (533, "adapters", "compare all unified lineage observers"),
    (534, "promotion", "prove the scoped identity-module theorem family"),
    (535, "attacks", "probe boundaries, controls, torsion and nonreflection"),
    (536, "clean-room", "reconstruct decisive results from sealed evidence"),
    (537, "publication", "Theory/Ledger/Atlas 37 and read-only capstone"),
))


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    root_commit: str
    source_pins: tuple[tuple[str, str], ...]
    gates: tuple[Gate, ...]
    works: tuple[WorkItem, ...]
    objects: tuple[str, ...]
    forest: tuple[str, ...]
    residual_edge: str
    relators: tuple[tuple[str, str, str], ...]
    spherical_candidate: str
    rooted_presentation: str
    expected_pi1: str
    expected_pi2_module: str
    attached_unit_result: str
    nonunit_control_inverted: bool
    common_ontology_claimed: bool
    permanent_dead_ends: int
    predecessor_files_mutated: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    relators = (
        ("A", "u", "f g x g^-1 f^-1"),
        ("B", "m", "g x g^-1"),
    )
    checks = (
        len(SOURCE_PINS) == 5,
        len(GATES) == 12,
        tuple(row.number for row in WORKS) == tuple(range(525, 538)),
        len({row.name for row in WORKS}) == len(WORKS),
        all(row.required_evidence and row.forbidden_shortcut for row in GATES),
        relators[0][2] == "f g x g^-1 f^-1",
        relators[1][2] == "g x g^-1",
    )
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT, SOURCE_PINS, GATES, WORKS,
        ("u", "m", "r"), ("f", "g"), "h", relators,
        "Sigma = A (^{f}B)^-1", "<x,z | A:x, B:x>", "Z=<z>",
        "Z[z,z^-1] generated by Sigma", "pi2=0 after attaching Sigma",
        False, False, 0, 0, sum(not check for check in checks),
        "the-campaign-will-test-a-boundary-cancelling-but-unfilled-spherical-identity-on-a-two-stage-forest-with-one-residual-deck-cycle-prove-nontriviality-after-Peiffer-quotienting-compute-its-Laurent-module-and-only-then-measure-how-an-actual-three-cell-changes-the-2-type-while-nonunits-and-observer-collisions-remain-typed-constructive-controls",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.root_commit == ROOT_COMMIT
        and tuple(row.number for row in report.works) == tuple(range(525, 538))
        and report.forest == ("f", "g") and report.residual_edge == "h"
        and report.expected_pi1 == "Z=<z>"
        and report.expected_pi2_module == "Z[z,z^-1] generated by Sigma"
        and not report.nonunit_control_inverted and not report.common_ontology_claimed
        and report.permanent_dead_ends == report.predecessor_files_mutated == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 525 identity-module charter")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False)), indent=2, sort_keys=True))
