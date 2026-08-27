#!/usr/bin/env python3
"""Experiment 157: Work-142 typed carrier-metric release gate."""

from __future__ import annotations

from dataclasses import replace
from collections import Counter
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile


if len(sys.argv) != 1:
    raise SystemExit("exp157 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]

try:
    import sage.all  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP157_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP157_REEXEC"] = "1"
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    os.execve(
        loader,
        (
            str(loader), "--library-path",
            ":".join((
                str(glibc_root / "lib64"),
                str(glibc_root / "usr/lib64"),
                str(scientific_root / "lib"),
            )),
            str(python), str(Path(__file__).resolve()),
        ),
        environment,
    )

sys.path.insert(0, str(ROOT))

from apoly import carrier_metric_controls as work  # noqa: E402
from apoly import carrier_metric_controls_review as review  # noqa: E402
from apoly import operation_fold as core  # noqa: E402


EXPECTED_HASHES = {
    "apoly/carrier_metric_controls.py":
        "e949f5a7408b15251f2312ae719e4c1ae041f122ebe8accd058b37faa9cdb8d8",
    "apoly/carrier_metric_controls_review.py":
        "a51abe86eca4c7e5c93d011f872dbcb3ad75088e906a7ad87ca0d5872d9e3e36",
    "env-lean/EnvLean/CarrierMetricControls.lean":
        "6a1e131ad3eead35daff5da6ca807eb1bbc5a5a6ab12aca0b7fd9c636ce24e61",
}


PASS = 0
FAIL = 0
ATTACK_PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}")


def check(label: str, condition: object, detail: object = "") -> None:
    global PASS, FAIL
    if condition is True:
        PASS += 1
        print(f"  [PASS] {label}")
    else:
        FAIL += 1
        print(f"  [FAIL] {label}: {detail}")


def attack(label: str, condition: object, detail: object = "") -> None:
    global ATTACK_PASS
    check(label, condition, detail)
    if condition is True:
        ATTACK_PASS += 1


def file_sha(relative: str) -> str:
    return hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()


section("A. Frozen Work-142 cut")

for relative, expected in EXPECTED_HASHES.items():
    check(f"A hash {relative}", file_sha(relative) == expected,
          file_sha(relative))

report = work.self_check(replay_sources=True)
check("A production validates on the frozen changed cone",
      work.verify_work142_carrier_metric_controls_report(
          report, replay_sources=True,
      ))
check("A production digest is frozen",
      report.digest == work.EXPECTED_REPORT_DIGEST,
      report.digest)
check("A no canonical metric is claimed",
      not report.canonical_metric_claimed)
check("A no CAT(0) or global completeness theorem is claimed",
      not report.cat0_claimed and not report.general_completeness_claimed)


section("B. Work-55 primal and deficit layers")

p55 = report.work55.primal
angles55 = report.work55.angle_deficits
realized55 = next(row for row in angles55 if row.turn_certificates)
regular55 = next(row for row in angles55 if row.incidence_profile_census)
check("B exact rational polygon measures",
      p55.polygon_area == (9, 1)
      and p55.polygon_doubled_area == 18
      and p55.perimeter_radical_terms == ((4, 1), (2, 2), (2, 5)))
check("B boundary and diagonal squared lengths are exact",
      tuple(value for _edge, value in p55.edge_squared_lengths)
          == ((4, 1), (2, 1), (5, 1), (4, 1), (5, 1), (2, 1))
      and dict(p55.diagonal_squared_lengths) == {
          "02": (10, 1), "03": (13, 1), "04": (9, 1),
          "13": (9, 1), "14": (13, 1), "15": (10, 1),
          "24": (13, 1), "25": (16, 1), "35": (13, 1),
      })
area_census = Counter(row.doubled_area_multiset
                      for row in p55.triangulation_profiles)
check("B all fourteen area profiles are retained", area_census == Counter({
    (2, 4, 4, 8): 4,
    (2, 3, 4, 9): 2,
    (2, 4, 5, 7): 2,
    (2, 3, 6, 7): 2,
    (3, 4, 5, 6): 2,
    (3, 3, 6, 6): 2,
}))
check("B realized turns sum to two pi",
      tuple(row.exact_turn for row in realized55.turn_certificates) == (
          "pi/4", "pi/4", "atan2(3,1)", "atan2(2,1)",
          "atan2(2,1)", "atan2(3,1)",
      ) and realized55.total_deficit_pi_coefficient == (2, 1))
check("B equilateral convention remains a separate incidence metric",
      regular55.incidence_profile_census == (
          ((1, 1, 1, 3, 3, 3), 2),
          ((1, 1, 2, 2, 2, 4), 6),
          ((1, 1, 2, 2, 3, 3), 6),
      ) and regular55.distribution_changes_every_operation
      and regular55.total_deficit_conserved)


section("C. Work-55 dual, flip, and presentation metrics")

