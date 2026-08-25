#!/usr/bin/env python3
"""Work-117 gate for the proof-relevant localization functor."""

from __future__ import annotations

import os
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
if len(sys.argv) != 1:
    raise SystemExit("exp132 accepts no arguments")

try:
    import sympy as sp  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP132_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP132_REEXEC"] = "1"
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
import subprocess  # noqa: E402
import tempfile  # noqa: E402

from apoly import literal_fibred_disposition as lf  # noqa: E402
from apoly import boundary_fibration as bf  # noqa: E402
from apoly import morse_localization as ml  # noqa: E402
from apoly import proof_relevant_localization as pr  # noqa: E402


WORK117_SOURCE_SHA256 = (
    "8ff62d5da413db91187e27811300e752d513969e4c9d20bf8e176cc4da42e3a0"
)
WORK117_LEAN_SHA256 = (
    "3d032108a2361fec1ccaed394900e733e2f393fcebb0aa44808eac7051b185ed"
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
    return replace(value, **{digest_field: pr._sha256(value.canonical_payload)})


print("Experiment 132 -- Work-117 proof-relevant localization", flush=True)

report = pr.build_proof_relevant_localization_report()
representatives = lf.build_representative_steps()
inventory = lf.build_generator_inventory()
roofs = report.generator_roofs
vertical_roof = roofs[0]
nonvertical_roof = roofs[4]


section("A. Exact free-groupoid boundary")

check("A1 the Work117 report replays", report.verifies())
check("A2 the category version is explicit",
      report.identifier == pr.PROOF_RELEVANT_LOCALIZATION_IDENTIFIER)
check("A3 the source presentation is literal v3.1",
      report.presentation_identifier == lf.V31_PRESENTATION_IDENTIFIER)
check("A4 the exact predecessor inventory is pinned",
      report.inventory_digest == inventory.inventory_digest)
check("A5 all predecessor source pins replay", pr._pins_verify(report.source_pins))
check("A6 the universal extension belongs to Lean",
      report.universal_extension_is_formal is True)
check("A7 pi0 equals frozen c belongs to Lean",
      report.exact_pi0_equals_c_is_formal is True)
check("A8 only free-groupoid relations are declared",
      report.only_free_groupoid_relations is True)
check("A9 registered reverse moves remain separate",
      report.registered_reverse_identified_with_formal_inverse is False)
check("A10 no hom-set property is claimed", report.hom_set_property_claimed is False)
check("A11 occurrence-complete fillers remain out of scope",
      report.occurrence_complete_fillers_claimed is False)
check("A12 global coherence remains out of scope",
      report.global_coherence_claimed is False)


section("B. Literal source free groupoid")

forward = pr._seal_literal_path(
    representatives[0].source,
    representatives[0].target,
    (pr.literal_generator(representatives[0]),),
)
formal_back = pr.literal_inverse(forward)
formal_bigon = pr.literal_compose(forward, formal_back)
registered_back = pr._seal_literal_path(
    representatives[1].source,
    representatives[1].target,
    (pr.literal_generator(representatives[1]),),
)
registered_bigon = pr.literal_compose(forward, registered_back)

check("B1 a registered generator is a typed length-one path", forward.verifies()
      and forward.length == forward.reduced_length == 1)
check("B2 its formal inverse reverses exact endpoints", formal_back.verifies()
      and formal_back.source == forward.target
      and formal_back.target == forward.source)
check("B3 generator followed by its formal inverse reduces to identity",
      formal_bigon.verifies() and formal_bigon.reduced_length == 0)
check("B4 the empty word is the exact identity",
      pr.literal_paths_equal(
          formal_bigon, pr.literal_identity(forward.source)))
check("B5 the registered reverse payload is a distinct generator",
      representatives[0].admission_digest != representatives[1].admission_digest)
check("B6 registered forward then registered reverse does not cancel",
      registered_bigon.verifies() and registered_bigon.reduced_length == 2)
check("B7 formal inversion is involutive",
      pr.literal_paths_equal(pr.literal_inverse(formal_back), forward))
check("B8 composition with identity is exact up to free reduction",
      pr.literal_paths_equal(
          pr.literal_compose(pr.literal_identity(forward.source), forward),
          forward,
      ))


section("C. All 21 explicit Morse roofs")

expected_slots = tuple(
    identifier for row in inventory.rows for identifier in row.entry_ids
)
kind_counts = Counter(row.generator.kind for row in roofs)
check("C1 exactly 21 representative roofs are stored", len(roofs) == 21)
check("C2 every representative roof replays", all(row.verifies() for row in roofs))
check("C3 the slot order is the exact inventory order",
      report.covered_slot_ids == expected_slots)
check("C4 the six-family counts are exact",
      tuple(kind_counts[kind] for kind in lf.V31StepKind) == (4, 4, 2, 4, 1, 6))
check("C5 every raw roof has contraction then expansion",
      all(tuple(edge.direction for edge in row.mapped_path.edges) == (
          ml.LocalizedEdgeDirection.CONTRACT,
          ml.LocalizedEdgeDirection.EXPAND,
      ) for row in roofs))
check("C6 every roof has one literal common critical normal",
      all(row.mapped_path.edges[0].target == row.common_normal
          == row.mapped_path.edges[1].source for row in roofs))
check("C7 all four vertical roofs retain two raw edges",
      all(row.mapped_path.length == 2 for row in roofs[:4]))
check("C8 all four vertical roofs reduce to identity after semantic projection",
      all(row.mapped_path.reduced_length == 0 for row in roofs[:4]))
check("C9 all seventeen nonvertical roofs remain reduced two-letter words",
      all(row.mapped_path.reduced_length == 2 for row in roofs[4:]))
check("C10 exact coefficient preservation is stored on every roof",
      all(row.exact_component_key_preserved is True for row in roofs))
check("C11 choices remain inside both contraction terms",
      all(row.mapped_path.edges[0].contraction.choice.certificate_digest
          == row.source_sdr.choice.certificate_digest
          and row.mapped_path.edges[1].contraction.choice.certificate_digest
          == row.target_sdr.choice.certificate_digest for row in roofs))


section("D. Functor laws")

laws = report.functor_laws
check("D1 the law certificate replays", laws.verifies())
check("D2 identities are preserved", laws.preserves_identity is True)
check("D3 composition is preserved", laws.preserves_composition is True)
check("D4 formal inverses are preserved", laws.preserves_inverse is True)
check("D5 mapped composition and composition of maps have one reduced word",
      pr.morse_paths_equal(laws.mapped_composite, laws.composite_of_maps))
check("D6 mapped inverse and inverse mapped path have one reduced word",
      pr.morse_paths_equal(laws.mapped_inverse, laws.inverse_of_map))
check("D7 the mapped literal identity is the Morse identity",
      laws.identity_source.reduced_length == 0)


section("E. Exact component information loss")

loss = report.information_loss
check("E1 the information-loss witness replays", loss.verifies())
check("E2 the two literal classes have one target coefficient key",
      loss.left.image.coefficient_key == loss.common_component_key
      == loss.right.image.coefficient_key)
check("E3 the Work112 separators differ",
      loss.left_separator != loss.right_separator)
check("E4 the component map is not injective",
      loss.component_map_injective is False)
check("E5 the component map is not bijective",
      loss.component_map_bijective is False)
check("E6 no hom-set conclusion is smuggled into the witness",
      loss.categorical_hom_claimed is False)


section("F. Adversarial relation and scope mutations")

bad_endpoint = reseal(replace(
    forward.occurrences[0], source=forward.target
), "occurrence_digest")
check("F1 a re-sealed wrong literal source fails", not bad_endpoint.verifies())
bad_target = reseal(replace(
    forward.occurrences[0], target=forward.source
), "occurrence_digest")
check("F2 a re-sealed wrong literal target fails", not bad_target.verifies())
bad_traversal = replace(forward.occurrences[0], traversal="inverse")
check("F3 an untyped traversal tag fails", not bad_traversal.verifies())
bad_reduction = reseal(replace(
    forward, reduced_occurrences=(), reduced_length=0
), "path_digest")
check("F4 deleting a nontrivial reduced literal word fails",
      not bad_reduction.verifies())
bad_literal_bool = reseal(replace(forward, length=True), "path_digest")
check("F5 a re-sealed Boolean/one literal length alias fails",
      not bad_literal_bool.verifies())
bad_registered_cancel = reseal(replace(
    registered_bigon, reduced_occurrences=(), reduced_length=0
), "path_digest")
check("F6 forcing a registered reverse pair to cancel fails",
      not bad_registered_cancel.verifies())
check("F7 noncomposable literal paths are rejected",
      rejects(lambda: pr.literal_compose(forward, forward)))

bad_morse_reduction = reseal(replace(
    nonvertical_roof.mapped_path, reduced_edges=(), reduced_length=0
), "path_digest")
check("F8 deleting a nontrivial reduced Morse word fails",
      not bad_morse_reduction.verifies())
bad_morse_bool = reseal(replace(
    nonvertical_roof.mapped_path, length=True
), "path_digest")
check("F9 a re-sealed Boolean/one Morse length alias fails",
      not bad_morse_bool.verifies())
check("F10 swapping the two typed roof edges is rejected",
      rejects(lambda: pr._seal_morse_path(
          nonvertical_roof.mapped_path.source,
          nonvertical_roof.mapped_path.target,
          tuple(reversed(nonvertical_roof.mapped_path.edges)),
      )))
bad_common = reseal(replace(
    nonvertical_roof, common_normal=nonvertical_roof.mapped_path.source
), "certificate_digest")
check("F11 replacing the common critical normal fails", not bad_common.verifies())
bad_key_claim = reseal(replace(
    nonvertical_roof, exact_component_key_preserved=False
), "certificate_digest")
check("F12 removing exact key preservation fails", not bad_key_claim.verifies())
bad_loss_injective = reseal(replace(
    loss, component_map_injective=True
), "certificate_digest")
check("F13 an injectivity promotion fails", not bad_loss_injective.verifies())
bad_loss_hom = reseal(replace(
    loss, categorical_hom_claimed=True
), "certificate_digest")
check("F14 a hom-set promotion fails", not bad_loss_hom.verifies())
bad_report_relation = reseal(replace(
    report, only_free_groupoid_relations=False
), "report_digest")
check("F15 removing the relation boundary fails", not bad_report_relation.verifies())
bad_report_reverse = reseal(replace(
    report, registered_reverse_identified_with_formal_inverse=True
), "report_digest")
check("F16 identifying registered reverses with formal inverses fails",
      not bad_report_reverse.verifies())
bad_report_hom = reseal(replace(
    report, hom_set_property_claimed=True
), "report_digest")
check("F17 a report-level hom-set promotion fails", not bad_report_hom.verifies())
bad_report_fillers = reseal(replace(
    report, occurrence_complete_fillers_claimed=True
), "report_digest")
check("F18 a 21-slot filler promotion fails", not bad_report_fillers.verifies())
bad_report_global = reseal(replace(
    report, global_coherence_claimed=True
), "report_digest")
check("F19 a global-coherence promotion fails", not bad_report_global.verifies())
bad_roof_panel = reseal(replace(
    report, generator_roofs=report.generator_roofs[:-1]
), "report_digest")
check("F20 truncating the 21-slot nonvacuity panel fails",
      not bad_roof_panel.verifies())

# The report construction has already warmed every admission cache entry.
# These mutations preserve that key and therefore test the cache-hit boundary
# as well as cold replay.
canonical_step = representatives[0]
bad_step_digest = replace(canonical_step, step_digest="0" * 64)
check("F21 a warmed-cache stale Work112 step digest fails",
      not bad_step_digest.verifies(pr._invariant())
      and not pr._valid_step(bad_step_digest))
check("F22 a stale Work112 wrapper cannot become a literal generator",
      rejects(lambda: pr.literal_generator(bad_step_digest)))

nonempty_source = lf.build_cancellation_witness(1).source
nonempty_occurrence = bf.vertical_neighbors(
    nonempty_source.certified_fibre.current
)[0]
spectrum_step = lf._vertical_step(
    nonempty_source, nonempty_occurrence, inventory
)
active_alias_provisional = replace(
    spectrum_step,
    active_spectrum=(float(spectrum_step.active_spectrum[0]),
                     *spectrum_step.active_spectrum[1:]),
)
active_alias = replace(
    active_alias_provisional,
    step_digest=pr._sha256(active_alias_provisional.canonical_payload),
)
check("F23 a re-sealed warmed-cache H-spectrum numeric alias fails exactly",
      pr._valid_step(spectrum_step)
      and active_alias.verifies(pr._invariant())
      and not pr._valid_step(active_alias))

polygon_step = spectrum_step
polygon_alias_provisional = replace(
    polygon_step,
    polygon_spectrum_value=(float(polygon_step.polygon_spectrum_value[0]),
                            *polygon_step.polygon_spectrum_value[1:]),
)
polygon_alias = replace(
    polygon_alias_provisional,
    step_digest=pr._sha256(polygon_alias_provisional.canonical_payload),
)
check("F24 a re-sealed warmed-cache P-spectrum numeric alias fails exactly",
      polygon_alias.verifies(pr._invariant())
      and not pr._valid_step(polygon_alias))

malformed_kind = replace(canonical_step, kind="vertical")
check("F25 a malformed exact step kind fails closed before key derivation",
      not pr._valid_step(malformed_kind))
unhashable_sdr = replace(vertical_roof.source_sdr, sdr_digest=[])
check("F26 an unhashable SDR digest fails closed before cache access",
      not pr._sdr_valid(unhashable_sdr))
unhashable_edge = replace(
    nonvertical_roof.mapped_path.edges[0], edge_digest=[]
)
check("F27 an unhashable Morse-edge digest fails closed before cache access",
      not pr._edge_valid(unhashable_edge))


section("G. Formal promotion and fresh build")

lean_source = ROOT / "env-lean/EnvLean/ProofRelevantLocalizationFunctor.lean"
lean_text = lean_source.read_text()
lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted(
    (ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean")
)
lean_paths = [
    lean_root / "lib/lean",
    ROOT / "env-lean/.lake/build/lib/lean",
    *package_paths,
]

with tempfile.TemporaryDirectory(prefix="work117-lean-") as temporary:
    output = Path(temporary) / "ProofRelevantLocalizationFunctor.olean"
    completed = subprocess.run(
        [
            str(loader),
            "--library-path",
            ":".join((
                str(glibc_root / "lib64"),
                str(glibc_root / "usr/lib64"),
                str(lean_root / "lib/lean"),
            )),
            str(lean_bin / "lean"),
            "-o",
            str(output),
            str(lean_source),
        ],
        cwd=ROOT,
        env={
            **os.environ,
            "PYTHONDONTWRITEBYTECODE": "1",
            "LEAN_PATH": ":".join(str(path) for path in lean_paths),
        },
        text=True,
        capture_output=True,
        check=False,
    )
    check("G1 the focused Lean module builds into a fresh absent target",
          completed.returncode == 0 and output.is_file(),
          completed.stdout + completed.stderr)

check("G2 literal arrow refinement is formal",
      "structure LiteralArrowPresentation" in lean_text)
check("G3 both free groupoids are formal",
      "abbrev LiteralPathGroupoid" in lean_text
      and "abbrev MorsePathGroupoid" in lean_text)
check("G4 generator roofs are formal",
      "noncomputable def literalGeneratorMorseRoof" in lean_text)
check("G5 the universal lift is formal",
      "Quiver.FreeGroupoid.lift" in lean_text)
check("G6 the generator equation is formal",
      "theorem literalToMorseFunctor_on_generator" in lean_text)
check("G7 identity, composition, and inverse laws are formal",
      all(name in lean_text for name in (
          "literalToMorseFunctor_map_identity",
          "literalToMorseFunctor_map_composition",
          "literalToMorseFunctor_map_inverse",
      )))
pi0_definition = lean_text.split(
    "noncomputable def literalFunctorPi0", 1
)[1].split("/-- On an object representative", 1)[0]
check("G8 pi0 is induced by the actual categorical functor",
      ".mapConnectedComponents" in pi0_definition
      and "literalToMorseFunctor" in pi0_definition
      and "literalCategoricalComponentEquiv" in pi0_definition
      and "morseCategoricalComponentEquiv" in pi0_definition)
check("G9 the categorical pi0 square and pi0 equals c are theorems",
      "theorem literalFunctorPi0_eq_objectAssignment" in lean_text
      and "theorem literalFunctorPi0_eq_c" in lean_text)
check("G10 noninjectivity is formal",
      "theorem literalFunctorPi0_not_injective" in lean_text)
check("G11 component essential injectivity is formally refuted",
      "literalFunctor_not_component_essentially_injective" in lean_text)
check("G12 component equivalence is formally refuted",
      "literalFunctor_not_component_equivalence" in lean_text)
check("G13 no sorry remains", "sorry" not in lean_text)
check("G14 no custom axiom is introduced", "\naxiom " not in lean_text)
check("G15 no unsafe declaration is introduced", "unsafe " not in lean_text)
check("G16 production matches its external commitment",
      hashlib.sha256((ROOT / "apoly/proof_relevant_localization.py").read_bytes()).hexdigest()
      == WORK117_SOURCE_SHA256)
check("G17 Lean matches its external commitment",
      hashlib.sha256(lean_source.read_bytes()).hexdigest() == WORK117_LEAN_SHA256)


print(
    "\nDigests: "
    f"laws={laws.certificate_digest} "
    f"loss={loss.certificate_digest} "
    f"report={report.report_digest}",
    flush=True,
)
print(f"Experiment 132 complete: {PASS} PASS, 0 FAIL", flush=True)
