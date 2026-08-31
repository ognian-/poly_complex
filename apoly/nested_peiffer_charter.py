"""Work 513: charter for Nested Relative and Peiffer Coherence.

This successor composes two crossing forest folds and deliberately keeps two
different kinds of dimension-three evidence apart: fixture-specific literal
shells and the universal Peiffer law of a free crossed module.  Nothing in
the charter mutates or reinterprets the sealed Work 501--512 evidence.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json


IDENTIFIER = "Coh_poly/work513-nested-peiffer-charter/v1"
EXPECTED_REPORT_DIGEST = "8f42ca899ac40618cebc648dc3f32337f879587d5cbbe17c9711145cc227150e"
ROOT_COMMIT = "9a59e74820db0e9610aa2be0058c7ff950fa9c64"
SOURCE_PINS = (
    ("work-512.md", "82288b00686b9e07816a4c924b59e44b5437d7d606cdbe6237323e3e5482e423"),
    ("theory-35.md", "d7600a14907007973440c1d4a32b9e72b11c017a33222e45a1fdba2f61819297"),
    ("theorem-ledger-35.json", "bcb9d954c375200274f2c90abfd240d23859bef12cea64dd9b2b816496e12894"),
    ("relative-fold-relator-coherence-atlas.md", "a050803a6131bdfb1d1cf79297d2a2418169ace518141008e4b15cadb83cafb1"),
    ("apoly/relative_fold_relator_coherence_capstone.py", "066b3ed78f36348ca9ad5b583543490819efd35324c69f6b1ee3b2b5adf40d30"),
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
    forbidden_promotion: str


GATES = (
    Gate("immutable-predecessor", "hash-pinned Theory/Ledger/Atlas 35 and Work 512",
         "reinterpret a v1 literal shell as Peiffer evidence"),
    Gate("two-stage-forest", "ordered acyclic folds f:u->m and g:m->r, each used in relations",
         "promote a cyclic or order-dependent quotient as forest normalization"),
    Gate("typed-coherence-v2", "separate literal-shell and certified-peiffer schemas",
         "accept a zero d3 column as an identity among relations"),
    Gate("literal-lane", "ordered whiskered face expansion freely reduces at its recorded base",
         "infer a shell from exponent sums or homology"),
    Gate("peiffer-lane", "canonical pre-crossed word P Q P^-1 (^{boundary(P)}Q)^-1 and certificate",
         "call face-token free cancellation a genuine Peiffer witness"),
    Gate("nested-quotient", "staged and direct functors agree on paths, relators and both coherence types",
         "delete f and g as unbased characters"),
    Gate("ordinary-shadow", "exact integral d1*d2=d2*d3=0 and Smith/rank evidence",
         "claim ordinary chains reflect Peiffer action or shell order"),
    Gate("twisted-shadow", "one right-suffix Fox convention, compositional frames and exact d2*d3",
         "guess whisker blocks or commute noncommuting transports"),
    Gate("adapter-separation", "ETP, EML/action, factor/root, poly and fold adapters validate separately",
         "identify their coefficient ontologies from a shared carrier"),
    Gate("constructive-attacks", "counterfixtures retain exact failure and a cheap reopening",
         "freeze cycles, nonunits, nonflatness or torsion as dead ends"),
    Gate("clean-reconstruction", "standard-library reconstruction from sealed evidence only",
         "replay campaign modules as independent evidence"),
    Gate("publication", "a proved interchange theorem and a scoped Peiffer transport theorem",
         "promote a suggestive fixture computation as unrestricted 2-type theory"),
)


@dataclass(frozen=True, slots=True)
class CarrierDatum:
    dimension: int
    identifiers: tuple[str, ...]
    role: str


CARRIER = (
    CarrierDatum(0, ("u", "m", "r"), "leaf, middle and rooted quotient objects"),
    CarrierDatum(1, ("a", "b", "f", "g", "t", "x", "z"),
                 "two crossing folds, three coherence loops and surviving torsion/free loops"),
    CarrierDatum(2, ("A", "B", "D", "R", "S", "T", "X"),
                 "kills, two adjacent transport relations, their direct composite and torsion"),
    CarrierDatum(3, ("C_ab", "C_bx", "C_composite", "P_RS"),
                 "three literal shells and one certified Peiffer law"),
)


@dataclass(frozen=True, slots=True)
class WorkItem:
    number: int
    name: str
    scope: str


WORKS = tuple(WorkItem(*row) for row in (
    (513, "charter", "freeze distinctions, carrier, gates and constructive boundaries"),
    (514, "format-v2", "validate literal shells and certified Peiffer cells separately"),
    (515, "carrier", "construct the two-fold multi-syzygy carrier and exact invariants"),
    (516, "nested-quotient", "compare staged and direct path, face and coherence transport"),
    (517, "peiffer", "certify a non-face-cancelling free crossed-module Peiffer law"),
    (518, "integral", "compute integral chains, Smith data and syzygy visibility"),
    (519, "twisted", "derive right-Fox d3 composition, covariance and sentinels"),
    (520, "adapters", "compare ETP, EML/action, factor/root, poly and fold observers"),
    (521, "promotion", "prove scoped nested-interchange and Peiffer-transport theorems"),
    (522, "attacks", "attack order, action, cycles, nonunits, dependence and nonreflection"),
    (523, "clean-room", "reconstruct decisive claims from sealed archives only"),
    (524, "publication", "Theory/Ledger/Atlas 36, living updates and read-only capstone"),
))


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    root_commit: str
    source_pins: tuple[tuple[str, str], ...]
    gates: tuple[Gate, ...]
    carrier: tuple[CarrierDatum, ...]
    works: tuple[WorkItem, ...]
    fold_order: tuple[str, ...]
    relations: tuple[tuple[str, str], ...]
    literal_shells: tuple[str, ...]
    peiffer_word: str
    peiffer_face_token_reduces: bool
    expected_peiffer_linearization: tuple[int, ...]
    expected_surviving_pi1: str
    predecessor_files_mutated: int
    work2_cells_retrofitted: int
    common_ontology_claimed: bool
    permanent_dead_ends_authorized: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    relations = (
        ("A", "a"), ("B", "b"),
        ("D", "f g x g^-1 f^-1 a^-1"),
        ("R", "f b f^-1 a^-1"),
        ("S", "g x g^-1 b^-1"),
        ("T", "t^2"), ("X", "x"),
    )
    literal = (
        "R A (f B f^-1)^-1",
        "S B (g X g^-1)^-1",
        "D R^-1 (f S f^-1)^-1",
    )
    checks = (
        len(SOURCE_PINS) == 5,
        len(GATES) == 12,
        tuple(row.number for row in WORKS) == tuple(range(513, 525)),
        tuple(row.dimension for row in CARRIER) == (0, 1, 2, 3),
        len({name for row in CARRIER for name in row.identifiers}) == 21,
        tuple(name for name, _ in relations) == ("A", "B", "D", "R", "S", "T", "X"),
        len(literal) == 3,
        all(row.required_evidence and row.forbidden_promotion for row in GATES),
    )
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT, SOURCE_PINS, GATES, CARRIER, WORKS,
        ("f", "g"), relations, literal,
        "P Q P^-1 (^{boundary(P)} Q)^-1", False,
        (0, 0, 0, 0, 0, 0, 0), "Z/2 * Z", 0, 0, False, 0,
        sum(not check for check in checks),
        "two-stage-relative-collapse-will-be-tested-on-one-three-object-seven-edge-seven-face-four-three-cell-carrier-with-three-literal-shells-and-one-universal-Peiffer-certificate-so-that-interchange-of-staged-versus-direct-normalization-and-the-nonreflection-of-crossed-module-action-by-ordinary-d3-can-be-proved-without-mutating-v1-evidence-identifying-adapter-ontologies-or-freezing-excluded-lanes",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.root_commit == ROOT_COMMIT
        and tuple(row.number for row in report.works) == tuple(range(513, 525))
        and report.fold_order == ("f", "g")
        and not report.peiffer_face_token_reduces
        and report.expected_peiffer_linearization == (0,) * 7
        and report.expected_surviving_pi1 == "Z/2 * Z"
        and report.predecessor_files_mutated == 0
        and report.work2_cells_retrofitted == 0
        and not report.common_ontology_claimed
        and report.permanent_dead_ends_authorized == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 513 nested Peiffer charter")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False)), indent=2, sort_keys=True))
