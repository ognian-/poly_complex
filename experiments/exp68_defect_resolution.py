"""Experiment 68 -- Work 53 defect resolutions and reciprocal closure.

Run with Environment A's Sage interpreter::

    sage -python experiments/exp68_defect_resolution.py

The experiment separates graph-cycle boundaries, scalar polynomial
syzygies, and any unconstructed polygraphic coherence cells.  Every matrix is
exact over ``ZZ``, ``QQ[a,b]``, or the fixed ``QQ[a,b,h]`` homogenisation;
Sage's Singular backend independently recomputes the affine and homogeneous
syzygy modules and the graded minimal resolution.
"""

from __future__ import annotations

from collections import Counter
import os
import sys

from sage.all import QQ, ZZ, PolynomialRing, matrix

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import defect_resolution as DR


PASS = 0


def section(title: str) -> None:
    print()
    print(title)
    print("-" * len(title))


def check(label: str, condition: bool, detail: str = "") -> None:
    """Print and fail immediately on a false certificate predicate."""

    global PASS
    condition = bool(condition)
    print(f"  [{'PASS' if condition else 'FAIL'}] {label}"
          + (f" -- {detail}" if detail else ""))
    if not condition:
        raise AssertionError(label)
    PASS += 1


def section_a(data: DR.DefectResolutionData) -> None:
    section("A. Twenty-one occurrences, six defects, and two ideal generators")
    frequencies = Counter(map(str, data.occurrence_defects))
    check("A1 the finite flip graph has 14 vertices and 21 oriented edges",
          len(data.vertices) == 14 and len(data.edges) == 21)
    check("A2 exactly two edge occurrences have zero scalar defect",
          frequencies["0"] == 2 and sum(frequencies.values()) == 21,
          str(frequencies))
    check("A3 the other 19 occurrences realize six signed defects",
          len(data.distinct_defects) == 6
          and set(data.distinct_defects)
          == set(data.occurrence_defects) - {data.ring.zero()})
    check("A4 occurrence multiplicities are frozen, including signs",
          frequencies == Counter({
              "a - b": 5, "-a + b": 4, "a - 1": 4,
              "b - 1": 3, "-b + 1": 2, "-a + 1": 1, "0": 2,
          }), str(frequencies))
    check("A5 every occurrence is literally source potential minus target",
          all(data.occurrence_defects[index]
              == data.potentials[source] - data.potentials[target]
              for index, (source, target) in enumerate(data.edges)))
    check("A6 R^21 -> R^6 -> I is an exact displayed factorisation",
          data.distinct_d1 * data.deduplicate == data.occurrence_d1)
    check("A7 the selected occurrence representatives split deduplication",
          data.deduplicate * data.occurrence_section
          == matrix.identity(data.ring, 6))
    check("A8 R^6 -> R^2 -> I is the displayed minimalisation",
          data.minimal_d1 * data.minimalize == data.distinct_d1)
    check("A9 the scalar ideal is exactly <a-1,b-1>",
          data.ring.ideal(data.occurrence_defects)
          == data.ring.ideal(data.a - 1, data.b - 1))


