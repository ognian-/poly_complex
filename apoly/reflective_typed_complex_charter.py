"""Work 552: charter for a bounded reflective typed-complex campaign.

The campaign lets typed complexes *organize* claims and discovery, but an
independent exact kernel remains the authority for mathematical truth.  The
search target is specified by properties rather than by a preselected matrix.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json


IDENTIFIER = "Coh_poly/work552-reflective-typed-complex-charter/v1"
EXPECTED_REPORT_DIGEST = "96403c1e10af10f8439c2f6f6c08760b9e5684b4caf3f79d43ea75423abef327"
ROOT_COMMIT = "1baf1ac7d87d4d741e3d01373d5a42fd151deda5"
SOURCE_PINS = (
    ("theory-38.md", "3927f53d73b9857c0875170a4415584ed2662597af52173b4711484cf3a6788b"),
    ("theorem-ledger-38.json", "75721c360ff7d58b87fa199e1cb4a7ae3c2a64a68809e161f381c7a14f2afed5"),
    ("presentation-matrix-resolution-atlas.md", "85a634bf630588f46c5393f662e014f48835f86b1f4e9419a9a0f99fb2b3da8d"),
    ("typed-complex.md", "cd76d0b963da09f333cbb7fcf2da870c9e20d3b39fbd94130762b357e2c5e10a"),
    ("operation-fold-geometry.md", "c15ae493c96d46db974d2c4f943544bf6233a3960a9317569c0d295b8472183f"),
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
    Gate("language-boundary", "object claims, meta-transformations, observers, and external certificates have disjoint types", "let a represented assertion certify itself"),
    Gate("reification", "the Work 542 route comparison and both Work 543/544 resolutions become finite typed proof complexes", "replace source evidence by prose labels"),
    Gate("coherence", "parallel derivations have explicit comparison cells with typed boundaries", "identify paths because endpoints print alike"),
    Gate("search-grammar", "a finite Laurent matrix grammar and every quotient symmetry are declared before enumeration", "insert the desired candidate into the grammar"),
    Gate("novelty", "a selected candidate is absent from source pins and is selected by a property-only score", "rename a seeded fixture as a discovery"),
    Gate("exact-separation", "non-equivalence has a finite exact ring-theoretic certificate", "infer it from hashes or numerical sampling"),
    Gate("coarse-collision", "the candidate pair agrees under declared coarse observers", "claim observer equality without exhaustive bounded checks"),
    Gate("infinitesimal-lift", "a strictly finer jet or nilpotent observer explains the separation", "treat field points as scheme structure"),
    Gate("nonreflection", "every observer records what it forgets and none is promoted as a common ontology", "identify EML, ETP, fold, poly, and factorization objects"),
    Gate("attacks", "circularity, leakage, duplicates, false novelty, nonflat fibers, and scope mutations are hostile-tested", "count expected rejection as theorem evidence"),
    Gate("clean-room", "a dependency-free checker reconstructs decisive claims from sealed JSON", "import or replay campaign implementations"),
    Gate("publication", "only independently certified scoped claims enter Theory/Ledger/Atlas 39", "promote bounded census coverage to an unbounded theorem"),
)


@dataclass(frozen=True, slots=True)
class WorkItem:
    number: int
    name: str
    scope: str


WORKS = tuple(WorkItem(*row) for row in (
    (552, "charter", "freeze the reflective boundary, discovery criterion, and gates"),
    (553, "reflective-format-r1", "serialize claims, derivations, comparison cells, observers, obligations, and external certificates"),
    (554, "forest-proof-complex", "reify the three Work 542 contraction routes and their coherence"),
    (555, "resolution-proof-complex", "reify principal and mixed chain, syzygy, and Fitting obligations"),
    (556, "bounded-census", "enumerate sparse small Laurent presentation matrices modulo declared symmetries"),
    (557, "collision-tournament", "select property-defined coarse-observer collisions with finer disagreement"),
    (558, "exact-discovery", "prove the selected unseeded relation or separation over the Laurent ring"),
    (559, "infinitesimal-adapter", "locate the missing information using dual-number and jet observers"),
    (560, "reflective-feedback", "encode the discovery and its external proof as a new typed proof complex"),
    (561, "lineage-adapters", "measure consequences for poly, fold, ETP, EML, factorization, and object-per-dimension"),
    (562, "promotion", "state the attacked bounded reflective theorem family"),
    (563, "attacks", "probe circularity, leakage, novelty, quotient, and specialization boundaries"),
    (564, "clean-room", "independently reconstruct the decisive finite mathematics"),
    (565, "publication", "publish Theory/Ledger/Atlas 39 and a read-only capstone"),
))


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    root_commit: str
    source_pins: tuple[tuple[str, str], ...]
    gates: tuple[Gate, ...]
    works: tuple[WorkItem, ...]
    object_language_role: str
    meta_language_role: str
    trusted_kernel_role: str
    search_palette: tuple[str, ...]
    search_shape: tuple[int, int]
    selected_matrix_seeded: bool
    self_certification_allowed: bool
    ontology_identifications: int
    permanent_dead_ends: int
    predecessor_files_mutated: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    checks = (
        len(SOURCE_PINS) == 5,
        len(GATES) == 12,
        tuple(row.number for row in WORKS) == tuple(range(552, 566)),
        len({row.name for row in WORKS}) == len(WORKS),
        all(row.required_evidence and row.forbidden_shortcut for row in GATES),
    )
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT, SOURCE_PINS, GATES, WORKS,
        "finite typed syntax for mathematical subjects and asserted relations",
        "finite typed syntax for derivations, observers, and higher comparisons",
        "external exact arithmetic that discharges obligations but is not represented as its own authority",
        ("0", "1", "2", "3", "q=z-1"), (2, 3),
        False, False, 0, 0, 0, sum(not check for check in checks),
        "the-campaign-will-test-weak-reflectivity-by-reifying-two-existing-proofs-running-a-property-driven-quotient-census-and-demanding-one-unseeded-externally-certified-discovery-while-keeping-object-language-meta-language-and-trusted-kernel-distinct",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.root_commit == ROOT_COMMIT
        and tuple(row.number for row in report.works) == tuple(range(552, 566))
        and not report.selected_matrix_seeded
        and not report.self_certification_allowed
        and report.ontology_identifications == report.permanent_dead_ends == 0
        and report.predecessor_files_mutated == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 552 reflective typed-complex charter")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False)), indent=2, sort_keys=True))
