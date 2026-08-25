#!/usr/bin/env python3
"""Work-118 gate for proof-relevant change-of-choice coherence."""

from __future__ import annotations

import os
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
if len(sys.argv) != 1:
    raise SystemExit("exp133 accepts no arguments")

try:
    import sympy as sp  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP133_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP133_REEXEC"] = "1"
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

from collections import Counter  # noqa: E402
from dataclasses import replace  # noqa: E402
import hashlib  # noqa: E402
import shutil  # noqa: E402
import subprocess  # noqa: E402
import tempfile  # noqa: E402

from apoly import literal_fibred_disposition as lf  # noqa: E402
from apoly import morse_localization as ml  # noqa: E402
from apoly import proof_relevant_localization as pr  # noqa: E402
from apoly import proof_relevant_choice_coherence as pc  # noqa: E402


WORK118_SOURCE_SHA256 = (
    "6f5ef8354c79450f14c39323aaf715bb4bd798972561b9008f85c116ef768790"
)
WORK118_LEAN_SHA256 = (
    "ec8f31a3334c8d748470f63421a5a80282add1bd65773b8811535c3f5c969758"
)

PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}", flush=True)


def check(label: str, condition: bool, detail: object = "") -> None:
    global PASS
    if not condition:
        raise AssertionError(f"FAIL: {label}: {detail!r}")
    PASS += 1
    suffix = "" if detail == "" else f" -- {detail}"
    print(f"  [PASS] {label}{suffix}", flush=True)


def rejects(callable_, exceptions=(TypeError, ValueError, AssertionError)) -> bool:
    try:
        callable_()
    except exceptions:
        return True
    return False


def reseal(value, digest_field: str):
    return replace(value, **{digest_field: pc._sha256(value.canonical_payload)})


print("Experiment 133 -- Work-118 proof-relevant choice coherence", flush=True)

report = pc.build_proof_relevant_choice_coherence_report()
inventory = lf.build_generator_inventory()
representatives = lf.build_representative_steps()
expected_slots = tuple(
    identifier for row in inventory.rows for identifier in row.entry_ids
)
rows = report.naturality_rows
laws = report.coherence_laws
zero = laws.literal_object
aa = laws.identity_aa
ab = laws.change_ab
ba = laws.change_ba
bc = laws.change_bc
ac = laws.change_ac


section("A. Exact theorem and scope boundary")

check("A1 the Work118 report replays", report.verifies())
check("A2 the choice-coherence version is explicit",
      report.identifier == pc.PROOF_RELEVANT_CHOICE_COHERENCE_IDENTIFIER)
check("A3 Work117 is the exact predecessor",
      report.predecessor_identifier == pr.PROOF_RELEVANT_LOCALIZATION_IDENTIFIER)
check("A4 all frozen source pins replay", pc._pins_verify(report.source_pins))
check("A4b all transitive Work117 predecessor pins replay",
      pr._pins_verify(pr.FROZEN_SOURCE_PINS))
check("A5 exactly three typed sections are stored",
      report.choice_sections == pc.CHOICE_SECTIONS)
check("A6 the ordered comparison pairs are exact",
      report.naturality_pairs == pc.CHOICE_NATURALITY_PAIRS)
check("A7 all-path naturality belongs to Lean",
      report.formal_naturality_for_all_paths is True)
check("A8 the natural isomorphism belongs to Lean",
      report.formal_natural_isomorphism is True)
check("A9 strict identity/reversal/cocycle belong to Lean",
      report.formal_identity_reversal_cocycle is True)
check("A10 choice-independent categorical pi0 belongs to Lean",
      report.formal_pi0_choice_independent is True)
check("A11 the finite panel is not promoted to universality",
      report.finite_panel_is_universal is False)
check("A12 the functors are not declared equal",
      report.choice_functors_declared_equal is False)
check("A13 comparison uniqueness is not claimed",
      report.comparison_unique_claimed is False)
check("A14 target hom contractibility is not claimed",
      report.target_hom_contractible_claimed is False)
check("A15 selector automorphism-naturality is not claimed",
      report.selector_automorphism_natural_claimed is False)
check("A16 different choice families are not compared",
      report.different_choice_families_compared is False)
check("A17 higher/global coherence remains out of scope",
      report.higher_coherence_claimed is False
      and report.occurrence_complete_fillers_claimed is False
      and report.global_globular_coherence_claimed is False)


section("B. Three genuine choice sections and comparison cells")

