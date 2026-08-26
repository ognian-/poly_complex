#!/usr/bin/env python3
"""Work-133 release gate for the TV1-G generator/collar screen."""

from __future__ import annotations

from collections import Counter
from dataclasses import replace
import hashlib
import itertools
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[1]
if len(sys.argv) != 1:
    raise SystemExit("exp148 accepts no arguments")

try:
    import sympy as sp
    from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP148_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP148_REEXEC"] = "1"
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    os.execve(
        loader,
        (
            str(loader), "--library-path",
            ":".join((
                str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
                str(scientific_root / "lib"),
            )),
            str(python), str(Path(__file__).resolve()),
        ),
        environment,
    )

sys.path.insert(0, str(ROOT))

from apoly import arithmetic_macroball as am  # noqa: E402
from apoly import face_word_generator_screen as gs  # noqa: E402
from apoly import face_word_reentry as fw  # noqa: E402
from apoly import post_audit4_contracts as pc  # noqa: E402


PYTHON_SHA256 = "4f0bc621503cd9ea76c0565cc4bfccff618a75933a5d541f468d3c68622e80e8"
LEAN_SHA256 = "ab9bd3a5f83f9e8523fd83931b7feb16a0522988a6e254ad5667c4e37e826273"
REPORT_DIGEST = "8e4c97aa9574528eff7c7957b4d8ec3f6705c7be677bab08beffc2f58653e2ef"

python_source = ROOT / "apoly/face_word_generator_screen.py"
lean_source = ROOT / "env-lean/EnvLean/FaceWordGeneratorScreen.lean"

PASS = 0
FAIL = 0
ATTACK_PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}", flush=True)


def check(label: str, condition: bool, detail: object = "") -> None:
    global PASS, FAIL
    if condition:
        PASS += 1
        print(f"  [PASS] {label}", flush=True)
    else:
        FAIL += 1
        print(f"  [FAIL] {label} -- {detail}", flush=True)


def attack(label: str, condition: bool, detail: object = "") -> None:
    global ATTACK_PASS
    check(label, condition, detail)
    if condition:
        ATTACK_PASS += 1


def sealed_report_with(report: gs.Work133FaceWordGeneratorReport,
                       field: str, child: object) -> gs.Work133FaceWordGeneratorReport:
    return gs._seal(replace(report, digest="", **{field: child}))


def independent_vector(source: am.SemanticSphere,
                       target: am.SemanticSphere) -> tuple[int, int, int]:
    difference = fw.group_complete(fw.kappa(target)) - fw.group_complete(fw.kappa(source))
    rows: Counter[str] = Counter()
    for word, coefficient in difference.coefficients:
        token = "".join(
            "0" if label.kind is am.LabelKind.ZERO
            else "1" if label.kind is am.LabelKind.ONE
            else "x"
            for label in word.labels
        )
        rows[token] += coefficient
    if set(rows) - set(gs.FACE_WORD_BASIS):
        raise AssertionError("independent column left the frozen basis")
    return tuple(rows.get(word, 0) for word in gs.FACE_WORD_BASIS)  # type: ignore[return-value]


print("Experiment 148 -- Work-133 face-word generator screen", flush=True)
report = gs.build_face_word_generator_report()

section("A. Release identity and frozen contract")
check("A1 production SHA retained",
      hashlib.sha256(python_source.read_bytes()).hexdigest() == PYTHON_SHA256)
check("A2 formal SHA retained",
      hashlib.sha256(lean_source.read_bytes()).hexdigest() == LEAN_SHA256)
check("A3 exact report digest retained", report.digest == REPORT_DIGEST)
check("A4 aggregate verifier passes", gs.verify_face_word_generator_report(report))
check("A5 complete module self-check passes", gs.self_check())
check("A6 exact 26 ordered child seals retained",
      gs.EXPECTED_CHILD_DIGESTS == (
          report.contract.digest,
          *(row.digest for row in report.candidates),
          *(row.digest for row in report.controls),
          report.lattice.digest, report.paths.digest, report.schema.digest,
          *(row.digest for row in report.local_lifts),
          report.migration.digest,
      ) and len(gs.EXPECTED_CHILD_DIGESTS) == 26)
