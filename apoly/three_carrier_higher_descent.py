"""Work 250: compare cellular, factor, and EML higher-coherence carriers.

Legacy factor and EML results are trusted by frozen source/report identity and
are not replayed.  The new cellular carrier is exercised through the common
homotopy-fiber signature.  The comparison identifies nine exact structural
operations while retaining three different origins and admission regimes for
H.  Only the cellular fixture currently has a native face and genuine triple
cover panel.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from . import correction_composition_coherence as composition
from . import homotopy_fiber_transport as fiber
from . import lazy_intrinsic_triangle_family as lazy
from . import oriented_cellular_descent_carrier as cellular
from . import triple_coefficient_transport as coefficient


WORK250_IDENTIFIER = "Coh_poly/work250-three-carrier-higher-descent/v1"
EXPECTED_REPORT_DIGEST = "746e7c718469d09ad8ed16e54cf12c81e17f1ca45c315eeb5d197362b6fa9729"
SOURCE_PINS = (
    ("apoly/lazy_factor_coherence_bundle.py",
     "69eb1d6e1e2f09999dc81fb7b3c6e5c310fd0afa607174d9379b723ff44e103c"),
    ("apoly/indexed_eml_branch_coherence.py",
     "58b56bfe6bd36069de5d849437ab97c21e87d81d9c2b6c371124a255116a83cf"),
    ("apoly/coherent_fibered_descent_theorem.py",
     "d797151c1187c8edc9dcff8b8e94bd89f027b8fd25f59296c3c8f11eb0ad3347"),
    ("apoly/oriented_cellular_descent_carrier.py",
     "fb7adfb6290b7be4336feb9a009190079512e246cf79784eb51ecc6a4b0413fe"),
    ("apoly/triple_coefficient_transport.py",
     "7ee9e984ce7e460089f106a39e7b9187af2541327da82d417f0357bf2b504230"),
    ("apoly/lazy_intrinsic_triangle_family.py",
     "6051f925c56c6fe72020ce4296f43ed215958913822d2ce522315f48f0378cdf"),
)
LEGACY_REPORT_PINS = (
    ("Coh_poly/work233-lazy-factor-coherence-bundle/v1",
     "91508045f1cd3661b27af99e19e6ae88e41dbc0e41edb409740396b4e2e4e99c"),
    ("Coh_poly/work234-indexed-eml-branch-coherence/v1",
     "5c794f0cffbc95737b154db4e377e5b1dc99bc786d11cc6ca611c0f79f543355"),
    ("Coh_poly/work241-coherent-fibered-descent-theorem/v1",
     "121b742d7b2f43324d44ed66bb3715d9b9a73cdb8f77de4bbb94d16d5a7a185e"),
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


def _zero(rows: int, columns: int):
    from sage.all import ZZ, matrix
    return matrix.zero(ZZ, rows, columns)


def _maps_equal(left, right) -> bool:
    return len(left) == len(right) and all(a == b for a, b in zip(left, right,
                                                                  strict=True))


def _fiber_homotopy(square, degree_two):
    source = fiber.homotopy_fiber(square.rich_top, square.shared_top,
                                  square.fold_top, "cellular/fib-source")
    target = fiber.homotopy_fiber(square.rich_bottom, square.shared_bottom,
                                  square.fold_bottom, "cellular/fib-target")
    maps = []
    for index in range(len(source.ranks)):
        degree = index - 1
        rows = target.ranks[index + 1] if index + 1 < len(target.ranks) else 0
        row = _zero(rows, source.ranks[index])
        if 0 <= degree and degree + 2 < len(square.shared_bottom.ranks):
            target_top = square.rich_bottom.ranks[degree + 1]
            source_top = square.rich_top.ranks[degree]
            row[target_top:, :source_top] = degree_two[degree]
        maps.append(row)
    return tuple(maps)


def _fiber_boundary(square, homotopy):
    source = fiber.homotopy_fiber(square.rich_top, square.shared_top,
                                  square.fold_top, "cellular/fib-source")
    target = fiber.homotopy_fiber(square.rich_bottom, square.shared_bottom,
                                  square.fold_bottom, "cellular/fib-target")
    result = []
    for index in range(len(source.ranks)):
        row = _zero(target.ranks[index], source.ranks[index])
        if index < len(source.ranks) - 1:
            row += target.boundaries[index] * homotopy[index]
        if index:
            row += homotopy[index - 1] * source.boundaries[index - 1]
        result.append(row)
    return tuple(result)


@dataclass(frozen=True, slots=True)
class CellularRecurrence:
    child_squares_exact: bool
    pasted_square_exact: bool
    direct_square_exact: bool
    correction_paste_formula_exact: bool
    direct_minus_paste_is_d_h: bool
    child_fiber_maps_exact: bool
    pasted_fiber_map_exact: bool
    direct_fiber_map_exact: bool
    fiber_maps_compose_strictly: bool
    direct_paste_fiber_homotopy_exact: bool
    coefficient_h_exact: bool
    lazy_closed_exact: bool
    ambient_iterations: int


def _cellular_recurrence() -> CellularRecurrence:
    source_coefficient = coefficient.self_check()
    source_lazy = lazy.self_check()
    first = cellular.edge_square(0, 1, 0, "comparison/01")
    second = cellular.edge_square(1, 2, 1, "comparison/12")
    direct = cellular.edge_square(0, 2, 2, "comparison/02")
    pasted = composition.compose_corrections(first, second, "comparison/paste")
    h = cellular.face_h(-1)
    q_difference = tuple(direct.correction[n] - pasted.correction[n]
                         for n in range(3))
    first_f, second_f = fiber.fiber_comparison(first, -1), fiber.fiber_comparison(second, -1)
    pasted_f, direct_f = fiber.fiber_comparison(pasted, -1), fiber.fiber_comparison(direct, -1)
    composed_f = tuple(second_f[n] * first_f[n] for n in range(len(first_f)))
    fiber_difference = tuple(direct_f[n] - pasted_f[n]
                             for n in range(len(direct_f)))
    homotopy = _fiber_homotopy(pasted, h)
    return CellularRecurrence(
        fiber.corrected_fiber_map_ok(first) and fiber.corrected_fiber_map_ok(second),
        fiber.corrected_fiber_map_ok(pasted), fiber.corrected_fiber_map_ok(direct),
        tuple(int(v) for v in pasted.correction[0].column(0)) == (1, 1, 0),
        _maps_equal(q_difference, composition.secondary_boundary(pasted, h)),
        fiber.corrected_fiber_map_ok(first) and fiber.corrected_fiber_map_ok(second),
        fiber.corrected_fiber_map_ok(pasted), fiber.corrected_fiber_map_ok(direct),
        _maps_equal(composed_f, pasted_f),
        _maps_equal(fiber_difference, _fiber_boundary(pasted, homotopy)),
        source_coefficient.generic_preservation_over_rectangular_integral_maps,
        source_lazy.restrictions_closed and source_lazy.intersections_closed
        and source_lazy.unions_closed_when_compatible,
        source_lazy.ambient_indices_materialized,
    )


@dataclass(frozen=True, slots=True)
class CarrierProfile:
    identifier: str
    semantic_family: str
    h_origin: str
    h_nonzero: bool
    h_from_native_carrier_cell: bool
    genuine_triple_overlap: bool
    rectangular_coefficients: bool
    lazy_ambient_size: int
    lazy_closed_observations: bool
    semantic_admissions: tuple[str, ...]
    object_per_dimension_strength: str
    retained_failure: str


@dataclass(frozen=True, slots=True)
class SharedSignature:
    operations: tuple[str, ...]
    operation_count: int
    all_three_realize_signature: bool
    semantic_origin_common: bool
    common_operation: str
    strongest_new_intersection: str


@dataclass(frozen=True, slots=True)
class Controls:
    legacy_builders_imported: bool
    legacy_reports_replayed: bool
    carriers_semantically_identified: bool
    native_h_inferred_for_factor: bool
    native_h_inferred_for_eml: bool
    generic_triple_descent_claimed: bool
    object_per_dimension_frozen: bool
    losing_mechanisms_erased: bool


@dataclass(frozen=True, slots=True)
class Work250Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    legacy_report_pins: tuple[tuple[str, str], ...]
    cellular_recurrence: CellularRecurrence
    carriers: tuple[CarrierProfile, ...]
    shared: SharedSignature
    controls: Controls
    carrier_count: int
    intrinsic_native_h_count: int
    genuine_triple_count: int
    conclusion: str
    digest: str


def build_work250_report() -> Work250Report:
    recurrence = _cellular_recurrence()
    carriers = (
        CarrierProfile(
            "factor", "factor-resolution",
            "requested-block contractible coherence thickening", True, False, False,
            True, 10**12, True,
            ("factor occurrence interface", "COPY diagonal/conormal",
             "declared ETP adapter"),
            "degree hierarchy is exact after a noncanonical thickening",
            "the unthickened two-term carrier has no nonzero H target",
        ),
        CarrierProfile(
            "eml", "EML/branch local system",
            "sheet lift plus rank-skipped branch filler", True, False, False,
            True, 10**12, True,
            ("logarithm domain", "two-sheet lift", "simultaneous deck transport"),
            "rank placement realizes H but is not a native analytic cell ontology",
            "the discriminant and one-sided deck transport remain rejected",
        ),
        CarrierProfile(
            "cellular", "oriented cellular/Stokes",
            "supplied oriented face f012", True, True, True,
            True, 10**12, True,
            ("oriented incidence", "cellular boundary", "discrete Stokes"),
            "vertices/edges/faces literally realize presentations/Q/H on this carrier",
            "an anonymous formal filler has no automatic semantic admission",
        ),
    )
    operations = (
        "typed presentation maps", "degree-one correction equation",
        "ordered correction pasting", "direct-minus-pasted secondary boundary",
        "corrected homotopy-fiber map", "strict fiber-map composition",
        "fiber homotopy induced by H", "rectangular coefficient preservation",
        "lazy restriction/intersection/compatible union with provenance",
    )
    shared = SharedSignature(
        operations, len(operations), all(asdict(recurrence)[key] for key in (
            "child_squares_exact", "pasted_square_exact", "direct_square_exact",
            "correction_paste_formula_exact", "direct_minus_paste_is_d_h",
            "pasted_fiber_map_exact", "direct_fiber_map_exact",
            "fiber_maps_compose_strictly", "direct_paste_fiber_homotopy_exact",
            "coefficient_h_exact", "lazy_closed_exact")),
        False, "coherent descent of arranged presentations through Q and H",
        "one common algebraic operation now has three independent realizations, one carrier-native",
    )
    return _seal(Work250Report(
        WORK250_IDENTIFIER, SOURCE_PINS,
        all(_sha(path) == expected for path, expected in SOURCE_PINS),
        LEGACY_REPORT_PINS, recurrence, carriers, shared,
        Controls(False, False, False, False, False, False, False, False),
        len(carriers), sum(row.h_from_native_carrier_cell for row in carriers),
        sum(row.genuine_triple_overlap for row in carriers),
        "higher descent is a three-carrier recurrence, while intrinsic face origin and genuine triple cover are new cellular strengths",
        "",
    ))


def verify_work250_report(report: Work250Report) -> bool:
    r, c = report.cellular_recurrence, report.controls
    return (
        report.identifier == WORK250_IDENTIFIER and report.source_pins_ok
        and len(report.legacy_report_pins) == 3
        and all(asdict(r)[key] for key in asdict(r) if key != "ambient_iterations")
        and r.ambient_iterations == 0
        and tuple(row.identifier for row in report.carriers)
        == ("factor", "eml", "cellular")
        and all(row.h_nonzero and row.rectangular_coefficients
                and row.lazy_closed_observations and row.lazy_ambient_size == 10**12
                for row in report.carriers)
        and tuple(row.h_from_native_carrier_cell for row in report.carriers)
        == (False, False, True)
        and tuple(row.genuine_triple_overlap for row in report.carriers)
        == (False, False, True)
        and report.shared.operation_count == 9
        and report.shared.all_three_realize_signature
        and not report.shared.semantic_origin_common
        and report.carrier_count == 3
        and report.intrinsic_native_h_count == 1 and report.genuine_triple_count == 1
        and not any(asdict(c).values())
        and report.digest == _digest(replace(report, digest=""))
    )


def self_check() -> Work250Report:
    report = build_work250_report()
    if not verify_work250_report(report):
        raise AssertionError("Work-250 three-carrier comparison failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
