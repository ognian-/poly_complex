#!/usr/bin/env python3
"""Work-119 release gate for choice-free normal-coordinate localization."""

from __future__ import annotations

import os
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
if len(sys.argv) != 1:
    raise SystemExit("exp134 accepts no arguments")

try:
    import sympy as sp  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP134_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP134_REEXEC"] = "1"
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

from apoly import choice_free_localization as cf  # noqa: E402
from apoly import literal_fibred_disposition as lf  # noqa: E402
from apoly import proof_relevant_choice_coherence as pc  # noqa: E402
from apoly import proof_relevant_localization as pr  # noqa: E402


WORK119_SOURCE_SHA256 = (
    "916620f8fb35f1532b13999128f6acb9fc84287874645d00a84185bb9a5887dc"
)
WORK119_LEAN_SHA256 = (
    "5f366e348fa5214fd0ad47f284707be5a4b499880261145d85425695ef008a0e"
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
    return replace(value, **{digest_field: cf._sha256(value.canonical_payload)})


print("Experiment 134 -- Work-119 choice-free localization", flush=True)

report = cf.build_choice_free_localization_report()
inventory = lf.build_generator_inventory()
slots = cf._slot_representatives()
expected_slot_ids = tuple(slot for slot, _ in slots)
normal_rows = report.normal_rows
theta_rows = report.theta_rows
diagram = report.finite_diagram
parallel_rows = report.parallel_rows


section("A. Exact report and scope boundary")

check("A1 the Work119 report replays", report.verifies())
check("A2 the release identifier is explicit",
      report.identifier == cf.CHOICE_FREE_LOCALIZATION_IDENTIFIER)
check("A3 Work118 is the exact predecessor",
      report.predecessor_identifier
      == pc.PROOF_RELEVANT_CHOICE_COHERENCE_IDENTIFIER)
check("A4 all Work119 source pins replay", cf._pins_verify(report.source_pins))
check("A5 all Work118 and Work117 lineage pins replay",
      pc._pins_verify(pc.FROZEN_SOURCE_PINS)
      and pr._pins_verify(pr.FROZEN_SOURCE_PINS))
check("A6 the inventory commitment and slot order are exact",
      report.inventory_digest == inventory.inventory_digest
      and report.covered_slot_ids == expected_slot_ids)
check("A7 the three finite panels have exact cardinalities",
      (len(normal_rows), len(theta_rows), len(parallel_rows)) == (21, 63, 7))
check("A8 the normal functor and discrete factorization are formal",
      report.formal_normal_coordinate_functor is True
      and report.formal_discrete_factorization is True)
check("A9 theta and eta factorization are formal",
      report.formal_selected_natural_isomorphism is True
      and report.formal_eta_factorization is True)
check("A10 the codiscrete diagram and constant trivialization are formal",
      report.formal_codiscrete_choice_diagram is True
      and report.formal_constant_trivialization is True)
check("A11 arbitrary parallel-path image equality is formal",
      report.formal_parallel_path_image_equality is True)
check("A12 the actual pi0 comparison and consequences are formal",
      report.formal_pi0_eq_c is True
      and report.formal_pi0_surjective is True
      and report.formal_pi0_not_injective is True
      and report.formal_pi0_not_bijective is True)
check("A13 finite parallel evidence is not promoted to universality",
      report.finite_parallel_panel_is_universal is False)
check("A14 distinct sampled words are not promoted to formal nonfaithfulness",
      report.finite_distinct_words_promoted_to_formal_nonfaithfulness is False)
check("A15 source paths and target homs are not collapsed",
      report.source_paths_declared_equal is False
      and report.target_homs_declared_subsingleton is False)
check("A16 selected functors and the trivialization are not declared unique",
      report.selected_functors_declared_equal is False
      and report.unique_trivialization_claimed is False)
check("A17 selector, cross-family, relation-cell, and higher claims stay false",
      report.automorphism_natural_selector_claimed is False
      and report.different_choice_families_compared is False
      and report.relation_cells_attached is False
      and report.higher_coherence_claimed is False)


section("B. All 21 normal-coordinate generator rows")

check("B1 exactly 21 normal rows replay",
      len(normal_rows) == 21 and all(row.verifies() for row in normal_rows))
check("B2 the normal rows retain the frozen slot order",
      tuple(row.slot_id for row in normal_rows) == expected_slot_ids)
check("B3 each row retains its exact frozen generator",
      tuple(row.generator for row in normal_rows)
      == tuple(generator for _, generator in slots))
check("B4 every normal image is an identity word",
      all(row.normal_path.length == row.normal_path.reduced_length == 0
          for row in normal_rows))
check("B5 every identity has the stored common normal at both endpoints",
      all(row.normal_path.source == row.common_normal
          and row.normal_path.target == row.common_normal
          for row in normal_rows))
check("B6 exact coefficient preservation is stored with exact booleans",
      all(row.exact_coefficient_preserved is True for row in normal_rows))
check("B7 section independence is stored with exact booleans",
      all(row.section_independent is True for row in normal_rows))
check("B8 replay directly confirms each component key",
      all(pr._step_preserves_component_key(row.generator)
          for row in normal_rows))
check("B9 vertical and all horizontal generator kinds occur",
      {row.generator.kind for row in normal_rows} == set(lf.V31StepKind))


section("C. All 63 selected theta-factorization rows")

theta_counts = Counter(row.section for row in theta_rows)
check("C1 all 63 theta rows replay",
      len(theta_rows) == 63 and all(row.verifies() for row in theta_rows))
check("C2 every exact section occurs in 21 rows",
      tuple(theta_counts[section_] for section_ in pc.CHOICE_SECTIONS)
      == (21, 21, 21))
check("C3 each section panel retains the frozen slot order",
      all(tuple(row.slot_id for row in theta_rows[offset:offset + 21])
          == expected_slot_ids for offset in (0, 21, 42)))
check("C4 each row embeds its corresponding normal certificate",
      all(row.normal_coordinate == normal_rows[index % 21]
          for index, row in enumerate(theta_rows)))
check("C5 each row embeds an exact sectioned roof",
      all(row.selected_roof.section is row.section for row in theta_rows))
check("C6 theta has one contraction at source and target",
      all(row.source_theta.length == row.target_theta.length == 1
          for row in theta_rows))
check("C7 selected roof followed by target theta has three raw edges",
      all(row.roof_then_target_theta.length == 3 for row in theta_rows))
check("C8 source theta followed by normal identity has one raw edge",
      all(row.source_theta_then_normal.length == 1 for row in theta_rows))
check("C9 both composites have the same reduced free-groupoid word",
      all(pr.morse_paths_equal(
          row.roof_then_target_theta, row.source_theta_then_normal
      ) for row in theta_rows))
check("C10 every stored common reduction is exact",
      all(row.roof_then_target_theta.reduced_edges
          == row.common_reduced_path.reduced_edges
          == row.source_theta_then_normal.reduced_edges
          for row in theta_rows))
check("C11 every factorization law is an exact Boolean",
      all(row.factorization_holds is True for row in theta_rows))


section("D. The finite 3-object choice diagram")

check("D1 the finite choice-diagram certificate replays", diagram.verifies())
check("D2 exactly three theta paths and nine change cells are stored",
      len(diagram.theta_paths) == 3 and len(diagram.change_cells) == 9)
check("D3 all nine ordered eta factorizations hold",
      len(diagram.eta_factorization_holds) == 9
      and all(value is True for value in diagram.eta_factorization_holds))
check("D4 all three identity laws hold",
      len(diagram.identity_holds) == 3
      and all(value is True for value in diagram.identity_holds))
check("D5 all 27 ordered cocycle laws hold",
      len(diagram.cocycle_holds) == 27
      and all(value is True for value in diagram.cocycle_holds))
check("D6 all nine trivialization-naturality laws hold",
      len(diagram.trivialization_naturality_holds) == 9
      and all(value is True
              for value in diagram.trivialization_naturality_holds))
check("D7 all three theta paths land at one normal object",
      all(path.target == diagram.common_normal for path in diagram.theta_paths))
check("D8 the constant diagram has no preferred base section",
      diagram.constant_diagram_uses_base_section is False)


section("E. Seven distinct parallel words with equal selected images")

check("E1 all seven parallel-image rows replay",
      len(parallel_rows) == 7 and all(row.verifies() for row in parallel_rows))
check("E2 the seven registered reverse pairs are exact",
      tuple((row.forward_slot_id, row.registered_reverse_slot_id)
            for row in parallel_rows)
      == tuple((left, right) for left, _, right, _
               in cf._registered_reverse_pairs()))
check("E3 every source pair has literally common endpoints",
      all(row.forward_path.source == row.formal_inverse_reverse_path.source
          and row.forward_path.target == row.formal_inverse_reverse_path.target
          for row in parallel_rows))
check("E4 every source pair remains freely distinct",
      all(row.source_reduced_words_distinct is True
          and not pr.literal_paths_equal(
              row.forward_path, row.formal_inverse_reverse_path
          ) for row in parallel_rows))
check("E5 every row stores three forward and three reverse images",
      all(len(row.forward_images) == len(row.reverse_images) == 3
          for row in parallel_rows))
check("E6 all 21 selected image equalities hold",
      all(row.image_equalities == (True, True, True)
          for row in parallel_rows))
check("E7 equal images are checked by free reduction",
      all(pr.morse_paths_equal(left, right)
          for row in parallel_rows
          for left, right in zip(row.forward_images, row.reverse_images)))


section("F. Adversarial dataclass, cache, pin, and scope mutations")

normal = normal_rows[4]
different_normal = next(
    row.common_normal for row in normal_rows
    if row.common_normal != normal.common_normal
)
check("F1 an untyped normal slot alias fails",
      not replace(normal, slot_id=object()).verifies())
check("F2 substituting another normal generator fails",
      not replace(normal, generator=normal_rows[5].generator).verifies())
check("F3 substituting another common normal fails",
      not replace(normal, common_normal=different_normal).verifies())
check("F4 deleting exact coefficient preservation fails",
      not reseal(replace(normal, exact_coefficient_preserved=False),
                 "certificate_digest").verifies())
check("F5 a Boolean/integer section-independence alias fails",
      not reseal(replace(normal, section_independent=1),
                 "certificate_digest").verifies())

theta = theta_rows[25]
check("F6 an enum/string theta section alias fails",
      not replace(theta, section=theta.section.value).verifies())
check("F7 reusing a different sectioned roof fails",
      not replace(theta, selected_roof=theta_rows[4].selected_roof).verifies())
check("F8 swapping theta composites fails exact replay",
      not replace(
          theta,
          roof_then_target_theta=theta.source_theta_then_normal,
          source_theta_then_normal=theta.roof_then_target_theta,
      ).verifies())
check("F9 deleting the theta factorization law fails",
      not reseal(replace(theta, factorization_holds=False),
                 "certificate_digest").verifies())

check("F10 a list alias for the choice section tuple fails",
      not replace(diagram, sections=list(diagram.sections)).verifies())
check("F11 reordering the nine change cells fails",
      not replace(
          diagram,
          change_cells=(diagram.change_cells[1], diagram.change_cells[0],
                        *diagram.change_cells[2:]),
      ).verifies())
bad_cocycle = (False, *diagram.cocycle_holds[1:])
check("F12 deleting one of 27 cocycle laws fails",
      not reseal(replace(diagram, cocycle_holds=bad_cocycle),
                 "certificate_digest").verifies())
check("F13 introducing a preferred base section fails",
      not reseal(replace(diagram, constant_diagram_uses_base_section=True),
                 "certificate_digest").verifies())

parallel = parallel_rows[0]
check("F14 deleting literal-word distinctness fails",
      not reseal(replace(parallel, source_reduced_words_distinct=False),
                 "certificate_digest").verifies())
check("F15 deleting one selected image equality fails",
      not reseal(replace(parallel, image_equalities=(False, True, True)),
                 "certificate_digest").verifies())
different_image_panel = next(
    row.forward_images for row in parallel_rows
    if row.forward_images != parallel.forward_images
)
check("F16 substituting another reverse-pair image panel fails",
      not replace(
          parallel,
          forward_images=different_image_panel,
      ).verifies())
check("F17 substituting a different reverse-pair slot fails",
      not replace(
          parallel,
          registered_reverse_slot_id=parallel_rows[1].registered_reverse_slot_id,
      ).verifies())

check("F18 truncating the 21-row normal panel fails",
      not reseal(replace(report, normal_rows=normal_rows[:-1]),
                 "report_digest").verifies())
check("F19 reordering the 63-row theta panel fails",
      not replace(
          report,
          theta_rows=(theta_rows[1], theta_rows[0], *theta_rows[2:]),
      ).verifies())
check("F20 duplicating one of seven parallel rows fails",
      not reseal(replace(
          report, parallel_rows=parallel_rows[:-1] + (parallel_rows[-2],)
      ), "report_digest").verifies())
check("F21 deleting a formal theorem flag fails",
      not reseal(replace(report, formal_eta_factorization=False),
                 "report_digest").verifies())
check("F22 promoting finite evidence to universality fails",
      not reseal(replace(report, finite_parallel_panel_is_universal=True),
                 "report_digest").verifies())
check("F23 promoting equal images to equal source paths fails",
      not reseal(replace(report, source_paths_declared_equal=True),
                 "report_digest").verifies())
check("F24 promoting the target to locally subsingleton fails",
      not reseal(replace(report, target_homs_declared_subsingleton=True),
                 "report_digest").verifies())
check("F25 promoting the construction to higher coherence fails",
      not reseal(replace(report, higher_coherence_claimed=True),
                 "report_digest").verifies())

bad_pins = list(report.source_pins)
bad_pins[-1] = (bad_pins[-1][0], "0" * 64)
bad_pins_report = reseal(
    replace(report, source_pins=tuple(bad_pins)), "report_digest"
)
check("F26 a re-sealed false Lean source pin fails",
      not bad_pins_report.verifies())


class StringAlias(str):
    pass


normal_alias = replace(
    normal, certificate_digest=StringAlias(normal.certificate_digest)
)
saved_normal = cf._NORMAL_VALID_CACHE.pop(normal.certificate_digest)
try:
    cold_normal_alias_rejected = not normal_alias.verifies()
finally:
    cf._NORMAL_VALID_CACHE[normal.certificate_digest] = saved_normal
check("F27 a cold-cache normal SHA subclass fails exactly",
      cold_normal_alias_rejected)

parallel_alias = replace(
    parallel, certificate_digest=StringAlias(parallel.certificate_digest)
)
saved_parallel = cf._PARALLEL_VALID_CACHE.pop(parallel.certificate_digest)
try:
    cold_parallel_alias_rejected = not parallel_alias.verifies()
finally:
    cf._PARALLEL_VALID_CACHE[parallel.certificate_digest] = saved_parallel
check("F28 a cold-cache parallel SHA subclass fails exactly",
      cold_parallel_alias_rejected)

report_alias = replace(report, report_digest=StringAlias(report.report_digest))
saved_report = cf._REPORT_VALID_CACHE.pop(report.report_digest)
try:
    cold_report_alias_rejected = not report_alias.verifies()
finally:
    cf._REPORT_VALID_CACHE[report.report_digest] = saved_report
check("F29 a cold-cache report SHA subclass fails exactly",
      cold_report_alias_rejected)
check("F30 an unhashable report digest fails closed",
      not replace(report, report_digest=[]).verifies())

original_pins_verify = cf._pins_verify
try:
    cf._pins_verify = lambda _pins: False
    warm_report_rechecks_pins = not report.verifies()
finally:
    cf._pins_verify = original_pins_verify
check("F31 a warm report cache still rechecks live source pins",
      warm_report_rechecks_pins and report.verifies())

original_read_bytes = Path.read_bytes
try:
    def fail_work119_pin_read(path: Path) -> bytes:
        if path.name == "ChoiceFreeLocalization.lean":
            raise OSError("injected Work119 source-pin read failure")
        return original_read_bytes(path)

    Path.read_bytes = fail_work119_pin_read
    pin_io_failure_rejected = not report.verifies()
finally:
    Path.read_bytes = original_read_bytes
check("F32 a source-pin I/O failure fails closed",
      pin_io_failure_rejected and report.verifies())


class NormalRowImpostor:
    def __init__(self, row):
        self.slot_id = row.slot_id
        self.generator = row.generator
        self.certificate_digest = hashlib.sha256(
            b"work119-normal-row-impostor"
        ).hexdigest()

    def verifies(self) -> bool:
        return True


impostor_report = reseal(
    replace(
        report,
        normal_rows=(NormalRowImpostor(normal_rows[0]), *normal_rows[1:]),
    ),
    "report_digest",
)
check("F33 a cold re-signed non-certificate row fails exact typing",
      not impostor_report.verifies())


section("G. Formal promotion and absent-target lineage rebuild")

work117_source = ROOT / "env-lean/EnvLean/ProofRelevantLocalizationFunctor.lean"
work118_source = ROOT / "env-lean/EnvLean/ProofRelevantChoiceCoherence.lean"
work119_source = ROOT / "env-lean/EnvLean/ChoiceFreeLocalization.lean"
production_source = ROOT / "apoly/choice_free_localization.py"
lean_text = work119_source.read_text()
lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted(
    (ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean")
)

with tempfile.TemporaryDirectory(prefix="work119-lean-") as temporary:
    isolated_root = Path(temporary)
    isolated_module = isolated_root / "EnvLean"
    shutil.copytree(
        ROOT / "env-lean/.lake/build/lib/lean/EnvLean",
        isolated_module,
    )
    sources = (work117_source, work118_source, work119_source)
    outputs = tuple(isolated_module / f"{source.stem}.olean" for source in sources)
    for output in outputs:
        output.unlink(missing_ok=True)
    targets_initially_absent = all(not output.exists() for output in outputs)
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
        "-DwarningAsError=true",
    ]
    environment = {
        **os.environ,
        "PYTHONDONTWRITEBYTECODE": "1",
        "LEAN_PATH": ":".join(str(path) for path in lean_paths),
    }
    completed = tuple(
        subprocess.run(
            [*common, "-o", str(output), str(source)],
            cwd=ROOT,
            env=environment,
            text=True,
            capture_output=True,
            check=False,
        )
        for source, output in zip(sources, outputs)
    )
    check("G1 all three isolated lineage targets begin absent",
          targets_initially_absent)
    check("G2 Work117 rebuilds into its fresh isolated target",
          completed[0].returncode == 0 and outputs[0].is_file(),
          completed[0].stdout + completed[0].stderr)
    check("G3 Work118 rebuilds against fresh Work117",
          completed[1].returncode == 0 and outputs[1].is_file(),
          completed[1].stdout + completed[1].stderr)
    check("G4 Work119 rebuilds against fresh Work117 and Work118",
          completed[2].returncode == 0 and outputs[2].is_file(),
          completed[2].stdout + completed[2].stderr)
    check("G5 the compiled major endpoints contain no sorryAx",
          "sorryAx" not in completed[2].stdout
          and "sorryAx" not in completed[2].stderr)

check("G6 the coefficient spine uses Discrete",
      "Discrete (ImageCoefficient" in lean_text
      and "noncomputable def literalCoefficientFunctor" in lean_text)
check("G7 the section diagram separately uses Codiscrete",
      "noncomputable def choiceLocalizationDiagram" in lean_text
      and "Codiscrete ((sphere : SemanticSphere) → Choice sphere)" in lean_text)
check("G8 N is the direct lift of its named prefunctor",
      "noncomputable def normalCoordinatePrefunctor" in lean_text
      and "noncomputable def normalCoordinateFunctor" in lean_text
      and "Quiver.FreeGroupoid.lift" in lean_text)
check("G9 the direct N equals its Discrete factorization",
      "theorem normalCoordinateFunctor_eq_factorization" in lean_text
      and "literalCoefficientFunctor presentation Choice choiceExists ⋙"
      in lean_text)
check("G10 theta is a bundled natural isomorphism",
      "noncomputable def normalCoordinateNatIso" in lean_text)
check("G11 eta factors through the common normal-coordinate functor",
      "theorem choiceChangeNatIso_eq_normalCoordinate" in lean_text)
check("G12 the codiscrete diagram has a constant natural trivialization",
      "noncomputable def normalCoordinateConstantDiagram" in lean_text
      and "noncomputable def choiceLocalizationTrivialization" in lean_text)
check("G13 arbitrary parallel-path image equality is proved",
      "theorem normalCoordinateFunctor_map_parallel" in lean_text
      and "theorem literalToMorseFunctor_map_parallel" in lean_text)

pi0_start = lean_text.index("noncomputable def normalCoordinateFunctorPi0")
pi0_end = lean_text.index(
    "@[simp] theorem normalCoordinateFunctorPi0_class", pi0_start
)
pi0_definition = lean_text[pi0_start:pi0_end]
check("G14 normal-coordinate pi0 uses actual mapConnectedComponents",
      ".mapConnectedComponents" in pi0_definition)
check("G15 the actual pi0 map is proved equal to c",
      "theorem normalCoordinateFunctorPi0_eq_c" in lean_text)
check("G16 surjective, noninjective, and nonbijective endpoints are formal",
      "theorem normalCoordinateFunctorPi0_surjective" in lean_text
      and "theorem normalCoordinateFunctorPi0_not_injective" in lean_text
      and "theorem normalCoordinateFunctorPi0_not_bijective" in lean_text)
check("G17 no sorry or admit remains",
      "sorry" not in lean_text and "admit" not in lean_text)
check("G18 no unsafe declaration is introduced", "unsafe " not in lean_text)
check("G19 no custom axiom is introduced", "\naxiom " not in lean_text)
check("G20 production matches its external source commitment",
      hashlib.sha256(production_source.read_bytes()).hexdigest()
      == WORK119_SOURCE_SHA256)
check("G21 Lean matches its external source commitment",
      hashlib.sha256(work119_source.read_bytes()).hexdigest()
      == WORK119_LEAN_SHA256)


print(
    "\nDigests: "
    f"normal={normal_rows[0].certificate_digest} "
    f"theta={theta_rows[0].certificate_digest} "
    f"diagram={diagram.certificate_digest} "
    f"parallel={parallel_rows[0].certificate_digest} "
    f"report={report.report_digest}",
    flush=True,
)
print(f"Experiment 134 complete: {PASS} PASS, 0 FAIL", flush=True)
