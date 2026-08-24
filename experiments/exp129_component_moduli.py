#!/usr/bin/env python3
"""Work-114 gate for the literal/Morse component comparison and moduli."""

from __future__ import annotations

import os
from pathlib import Path
import sys


ROOT = Path(sys.argv[0]).resolve().parents[1]
if len(sys.argv) != 1:
    raise SystemExit("exp129 accepts no arguments")

try:
    import sympy as sp
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP129_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP129_REEXEC"] = "1"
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
            str(Path(sys.argv[0]).resolve()),
        ),
        environment,
    )

sys.path.insert(0, str(ROOT))

from dataclasses import replace  # noqa: E402
from itertools import combinations  # noqa: E402
import hashlib  # noqa: E402
import subprocess  # noqa: E402

from apoly import arithmetic_macroball as am  # noqa: E402
from apoly import component_moduli as cm  # noqa: E402
from apoly import kernel_falsifier as kf  # noqa: E402
from apoly import literal_fibred_disposition as lf  # noqa: E402
from apoly import morse_localization as ml  # noqa: E402


# Filled after production and Lean sources are finalized.
WORK114_SOURCE_SHA256 = (
    "9096a8634890bad4b9ae64edc1c28dc10f509ff2684eaf7a200aad1fdee25e4d"
)
WORK114_LEAN_SHA256 = (
    "bdfce6d8cd239ef478bc9b8d5a71191e0a3d7cc752bc764c40e30d3198211dba"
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
    return replace(value, **{digest_field: cm._sha256(value.canonical_payload)})


print("Experiment 129 -- Work-114 component moduli", flush=True)

report = cm.build_component_moduli_report()
literal = cm._literal_report()
morse = cm._morse_report()


section("A. Exact quotient-set theorem boundary")

check("A1 the Work114 report replays", report.verifies())
check("A2 the comparison identifier is versioned",
      report.identifier == cm.COMPONENT_MODULI_IDENTIFIER)
check("A3 the literal presentation is exact selected v3.1",
      report.literal_presentation_digest == lf.V31_PRESENTATION_DIGEST)
check("A4 the target is exact generated Morse localization",
      report.morse_presentation_identifier == ml.MORSE_LOCALIZATION_IDENTIFIER)
check("A5 the map is explicitly a pi0 map", report.domain.startswith("pi0"))
check("A6 the triangle factors through im(Phi)", "im(Phi)" in report.intermediate)
check("A7 well-definedness is asserted", report.comparison_well_defined is True)
check("A8 component surjectivity is asserted",
      report.comparison_surjective_on_components is True)
check("A9 injectivity is refuted", report.comparison_injective is False)
check("A10 the exact kernel rule names literal Phi",
      "literalComponentPhi" in report.fibre_rule)
check("A11 four predecessor sources are pinned", len(report.source_pins) == 4)
check("A12 all predecessor pins replay", cm._pins_verify(report.source_pins))
check("A13 exactly ten nonclaims remain", len(report.nonclaims) == 10)
check("A14 no functor is claimed", "not a functor" in report.nonclaims[0])
check("A15 no path-level conclusion is claimed", "hom-set" in report.nonclaims[8])


section("B. Literal representatives and component preimages")

check("B1 three distinct realized components have preimages",
      len(report.preimage_panel) == 3)
check("B2 every preimage certificate replays",
      all(row.verifies() for row in report.preimage_panel))
check("B3 every preimage is canonical certified geometry",
      all(row.literal_preimage == lf.certified_object(row.realization.source.sphere)
          for row in report.preimage_panel))
check("B4 representative and target keys agree",
      all(row.image.coefficient_key == row.localized_target.weight_key
          for row in report.preimage_panel))
check("B5 every preimage covers original and normal component kinds",
      all(row.covers_original_kind and row.covers_normal_kind
          for row in report.preimage_panel))
check("B6 the three audited target keys are distinct",
      len({row.image.coefficient_key for row in report.preimage_panel}) == 3)
check("B7 semantic projection is literal",
      all(row.image.component_realization.source.sphere
          == row.literal_preimage.semantic_macroball.rebuild().semantic
          for row in report.preimage_panel))
check("B8 transferred weights equal literal Phi",
      all(row.image.phi_srepr
          == row.image.component_realization.transferred_weight_srepr
          for row in report.preimage_panel))
check("B9 normals are algebraic target objects",
      all(row.localized_target.kind is ml.LocalizedObjectKind.CRITICAL_NORMAL
          for row in report.preimage_panel))
check("B10 surjectivity is component-level rather than arbitrary-normal geometry",
      "literal v3.1" in report.nonclaims[1]
      and report.comparison_surjective_on_components is True)


section("C. Exact v3.1 well-definedness")

steps = lf.build_representative_steps()
check("C1 all 21 registered slots have representatives", len(steps) == 21)
check("C2 every admitted representative preserves the component key",
      all(cm.v31_step_preserves_component_key(step) for step in steps))
check("C3 every representative preserves literal Phi",
      all(step.source.phi_srepr == step.target.phi_srepr for step in steps))
check("C4 every representative preserves the shifted long-active spectrum",
      all(cm.long_active_occurrence_spectrum(step.source)
          == cm.long_active_occurrence_spectrum(step.target) for step in steps))
check("C5 all six typed families occur",
      {step.kind for step in steps} == set(lf.V31StepKind))
check("C6 the inventory digest is the frozen Work112 invariant input",
      literal.invariant.certificate_digest == cm.WORK112_INVARIANT_DIGEST)
check("C7 component keys are tables, not parsed polynomial strings",
      all(type(cm.literal_component_key(step.source)) is tuple for step in steps))
check("C8 malformed nonsteps fail closed",
      cm.v31_step_preserves_component_key(object()) is False)


section("D. Every-realized-fibre stabilization")

every = report.every_realized_fibre
check("D1 the aggregate every-fibre certificate replays", every.verifies(report.formal_seam))
check("D2 the quantifier is every realized Phi fibre",
      every.all_realized_phi_fibres is True)
check("D3 each fibre has a Nat injection",
      every.nat_injection_in_each_fibre is True)
check("D4 no finite-panel extrapolation is claimed",
      every.finite_panel_is_universal_proof is False)
check("D5 the panel has six coordinates", len(every.panel_coordinates) == 6)
check("D6 every stabilization member replays",
      all(row.verifies() for row in every.panel))
check("D7 three distinct coefficient fibres are audited",
      len({row.image.coefficient_key for row in every.panel}) == 3)
check("D8 every stabilized bag differs from its canonical base by two",
      all(len(row.stabilized_occurrence_bag)
          == len(row.canonical_occurrence_bag) + 2 for row in every.panel))
check("D9 every stabilization leaves the coefficient key unchanged",
      all(row.image.coefficient_key
          == row.realization.target.coefficient_table.entries for row in every.panel))
check("D10 every stabilization leaves Phi unchanged",
      all(row.image.phi_srepr == row.realization.transferred_weight_srepr
          for row in every.panel))
check("D11 the exact separator formula replays",
      all(row.stabilized_long_active_spectrum
          == tuple(sorted(row.base_long_active_spectrum
                          + (row.degree, row.degree))) for row in every.panel))
grouped = {
    index: tuple(row for (candidate, _), row in zip(every.panel_coordinates, every.panel)
                 if candidate == index)
    for index in (0, 1, 2)
}
check("D12 each audited fibre contains two separated members",
      all(cm.stabilizations_are_literal_separated(*rows)
          for rows in grouped.values()))
check("D13 separation is literal while target keys coincide",
      all(rows[0].image.coefficient_key == rows[1].image.coefficient_key
          and rows[0].stabilized_long_active_spectrum
          != rows[1].stabilized_long_active_spectrum
          for rows in grouped.values()))
check("D14 the constructor materializes only finite requested members",
      "one finite member" in every.index_domain)
check("D15 multiset cancellation is formally named",
      "stabilizedValenceSpectrum_injective" in report.formal_seam.theorem_names)


section("E. Zero-fibre specialization")

zero = report.zero_fibre
check("E1 the zero-fibre certificate replays", zero.verifies())
check("E2 its finite audit degrees are exact", zero.finite_panel_degrees == (0, 1, 5))
check("E3 all members have empty Work86 key",
      all(row.image.coefficient_key == () for row in zero.finite_panel))
check("E4 all members have exact zero Phi",
      all(row.image.phi_srepr == "Integer(0)" for row in zero.finite_panel))
check("E5 every member is literally the Work112 cancellation object",
      all(row.literal == lf.build_cancellation_witness(degree).source
          for degree, row in zip(zero.finite_panel_degrees, zero.finite_panel)))
check("E6 the panel is pairwise literal-separated",
      all(cm.stabilizations_are_literal_separated(left, right)
          for left, right in combinations(zero.finite_panel, 2)))
check("E7 the inherited component injection is pinned",
      zero.component_injection_digest == cm.WORK112_COMPONENT_INJECTION_DIGEST)
check("E8 Nat injection is retained", zero.nat_injection is True)
check("E9 exact countability is not claimed", zero.exactly_countable_claimed is False)
check("E10 no infinite collection is materialized",
      zero.materialized_infinite_family is False)


section("F. Fail-closed mutations")

sample = every.panel[0]
check("F1 Boolean degrees are rejected",
      rejects(lambda: cm.build_realized_fibre_stabilization(sample.realization, True)))
check("F2 negative degrees are rejected",
      rejects(lambda: cm.build_realized_fibre_stabilization(sample.realization, -1)))
bad_degree = reseal(replace(sample, degree=True), "certificate_digest")
check("F3 a resealed Boolean degree fails", not bad_degree.verifies())
bad_key = reseal(replace(
    sample.image, coefficient_key=(((0,), 1),)
), "certificate_digest")
check("F4 a forged image key fails", not bad_key.verifies())
bad_phi = reseal(replace(
    sample.image, phi_srepr="Integer(7)"
), "certificate_digest")
check("F5 a forged image Phi fails", not bad_phi.verifies())
bad_spectrum = reseal(replace(
    sample, stabilized_long_active_spectrum=sample.base_long_active_spectrum
), "certificate_digest")
check("F6 a forged separator formula fails", not bad_spectrum.verifies())
bad_component = reseal(replace(
    sample, same_morse_component_by_weight_key=False
), "certificate_digest")
check("F7 a false target-component verdict fails", not bad_component.verifies())
bad_bag = reseal(replace(
    sample, stabilized_occurrence_bag=sample.canonical_occurrence_bag
), "certificate_digest")
check("F8 removal of the opposite pair fails", not bad_bag.verifies())
bad_preimage = reseal(replace(
    report.preimage_panel[0], covers_normal_kind=False
), "certificate_digest")
check("F9 a missing normal-kind coverage claim fails", not bad_preimage.verifies())
bad_every = reseal(replace(
    every, finite_panel_is_universal_proof=True
), "certificate_digest")
check("F10 finite-panel universal promotion fails", not bad_every.verifies(report.formal_seam))
bad_all = reseal(replace(
    every, all_realized_phi_fibres=False
), "certificate_digest")
check("F11 weakening the every-fibre quantifier fails", not bad_all.verifies(report.formal_seam))
bad_nat = reseal(replace(
    every, nat_injection_in_each_fibre=False
), "certificate_digest")
check("F12 removal of the Nat injection fails", not bad_nat.verifies(report.formal_seam))
bad_coordinates = reseal(replace(
    every, panel_coordinates=every.panel_coordinates[:-1]
), "certificate_digest")
check("F13 truncated panel coordinates fail", not bad_coordinates.verifies(report.formal_seam))
bad_zero_exact = reseal(replace(
    zero, exactly_countable_claimed=True
), "certificate_digest")
check("F14 an exact-countability promotion fails", not bad_zero_exact.verifies())
bad_zero_materialized = reseal(replace(
    zero, materialized_infinite_family=True
), "certificate_digest")
check("F15 an infinite-materialization claim fails", not bad_zero_materialized.verifies())
bad_seam = reseal(replace(
    report.formal_seam, executable_objects_are_lean_terms=True
), "certificate_digest")
check("F16 a cross-language definitional-equality claim fails", not bad_seam.verifies())
bad_map = reseal(replace(
    report, map_definition="common scalar evaluator"
), "report_digest")
check("F17 replacing the quotient map by a scalar slogan fails", not bad_map.verifies())
bad_injective = reseal(replace(
    report, comparison_injective=True
), "report_digest")
check("F18 an injectivity promotion fails", not bad_injective.verifies())
bad_surjective = reseal(replace(
    report, comparison_surjective_on_components=False
), "report_digest")
check("F19 removal of component surjectivity fails", not bad_surjective.verifies())
bad_nonclaims = reseal(replace(
    report, nonclaims=report.nonclaims[:-1]
), "report_digest")
check("F20 removal of one retained boundary fails", not bad_nonclaims.verifies())

# Frozen dataclasses use Python's ordinary numeric equality: ``False == 0``
# and ``True == 1``.  These controls first warm the valid call and then use
# *unsealed* equality/hash aliases, so a value-keyed verifier cache would
# incorrectly return the valid result without inspecting the mutation.
assert report.formal_seam.verifies()
alias_seam = replace(
    report.formal_seam, executable_objects_are_lean_terms=0
)
check("F21 a warm-cache Boolean/zero seam alias fails",
      alias_seam == report.formal_seam and not alias_seam.verifies())

unit_degree_sample = next(row for row in every.panel if row.degree == 1)
assert unit_degree_sample.verifies()
alias_degree = replace(unit_degree_sample, degree=True)
check("F22 a warm-cache one/Boolean degree alias fails",
      alias_degree == unit_degree_sample and not alias_degree.verifies())

good_sdr = unit_degree_sample.realization
assert cm._sdr_valid(good_sdr)
alias_sdr = replace(good_sdr, transferred_cycle=(True,))
check("F23 a warm-cache SDR integer/Boolean alias fails",
      alias_sdr == good_sdr
      and not alias_sdr.verifies()
      and not cm._sdr_valid(alias_sdr))
check("F24 image and preimage builders reject the malformed SDR",
      rejects(lambda: cm.build_literal_morse_image(
          unit_degree_sample.literal, alias_sdr))
      and rejects(lambda: cm.build_morse_component_preimage(alias_sdr)))

good_literal = unit_degree_sample.literal
assert cm._literal_valid(good_literal)
positive_index = next(
    index for index, (sign, _) in enumerate(good_literal.occurrence_tokens)
    if type(sign) is int and sign == 1
)
alias_tokens = list(good_literal.occurrence_tokens)
_, positive_atoms = alias_tokens[positive_index]
alias_tokens[positive_index] = (True, positive_atoms)
alias_tokens = tuple(alias_tokens)
alias_literal = replace(good_literal, occurrence_tokens=alias_tokens)
check("F25 a warm-cache stale literal token alias fails",
      alias_literal == good_literal
      and not alias_literal.verifies()
      and not cm._literal_valid(alias_literal))

resealed_alias_literal = replace(
    alias_literal,
    object_digest=kf._sha256(alias_literal.canonical_payload),
)
check("F26 exact rebuilding rejects a re-sealed Boolean literal token",
      resealed_alias_literal.verifies()
      and not cm._literal_valid(resealed_alias_literal))
check("F27 the component-key constructor rejects the malformed literal",
      rejects(lambda: cm.literal_component_key(resealed_alias_literal)))
check("F28 the image builder rejects the malformed literal",
      rejects(lambda: cm.build_literal_morse_image(
          resealed_alias_literal, good_sdr)))


section("G. Formal bridge and source commitments")

lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
dynamic_loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
lean_paths = [
    lean_root / "lib/lean",
    ROOT / "env-lean/.lake/build/lib/lean",
    *sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean")),
]
lean_source = ROOT / "env-lean/EnvLean/ComponentModuliComparison.lean"
lean_command = [
    str(dynamic_loader),
    "--library-path",
    ":".join((
        str(glibc_root / "lib64"),
        str(glibc_root / "usr/lib64"),
        str(lean_root / "lib/lean"),
    )),
    str(lean_bin / "lean"),
    str(lean_source),
]
lean = subprocess.run(
    lean_command,
    cwd=ROOT,
    env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1",
         "LEAN_PATH": ":".join(str(path) for path in lean_paths)},
    text=True,
    capture_output=True,
    check=False,
)
check("G1 the focused Lean module compiles", lean.returncode == 0,
      lean.stdout + lean.stderr)
