"""Work 680: Gram factorization as an effective metric with a frame fibre.

For a full-rank integral factor D, the row Gram matrix is the effective
metric and the ambient orbit of its row lattice is an unmarked realization.
The remaining marked realizations form a homogeneous Aut(G)-set.  This file
checks that theorem on the frozen Work 649 panel and, importantly, computes
the complete homogeneous fibres even when a second marking leaves the
bounded coordinate window.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form

from . import arithmetic_Gram_fibres as w633
from . import arithmetic_Gram_reflection as w649


IDENTIFIER = "Coh_poly/work680-factorization-metric-fibres/v1"
ARCHIVE_PATH = "evidence/factorization-metric-fibres-v1.json"
EXPECTED_REPORT_DIGEST = "39fa08393fc792e7711448360db2a7ce72a2896d8461208cfa6af7a6f4622568"
SOURCE_PINS = (
    ("apoly/arithmetic_Gram_reflection.py", "b5e85c61f76a79f216f4120c5ac7275521951289fbefe74be1a755a5304d5df2"),
    ("evidence/arithmetic-Gram-reflection-v1.json", "d755730bfe681b1dcf068af2e50c14182dc6f4deadd02959315852fe5f92f5e0"),
    ("work-649.md", "199f3f12893840a26600503ce3cd412c68ded7c793fe0e15f0b831158d861f01"),
    ("apoly/quadratic_residual_fold.py", "ff90c0abe03d268b4dd304166f7e203f4f82e47837480bd080153593aaba39ff"),
    ("evidence/quadratic-residual-fold-v1.json", "435d128167cbd0e2773f7d5a9a28820431224984868891fc6cdf4b877111ae6c"),
    ("work-675.md", "80fae587bfeb2ddd7f39ee27adaa289677cc5474fa52d5f8308a42522ba2029b"),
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


def matrix_tuple(value):
    return tuple(tuple(int(value[i, j]) for j in range(value.cols))
                 for i in range(value.rows))


def row_hnf(matrix):
    """Canonical basis matrix for the row lattice, written as a 3x2 HNF."""
    return matrix_tuple(hermite_normal_form(Matrix(matrix).T))


def row_lattice_orbit(matrix):
    """Row-lattice orbit under ambient signed coordinate permutations."""
    return min(
        row_hnf(w633.act_columns(matrix, permutation, signs))
        for permutation, signs in w633.SIGNED_PERMUTATIONS_3
    )


def orbit_matrix(orbit):
    """Turn Work 649's canonical unordered signed columns back into a matrix."""
    return (
        tuple(column[0] for column in orbit),
        tuple(column[1] for column in orbit),
    )


def left_action(automorphism, matrix):
    return tuple(tuple(
        automorphism[i][0] * matrix[0][j]
        + automorphism[i][1] * matrix[1][j]
        for j in range(3)
    ) for i in range(2))


def observer_summary(rows_by_orbit, key):
    groups = defaultdict(set)
    for orbit, row in rows_by_orbit.items():
        groups[key(row)].add(orbit)
    sizes = tuple(len(group) for group in groups.values())
    return ObserverSummary(
        observer_fibres=len(groups),
        split_fibres=sum(size > 1 for size in sizes),
        maximum_marked_orbits=max(sizes),
        excess_marked_orbits=sum(size - 1 for size in sizes),
    ), groups


def partition_signature(groups):
    return frozenset(frozenset(group) for group in groups.values())


@dataclass(frozen=True, slots=True)
class ObserverSummary:
    observer_fibres: int
    split_fibres: int
    maximum_marked_orbits: int
    excess_marked_orbits: int


@dataclass(frozen=True, slots=True)
class FibreStratum:
    Gram_automorphism_order: int
    induced_ambient_stabilizer_order: int
    full_frame_index: int
    bounded_marked_objects: int
    base_fibres: int