check("A7 frozen universe, budget, inverse policy, and close conditions are explicit",
      len(report.contract.candidate_generator_identifiers) == 16
      and report.contract.face_word_basis == ("000", "001", "011")
      and "reverse moves are negative coefficients" in report.contract.inverse_policy
      and len(report.contract.close_conditions) == 5
      and not report.contract.mutates_frozen_presentation)

section("B. Independent candidate and control columns")
universe = pc.build_candidate_universe()
independent_candidates = tuple(
    independent_vector(
        pc.tetra_macroball(generator.lower_bits).semantic,
        pc.tetra_macroball(generator.upper_bits).semantic,
    )
    for generator in universe.generators
)
check("B1 all sixteen Work-99 columns independently replay",
      independent_candidates == tuple(row.vector for row in report.candidates))
check("B2 the universe collapses to exactly A and B",
      Counter(independent_candidates) == {(-3, 3, 0): 4, (-1, -1, 2): 12})
check("B3 all sixteen retain independent Work-100 carrier certificates",
      all(row.status is gs.CandidateStatus.GROUND_CARRIER_CERTIFIED
          and len(row.carrier_certificate_digest) == 64
          for row in report.candidates))
steps = gs._control_steps()
independent_controls = tuple(independent_vector(
    step.source.rebuild().semantic, step.target.rebuild().semantic,
) for step in steps)
check("B4 live Z13/Z31/Z22 columns are +2, -2, and zero in [000]",
      independent_controls == ((2, 0, 0), (-2, 0, 0), (0, 0, 0))
      == tuple(row.vector for row in report.controls))
check("B5 every candidate and control column collects to zero",
      all(row.collection_zero for row in (*report.candidates, *report.controls)))

section("C. Exact integer lattice and minimality")
matrix = sp.Matrix(report.lattice.matrix_rows)
target = sp.Matrix(report.lattice.target_vector)
hnf = hermite_normal_form(matrix)
augmented_hnf = hermite_normal_form(matrix.row_join(target))
smith = smith_normal_form(matrix, domain=sp.ZZ)
smith_diagonal = tuple(abs(int(smith[i, i])) for i in range(3))
check("C1 HNF membership independently succeeds",
      hnf == augmented_hnf
      and tuple(tuple(int(hnf[r, c]) for c in range(hnf.cols))
                for r in range(hnf.rows))
      == ((2, 1, 0), (0, 3, 2), (0, 0, 2)))
check("C2 exact Smith diagonal is (1,2,6)", smith_diagonal == (1, 2, 6))
check("C3 A+B is the directed Work-130 target",
      tuple(matrix * sp.Matrix((1, 1, 0, 0, 0))) == (-4, 2, 2)
      == report.lattice.target_vector)
small_solutions = tuple(
    coefficients
    for coefficients in itertools.product(range(-2, 3), repeat=5)
    if sum(abs(value) for value in coefficients) <= 2
    and tuple(matrix * sp.Matrix(coefficients)) == report.lattice.target_vector
)
check("C4 exhaustive l1<=2 screen has the unique type-level witness A+B",
      small_solutions == ((1, 1, 0, 0, 0),))
check("C5 coordinate equations certify minimum l1 two",
      report.lattice.minimum_l1 == 2
      and "2*b=2" in report.lattice.minimum_reason[0]
      and "3*a-b=2" in report.lattice.minimum_reason[1])
check("C6 collared zero-Pachner controls cannot supply [011]",
      all(row.vector[2] == 0 for row in report.controls)
      and report.lattice.target_vector[2] == 2
      and report.lattice.zero_pachner_controls_alone_fail)

section("D. Composable paths and lost path information")
check("D1 two distinct minimum bit paths replay",
      report.paths.state_paths == (
          ((0, 0, 0, 0), (0, 0, 0, 1), (0, 0, 1, 1)),
          ((0, 0, 0, 0), (0, 0, 1, 0), (0, 0, 1, 1)),
      ))