lean_text = lean_source.read_text()
check("G2 the domain mismatch is an explicit bridge",
      "structure LiteralSemanticPresentation" in lean_text)
check("G3 literal Phi is a genuine quotient lift",
      "noncomputable def literalComponentPhi" in lean_text
      and "Quotient.lift" in lean_text)
check("G4 component surjectivity is formal",
      "theorem literalToMorseComponent_surjective" in lean_text)
check("G5 the exact kernel pair is formal",
      "theorem literalToMorseComponent_eq_iff_phi_eq" in lean_text)
check("G6 the sigma residual decomposition is formal",
      "literalComponentsEquivSigmaPhiResidualModuli" in lean_text)
check("G7 the section is explicitly noncomputable",
      "noncomputable def literalToMorseComponentSection" in lean_text)
check("G8 injectivity iff residual subsingletons is formal",
      "literalToMorseComponent_injective_iff_residual_subsingleton" in lean_text)
check("G9 uniform stabilization is supplied data",
      "structure UniformResidualStabilization" in lean_text)
check("G10 fixed-base multiset cancellation is formal",
      "theorem stabilizedValenceSpectrum_injective" in lean_text)
check("G11 every realized residual fibre gets a formal embedding",
      "noncomputable def everyPhiResidualFibreEmbedding" in lean_text)
check("G12 every Morse comparison fibre gets a formal embedding",
      "noncomputable def everyMorseComparisonFibreEmbedding" in lean_text)
check("G13 uniform stabilization formally refutes injectivity",
      "literalToMorseComponent_not_injective_of_uniform_stabilization" in lean_text)
check("G14 no sorry remains", "sorry" not in lean_text)
check("G15 production matches its external commitment",
      hashlib.sha256((ROOT / "apoly/component_moduli.py").read_bytes()).hexdigest()
      == WORK114_SOURCE_SHA256)
check("G16 Lean matches its external commitment",
      hashlib.sha256(lean_source.read_bytes()).hexdigest() == WORK114_LEAN_SHA256)


print(
    "\nDigests: "
    f"seam={report.formal_seam.certificate_digest} "
    f"every={every.certificate_digest} "
    f"zero={zero.certificate_digest} "
    f"report={report.report_digest}",
    flush=True,
)
print(f"Experiment 129 complete: {PASS} PASS, 0 FAIL", flush=True)
