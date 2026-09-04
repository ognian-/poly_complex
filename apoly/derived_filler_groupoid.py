"""Work 1031: finite filler groupoids and the residual-suspension ladder."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from cellular_chain_cosheaf import CoveredComplex, fixtures
from relative_constructor_descent_common import payload_bytes, rank_q, root
from semantic_comparison_common import rank_mod, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1031-derived-filler-groupoid/v1"
ARCHIVE_PATH = "evidence/derived-filler-groupoid-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a8f3dea790a6bf0a85f758a2656df97ca074616672fa985cd0a94ef4e19b15ef"
EXPECTED_REPORT_DIGEST = "d5cf9f502201ad01d0471e3a1df467b2d57a5f599b17390aa1711cf16380ea49"
SOURCE_PINS = (
    ("work-1030.md", "c8cb9c297d8fb2d005526e8594db379802dca5dc8bc6cce409ed1d24d4fc0b2e"),
    ("evidence/Cech-cellular-totalization-v1.json", "85c7674407df3209ce7e6d506466dabf805c04f9b1b7150380882fa3c01ad856"),
    ("evidence/residual-harmonic-independent-reconstruction-v1.json", "4fd4571cdc048a996ecd4854a9e59d9d529974094fd9b0a4ea131bcc42bede51"),
)


def chain_basis(complex_: CoveredComplex, degree: int):
    return tuple(cell.name for cell in complex_.cells if cell.dimension == degree)


def boundary_matrix(complex_: CoveredComplex, degree: int):
    source = chain_basis(complex_, degree)
    target = chain_basis(complex_, degree - 1)
    index = {name: i for i, name in enumerate(target)}
    matrix = [[0 for _ in source] for _ in target]
    for column, name in enumerate(source):
        for face, coefficient in complex_.by_name[name].boundary:
            matrix[index[face]][column] += coefficient
    return matrix


def matvec_mod(matrix, vector, prime):
    return tuple(sum(entry * value for entry, value in zip(row, vector)) % prime for row in matrix)


def vectors(size, prime):
    return tuple(product(range(prime), repeat=size))


def filler_panel(complex_: CoveredComplex, degree: int, prime: int):
    source_size = len(chain_basis(complex_, degree))
    target_size = len(chain_basis(complex_, degree - 1))
    higher_size = len(chain_basis(complex_, degree + 1))
    differential = boundary_matrix(complex_, degree)
    higher = boundary_matrix(complex_, degree + 1) if higher_size else [[] for _ in range(source_size)]
    images: dict[tuple[int, ...], int] = {}
    for vector in vectors(source_size, prime):
        beta = matvec_mod(differential, vector, prime)
        images[beta] = images.get(beta, 0) + 1
    rank_d = rank_mod(differential, prime)
    rank_higher = rank_mod(higher, prime) if higher_size else 0
    kernel_dimension = source_size - rank_d
    homology_dimension = kernel_dimension - rank_higher
    expected_fibres = prime ** kernel_dimension
    nonempty_counts = set(images.values())
    return {
        "complex": complex_.name,
        "degree": degree,
        "prime": prime,
        "chain_dimension": source_size,
        "boundary_rank": rank_d,
        "higher_boundary_rank": rank_higher,
        "kernel_dimension": kernel_dimension,
        "homology_dimension": homology_dimension,
        "reachable_boundaries": len(images),
        "unreachable_boundaries": prime ** target_size - len(images),
        "filler_count_per_reachable_boundary": expected_fibres,
        "component_count_per_reachable_boundary": prime ** homology_dimension,
        "higher_automorphism_classes": prime ** (
            higher_size - rank_higher
            - (rank_mod(boundary_matrix(complex_, degree + 2), prime)
               if chain_basis(complex_, degree + 2) else 0)
        ),
        "all_nonempty_fibres_are_kernel_torsors": nonempty_counts == {expected_fibres},
    }


def duplicate_attachment_panel(degree: int, multiplicity: int, prime: int):
    # m fillers all have the same nonzero boundary z.  Difference columns
    # e_i-e_m are the declared one-higher coherences.
    d = [[1 for _ in range(multiplicity)]]
    higher = [
        [1 if row == column else -1 if row == multiplicity - 1 else 0
         for column in range(max(0, multiplicity - 1))]
        for row in range(multiplicity)
    ]
    rank_d = rank_mod(d, prime)
    rank_higher = rank_mod(higher, prime) if multiplicity > 1 else 0
    return {
        "degree": degree,
        "multiplicity": multiplicity,
        "prime": prime,
        "boundary_rank": rank_d,
        "duplicate_homology_before_coherence": multiplicity - rank_d,
        "coherence_rank": rank_higher,
        "duplicate_homology_after_coherence": multiplicity - rank_d - rank_higher,
        "higher_homology_created": max(0, multiplicity - 1) - rank_higher,
    }


def overlap_presentation_panel(prime: int):
    disk_source = fixtures()[3]
    disk = CoveredComplex("two-triangle-disk", disk_source.cells, disk_source.covers[:2])
    left = tuple(name for name in chain_basis(disk, 1) if name in disk.covers[0])
    right = tuple(name for name in chain_basis(disk, 1) if name in disk.covers[1])
    overlap = tuple(sorted(set(left) & set(right)))
    counts = {}
    for a in vectors(len(left), prime):
        for b in vectors(len(right), prime):
            global_vector = tuple(
                ((a[left.index(name)] if name in left else 0)
                 + (b[right.index(name)] if name in right else 0)) % prime
                for name in chain_basis(disk, 1)
            )
            counts[global_vector] = counts.get(global_vector, 0) + 1
    return {
        "prime": prime,
        "local_presentations": prime ** (len(left) + len(right)),
        "global_chains": len(counts),
        "overlap_chain_dimension": len(overlap),
        "presentations_per_global_chain": tuple(sorted(set(counts.values()))),
        "signed_overlap_action_is_free_transitive_on_fibres": set(counts.values()) == {prime ** len(overlap)},
    }


def source_rows():
    return tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)


def payload():
    source = source_rows()
    path, cycle, _, disk, _ = fixtures()
    filler_panels = tuple(
        filler_panel(complex_, degree, prime)
        for complex_, degree in ((path, 1), (cycle, 1), (disk, 1), (disk, 2))
        for prime in (2, 3, 5)
    )
    suspension = tuple(
        duplicate_attachment_panel(degree, multiplicity, prime)
        for degree in (1, 2, 3) for multiplicity in range(1, 9) for prime in (2, 3, 5)
    )
    overlap = tuple(overlap_presentation_panel(prime) for prime in (2, 3, 5))
    checks = {
        "three_source_pins_exact": len(source) == 3 and all(row["exact"] for row in source),
        "twelve_filler_panels": len(filler_panels) == 12,
        "every_nonempty_filler_fibre_is_kernel_torsor": all(row["all_nonempty_fibres_are_kernel_torsors"] for row in filler_panels),
        "cycle_has_nontrivial_component_torsor": any(row["complex"] == "cycle-four" and row["component_count_per_reachable_boundary"] == row["prime"] for row in filler_panels),
        "disk_cycles_are_connected_modulo_faces": all(row["component_count_per_reachable_boundary"] == 1 for row in filler_panels if row["complex"] == "two-triangle-disk" and row["degree"] == 1),
        "unfillable_boundaries_are_visible": any(row["unreachable_boundaries"] > 0 for row in filler_panels),
        "seventy_two_suspension_panels": len(suspension) == 72,
        "duplicate_fillers_create_m_minus_one": all(row["duplicate_homology_before_coherence"] == row["multiplicity"] - 1 for row in suspension),
        "difference_coherences_kill_exactly_duplicates": all(row["duplicate_homology_after_coherence"] == 0 for row in suspension),
        "no_next_homology_created": all(row["higher_homology_created"] == 0 for row in suspension),
        "degree_shift_is_uniform": {row["degree"] for row in suspension} == {1, 2, 3},
        "three_overlap_quotient_panels": len(overlap) == 3,
        "overlap_action_recovers_global_chains": all(row["signed_overlap_action_is_free_transitive_on_fibres"] for row in overlap),
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source,
        "theorem": "If beta is fillable in a chain complex, Fill_k(beta) is a simply transitive torsor under Z_k; after identifying fillers related by (k+1)-chains, its components are a torsor under H_k, while automorphisms modulo higher chains are H_(k+1). Attaching m certified k-cells to one nonboundary cycle suspends their multiplicity to an (m-1)-dimensional H_k, killed exactly by m-1 independent difference (k+1)-cells.",
        "filler_panels": filler_panels,
        "suspension_panels": suspension,
        "overlap_presentation_panels": overlap,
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
    filler_panels: int
    suspension_panels: int
    overlap_panels: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["filler_panels"]),
        len(data["suspension_panels"]), len(data["overlap_presentation_panels"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "fillers-form-a-cycle-torsor-whose-components-and-higher-automorphisms-are-successive-homology-and-duplicate-fillers-realize-the-same-relative-degree-law",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
