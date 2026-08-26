#!/usr/bin/env python3
"""Experiment 149: Work-134 shielded degree-three v4 promotion gate."""

from __future__ import annotations

from dataclasses import replace
import ast
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile

if len(sys.argv) != 1:
    raise SystemExit("exp149 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import arithmetic_macroball as am  # noqa: E402
from apoly import post_audit4_contracts as pc  # noqa: E402
from apoly import shielded_relabel_promotion as promotion  # noqa: E402
from apoly import shielded_relabel_review as review  # noqa: E402
from apoly import versioned_kernel_classification as vk  # noqa: E402


EXPECTED_PRODUCTION_SHA256 = (
    "a9df1b5c3288ea85efc2d86644dd7fbf6543710d83bc684e309709c9df1589d8"
)
EXPECTED_REVIEW_SHA256 = (
    "864cacc8ea3079072b8a6aa05e09afc32865dc6330bdfdf0756ed6db57e5a453"
)
EXPECTED_LEAN_SHA256 = promotion.LEAN_SOURCE_SHA256

PASS = 0
FAIL = 0
ATTACK_PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}", flush=True)


def check(label: str, condition: object, detail: object = "") -> None:
    global PASS, FAIL
    if condition is True:
        PASS += 1
        print(f"  [PASS] {label}", flush=True)
    else:
        FAIL += 1
        suffix = f" -- {detail}" if detail != "" else ""
        print(f"  [FAIL] {label}{suffix}", flush=True)


def attack(label: str, condition: object, detail: object = "") -> None:
    global ATTACK_PASS
    if condition is True:
        ATTACK_PASS += 1
    check(label, condition, detail)


def reseal(value: object) -> object:
    provisional = replace(value, digest="")
    return replace(provisional, digest=promotion._sha256(provisional))


def rejected(call) -> bool:
    try:
        call()
    except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
        return True
    return False


print("Experiment 149 -- Work-134 shielded degree-three v4 promotion", flush=True)
report = promotion.build_work134_promotion_report()
independent = review.build_independent_review()


section("A. Release identity and frozen gate")

production_path = ROOT / "apoly/shielded_relabel_promotion.py"
review_path = ROOT / "apoly/shielded_relabel_review.py"
lean_path = ROOT / "env-lean/EnvLean/ShieldedDegreeThreeRelabel.lean"
production_sha = hashlib.sha256(production_path.read_bytes()).hexdigest()
review_sha = hashlib.sha256(review_path.read_bytes()).hexdigest()
lean_sha = hashlib.sha256(lean_path.read_bytes()).hexdigest()
children = (
    report.theorem.digest,
    *(row.digest for row in report.schemas),
    report.ground_coverage.digest,
    report.presentation.digest,
    *(row.digest for row in report.dependency_audit.rows),
    report.dependency_audit.digest,
)
check("A1 production SHA retained", production_sha == EXPECTED_PRODUCTION_SHA256,
      production_sha)
check("A2 independent-review SHA retained", review_sha == EXPECTED_REVIEW_SHA256,
      review_sha)
check("A3 formal SHA retained", lean_sha == EXPECTED_LEAN_SHA256, lean_sha)
check("A4 exact report digest retained",
      report.digest == promotion.EXPECTED_REPORT_DIGEST, report.digest)
check("A5 exact 38 ordered child seals retained",
      len(children) == 38 and children == promotion.EXPECTED_CHILD_DIGESTS)
check("A6 aggregate release verifier passes",
      promotion.verify_work134_promotion_report(report))
check("A7 production and independent module self-checks pass",
      promotion.self_check() and review.self_check())


section("B. Construction-generic theorem and finite schemas")

theorem = report.theorem
check("B1 theorem quantifies over arbitrary carrier incidence and exterior",
      theorem.arbitrary_exterior
      and "arbitrary vertex and face types" in theorem.quantified_scope
      and "arbitrary attaching map and exterior contribution"
          in theorem.quantified_scope)
check("B2 carrier, attachment, collar, and inverse theorems are all bound",
      theorem.carrier_theorems == (
          "carrierSkeleton_relabel", "attaching_relabel",
          "fullTriangleCollar_preserved", "relabel_forward_inverse",
      ))