def section_b(data: DR.DefectResolutionData) -> None:
    section("B. Raw, six-generator, and minimal free resolutions")
    zero_raw = matrix(data.ring, 1, 20, 0)
    zero_six = matrix(data.ring, 1, 5, 0)
    zero_minimal = matrix(data.ring, 1, 1, 0)
    check("B1 the raw complex is R^20 -> R^21 -> R",
          data.occurrence_d2.nrows() == 21
          and data.occurrence_d2.ncols() == 20)
    check("B2 its displayed differential satisfies d1*d2=0",
          data.occurrence_d1 * data.occurrence_d2 == zero_raw)
    check("B3 the six-generator complex is R^5 -> R^6 -> R",
          data.distinct_d2.nrows() == 6
          and data.distinct_d2.ncols() == 5)
    check("B4 its displayed differential satisfies d1*d2=0",
          data.distinct_d1 * data.distinct_d2 == zero_six)
    check("B5 the minimal Koszul complex is R -> R^2 -> R",
          data.minimal_d2.nrows() == 2
          and data.minimal_d2.ncols() == 1)
    check("B6 its displayed differential satisfies d1*d2=0",
          data.minimal_d1 * data.minimal_d2 == zero_minimal)
    check("B7 the raw syzygy basis has full free rank 20",
          data.occurrence_d2.rank() == 20)
    check("B8 the six-generator syzygy basis has full free rank 5",
          data.distinct_d2.rank() == 5)
    check("B9 raw-to-six is a literal chain-map square",
          data.deduplicate * data.occurrence_d2
          == data.distinct_d2
          * matrix(data.ring, data.occurrence_to_distinct_syzygies))
    check("B10 six-to-minimal is a literal chain-map square",
          data.minimalize * data.distinct_d2
          == data.minimal_d2
          * matrix(data.ring, data.distinct_to_minimal_syzygy))

    singular = DR.singular_syzygy_checks(data)
    check("B11 Singular independently reproduces the raw syzygy module",
          singular["raw-module-equality"]
          and singular["raw-singular-rank"])
    check("B12 Singular independently reproduces the six syzygy module",
          singular["six-module-equality"]
          and singular["six-singular-rank"])
    check("B13 raw syzygies split into 19 linear and one quadratic degree",
          data.occurrence_syzygy_degrees == (1,) * 19 + (2,))
    check("B14 six syzygies split into four linear and one quadratic degree",
          data.distinct_syzygy_degrees == (1,) * 4 + (2,))


def _profile_tuple(profile: DR.SmithProfile) -> tuple:
    return (profile.source_rank, profile.target_rank, profile.rank,
            profile.kernel_rank, profile.cokernel_free_rank,
            profile.torsion_invariants)


def section_c(data: DR.DefectResolutionData) -> None:
    section("C. Graph cycles and the two presentation-comparison maps")
    profiles = DR.comparison_profiles(data)
    check("C1 incidence rank 13 gives integral graph-cycle rank 8",
          data.incidence.rank() == 13 and data.cycle_basis.rank() == 8)
    check("C2 every fundamental cycle has zero graph boundary",
          data.incidence * data.cycle_basis == matrix(ZZ, 14, 8, 0))
    check("C3 six pentagons and three squares are kept as occurrences",
          data.face_names
          == tuple(f"pentagon-{i}" for i in range(6))
          + tuple(f"square-{i}" for i in range(3)))
    check("C4 the nine two-face boundaries span all eight graph cycles",
          data.face_boundaries.rank() == 8
          and _profile_tuple(profiles["faces-to-cycles"])
          == (9, 8, 8, 1, 0, ()))
    face_relation = tuple(data.face_to_cycles.right_kernel_matrix().row(0))
    check("C5 their sole integral relation is primitive and fully supported",
          len(face_relation) == 9
          and set(abs(int(value)) for value in face_relation) == {1},
          str(face_relation))
    check("C6 all graph cycles inject into raw occurrence syzygies",
          _profile_tuple(profiles["cycles-to-occurrence"])
          == (8, 20, 8, 0, 12, ()))
    check("C7 raw-to-six has kernel R^15 and zero cokernel",
          _profile_tuple(profiles["occurrence-to-distinct"])
          == (20, 5, 5, 15, 0, ()))
    check("C8 six-to-minimal has kernel R^4 and zero cokernel",
          _profile_tuple(profiles["distinct-to-minimal"])
          == (5, 1, 1, 4, 0, ()))
    check("C9 cycles map to rank three of the five six-syzygy directions",
          _profile_tuple(profiles["cycles-to-distinct"])
          == (8, 5, 3, 5, 2, ()))
    check("C10 no graph cycle reaches the essential Koszul direction",
          _profile_tuple(profiles["cycles-to-minimal"])
          == (8, 1, 0, 8, 1, ()))

    face_labels = matrix(ZZ, data.deduplicate) * data.face_boundaries
    check("C11 all three square boundaries cancel label-by-label",
          face_labels[:, 6:9] == matrix(ZZ, 6, 3, 0))
    check("C12 the six pentagons supply exactly three scalar directions",
          face_labels[:, :6].rank() == 3)
    cycle_to_six = (data.occurrence_to_distinct_syzygies
                    * data.cycles_to_occurrence_syzygies)
    check("C13 every cycle uses only constant six-generator syzygies",
          cycle_to_six[4, :] == matrix(ZZ, 1, 8, 0))
    check("C14 one constant redundancy and the Koszul class are not graph cycles",
          cycle_to_six[:4, :].rank() == 3
          and data.distinct_to_minimal_syzygy * cycle_to_six
          == matrix(ZZ, 1, 8, 0))
    check("C15 the occurrence lift replays every graph cycle literally",
          matrix(data.ring, data.occurrence_d2)
          * matrix(data.ring, data.cycles_to_occurrence_syzygies)
          == matrix(data.ring, data.cycle_basis))


