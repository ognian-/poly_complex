"""Work 538: charter for multiple fillers and cellular free resolutions."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json


IDENTIFIER = "Coh_poly/work538-multiple-filler-resolution-charter/v1"
EXPECTED_REPORT_DIGEST = "20bc963e5fdd74fa886aa6fee25af857c2ce9a449af9e7ea939bcd9edfbd4ebc"
ROOT_COMMIT = "6557c8969a82d0ef738bd0e7c7c89c0cc0776065"
SOURCE_PINS = (
    ("theory-37.md", "17fc7f6e34fc0e450831be32787e8470f42ad3c572e8d927392a5a300b9e6497"),
    ("theorem-ledger-37.json", "e7e7c1f0058e68d70d460755de4eddf80984f0867391f9471ba168cf9614c98d"),
    ("identity-module-twotype-atlas.md", "e4868e732ff466b04a47912d58b4c3c87ed73a36e583e0b3e1331bb2502fb83c"),
    ("typed-complex.md", "ab6711cf296b4342b87d6f5a5259fb1520a5f7a9dc2511a02ab5223d5e8b13e4"),
    ("operation-fold-geometry.md", "d8fb21b916ab3a373320fb59156b4a14dd56a34ee5bf97ac8b50edfd75f205d7"),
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
    Gate("typed-state", "no filler, explicit zero attachment, and absent coefficient are distinct", "infer cells from zero matrices"),
    Gate("rank-two-kernel", "two based identities survive Peiffer quotienting and span the Laurent kernel", "infer independence from ordinary ranks alone"),
    Gate("forest-order", "staged, direct, and reverse legal contractions transport all typed data", "commute path letters or discard whiskers"),
    Gate("principal-family", "kernel, cokernel, Fitting ideals, and d4 are computed over the Laurent ring", "divide by a nonunit coefficient"),
    Gate("mixed-family", "the Hilbert--Burch syzygy and nonprincipal support ideal are proved", "replace an ideal by its gcd"),
    Gate("specialization", "ordinary and field fibers derive every kernel and cokernel", "assume homology commutes with nonflat base change"),
    Gate("four-cell", "an actual serialized 4-cell is distinguished from a coefficient syzygy", "turn every syzygy into an attached cell"),
    Gate("homotopy-boundary", "cellular H3, pi3, pi2, and supported asphericity are separately stated", "deduce pi3=0 while pi2 survives"),
    Gate("controls", "cycles, nonunits, signs, bases, null states, and disconnected lanes are attacked", "silently invert or connect controls"),
    Gate("adapters", "observers state retention, reflection, and nonidentification", "declare a common ontology"),
    Gate("reopenings", "failed hypotheses produce constructive next tests", "freeze a failed lane permanently"),
    Gate("clean-room", "decisive claims are reconstructed from sealed evidence without campaign imports", "replay implementation modules as proof"),
    Gate("publication", "only attacked scoped theorems enter Theory 38", "promote a fixture to a general resolution theorem"),
)


@dataclass(frozen=True, slots=True)
class WorkItem:
    number: int
    name: str
    scope: str


WORKS = tuple(WorkItem(*row) for row in (
    (538, "charter", "freeze multiple-filler fixtures, distinctions, and gates"),
    (539, "typed-format-v4", "serialize bases, Laurent matrices, null fillers, syzygies, and 4-cells"),
    (540, "rank-two-carrier", "build three duplicate relators and two spherical candidates"),
    (541, "rank-two-survival", "prove both identities survive and freely generate the kernel"),
    (542, "forest-order-transport", "compare staged, direct, and reverse legal contractions"),
    (543, "principal-resolution", "compute p times the redundant presentation matrix through d4"),
    (544, "mixed-resolution", "compute the arithmetic--monodromy Hilbert--Burch family"),
    (545, "specialization", "measure ordinary and field fibers and base-change defects"),
    (546, "homotopy-boundary", "separate cellular resolution claims from pi3 and asphericity"),
    (547, "adapters", "compare consequences across the unified lineages"),
    (548, "promotion", "prove the attacked scoped theorem family"),
    (549, "attacks", "run hostile matrices, states, controls, and observer tests"),
    (550, "clean-room", "reconstruct decisive claims from sealed evidence"),
    (551, "publication", "publish Theory/Ledger/Atlas 38 and a read-only capstone"),
))


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    root_commit: str
    source_pins: tuple[tuple[str, str], ...]
    gates: tuple[Gate, ...]
    works: tuple[WorkItem, ...]
    carrier_objects: tuple[str, ...]
    rooted_relators: tuple[str, ...]
    identity_basis: tuple[str, ...]
    residual_deck_generator: str
    principal_matrix: tuple[tuple[str, ...], ...]
    mixed_matrix: tuple[tuple[str, ...], ...]
    mixed_support: str
    four_cell_scope: str
    pi3_overclaim_allowed: bool
    common_ontology_claimed: bool
    permanent_dead_ends: int
    predecessor_files_mutated: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    checks = (
        len(SOURCE_PINS) == 5,
        len(GATES) == 13,
        tuple(row.number for row in WORKS) == tuple(range(538, 552)),
        len({row.name for row in WORKS}) == len(WORKS),
        all(row.required_evidence and row.forbidden_shortcut for row in GATES),
    )
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT, SOURCE_PINS, GATES, WORKS,
        ("u", "m", "r"), ("A:x", "B:x", "C:x"),
        ("S1=A-B", "S2=B-C"), "z",
        (("p", "0", "p"), ("0", "p", "p")),
        (("2", "z-1", "0"), ("0", "2", "z-1")),
        "V(2,z-1)",
        "an actual 4-cell may kill cellular H3; it does not by itself kill pi3 when pi2 remains",
        False, False, 0, 0, sum(not check for check in checks),
        "the-campaign-will-lift-the-rank-one-identity-module-to-a-rank-two-presentation-matrix-calculus-with-canonical-typed-fillers-and-real-four-cells-compare-a-principal-family-with-a-non-Bezout-arithmetic-monodromy-family-measure-base-change-defects-and-promote-asphericity-only-for-the-supported-unit-case-while-retaining-pi3-and-observer-boundaries-as-constructive-frontiers",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.root_commit == ROOT_COMMIT
        and tuple(row.number for row in report.works) == tuple(range(538, 552))
        and report.identity_basis == ("S1=A-B", "S2=B-C")
        and report.mixed_support == "V(2,z-1)"
        and not report.pi3_overclaim_allowed and not report.common_ontology_claimed
        and report.permanent_dead_ends == report.predecessor_files_mutated == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 538 multiple-filler resolution charter")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False)), indent=2, sort_keys=True))