check("B3 semantic theorem covers pairwise shield and all four literal cases",
      theorem.semantic_theorems == (
          "localPhi_zero_one_of_pairwise_zero", "contextualPhiShield",
          "shield000", "shield100", "shield010", "shield001",
      ))
check("B4 the coefficient scope is typed and not only ZZ",
      theorem.coefficient_scope.startswith("arbitrary commutative semiring"))
check("B5 exactly four source schemata cover the admitted link words",
      tuple(row.variant.bits for row in report.schemas)
      == ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)))
check("B6 every schema exposes three actual oriented collar edges",
      all(row.full_interface == ("a", "eab", "b", "ebd", "d", "eda")
              and row.locality_bound == (34, 6)
              and row.local_schema.before.interface_nodes
                  == row.local_schema.after.interface_nodes
          for row in report.schemas))
check("B7 no schema matcher guard invokes a target or Phi",
      all(any("neither a requested target nor Phi" in guard
              for guard in row.source_structural_guards)
          for row in report.schemas))


section("C. Independent executable review")

tree = ast.parse(review_path.read_text(encoding="utf-8"))
imports = tuple(
    alias.name
    for node in ast.walk(tree)
    if isinstance(node, (ast.Import, ast.ImportFrom))
    for alias in node.names
)
check("C1 independent source does not import the production module",
      not any("shielded_relabel_promotion" in name for name in imports), imports)
check("C2 twelve fixtures cover six exterior sizes and both link weights",
      len(independent.cases) == 12
      and {row.equator_size for row in independent.cases} == {3, 4, 5, 6, 8, 11}
      and {row.neighbor_weight for row in independent.cases} == {0, 1})
check("C3 sparse and ordinary identifier regimes both occur",
      {row.sparse_reindex for row in independent.cases} == {False, True})
check("C4 every exterior retains nonbinary data outside the star",
      all(row.nonbinary_exterior_vertices >= 1 for row in independent.cases))
check("C5 every independent value, carrier, orientation, and boundary replay passes",
      all(row.source_phi_srepr == row.target_phi_srepr
              and row.carrier_equal and row.oriented_tetrahedra_equal
              and row.boundary_chain_equal
          for row in independent.cases))
check("C6 every independent replay changes one decoration and inverts exactly",
      all(row.changed_decoration_count == 1 and row.exact_inverse
          for row in independent.cases))
check("C7 the independent matcher retains the literal full collar and complement",
      all(len(row.match.full_collar) == 3
              and len(set(row.match.full_collar)) == 3
              and row.match.complement_face_ids
              and not row.match.uses_requested_target
              and not row.match.uses_phi_oracle
          for row in independent.cases))
check("C8 all seven independent negative controls are retained",
      len(independent.negative_controls) == 7
      and independent.all_negative_controls_rejected)


section("D. Production occurrence and adversarial gate")

source = pc.tetra_macroball(pc.K0_BITS)
original_phi = am.phi_semantic
try:
    am.phi_semantic = lambda *_args, **_kwargs: (_ for _ in ()).throw(
        AssertionError("Phi oracle was called")
    )
    source_match = promotion.match_shielded_source(source, 3)
finally:
    am.phi_semantic = original_phi
check("D1 source matcher runs while Phi is disabled",
      source_match[0] is promotion.ShieldVariant.A000)

first = promotion.instantiate_shielded_relabel(source, 3)
first_inverse = promotion.instantiate_inverse(first)
check("D2 public inverse composes by literal snapshot equality",
      first_inverse.source == first.target and first_inverse.target == first.source)
check("D3 the occurrence retains topology, full complement, and one decoration delta",
      first.topology_digest
      and first.complement_face_ids
      and len(first.collar_edges) == 3
      and len(first.changed_decoration_codes) == 1
      and first.carrier_equal and first.exact_inverse_replay)

