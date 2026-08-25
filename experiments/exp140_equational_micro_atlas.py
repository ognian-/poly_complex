#!/usr/bin/env python3
"""Work-125 release gate for the scoped equational micro-atlas."""

from __future__ import annotations

import ast
from dataclasses import replace
from enum import Enum
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
if len(sys.argv) != 1:
    raise SystemExit("exp140 accepts no arguments")

try:
    import sympy as sp  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP140_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP140_REEXEC"] = "1"
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    os.execve(
        loader,
        (
            str(loader),
            "--library-path",
            ":".join((
                str(glibc_root / "lib64"),
                str(glibc_root / "usr/lib64"),
                str(scientific_root / "lib"),
            )),
            str(python),
            str(Path(__file__).resolve()),
        ),
        environment,
    )

sys.path.insert(0, str(ROOT))

from apoly import equational_micro_atlas as ea  # noqa: E402


WORK125_SOURCE_SHA256 = (
    "08f5801eb7cbcfef8b5a19da9714e01950020d3bea1d3c94f720df53e5d7a046"
)
WORK125_LEAN_SHA256 = (
    "b5ddbbff799f8fe4dbf879de3287ecffb50d4afc602910323b05cc9cf6192a0e"
)
WORK125_REPORT_SHA256 = (
    "cb98af8061cd366d7036e75bb923341b3013f8e21dc0ea1c13dd6ad0048f56f3"
)
EXPECTED_CHILD_DIGESTS = ea.EXPECTED_SELECTED_CHILD_DIGESTS

HISTORICAL_STATUS_PINS = (
    ("audit-4.md", "b851826b80380658d2fbffed14778ffc40223e4a802b5d644791c8a4bed5fbae"),
    ("work-85.md", "ce6f1bead733da35b82b9dae1cb1fd3f9eda5b9c7df04b3a002c58a8fb7c747d"),
    ("work-97.md", "e7d8898210bc428bd68bb3ba734f73137e62d4865bc27eb6ee44f92339dedfd8"),
    ("audit-8.md", "99b0a66db70d7eb6fa225ff2c960204bdd3bccc3f56d35afc1cee0148441741f"),
)

PASS = 0
ATTACK_PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}", flush=True)


def check(label: str, condition: bool, detail: object = "") -> None:
    global PASS
    if type(condition) is not bool or not condition:
        raise AssertionError(f"FAIL: {label}: {detail!r}")
    PASS += 1
    suffix = "" if detail == "" else f" -- {detail}"
    print(f"  [PASS] {label}{suffix}", flush=True)


def attack(label: str, condition: bool) -> None:
    global ATTACK_PASS
    ATTACK_PASS += 1
    check(f"F{ATTACK_PASS} {label}", condition)


def reseal(value):
    return replace(value, digest=ea._sha256(replace(value, digest="")))


def rejects(callable_, exceptions=(TypeError, ValueError, AssertionError)):
    try:
        callable_()
    except exceptions:
        return True
    return False


def replace_matrix_cell(matrix, row: int, column: int, value):
    rows = [list(items) for items in matrix]
    rows[row][column] = value
    return tuple(tuple(items) for items in rows)


def string_alias(value: str) -> str:
    if type(value) is not str:
        raise TypeError("string_alias needs one exact string")
    return Enum("Work125StringAlias", {"VALUE": value}, type=str).VALUE


print("Experiment 140 -- Work-125 equational micro-atlas", flush=True)

python_source = ROOT / "apoly/equational_micro_atlas.py"
lean_source = ROOT / "env-lean/EnvLean/EquationalMicroAtlas.lean"
campaign_source = ROOT / "dimension-indexed-equational-campaign.md"
incubator_source = ROOT / "dimension-indexed-equational-incubator.json"

if hashlib.sha256(python_source.read_bytes()).hexdigest() != WORK125_SOURCE_SHA256:
    raise AssertionError("the Work125 production source changed before replay")
if hashlib.sha256(lean_source.read_bytes()).hexdigest() != WORK125_LEAN_SHA256:
    raise AssertionError("the Work125 Lean source changed before replay")

report = ea.build_equational_micro_atlas_report()
laws = report.laws
local = report.local
towers = report.nondegenerate_towers