@dataclass(frozen=True, slots=True)
class FrameWitness:
    Gram: tuple[int, int, int]
    row_lattice_orbit: tuple
    source_matrix: tuple
    partner_matrix: tuple
    row_automorphism: tuple
    Gram_automorphism_order: int
    induced_ambient_stabilizer_order: int
    full_frame_index: int
    partner_present_in_bounded_panel: bool
    same_Gram: bool
    same_unmarked_lattice_orbit: bool
    different_marked_ambient_orbits: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    grammar: dict
    raw_full_rank_matrices: int
    marked_signed_permutation_orbits: int
    Gram_observer: ObserverSummary
    Gram_plus_Smith_observer: ObserverSummary
    Gram_plus_normal_observer: ObserverSummary
    Gram_plus_Smith_plus_normal_observer: ObserverSummary
    Gram_plus_unmarked_lattice_observer: ObserverSummary
    bounded_summary_partitions_coincide: bool
    unmarked_metric_realization_base_fibres: int
    full_nontrivial_frame_fibres: int
    bounded_visible_nontrivial_frame_fibres: int
    truncation_hidden_nontrivial_frame_fibres: int
    maximum_full_frame_index: int
    homogeneous_fibre_transitivity_checks: int
    homogeneous_fibre_transitivity_failures: int
    index_formula_checks: int
    index_formula_failures: int
    Cauchy_Binet_checks: int
    Cauchy_Binet_failures: int
    fibre_strata: tuple[FibreStratum, ...]
    visible_split: FrameWitness
    truncation_hidden_split: FrameWitness
    rigid_control: FrameWitness
    full_factor_called_compression: bool
    Gram_called_integral_orbit_classifier: bool
    bounded_absence_called_impossibility: bool
    normal_called_nonprimitive_lattice_classifier: bool
    failures: int
    conclusion: str
    digest: str


def make_witness(key, source_orbit, partner_orbit, automorphisms,
                 stabilizer_order, partner_in_panel):
    source = orbit_matrix(source_orbit)
    partner = orbit_matrix(partner_orbit)
    row_automorphism = next(
        automorphism for automorphism in automorphisms
        if w649.signed_column_orbit(left_action(automorphism, source))
        == partner_orbit
    )
    return seal(FrameWitness(
        Gram=key[0],
        row_lattice_orbit=key[1],
        source_matrix=source,
        partner_matrix=partner,
        row_automorphism=row_automorphism,
        Gram_automorphism_order=len(automorphisms),
        induced_ambient_stabilizer_order=stabilizer_order,
        full_frame_index=len(automorphisms) // stabilizer_order,
        partner_present_in_bounded_panel=partner_in_panel,
        same_Gram=w649.Gram(source) == w649.Gram(partner),
        same_unmarked_lattice_orbit=(
            row_lattice_orbit(source) == row_lattice_orbit(partner)
        ),
        different_marked_ambient_orbits=source_orbit != partner_orbit,
        digest="",
    ))