def section_d(data: DR.DefectResolutionData) -> None:
    section("D. Fixed homogenisation, graded free ranks, Betti data, and Hilbert series")
    homogeneous = DR.homogeneous_resolutions(data)
    t_ring = homogeneous.hilbert_series.parent()
    t = t_ring.gen()
    check("D1 standard homogenisation is I^h=<a-h,b-h>",
          homogeneous.ideal
          == homogeneous.ring.ideal(
              homogeneous.variables[0] - homogeneous.variables[2],
              homogeneous.variables[1] - homogeneous.variables[2]))
    check("D2 every homogenised displayed complex still has d^2=0",
          homogeneous.occurrence_d1 * homogeneous.occurrence_d2
          == matrix(homogeneous.ring, 1, 20, 0)
          and homogeneous.distinct_d1 * homogeneous.distinct_d2
          == matrix(homogeneous.ring, 1, 5, 0)
          and homogeneous.minimal_d1 * homogeneous.minimal_d2
          == matrix(homogeneous.ring, 1, 1, 0))
    singular = DR.homogeneous_singular_syzygy_checks(homogeneous)
    check("D3 Singular independently recovers the homogenised raw syzygy module",
          singular["raw-module-equality"]
          and singular["raw-degrees"] == (1,) * 19 + (2,))
    check("D4 Singular independently recovers the homogenised six syzygy module",
          singular["distinct-module-equality"]
          and singular["distinct-degrees"] == (1,) * 4 + (2,))
    check("D5 raw nonminimal graded free ranks are 21 / (19 linear + 1 quadratic)",
          homogeneous.raw_graded_ranks
          == ((0, 0, 1), (1, 1, 21), (2, 1, 19), (2, 2, 1)))
    check("D6 six-generator nonminimal graded ranks retain four linear pairs",
          homogeneous.distinct_graded_ranks
          == ((0, 0, 1), (1, 1, 6), (2, 1, 4), (2, 2, 1)))
    check("D7 the genuine minimal Betti table is the two-variable Koszul table",
          homogeneous.minimal_betti
          == ((0, 0, 1), (1, 1, 2), (2, 2, 1)))
    check("D8 Singular independently returns that minimal graded table",
          homogeneous.singular_betti == homogeneous.minimal_betti)
    check("D9 all three alternating graded-rank sums have numerator (1-t)^2",
          1 - 21 * t + 19 * t + t**2
          == 1 - 6 * t + 4 * t + t**2
          == 1 - 2 * t + t**2 == (1 - t)**2)
    check("D10 R^h/I^h has Hilbert series 1/(1-t)",
          homogeneous.hilbert_series == 1 / (1 - t))


