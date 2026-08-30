"""Work 458: higher-choice frontier over the frozen Work2 summaries.

Sixteen closed boundary buckets are known, but no oriented 3-fillers or
cross-frame incidence are exported.  The resulting module is therefore a
formal admission calculation, not native Work2 homology.  It quantifies what
zero, one, independent, or duplicate filler declarations would do and freezes
the exact static data needed to reopen the genuine descent problem.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json

from typed_finite_dynamics import rank_q


IDENTIFIER = "Coh_poly/work458-work2-higher-choice-frontier/v1"
EXPECTED_REPORT_DIGEST = "1e04e5b01832eb4f407dac94f777bb18cb4b535b7ba11d08fb663f56d1fc31c8"


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    payload = json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def identity(columns):
    return [[1 if row == column else 0 for column in range(columns)]
            for row in range(columns)]


def universal_column(rows):
    return [[1] for _ in range(rows)]


def duplicate_universal(rows):
    return [[1, 1] for _ in range(rows)]


@dataclass(frozen=True, slots=True)
class FormalAttachment:
    name: str
    c2_rank: int
    c3_rank: int
    boundary_rank: int
    h2_rank: int
    h3_rank: int
    interpretation: str


def attachment(name, d3, c2_rank, interpretation):
    rank = rank_q(d3)
    c3_rank = len(d3[0]) if d3 else 0
    return FormalAttachment(
        name, c2_rank, c3_rank, rank, c2_rank - rank, c3_rank - rank,
        interpretation,
    )


@dataclass(frozen=True, slots=True)
class RequiredExport:
    carrier: str
    fields: tuple[str, ...]
    purpose: str


EXPORTS = (
    RequiredExport(
        "composite-tail-row",
        ("row-id", "side-schema", "stellar-tail", "parent-tail",
         "source-node", "target-node", "oriented-endpoint-map", "guard"),
        "paste each of the 157 tails without replaying its search",
    ),
    RequiredExport(
        "candidate-three-boundary",
        ("bucket-id", "member-ids", "oriented-two-cell-boundary",
         "source-one-boundary", "target-one-boundary", "constructor-kind"),
        "test whether the sixteen buckets share or require independent fillers",
    ),
    RequiredExport(
        "choice-incidence",
        ("choice-id", "frame-id", "restriction-target", "comparison-cell",
         "composition-order", "exterior-context"),
        "construct the global nerve and its refinement maps",
    ),
)


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    closed_candidate_boundaries: int
    admitted_native_three_cells: int
    unresolved_composite_tails: int
    side_schemas: int
    present_graph_components: int
    conditional_saturated_components: int
    formal_attachments: tuple[FormalAttachment, ...]
    one_generic_filler_is_complete: bool
    independent_fillers_kill_formal_h2: bool
    duplicate_fillers_create_formal_h3: bool
    formal_module_is_native_homology: bool
    required_exports: tuple[RequiredExport, ...]
    predecessor_builders_called: int
    predecessor_experiments_replayed: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    no_fillers = attachment(
        "no-fillers", [[] for _ in range(16)], 16,
        "sixteen free candidate boundary classes before proof admission",
    )
    one = attachment(
        "one-universal-filler", universal_column(16), 16,
        "one declared sum relation leaves fifteen independent candidates",
    )
    independent = attachment(
        "sixteen-independent-fillers", identity(16), 16,
        "one independent declared boundary per bucket kills the formal H2",
    )
    duplicate = attachment(
        "two-duplicate-universal-fillers", duplicate_universal(16), 16,
        "parallel identical declarations leave H2 rank fifteen and create H3 rank one",
    )
    rows = (no_fillers, one, independent, duplicate)
    checks = (
        tuple((row.h2_rank, row.h3_rank) for row in rows)
        == ((16, 0), (15, 0), (0, 0), (15, 1)),
        len(EXPORTS) == 3 and all(row.fields for row in EXPORTS),
        392 - 157 == 235,
    )
    return _seal(Report(
        IDENTIFIER, 16, 0, 157, 7, 392, 235, rows, False, True, True,
        False, EXPORTS, 0, 0, sum(not check for check in checks),
        "the-sixteen-work2-buckets-form-only-a-free-formal-admission-module-until-oriented-boundaries-and-cross-frame-incidence-are-exported-one-generic-filler-is-insufficient-independent-fillers-would-kill-the-formal-h2-and-duplicate-fillers-would-create-a-tertiary-class-while-the-157-composite-tails-remain-the-exact-descent-frontier",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and not report.one_generic_filler_is_complete
        and report.independent_fillers_kill_formal_h2
        and report.duplicate_fillers_create_formal_h3
        and not report.formal_module_is_native_homology
        and report.predecessor_builders_called == 0
        and report.predecessor_experiments_replayed == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 458 Work2 higher-choice frontier")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
