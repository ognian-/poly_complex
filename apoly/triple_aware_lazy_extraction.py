"""Work 253: triple-aware extraction from real lazy cellular projections.

Five projections of the Work-249 triangle family trade representation depth
against recomputation.  Queries filter exact interfaces—including formal H,
genuine triple shape, provenance, coefficient transport, and oriented/Stokes
admission—before declared costs run.  The cheapest weak candidate is rejected
by triple queries; different costs choose different valid projections.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from . import dynamic_higher_descent_geometry as geometry
from . import lazy_intrinsic_triangle_family as lazy


WORK253_IDENTIFIER = "Coh_poly/work253-triple-aware-lazy-extraction/v1"
EXPECTED_REPORT_DIGEST = "1bc5b9516a2c3921559700e914bd3d2dcef5ab7cdd31832647ba151b0b4275fa"
SOURCE_PINS = (
    ("apoly/lazy_intrinsic_triangle_family.py",
     "6051f925c56c6fe72020ce4296f43ed215958913822d2ce522315f48f0378cdf"),
    ("apoly/dynamic_higher_descent_geometry.py",
     "13d4af3bc56c562b3471fdcb6edf906da44080448d4e44c9f8c748c8256da096"),
    ("apoly/lazy_coherence_extraction.py",
     "dbb11455ad04c0f96d4411792c1a0adb884a3594726c7a510c225dc9679a43c4"),
)
LEGACY_REPORT_PIN = (
    "Coh_poly/work238-lazy-coherence-extraction/v1",
    "c2493202620e1ad8f98210b36f75733c4b8d2eeea46acddb8e12aa74a461240f",
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _canonical(value: object) -> object:
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class Candidate:
    identifier: str
    representation: str
    projected_roles: tuple[str, ...]
    stored_cells_per_index: int
    opaque_recompute_cost: int
    admission_cells: int
    selected_route_unit_length: int
    ambient_size: int
    ambient_iterations: int
    exact_endpoint_semantics: bool
    lazy_indexed_interface: bool
    closed_overlap_gluing: bool
    direct_q: bool
    child_q: bool
    paste_constructor: bool
    child_provenance: bool
    secondary_h: bool
    genuine_triple_overlap: bool
    coefficient_h_transport: bool
    oriented_face_admission: bool
    discrete_stokes_admission: bool
    dynamic_geometry_features: bool
    evidence_identifier: str
    digest: str


def _candidate(identifier, representation, roles, stored, recompute, admission,
               route, **interfaces):
    defaults = dict(
        exact_endpoint_semantics=True, lazy_indexed_interface=True,
        closed_overlap_gluing=True, direct_q=False, child_q=False,
        paste_constructor=False, child_provenance=False, secondary_h=False,
        genuine_triple_overlap=False, coefficient_h_transport=False,
        oriented_face_admission=False, discrete_stokes_admission=False,
        dynamic_geometry_features=True,
    )
    defaults.update(interfaces)
    return _seal(Candidate(
        identifier, representation, tuple(roles), stored, recompute, admission,
        route, 10**12, 0, **defaults,
        evidence_identifier="Work249/lazy-family+Work252/dynamic-geometry",
        digest="",
    ))


def candidates() -> tuple[Candidate, ...]:
    return (
        _candidate("collapsed-lazy", "collapsed tree retaining endpoint path",
                   ("Q02",), 1, 8, 0, 1, direct_q=True),
        _candidate("direct-lazy", "opaque direct Q macro",
                   ("Q02",), 1, 5, 0, 1, direct_q=True),
        _candidate("pasted-lazy", "Q01,Q12 and paste provenance",
                   ("Q01", "Q12", "paste", "provenance"), 2, 2, 0, 2,
                   child_q=True, paste_constructor=True, child_provenance=True),
        _candidate("formal-triple-lazy", "direct, pasted, and formal H",
                   ("Q01", "Q12", "Q02", "paste", "H", "provenance"),
                   4, 1, 0, 1, direct_q=True, child_q=True,
                   paste_constructor=True, child_provenance=True,
                   secondary_h=True, genuine_triple_overlap=True,
                   coefficient_h_transport=True),
        _candidate("admitted-intrinsic-triple-lazy",
                   "full oriented cellular/Stokes triangle",
                   ("Q01", "Q12", "Q02", "paste", "H", "provenance",
                    "orientation", "Stokes-admission"),
                   4, 0, 1, 1, direct_q=True, child_q=True,
                   paste_constructor=True, child_provenance=True,
                   secondary_h=True, genuine_triple_overlap=True,
                   coefficient_h_transport=True, oriented_face_admission=True,
                   discrete_stokes_admission=True),
    )


INTERFACES = (
    "exact_endpoint_semantics", "lazy_indexed_interface", "closed_overlap_gluing",
    "direct_q", "child_q", "paste_constructor", "child_provenance",
    "secondary_h", "genuine_triple_overlap", "coefficient_h_transport",
    "oriented_face_admission", "discrete_stokes_admission",
    "dynamic_geometry_features",
)


@dataclass(frozen=True, slots=True)
class Query:
    identifier: str
    required_interfaces: tuple[str, ...]
    admitted_candidates: tuple[str, ...]
    rejected_candidates: tuple[str, ...]
    rejection_reasons: tuple[tuple[str, tuple[str, ...]], ...]
    type_filter_precedes_cost: bool


def query(identifier: str, rows: tuple[Candidate, ...],
          *required: str) -> Query:
    admitted, rejected, reasons = [], [], []
    for row in rows:
        missing = tuple(field for field in required if not getattr(row, field))
        if missing:
            rejected.append(row.identifier); reasons.append((row.identifier, missing))
        else:
            admitted.append(row.identifier)
    return Query(identifier, tuple(required), tuple(admitted), tuple(rejected),
                 tuple(reasons), True)


def queries(rows: tuple[Candidate, ...]) -> tuple[Query, ...]:
    base = ("exact_endpoint_semantics", "lazy_indexed_interface",
            "closed_overlap_gluing")
    return (
        query("endpoint-lazy", rows, *base),
        query("recomposable-lazy", rows, *base, "child_q", "paste_constructor",
              "child_provenance"),
        query("formal-triple-lazy", rows, *base, "direct_q", "child_q",
              "paste_constructor", "child_provenance", "secondary_h",
              "genuine_triple_overlap"),
        query("coefficient-triple-lazy", rows, *base, "secondary_h",
              "genuine_triple_overlap", "coefficient_h_transport"),
        query("admitted-stokes-triple-lazy", rows, *base, "direct_q", "child_q",
              "paste_constructor", "child_provenance", "secondary_h",
              "genuine_triple_overlap", "coefficient_h_transport",
              "oriented_face_admission", "discrete_stokes_admission"),
    )


@dataclass(frozen=True, slots=True)
class CostAlgebra:
    identifier: str
    storage_weight: int
    recompute_weight: int
    admission_weight: int
    route_weight: int
    target: str
    canonical_from_semantics: bool
    measured_hardware_cost: bool


COSTS = (
    CostAlgebra("compact-storage", 8, 1, 2, 1,
                "small stored representation", False, False),
    CostAlgebra("reuse-diagnostic", 1, 8, 1, 0,
                "avoid opaque recomputation and retain diagnosis", False, False),
)


def score(row: Candidate, cost: CostAlgebra) -> int:
    return (row.stored_cells_per_index * cost.storage_weight
            + row.opaque_recompute_cost * cost.recompute_weight
            + row.admission_cells * cost.admission_weight
            + row.selected_route_unit_length * cost.route_weight)


@dataclass(frozen=True, slots=True)
class Extraction:
    query: str
    cost_algebra: str
    admitted_candidates: tuple[str, ...]
    scores: tuple[tuple[str, int], ...]
    winner: str | None
    cheapest_untyped_candidate: str
    cheapest_untyped_score: int
    cheapest_untyped_rejected: bool
    typing_precedes_cost: bool
    winner_canonical: bool


def extract(q: Query, rows: tuple[Candidate, ...], cost: CostAlgebra) -> Extraction:
    admitted = tuple(row for row in rows if row.identifier in q.admitted_candidates)
    scores = tuple((row.identifier, score(row, cost)) for row in admitted)
    winner = min(scores, key=lambda item: (item[1], item[0]))[0] if scores else None
    all_scores = tuple((row.identifier, score(row, cost)) for row in rows)
    cheapest = min(all_scores, key=lambda item: (item[1], item[0]))
    return Extraction(q.identifier, cost.identifier, q.admitted_candidates, scores,
                      winner, cheapest[0], cheapest[1],
                      cheapest[0] not in q.admitted_candidates,
                      True, False)


@dataclass(frozen=True, slots=True)
class Controls:
    predecessor_report_replayed: bool
    type_failure_replaced_by_cost_penalty: bool
    geometry_replaces_triple_type: bool
    formal_h_called_stokes_admitted: bool
    one_winner_frozen_globally: bool
    cost_canonical_from_semantics: bool
    hardware_performance_claimed: bool
    ambient_materialized: bool


@dataclass(frozen=True, slots=True)
class Work253Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    legacy_report_pin: tuple[str, str]
    candidates: tuple[Candidate, ...]
    queries: tuple[Query, ...]
    costs: tuple[CostAlgebra, ...]
    extractions: tuple[Extraction, ...]
    controls: Controls
    source_lazy_report_identifier: str
    source_lazy_report_digest: str
    source_geometry_report_identifier: str
    source_geometry_report_digest: str
    triple_query_count: int
    real_full_triple_candidate_count: int
    ambient_iterations: int
    conclusion: str
    digest: str


def build_work253_report() -> Work253Report:
    lazy_source = lazy.self_check()
    geometry_source = geometry.self_check()
    rows = candidates()
    qs = queries(rows)
    extractions = tuple(extract(q, rows, cost) for q in qs for cost in COSTS)
    return _seal(Work253Report(
        WORK253_IDENTIFIER, SOURCE_PINS,
        all(_sha(path) == expected for path, expected in SOURCE_PINS),
        LEGACY_REPORT_PIN, rows, qs, COSTS, extractions,
        Controls(False, False, False, False, False, False, False, False),
        lazy_source.identifier, lazy_source.digest,
        geometry_source.identifier, geometry_source.digest,
        3, sum(row.genuine_triple_overlap for row in rows),
        sum(row.ambient_iterations for row in rows),
        "triple and semantic admission filter real lazy projections before target-dependent geometry-aware cost",
        "",
    ))


def verify_work253_report(report: Work253Report) -> bool:
    q = {row.identifier: row for row in report.queries}
    e = {(row.query, row.cost_algebra): row for row in report.extractions}
    return (
        report.identifier == WORK253_IDENTIFIER and report.source_pins_ok
        and report.legacy_report_pin == LEGACY_REPORT_PIN
        and len(report.candidates) == 5 and len(report.queries) == 5
        and all(row.ambient_size == 10**12 and row.ambient_iterations == 0
                and row.lazy_indexed_interface and row.closed_overlap_gluing
                for row in report.candidates)
        and q["endpoint-lazy"].admitted_candidates
        == tuple(row.identifier for row in report.candidates)
        and q["recomposable-lazy"].admitted_candidates
        == ("pasted-lazy", "formal-triple-lazy", "admitted-intrinsic-triple-lazy")
        and q["formal-triple-lazy"].admitted_candidates
        == ("formal-triple-lazy", "admitted-intrinsic-triple-lazy")
        and q["coefficient-triple-lazy"].admitted_candidates
        == ("formal-triple-lazy", "admitted-intrinsic-triple-lazy")
        and q["admitted-stokes-triple-lazy"].admitted_candidates
        == ("admitted-intrinsic-triple-lazy",)
        and e[("endpoint-lazy", "compact-storage")].winner == "direct-lazy"
        and e[("endpoint-lazy", "reuse-diagnostic")].winner
        == "admitted-intrinsic-triple-lazy"
        and e[("formal-triple-lazy", "compact-storage")].winner
        == "formal-triple-lazy"
        and e[("formal-triple-lazy", "reuse-diagnostic")].winner
        == "admitted-intrinsic-triple-lazy"
        and all(e[(name, cost.identifier)].winner == "admitted-intrinsic-triple-lazy"
                for name in ("admitted-stokes-triple-lazy",)
                for cost in COSTS)
        and all(row.type_filter_precedes_cost for row in report.queries)
        and all(row.typing_precedes_cost and not row.winner_canonical
                for row in report.extractions)
        and e[("formal-triple-lazy", "compact-storage")].cheapest_untyped_rejected
        and e[("formal-triple-lazy", "compact-storage")].cheapest_untyped_candidate
        == "direct-lazy"
        and report.triple_query_count == 3
        and report.real_full_triple_candidate_count == 2
        and report.ambient_iterations == 0
        and not any(asdict(report.controls).values())
        and all(not row.canonical_from_semantics and not row.measured_hardware_cost
                for row in report.costs)
        and report.digest == _digest(replace(report, digest=""))
    )


def self_check() -> Work253Report:
    report = build_work253_report()
    if not verify_work253_report(report):
        raise AssertionError("Work-253 triple-aware extraction failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
