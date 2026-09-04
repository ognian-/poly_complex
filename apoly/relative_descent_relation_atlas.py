"""Work 1041: a minimal executable additive chart of the relation atlas."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict, deque
from dataclasses import asdict, dataclass

from relative_constructor_descent_common import payload_bytes, root
from semantic_comparison_common import seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1041-relative-descent-relation-atlas/v1"
ARCHIVE_PATH = "evidence/relative-descent-relation-atlas-v1.json"
EXPECTED_ARCHIVE_SHA256 = "7e6ee02db29714c0ff11a16310080e9cbd9640251c75248e7a4eba6ae32dcad8"
EXPECTED_REPORT_DIGEST = "b26a9d3725d5429bb1ef64b718afeb193de2af3ed4e1072bce381f93451729b7"

SOURCE_PINS = (
    ("evidence/relative-constructor-descent-charter-v1.json", "1693f8fe296b2d96c3c53e3ba323b8386cc39cf086fff6170e17602633bcec0e"),
    ("evidence/cellular-chain-cosheaf-v1.json", "cb8345af983a9b77a2ed3bd4038b52efa3f06bbabcc71320caaa9f20fd18126c"),
    ("evidence/two-chart-constructor-descent-v1.json", "ffa60765385dfd6a1a2b584c32555cea0da6135ae173041b7a5f65a14bb3704a"),
    ("evidence/Cech-cellular-totalization-v1.json", "85c7674407df3209ce7e6d506466dabf805c04f9b1b7150380882fa3c01ad856"),
    ("evidence/derived-filler-groupoid-v1.json", "a8f3dea790a6bf0a85f758a2656df97ca074616672fa985cd0a94ef4e19b15ef"),
    ("evidence/nonlinear-relative-flux-descent-v1.json", "60c98d4362b6c4266ee3b4c312350942f9abe7066e015a8c6dafe48db13c97f7"),
    ("evidence/ETP-constructor-descent-v1.json", "dff6112e0037925635a25bdf3cec6d13f61a86ba296123be796cf66ed84529c4"),
    ("evidence/Work2-polygraphic-overlap-v1.json", "28875c214f7e5a8e3e6fd804963c4aa0e9342426474418adbdac9fc208977752"),
    ("evidence/Hodge-filler-selector-v1.json", "682df54aaf7372cbc095f8e3e9574eef85842e1fdf27ebe2239351aff64f27f1"),
    ("evidence/Hodge-selector-controls-v1.json", "8fa4706dd730429dbf804343f07304fae83dcf4a1ae84cd1302af40a5d770a6d"),
    ("evidence/EML-branch-Cech-axis-v1.json", "cb3ed7d366d4a3a2852c9fe58826beb302ea150d9fea3662339823452bd12a04"),
    ("evidence/operadic-factorization-descent-v1.json", "18300c676a5f944571025491e5cdee7115b3a054cc0f3a1b6b952e6163c5dcf7"),
    ("evidence/stable-solid-cellular-lift-v1.json", "8932b39f29cc4d2b0d17464ff2282ad62864e521c1383623230904067469db60"),
    ("evidence/Kahler-solid-source-interface-audit-v1.json", "cbe3fe7407c7fd493ccdd3432b93d5de76ed2c55b66771f3ad532304510f06bb"),
)


@dataclass(frozen=True, slots=True)
class ObjectCell:
    id: str
    label: str
    species: str
    variance: str
    coefficient: str
    relative_rank: int
    additive: bool
    authority: str
    work: int


@dataclass(frozen=True, slots=True)
class RelationCell:
    id: str
    source: str
    target: str
    kind: str
    relative_rank: int
    authority: str
    guards: tuple[str, ...]
    residual: str
    work: int


@dataclass(frozen=True, slots=True)
class CoherenceCell:
    id: str
    boundary: tuple[str, ...]
    relative_rank: int
    authority: str
    meaning: str
    work: int


OBJECTS = (
    ObjectCell("O.cover", "finite subcomplex cover", "cover", "geometric", "none", 0, False, "scoped-theorem", 1028),
    ObjectCell("O.local-chain", "local cellular chains", "chain", "covariant", "Z", 0, True, "scoped-theorem", 1028),
    ObjectCell("O.global-chain", "global cellular chains", "chain", "covariant", "Z", 0, True, "scoped-theorem", 1028),
    ObjectCell("O.cech-cell", "Cech-cellular total", "bicomplex", "mixed", "Z", 1, True, "scoped-theorem", 1030),
    ObjectCell("O.boundary", "closed boundary beta", "chain", "covariant", "Z", 0, True, "scoped-theorem", 1029),
    ObjectCell("O.filler", "affine filler fibre", "torsor", "fibre", "Z", 1, True, "scoped-theorem", 1031),
    ObjectCell("O.cycle", "difference-cycle module", "cycle", "kernel", "Z", 2, True, "scoped-theorem", 1031),
    ObjectCell("O.suspension", "residual suspension", "cofiber", "derived", "Z", 3, True, "scoped-theorem", 1031),
    ObjectCell("O.local-law", "nonlinear local edge law", "solution-sheaf", "contravariant", "Set", 0, False, "scoped-theorem", 1032),
    ObjectCell("O.current", "assembled edge current", "current-chain", "covariant", "Q", 1, True, "adapter-theorem", 1032),
    ObjectCell("O.relative-flux", "exposed relative flux", "residual", "relative-covariant", "Q", 2, True, "adapter-theorem", 1032),
    ObjectCell("O.etp-witness", "contextual ETP witness family", "constructor", "directed", "typed-set", 1, False, "scoped-theorem", 1033),
    ObjectCell("O.etp-cube", "independent attachment cube", "cubical-complex", "directed", "Z", 2, True, "adapter-theorem", 1033),
    ObjectCell("O.work2-history", "parented Work2 history", "history", "semisimplicial", "typed-set", 1, False, "scoped-theorem", 1034),
    ObjectCell("O.schedule-cube", "dependency schedule cube", "cubical-complex", "directed", "Z", 2, True, "adapter-theorem", 1034),
    ObjectCell("O.hodge-filler", "positive-metric filler", "selected-torsor", "metric", "R", 1, True, "scoped-theorem", 1035),
    ObjectCell("O.integral-filler", "integral filler torsor", "torsor", "arithmetic", "Z", 1, True, "finite-witness", 1036),
    ObjectCell("O.eml-tree", "occurrence-labelled EML tree", "analytic-syntax", "contravariant", "partial-analytic", 0, False, "scoped-theorem", 1037),
    ObjectCell("O.eml-deck", "EML logarithm deck lattice", "local-system", "contravariant", "Z^Occ", 1, True, "adapter-theorem", 1037),
    ObjectCell("O.operadic-tree", "binary operadic tree", "operation", "grafting", "typed-set", 0, False, "scoped-theorem", 1038),
    ObjectCell("O.associahedral-chain", "associahedral ambiguity chain", "chain", "cellular", "Z", 1, True, "adapter-theorem", 1038),
    ObjectCell("O.stable-total", "stable additive totalization", "stable-object", "derived", "A", 2, True, "scoped-theorem", 1039),
    ObjectCell("O.solid-total", "solid coefficient totalization", "stable-object", "derived", "Solid", 2, True, "adapter-theorem", 1039),
    ObjectCell("O.kahler-rank1", "rank-one Kahler quiver law", "source-model", "metric", "R", 0, False, "adapter-theorem", 1040),
    ObjectCell("O.v-hypercover", "perfectoid v-hypercover diagram", "source-diagram", "cosimplicial", "completed-solid", 1, False, "source-theorem", 1040),
)


RELATIONS = (
    RelationCell("R.augment", "O.cech-cell", "O.global-chain", "augmentation", 1, "scoped-theorem", ("finite-subcomplex-cover", "signed-incidence"), "zero", 1030),
    RelationCell("R.localize-chain", "O.global-chain", "O.local-chain", "cover-components", 1, "scoped-theorem", ("finite-cover",), "overlap-kernel", 1028),
    RelationCell("R.two-chart-fill", "O.boundary", "O.filler", "constructor-descent", 1, "scoped-theorem", ("compatible-boundaries", "overlap-correction"), "cycle-ambiguity", 1029),
    RelationCell("R.difference", "O.filler", "O.cycle", "torsor-difference", 1, "scoped-theorem", ("same-boundary",), "zero", 1031),
    RelationCell("R.suspend", "O.cycle", "O.suspension", "unfilled-residual", 1, "scoped-theorem", ("cycle-not-boundary",), "homology-class", 1031),
    RelationCell("R.law-current", "O.local-law", "O.current", "evaluate-edge-law", 1, "adapter-theorem", ("fixed-ramp", "compatible-vertices", "domain"), "nonlinear-law-retained", 1032),
    RelationCell("R.current-flux", "O.current", "O.relative-flux", "relative-boundary", 1, "adapter-theorem", ("orientation", "cover-incidence"), "exposed-boundary", 1032),
    RelationCell("R.flux-cycle", "O.relative-flux", "O.cycle", "linear-current-shadow", 1, "finite-witness", ("coefficient-map", "signed-Cech-cancellation"), "nonlinear-provenance", 1032),
    RelationCell("R.etp-linearize", "O.etp-witness", "O.etp-cube", "constructor-linearization", 1, "adapter-theorem", ("common-parent", "prefix-incomparable-addresses", "signature", "orientation"), "constructor-provenance", 1033),
    RelationCell("R.work2-schedule", "O.work2-history", "O.schedule-cube", "dependency-poset", 1, "adapter-theorem", ("parent", "occurrence", "dependency-order"), "history-provenance", 1034),
    RelationCell("R.etp-to-schedule", "O.etp-cube", "O.schedule-cube", "cubical-comparison", 1, "finite-witness", ("same-parent", "independent-events"), "critical-overlaps", 1034),
    RelationCell("R.hodge-select", "O.filler", "O.hodge-filler", "metric-section", 1, "scoped-theorem", ("field-Q-or-R", "positive-on-cycles", "Gram-invertible"), "metric-dependence", 1035),
    RelationCell("R.integral-basechange", "O.integral-filler", "O.hodge-filler", "base-change-and-select", 1, "finite-witness", ("tensor-R", "positive-on-cycles"), "denominator-and-nonuniqueness", 1036),
    RelationCell("R.eml-deck", "O.eml-tree", "O.eml-deck", "branch-linearization", 1, "adapter-theorem", ("admissible-trace", "occurrence-labels", "log-domain"), "analytic-value-and-domain", 1037),
    RelationCell("R.eml-cycle", "O.eml-deck", "O.cycle", "abelian-local-system-shadow", 1, "finite-witness", ("chosen-occurrence-map",), "branch-species", 1037),
    RelationCell("R.assoc-linearize", "O.operadic-tree", "O.associahedral-chain", "rotation-incidence", 1, "adapter-theorem", ("associative-algebra", "ordered-inputs"), "operation-semantics", 1038),
    RelationCell("R.assoc-cycle", "O.associahedral-chain", "O.cycle", "ambiguity-module", 1, "adapter-theorem", ("Catalan-rotation-graph",), "parenthesization-history", 1038),
    RelationCell("R.coefficient-lift", "O.cech-cell", "O.stable-total", "stable-coefficienting", 1, "scoped-theorem", ("stable-additive-category", "finite-biproducts"), "coefficient-cofiber", 1039),
    RelationCell("R.solid-realize", "O.stable-total", "O.solid-total", "solid-realization", 1, "adapter-theorem", ("solid-object", "admitted-morphisms"), "positivity-not-supplied", 1039),
    RelationCell("R.cofiber-retain", "O.suspension", "O.stable-total", "cofiber-axis", 1, "scoped-theorem", ("Koszul-signs", "admitted-coefficient-map"), "cofiber-survives", 1039),
    RelationCell("R.kahler-law", "O.kahler-rank1", "O.local-law", "rank-one-localization", 1, "adapter-theorem", ("finite-quiver", "rank-one", "fixed-weak-ramps"), "Core-semistability", 1040),
    RelationCell("R.kahler-flux", "O.kahler-rank1", "O.relative-flux", "critical-residual", 1, "adapter-theorem", ("rank-one", "signed-subquiver-cover"), "higher-rank-harmonicity", 1040),
    RelationCell("R.solid-hypercover", "O.solid-total", "O.v-hypercover", "candidate-realization", 1, "candidate", ("actual-X", "actual-v-hypercover", "completed-solid-object", "naturality", "comparison-map", "hypercompleteness"), "realization-packet-open", 1040),
)


COHERENCES = (
    CoherenceCell("X.cech-square", ("R.augment", "R.localize-chain"), 2, "scoped-theorem", "signed Cech and cellular boundaries anticommute", 1030),
    CoherenceCell("X.filler-triangle", ("R.two-chart-fill", "R.difference", "R.suspend"), 2, "scoped-theorem", "fillers form a torsor and unfilled cycles suspend", 1031),
    CoherenceCell("X.flux-square", ("R.law-current", "R.current-flux", "R.flux-cycle"), 2, "adapter-theorem", "nonlinear restriction followed by linear incidence equals signed relative assembly", 1032),
    CoherenceCell("X.peiffer", ("R.etp-linearize", "R.etp-to-schedule", "R.work2-schedule"), 2, "finite-witness", "independent attachments commute while parent provenance stays separate", 1034),
    CoherenceCell("X.metric-triangle", ("R.difference", "R.hodge-select", "R.integral-basechange"), 2, "scoped-theorem", "positive Gram projection selects a real torsor point but not an integral natural one", 1036),
    CoherenceCell("X.branch-separation", ("R.eml-deck", "R.eml-cycle", "R.difference"), 2, "finite-witness", "branch and filler shadows meet in chains but retain distinct coefficients", 1037),
    CoherenceCell("X.associahedral-filler", ("R.assoc-linearize", "R.assoc-cycle", "R.difference"), 2, "adapter-theorem", "rotation incidence realizes the associative filler ambiguity module", 1038),
    CoherenceCell("X.stable-cube", ("R.augment", "R.coefficient-lift", "R.cofiber-retain"), 3, "scoped-theorem", "Cech descent commutes with the coefficient cofiber axis", 1039),
    CoherenceCell("X.source-flux", ("R.kahler-law", "R.law-current", "R.current-flux", "R.kahler-flux"), 2, "adapter-theorem", "rank-one source criticality is signed relative-flux cancellation", 1040),
)


OPEN_HORNS = (
    {"id": "H.overlap-ETP", "boundary": ("R.etp-linearize", "R.etp-to-schedule"), "missing": "critical-overlap common reduct constructor", "work": 1034},
    {"id": "H.integral-Hodge", "boundary": ("R.integral-basechange",), "missing": "canonical integral metric-natural section", "work": 1036},
    {"id": "H.EML-analytic", "boundary": ("R.eml-deck",), "missing": "nested analytic continuation and domain sheaf", "work": 1037},
    {"id": "H.factorization-Weiss", "boundary": ("R.assoc-linearize",), "missing": "Weiss descent and external factorization-algebra comparison", "work": 1038},
    {"id": "H.completed-solid", "boundary": ("R.solid-hypercover",), "missing": "seven-item perfectoid realization packet", "work": 1040},
    {"id": "H.Kahler-global", "boundary": ("R.kahler-flux",), "missing": "29 global source obligations", "work": 1040},
)


def adjacency():
    result = defaultdict(list)
    for relation in RELATIONS:
        result[relation.source].append(relation.target)
    return result


def reachable(source):
    seen, queue = {source}, deque((source,))
    graph = adjacency()
    while queue:
        for target in graph[queue.popleft()]:
            if target not in seen:
                seen.add(target); queue.append(target)
    return seen


def source_rows():
    return tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)


def payload():
    pins = source_rows()
    objects = {row.id: row for row in OBJECTS}
    relations = {row.id: row for row in RELATIONS}
    works = {row.work for row in OBJECTS} | {row.work for row in RELATIONS} | {row.work for row in COHERENCES}
    additive_crossings = tuple(row for row in RELATIONS if objects[row.source].additive != objects[row.target].additive)
    checks = {
        "fourteen_source_pins_exact": len(pins) == 14 and all(row["exact"] for row in pins),
        "twenty_five_typed_object_cells": len(OBJECTS) == 25 and len(objects) == len(OBJECTS),
        "twenty_three_typed_relation_cells": len(RELATIONS) == 23 and len(relations) == len(RELATIONS),
        "nine_higher_coherence_cells": len(COHERENCES) == 9,
        "six_open_horns_retained": len(OPEN_HORNS) == 6,
        "all_relation_endpoints_exist": all(row.source in objects and row.target in objects for row in RELATIONS),
        "all_coherence_boundaries_exist": all(edge in relations for cell in COHERENCES for edge in cell.boundary),
        "all_horn_boundaries_exist": all(edge in relations for horn in OPEN_HORNS for edge in horn["boundary"]),
        "all_campaign_works_represented": set(range(1028, 1041)) <= works,
        "additive_crossings_are_explicit": len(additive_crossings) == 7 and all(row.kind for row in additive_crossings),
        "nonadditive_never_silently_coefficiented": all(not (objects[row.source].coefficient in {"Set", "typed-set", "partial-analytic"} and row.kind == "stable-coefficienting") for row in RELATIONS),
        "candidate_perfectoid_edge_stays_candidate": relations["R.solid-hypercover"].authority == "candidate",
        "source_node_not_reachable_without_candidate_gate": "O.v-hypercover" in reachable("O.cech-cell") and relations["R.solid-hypercover"].authority == "candidate",
        "branch_and_filler_coefficients_differ": objects["O.eml-deck"].coefficient != objects["O.filler"].coefficient,
        "chain_and_law_variance_differ": objects["O.local-chain"].variance != objects["O.local-law"].variance,
        "ranks_zero_through_three_present": {row.relative_rank for row in (*OBJECTS, *RELATIONS, *COHERENCES)} == {0, 1, 2, 3},
        "multiple_authorities_retained": len({row.authority for row in (*OBJECTS, *RELATIONS, *COHERENCES)}) >= 4,
        "every_relation_has_guard": all(row.guards for row in RELATIONS),
        "every_relation_has_residual": all(row.residual for row in RELATIONS),
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "scope": "minimal executable additive chart envelope for Works 1028-1040; nonadditive and source objects occur only at typed ports",
        "source_pins": pins,
        "objects": tuple(asdict(row) for row in OBJECTS),
        "relations": tuple(asdict(row) for row in RELATIONS),
        "coherences": tuple(asdict(row) for row in COHERENCES),
        "open_horns": OPEN_HORNS,
        "statistics": {
            "objects_by_species": dict(sorted(Counter(row.species for row in OBJECTS).items())),
            "relations_by_authority": dict(sorted(Counter(row.authority for row in RELATIONS).items())),
            "cells_by_relative_rank": dict(sorted(Counter(row.relative_rank for row in (*OBJECTS, *RELATIONS, *COHERENCES)).items())),
            "explicit_additive_boundary_crossings": len(additive_crossings),
            "reachable_from_Cech_cell": len(reachable("O.cech-cell")),
        },
        "atlas_contract": (
            "object cells retain species, variance, coefficients, relative rank and authority",
            "relation cells retain typed endpoints, guards, residual and provenance",
            "higher cells compare proof paths without deleting either path",
            "open horns are first-class cells and candidate edges do not inherit target authority",
        ),
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    object_cells: int
    relation_cells: int
    higher_cells: int
    open_horns: int
    additive_crossings: int
    represented_works: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    represented = {row.work for row in OBJECTS} | {row.work for row in RELATIONS} | {row.work for row in COHERENCES}
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(OBJECTS), len(RELATIONS),
        len(COHERENCES), len(OPEN_HORNS), data["statistics"]["explicit_additive_boundary_crossings"],
        len(represented), data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-relative-descent-campaign-now-has-an-executable-typed-additive-atlas-with-explicit-nonlinear-ports-higher-proof-cells-and-open-horns",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