zero_sdrs = tuple(pc.choice_section_sdr(zero, section_) for section_ in pc.CHOICE_SECTIONS)
check("B1 every zero-tetrahedron selected SDR replays",
      all(value.verifies() for value in zero_sdrs))
check("B2 all three zero-tetrahedron choices are distinct",
      len({value.choice.certificate_digest for value in zero_sdrs}) == 3)
check("B3 all three SDR certificates are distinct",
      len({value.sdr_digest for value in zero_sdrs}) == 3)
check("B4 all three sections retain one exact source sphere",
      zero_sdrs[0].source == zero_sdrs[1].source == zero_sdrs[2].source)
check("B5 all three sections retain one exact critical normal",
      ml.localized_normal(zero_sdrs[0].target)
      == ml.localized_normal(zero_sdrs[1].target)
      == ml.localized_normal(zero_sdrs[2].target))
check("B6 every stored comparison cell replays",
      all(cell.verifies() for cell in (aa, ab, ba, bc, ac)))
check("B7 each raw comparison has contraction then expansion",
      all(tuple(edge.direction for edge in cell.comparison_path.edges) == (
          ml.LocalizedEdgeDirection.CONTRACT,
          ml.LocalizedEdgeDirection.EXPAND,
      ) for cell in (aa, ab, ba, bc, ac)))
check("B8 the A-to-A word freely reduces to identity",
      aa.comparison_path.length == 2 and aa.comparison_path.reduced_length == 0)
check("B9 distinct A-to-B remains a proof-relevant two-letter word",
      ab.comparison_path.length == ab.comparison_path.reduced_length == 2)
check("B10 comparison order is retained",
      ab.left_sdr.sdr_digest == zero_sdrs[0].sdr_digest
      and ab.right_sdr.sdr_digest == zero_sdrs[1].sdr_digest
      and ba.left_sdr.sdr_digest == zero_sdrs[1].sdr_digest
      and ba.right_sdr.sdr_digest == zero_sdrs[0].sdr_digest)
check("B11 B and C reuse A away from the explicit zero witness",
      all(pc.choice_section_sdr(representatives[4].source, section_).sdr_digest
          == pc.choice_section_sdr(
              representatives[4].source, pc.ChoiceSection.A
          ).sdr_digest for section_ in pc.CHOICE_SECTIONS))
check("B12 an untyped section tag is rejected",
      rejects(lambda: pc.choice_section_sdr(zero, "A")))
same_semantic_left = representatives[0].source
same_semantic_right = representatives[1].target
left_history_cell = pc.build_choice_change_cell(
    same_semantic_left, pc.ChoiceSection.A, pc.ChoiceSection.B
)
right_history_cell = pc.build_choice_change_cell(
    same_semantic_right, pc.ChoiceSection.A, pc.ChoiceSection.B
)
check("B13 equal semantic digests retain distinct literal fibre histories",
      same_semantic_left.object_digest == same_semantic_right.object_digest
      and same_semantic_left != same_semantic_right
      and pc._literal_object_token(same_semantic_left)
      != pc._literal_object_token(same_semantic_right)
      and left_history_cell.cell_digest != right_history_cell.cell_digest)


section("C. All 63 generator naturality squares")

pair_counts = Counter((row.left_section, row.right_section) for row in rows)
check("C1 three ordered panels of 21 rows are stored", len(rows) == 63)
check("C2 every naturality row replays", all(row.verifies() for row in rows))
check("C3 each ordered pair occurs exactly 21 times",
      tuple(pair_counts[pair] for pair in pc.CHOICE_NATURALITY_PAIRS)
      == (21, 21, 21))
check("C4 every panel has the exact frozen slot order",
      all(tuple(row.slot_id for row in rows[offset:offset + 21]) == expected_slots
          for offset in (0, 21, 42)))
check("C5 the exact inventory commitment is retained",
      report.inventory_digest == inventory.inventory_digest
      and report.covered_slot_ids == expected_slots)
check("C6 every left composite has four raw edges",
      all(row.functor_then_change.length == 4 for row in rows))
check("C7 every right composite has four raw edges",
      all(row.change_then_functor.length == 4 for row in rows))
check("C8 the middle left-choice target pair is inverse",
      all(pr._morse_inverse_pair(
          row.functor_then_change.edges[1],
          row.functor_then_change.edges[2],
      ) for row in rows))