generator_lookup = {row.identifier: row for row in universe.generators}
check("D2 every recorded seam is a literal Work-99 generator",
      all(
          generator_lookup[generator].lower_bits == states[index]
          and generator_lookup[generator].upper_bits == states[index + 1]
          for states, generators in zip(
              report.paths.state_paths, report.paths.generator_paths, strict=True,
          )
          for index, generator in enumerate(generators)
      ) and report.paths.every_path_composable)
check("D3 both path columns sum to the target",
      report.paths.path_sums == ((-4, 2, 2), (-4, 2, 2)))
check("D4 kappa cannot distinguish the intermediate choice",
      report.paths.path_column_vectors[0] == report.paths.path_column_vectors[1]
      and not report.paths.kappa_distinguishes_paths)

section("E. Full-collar arbitrary-context instances")
a_lift, b_lift = report.local_lifts
check("E1 Work-109 Z13 creates the tested degree-three star in context",
      a_lift.changed_vertex == b_lift.changed_vertex == 7
      and a_lift.incident_face_identifiers == b_lift.incident_face_identifiers
      == (0, 10, 11))
check("E2 the complete oriented link/collar is retained",
      a_lift.link_cycle == b_lift.link_cycle == (0, 2, 3)
      and a_lift.collar_edges == b_lift.collar_edges
      == ((0, 2), (2, 3), (3, 0))
      and a_lift.full_collar_replay and b_lift.full_collar_replay)
check("E3 A and B link guards and columns are both realized",
      (a_lift.neighbor_bits, b_lift.neighbor_bits)
      == ((0, 0, 0), (1, 0, 0))
      and (a_lift.kappa_vector, b_lift.kappa_vector)
      == ((-3, 3, 0), (-1, -1, 2)))
check("E4 unchanged complements remain literal across each lift",
      len(a_lift.complement_face_identifiers) == 9
      and len(b_lift.complement_face_identifiers) == 9
      and a_lift.forward_replay and b_lift.forward_replay)
check("E5 canonical carriers, orientation, boundary, and inverse replay",
      a_lift.common_carrier_digest == b_lift.common_carrier_digest
      and all(row.oriented_tetrahedra_equal
              and row.boundary_chain_equal
              and row.inverse_replay
              and len(row.changed_decoration_codes) == 1
              for row in report.local_lifts))
check("E6 an unrelated atom survives outside both patches",
      a_lift.external_atom_retained and b_lift.external_atom_retained)

base = gs._control_steps()[0].target.rebuild()
link, _ = gs._link_cycle(base.semantic, 7)
two_one = gs._relabel(base, link[0], am.AtomicLabel.one(), "two-one/a")
two_one = gs._relabel(two_one, link[1], am.AtomicLabel.one(), "two-one/b")
try:
    gs.instantiate_degree3_relabel(
        two_one, 7, sample_kind=gs.SampleKind.B_ONE_ONE_LINK,
        contextual_source_digest="0" * 64,
        work109_z13_step_digest="0" * 64,
    )
except ValueError:
    rejected_two_one = True
else:
    rejected_two_one = False
check("E7 two-one unshielded link is rejected", rejected_two_one)

context = gs._contextual_macroball()
try:
    gs.instantiate_degree3_relabel(
        context, 0, sample_kind=gs.SampleKind.A_ALL_ZERO_LINK,
        contextual_source_digest=context.canonical_digest(),
        work109_z13_step_digest="0" * 64,
    )
except ValueError:
    rejected_degree_five = True
else:
    rejected_degree_five = False
check("E8 a degree-five vertex cannot impersonate the schema", rejected_degree_five)

section("F. Promotion boundary and mutation attacks")
check("F1 schema-level promotion evidence remains absent",
      report.schema.universal_carrier_theorem is None
      and report.schema.independent_promotion_review is None
      and report.schema.promoted_presentation_identifier is None)
