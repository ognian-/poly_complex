"""Work 501: charter for Relative Fold--Relator Coherence.

The campaign constructs one new finite typed 3-complex.  A face literally
crosses a declared fold edge, and one 3-cell supplies an identity among
whiskered relators.  Missing incidence is never retrofitted into Work2.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json


IDENTIFIER = "Coh_poly/work501-relative-fold-relator-charter/v1"
EXPECTED_REPORT_DIGEST = "6c0c70e5a707c4eef3b97b6bfc2a9feb726b806924c39fc5068b04c92ac24bd5"
ROOT_COMMIT = "8948c9190d166e3f0f14060404802f69ff07bc0e"
SOURCE_PINS = (
    ("work-500.md", "592295f265f8d243a7f5d32e9a3f8f80beec936cba6896792460ba58582d5860"),
    ("theory-34.md", "b1188c4d9063125d59c24bc66cc24490d1a907260b21ea1a3fd9f1b8a4e8e87f"),
    ("theorem-ledger-34.json", "97cca900c605d63cc20834d2b4c81919f592699b3e9ba313a3160c8286e58fa3"),
    ("higher-incidence-holonomy-atlas.md", "967344f5d0f36985f40802253275d4eca81fea6669deee1cae77439772e1c87b"),
    ("apoly/higher_incidence_holonomy_capstone.py", "e8e411c586851d935292c7ff2d30561b80ddb2cc22ec248202a9d9617fa3d61c"),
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
    Gate("typed-three-complex", "oriented edges, based face words, whiskered signed 3-shells and provenance",
         "treat an ordinary d3 vector as a complete nonabelian shell"),
    Gate("literal-shell", "ordered product of whiskered oriented face words freely reduces to the empty word",
         "infer a 3-cell from H2 or a linear dependence alone"),
    Gate("relative-fold", "the fold quotient explicitly pushes every edge path, face word and shell whisker",
         "delete fold letters without checking composability and basepoints"),
    Gate("ordinary-chains", "exact integral d1*d2=0 and d2*d3=0 before and after collapse",
         "infer pi1 or a relation identity only from homology"),
    Gate("twisted-three-chain", "one right-Fox convention and whisker-weighted d3 with both chain laws exact",
         "use the ordinary shell coefficients for nontrivial transport"),
    Gate("gauge-basepoint", "exact covariance under vertex frames, face bases, shell base and orientation",
         "compare matrices at different frames literally"),
    Gate("typed-adapters", "ETP, EML/action, factor/root and poly observers validate separately on one carrier",
         "merge proof, deck, action, factor and root coefficients"),
    Gate("surviving-sector", "one free loop z and one involutive loop t remain after coherence contraction",
         "let the coherence fixture trivialize every adapter distinction"),
    Gate("attacks", "constructive counterfixtures for every load-bearing hypothesis with reopening data",
         "freeze excluded cases as permanent dead ends"),
    Gate("publication", "clean derivation, Theory/Ledger/Atlas 35 and no-replay capstone",
         "publish a table of analogies without a relative theorem"),
)


@dataclass(frozen=True, slots=True)
class CarrierDatum:
    dimension: int
    identifiers: tuple[str, ...]
    role: str


CARRIER = (
    CarrierDatum(0, ("leaf", "root"), "one relative fold source and one quotient root"),
    CarrierDatum(1, ("a", "f", "t", "x", "z"),
                 "leaf loop a, fold f:leaf->root, root loops x,z,t"),
    CarrierDatum(2, ("A", "R", "T", "X"),
                 "A=a, R=f x f^-1 a^-1, T=t^2, X=x"),
    CarrierDatum(3, ("C",),
                 "literal shell R A (f X f^-1)^-1=1"),
)


@dataclass(frozen=True, slots=True)
class WorkItem:
    number: int
    name: str
    scope: str


WORKS = tuple(WorkItem(*row) for row in (
    (501, "charter", "freeze carrier, gates, works and nonpromotion boundaries"),
    (502, "format", "versioned typed 3-complex archive and hostile validation"),
    (503, "carrier", "ordinary chains, pi1 and literal shell identity"),
    (504, "relative-fold", "push paths, faces and shell through the forest quotient"),
    (505, "twisted-three-chain", "right-Fox d1,d2,d3 and quotient covariance"),
    (506, "etp", "proof transport and coherence identity adapter"),
    (507, "eml-action", "deck and action periods through relative collapse"),
    (508, "factor-poly", "factor, root, valuation and incidence observers"),
    (509, "intersection", "relative fold-relator coherence theorem"),
    (510, "attacks", "attack hypotheses and retain constructive reopenings"),
    (511, "clean-room", "independently reconstruct decisive mathematics"),
    (512, "publication", "Theory/Ledger/Atlas 35, living documents and capstone"),
))


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    root_commit: str
    source_pins: tuple[tuple[str, str], ...]
    gates: tuple[Gate, ...]
    carrier: tuple[CarrierDatum, ...]
    works: tuple[WorkItem, ...]
    crossing_face_word: tuple[tuple[str, int], ...]
    shell_formula: str
    expected_quotient_faces: tuple[tuple[str, str], ...]
    expected_surviving_pi1: str
    work2_cells_retrofitted: int
    missing_three_cells_inferred: int
    common_coefficient_ontology_claimed: bool
    continuum_or_nonunit_theorems_authorized: int
    permanent_dead_ends_authorized: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    crossing = (("f", 1), ("x", 1), ("f", -1), ("a", -1))
    quotient = (("A", "a"), ("R", "x a^-1"), ("T", "t^2"), ("X", "x"))
    checks = (
        len(SOURCE_PINS) == 5, len(GATES) == 10,
        tuple(row.dimension for row in CARRIER) == (0, 1, 2, 3),
        tuple(row.number for row in WORKS) == tuple(range(501, 513)),
        crossing == (("f", 1), ("x", 1), ("f", -1), ("a", -1)),
        len({identifier for row in CARRIER for identifier in row.identifiers}) == 12,
        all(row.required_evidence and row.forbidden_promotion for row in GATES),
    )
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT, SOURCE_PINS, GATES, CARRIER, WORKS, crossing,
        "R A (f X f^-1)^-1 = 1", quotient, "Z * Z/2", 0, 0, False,
        0, 0, sum(not check for check in checks),
        "twelve-works-construct-one-new-versioned-two-vertex-five-edge-four-face-one-three-cell-carrier-whose-crossing-relation-f-x-f-inverse-a-inverse-and-literal-shell-R-A-whiskered-X-inverse-test-whether-relative-forest-collapse-transports-relations-and-identities-among-relations-while-free-z-and-involutive-t-retain-typed-ETP-EML-action-factor-root-and-twisted-observers-without-retrofitting-Work2-or-freezing-one-ontology",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.root_commit == ROOT_COMMIT and len(report.gates) == 10
        and tuple(row.number for row in report.works) == tuple(range(501, 513))
        and report.shell_formula == "R A (f X f^-1)^-1 = 1"
        and report.expected_surviving_pi1 == "Z * Z/2"
        and report.work2_cells_retrofitted == 0
        and report.missing_three_cells_inferred == 0
        and not report.common_coefficient_ontology_claimed
        and report.continuum_or_nonunit_theorems_authorized == 0
        and report.permanent_dead_ends_authorized == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 501 relative fold-relator charter")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