check("C9 the middle right-choice source pair is inverse",
      all(pr._morse_inverse_pair(
          row.change_then_functor.edges[1],
          row.change_then_functor.edges[2],
      ) for row in rows))
check("C10 both sides have the same reduced free-groupoid word",
      all(pr.morse_paths_equal(
          row.functor_then_change, row.change_then_functor
      ) for row in rows))
check("C11 every stored common reduction is exact",
      all(row.functor_then_change.reduced_edges
          == row.common_reduced_path.reduced_edges
          == row.change_then_functor.reduced_edges for row in rows))
check("C12 all 63 laws are asserted only after replay",
      all(row.naturality_holds is True for row in rows))
check("C13 each row keeps distinct sectioned roof certificates",
      all(row.left_roof.section is row.left_section
          and row.right_roof.section is row.right_section for row in rows))
check("C14 vertical and nonvertical representatives both occur",
      {row.generator.kind for row in rows} == set(lf.V31StepKind))


section("D. Identity, reversal, cocycle, and pi0 shadow")

check("D1 the coherence law certificate replays", laws.verifies())
check("D2 identity holds by free reduction", laws.identity_holds is True)
check("D3 reversal holds by formal inversion", laws.reversal_holds is True)
check("D4 the ordered cocycle holds by middle cancellation",
      laws.cocycle_holds is True)
check("D5 eta(A,A) equals the exact empty path",
      pr.morse_paths_equal(aa.comparison_path, laws.identity_path))
check("D6 inverse eta(A,B) equals eta(B,A)",
      pr.morse_paths_equal(laws.inverse_ab, ba.comparison_path))
check("D7 eta(A,B);eta(B,C) equals eta(A,C)",
      pr.morse_paths_equal(laws.composite_ab_bc, ac.comparison_path))
check("D8 the unreduced cocycle retains all four proof-relevant edges",
      laws.composite_ab_bc.length == 4
      and laws.composite_ab_bc.reduced_length == 2)
check("D9 the shared middle B certificate is literal",
      ab.right_sdr.sdr_digest == bc.left_sdr.sdr_digest)
check("D10 pi0 compatibility is explicitly formal rather than sampled",
      report.formal_pi0_choice_independent is True
      and report.finite_panel_is_universal is False)


section("E. Adversarial choice, word, panel, cache, and scope mutations")

bad_section = replace(ab, left_section="A")
check("E1 an enum/string section alias fails", not bad_section.verifies())

wrong_object = representatives[4].source
bad_object = reseal(replace(ab, literal_object=wrong_object), "cell_digest")
check("E2 substituting a different literal object fails", not bad_object.verifies())

prism_object = lf.certified_object(lf.all_zero_prism_macroball(4))
prism_b = pc.choice_section_sdr(prism_object, pc.ChoiceSection.B)
cross_normal = ml.localized_normal(ab.left_sdr.target)
check("E3 the attack sphere has the same exact critical normal",
      cross_normal == ml.localized_normal(prism_b.target))
cross_path = pr._seal_morse_path(
    ml.localized_original(ab.left_sdr),
    ml.localized_original(prism_b),
    (pc._contraction(ab.left_sdr), pc._expansion(prism_b)),
)
cross_source = reseal(replace(
    ab,
    right_sdr=prism_b,
    comparison_path=cross_path,
), "cell_digest")
check("E4 the same normal cannot hide a different source sphere",
      not cross_source.verifies())

bad_order = reseal(replace(
    ab,
    left_section=pc.ChoiceSection.B,
    right_section=pc.ChoiceSection.A,
), "cell_digest")
check("E5 swapping ordered tags without the word fails", not bad_order.verifies())

reversed_word = reseal(replace(
    ab, comparison_path=pr.morse_inverse(ab.comparison_path)
), "cell_digest")
check("E6 reversing the comparison word fails", not reversed_word.verifies())

deleted_path = replace(
    ab.comparison_path,
    edges=ab.comparison_path.edges[:1],
    reduced_edges=ab.comparison_path.edges[:1],
    length=1,
    reduced_length=1,
)
deleted_path = reseal(deleted_path, "path_digest")
deleted_word = reseal(replace(
    ab, comparison_path=deleted_path
), "cell_digest")
check("E7 deleting one comparison edge fails", not deleted_word.verifies())

