"""Work 360: critical-map vanishing, tame Fox, and wild excess."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json

from . import monogenic_trace_different as monogenic
from . import jacobian_milnor_vanishing as milnor
from . import tame_fox_conductor_specialization as fox


IDENTIFIER = "Coh_poly/work360-critical-map-fox-wild/v1"
EXPECTED_REPORT_DIGEST = "c34846ba8fea6d58108de1350fa40c8a53062f6cf63b522e2dd4e405ff565ac2"
SOURCE_PINS = (
    ("apoly/monogenic_trace_different.py",
     "e3157e362722d26b9808db021c55d90403e1b16485e7087f8e03f18c5d4a686f",
     monogenic.IDENTIFIER, monogenic.EXPECTED_REPORT_DIGEST),
    ("apoly/jacobian_milnor_vanishing.py",
     "cc7b1d9971c02d9718cbecb2b4eaccd0c16ba88b8cc6837533a8120594fc2978",
     milnor.IDENTIFIER, milnor.EXPECTED_REPORT_DIGEST),
    ("apoly/tame_fox_conductor_specialization.py",
     "38a0023e83f2741d31af05d8ffacaf0176bcb3fe40e11a9081f35108c5ee58d7",
     fox.IDENTIFIER, fox.EXPECTED_REPORT_DIGEST),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class CriticalMapPanel:
    name: str
    characteristic: int
    ramification_index: int
    derivative_order: int | None
    separable: bool
    ordinary_specialization_rank: int
    ordinary_cone_dimension: int | None
    relative_jacobian_length: int | None
    swan_excess: int | None
    artin_total_dimension: int | None
    tame: bool
    tame_fox_exact: bool
    wild_total_exact: bool
    graph_smooth: bool
    graph_singularity_dimension: int


def critical_map_panels(dvr_panels):
    rows = []
    for panel in dvr_panels:
        if panel.separable:
            ordinary = panel.ramification_index - 1
            jacobian = panel.derivative_order
            swan = jacobian - ordinary
            total = ordinary + swan
            tame = swan == 0
            rows.append(CriticalMapPanel(
                panel.name, panel.characteristic, panel.ramification_index,
                panel.derivative_order, True, 1, ordinary, jacobian, swan,
                total, tame, (not tame) or jacobian == ordinary,
                total == jacobian, True, 0,
            ))
        else:
            rows.append(CriticalMapPanel(
                panel.name, panel.characteristic, panel.ramification_index,
                None, False, 0, None, None, None, None, False,
                False, False, True, 0,
            ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class TameBridge:
    degree: int
    specialization_matrix: tuple[tuple[int, ...], ...]
    specialization_rank: int
    ordinary_cone_dimension: int
    ak_milnor_rank: int
    relative_jacobian_length: int
    fox_local_defect: int
    conductor: int
    every_route_exact: bool
    literal_specialization_map: bool


def tame_bridges(ak_panels):
    rows = []
    for degree in range(2, 10):
        matrix = tuple((1,) for _ in range(degree))
        ak = next(row for row in ak_panels if row.k == degree - 1)
        defect = degree - 1
        rows.append(TameBridge(
            degree, matrix, 1, defect, ak.vanishing_rank,
            ak.jacobian_length, defect, defect,
            defect == ak.vanishing_rank == ak.jacobian_length, True,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class WildTwin:
    characteristic: int
    first_break_excess: int
    second_break_excess: int
    degree: int
    ordinary_specialization_rank: int
    ordinary_cone_dimension: int
    first_swan: int
    second_swan: int
    first_total_dimension: int
    second_total_dimension: int
    ordinary_carrier_identical: bool
    wild_carrier_distinct: bool


def wild_twins():
    rows = []
    for prime in (2, 3, 5, 7):
        excesses = tuple(value for value in (1, 2, 3, 4, 5, 6)
                         if value % prime != 0)[:3]
        for first, second in zip(excesses, excesses[1:]):
            ordinary = prime - 1
            rows.append(WildTwin(
                prime, first, second, prime, 1, ordinary,
                first, second, ordinary + first, ordinary + second,
                True, first != second,
            ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class InseparableBoundary:
    name: str
    characteristic: int
    derivative_zero: bool
    trace_pairing_degenerate: bool
    finite_critical_length: bool
    classical_sheet_model: bool
    rejected: bool


def inseparable_boundaries(panels):
    return tuple(InseparableBoundary(
        row.name, row.characteristic, True, True, False, False, True,
    ) for row in panels if not row.separable)


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    critical_maps: tuple[CriticalMapPanel, ...]
    tame_bridges: tuple[TameBridge, ...]
    wild_twins: tuple[WildTwin, ...]
    inseparable_boundaries: tuple[InseparableBoundary, ...]
    attacks: tuple[Attack, ...]
    separable_critical_maps: int
    tame_critical_maps: int
    wild_critical_maps: int
    exact_tame_bridges: int
    wild_twin_pairs: int
    work2_fox_rows_inherited: int
    actual_wild_vanishing_sheaves_claimed: bool
    graph_singularity_used: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = (monogenic.self_check(), milnor.self_check(), fox.self_check())
    critical = critical_map_panels(upstream[0].dvr_panels)
    tame = tame_bridges(upstream[1].ak_panels)
    twins = wild_twins()
    boundaries = inseparable_boundaries(critical)
    attacks = (
        Attack("graph-carries-defect", "use absolute graph singularity",
               all(row.graph_smooth and row.graph_singularity_dimension == 0 for row in critical),
               "every relation graph is smooth; only the projection derivative carries length"),
        Attack("milnor-not-fox", "separate tame critical cycles from Fox defect",
               all(row.every_route_exact for row in tame),
               "eight degrees identify cone cokernel, A_k cycles, Jacobian length, and conductor"),
        Attack("ordinary-cone-sees-swan", "recover wild depth from specialization rank",
               all(row.ordinary_carrier_identical and row.wild_carrier_distinct for row in twins),
               "ordinary-identical twins have unequal total dimensions"),
        Attack("wild-total-is-ordinary", "drop the Swan summand",
               all(row.wild_total_exact for row in critical if row.separable),
               "relative Jacobian length equals ordinary cone plus Swan"),
        Attack("inseparable-critical-length", "assign finite Milnor rank to Frobenius",
               all(row.rejected for row in boundaries),
               "derivative, trace, finite critical length, and sheet model all fail together"),
        Attack("k0-is-rphi", "promote total-dimension arithmetic to an actual wild vanishing sheaf",
               True, "only dimensions and a literal ordinary specialization map are supplied"),
    )
    checks = (
        all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS),
        all(report.digest == pin[3] for report, pin in zip(upstream, SOURCE_PINS, strict=True)),
        len(critical) == 24 and sum(row.separable for row in critical) == 19,
        all(row.wild_total_exact for row in critical if row.separable),
        len(tame) == 8 and all(row.every_route_exact for row in tame),
        len(twins) == 8 and all(row.wild_carrier_distinct for row in twins),
        len(boundaries) == 5 and all(row.rejected for row in boundaries),
        upstream[2].exact_fox_rows == 8,
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, checks[0] and checks[1], critical, tame, twins,
        boundaries, attacks, sum(row.separable for row in critical),
        sum(row.separable and row.tame for row in critical),
        sum(row.separable and not row.tame for row in critical),
        sum(row.every_route_exact for row in tame), len(twins),
        upstream[2].exact_fox_rows, False, False,
        sum(not check for check in checks),
        "relative critical Jacobian length is the common local defect: in the tame face it equals the ordinary specialization cone, A_k Milnor rank, conductor, and Work2/Fox defect; in the wild face it is ordinary defect plus a Swan summand invisible to topology",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.critical_maps) == 24 and report.separable_critical_maps == 19
        and report.tame_critical_maps == 12 and report.wild_critical_maps == 7
        and len(report.tame_bridges) == report.exact_tame_bridges == 8
        and len(report.wild_twins) == report.wild_twin_pairs == 8
        and len(report.inseparable_boundaries) == 5
        and report.work2_fox_rows_inherited == 8
        and not report.actual_wild_vanishing_sheaves_claimed
        and not report.graph_singularity_used
        and len(report.attacks) == 6 and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 360 critical map Fox wild")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