d55 = report.work55.dual
o55 = report.work55.operation_comparison
check("C dual-tree types are exact",
      d55.tree_kind_census == (("K1,3", 2), ("P4", 12)))
check("C barycentric dual lengths are not unit graph lengths",
      d55.edge_squared_length_census == (
          ((1, 1), 10), ((10, 9), 10), ((13, 9), 18), ((16, 9), 4),
      ) and d55.length_distortion_interval == ((1, 1), (4, 3))
      and d55.distance_layers_distinct)
check("C fingerprint hierarchy separates 2, 6, 7, and 14 classes",
      tuple(row.class_count for row in d55.fingerprint_hierarchy)
          == (2, 6, 7, 14))
check("C flip metric is exact",
      o55.operation_graph_metric is not None
      and o55.operation_graph_metric.distance_census
          == ((1, 21), (2, 36), (3, 30), (4, 4))
      and o55.operation_type_census
          == (("path<->path", 15), ("path<->star", 6)))
check("C GKZ chords are typed presentation data",
      o55.ambient_edge_squared_length_census == (
          (40, 2), (86, 4), (98, 4), (144, 1), (146, 2),
          (154, 2), (160, 2), (170, 2), (182, 2),
      ) and o55.ambient_metric_scale_dependent
      and o55.ambient_metric_presentation_dependent)
check("C common-region isometry is not marked cellularity",
      o55.all_common_region_identity_isometries
      and not o55.identity_map_cellular)
check("C signature and weighted-dual collisions cross",
      o55.signature_preserving_flip_edges == ((7, 12), (8, 13))
      and o55.weighted_dual_isometric_flip_edges == ((10, 12),)
      and o55.signature_preserving_flips_change_weighted_dual_type
      and o55.weighted_dual_isometric_flips_change_signature)
check("C equal signatures do not determine flip or GKZ distance",
      tuple((row.left, row.right, row.flip_graph_distance,
             row.gkz_chord_squared) for row in o55.equal_signature_pairs) == (
          (0, 9, 3, 568), (2, 10, 2, 364), (5, 11, 2, 442),
          (7, 12, 1, 86), (8, 13, 1, 86),
      ) and o55.zero_defect_component_count == 12)
check("C a realized symmetry can fail decorated symmetry",
      o55.symmetry_exchanged_adjacent_pair == (10, 12)
      and not o55.generic_decoration_preserves_symmetry)


section("D. Work-134 unchanged carrier and changed presentation")

fixture = report.work134.fixture
p134 = report.work134.primal
d134 = report.work134.dual
a134 = report.work134.angle_deficits[0]
o134 = report.work134.operation_comparison
check("D fixed independent fixture is exact",
      fixture is not None
      and fixture.promoted_variant == "A/link-000"
      and fixture.center == 9
      and fixture.incident_faces == (0, 14, 18)
      and fixture.link_cycle == (0, 2, 3)
      and fixture.collar_edges == ((0, 2), (2, 3), (3, 0)))
check("D sphere and canonical-cone strata are exact",
      p134.strata_f_vectors == (
          ("semantic sphere", (8, 18, 12)),
          ("canonical cone full", (21, 74, 90, 36)),
          ("canonical cone boundary", (20, 54, 36)),
      ))
check("D boundary face-dual metric is exact",
      d134.graph_metric is not None
      and (d134.graph_metric.vertex_count, d134.graph_metric.edge_count)
          == (12, 18)
      and d134.graph_metric.distance_census
          == ((1, 18), (2, 27), (3, 19), (4, 2))
      and d134.aggregate_graph_distance_census
          == ((0, 3), (1, 3), (2, 4), (3, 2)))
check("D unit-triangle Gauss-Bonnet census is exact",
      a134.vertex_incidence_census == ((3, 1), (4, 3), (5, 3), (6, 1))
      and a134.total_deficit_pi_coefficient == (4, 1))
check("D regular-cone hinge incidences remain conventional",
      a134.boundary_hinge_count == 54
      and a134.boundary_hinge_deficit == "pi - 2*acos(1/3)"
      and a134.interior_hinge_incidence_census
          == ((3, 12), (6, 1), (8, 3), (10, 3), (12, 1)))
check("D carrier distance zero does not erase operation distance one",
      o134.carrier_geometry_preserved and o134.decoration_changed
      and o134.carrier_distance == (0, 1)
      and o134.operation_distance == 1
      and not o134.inverse_metric_section_exists)
check("D fresh unit subdivision is not inherited geometry",
      Counter(dict(a134.fresh_subdivision_deficit_pi_coefficient_census))
          == Counter({(1, 1): 12, (-2, 1): 1, (-4, 3): 3,
                      (-2, 3): 3, (0, 1): 1})
      and not a134.subdivision_isometry
      and not o134.fresh_unit_subdivision_isometry)


section("E. Coordinate-free regular tetrahedron")