link = first.link_cycle
two_one = source
for vertex in link[:2]:
    two_one = am.canonical_macroball(am.SemanticSphere(
        tuple(am.SemanticVertex(row.identifier,
                                am.AtomicLabel.one()
                                if row.identifier == vertex else row.label)
              for row in two_one.semantic.vertices),
        two_one.semantic.faces,
        two_one.semantic.name,
    ))
nonbinary = am.canonical_macroball(am.SemanticSphere(
    tuple(am.SemanticVertex(row.identifier,
                            am.AtomicLabel.atom(77)
                            if row.identifier == link[0] else row.label)
          for row in source.semantic.vertices),
    source.semantic.faces,
    source.semantic.name,
))

attack("D4 two link ones are rejected",
       rejected(lambda: promotion.match_shielded_source(two_one, 3)))
attack("D5 a nonbinary link is rejected",
       rejected(lambda: promotion.match_shielded_source(nonbinary, 3)))
attack("D6 degree-five impersonation is rejected",
       rejected(lambda: promotion.match_shielded_source(
           vk.all_zero_bipyramid_macroball(5), 0)))
attack("D7 wrong directional center label is rejected",
       rejected(lambda: promotion.match_shielded_source(
           first.target.rebuild(), 3, promotion.ShieldDirection.FORWARD)))

bad_collar = reseal(replace(first, collar_edges=first.collar_edges[:2]))
attack("D8 a resealed incomplete collar occurrence is rejected",
       not promotion._occurrence_valid(bad_collar))
bad_orientation = reseal(replace(
    first, collar_edges=tuple((right, left) for left, right in first.collar_edges)
))
attack("D9 a resealed orientation-reversed collar is rejected",
       not promotion._occurrence_valid(bad_orientation))
bad_complement = reseal(replace(
    first, complement_face_ids=first.complement_face_ids[:-1]
))
attack("D10 a resealed truncated complement is rejected",
       not promotion._occurrence_valid(bad_complement))

bad_theorem = reseal(replace(report.theorem, lean_source_sha256="0" * 64))
bad_report = reseal(replace(report, theorem=bad_theorem))
attack("D11 a forged generic theorem hash is rejected",
       not promotion.verify_work134_promotion_report(
           bad_report, enforce_release_digest=False))
bad_review = reseal(replace(report, independent_review_digest="0" * 64))
attack("D12 a forged independent-review digest is rejected",
       not promotion.verify_work134_promotion_report(
           bad_review, enforce_release_digest=False))
bad_presentation = reseal(replace(
    report.presentation, predecessor_digest="0" * 64,
))
bad_report = reseal(replace(report, presentation=bad_presentation))
attack("D13 predecessor drift cannot be resealed into v4",
       not promotion.verify_work134_promotion_report(
           bad_report, enforce_release_digest=False))
bad_promotion = reseal(replace(report, promotion_gate_passed=False))
attack("D14 a silent non-gated promotion is rejected",
       not promotion.verify_work134_promotion_report(
           bad_promotion, enforce_release_digest=False))

first_row = report.dependency_audit.rows[0]
forged_row = reseal(replace(first_row, theorem_transported_to_v4=True))
forged_audit = reseal(replace(
    report.dependency_audit,
    rows=(forged_row,) + report.dependency_audit.rows[1:],
    automatic_theorem_transfers=("forged",),
))
forged_report = reseal(replace(report, dependency_audit=forged_audit))
attack("D15 an automatic historical theorem transfer is rejected",
       not promotion.verify_work134_promotion_report(
           forged_report, enforce_release_digest=False))


section("E. Ground coverage and versioned presentation")

coverage = report.ground_coverage
check("E1 all sixteen Work-99 cells are literal promoted occurrences",
      len(coverage.generator_identifiers) == len(coverage.occurrence_digests) == 16
      and coverage.all_sixteen_literal_targets
      and coverage.all_sixteen_carrier_certified)
check("E2 the four schema variants each occur four times",
      tuple(count for _, count in coverage.variant_counts) == (4, 4, 4, 4))
check("E3 the schema path reaches exact G(empty) in two cells",
      coverage.k0_path_states
      == (pc.K0_BITS, (0, 0, 0, 1), pc.G_EMPTY_BITS)
      and coverage.k0_path_reaches_g_empty
      and coverage.minimum_path_length_retained == 2)
