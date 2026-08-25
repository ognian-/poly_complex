#!/usr/bin/env python3
"""Work-126 release gate for proof-relevant selected-panel derivations."""

from __future__ import annotations

import ast
from dataclasses import replace
from enum import Enum
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
if len(sys.argv) != 1:
    raise SystemExit("exp141 accepts no arguments")

try:
    import sympy as sp  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP141_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP141_REEXEC"] = "1"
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
from apoly import proof_relevant_derivations as pr  # noqa: E402


WORK126_SOURCE_SHA256 = (
    "9e7e3a758d52a17df604a0f04f4f4ce4185e7c2af543a43f82b53cec0fb9cd75"
)
WORK126_LEAN_SHA256 = (
    "c50d822d5b79aeda07b47bb76ffaf5c882968d2a3501dd3ada77fcb79d8160d4"
)
WORK126_REPORT_SHA256 = (
    "43ba4f0267f2ba5d0c707d29a3a5cfb9f5b6809977bc1cc4f57e107eb3b6f50d"
)
EXPECTED_CHILD_DIGESTS = (
    "373050f79b8c6ffd92efba15bdc03952e2d17e69bfa1bf114ee6d76bb4f15293",
    "243f38c6bad1cc392c31c534442b49a4306b22f103fac0c527da79b5d651cb7a",
    "1ce990e309b5b1a0721d63e6052694e800758f99c9dee21654a318879af57c83",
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
    return replace(value, digest=pr._sha256(replace(value, digest="")))


def string_alias(value: str) -> str:
    if type(value) is not str:
        raise TypeError("string_alias needs one exact string")
    return Enum("Work126StringAlias", {"VALUE": value}, type=str).VALUE


def tuple_item(rows: tuple, index: int, value) -> tuple:
    materialized = list(rows)
    materialized[index] = value
    return tuple(materialized)


print("Experiment 141 -- Work-126 proof-relevant derivations", flush=True)

python_source = ROOT / "apoly/proof_relevant_derivations.py"
lean_source = ROOT / "env-lean/EnvLean/ProofRelevantDerivations.lean"
work_source = ROOT / "work-126.md"
campaign_source = ROOT / "dimension-indexed-equational-campaign.md"
incubator_source = ROOT / "dimension-indexed-equational-incubator.json"

if hashlib.sha256(python_source.read_bytes()).hexdigest() != WORK126_SOURCE_SHA256:
    raise AssertionError("the Work126 production source changed before replay")
if hashlib.sha256(lean_source.read_bytes()).hexdigest() != WORK126_LEAN_SHA256:
    raise AssertionError("the Work126 Lean source changed before replay")

report = pr.build_proof_relevant_derivation_report()
catalogue = report.catalogue
coherence = report.coherence
obstructions = report.bounded_obstructions
paths = {path.identifier: path for path in catalogue.paths}
short = paths["derive/E4/E4512/short"]
long = paths["derive/E4/E4512/long"]
direct = paths["derive/E46/E4512/direct"]
left_first = paths["derive/E46/E4512/peiffer-left-first"]
right_first = paths["derive/E46/E4512/peiffer-right-first"]


section("A. Release identity, lineage, and exact aggregate")

check("A1 aggregate report replays", report.verifies())
check("A2 exact release identifier retained",
      report.identifier == pr.WORK126_IDENTIFIER
      == "work126/proof-relevant-selected-panel/v1")
check("A3 immutable campaign root retained",
      report.immutable_campaign_root == pr.IMMUTABLE_CAMPAIGN_ROOT
      == "94f3f619047176746d0155f31ec6dce429e13dbd")
check("A4 exact Work125 predecessor retained",
      report.predecessor_commit == pr.WORK125_COMMIT
      == "39780f95877c8fc0d53c07d99a10d3cd1e46834e")
check("A5 four exact live source pins replay",
      len(pr.FROZEN_SOURCE_PINS) == 4 and pr._pins_verify())
check("A6 Work126 source and Lean bytes match external pins",
      hashlib.sha256(python_source.read_bytes()).hexdigest()
          == WORK126_SOURCE_SHA256
      and hashlib.sha256(lean_source.read_bytes()).hexdigest()
          == report.lean_source_sha256 == WORK126_LEAN_SHA256)
check("A7 exact selected child digests retained",
      report.selected_child_digests == pr.EXPECTED_SELECTED_CHILD_DIGESTS
      == EXPECTED_CHILD_DIGESTS)
check("A8 exact aggregate digest retained",
      report.digest == pr.EXPECTED_REPORT_DIGEST
      == WORK126_REPORT_SHA256)
check("A9 selected child order is catalogue/coherence/obstruction",
      report.selected_child_digests == (
          catalogue.digest, coherence.digest, obstructions.digest,
      ))
check("A10 exact three-rank role vocabulary retained", report.roles == (
    pr.ArtifactRole.SEMANTIC_OPERATION,
    pr.ArtifactRole.REWRITE_PATH,
    pr.ArtifactRole.COMPARISON_CELL,
))
check("A11 seven explicit retained nonclaims are materialized",
      len(report.retained_nonclaims) == 7
      and all(type(row) is str and row for row in report.retained_nonclaims))


section("B. Exact 8x8 derivability catalogue")

matrix = ea.build_local_atlas().official_general_matrix
positive_cells = tuple(cell for cell in catalogue.classification if cell.derives)
negative_cells = tuple(cell for cell in catalogue.classification if not cell.derives)
canonical_paths = catalogue.paths[:19]

check("B1 exact eight-law order", catalogue.law_order == ea.ETP_LAW_ORDER
      == ("E3", "E4", "E5", "E40", "E43", "E46", "E3722", "E4512"))
check("B2 exact 64 ordered classification cells",
      len(catalogue.classification) == 64
      and tuple(
          (cell.source_identifier, cell.target_identifier)
          for cell in catalogue.classification
      ) == tuple((source, target) for source in ea.ETP_LAW_ORDER
                 for target in ea.ETP_LAW_ORDER))
check("B3 exact 19 positive and 45 negative cells",
      len(positive_cells) == catalogue.positive_cells == 19
      and len(negative_cells) == catalogue.negative_cells == 45)
check("B4 classification is the Work125 general matrix", tuple(
    tuple(catalogue.classification[8 * i + j].derives for j in range(8))
    for i in range(8)
) == matrix)
check("B5 exactly 19 canonical positive paths",
      catalogue.canonical_positive_paths == len(canonical_paths) == 19)
check("B6 exactly 22 named paths retain alternatives",
      catalogue.named_paths == len(catalogue.paths) == 22)
check("B7 exactly 33 primitive step occurrences",
      catalogue.primitive_step_occurrences
      == sum(len(path.steps) for path in catalogue.paths) == 33)
check("B8 all named paths independently replay",
      all(path.verifies() for path in catalogue.paths))
check("B9 all stored steps use only their path source law", all(
    step.law_identifier == path.source_law_identifier
    for path in catalogue.paths for step in path.steps
))
check("B10 every stored seam is literally connected", all(
    pr._exact(left.target, right.source)
    for path in catalogue.paths for left, right in zip(path.steps, path.steps[1:])
))
check("B11 eight reflexive cells use eight one-step paths", all(
    catalogue.classification[8 * index + index].path_digest
        == paths[f"derive/{law}/{law}"].digest
    and len(paths[f"derive/{law}/{law}"].steps) == 1
    for index, law in enumerate(ea.ETP_LAW_ORDER)
))
check("B12 eleven nonreflexive positive cells are canonicalized", sum(
    cell.derives and cell.source_identifier != cell.target_identifier
    for cell in catalogue.classification
) == 11 and all(cell.path_digest is not None for cell in positive_cells))
check("B13 all 45 negative cells retain pair-indexed witnesses",
      len(catalogue.negative_witnesses) == 45
      and all(cell.path_digest is None and cell.witness_digest is not None
              for cell in negative_cells)
      and all(witness.verifies() for witness in catalogue.negative_witnesses))
check("B14 no classification cell claims both path and countermodel", all(
    (cell.path_digest is None) != (cell.witness_digest is None)
    for cell in catalogue.classification
))


section("C. Context, substitution, direction, and trace replay")

first_short = short.steps[0]
second_short = short.steps[1]
check("C1 selected substitution binds x,y,z,w exactly",
      first_short.substitution.verifies()
      and tuple(name for name, _ in first_short.substitution.bindings)
          == ("x", "y", "z", "w"))
swap = pr.TermSubstitution((
    ("x", pr.Y), ("y", pr.X), ("z", pr.Z), ("w", pr.W),
))
check("C2 substitution is simultaneous rather than recursive",
      swap.verifies() and pr._exact(swap.apply(pr.X), pr.Y)
      and pr._exact(swap.apply(pr.Y), pr.X))
check("C3 every step reconstructs its addressed focus and context", all(
    pr._exact(
        pr.context_at(step.source, step.address), step.context
    ) and pr._exact(
        pr.subterm_at(step.source, step.address),
        step.substitution.apply(
            pr._law(step.law_identifier).left
            if step.direction is pr.Direction.FORWARD
            else pr._law(step.law_identifier).right
        ),
    )
    for path in catalogue.paths for step in path.steps
))
check("C4 every step reconstructs its literal target", all(
    step.verifies() for path in catalogue.paths for step in path.steps
))
check("C5 short E4 path keeps right then root addresses",
      short.address_trace == ((pr.Slot.RIGHT,), ()))
check("C6 long E4 path keeps three root addresses",
      long.address_trace == ((), (), ()))
check("C7 short and long E4 paths have equal endpoints",
      pr._exact(short.source, long.source)
      and pr._exact(short.target, long.target))
check("C8 short and long E4 paths remain distinct traces",
      short.digest != long.digest and len(short.steps) == 2
      and len(long.steps) == 3)
check("C9 direct and Peiffer E46 paths have equal endpoints", all(
    pr._exact(path.source, direct.source) and pr._exact(path.target, direct.target)
    for path in (left_first, right_first)
))
check("C10 left-first Peiffer trace is root/left/right/root",
      left_first.address_trace
      == ((), (pr.Slot.LEFT,), (pr.Slot.RIGHT,), ()))
check("C11 right-first Peiffer trace is root/right/left/root",
      right_first.address_trace
      == ((), (pr.Slot.RIGHT,), (pr.Slot.LEFT,), ()))
check("C12 Peiffer siblings remain distinct path data",
      left_first.digest != right_first.digest
      and left_first.address_trace != right_first.address_trace)


section("D. Parallel families, macro, and declared-cell discipline")

families = coherence.parallel_families
macro = coherence.macro
cell = coherence.declared_cells[0]
check("D1 exact two parallel families retained", len(families) == 2)
check("D2 E4 family is the exact short/long pair",
      families[0].path_digests == (short.digest, long.digest)
      and families[0].lengths == (2, 3))
check("D3 E46 family is direct plus both Peiffer siblings",
      families[1].path_digests
      == (direct.digest, left_first.digest, right_first.digest)
      and families[1].lengths == (1, 4, 4))
check("D4 both parallel-family inventories are deliberately nonexhaustive",
      all(family.exhaustive is False for family in families))
check("D5 exactly one named macro retained",
      macro.identifier == "macro/E4/associativity-short"
      and macro.verifies(short))
check("D6 macro is shorthand rather than primitive equation",
      macro.primitive_equation is False
      and macro.role is pr.ArtifactRole.REWRITE_PATH)
check("D7 exactly one declared comparison cell retained",
      len(coherence.declared_cells) == 1 and cell.verifies(macro, short))
check("D8 cell is exact macro-definition expansion",
      cell.declaration_identifier
          == "declared-definition-expansion/E4-assoc-short/v1"
      and cell.macro_digest == macro.digest
      and cell.expansion_path_digest == short.digest)
check("D9 cell has rewrite:2 role and is not endpoint-inferred",
      cell.role is pr.ArtifactRole.COMPARISON_CELL
      and cell.inferred_from_parallel_endpoints is False)
check("D10 no endpoint cell factory is advertised",
      coherence.endpoint_cell_factory_exists is False)
check("D11 no E4 short/long or Peiffer filler is declared",
      cell.expansion_path_digest not in (
          long.digest, left_first.digest, right_first.digest,
      ))


section("E. Exact bounded-only obstruction controls")

controls = obstructions.controls
xor = ea.MagmaTable(2, (0, 1, 1, 0))
nor = ea.MagmaTable(2, (1, 0, 0, 0))
check("E1 exact three bounded-only controls retained",
      obstructions.controls_count == len(controls) == 3)
check("E2 controls use exactly two ordinary tables",
      obstructions.distinct_tables == len({row.magma for row in controls}) == 2
      and {row.magma for row in controls} == {xor, nor})
check("E3 exact candidate ordered pairs retained", tuple(
    (row.source_identifier, row.target_identifier) for row in controls
) == (("E43", "E3722"), ("E43", "E4512"), ("E4512", "E3722")))
check("E4 every source holds and every target fails at the recorded valuation",
      all(control.verifies() for control in controls))
check("E5 XOR controls retain valuation (0,1) with 1 != 0",
      controls[0].magma == controls[2].magma == xor
      and controls[0].failing_valuation == controls[2].failing_valuation == (0, 1)
      and all((row.left_value, row.right_value) == (1, 0)
              for row in (controls[0], controls[2])))
check("E6 NOR control retains valuation (0,0,1) with 1 != 0",
      controls[1].magma == nor
      and controls[1].failing_valuation == (0, 0, 1)
      and (controls[1].left_value, controls[1].right_value) == (1, 0))
check("E7 controls remain bounded tower observations only", all(
    row.scope == "bounded-nondegenerate-tower-1-2-3"
    and row.verdict == "bounded-tower-only"
    for row in controls
))
check("E8 no control table has a compatible lower-panel completion", all(
    row.compatible_lower_tower_completions == 0 for row in controls
))


section("F. Fail-closed mutation, reseal, and scope attacks")

# Substitution binding order, arity, and simultaneous semantics.
attack("substitution binding reordering is rejected", not pr.TermSubstitution(
    tuple(reversed(first_short.substitution.bindings))
).verifies())
attack("missing substitution binding is rejected", not pr.TermSubstitution(
    first_short.substitution.bindings[:-1]
).verifies())
attack("list cannot impersonate binding tuple", not pr.TermSubstitution(
    list(first_short.substitution.bindings)
).verifies())
recursive_alias = pr.TermSubstitution((
    ("x", pr.Y), ("y", pr.X), ("z", pr.Z), ("w", pr.W),
))
attack("recursive substitution mutation is not performed",
       recursive_alias.verifies()
       and pr._exact(recursive_alias.apply(pr.X), pr.Y)
       and not pr._exact(recursive_alias.apply(pr.X), pr.X))
mutated_bindings = tuple_item(
    first_short.substitution.bindings, 0, ("x", pr.X)
)
mutated_substitution = pr.TermSubstitution(mutated_bindings)
attack("resealed focus-substitution drift is rejected", not reseal(replace(
    first_short, substitution=mutated_substitution,
)).verifies())
nested_bad_term = ea.MagmaTerm(None, [pr.X, pr.Y])
nested_bindings = tuple_item(
    first_short.substitution.bindings, 0, ("x", nested_bad_term)
)
attack("nested list-for-tuple term mutation is rejected", not reseal(replace(
    first_short, substitution=pr.TermSubstitution(nested_bindings),
)).verifies())

# Literal direction, address, context, focus, target, and source-law replay.
attack("direction drift is rejected", not reseal(replace(
    first_short, direction=pr.Direction.FORWARD,
)).verifies())
attack("address drift is rejected", not reseal(replace(
    first_short, address=(),
)).verifies())
attack("list cannot impersonate address tuple", not reseal(replace(
    first_short, address=list(first_short.address),
)).verifies())
attack("context drift is rejected", not reseal(replace(
    first_short, context=(),
)).verifies())
changed_frame = replace(first_short.context[0], slot=pr.Slot.LEFT)
attack("context slot drift is rejected", not reseal(replace(
    first_short, context=(changed_frame,),
)).verifies())
changed_sibling = replace(first_short.context[0], sibling=pr.Y)
attack("context sibling drift is rejected", not reseal(replace(
    first_short, context=(changed_sibling,),
)).verifies())
attack("source-term drift is rejected", not reseal(replace(
    first_short, source=first_short.target,
)).verifies())
attack("target-term drift is rejected", not reseal(replace(
    first_short, target=first_short.source,
)).verifies())
attack("source-law drift is rejected", not reseal(replace(
    first_short, law_identifier="E5",
)).verifies())
attack("string-enum law identifier is rejected", not reseal(replace(
    first_short, law_identifier=string_alias("E4"),
)).verifies())
attack("wrong step rank-role is rejected", not reseal(replace(
    first_short, role=pr.ArtifactRole.SEMANTIC_OPERATION,
)).verifies())
attack("step digest mutation is rejected",
       not replace(first_short, digest="0" * 64).verifies())

# Paths remain connected, source-law-only, and proof relevant.
attack("disconnected path seam is rejected", not reseal(replace(
    short, steps=(first_short, first_short),
)).verifies())
attack("reversed path steps are rejected", not reseal(replace(
    short, steps=tuple(reversed(short.steps)),
)).verifies())
attack("path source-law drift is rejected", not reseal(replace(
    short, source_law_identifier="E5",
)).verifies())
attack("path endpoint drift is rejected", not reseal(replace(
    short, target=short.source,
)).verifies())
attack("path step tuple cannot collapse to empty", not reseal(replace(
    short, steps=(),
)).verifies())
collapsed = reseal(replace(
    short,
    source=second_short.source,
    target=second_short.target,
    steps=(second_short,),
))
collapsed_paths = tuple_item(
    catalogue.paths, catalogue.paths.index(short), collapsed
)
attack("canonical short path cannot collapse after nested reseal",
       collapsed.verifies()
       and not reseal(replace(catalogue, paths=collapsed_paths)).verifies())
duplicate_long_paths = tuple_item(
    catalogue.paths, catalogue.paths.index(long), short
)
attack("long path cannot collapse onto short trace", not reseal(replace(
    catalogue, paths=duplicate_long_paths,
)).verifies())

# Exact 8x8 order, counts, reflexive entries, and negative witnesses.
transposed_cells = tuple(
    catalogue.classification[8 * column + row]
    for row in range(8) for column in range(8)
)
attack("transposed classification is rejected", not reseal(replace(
    catalogue, classification=transposed_cells,
)).verifies())
positive = next(cell for cell in catalogue.classification if cell.derives)
positive_index = catalogue.classification.index(positive)
attack("classification bool/int substitution is rejected", not reseal(replace(
    catalogue,
    classification=tuple_item(
        catalogue.classification, positive_index,
        replace(positive, derives=1),
    ),
)).verifies())
attack("canonical-path count mutation is rejected", not reseal(replace(
    catalogue, canonical_positive_paths=18,
)).verifies())
attack("bool cannot impersonate canonical-path count", not reseal(replace(
    catalogue, canonical_positive_paths=True,
)).verifies())
attack("named-path count mutation is rejected", not reseal(replace(
    catalogue, named_paths=21,
)).verifies())
attack("primitive-step count mutation is rejected", not reseal(replace(
    catalogue, primitive_step_occurrences=32,
)).verifies())
attack("missing reflexive path is rejected", not reseal(replace(
    catalogue, paths=catalogue.paths[1:],
)).verifies())
negative = catalogue.negative_witnesses[0]
attack("missing negative countermodel is rejected", not reseal(replace(
    negative, countermodel=None,
)).verifies())
changed_countermodel = replace(
    negative.countermodel,
    failing_valuation=tuple(reversed(negative.countermodel.failing_valuation)),
)
attack("nested countermodel valuation reseal is rejected", not reseal(replace(
    negative, countermodel=changed_countermodel,
)).verifies())
attack("missing negative witness is rejected", not reseal(replace(
    catalogue, negative_witnesses=catalogue.negative_witnesses[1:],
)).verifies())

# Parallel traces, macro expansion, and exactly one explicitly declared cell.
attack("parallel-family length drift is rejected", not replace(
    families[0], lengths=(2, 2),
).verifies((short, long)))
attack("parallel-family trace drift is rejected", not replace(
    families[1], address_traces=tuple(reversed(families[1].address_traces)),
).verifies((direct, left_first, right_first)))
attack("parallel family cannot claim exhaustivity", not replace(
    families[0], exhaustive=True,
).verifies((short, long)))
attack("macro promotion to primitive equation is rejected", not reseal(replace(
    macro, primitive_equation=True,
)).verifies(short))
attack("macro expansion drift to long path is rejected", not reseal(replace(
    macro, expansion_path_digest=long.digest,
)).verifies(short))
attack("macro rank-role promotion is rejected", not reseal(replace(
    macro, role=pr.ArtifactRole.COMPARISON_CELL,
)).verifies(short))
attack("wrong cell declaration identifier is rejected", not reseal(replace(
    cell, declaration_identifier="automatic/endpoints",
)).verifies(macro, short))
attack("reversed macro/expansion boundary digests are rejected", not reseal(replace(
    cell,
    macro_digest=cell.expansion_path_digest,
    expansion_path_digest=cell.macro_digest,
)).verifies(macro, short))
attack("cell targeting a second path is rejected", not reseal(replace(
    cell, expansion_path_digest=long.digest,
)).verifies(macro, short))
attack("auto-inferred cell mutation is rejected", not reseal(replace(
    cell, inferred_from_parallel_endpoints=True,
)).verifies(macro, short))
attack("wrong cell rank-role is rejected", not reseal(replace(
    cell, role=pr.ArtifactRole.REWRITE_PATH,
)).verifies(macro, short))
attack("second declared cell is rejected", not reseal(replace(
    coherence, declared_cells=(cell, cell),
)).verifies(catalogue))
attack("endpoint filler factory is rejected", not reseal(replace(
    coherence, endpoint_cell_factory_exists=True,
)).verifies(catalogue))
attack("inferred E4 filler substitution is rejected", not reseal(replace(
    coherence,
    declared_cells=(reseal(replace(cell, expansion_path_digest=long.digest)),),
)).verifies(catalogue))

# XOR/NOR valuation, table, and bounded-scope controls.
attack("XOR/NOR table substitution is rejected", not reseal(replace(
    obstructions,
    controls=tuple_item(controls, 0, replace(controls[0], magma=nor)),
)).verifies())
attack("failing valuation drift is rejected", not reseal(replace(
    obstructions,
    controls=tuple_item(
        controls, 1, replace(controls[1], failing_valuation=(0, 1, 0)),
    ),
)).verifies())
attack("left/right failure reversal is rejected", not reseal(replace(
    obstructions,
    controls=tuple_item(
        controls, 0,
        replace(controls[0], left_value=0, right_value=1),
    ),
)).verifies())
attack("scope promotion to unrestricted is rejected", not reseal(replace(
    obstructions,
    controls=tuple_item(
        controls, 0, replace(controls[0], scope="unrestricted"),
    ),
)).verifies())
attack("bounded verdict promotion is rejected", not reseal(replace(
    obstructions,
    controls=tuple_item(
        controls, 0, replace(controls[0], verdict="source-law-derivation"),
    ),
)).verifies())
attack("compatible-completion count mutation is rejected", not reseal(replace(
    obstructions,
    controls=tuple_item(
        controls, 0,
        replace(controls[0], compatible_lower_tower_completions=1),
    ),
)).verifies())
attack("control reordering is rejected", not reseal(replace(
    obstructions, controls=tuple(reversed(controls)),
)).verifies())
attack("bool cannot impersonate distinct-table count", not reseal(replace(
    obstructions, distinct_tables=True,
)).verifies())

# Aggregate digest, exact types, roles, pins, I/O, and predecessor cache.
attack("aggregate identifier mutation is rejected", not reseal(replace(
    report, identifier="work126/forged",
)).verifies())
attack("aggregate digest mutation is rejected",
       not replace(report, digest="0" * 64).verifies())
attack("selected child reordering is rejected", not reseal(replace(
    report, selected_child_digests=tuple(reversed(report.selected_child_digests)),
)).verifies())
attack("Lean hash substitution is rejected", not reseal(replace(
    report, lean_source_sha256="1" * 64,
)).verifies())
attack("rank-role reordering is rejected", not reseal(replace(
    report, roles=tuple(reversed(report.roles)),
)).verifies())
attack("list cannot impersonate aggregate role tuple", not reseal(replace(
    report, roles=list(report.roles),
)).verifies())
attack("string-enum predecessor is rejected", not reseal(replace(
    report, predecessor_commit=string_alias(report.predecessor_commit),
)).verifies())
attack("retained-nonclaim deletion is rejected", not reseal(replace(
    report, retained_nonclaims=report.retained_nonclaims[:-1],
)).verifies())
with patch.object(pr, "FROZEN_SOURCE_PINS", tuple(reversed(pr.FROZEN_SOURCE_PINS))):
    attack("source-pin reordering is rejected", not report.verifies())
with patch.object(Path, "read_bytes", side_effect=OSError("pin I/O attack")):
    attack("source-pin I/O failure closes verification", not report.verifies())
with patch.object(pr, "EXPECTED_REPORT_DIGEST", "0" * 64):
    attack("aggregate release-pin mutation is rejected", not report.verifies())
tower_certificate = ea.build_nondegenerate_tower_certificate()
poisoned_tower = replace(tower_certificate, labeled_count=1007)
with patch.dict(
    ea._TOWER_CERT_VALID_CACHE,
    {poisoned_tower.digest: poisoned_tower},
    clear=True,
):
    attack("predecessor tower cache poisoning is rejected",
           not poisoned_tower.verifies())


section("G. Documentation, source hygiene, and isolated formal replay")

work_text = work_source.read_text()
campaign_text = campaign_source.read_text()
incubator = json.loads(incubator_source.read_text())
incubator_entries = {entry["id"]: entry for entry in incubator["entries"]}
compiler_entry = incubator_entries["die.proof-cell-compiler.v1"]
check("G1 work note records contextual replay and bounded obstruction scope",
      "Replayed contextual calculus" in work_text
      and "bounded-nondegenerate-tower-1-2-3" in work_text)
check("G2 work note is append-friendly before or after release freeze",
      "## 7. Release and review freeze" in work_text
      and ("TO_FREEZE_" in work_text
           or "Experiment 141" in work_text))
check("G3 campaign governing rule remains literal",
      "freeze evidence, not ontology" in campaign_text)
check("G4 incubator retains the proof-cell compiler entry",
      compiler_entry["current_status"] in ("candidate", "proved")
      and compiler_entry["artifact_role"] in (
          "work126-candidate", "work126-result",
      ))

python_text = python_source.read_text()
lean_text = lean_source.read_text()
tree = ast.parse(python_text)
imports = set()
for node in ast.walk(tree):
    if isinstance(node, ast.Import):
        imports.update(alias.name.split(".")[0] for alias in node.names)
    elif isinstance(node, ast.ImportFrom) and node.module:
        imports.add(node.module.split(".")[0])
check("G5 production has no network import", not imports.intersection(
    {"requests", "urllib", "http", "socket", "ftplib"}
))
check("G6 formal module imports exactly the Work125 surface",
      lean_text.startswith("import EnvLean.EquationalMicroAtlas\n"))
escape_pattern = re.compile(
    r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
    re.MULTILINE,
)
check("G7 no formal proof escape occurs", escape_pattern.search(lean_text) is None)
expected_queries = (
    "OneHoleContext.subterm_fill",
    "RuleStep.sound",
    "Path.sound",
    "e4AssociativityShort",
    "e4AssociativityLong",
    "e4AssociativityShort_ne_long",
    "e46AssociativityLeftThenRight",
    "e46AssociativityRightThenLeft",
    "e46AssociativityLeftThenRight_trace",
    "e46AssociativityRightThenLeft_trace",
    "e46Associativity_siblings_ne",
    "DeclaredComparisonCell.e4MacroDefinition",
    "derives_iff_generalEdge",
    "xorLike_boundedEdge_obstruction",
    "idempotentCommutative_boundedEdge_obstruction",
)
check("G8 exactly fifteen ordered axiom queries retained", tuple(re.findall(
    r"^#print axioms ([A-Za-z0-9_.]+)$", lean_text, re.MULTILINE,
)) == expected_queries)

lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted(
    (ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean")
)
with tempfile.TemporaryDirectory(prefix="work126-lean-") as temporary:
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
    build_rows = (
        (
            "Work124",
            ROOT / "env-lean/EnvLean/DimensionalEquational.lean",
            isolated_module / "DimensionalEquational.olean",
        ),
        (
            "Work125",
            ROOT / "env-lean/EnvLean/EquationalMicroAtlas.lean",
            isolated_module / "EquationalMicroAtlas.olean",
        ),
        ("Work126", lean_source, isolated_module / "ProofRelevantDerivations.olean"),
    )
    check("G9 Work124/125/126 targets begin initially absent",
          all(not output.exists() for _name, _source, output in build_rows))
    outputs = []
    for name, source, output in build_rows:
        completed = subprocess.run(
            [*common, "-o", str(output), str(source)],
            cwd=ROOT,
            env=environment,
            text=True,
            capture_output=True,
            check=False,
        )
        formal_output = completed.stdout + completed.stderr
        outputs.append(formal_output)
        check(f"G{9 + len(outputs)} {name} rebuilds with warnings as errors",
              completed.returncode == 0 and output.is_file(), formal_output)
    final_output = outputs[-1]
    check("G13 isolated formal output contains no proof escape",
          "sorryAx" not in "".join(outputs)
          and "native_decide" not in "".join(outputs), "".join(outputs))
    normalized = re.sub(
        r"'[^']+' does not depend on any axioms",
        "depends on axioms: []",
        final_output,
    )
    axiom_sets = tuple(
        tuple(item.strip() for item in block.split(",")) if block.strip() else ()
        for block in re.findall(r"depends on axioms:\s*\[([^]]*)\]", normalized)
    )
    propext = ("propext",)
    full = ("propext", "Classical.choice", "Quot.sound")
    check("G14 fifteen exact formal axiom sets retained",
          axiom_sets == (propext,) * 12 + (full,) * 3, final_output)

print(
    "\nDigests: "
    f"catalogue={catalogue.digest} coherence={coherence.digest} "
    f"obstructions={obstructions.digest} report={report.digest}",
    flush=True,
)
print(
    f"Experiment 141 complete: {PASS} PASS, 0 FAIL "
    f"({ATTACK_PASS} adversarial checks)",
    flush=True,
)