section("A. Release identity, lineage, pins, and scope")

check("A1 aggregate report replays", report.verifies())
check("A2 exact release identifier", report.identifier == ea.WORK125_IDENTIFIER)
check("A3 immutable Work123 root retained",
      report.immutable_campaign_root == ea.IMMUTABLE_CAMPAIGN_ROOT
      == "94f3f619047176746d0155f31ec6dce429e13dbd")
check("A4 exact Work124 predecessor retained",
      report.work124_commit == ea.WORK124_COMMIT
      == "1d4eca08281b330a146ad95cfb87a5836c946d5a")
check("A5 all four live source pins replay", len(ea.FROZEN_SOURCE_PINS) == 4
      and ea._pins_verify())
check("A6 Phase 2 binds the exact Lean source",
      ea.WORK125_PHASE2_ENABLED is True
      and ea.FROZEN_SOURCE_PINS[-1]
      == (ea.WORK125_LEAN_SOURCE_PATH, WORK125_LEAN_SHA256))
check("A7 selected child digests are exact",
      report.selected_child_digests == EXPECTED_CHILD_DIGESTS)
check("A8 aggregate digest is exact",
      report.digest == ea.EXPECTED_REPORT_DIGEST == WORK125_REPORT_SHA256)
check("A9 retained nonclaims are materialized",
      len(report.retained_nonclaims) == 6
      and all(type(row) is str and row for row in report.retained_nonclaims))
check("A10 historical audit bytes remain unchanged", all(
    hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == digest
    for path, digest in HISTORICAL_STATUS_PINS
))

section("B. Exact laws and Work124 typed adapter")

check("B1 exact eight-law order", ea.ETP_LAW_ORDER
      == ("E3", "E4", "E5", "E40", "E43", "E46", "E3722", "E4512"))
check("B2 every curated schema verifies", all(law.verifies() for law in laws))
check("B3 exact variable arities", tuple(len(law.variables) for law in laws)
      == (1, 2, 2, 2, 2, 4, 2, 3))
check("B4 exact operation-node profiles",
      tuple((law.left.operation_nodes(), law.right.operation_nodes())
            for law in laws)
      == ((0, 1), (0, 1), (0, 1), (1, 1),
          (1, 1), (1, 1), (1, 3), (2, 2)))
check("B5 Work124 adapter replays", report.adapter.verifies())
check("B6 all eight adapter syntactic keys are distinct",
      len({row.syntactic_key_digest for row in report.adapter.rows}) == 8)
check("B7 adapter preserves every operation-node count", all(
    row.translated_law.left.operation_node_count() == law.left.operation_nodes()
    and row.translated_law.right.operation_node_count() == law.right.operation_nodes()
    for row, law in zip(report.adapter.rows, laws)
))

section("C. Exhaustive local census and classification")

check("C1 labeled census is 1,16,19683",
      report.census.labeled_counts == ((1, 1), (2, 16), (3, 19683)))
check("C2 isomorphism-orbit census is 1,10,3330",
      report.census.canonical_counts == ((1, 1), (2, 10), (3, 3330)))
check("C3 exact orbit-size histograms", report.census.orbit_histograms == (
    (1, ((1, 1),)),
    (2, ((1, 4), (2, 6))),
    (3, ((1, 3), (2, 12), (3, 78), (6, 3237))),
))
check("C4 all 19700 labeled tables are represented",
      report.census.labeled_total == 19700)
check("C5 all 3341 canonical tables are represented",
      report.census.canonical_total == 3341)
check("C6 exact labeled premise supports",
      local.premise_support_labeled
      == (734, 3, 3, 2196, 738, 6, 1123, 122))
check("C7 exact canonical premise supports",
      local.premise_support_canonical
      == (142, 3, 3, 383, 134, 3, 208, 30))
check("C8 selected <=3 matrix has 19 true entries",
      sum(value for row in local.bounded_matrix for value in row) == 19)
check("C9 exactly eleven nonreflexive general edges",
      sum(local.bounded_matrix[i][j] for i in range(8) for j in range(8)
          if i != j) == 11)