presentation = report.presentation
check("E4 v4 extends the exact live v3.1 wallet presentation",
      presentation.predecessor_identifier
          == "M_total/post-audit5/defect-wallet-pilot/v3.1"
      and presentation.identifier == promotion.V4_PRESENTATION_IDENTIFIER
      and presentation.predecessor_digest != presentation.presentation_digest)
check("E5 v3 and all six v3.1 wallet schema digests are retained",
      presentation.retained_v3_identifier
          == "M_total/post-audit5/collared-zero-pachner/v3"
      and len(presentation.retained_v31_schema_digests) == 6)
check("E6 v4 contains four forward and eight directed shield schemata",
      presentation.forward_schema_count == 4
      and presentation.directed_schema_count == 8)
check("E7 promotion remains scoped away from global kernel/coherence claims",
      all(token in " ".join(presentation.nonclaims) for token in (
          "geometric-kernel completeness", "not transported automatically",
          "cannot be weakened",
      )))


section("F. Frozen historical provenance")

audit = report.dependency_audit
check("F1 the expanded surface is exactly 30 declared works",
      len(audit.rows) == 30
      and audit.declared_work_surface
      == (84, 85, 86, 87, 88, 89, 94, 97, *range(102, 124)))
check("F2 every historical work document remains byte exact",
      audit.all_documents_byte_exact
      and all(hashlib.sha256((ROOT / row.document).read_bytes()).hexdigest()
              == row.document_sha256 for row in audit.rows))
check("F3 direct v3 and v3.1 predecessor presentations verify",
      audit.v3_predecessor_verifies and audit.v31_predecessor_verifies)
check("F4 no old verdict changes or theorem transfer is recorded",
      not audit.old_verdicts_changed
      and not audit.automatic_theorem_transfers
      and all(not row.historical_verdict_changed
              and not row.theorem_transported_to_v4 for row in audit.rows))
check("F5 v4 obligations remain explicitly open",
      audit.newly_open_v4_obligations == (
          "v4-wide normalization and geometric-kernel classification",
          "v4 coherence, localization, and relation-cell transport",
          "v4 finite derivation type or global confluence",
      ))
check("F6 trusted history is provenance, not a recursive execution demand",
      len(audit.historical_experiments) == 30
      and all((ROOT / path).is_file() for path in audit.historical_experiments)
      and audit.evidence_policy
          == "frozen-provenance/changed-cone-only/no-automatic-transfer")


section("G. Formal replay")

lean_text = lean_path.read_text(encoding="utf-8")
check("G1 Lean source contains no proof escape",
      all(token not in lean_text for token in ("sorry", "admit", "axiom")))
check("G2 all carrier, inverse, context, and four-case theorems occur",
      all(token in lean_text for token in (
          "carrierSkeleton_relabel", "relabel_forward_inverse",
          "contextualPhiShield", "shield000", "shield100", "shield010",
          "shield001",
      )))

lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob(
    "*/.lake/build/lib/lean"
))
with tempfile.TemporaryDirectory(prefix="work134-lean-") as temporary:
    isolated = Path(temporary)
    environment = {
        **os.environ,
        "PYTHONDONTWRITEBYTECODE": "1",
        "LEAN_PATH": ":".join(str(path) for path in (
            isolated, lean_root / "lib/lean", *package_paths,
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
            "-o", str(isolated / "ShieldedDegreeThreeRelabel.olean"),
            str(lean_path),
        ], cwd=ROOT, env=environment, text=True, capture_output=True,
        check=False,
    )
check("G3 Lean module rebuilds in isolation with warnings as errors",
      completed.returncode == 0, completed.stdout + completed.stderr)


section("H. Verdict")
check("H1 all twelve promotion attacks fired", ATTACK_PASS == 12, ATTACK_PASS)
print(f"\nResult: {PASS} passed, {FAIL} failed ({ATTACK_PASS} attacks).", flush=True)
if FAIL:
    raise SystemExit(1)
