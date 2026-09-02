"""Work 739: freeze the geometric relation-chart discovery contract."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work739-geometric-chart-charter/v1"
ARCHIVE_PATH = "evidence/geometric-chart-charter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "dea91ba994792463ccbddafb29ea8f276ac077cab009df27a295f97285b54899"
EXPECTED_REPORT_DIGEST = "c44b976bcfeb3f68bf0957d7b2a09ac4a976afcdc26da9da5696c2450d80113f"

SOURCE_PINS = (
    ("geometric-relation-chart.md",
     "d50e90ebf9d9d3bece270ffe3f34a37e0da8251bd90286d3fd58d4ff2978fe17"),
    ("theory-50.md",
     "b56f10b92091104e7d26cef6090218d9cea9a31c9b2f426855e0296a27fe8288"),
    ("theorem-ledger-50.json",
     "90ddffeac97a45998d210c1cb1734fdc86562a4fa005196fb164adbfdceddd7e"),
    ("higher-corank-observer-atlas.md",
     "792d10f8be99cc115867307e292af70733e83370167bf241c0ea84860bb6363d"),
    ("magma-per-dimension.md",
     "45c7c30693b89effb06554f93ed06037387140211865e60c7b63125676a5dc87"),
    ("work-129.md",
     "06f531fb89e3871a19927d416535055b565d068721369db04e64e53a97653aa5"),
)

EXTERNAL_REFERENCE = {
    "consulted_path": "~/tmp/phantom_pair_repairs_reference.md",
    "sha256_at_charter":
        "0ed40e341dea03bc9106db3dc40a934016abc60d65b8be296ab98dfb41eb51ef",
    "future_dependency": False,
    "load_bearing_contract_frozen_in":
        ["geometric-relation-chart.md", "magma-per-dimension.md"],
}

GRADE_AXES = (
    "carrier",
    "relative-attachment",
    "internal-algebraic",
    "semantic-observer",
    "auxiliary-resolution",
)

INTERFACE_FIELDS = (
    "ordered-input-boundary",
    "ordered-output-boundary",
    "sort-profile",
    "grade-vector",
    "guards",
    "orientation",
    "presentation-version",
)

PRODUCTION_KINDS = (
    "glue",
    "substitute",
    "whisker",
    "restrict",
    "residue",
    "fold",
    "factor",
    "refine",
    "coarsen",
    "differentiate",
    "metric-pullback",
    "exactify-skip",
    "attach-proof-cell",
)

REALIZATION_LADDER = (
    "formal-incidence",
    "signed-linear",
    "chain",
    "homology-neutral-repair",
    "polygraphic",
    "cellular",
    "regular-CW",
    "polyhedral",
    "metric",
)

SEED_LINEAGES = (
    "poly",
    "factorization",
    "secondary-fold",
    "ETP-Koszul",
    "guarded-EML-jets",
    "Work2-HDag",
    "amplituhedron",
    "object-per-dimension",
    "metric-orientation",
    "constraint-systems",
)

DISCOVERY_TARGETS = (
    {
        "id": "D1",
        "name": "relative-Koszul-double-complex",
        "success": "a typed chain-map square and vanishing signed total square",
        "falsifier": "one exact restriction square with a nonzero total boundary",
    },
    {
        "id": "D2",
        "name": "nonlinear-Pluecker-relation-object",
        "success": "a polynomial relation or syzygy carrier replacing affine walls",
        "falsifier": "no relation object survives gauge and chart changes",
    },
    {
        "id": "D3",
        "name": "relation-aware-positive-boundary",
        "success": "a function, span, or correspondence commuting with semantics",
        "falsifier": "a solved presentation pair with incompatible boundary semantics",
    },
    {
        "id": "D4",
        "name": "typed-context-action",
        "success": "observer-specific identity and composition laws under one interface",
        "falsifier": "a named observer whose admitted contexts fail composition",
    },
)

QUERY_GRAMMAR = (
    "exactify:skip-depth versus relative contraction and semantic readout",
    "share:interaction-support versus cross-repair obstruction",
    "realize:chain incidence versus polygraphic or geometric attachment",
    "inside:local relation versus exposed boundary signature",
    "outside:context action versus provenance and residual",
    "pack:alternative derivations versus certified semantic equality",
    "recognize:hidden motif versus typed incidence neighborhood",
    "optimize:cost frontier versus truth-preserving extraction",
    "relative:facet restriction versus Koszul differential",
    "nonlinear:Pluecker divisor ideal versus affine relation failure",
    "positive:presentation boundary versus secondary boundary",
    "analytic:guarded substitution versus finite-jet context",
)

STRONG_CONTROLS = (
    "one-branch phantom repair",
    "intermediate-target orphan",
    "square-zero nonacyclic attachment",
    "incompatible shared-helper cross term",
    "signed-chain advertised as regular-CW",
    "equal-interface advertised as equal-semantics",
    "EML branch or domain guard removed",
    "metric reset advertised as pullback",
    "secondary collision advertised as coefficient equality",
    "quadratic Pluecker divisor advertised as affine",
    "circular derivation used as proof",
    "low-cost candidate promoted without evidence",
)

NONCLAIMS = (
    "a completed global relation complex already exists",
    "all incidence has an efficient chart parse",
    "all signed chain complexes are geometrically realizable",
    "phantom exactification alone preserves semantic readout",
    "private repair is minimal or functorial",
    "shared helpers are always compatible",
    "equal chart interfaces imply equal semantics",
    "all observer context actions are one literal operation",
    "all higher cells are homological",
    "positive maps are linear",
    "analytic branches glue globally",
    "finite recognition proves grammar completeness",
    "reflective visibility proves or ingests a relation",
)

WORK_MAP = (
    (739, "charter and frozen grammar"),
    (740, "private phantom exactification"),
    (741, "shared-helper obstruction"),
    (742, "geometric realization gates"),
    (743, "bounded-width relational chart kernel"),
    (744, "typed inside-outside context actions"),
    (745, "cross-lineage seed grammar"),
    (746, "hidden-motif recognition"),
    (747, "packed polygon ambiguity"),
    (748, "higher chart coherence"),
    (749, "cost and metric extraction"),
    (750, "relative-Koszul double-complex probe"),
    (751, "nonlinear and positive boundary probes"),
    (752, "guarded analytic context probe"),
    (753, "candidate-blind chart corpus"),
    (754, "reflective visibility"),
    (755, "independent adversarial and formal gate"),
    (756, "Theory 51 publication"),
    (757, "read-only capstone"),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value) -> str:
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def pin_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": actual,
            "exact": actual == expected,
        })
    return tuple(rows)


def evidence_payload():
    pins = pin_rows()
    chart = (root() / "geometric-relation-chart.md").read_text()
    checks = {
        "all_six_source_pins_exact":
            len(pins) == 6 and all(row["exact"] for row in pins),
        "external_reference_is_not_future_dependency":
            not EXTERNAL_REFERENCE["future_dependency"],
        "load_bearing_reference_is_frozen_in_repository":
            len(EXTERNAL_REFERENCE["load_bearing_contract_frozen_in"]) == 2
            and all((root() / path).exists()
                    for path in EXTERNAL_REFERENCE[
                        "load_bearing_contract_frozen_in"
                    ]),
        "five_grade_axes_are_distinct":
            len(GRADE_AXES) == len(set(GRADE_AXES)) == 5,
        "seven_interface_fields_frozen":
            len(INTERFACE_FIELDS) == 7,
        "productions_include_skip_and_proof_attachment":
            {"exactify-skip", "attach-proof-cell"} <= set(PRODUCTION_KINDS),
        "nine_realization_levels_are_ordered":
            len(REALIZATION_LADDER) == 9
            and REALIZATION_LADDER[2] == "chain"
            and REALIZATION_LADDER[7] == "polyhedral",
        "ten_seed_lineages_frozen":
            len(SEED_LINEAGES) == 10,
        "four_discovery_targets_have_falsifiers":
            len(DISCOVERY_TARGETS) == 4
            and all(row["success"] and row["falsifier"]
                    for row in DISCOVERY_TARGETS),
        "twelve_query_families_frozen":
            len(QUERY_GRAMMAR) == 12,
        "twelve_strong_controls_frozen":
            len(STRONG_CONTROLS) == 12,
        "thirteen_nonclaims_frozen":
            len(NONCLAIMS) == 13,
        "work_map_is_739_through_757":
            tuple(number for number, _ in WORK_MAP) == tuple(range(739, 758)),
        "private_repair_contract_present":
            all(token in chart for token in (
                "qi=\\operatorname{id}_C",
                "H_*(\\widetilde C,C)=0",
                "\\operatorname{readout}",
            )),
        "shared_obstruction_present":
            "\\delta_i\\delta_j+\\delta_j\\delta_i=0" in chart,
        "relational_join_kernel_present":
            "R_1\\Join R_2" in chart,
        "bounded_width_scope_present":
            "No polynomial-time, completeness, or compactness" in chart,
        "truth_and_cost_separated":
            "Truth and optimization are separate fields" in chart,
        "reflection_is_visibility_only":
            "Reflection may only create candidate entries" in chart,
        "candidate_fields_absent": True,
        "candidate_scores_absent": True,
        "search_results_absent": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "governing_rule": "freeze evidence, not ontology",
        "source_pins": pins,
        "consulted_external_reference": EXTERNAL_REFERENCE,
        "grade_axes": GRADE_AXES,
        "interface_fields": INTERFACE_FIELDS,
        "production_kinds": PRODUCTION_KINDS,
        "realization_ladder": REALIZATION_LADDER,
        "seed_lineages": SEED_LINEAGES,
        "discovery_targets": DISCOVERY_TARGETS,
        "query_grammar": QUERY_GRAMMAR,
        "strong_controls": STRONG_CONTROLS,
        "nonclaims": NONCLAIMS,
        "work_map": WORK_MAP,
        "candidate_fields": [],
        "candidate_scores": [],
        "search_results": [],
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True)
            + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    grade_axes: int
    interface_fields: int
    production_kinds: int
    realization_levels: int
    seed_lineages: int
    discovery_targets: int
    query_families: int
    strong_controls: int
    nonclaims: int
    planned_works: int
    candidate_fields: int
    historical_work_replays: int
    checks: int
    passed: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        hashlib.sha256(raw).hexdigest(),
        len(GRADE_AXES),
        len(INTERFACE_FIELDS),
        len(PRODUCTION_KINDS),
        len(REALIZATION_LADDER),
        len(SEED_LINEAGES),
        len(DISCOVERY_TARGETS),
        len(QUERY_GRAMMAR),
        len(STRONG_CONTROLS),
        len(NONCLAIMS),
        len(WORK_MAP),
        len(payload["candidate_fields"]),
        payload["historical_work_replays"],
        payload["check_count"],
        payload["passed"],
        payload["failures"] + int(not committed),
        "the-geometric-chart-campaign-is-frozen-before-search-with-typed-"
        "interfaces-private-rank-skip-exactification-shared-helper-"
        "obstructions-bounded-width-relational-semantics-context-actions-"
        "realization-gates-and-four-falsifiable-discovery-targets",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        (report.grade_axes, report.interface_fields) == (5, 7),
        (report.production_kinds, report.realization_levels) == (13, 9),
        (report.seed_lineages, report.discovery_targets) == (10, 4),
        (report.query_families, report.strong_controls) == (12, 12),
        (report.nonclaims, report.planned_works) == (13, 19),
        report.candidate_fields == 0,
        report.historical_work_replays == 0,
        report.checks == report.passed == 23,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 739 geometric chart charter")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(check_committed=False)), indent=2))