check("C10 every one of 45 negative pairs has a retained countermodel", all(
    evidence.countermodel is not None and evidence.countermodel.verifies(
        laws[index // 8], laws[index % 8]
    )
    for index, evidence in enumerate(local.evidence)
    if not evidence.bounded_local_holds
))
check("C11 <=2 cut has exactly two additional edges",
      local.bounded_only_edges
      == (("E3", "E4512"), ("E3722", "E4512")))
check("C12 both accidental <=2 edges have size-three repairs",
      len(local.size_three_repairs) == 2
      and all(row.magma.order == 3 for row in local.size_three_repairs))
check("C13 general reduction has nine covers",
      len(local.general_reduction.cover_edges) == 9)
check("C14 <=2 reduction has seven covers",
      len(local.cardinality_two_reduction.cover_edges) == 7)

section("D. Official induced-panel alignment")

official = report.official
check("D1 static official commitment replays", official.verifies())
check("D2 runtime used no network", official.runtime_network_used is False)
check("D3 pinned release and deployed commits are full",
      len(official.commit) == len(official.deployed_explorer_commit) == 40)
check("D4 exact Basic source path is not the historical 404",
      "/Equations/Basic.lean" in official.basic_lean_url)
check("D5 deployed graph paths retain implications namespace",
      "/implications/graph.json" in official.deployed_general_url
      and "/implications/finite_graph.json" in official.deployed_finite_url)
check("D6 general matrix agrees on all 64 cells",
      local.bounded_matrix == official.general_matrix)
check("D7 finite matrix agrees on all 64 cells",
      local.bounded_matrix == official.finite_matrix)
check("D8 source and target orientation is stronger-to-weaker",
      official.general_matrix[1][0] is True
      and official.general_matrix[0][1] is False)

section("E. Tower equality controls and bounded discovery panel")

check("E1 unrestricted diagonal control replays",
      report.unrestricted_control.verifies())
check("E2 all 19700 local models have identity-tower witnesses",
      report.unrestricted_control.diagonal_witnesses_labeled == 19700)
check("E3 unrestricted tower matrix equals local matrix",
      report.unrestricted_control.lower_tower_matrix == local.bounded_matrix
      == report.unrestricted_control.upper_tower_matrix)
check("E4 coordinate-power equality control replays",
      report.coordinate_control.verifies())
check("E5 Work124 XOR theory is equal at all three ranks",
      report.coordinate_control.work124_rank_vectors_equal is True
      and len(set(report.coordinate_control.work124_rank_theory_vectors)) == 1)
check("E6 exact nondegenerate panel has 1008 labeled towers",
      towers.labeled_count == 1008)
check("E7 source/target-preserving quotient has 92 orbits",
      towers.canonical_count == 92
      and towers.orbit_histogram == ((6, 16), (12, 76)))
panel_rows = tuple(ea.enumerate_nondegenerate_towers_123())
check("E8 admissible lower and upper magma counts are exact",
      len({row.lower for row in panel_rows}) == 12
      and len({row.upper for row in panel_rows}) == 446
      and len({ea.canonical_magma(row.lower) for row in panel_rows}) == 8
      and len({ea.canonical_magma(row.upper) for row in panel_rows}) == 85)
check("E9 every panel law has premise support at both ranks",
      all(value > 0 for value in towers.lower_support_labeled
          + towers.upper_support_labeled))
check("E10 every negative rankwise pair has a complete countertower", all(
    evidence.countertower is not None
    for evidence in towers.implications if not evidence.tower_holds
))
check("E11 global-extra list is five lower plus three upper",
      len(towers.global_extra_edges) == 8
      and sum(row[0] == ea.TowerRank.LOWER.value
              for row in towers.global_extra_edges) == 5)
expected_selection = tuple(
    (rank.value, source, target)
    for rank in (ea.TowerRank.LOWER, ea.TowerRank.UPPER)
    for source, target in (
        ("E43", "E3722"), ("E43", "E4512"), ("E4512", "E3722")
    )
)
check("E12 selection-induced list is the exact three edges at each rank",
      towers.selection_induced_edges == expected_selection)
check("E13 all 16128 source/target law descents were checked",
      towers.vertical_descent_checks == 16128
      and all(row.every_source_boundary_descends
              and row.every_target_boundary_descends
              for row in towers.vertical_descent))
check("E14 lower reduction retains E3722/E4512 SCC",
      ("E3722", "E4512") in towers.lower_reduction.equivalence_classes)
check("E15 upper reduction is acyclic on singleton SCCs",
      all(len(row) == 1 for row in towers.upper_reduction.equivalence_classes))

section("F. Fail-closed mutation and scope attacks")

attack("report identifier mutation rejected",
       not replace(report, identifier="work125/forged").verifies())
attack("report digest mutation rejected",
       not replace(report, digest="0" * 64).verifies())
attack("selected child reordering rejected",
       not reseal(replace(
           report,
           selected_child_digests=tuple(reversed(report.selected_child_digests)),
       )).verifies())
attack("Phase-2 downgrade rejected",
       not reseal(replace(report, lean_phase2_enabled=False)).verifies())
attack("Lean hash substitution rejected",
       not reseal(replace(report, lean_source_sha256="1" * 64)).verifies())
attack("retained-nonclaim deletion rejected",
       not reseal(replace(report, retained_nonclaims=report.retained_nonclaims[:-1])).verifies())
attack("bool cannot impersonate magma order",
       not ea.MagmaTable(True, (0,)).verifies())
attack("bool cannot impersonate table output",
       not ea.MagmaTable(1, (False,)).verifies())
attack("invalid relabeling rejected", rejects(
    lambda: ea.relabel_magma(ea.MagmaTable(2, (0, 0, 1, 1)), (0, 0))
))
attack("network-used source commitment rejected",
       not reseal(replace(official, runtime_network_used=True)).verifies())
attack("404 Basic path mutation rejected",
       not reseal(replace(
           official,
           basic_lean_url=official.basic_lean_url.replace("/Equations", ""),
       )).verifies())
negative = next(row for row in local.evidence if not row.bounded_local_holds)
negative_index = local.evidence.index(negative)
mutated_evidence = list(local.evidence)
mutated_evidence[negative_index] = replace(negative, countermodel=None)
attack("missing local countermodel rejected",
       not reseal(replace(local, evidence=tuple(mutated_evidence))).verifies())
attack("accidental <=2 edge deletion rejected",
       not reseal(replace(local, bounded_only_edges=())).verifies())
attack("general reduction mutation rejected",
       not reseal(replace(
           local,
           general_reduction=reseal(replace(
               local.general_reduction,
               cover_edges=local.general_reduction.cover_edges[:-1],
           )),
       )).verifies())
negative_tower = next(row for row in towers.implications if not row.tower_holds)
tower_index = towers.implications.index(negative_tower)
mutated_tower_rows = list(towers.implications)
mutated_tower_rows[tower_index] = replace(negative_tower, countertower=None)
attack("missing compatible countertower rejected",
       not reseal(replace(towers, implications=tuple(mutated_tower_rows))).verifies())
attack("selection/global scope conflation rejected",
       not reseal(replace(
           towers, selection_induced_edges=towers.global_extra_edges
       )).verifies())
attack("vertical descent count mutation rejected",
       not reseal(replace(towers, vertical_descent_checks=16127)).verifies())
attack("boundary reversal is not silently quotiented",
       towers.canonical_count == 92 and towers.canonical_count != 90)
attack("warm-cache field mutation rejected",
       not replace(towers, labeled_count=1007).verifies())
with patch.object(ea, "FROZEN_SOURCE_PINS", tuple(reversed(ea.FROZEN_SOURCE_PINS))):
    attack("source-pin reordering rejected", not report.verifies())
with patch.object(Path, "read_bytes", side_effect=OSError("pin I/O attack")):
    attack("source-pin I/O failure closes verification", not report.verifies())
poisoned_tower = replace(towers, labeled_count=1007)
with patch.dict(
    ea._TOWER_CERT_VALID_CACHE,
    {poisoned_tower.digest: poisoned_tower},
    clear=True,
):
    attack("tower cache poisoning rejected", not poisoned_tower.verifies())
attack("census bool/int substitution rejected", not reseal(replace(
    report.census, orders=(True, 2, 3)
)).verifies())
attack("official matrix bool/int substitution rejected", not reseal(replace(
    official,
    general_matrix=replace_matrix_cell(official.general_matrix, 0, 0, 1),
)).verifies())
attack("local matrix bool/int substitution rejected", not reseal(replace(
    local,
    exact_size_three_matrix=replace_matrix_cell(
        local.exact_size_three_matrix, 0, 0, 1
    ),
)).verifies())
attack("unrestricted order bool/int substitution rejected", not reseal(replace(
    report.unrestricted_control, model_orders=(True, 2, 3)
)).verifies())
attack("coordinate exponent bool/int substitution rejected", not reseal(replace(
    report.coordinate_control, coordinate_exponents=(True, 3, 4)
)).verifies())
attack("zero-weight local theory row rejected", not reseal(replace(
    local,
    labeled_theory_distribution=(
        *local.labeled_theory_distribution, (3, 999, 0)
    ),
)).verifies())
attack("zero-weight tower orbit row rejected", not reseal(replace(
    towers, orbit_histogram=(*towers.orbit_histogram, (999, 0))
)).verifies())
attack("census string subclass rejected", not reseal(replace(
    report.census, identifier=string_alias(report.census.identifier)
)).verifies())
attack("adapter top-level string subclasses rejected", all(
    not reseal(replace(
        report.adapter, **{name: string_alias(getattr(report.adapter, name))}
    )).verifies()
    for name in ("identifier", "source_module_sha256")
))
official_string_fields = (
    "identifier", "release_tag", "commit", "queried_main_commit",
    "queried_snapshot_label", "equations_url", "equations_sha256",
    "basic_lean_url", "basic_lean_sha256", "general_outcomes_url",
    "general_outcomes_sha256", "finite_outcomes_url",
    "finite_outcomes_sha256", "deployed_explorer_commit",
    "deployed_general_url", "deployed_general_sha256",
    "deployed_finite_url", "deployed_finite_sha256",
)
attack("all official string subclasses rejected", all(
    not reseal(replace(
        official, **{name: string_alias(getattr(official, name))}
    )).verifies()
    for name in official_string_fields
))
attack("local identifier string subclass rejected", not reseal(replace(
    local, identifier=string_alias(local.identifier)
)).verifies())
attack("unrestricted identifier string subclass rejected", not reseal(replace(
    report.unrestricted_control,
    identifier=string_alias(report.unrestricted_control.identifier),
)).verifies())
attack("coordinate string subclasses rejected", all(
    not reseal(replace(
        report.coordinate_control,
        **{name: string_alias(getattr(report.coordinate_control, name))},
    )).verifies()
    for name in ("identifier", "work124_tower_digest")
))
adapter_rows = list(report.adapter.rows)
adapter_rows[0] = replace(
    adapter_rows[0],
    source_identifier=string_alias(adapter_rows[0].source_identifier),
)
attack("nested adapter-row string subclass rejected", not reseal(replace(
    report.adapter, rows=tuple(adapter_rows)
)).verifies())
aliased_evidence = list(local.evidence)
aliased_evidence[0] = replace(
    aliased_evidence[0],
    source_identifier=string_alias(aliased_evidence[0].source_identifier),
)
attack("nested implication string subclass rejected", not reseal(replace(
    local, evidence=tuple(aliased_evidence)
)).verifies())
aliased_negative = replace(
    negative,
    countermodel=replace(
        negative.countermodel,
        target_identifier=string_alias(
            negative.countermodel.target_identifier
        ),
    ),
)
aliased_countermodels = list(local.evidence)
aliased_countermodels[negative_index] = aliased_negative
attack("nested countermodel string subclass rejected", not reseal(replace(
    local, evidence=tuple(aliased_countermodels)
)).verifies())
attack("law-variable string subclass rejected", not replace(
    laws[0], variables=(string_alias("x"),)
).verifies())

section("G. Documentation and isolated formal replay")

campaign_text = campaign_source.read_text()
incubator_text = incubator_source.read_text()
work_text = (ROOT / "work-125.md").read_text()
check("G1 campaign marks Work125 complete and Work126 next",
      "Work 125 is complete; Work 126 is next" in campaign_text
      and "| 125 | complete |" in campaign_text)
check("G2 governing rule remains literal",
      "freeze evidence, not ontology" in campaign_text)
check("G3 incubator transitions micro-atlas to proved",
      '"id": "die.etp.micro-atlas.v1"' in incubator_text
      and '"work": 125' in incubator_text)
check("G4 work note records both equality and bounded controls",
      "Unrestricted tower equality control" in work_text
      and "bounded-nondegenerate-tower-1-2-3" in work_text
      and "bounded-tower-only" in work_text)

python_text = python_source.read_text()
lean_text = lean_source.read_text()
tree = ast.parse(python_text)
imports = {
    alias.name.split(".")[0]
    for node in ast.walk(tree) if isinstance(node, ast.Import)
    for alias in node.names
}
check("G5 production has no network import", not imports.intersection(
    {"requests", "urllib", "http", "socket"}
))
check("G6 formal module imports exactly Work124",
      lean_text.startswith("import EnvLean.DimensionalEquational\n"))
escape_pattern = re.compile(
    r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
    re.MULTILINE,
)
check("G7 no formal proof escape occurs", escape_pattern.search(lean_text) is None)
check("G8 ten exact axiom queries retained", lean_text.count("#print axioms ") == 10)

lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted(
    (ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean")
)
with tempfile.TemporaryDirectory(prefix="work125-lean-") as temporary:
    isolated_root = Path(temporary)
    isolated_module = isolated_root / "EnvLean"
    isolated_module.mkdir()
    lean_paths = [isolated_root, lean_root / "lib/lean", *package_paths]
    environment = {
        **os.environ,
        "PYTHONDONTWRITEBYTECODE": "1",
        "LEAN_PATH": ":".join(str(path) for path in lean_paths),
    }
    common = [
        str(loader),
        "--library-path",
        ":".join((
            str(glibc_root / "lib64"),
            str(glibc_root / "usr/lib64"),
            str(lean_root / "lib/lean"),
        )),
        str(lean_bin / "lean"),
        "-DwarningAsError=true",
    ]
    predecessor_output = isolated_module / "DimensionalEquational.olean"
    predecessor = subprocess.run(
        [*common, "-o", str(predecessor_output),
         str(ROOT / "env-lean/EnvLean/DimensionalEquational.lean")],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    check("G9 Work124 predecessor rebuilds initially absent",
          predecessor.returncode == 0 and predecessor_output.is_file(),
          predecessor.stdout + predecessor.stderr)
    output = isolated_module / "EquationalMicroAtlas.olean"
    target_initially_absent = not output.exists()
    completed = subprocess.run(
        [*common, "-o", str(output), str(lean_source)],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    formal_output = completed.stdout + completed.stderr
    check("G10 Work125 target begins absent", target_initially_absent)
    check("G11 Work125 rebuilds with warnings as errors",
          completed.returncode == 0 and output.is_file(), formal_output)
    check("G12 isolated output contains no proof escape",
          "sorryAx" not in formal_output and "native_decide" not in formal_output,
          formal_output)
    normalized = re.sub(
        r"'[^']+' does not depend on any axioms",
        "depends on axioms: []",
        formal_output,
    )
    axiom_sets = tuple(
        tuple(item.strip() for item in block.split(",")) if block.strip() else ()
        for block in re.findall(r"depends on axioms:\s*\[([^]]*)\]", normalized)
    )
    propext = ("propext",)
    full = ("propext", "Classical.choice", "Quot.sound")
    check("G13 ten exact formal axiom sets retained",
          axiom_sets == (
              propext, propext, propext, propext, full,
              propext, full, full, full, propext,
          ), formal_output)

print(
    "\nDigests: "
    f"census={report.census.digest} adapter={report.adapter.digest} "
    f"official={official.digest} local={local.digest} "
    f"unrestricted={report.unrestricted_control.digest} "
    f"coordinate={report.coordinate_control.digest} "
    f"tower={towers.digest} report={report.digest}",
    flush=True,
)
print(
    f"Experiment 140 complete: {PASS} PASS, 0 FAIL "
    f"({ATTACK_PASS} adversarial checks)",
    flush=True,
)