spurious_path = pr._seal_morse_path(
    ab.comparison_path.source,
    ab.comparison_path.target,
    ab.comparison_path.edges
    + (pc._contraction(ab.right_sdr), pc._expansion(ab.right_sdr)),
)
check("E8 the spurious pair preserves only the reduced word",
      pr.morse_paths_equal(spurious_path, ab.comparison_path)
      and spurious_path.length == 4)
spurious_cell = reseal(replace(
    ab, comparison_path=spurious_path
), "cell_digest")
check("E9 inserting a spurious cancelling pair fails exact replay",
      not spurious_cell.verifies())

mutated_h0 = [list(row) for row in ab.left_sdr.h0_rows]
mutated_h0[0][0] += 1
bad_sdr = replace(
    ab.left_sdr, h0_rows=tuple(tuple(row) for row in mutated_h0)
)
bad_sdr = replace(bad_sdr, sdr_digest=ml._sha256(bad_sdr.canonical_payload))
bad_sdr_cell = reseal(replace(ab, left_sdr=bad_sdr), "cell_digest")
check("E10 a re-sealed altered SDR matrix fails", not bad_sdr_cell.verifies())

row = rows[4]
same_roof = reseal(replace(
    row, right_roof=row.left_roof
), "certificate_digest")
check("E11 reusing one roof for both sections fails", not same_roof.verifies())
wrong_source_change = reseal(replace(
    row, source_change=row.target_change
), "certificate_digest")
check("E12 using the target cell at the source fails",
      not wrong_source_change.verifies())
swapped_composites = reseal(replace(
    row,
    functor_then_change=row.change_then_functor,
    change_then_functor=row.functor_then_change,
), "certificate_digest")
check("E13 swapping the two raw naturality words fails",
      not swapped_composites.verifies())
bad_slot = reseal(replace(row, slot_id=expected_slots[5]), "certificate_digest")
check("E14 substituting a different slot identifier fails", not bad_slot.verifies())
bad_law = reseal(replace(row, naturality_holds=False), "certificate_digest")
check("E15 deleting the naturality law fails", not bad_law.verifies())
bool_law = reseal(replace(row, naturality_holds=1), "certificate_digest")
check("E16 a Boolean/integer law alias fails", not bool_law.verifies())

bad_identity = reseal(replace(
    laws, identity_aa=ab
), "certificate_digest")
check("E17 using eta(A,B) as identity fails", not bad_identity.verifies())
bad_reversal = reseal(replace(
    laws, inverse_ab=ab.comparison_path
), "certificate_digest")
check("E18 omitting formal inversion in reversal fails",
      not bad_reversal.verifies())
mismatched_composite = pr.morse_compose(
    ab.comparison_path, ba.comparison_path
)
bad_cocycle = reseal(replace(
    laws, composite_ab_bc=mismatched_composite
), "certificate_digest")
check("E19 a cocycle with the wrong middle/target choice fails",
      not bad_cocycle.verifies())

truncated = reseal(replace(
    report, naturality_rows=rows[:-1]
), "report_digest")
check("E20 truncating the 63-row panel fails", not truncated.verifies())
duplicated = reseal(replace(
    report, naturality_rows=rows[:-1] + (rows[-2],)
), "report_digest")
check("E21 duplicating one naturality row fails", not duplicated.verifies())
reordered = reseal(replace(
    report, naturality_rows=(rows[1], rows[0], *rows[2:])
), "report_digest")
check("E22 reordering the frozen slot panel fails", not reordered.verifies())
list_alias = reseal(replace(
    report, choice_sections=list(report.choice_sections)
), "report_digest")
check("E23 a tuple/list section-panel alias fails", not list_alias.verifies())

bad_universal = reseal(replace(
    report, finite_panel_is_universal=True
), "report_digest")
check("E24 promoting finite replay to universality fails",
      not bad_universal.verifies())
bad_equal = reseal(replace(
    report, choice_functors_declared_equal=True
), "report_digest")
check("E25 promoting natural isomorphism to functor equality fails",
      not bad_equal.verifies())
bad_unique = reseal(replace(
    report, comparison_unique_claimed=True
), "report_digest")
check("E26 promoting the selected comparison to uniqueness fails",
      not bad_unique.verifies())
bad_contractible = reseal(replace(
    report, target_hom_contractible_claimed=True
), "report_digest")
check("E27 promoting coherence to contractibility fails",
      not bad_contractible.verifies())
bad_selector = reseal(replace(
    report, selector_automorphism_natural_claimed=True
), "report_digest")
check("E28 promoting sections to automorphism-natural selectors fails",
      not bad_selector.verifies())
