#!/usr/bin/env python3
"""Experiment 168: Work-153 branching-reconstruction release gate."""

from __future__ import annotations

from dataclasses import replace
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile


if len(sys.argv) != 1:
    raise SystemExit("exp168 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]

try:
    import sage.all  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP168_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP168_REEXEC"] = "1"
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    os.execve(
        loader,
        (str(loader), "--library-path", ":".join((
            str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
            str(scientific_root / "lib"),
        )), str(python), str(Path(__file__).resolve())),
        environment,
    )

sys.path.insert(0, str(ROOT))

from apoly import branching_reconstruction as work  # noqa: E402
from apoly import branching_reconstruction_review as review  # noqa: E402


EXPECTED_HASHES = {
    "apoly/branching_reconstruction.py":
        "933df200a2aeb60dcb1135d8d45de86165522af8bec659e1fa6bb0c040b0d21e",
    "apoly/branching_reconstruction_review.py":
        "9f75369c75e3d892e1543ddfabc6892df0fb46872f9d4398ba8f70beb125df6a",
    "env-lean/EnvLean/BranchingReconstruction.lean":
        "c25bb854db0706ccc44c782690a678672a057f1e94a2351e36029c1d4e92b82d",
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


section("A. Frozen Work-153 cut")

for relative, expected in EXPECTED_HASHES.items():
    actual = file_sha(relative)
    check(f"A hash {relative}", actual == expected, actual)
report = work.self_check(replay_sources=True)
check("A production report verifies",
      work.verify_work153_branching_reconstruction_report(report, replay_sources=True))
check("A identifier is exact", report.identifier
      == "Coh_poly/work153-branching-reconstruction/v1")
check("A report digest is frozen", report.digest
      == work.EXPECTED_REPORT_DIGEST
      == "74379d159f8db25fd07fcbbfed6ae153a19e07fb4b8882fb9f297eeb14cbe0fd")
check("A source pins replay", all(file_sha(row.path) == row.sha256
                                  for row in report.source_pins))
check("A theorem is conditionally promoted",
      report.restricted_reconstruction_theorem_promoted)
check("A no global branching converse is claimed",
      not report.global_branching_converse_claimed)


section("B. Exhaustive finite-tree screen")

screen = report.finite_screen
check("B maximum order is six", screen.maximum_order == 6)
check("B labelled tree counts are Cayley counts",
      screen.labelled_tree_count_by_order
      == ((1, 1), (2, 1), (3, 3), (4, 16), (5, 125), (6, 1296)))
check("B 1,442 trees are screened", screen.labelled_tree_count == 1442)
check("B 20,796 path pairs are checked", screen.unique_path_pair_checks == 20796)
check("B every checked pair has a unique reconstructed path",
      screen.unique_path_pair_failures == 0)
check("B 33,748 connected patches are checked",
      screen.connected_patch_checks == 33748)
check("B every patch equals its terminal hull",
      screen.terminal_hull_failures == 0)
check("B 389,394 signature pairs are checked",
      screen.signature_pair_checks == 389394)
check("B terminal signatures are injective",
      screen.signature_collision_failures == 0)
check("B Helly screen reaches order five", screen.helly_maximum_order == 5)
check("B 75,961 patch triples are checked", screen.helly_triple_checks == 75961)
check("B 33,698 triples meet the pairwise antecedent",
      screen.pairwise_intersecting_triples == 33698)
check("B every pairwise-intersecting triple has total intersection",
      screen.helly_triple_failures == 0)
check("B singleton convention is explicit", "singleton" in screen.singleton_terminal_convention)
check("B intrinsic leaves are explicit", "intrinsic leaves" in screen.intrinsic_terminal_definition)
check("B hull uses unique ambient paths", "unique ambient tree paths" in screen.hull_definition)
check("B four hypotheses are retained", len(screen.theorem_hypotheses) == 4)
check("B three conclusions are retained", len(screen.theorem_conclusions) == 3)
check("B four proof steps are retained", len(screen.proof_steps) == 4)
check("B two formal theorem anchors are retained", len(screen.formal_core_theorems) == 2)
check("B finite screen itself claims no DAG theorem", not screen.global_dag_theorem_claimed)


section("C. Work-137 endpoint adapter")

adapter = report.work137_adapter
check("C frozen Work137 digest is exact", adapter.work137_report_digest
      == "6711798b2392c88c0737c6264aee3204a7f726cf5f99c0cb8b7d613e471b7e7e")
check("C underlying carrier has four vertices", len(adapter.vertices) == 4)
check("C underlying graph has three edges", len(adapter.underlying_edges) == 3)
check("C underlying graph is connected", adapter.underlying_connected)
check("C underlying graph is acyclic", adapter.underlying_acyclic)
check("C underlying graph is a tree", adapter.underlying_tree)
check("C all eight terminal paths are retained", adapter.terminal_path_count == 8)
check("C all eight endpoint signatures are distinct",
      adapter.endpoint_signature_count == 8 and adapter.endpoint_signatures_unique)
check("C every path is reconstructed", adapter.every_path_reconstructed)
check("C every full word is reconstructed",
      adapter.full_path_words_reconstructed_from_endpoints)
check("C every row is exact", all(row.exact for row in adapter.endpoint_records))
check("C singleton rows use one terminal", all(
      len(row.terminal_signature) == 1 for row in adapter.endpoint_records if row.singleton))
check("C nonsingleton rows use endpoints", all(
      row.terminal_signature == (row.source_path[0], row.source_path[-1])
      for row in adapter.endpoint_records if not row.singleton))
check("C multiplicity is not reconstructed", not adapter.witness_multiplicity_reconstructed)
check("C source history identity is not reconstructed",
      not adapter.source_history_identity_reconstructed)


section("D. Sharp hypothesis controls")

controls = report.counterexamples
check("D four controls are frozen", len(controls) == 4)
check("D every control has distinct patches", all(row.patches_distinct for row in controls))
check("D every control has equal signatures", all(row.signatures_equal for row in controls))
check("D every minimum is exhaustively checked",
      all(row.minimality_exhaustively_checked for row in controls))
check("D diamond fails unique paths", controls[0].failed_hypothesis == "ambient unique paths"
      and controls[0].minimal_vertex_count == 4
      and not controls[0].ambient_unique_paths)
check("D path control fails connectedness",
      controls[1].failed_hypothesis == "patch connectedness/convexity"
      and controls[1].minimal_vertex_count == 3
      and not controls[1].both_patches_connected)
check("D sink control fails intrinsic terminals",
      controls[2].failed_hypothesis == "intrinsic two-sided terminal signature"
      and controls[2].minimal_vertex_count == 2
      and not controls[2].intrinsic_leaf_signature_used)
check("D incomplete control fails completeness",
      controls[3].failed_hypothesis == "terminal completeness"
      and controls[3].minimal_vertex_count == 2
      and not controls[3].terminal_signature_complete)
check("D controls retain explanations", all(row.disposition for row in controls))


section("E. Minimality enumeration")

minimum = report.minimality
check("E graph collision counts are exact",
      minimum.connected_graph_terminal_collisions_by_order
      == ((1, 0), (2, 0), (3, 0), (4, 24)))
check("E arbitrary-patch tree collision counts are exact",
      minimum.arbitrary_patch_tree_collisions_by_order
      == ((1, 0), (2, 0), (3, 3)))
check("E clique failure counts are exact",
      minimum.tree_leaf_clique_without_joint_by_order
      == ((1, 0), (2, 0), (3, 0), (4, 4)))
check("E nonunique-path minimum is four", minimum.nonunique_path_minimum == 4)
check("E disconnected-patch minimum is three", minimum.disconnected_patch_minimum == 3)
check("E sink-only minimum is two", minimum.sink_only_minimum == 2)
check("E incomplete-terminal minimum is two", minimum.incomplete_terminal_minimum == 2)
check("E clique-without-joint minimum is four", minimum.clique_without_joint_minimum == 4)
check("E all minima were found", minimum.all_claimed_minima_found)


section("F. Clique, Helly, sink, and horn separation")

star = report.clique_horn_control
check("F star has one center and three leaves", star.center == 0 and star.leaves == (1, 2, 3))
check("F star has three pair patches", len(star.convex_patches) == 3)
check("F each pair patch reconstructs", star.all_patches_reconstructed)
check("F all three leaf pairs are co-displayed",
      star.leaf_codisplay_pairs == ((1, 2), (1, 3), (2, 3)))
check("F co-display graph is a clique", star.leaf_pair_graph_is_clique)
check("F no declared patch jointly contains the leaves", star.joint_leaf_patch_count == 0)
check("F patches pairwise intersect", star.pairwise_patch_intersections_nonempty)
check("F total intersection is the center", star.total_patch_intersection == (0,))
check("F Helly intersection is present", star.helly_intersection_present)
check("F center is the directed common sink", star.directed_common_sink == 0)
check("F all leaves reach the sink", star.all_leaves_reach_common_sink)
check("F one boundary is declared", star.declared_horn_boundary_count == 1)
check("F no filler is supplied", star.supplied_filler_count == 0)
check("F clique does not imply joint patch", not star.clique_implies_joint_patch)
check("F common sink does not imply filler", not star.common_sink_implies_filler)
check("F Helly point does not imply joint patch", not star.helly_intersection_implies_joint_patch)


section("G. Independent review")

clean = review.build_clean_room_review()
check("G clean review verifies", review.verify_clean_room_review(clean))
check("G clean phase did not import production", not clean.production_imported)
check("G clean digest is frozen", clean.digest
      == review.EXPECTED_CLEAN_DIGEST
      == "63d2291d02fbc564c16ba3c1c0e22a25ed34a49d8a30cb716bda71b500723b40")
check("G clean review checks 146 trees", clean.labelled_tree_count == 146)
check("G clean review checks 2,206 patches", clean.connected_patch_checks == 2206)
check("G clean review checks 16,218 signature pairs", clean.signature_pair_checks == 16218)
check("G clean review independently has zero hull failures", clean.terminal_hull_failures == 0)
check("G clean review independently has zero signature failures",
      clean.signature_collision_failures == 0)
check("G clean review independently has zero Helly failures", clean.helly_failures == 0)
check("G clean review rebuilds every Work137 word", clean.work137_every_word_exact)
check("G clean minima agree", (
      clean.first_nonunique_path_collision_order,
      clean.first_disconnected_patch_collision_order,
      clean.first_tree_clique_without_joint_order) == (4, 3, 4))
combined = review.review_public_artifacts()
check("G combined review verifies",
      review.verify_branching_reconstruction_review(combined))
check("G twelve public comparisons pass",
      len(combined.public.comparison_rows) == 12
      and all(value for _name, value in combined.public.comparison_rows))
check("G ten production attacks are independently observed",
      len(combined.public.production_attack_rows) == 10
      and all(value for _name, value in combined.public.production_attack_rows))
check("G public digest is frozen", combined.public.digest
      == review.EXPECTED_PUBLIC_COMPARISON_DIGEST
      == "47a0674936febf22717bd8f3912fa1c85e7284de3693990a49f7d8576e6638b7")
check("G combined digest is frozen", combined.digest
      == review.EXPECTED_COMBINED_DIGEST
      == "1bf63281daf47772ad47cc8a7c63cee24c6439873d24ceb3358f343db018a977")
check("G independent full self-check succeeds", bool(review.self_check()))


section("H. Focused attacks")

for label, result in work.focused_attacks(report):
    attack(f"H production rejects: {label}", result)
for label, result in review.focused_attacks(combined):
    attack(f"H reviewer rejects: {label}", result)

bad_screen = work._seal(replace(
    screen, terminal_hull_failures=1, signature_collision_failures=1, digest="",
))
bad_report = work._seal(replace(
    report, finite_screen=bad_screen,
    restricted_reconstruction_theorem_promoted=True, digest="",
))
attack("H gate rejects promotion over failed reconstruction",
       not work.verify_work153_branching_reconstruction_report(
           bad_report, replay_sources=False, require_frozen_digest=False))


section("I. Focused formal compilation")

lean_path = ROOT / "env-lean/EnvLean/BranchingReconstruction.lean"
lean_source = lean_path.read_text()
escape = re.compile(
    r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
    re.MULTILINE,
)
check("I Lean source contains no proof escape", not escape.search(lean_source))
check("I reconstruction and controls are present", all(name in lean_source for name in (
    "terminalHull_eq_patch", "same_terminal_signature_reconstructs_patch",
    "star_leaf_pairs_codisplayed", "star_leaf_triple_not_jointly_displayed",
    "star_center_in_every_patch", "star_clique_does_not_supply_filler",
    "diamond_terminal_collision", "disconnected_terminal_collision",
    "sink_only_terminal_collision",
)))

lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob(
    "*/.lake/build/lib/lean"
))
with tempfile.TemporaryDirectory(prefix="work153-lean-") as temporary:
    temporary_path = Path(temporary)
    output = temporary_path / "EnvLean/BranchingReconstruction.olean"
    output.parent.mkdir(parents=True, exist_ok=True)
    environment = {
        **os.environ,
        "PYTHONDONTWRITEBYTECODE": "1",
        "LEAN_PATH": ":".join(str(item) for item in (
            temporary_path, ROOT / "env-lean/.lake/build/lib/lean",
            lean_root / "lib/lean", *package_paths,
        )),
    }
    command = [
        str(loader), "--library-path", ":".join((
            str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
            str(lean_root / "lib/lean"),
        )), str(lean_bin / "lean"), "-DwarningAsError=true",
        "-o", str(output), str(lean_path),
    ]
    compiled = subprocess.run(
        command, cwd=ROOT, env=environment, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
    )
    check("I Lean module compiles", compiled.returncode == 0 and output.is_file(),
          compiled.stdout)


section("J. Scope discipline")

check("J full arrangement is reconstructed only under hypotheses",
      report.full_witnessed_arrangement_reconstructed)
check("J joint display is reconstructed only under hypotheses",
      report.joint_display_reconstructed_under_hypotheses)
check("J sinks, cliques, and horns do not supply fillers",
      not report.sinks_cliques_horns_supply_fillers)
check("J four claims are promoted", len(report.promoted_claims) == 4)
check("J six nonclaims are retained", len(report.retained_nonclaims) == 6)
check("J no global DAG theorem is hidden in the promoted claims",
      all("arbitrary DAG" not in claim for claim in report.promoted_claims))
check("J missing multiplicity remains explicit",
      any("multiplicity" in claim for claim in report.retained_nonclaims))
check("J every focused attack was rejected", ATTACK_PASS == 19, ATTACK_PASS)

print(f"\nSummary: {PASS} passed, {FAIL} failed; "
      f"{ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