def build_report() -> Report:
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        if actual != expected:
            raise AssertionError(f"Work 680 source pin changed: {path}")

    rows = w649.matrix_records()
    rows_by_orbit = {}
    for row in rows:
        rows_by_orbit.setdefault(tuple(row["signed_column_orbit"]), row)
    for orbit, row in rows_by_orbit.items():
        row["canonical_matrix"] = orbit_matrix(orbit)
        row["row_lattice_orbit"] = row_lattice_orbit(row["canonical_matrix"])

    Gram_summary, Gram_groups = observer_summary(
        rows_by_orbit, lambda row: row["Gram"],
    )
    Smith_summary, Smith_groups = observer_summary(
        rows_by_orbit, lambda row: (row["Gram"], row["Smith_invariants"]),
    )
    normal_summary, normal_groups = observer_summary(
        rows_by_orbit,
        lambda row: (row["Gram"], row["normal_signed_orbit"]),
    )
    joint_summary, joint_groups = observer_summary(
        rows_by_orbit,
        lambda row: (
            row["Gram"], row["Smith_invariants"],
            row["normal_signed_orbit"],
        ),
    )
    lattice_summary, lattice_groups = observer_summary(
        rows_by_orbit,
        lambda row: (row["Gram"], row["row_lattice_orbit"]),
    )

    strata = Counter()
    transitivity_checks = transitivity_failures = 0
    index_checks = index_failures = 0
    full_nontrivial = visible_nontrivial = hidden_nontrivial = 0
    maximum_index = 0
    visible_options = []
    hidden_options = []
    rigid_options = []
    for key, bounded_orbits in lattice_groups.items():
        bounded_orbits = set(bounded_orbits)
        source_orbit = min(bounded_orbits)
        source = orbit_matrix(source_orbit)
        automorphisms = w649.Gram_automorphisms(key[0])
        stabilizer = tuple(
            automorphism for automorphism in automorphisms
            if w649.signed_column_orbit(left_action(automorphism, source))
            == source_orbit
        )
        full_orbits = {
            w649.signed_column_orbit(left_action(automorphism, source))
            for automorphism in automorphisms
        }
        frame_index = len(automorphisms) // len(stabilizer)
        maximum_index = max(maximum_index, frame_index)
        index_checks += 1
        index_failures += len(full_orbits) != frame_index
        transitivity_checks += len(bounded_orbits)
        transitivity_failures += len(bounded_orbits - full_orbits)
        same_base = all(
            w649.Gram(orbit_matrix(orbit)) == key[0]
            and row_lattice_orbit(orbit_matrix(orbit)) == key[1]
            for orbit in full_orbits
        )
        transitivity_checks += 1
        transitivity_failures += not same_base
        full_nontrivial += frame_index > 1
        visible_nontrivial += len(bounded_orbits) > 1
        hidden_nontrivial += frame_index > 1 and len(bounded_orbits) == 1
        strata[(
            len(automorphisms), len(stabilizer), frame_index,
            len(bounded_orbits),
        )] += 1
        if len(bounded_orbits) > 1:
            partner = sorted(bounded_orbits)[1]
            visible_options.append((key, source_orbit, partner, automorphisms,
                                    len(stabilizer)))
        latent = sorted(full_orbits - bounded_orbits)
        if latent:
            hidden_options.append((key, source_orbit, latent[0], automorphisms,
                                   len(stabilizer)))
        if frame_index == 1:
            rigid_options.append((key, source_orbit, source_orbit,
                                  automorphisms, len(stabilizer)))

    visible = min(visible_options, key=lambda row: (row[0], row[1], row[2]))
    hidden = min(hidden_options, key=lambda row: (row[0], row[1], row[2]))
    rigid = min(rigid_options, key=lambda row: (row[0], row[1]))
    visible_witness = make_witness(*visible, partner_in_panel=True)
    hidden_witness = make_witness(*hidden, partner_in_panel=False)
    rigid_witness = make_witness(*rigid, partner_in_panel=True)

    Cauchy_Binet_failures = sum(
        row["Gram_determinant"]
        != sum(value * value for value in row["minor_vector"])
        for row in rows_by_orbit.values()
    )
    strata_rows = tuple(FibreStratum(
        Gram_automorphism_order=key[0],
        induced_ambient_stabilizer_order=key[1],
        full_frame_index=key[2],
        bounded_marked_objects=key[3],
        base_fibres=count,
    ) for key, count in sorted(strata.items()))
    summary_partitions_coincide = (
        partition_signature(Smith_groups)
        == partition_signature(normal_groups)
        == partition_signature(joint_groups)
        == partition_signature(lattice_groups)
    )
    checks = (
        len(rows) == 15024,
        len(rows_by_orbit) == 406,
        Gram_summary == ObserverSummary(372, 34, 2, 34),
        Smith_summary == ObserverSummary(386, 20, 2, 20),
        normal_summary == ObserverSummary(386, 20, 2, 20),
        joint_summary == ObserverSummary(386, 20, 2, 20),
        lattice_summary == ObserverSummary(386, 20, 2, 20),
        summary_partitions_coincide,
        full_nontrivial == 36,
        visible_nontrivial == 20,
        hidden_nontrivial == 16,
        maximum_index == 2,
        transitivity_failures == 0,
        index_failures == 0,
        Cauchy_Binet_failures == 0,
        visible_witness.different_marked_ambient_orbits,
        hidden_witness.different_marked_ambient_orbits,
        not hidden_witness.partner_present_in_bounded_panel,
        rigid_witness.full_frame_index == 1,
        sum(row.base_fibres for row in strata_rows) == 386,
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        grammar={
            "matrices": "all full-rank 2x3 integral matrices in the frozen [-2,2] panel",
            "metric_fold": "D maps to G=D D^T",
            "ambient_equivalence": "right signed coordinate permutations",
            "unmarked_residual": "ambient orbit of the integral row lattice via row HNF",
            "marked_residual": "homogeneous Aut(G)-fibre over the unmarked lattice orbit",
            "candidate": None,
            "score": None,
            "target_property": None,
        },
        raw_full_rank_matrices=len(rows),
        marked_signed_permutation_orbits=len(rows_by_orbit),
        Gram_observer=Gram_summary,
        Gram_plus_Smith_observer=Smith_summary,
        Gram_plus_normal_observer=normal_summary,
        Gram_plus_Smith_plus_normal_observer=joint_summary,
        Gram_plus_unmarked_lattice_observer=lattice_summary,
        bounded_summary_partitions_coincide=summary_partitions_coincide,
        unmarked_metric_realization_base_fibres=len(lattice_groups),
        full_nontrivial_frame_fibres=full_nontrivial,
        bounded_visible_nontrivial_frame_fibres=visible_nontrivial,
        truncation_hidden_nontrivial_frame_fibres=hidden_nontrivial,
        maximum_full_frame_index=maximum_index,
        homogeneous_fibre_transitivity_checks=transitivity_checks,
        homogeneous_fibre_transitivity_failures=transitivity_failures,
        index_formula_checks=index_checks,
        index_formula_failures=index_failures,
        Cauchy_Binet_checks=len(rows_by_orbit),
        Cauchy_Binet_failures=Cauchy_Binet_failures,
        fibre_strata=strata_rows,
        visible_split=visible_witness,
        truncation_hidden_split=hidden_witness,
        rigid_control=rigid_witness,
        full_factor_called_compression=False,
        Gram_called_integral_orbit_classifier=False,
        bounded_absence_called_impossibility=False,
        normal_called_nonprimitive_lattice_classifier=False,
        failures=sum(not check for check in checks),
        conclusion=(
            "Gram-is-an-effective-real-metric-while-integral-factorization-"
            "has-an-unmarked-row-lattice-realization-and-a-homogeneous-"
            "row-frame-fibre-AutG-over-induced-ambient-stabilizer"
        ),
        digest="",
    ))