bad_higher = reseal(replace(
    report, higher_coherence_claimed=True
), "report_digest")
check("E29 promoting the 1-cocycle to higher coherence fails",
      not bad_higher.verifies())

zero_sphere = pr._literal_sphere(zero)
zero_key = (
    pc.ChoiceSection.B.value,
    ml._sphere_literal_digest(zero_sphere),
)
saved_sdr_entry = pc._CHOICE_SDR_CACHE[zero_key]
try:
    pc._CHOICE_SDR_CACHE[zero_key] = (
        zero_sphere,
        pc.ChoiceSection.A,
        zero_sdrs[0],
    )
    cache_rejected = rejects(
        lambda: pc.choice_section_sdr(zero, pc.ChoiceSection.B)
    )
finally:
    pc._CHOICE_SDR_CACHE[zero_key] = saved_sdr_entry
check("E30 a warmed cache that omits section identity fails closed",
      cache_rejected)

generator = representatives[0]
roof_key = (pc.ChoiceSection.B.value, generator.admission_digest)
saved_roof_entry = pc._SECTIONED_ROOF_CACHE[roof_key]
try:
    pc._SECTIONED_ROOF_CACHE[roof_key] = (
        pc.ChoiceSection.A,
        generator,
        pc.build_sectioned_generator_morse_roof(
            pc.ChoiceSection.A, generator
        ),
    )
    roof_cache_rejected = rejects(lambda: pc.build_sectioned_generator_morse_roof(
        pc.ChoiceSection.B, generator
    ))
finally:
    pc._SECTIONED_ROOF_CACHE[roof_key] = saved_roof_entry
check("E31 a warmed roof cache that omits the section fails closed",
      roof_cache_rejected)


class StringAlias(str):
    pass


cell_alias = replace(ab, cell_digest=StringAlias(ab.cell_digest))
check("E32 a warm-cache SHA string subclass fails exactly",
      not cell_alias.verifies())
saved_cell_valid = pc._CHANGE_CELL_VALID_CACHE.pop(ab.cell_digest)
try:
    cold_cell_alias_rejected = not cell_alias.verifies()
finally:
    pc._CHANGE_CELL_VALID_CACHE[ab.cell_digest] = saved_cell_valid
check("E33 the same SHA string subclass fails with a cold cell cache",
      cold_cell_alias_rejected)
check("E34 an unhashable cell digest fails closed",
      not replace(ab, cell_digest=[]).verifies())

roof_alias = replace(
    row.left_roof, roof_digest=StringAlias(row.left_roof.roof_digest)
)
check("E35 a sectioned-roof SHA string subclass fails exactly",
      not roof_alias.verifies())

row_alias = replace(
    row, certificate_digest=StringAlias(row.certificate_digest)
)
saved_row_valid = pc._NATURALITY_VALID_CACHE.pop(row.certificate_digest)
try:
    cold_row_alias_rejected = not row_alias.verifies()
finally:
    pc._NATURALITY_VALID_CACHE[row.certificate_digest] = saved_row_valid
check("E36 a cold-cache naturality SHA string subclass fails exactly",
      cold_row_alias_rejected)

law_alias = replace(
    laws, certificate_digest=StringAlias(laws.certificate_digest)
)
saved_law_valid = pc._COHERENCE_VALID_CACHE.pop(laws.certificate_digest)
try:
    cold_law_alias_rejected = not law_alias.verifies()
finally:
    pc._COHERENCE_VALID_CACHE[laws.certificate_digest] = saved_law_valid
check("E37 a cold-cache coherence SHA string subclass fails exactly",
      cold_law_alias_rejected)

report_alias = replace(report, report_digest=StringAlias(report.report_digest))
saved_report_valid = pc._REPORT_VALID_CACHE.pop(report.report_digest)
try:
    cold_report_alias_rejected = not report_alias.verifies()
finally:
    pc._REPORT_VALID_CACHE[report.report_digest] = saved_report_valid
check("E38 a cold-cache report SHA string subclass fails exactly",
      cold_report_alias_rejected)

inventory_alias = reseal(replace(
    report,
    inventory_digest=StringAlias(report.inventory_digest),
), "report_digest")
check("E39 a cold-cache inventory SHA string subclass fails exactly",
      not inventory_alias.verifies())

original_pins_verify = pc._pins_verify
try:
    pc._pins_verify = lambda _pins: False
    warm_report_rechecks_pins = not report.verifies()