check("F2 dependency audit changes no frozen verdict or presentation",
      report.migration.historical_results_remain_scoped
      and report.migration.k0_already_connected_in_v2
      and not report.migration.work97_frozen_status_changed
      and not report.migration.new_presentation_frozen)

bad_lattice = gs._seal(replace(
    report.lattice, digest="", target_vector=(-4, 2, 0),
))
attack("F3 forged target coordinate is rejected",
       not gs.verify_face_word_generator_report(
           sealed_report_with(report, "lattice", bad_lattice),
           enforce_release_digest=False))
bad_paths = gs._seal(replace(report.paths, digest="", every_path_composable=False))
attack("F4 broken composability is rejected",
       not gs.verify_face_word_generator_report(
           sealed_report_with(report, "paths", bad_paths),
           enforce_release_digest=False))
bad_paths2 = gs._seal(replace(report.paths, digest="", kappa_distinguishes_paths=True))
attack("F5 invented kappa path separation is rejected",
       not gs.verify_face_word_generator_report(
           sealed_report_with(report, "paths", bad_paths2),
           enforce_release_digest=False))
bad_a = gs._seal(replace(a_lift, digest="", full_collar_replay=False))
attack("F6 incomplete collar is rejected",
       not gs.verify_face_word_generator_report(
           sealed_report_with(report, "local_lifts", (bad_a, b_lift)),
           enforce_release_digest=False))
bad_schema = gs._seal(replace(
    report.schema, digest="", universal_carrier_theorem="invented",
))
attack("F7 invented universal carrier theorem is rejected",
       not gs.verify_face_word_generator_report(
           sealed_report_with(report, "schema", bad_schema),
           enforce_release_digest=False))
bad_migration = gs._seal(replace(
    report.migration, digest="", new_presentation_frozen=True,
))
attack("F8 silent promotion is rejected",
       not gs.verify_face_word_generator_report(
           sealed_report_with(report, "migration", bad_migration),
           enforce_release_digest=False))
bad_candidate = gs._seal(replace(
    report.candidates[0], digest="", collection_zero=False,
))
attack("F9 semantically unsound candidate is rejected",
       not gs.verify_face_word_generator_report(
           sealed_report_with(
               report, "candidates", (bad_candidate, *report.candidates[1:]),
           ), enforce_release_digest=False))

section("G. Formal replay")
lean_text = lean_source.read_text()
escape = re.compile(
    r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
    re.MULTILINE,
)
check("G1 Lean source contains no proof escape", not escape.search(lean_text))
check("G2 lattice, minimum, shield, and absence theorems occur",
      all(name in lean_text for name in (
          "minimum_witness_hits_target", "target_solution_forces_A_and_B",
          "zero_pachner_controls_do_not_span_target",
          "guardedDegreeThreeRelabel",
          "universalCarrierTheoremEvidence_is_absent",
      )))

lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob(
    "*/.lake/build/lib/lean"
))
with tempfile.TemporaryDirectory(prefix="work133-lean-") as temporary:
    isolated_root = Path(temporary)
    environment = {
        **os.environ,
        "PYTHONDONTWRITEBYTECODE": "1",
        "LEAN_PATH": ":".join(str(path) for path in (
            isolated_root, lean_root / "lib/lean", *package_paths,
        )),
    }
    completed = subprocess.run(
        [
            str(loader), "--library-path",
            ":".join((
                str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
                str(lean_root / "lib/lean"),
            )),
            str(lean_bin / "lean"), "-DwarningAsError=true",
            "-o", str(isolated_root / "FaceWordGeneratorScreen.olean"),
            str(lean_source),
        ], cwd=ROOT, env=environment, text=True, capture_output=True, check=False,
    )
    check("G3 Lean module rebuilds in isolation with warnings as errors",
          completed.returncode == 0, completed.stdout + completed.stderr)

section("H. Verdict")
check("H1 all seven mutation attacks fired", ATTACK_PASS == 7, ATTACK_PASS)
print(f"\nResult: {PASS} passed, {FAIL} failed ({ATTACK_PASS} attacks).", flush=True)
if FAIL:
    raise SystemExit(1)