p0 = report.regular_tetrahedron.primal
d0 = report.regular_tetrahedron.dual
a0 = report.regular_tetrahedron.angle_deficits[0]
check("E centered Gram kernel is exact",
      p0.coordinate_free
      and p0.centered_gram_matrix == tuple(
          tuple((3, 8) if row == column else (-1, 8)
                for column in range(4)) for row in range(4)
      ))
check("E unit edges, face area, and volume are exact",
      all(value == (1, 1) for _edge, value in p0.edge_squared_lengths)
      and p0.face_area_squared == (3, 16)
      and p0.volume_squared == (1, 72))
check("E three dual distance layers stay distinct",
      d0.graph_dual_edge_squared == (1, 1)
      and d0.intrinsic_barycentric_path_squared == (1, 3)
      and d0.ambient_centroid_chord_squared == (1, 9)
      and d0.distance_layers_distinct)
check("E surface and boundary-hinge deficits are not conflated",
      a0.vertex_deficit_pi_coefficient_census == (((1, 1), 4),)
      and a0.boundary_hinge_count == 6
      and a0.boundary_hinge_deficit == "pi - acos(1/3)")


section("F. Independent reconstruction and attacks")

clean = review.build_clean_room_review()
public_review = review.review_public_artifacts()
check("F clean phase verifies independently",
      review.verify_clean_room_review(clean))
check("F clean digest is frozen",
      clean.digest == review.EXPECTED_CLEAN_DIGEST, clean.digest)
check("F public production comparison is exact",
      review.verify_carrier_metric_controls_review(public_review))
check("F full independent self-check succeeds", review.self_check())
production_attacks = work.focused_attacks(report)
for index, result in enumerate(production_attacks, start=1):
    attack(f"F production mutation {index:02d} rejects", result)
review_attacks = review.focused_attack_check()
for label, result in review_attacks:
    attack(f"F reviewer rejects: {label}", result)

bad_operation = core._seal(replace(
    o134, carrier_distance=(1, 1), digest="",
))
bad_panel = core._seal(replace(
    report.work134, operation_comparison=bad_operation, digest="",
))
bad_report = core._seal(replace(
    report, work134=bad_panel, digest="",
))
attack("F carrier and operation distance cannot be identified",
       not work.verify_work142_carrier_metric_controls_report(
           bad_report, replay_sources=False,
       ))


section("G. Focused formal compilation")

lean_path = ROOT / "env-lean/EnvLean/CarrierMetricControls.lean"
lean_source = lean_path.read_text()
escape = re.compile(
    r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
    re.MULTILINE,
)
check("G Lean source contains no proof escape", not escape.search(lean_source))
check("G generic separation and exact metric surfaces are present",
      all(name in lean_source for name in (
          "carrierIdentityIsometry",
          "no_twoSidedInverse_of_projection_identifies",
          "commonRegionPullbackIsometry",
          "diagonalExchange_not_markedCellular",
          "triangleBarycenter_sub_dotProduct",
          "regularTetrahedron_volumeSq",
          "incidenceDeficit_succ",
          "regularTetrahedron_dualPath_ne_ambientChord",
      )))
axiom_targets = re.findall(
    r"^#print axioms\s+([A-Za-z0-9_.]+)", lean_source, re.MULTILINE,
)
check("G eleven axiom queries are retained", len(axiom_targets) == 11,
      axiom_targets)

lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob(
    "*/.lake/build/lib/lean"
))
with tempfile.TemporaryDirectory(prefix="work142-lean-") as temporary:
    output = Path(temporary) / "CarrierMetricControls.olean"
    environment = {
        **os.environ,
        "PYTHONDONTWRITEBYTECODE": "1",
        "LEAN_PATH": ":".join(str(item) for item in (
            ROOT / "env-lean/.lake/build/lib/lean",
            lean_root / "lib/lean", *package_paths,
        )),
    }
    command = [
        str(loader), "--library-path",
        ":".join((
            str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
            str(lean_root / "lib/lean"),
        )),
        str(lean_bin / "lean"), "-DwarningAsError=true",
        "-o", str(output), str(lean_path),
    ]
    compiled = subprocess.run(
        command, cwd=ROOT, env=environment, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
    )
    compile_succeeded = compiled.returncode == 0 and output.is_file()
check("G focused Lean compilation succeeds",
      compile_succeeded, compiled.stdout[-2500:])
check("G formal footprint has no custom proof axiom",
      "sorryAx" not in compiled.stdout
      and "declaration uses 'sorry'" not in compiled.stdout,
      compiled.stdout[-1500:])


section("H. Gate")

check("H metric layers remain explicitly distinct",
      d55.distance_layers_distinct and d0.distance_layers_distinct
      and not o55.identity_map_cellular
      and o134.carrier_distance != (o134.operation_distance, 1))
check("H negative outcomes remain discoveries",
      not o134.inverse_metric_section_exists
      and not a134.subdivision_isometry
      and o55.zero_defect_component_count == 12)
check("H all named attacks reject",
      ATTACK_PASS == len(production_attacks) + len(review_attacks) + 1,
      ATTACK_PASS)

print(f"\nSummary: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