finally:
    pc._pins_verify = original_pins_verify
check("E40 a warm report cache still rechecks live lineage pins",
      warm_report_rechecks_pins and report.verifies())


section("F. Formal promotion and fresh predecessor build")

lean_source = ROOT / "env-lean/EnvLean/ProofRelevantChoiceCoherence.lean"
predecessor_source = ROOT / "env-lean/EnvLean/ProofRelevantLocalizationFunctor.lean"
lean_text = lean_source.read_text()
lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted(
    (ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean")
)

with tempfile.TemporaryDirectory(prefix="work118-lean-") as temporary:
    isolated_root = Path(temporary)
    isolated_module = isolated_root / "EnvLean"
    shutil.copytree(
        ROOT / "env-lean/.lake/build/lib/lean/EnvLean",
        isolated_module,
    )
    predecessor_output = isolated_module / "ProofRelevantLocalizationFunctor.olean"
    output = isolated_module / "ProofRelevantChoiceCoherence.olean"
    predecessor_output.unlink(missing_ok=True)
    output.unlink(missing_ok=True)
    lean_paths = [
        isolated_root,
        lean_root / "lib/lean",
        ROOT / "env-lean/.lake/build/lib/lean",
        *package_paths,
    ]
    common = [
        str(loader),
        "--library-path",
        ":".join((
            str(glibc_root / "lib64"),
            str(glibc_root / "usr/lib64"),
            str(lean_root / "lib/lean"),
        )),
        str(lean_bin / "lean"),
    ]
    environment = {
        **os.environ,
        "PYTHONDONTWRITEBYTECODE": "1",
        "LEAN_PATH": ":".join(str(path) for path in lean_paths),
    }
    predecessor_completed = subprocess.run(
        [*common, "-o", str(predecessor_output), str(predecessor_source)],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    completed = subprocess.run(
        [*common, "-o", str(output), str(lean_source)],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    check("F1 Work117 rebuilds into a fresh isolated predecessor target",
          predecessor_completed.returncode == 0 and predecessor_output.is_file(),
          predecessor_completed.stdout + predecessor_completed.stderr)
    check("F2 Work118 builds against that fresh predecessor target",
          completed.returncode == 0 and output.is_file(),
          completed.stdout + completed.stderr)

check("F3 the explicit component word is formal",
      "noncomputable def choiceChangeHom" in lean_text)
check("F4 the conjugated functor is formal",
      "noncomputable def choiceConjugateFunctor" in lean_text)
check("F5 generator conjugation is proved",
      "theorem choiceConjugateFunctor_on_generator" in lean_text)
check("F6 free-groupoid uniqueness extends the generator proof",
      "Quiver.FreeGroupoid.lift_unique" in lean_text)
check("F7 every-path naturality is proved",
      "theorem choiceChange_naturality" in lean_text)
check("F8 the natural isomorphism is constructed",
      "noncomputable def choiceChangeNatIso" in lean_text)
check("F9 identity is a bundled NatIso equality",
      "theorem choiceChangeNatIso_identity" in lean_text)
check("F10 reversal is a bundled NatIso equality",
      "theorem choiceChangeNatIso_reversal" in lean_text)
check("F11 cocycle is a bundled NatIso equality",
      "theorem choiceChangeNatIso_cocycle" in lean_text)
check("F12 actual categorical pi0 is choice-independent",
      "theorem literalFunctorPi0_choice_independent" in lean_text)
check("F13 no sorry remains", "sorry" not in lean_text)
check("F14 no custom axiom is introduced", "\naxiom " not in lean_text)
check("F15 no unsafe declaration is introduced", "unsafe " not in lean_text)
check("F16 production matches its external commitment",
      hashlib.sha256((
          ROOT / "apoly/proof_relevant_choice_coherence.py"
      ).read_bytes()).hexdigest() == WORK118_SOURCE_SHA256)
check("F17 Lean matches its external commitment",
      hashlib.sha256(lean_source.read_bytes()).hexdigest() == WORK118_LEAN_SHA256)


print(
    "\nDigests: "
    f"identity={laws.identity_aa.cell_digest} "
    f"naturality={rows[0].certificate_digest} "
    f"coherence={laws.certificate_digest} "
    f"report={report.report_digest}",
    flush=True,
)
print(f"Experiment 133 complete: {PASS} PASS, 0 FAIL", flush=True)