def section_e() -> None:
    section("E. Represented U(2,4): saturation equals reciprocal closure")
    closure = DR.represented_u24_reciprocal_closure()
    check("E1 all four coefficient-sensitive circuit polynomials are retained",
          len(closure.circuit_generators) == 4)
    check("E2 their ideal has the three-element reduced Groebner basis",
          len(closure.circuit_ideal.groebner_basis()) == 3)
    check("E3 the circuit ideal is a prime scheme of affine dimension two",
          closure.circuit_ideal.dimension() == 2
          and closure.circuit_ideal.is_prime())
    check("E4 coordinate-product saturation changes nothing",
          closure.saturation_exponent == 0
          and closure.saturation == closure.circuit_ideal)
    check("E5 independent inverse-graph elimination gives the same scheme",
          closure.elimination_closure == closure.saturation)
    check("E6 the equality is equality of ideals, not just sampled zero sets",
          closure.elimination_closure.groebner_basis()
          == closure.saturation.groebner_basis())

    # Negative control: one circuit equation leaves a hypersurface, even after
    # restricting to the torus; it cannot define the reciprocal plane closure.
    one = closure.ring.ideal(closure.circuit_generators[0])
    one_saturated, _ = one.saturation(
        closure.ring.ideal(closure.coordinate_product))
    check("E7 one circuit is an insufficient closure presentation",
          one_saturated != closure.saturation
          and one_saturated.dimension() == 3)
    point = (QQ(1) / 2, QQ(1) / 5, QQ(1) / 12, QQ(1) / 17)
    check("E8 the exact reciprocal-rowspace torus fixture lies on the scheme",
          all(generator(*point) == 0
              for generator in closure.circuit_generators))


def section_f(data: DR.DefectResolutionData) -> None:
    section("F. Adversarial enumeration, deletion, and scope controls")
    reversed_edges = tuple(reversed(data.edges))
    reversed_cycles = DR.fundamental_cycle_basis(data.vertices, reversed_edges)
    permutation = [data.edges.index(edge) for edge in reversed_edges]
    reversed_incidence = data.incidence[:, permutation]
    reversed_dedup = matrix(ZZ, data.deduplicate)[:, permutation]
    check("F1 reversed edge enumeration preserves graph-cycle rank",
          reversed_cycles.rank() == 8
          and reversed_incidence * reversed_cycles == matrix(ZZ, 14, 8, 0))
    check("F2 reversed enumeration preserves rank-three labelled cycle image",
          (reversed_dedup * reversed_cycles).rank() == 3)

    corrupted = list(data.occurrence_defects)
    first_nonzero = next(index for index, value in enumerate(corrupted) if value)
    corrupted[first_nonzero] = -corrupted[first_nonzero]
    check("F3 corrupting one orientation destroys exact cycle telescoping",
          matrix(data.ring, 1, 21, corrupted)
          * matrix(data.ring, data.cycle_basis)
          != matrix(data.ring, 1, 8, 0))
    check("F4 deleting one face leaves a basis, deleting two loses a cycle",
          data.face_boundaries[:, 1:].rank() == 8
          and data.face_boundaries[:, 2:].rank() == 7)

    specialization = {data.a: 1, data.b: 1}
    check("F5 scalar specialization can erase every defect without erasing incidence",
          all(defect.subs(specialization) == 0
              for defect in data.occurrence_defects)
          and data.incidence.rank() == 13)
    check("F6 the essential algebraic syzygy has polynomial coefficients",
          any(not entry.is_constant()
              for entry in data.distinct_d2[:, 4].list()))
    check("F7 no computed matrix supplies a polygraphic 2- or 3-cell lift",
          data.face_names[-1] == "square-2"
          and not hasattr(data, "polygraphic_cells"),
          "associahedral boundaries remain graph data, not rewrite coherence")


def main() -> None:
    print("Experiment 68 -- defect resolutions / OT reciprocal closure")
    data = DR.hexagon_defect_resolution()
    section_a(data)
    section_b(data)
    section_c(data)
    section_d(data)
    section_e()
    section_f(data)
    section("G. Deterministic summary")
    print(f"  assertions passed                    : {PASS}")
    print("  free resolutions (raw/six/minimal)  : 21<-20 / 6<-5 / 2<-1")
    print("  graph cycles / labelled image rank  : 8 / 3")
    print("  reciprocal closure                  : prime dim-2, already saturated")
    print()
    print(f"ALL {PASS} WORK-53 ASSERTIONS PASSED")


if __name__ == "__main__":
    main()