def evidence_payload():
    report = build_report()
    checks = {
        "candidate_free": report.grammar["candidate"] is None,
        "bounded_panel_exact": report.raw_full_rank_matrices == 15024,
        "Gram_is_lossy": report.Gram_observer.split_fibres > 0,
        "summary_residuals_remain_lossy": report.Gram_plus_Smith_plus_normal_observer.split_fibres > 0,
        "homogeneous_fibres_transitive": report.homogeneous_fibre_transitivity_failures == 0,
        "orbit_stabilizer_index_exact": report.index_formula_failures == 0,
        "bounded_truncation_hides_partners": report.truncation_hidden_nontrivial_frame_fibres > 0,
        "visible_control_exact": report.visible_split.same_Gram and report.visible_split.same_unmarked_lattice_orbit,
        "hidden_control_exact": report.truncation_hidden_split.same_Gram and report.truncation_hidden_split.same_unmarked_lattice_orbit,
        "rigid_control_collapses": report.rigid_control.full_frame_index == 1,
        "Cauchy_Binet_exact": report.Cauchy_Binet_failures == 0,
        "not_called_compression": not report.full_factor_called_compression,
        "no_Gram_overclaim": not report.Gram_called_integral_orbit_classifier,
        "no_bounded_impossibility": not report.bounded_absence_called_impossibility,
        "no_nonprimitive_normal_overclaim": not report.normal_called_nonprimitive_lattice_classifier,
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
        report.homogeneous_fibre_transitivity_failures == 0,
        report.index_formula_failures == 0,
        report.full_nontrivial_frame_fibres == 36,
        report.truncation_hidden_nontrivial_frame_fibres == 16,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
        committed,
    )
    if not all(checks):
        raise AssertionError("Work 680 factorization metric fibres")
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
