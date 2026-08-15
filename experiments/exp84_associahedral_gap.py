"""Experiment 84 -- exact associahedral comparison-gap package.

Run in Environment A::

    sage -python -u experiments/exp84_associahedral_gap.py

The primary package independently rebuilds the labelled hexagon cells and
defect resolutions.  This gate adds separate recursive-triangulation, basis,
orientation, historical-transport, homogeneous, and dihedral controls.  Full
chain-map cones are never conflated with cones of maps concentrated in one
module degree.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import replace
import os
from pathlib import Path
import subprocess
import sys

from sage.all import QQ, ZZ, identity_matrix, matrix


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import associahedral_gap as AG  # noqa: E402
from apoly.secondary import (  # noqa: E402
    triangulation_diagonals,
    triangulations_convex_ngon,
)


PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}")


def check(label: str, condition: bool, detail: object = "") -> None:
    global PASS
    if not bool(condition):
        raise AssertionError(f"{label}: {detail!r}")
    PASS += 1
    suffix = "" if detail == "" else f" -- {detail}"
    print(f"  [PASS] {label}{suffix}")


def rejects(label: str, error: type[BaseException], thunk) -> None:
    try:
        thunk()
    except error:
        check(label, True)
    else:
        check(label, False, f"expected {error.__name__}")


def run_checked(label: str, command: list[str], cwd: Path,
                needle: str = "") -> None:
    environment = dict(os.environ)
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    environment["PYTHONPYCACHEPREFIX"] = "/tmp/apoly-exp84-subprocess-pycache"
    result = subprocess.run(
        command, cwd=cwd, env=environment, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
    )
    check(label, result.returncode == 0 and (not needle or needle in result.stdout),
          f"returncode={result.returncode}")


def profile(profile: AG.SmithProfile) -> tuple:
    return (
        profile.source_rank,
        profile.target_rank,
        profile.rank,
        profile.kernel_rank,
        profile.cokernel_free_rank,
        profile.torsion_invariants,
        profile.saturated_image,
    )


def independent_clusters() -> tuple[AG.Cluster, ...]:
    return tuple(sorted(
        tuple(sorted(triangulation_diagonals(item, 6)))
        for item in triangulations_convex_ngon(6)
    ))


def section_a(data: AG.AssociahedralGapData) -> None:
    section("A. Independently reconstructed hexagon cellular complex")
    cellular = data.cellular
    check("A1 the nine diagonal order is explicit and canonical",
          cellular.diagonals
          == ((0, 2), (0, 3), (0, 4), (1, 3), (1, 4), (1, 5),
              (2, 4), (2, 5), (3, 5)))
    check("A2 diagonal-set enumeration gives exactly fourteen clusters",
          len(cellular.clusters) == 14 and len(set(cellular.clusters)) == 14)
    check("A3 an independent recursive triangulation oracle gives the same clusters",
          cellular.clusters == independent_clusters())
    check("A4 sharing two diagonals gives exactly twenty-one flips",
          len(cellular.edges) == 21
          and all(len(set(cellular.clusters[left])
                      & set(cellular.clusters[right])) == 2
                  for left, right in cellular.edges))
    degrees = Counter(vertex for edge in cellular.edges for vertex in edge)
    check("A5 the independently oriented flip graph is cubic and connected",
          set(degrees.values()) == {3}
          and cellular.smith_incidence.profile.rank == 13)
    check("A6 the nine fixed-diagonal facets have six pentagons and three squares",
          Counter(map(len, cellular.facets)) == Counter({5: 6, 4: 3}))
    check("A7 the exact cellular dimensions are 14 <- 21 <- 9 <- 1",
          cellular.incidence.dimensions() == (14, 21)
          and cellular.facet_boundaries.dimensions() == (21, 9)
          and cellular.top_boundary.dimensions() == (9, 1))
    check("A8 both cellular boundary composites vanish literally",
          cellular.incidence * cellular.facet_boundaries == 0
          and cellular.facet_boundaries * cellular.top_boundary == 0)
    check("A9 ranks 13,8,1 give the contractible cellular homology profile",
          (cellular.incidence.rank(), cellular.facet_boundaries.rank(),
           cellular.top_boundary.rank()) == (13, 8, 1))
    check("A10 all cellular Smith witnesses include exact unimodular U,V",
          cellular.smith_incidence.verifies()
          and cellular.smith_facets.verifies()
          and cellular.smith_top.verifies())
    check("A11 every nonzero cellular Smith invariant is one",
          cellular.smith_incidence.profile.torsion_invariants == ()
          and cellular.smith_facets.profile.nonzero_invariants == (1,) * 8
          and cellular.smith_top.profile.nonzero_invariants == (1,))
    check("A12 the canonical top boundary is primitive and fully supported",
          tuple(cellular.top_boundary.column(0))
          == (1, -1, 1, -1, 1, -1, 1, 1, -1))
    check("A13 the deterministic fundamental basis is saturated of rank eight",
          cellular.cycle_basis.dimensions() == (21, 8)
          and cellular.incidence * cellular.cycle_basis == 0
          and AG.smith_witness(cellular.cycle_basis).profile
          == AG.SmithProfile(8, 21, 8, 0, 13, (), (1,) * 8, True))
    check("A14 facet coordinates replay every oriented boundary",
          cellular.cycle_basis * cellular.facet_to_cycles
          == cellular.facet_boundaries)
    check("A15 nine facets generate all cycles with one primitive relation",
          profile(cellular.smith_facet_coordinates.profile)
          == (9, 8, 8, 1, 0, (), True)
          and cellular.facet_to_cycles * cellular.top_boundary == 0)


def section_b(data: AG.AssociahedralGapData) -> None:
    section("B. Independently reconstructed defect resolutions")
    defect = data.defect
    a, b = defect.variables
    check("B1 the declared labels are exactly [1,a,b,1,1,1]",
          defect.labels == (1, a, b, 1, 1, 1))
    check("B2 every cluster has four independently recovered triangles",
          len(defect.triangles) == 14
          and all(len(row) == 4 for row in defect.triangles))
    check("B3 potentials are exact triangle-product sums in cluster order",
          defect.potentials == (
              a*b + b + 2, a*b + b + 2, a*b + 2*b + 1,
              a*b + 3*b, a*b + 2*b + 1, a*b + a + 2,
              a*b + a + 2, a*b + 2*a + 1, a*b + a + b + 1,
              a*b + 3*a, a*b + 2*a + 1, a*b + 2*a + b,
              a*b + a + 2*b, a*b + a + b + 1,
          ))
    frequencies = Counter(map(str, defect.occurrence_defects))
    check("B4 the twenty-one source-minus-target defects retain two zeros",
          sum(frequencies.values()) == 21 and frequencies["0"] == 2)
    check("B5 the six signed generator order is explicit",
          defect.six_generators
          == (b - 1, a - 1, b - a, a - b, 1 - a, 1 - b))
    check("B6 occurrence-to-six and six-to-minimal factorizations are literal",
          defect.six_d1 * matrix(defect.ring, defect.occurrence_to_six)
          == defect.occurrence_d1
          and defect.minimal_d1 * matrix(defect.ring, defect.six_to_minimal)
          == defect.six_d1)
    check("B7 the selected occurrence representatives split deduplication",
          defect.occurrence_to_six * defect.occurrence_section
          == identity_matrix(ZZ, 6))
    check("B8 raw, six, and minimal differential shapes remain distinct",
          defect.occurrence_d2.dimensions() == (21, 20)
          and defect.six_d2.dimensions() == (6, 5)
          and defect.minimal_d2.dimensions() == (2, 1))
    check("B9 all three displayed resolutions satisfy d squared zero",
          defect.occurrence_d1 * defect.occurrence_d2 == 0
          and defect.six_d1 * defect.six_d2 == 0
          and defect.minimal_d1 * defect.minimal_d2 == 0)
    check("B10 raw-to-six is a literal syzygy chain-map square",
          matrix(defect.ring, defect.occurrence_to_six) * defect.occurrence_d2
          == defect.six_d2 * matrix(
              defect.ring, defect.occurrence_to_six_syzygies))
    check("B11 six-to-minimal is a literal syzygy chain-map square",
          matrix(defect.ring, defect.six_to_minimal) * defect.six_d2
          == defect.minimal_d2 * matrix(
              defect.ring, defect.six_to_minimal_syzygy))
    check("B12 raw and six syzygy matrices have full ranks twenty and five",
          defect.occurrence_d2.rank() == 20 and defect.six_d2.rank() == 5)
    check("B13 the minimal ideal is exactly <a-1,b-1>",
          defect.ring.ideal(defect.occurrence_defects)
          == defect.ring.ideal(a - 1, b - 1))
    check("B14 raw/compressed/minimal graded ranks remain separate",
          defect.raw_graded_ranks
          == ((0, 0, 1), (1, 1, 21), (2, 1, 19), (2, 2, 1))
          and defect.six_graded_ranks
          == ((0, 0, 1), (1, 1, 6), (2, 1, 4), (2, 2, 1))
          and defect.minimal_graded_ranks
          == ((0, 0, 1), (1, 1, 2), (2, 2, 1)))


def section_c(data: AG.AssociahedralGapData) -> None:
    section("C. Exact comparison-gap maps and complete Smith data")
    maps = (data.face_to_cycles, data.cycles_to_raw,
            data.cycles_to_six, data.cycles_to_minimal)
    check("C1 every comparison has a replaying full Smith certificate",
          all(item.smith.verifies() for item in maps))
    check("C2 face generators have profile 9 -> 8 of rank eight",
          profile(data.face_to_cycles.smith.profile)
          == (9, 8, 8, 1, 0, (), True))
    check("C3 graph cycles inject saturatedly into raw syzygies",
          profile(data.cycles_to_raw.smith.profile)
          == (8, 20, 8, 0, 12, (), True))
    check("C4 graph cycles have rank-three saturated image in six syzygies",
          profile(data.cycles_to_six.smith.profile)
          == (8, 5, 3, 5, 2, (), True))
    check("C5 graph cycles map literally to zero in the minimal direction",
          profile(data.cycles_to_minimal.smith.profile)
          == (8, 1, 0, 8, 1, (), True)
          and data.cycles_to_minimal.matrix == matrix(ZZ, 1, 8, 0))
    check("C6 the raw coordinate lift replays each graph cycle",
          data.defect.occurrence_d2
          * matrix(data.defect.ring, data.cycles_to_raw.matrix)
          == matrix(data.defect.ring, data.cellular.cycle_basis))
    check("C7 the six coordinate lift replays its deduplicated cycle image",
          data.defect.six_d2
          * matrix(data.defect.ring, data.cycles_to_six.matrix)
          == matrix(data.defect.ring,
                    data.defect.occurrence_to_six * data.cellular.cycle_basis))
    check("C8 the graph image has no quadratic/Koszul coordinate",
          data.cycles_to_six.matrix[4, :] == matrix(ZZ, 1, 8, 0))
    check("C9 all four cokernels are torsion-free at the integral constant level",
          all(not item.smith.profile.torsion_invariants for item in maps))
    check("C10 the comparison package records full kernels and cokernels, not rank gaps alone",
          tuple((item.smith.profile.kernel_rank,
                 item.smith.profile.cokernel_free_rank) for item in maps)
          == ((1, 0), (0, 12), (5, 2), (8, 1)))


def section_d(data: AG.AssociahedralGapData) -> None:
    section("D. Genuine chain maps versus concentrated-module cones")
    chains = (data.raw_chain_map, data.six_chain_map, data.minimal_chain_map)
    check("D1 all three affine cellular comparisons are genuine chain maps",
          all(item.verifies for item in chains))
    check("D2 every full map uses all degrees 0 through 3 with zero target degree 3",
          all(item.f0.ncols() == 14 and item.f1.ncols() == 21
              and item.f2.ncols() == 9 and item.f3.dimensions() == (0, 1)
              for item in chains))
    check("D3 the degree-zero map is negative potential evaluation",
          all(item.f0 == data.raw_chain_map.f0 for item in chains)
          and tuple(data.raw_chain_map.f0.row(0))
          == tuple(-value for value in data.defect.potentials))
    a, b = data.defect.variables
    check("D4 every vertex induces multiplication by -4 on H0=R/I",
          all(item.induced_h0_multiplier == -4 for item in chains)
          and all(value.subs({a: 1, b: 1}) == 4
                  for value in data.defect.potentials))
    check("D5 full chain-map cones all have H1=I and no H0 or higher homology",
          tuple((item.h0, item.h1, item.h2_and_higher)
                for item in data.full_cones)
          == (("0", "I=<a-1,b-1>", "0"),) * 3)
    check("D6 concentrated cycle-to-raw cone has only cokernel R^12",
          data.concentrated_cones[0]
          == AG.ConeHomology("cycles-to-raw",
                             "cone of concentrated free-module map",
                             "R^12", "0", "0"))
    check("D7 concentrated cycle-to-six cone is H1=R^5, H0=R^2",
          (data.concentrated_cones[1].h1,
           data.concentrated_cones[1].h0) == ("R^5", "R^2"))
    check("D8 concentrated zero map has H1=R^8 and H0=R",
          (data.concentrated_cones[2].h1,
           data.concentrated_cones[2].h0) == ("R^8", "R"))
    check("D9 the two cone interpretations are named differently",
          {item.interpretation for item in data.full_cones}
          == {"cone of the genuine full affine chain map"}
          and all("concentrated" in item.interpretation
                  for item in data.concentrated_cones))


def section_e(data: AG.AssociahedralGapData) -> None:
    section("E. Homogeneous repair and adversarial naive homogenization")
    check("E1 three homogeneous degree-two cellular maps are retained",
          tuple(item.target for item in data.homogeneous_maps)
          == ("raw", "six", "minimal")
          and all(item.map_degree == 2 for item in data.homogeneous_maps))
    check("E2 every homogeneous target resolves I_h=<a-h,b-h>",
          all(tuple(map(str, item.ideal_generators)) == ("a - h", "b - h")
              for item in data.homogeneous_maps))
    check("E3 multiplying f1 and f2 by h repairs every chain square",
          all(item.verifies for item in data.homogeneous_maps))
    check("E4 keeping the affine f1 fails every first homogeneous square",
          all(item.naive_f1_residual != 0
              and item.naive_f1_residual.rank() == 1
              for item in data.homogeneous_maps))
    check("E5 homogeneous full cones retain H1=I_h and H0=QQ[h]/h^2",
          all(item.cone_h1 == "<a-h,b-h>"
              and item.cone_h0 == "QQ[h]/(h^2)"
              for item in data.homogeneous_maps))


def section_f(data: AG.AssociahedralGapData) -> None:
    section("F. Dihedral cellular covariance and label stabilizers")
    rel = data.relabelling
    check("F1 all twelve D6 actions are present exactly once",
          tuple(item.name for item in rel.actions)
          == tuple(f"r{i}" for i in range(6)) + tuple(f"s{i}" for i in range(6)))
    check("F2 every action is a signed cellular chain automorphism",
          all(item.cellular_chain_map for item in rel.actions))
    check("F3 the top orientation character is the exact alternating pattern",
          tuple(item.top_sign for item in rel.actions)
          == (1, -1, 1, -1, 1, -1, -1, 1, -1, 1, -1, 1))
    by_name = {item.name: item for item in rel.actions}
    check("F4 the rotation generator has order six in dimensions 0,1,2",
          by_name["r1"].vertex_matrix**6 == identity_matrix(ZZ, 14)
          and by_name["r1"].edge_matrix**6 == identity_matrix(ZZ, 21)
          and by_name["r1"].facet_matrix**6 == identity_matrix(ZZ, 9))
    check("F5 the reflection generator squares to identity",
          by_name["s0"].vertex_matrix**2 == identity_matrix(ZZ, 14)
          and by_name["s0"].edge_matrix**2 == identity_matrix(ZZ, 21)
          and by_name["s0"].facet_matrix**2 == identity_matrix(ZZ, 9))
    check("F6 the D6 conjugation relation holds on every cellular degree",
          by_name["s0"].vertex_matrix * by_name["r1"].vertex_matrix
          * by_name["s0"].vertex_matrix == by_name["r5"].vertex_matrix
          and by_name["s0"].edge_matrix * by_name["r1"].edge_matrix
          * by_name["s0"].edge_matrix == by_name["r5"].edge_matrix
          and by_name["s0"].facet_matrix * by_name["r1"].facet_matrix
          * by_name["s0"].facet_matrix == by_name["r5"].facet_matrix)
    check("F7 generic labels have only the identity strict stabilizer",
          rel.generic_strict_stabilizer == ("r0",))
    check("F8 reflection s3 is semilinear on potentials and raw occurrences",
          rel.generic_semilinear_stabilizer == (("s3", "a<->b"),)
          and rel.semilinear_potential_covariance
          and rel.semilinear_occurrence_covariance)
    check("F8a the natural six-generator permutation is not strictly covariant",
          not rel.six_strict_covariance
          and rel.six_covariance_residual_rank == 3
          and not rel.arbitrary_six_linear_covariance_exists
          and (rel.six_rowspace_rank,
               rel.six_augmented_rowspace_rank) == (6, 9))
    check("F8b the six-generator residual is a constant syzygy homotopy",
          data.defect.six_d2
          * matrix(data.defect.ring, rel.six_covariance_homotopy)
          == matrix(data.defect.ring, rel.six_covariance_residual)
          and rel.six_homotopy_koszul_row_zero
          and rel.six_residual_killed_by_d1
          and rel.six_residual_killed_by_minimalization)
    compressed = matrix(
        ZZ, data.defect.six_to_minimal * data.defect.occurrence_to_six)
    check("F8c minimal compression restores strict a<->b covariance",
          rel.minimal_strict_covariance
          and rel.minimal_natural_permutation * compressed
          == compressed * by_name["s3"].edge_matrix)
    check("F9 specializing a=b restores exactly a C2 stabilizer",
          rel.equal_parameter_stabilizer == ("r0", "s3"))
    check("F10 all-unit labels restore D6 but collapse the defect presentation",
          len(rel.all_unit_stabilizer) == 12 and rel.all_unit_defect_rank == 0)


def section_g(data: AG.AssociahedralGapData) -> None:
    section("G. Basis/orientation controls, formalization, and history")
    historical = AG.compare_to_historical_work53(data)
    check("G1 deferred comparison recovers the independent old-to-new vertex permutation",
          historical.old_to_canonical_vertices
          == (13, 12, 10, 11, 9, 4, 3, 6, 1, 8, 7, 2, 5, 0))
    check("G2 historical incidence/facet boundaries transport literally",
          historical.cellular_boundaries_match)
    check("G3 historical occurrence defects transport with signed edge orientations",
          historical.defect_rows_match)
    check("G4 the historical and independent gap profile tables agree",
          historical.profile_table_matches)
    check("G5 the two fundamental cycle bases differ unimodularly",
          abs(int(historical.cycle_basis_change.det())) == 1)

    shear = identity_matrix(ZZ, 8)
    shear[0, 1] = 1
    changed_cycles = data.cellular.cycle_basis * shear
    changed_faces = shear.inverse() * data.cellular.facet_to_cycles
    changed_raw = data.cycles_to_raw.matrix * shear
    check("G6 a nontrivial unimodular cycle-basis change preserves face boundaries",
          changed_cycles != data.cellular.cycle_basis
          and changed_cycles * changed_faces == data.cellular.facet_boundaries)
    check("G7 basis change preserves every comparison Smith profile",
          AG.smith_witness(changed_faces).profile
          == data.face_to_cycles.smith.profile
          and AG.smith_witness(changed_raw).profile
          == data.cycles_to_raw.smith.profile)

    reversed_facets = matrix(
        ZZ, [list(row) for row in data.cellular.facet_boundaries.rows()])
    reversed_facets[:, 0] *= -1
    reversed_top = matrix(
        ZZ, [list(row) for row in data.cellular.top_boundary.rows()])
    reversed_top[0, 0] *= -1
    check("G8 coherent reversal of one facet preserves the chain complex",
          data.cellular.incidence * reversed_facets == 0
          and reversed_facets * reversed_top == 0)
    check("G9 reversing a facet without its top incidence is detected",
          reversed_facets * data.cellular.top_boundary != 0)

    forged_diagonal = matrix(
        ZZ, [list(row) for row in data.face_to_cycles.smith.diagonal.rows()])
    forged_diagonal[0, 0] = 2
    non_diagonal = matrix(ZZ, [[0, 1], [1, 0]])
    forged_normal_form = AG.SmithWitness(
        non_diagonal,
        non_diagonal,
        identity_matrix(ZZ, 2),
        identity_matrix(ZZ, 2),
        AG.SmithProfile(2, 2, 0, 2, 2, (), (), True),
    )
    check("G10 forged diagonal and non-diagonal Smith forms both fail",
          not replace(data.face_to_cycles.smith,
                      diagonal=forged_diagonal).verifies()
          and not forged_normal_form.verifies())
    check("G11 all five dangerous global promotions remain explicit nonclaims",
          len(data.exact_nonclaims) == 5
          and any("Pluecker" in item for item in data.exact_nonclaims)
          and any("polygraphic" in item for item in data.exact_nonclaims))

    lean = (ROOT / "env-lean/EnvLean/AssociahedralGap.lean").read_text()
    check("G12 Lean proves the historical primitive kernel and unit minor",
          "theorem faceRelation_spans_kernel" in lean
          and "theorem faceUnitMinor_det" in lean)
    check("G13 Lean proves the graph-cycle-to-minimal composite is zero",
          "theorem cyclesToMinimalSyzygy_zero" in lean)
    run_checked("G14 focused AssociahedralGap Lean file compiles",
                ["lake", "env", "lean", "EnvLean/AssociahedralGap.lean"],
                ROOT / "env-lean")
    run_checked("G15 predecessor Work-53 defect-resolution gate passes",
                [sys.executable, "-u", "experiments/exp68_defect_resolution.py"],
                ROOT, "ALL 63 WORK-53 ASSERTIONS PASSED")
    run_checked("G16 predecessor Work-55 polytope gate passes",
                [sys.executable, "-u", "experiments/exp70_secondary_persistence.py"],
                ROOT, "ALL 56 WORK-55 ASSERTIONS PASSED")
    run_checked("G17 Detour source/contract gate passes unchanged",
                [sys.executable, "-u", "experiments/exp83_detour_contracts.py"],
                ROOT, "All 80 Detour-1 contract checks passed")


def main() -> int:
    print("=" * 78)
    print("exp84 -- exact associahedral comparison gap")
    print("=" * 78)
    data = AG.build_associahedral_gap()
    section_a(data)
    section_b(data)
    section_c(data)
    section_d(data)
    section_e(data)
    section_f(data)
    section_g(data)
    print()
    print(f"All {PASS} Work-69 associahedral-gap checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
