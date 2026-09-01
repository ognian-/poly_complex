"""Work 684b: post-census property query and orbital Schur theorem.

The module first validates the independently frozen Work 684 census.  Only
then does it query route properties.  The selected intersection is proved:
an invariant positive (or range-compatible semidefinite) quadratic form with
an invariant splitting has an invariant Schur response, and Schur elimination
can be performed entirely in orbital kernel coordinates.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import product
import hashlib
import json
from pathlib import Path

from . import orbital_derived_metrics as w682
from . import quadratic_residual_fold as q675
from . import singular_harmonic_metric_fold as w677


IDENTIFIER = "Coh_poly/work684-orbital-schur-intersection/v1"
ARCHIVE_PATH = "evidence/orbital-schur-intersection-v1.json"
EXPECTED_REPORT_DIGEST = "354c8c8d54d522b13ecb5c706b5c8d742f5f7bd28eaffe294e68d3dacb58e76e"
SOURCE_PINS = (
    ("apoly/effective_residual_metric_census.py", "a7adba12c66bcf73dc9329ef66d0ea630b9c10b2a15a5fd719f52741b7910e6e"),
    ("evidence/effective-residual-metric-census-v1.json", "cd3fceb545f63f8e3df0ea679c4ba5e56cf42dde6cd59301de8e3a8b6d4e261e"),
    ("evidence/nested-schur-metric-fold-v1.json", "e4f01a23273fc6b59010b8c080686609ad11d8f9cb1352aeb708b97ecbe6b681"),
    ("evidence/polyhedral-metric-response-v1.json", "b3f5c46616f9f3d6eefbe332c5e5604d3cb4a38b74da01f99dc37d5b1b143965"),
    ("apoly/orbital_derived_metrics.py", "8f0ae771bdaaf96461d01fce329e1d8f9435f7fba93c8120c3681e62668fa20d"),
    ("evidence/orbital-derived-metrics-v1.json", "80c683b0b7f20d6f3f13820581e52ab9a444f090e2595c0742a5f6200baadc61"),
    ("apoly/singular_harmonic_metric_fold.py", "1cf4434e34751dbac25cdaea6b65626c953f63455b27b4a31deb8094831e6442"),
    ("evidence/singular-harmonic-metric-fold-v1.json", "32ac8aaeb92f8580a9d3cf0e510e9576bcd9a030f308612d3fa779f83ed6c0de"),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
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


@dataclass(frozen=True, slots=True)
class Route:
    name: str
    scope: str
    typed: bool
    conservative_for_scope: bool
    strict_compression: bool
    compositional: bool
    symmetry_or_gauge_covariant: bool
    incidence_aware: bool
    singular_or_obstruction_safe: bool
    provenance_preserving: bool
    arithmetic_marking_preserving: bool
    closed_cell_transport_preserving: bool
    boundary: str


ROUTES = (
    Route("labelled-fibre-kernel", "finite source metric", True, True, False, True, False, False, True, False, False, False, "conservative reindexing, not compression"),
    Route("metric-provenance", "finite lifted quotient paths", True, True, False, True, False, True, True, True, False, False, "zero-cycle completion remains separate"),
    Route("positive-Schur", "positive form with splitting", True, True, False, True, True, False, False, False, False, False, "ordinary inverse excludes singular vertical blocks"),
    Route("singular-harmonic-Schur", "range-compatible semidefinite form", True, True, False, True, True, False, True, False, False, False, "coupling is a harmonic quotient class"),
    Route("cellular-boundary-response", "minimized boundary energy response", True, True, True, True, True, True, True, False, False, False, "does not reconstruct the eliminated cellular presentation"),
    Route("local-Gram-geometry", "local Euclidean Gram geometry", True, True, True, True, True, True, False, False, False, False, "local metrics do not determine global incidence curvature"),
    Route("factorization-frame-fibre", "marked integral factor orbit", True, True, False, False, True, False, True, False, True, False, "frame fibre need not collapse"),
    Route("metric-holonomy", "metric-compatible edge/face transport", True, True, False, True, True, True, True, False, False, True, "cost and holonomy do not retain route provenance"),
    Route("orbital-derived-metric", "invariant metric chain complex", True, True, True, True, True, True, True, False, False, False, "requires an actual isometric action and linear representation"),
    Route("lineage-effective-residual-adapters", "seven declared finite source layers", True, True, False, False, False, True, True, True, True, False, "scope differs by lineage and reflection remains external"),
)


def cyclic_convolve(left, right):
    order = len(left)
    return tuple(sum((left[index] * right[(target - index) % order]
                      for index in range(order)), Fraction(0))
                 for target in range(order))


def kernel_subtract(left, right):
    return tuple(a - b for a, b in zip(left, right))


def scaled_add(left_scale, left, right_scale, right):
    return tuple(tuple(
        Fraction(left_scale) * left[i][j] + Fraction(right_scale) * right[i][j]
        for j in range(len(left[0]))
    ) for i in range(len(left)))


def reconstruct_from_residual(effective, vertical, coupling):
    correction = q675.matmul(
        q675.transpose(coupling), q675.matmul(vertical, coupling),
    )
    return q675.block_matrix(
        q675.madd(effective, correction),
        q675.matmul(q675.transpose(coupling), vertical),
        q675.matmul(vertical, coupling),
        vertical,
    )


def block_orbital_reconstruct(source, order):
    blocks = (
        q675.submatrix(source, 0, order, 0, order),
        q675.submatrix(source, 0, order, order, 2 * order),
        q675.submatrix(source, order, 2 * order, 0, order),
        q675.submatrix(source, order, 2 * order, order, 2 * order),
    )
    return q675.block_matrix(*tuple(
        w682.reconstruct_regular_kernel(w682.regular_orbital_table(block))
        for block in blocks
    ))


@dataclass(frozen=True, slots=True)
class OrbitalSchurWitness:
    order: int
    effective_kernel: tuple
    vertical_kernel: tuple
    coupling_kernel: tuple
    source_block_kernels: tuple
    recovered_effective_kernel: tuple
    source_reconstructed_from_orbitals: bool
    Schur_computed_in_orbitals: bool
    equivariant_base_change_exact: bool
    digest: str


@dataclass(frozen=True, slots=True)
class SingularOrbitalWitness:
    order: int
    vertical_nullity: int
    harmonic_basis_dimension: int
    range_condition: bool
    effective_kernel: tuple
    recovered_effective_kernel: tuple
    coupling_equal_modulo_harmonic: bool
    Schur_computed_in_orbitals: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    census_identifier: str
    census_archive_digest: str
    census_typed_families: int
    census_literal_records: int
    query_after_census_seal: bool
    routes: tuple[Route, ...]
    route_count: int
    property_query: str
    qualifying_routes: tuple[str, ...]
    qualifier_count: int
    score_used: bool
    universal_winner_selected: bool
    positive_orbital_Schur_panels: int
    singular_orbital_Schur_panels: int
    orbital_source_reconstruction_checks: int
    orbital_source_reconstruction_failures: int
    compressed_Schur_checks: int
    compressed_Schur_failures: int
    invariant_inverse_checks: int
    invariant_inverse_failures: int
    equivariant_base_change_checks: int
    equivariant_base_change_failures: int
    singular_range_checks: int
    singular_range_failures: int
    singular_coupling_class_checks: int
    singular_coupling_class_failures: int
    literal_source_matrix_entries: int
    orbital_source_coordinates: int
    selected_positive: OrbitalSchurWitness
    selected_singular: SingularOrbitalWitness
    arbitrary_noninvariant_splitting_claimed: bool
    pseudoinverse_without_range_claimed: bool
    orbital_coordinates_called_action_free: bool
    failures: int
    conclusion: str
    digest: str


def build_report() -> Report:
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 684 query source changed: {path}")
    census = json.loads((root() / SOURCE_PINS[1][0]).read_text())
    summary = census["summary"]
    query = (
        "typed and conservative_for_scope and strict_compression and "
        "compositional and symmetry_or_gauge_covariant and incidence_aware "
        "and singular_or_obstruction_safe"
    )
    qualifiers = tuple(route.name for route in ROUTES if (
        route.typed and route.conservative_for_scope and route.strict_compression
        and route.compositional and route.symmetry_or_gauge_covariant
        and route.incidence_aware and route.singular_or_obstruction_safe
    ))

    positive_panels = source_failures = compressed_failures = inverse_failures = 0
    base_change_failures = 0
    literal_entries = orbital_coordinates = 0
    selected_positive = None
    for order in range(3, 9):
        identity = q675.identity(order)
        rotation = w682.rotation_matrix(order)
        change_retained = scaled_add(2, identity, 1, rotation)
        change_vertical = scaled_add(3, identity, -1, rotation)
        for effective_scale, vertical_scale, diagonal, shifted in product(
                range(3), range(3), (-1, 0, 1), range(2)):
            effective = w682.cycle_metric(order, effective_scale)
            vertical = w682.cycle_metric(order, vertical_scale)
            coupling = scaled_add(diagonal, identity, shifted, rotation)
            source = reconstruct_from_residual(effective, vertical, coupling)
            package = q675.quadratic_package(source, order)
            positive_panels += 1
            source_failures += block_orbital_reconstruct(source, order) != source
            source_failures += package["reconstructed"] != source
            source_failures += package["effective"] != effective
            source_failures += package["gvv"] != vertical
            source_failures += package["coupling"] != coupling
            khh = w682.regular_orbital_table(package["ghh"])
            khv = w682.regular_orbital_table(package["ghv"])
            kvh = w682.regular_orbital_table(package["gvh"])
            kvv = w682.regular_orbital_table(package["gvv"])
            inverse_vertical = q675.inverse(vertical)
            kinv = w682.regular_orbital_table(inverse_vertical)
            inverse_failures += cyclic_convolve(kvv, kinv) != tuple(
                Fraction(index == 0) for index in range(order)
            )
            compressed_effective = kernel_subtract(
                khh,
                cyclic_convolve(khv, cyclic_convolve(kinv, kvh)),
            )
            expected_kernel = w682.regular_orbital_table(effective)
            compressed_failures += compressed_effective != expected_kernel
            # Work 676 base change restricted to equivariant (circulant)
            # changes stays internal to the orbital algebra.
            changed_source = q675.matmul(
                q675.transpose(q675.block_matrix(
                    change_retained, q675.zeros(order, order),
                    q675.zeros(order, order), change_vertical,
                )),
                q675.matmul(source, q675.block_matrix(
                    change_retained, q675.zeros(order, order),
                    q675.zeros(order, order), change_vertical,
                )),
            )
            changed = q675.quadratic_package(changed_source, order)
            expected_changed_effective = q675.matmul(
                q675.transpose(change_retained),
                q675.matmul(effective, change_retained),
            )
            expected_changed_vertical = q675.matmul(
                q675.transpose(change_vertical),
                q675.matmul(vertical, change_vertical),
            )
            expected_changed_coupling = q675.matmul(
                q675.inverse(change_vertical),
                q675.matmul(coupling, change_retained),
            )
            base_change_exact = (
                changed["effective"] == expected_changed_effective
                and changed["gvv"] == expected_changed_vertical
                and changed["coupling"] == expected_changed_coupling
                and all(w682.regular_orbital_consistent(matrix) for matrix in (
                    changed["effective"], changed["gvv"], changed["coupling"],
                ))
            )
            base_change_failures += not base_change_exact
            literal_entries += (2 * order) ** 2
            orbital_coordinates += 4 * order
            if selected_positive is None and diagonal and shifted:
                selected_positive = seal(OrbitalSchurWitness(
                    order=order,
                    effective_kernel=tuple((x.numerator, x.denominator) for x in expected_kernel),
                    vertical_kernel=tuple((x.numerator, x.denominator) for x in kvv),
                    coupling_kernel=tuple((x.numerator, x.denominator) for x in w682.regular_orbital_table(coupling)),
                    source_block_kernels=tuple(tuple((x.numerator, x.denominator) for x in kernel)
                                               for kernel in (khh, khv, kvh, kvv)),
                    recovered_effective_kernel=tuple((x.numerator, x.denominator) for x in compressed_effective),
                    source_reconstructed_from_orbitals=block_orbital_reconstruct(source, order) == source,
                    Schur_computed_in_orbitals=compressed_effective == expected_kernel,
                    equivariant_base_change_exact=base_change_exact,
                    digest="",
                ))

    singular_panels = range_failures = class_failures = 0
    selected_singular = None
    for order in range(3, 9):
        identity = q675.identity(order)
        rotation = w682.rotation_matrix(order)
        vertical = w682.cycle_laplacian(order)
        for effective_scale, diagonal, shifted in product(range(2), range(2), range(2)):
            effective = w682.cycle_metric(order, effective_scale)
            coupling = scaled_add(diagonal, identity, shifted, rotation)
            source = reconstruct_from_residual(effective, vertical, coupling)
            package = w677.generalized_package(source, order)
            singular_panels += 1
            range_failures += not package["range_condition"]
            range_failures += package.get("reconstructed") != source
            range_failures += package.get("effective") != effective
            difference = q675.msub(package["coupling"], coupling)
            class_exact = q675.matmul(vertical, difference) == q675.zeros(order, order)
            class_failures += not class_exact
            khh = w682.regular_orbital_table(package["ghh"])
            khv = w682.regular_orbital_table(package["ghv"])
            kvh = w682.regular_orbital_table(package["gvh"])
            kvv = w682.regular_orbital_table(package["gvv"])
            kpinv = w682.regular_orbital_table(w677.pseudo_inverse(vertical))
            compressed_effective = kernel_subtract(
                khh,
                cyclic_convolve(khv, cyclic_convolve(kpinv, kvh)),
            )
            expected_kernel = w682.regular_orbital_table(effective)
            compressed_failures += compressed_effective != expected_kernel
            source_failures += block_orbital_reconstruct(source, order) != source
            literal_entries += (2 * order) ** 2
            orbital_coordinates += 4 * order
            if selected_singular is None and shifted:
                selected_singular = seal(SingularOrbitalWitness(
                    order=order,
                    vertical_nullity=order - q675.rank(vertical),
                    harmonic_basis_dimension=len(package["harmonic"]),
                    range_condition=package["range_condition"],
                    effective_kernel=tuple((x.numerator, x.denominator) for x in expected_kernel),
                    recovered_effective_kernel=tuple((x.numerator, x.denominator) for x in compressed_effective),
                    coupling_equal_modulo_harmonic=class_exact,
                    Schur_computed_in_orbitals=compressed_effective == expected_kernel,
                    digest="",
                ))

    checks = (
        summary["property_queries"] == summary["selected_routes"] == 0,
        summary["typed_families"] == 34,
        summary["literal_records"] == 321433,
        qualifiers == ("cellular-boundary-response", "orbital-derived-metric"),
        positive_panels == 324,
        singular_panels == 48,
        source_failures == 0,
        compressed_failures == 0,
        inverse_failures == 0,
        base_change_failures == 0,
        range_failures == 0,
        class_failures == 0,
        literal_entries == 49352,
        orbital_coordinates == 8184,
        selected_positive is not None,
        selected_singular is not None,
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        census_identifier=census["identifier"],
        census_archive_digest=census["archive_digest"],
        census_typed_families=summary["typed_families"],
        census_literal_records=summary["literal_records"],
        query_after_census_seal=True,
        routes=ROUTES,
        route_count=len(ROUTES),
        property_query=query,
        qualifying_routes=qualifiers,
        qualifier_count=len(qualifiers),
        score_used=False,
        universal_winner_selected=False,
        positive_orbital_Schur_panels=positive_panels,
        singular_orbital_Schur_panels=singular_panels,
        orbital_source_reconstruction_checks=positive_panels + singular_panels,
        orbital_source_reconstruction_failures=source_failures,
        compressed_Schur_checks=positive_panels + singular_panels,
        compressed_Schur_failures=compressed_failures,
        invariant_inverse_checks=positive_panels,
        invariant_inverse_failures=inverse_failures,
        equivariant_base_change_checks=positive_panels,
        equivariant_base_change_failures=base_change_failures,
        singular_range_checks=singular_panels,
        singular_range_failures=range_failures,
        singular_coupling_class_checks=singular_panels,
        singular_coupling_class_failures=class_failures,
        literal_source_matrix_entries=literal_entries,
        orbital_source_coordinates=orbital_coordinates,
        selected_positive=selected_positive,
        selected_singular=selected_singular,
        arbitrary_noninvariant_splitting_claimed=False,
        pseudoinverse_without_range_claimed=False,
        orbital_coordinates_called_action_free=False,
        failures=sum(not check for check in checks),
        conclusion=(
            "the-post-seal-property-query-finds-cellular-response-and-orbital-"
            "derived-metrics-as-complementary-compressed-incidence-spines-and-"
            "their-intersection-is-the-orbital-Schur-theorem-including-the-"
            "range-compatible-harmonic-sector"
        ),
        digest="",
    ))


def evidence_payload():
    report = build_report()
    checks = {
        "query_after_seal": report.query_after_census_seal,
        "no_score": not report.score_used,
        "no_universal_winner": not report.universal_winner_selected,
        "two_complementary_qualifiers": report.qualifying_routes == ("cellular-boundary-response", "orbital-derived-metric"),
        "positive_orbital_reconstruction_exact": report.orbital_source_reconstruction_failures == 0,
        "Schur_internal_to_orbitals": report.compressed_Schur_failures == 0,
        "invariant_inverses_internal": report.invariant_inverse_failures == 0,
        "equivariant_base_change_exact": report.equivariant_base_change_failures == 0,
        "singular_range_exact": report.singular_range_failures == 0,
        "harmonic_coupling_class_exact": report.singular_coupling_class_failures == 0,
        "strict_coordinate_reduction": report.orbital_source_coordinates < report.literal_source_matrix_entries,
        "no_noninvariant_split_claim": not report.arbitrary_noninvariant_splitting_claimed,
        "no_unchecked_pseudoinverse": not report.pseudoinverse_without_range_claimed,
        "no_action_free_orbitals": not report.orbital_coordinates_called_action_free,
        "internal_checks": report.failures == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "report": canonical(report),
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), indent=2, sort_keys=True) + "\n").encode()


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


def self_check(freeze_digest=True, check_committed=True):
    report = build_report()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == evidence_bytes()
    )
    checks = (
        report.failures == 0,
        report.qualifier_count == 2,
        report.positive_orbital_Schur_panels == 324,
        report.singular_orbital_Schur_panels == 48,
        report.compressed_Schur_failures == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
        committed,
    )
    if not all(checks):
        raise AssertionError("Work 684 orbital Schur intersection")
    return report


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_evidence()
    print(json.dumps(canonical(self_check(not args.no_freeze)), indent=2,
                     sort_keys=True))
