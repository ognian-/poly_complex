#!/usr/bin/env python3
"""Experiment 162: Work-147 composable-adapter-atlas release gate."""

from __future__ import annotations

from collections import Counter
from dataclasses import replace
import hashlib
import os
from pathlib import Path
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp162 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]

try:
    import sage.all  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP162_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP162_REEXEC"] = "1"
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

from apoly import composable_adapter_atlas as work  # noqa: E402
from apoly import composable_adapter_atlas_review as review  # noqa: E402


EXPECTED_HASHES = {
    "apoly/composable_adapter_atlas.py":
        "9475e53dab69027b0c3496046b8de478df020f95d69aad1487be3c0fd889d3a0",
    "apoly/composable_adapter_atlas_review.py":
        "6413415ade0a5ae0fc1164b56ab21bb68d463d6652de2f7396d9c4c5ee7c8f33",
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


section("A. Frozen Work-147 cut")

for relative, expected in EXPECTED_HASHES.items():
    actual = file_sha(relative)
    check(f"A hash {relative}", actual == expected, actual)
report = work.self_check(replay_sources=True)
check("A production verifies against direct source pins",
      work.verify_work147_composable_adapter_atlas_report(
          report, replay_sources=True, require_frozen_digest=True,
      ))
check("A report identifier is exact",
      report.identifier == "Coh_poly/work147-composable-adapter-atlas/v1")
check("A report digest is frozen",
      report.digest == work.EXPECTED_REPORT_DIGEST
          == "defbe6c7fb9c1bea348999fc2e8b87c0545fcb8885f23b7c681ba14fe4c9d764",
      report.digest)
check("A six source works are pinned",
      tuple(row.work for row in report.source_pins) == (132, 137, 138, 144, 145, 146))
check("A every source pin replays",
      all(file_sha(row.path) == row.sha256 for row in report.source_pins))


section("B. Typed candidate corpus")

check("B fifteen typed objects are frozen", len(report.objects) == 15)
check("B all six lanes have exactly one probe",
      Counter(row.lane for row in report.probes) == Counter({lane: 1 for lane in work.Lane}))
objects = {row.identifier: row for row in report.objects}
check("B neutral P4 is the constructed integral target",
      objects["neutral-p4"].constructed
      and objects["neutral-p4"].coefficient_object == "Z"
      and objects["neutral-p4"].chain_degrees == (0, 1, 2, 3))
check("B colored P4 candidates remain unconstructed",
      not objects["fine-colored-p4-candidate"].constructed
      and not objects["coarse-colored-p4-candidate"].constructed)
check("B root relation, cover, and EML macro remain distinct",
      len({objects[name].carrier_kind for name in (
          "quadratic-root-relation", "root-branch-cover", "eml-root-macro",
      )}) == 3)
check("B Work2 and current coefficients remain typed apart",
      objects["work2-history-weight"].coefficient_object == "F2^4"
      and objects["current-v4-history-weight"].coefficient_object == "Z^3")
check("B common history coefficient object remains unfixed",
      objects["common-history-coefficient-candidate"].coefficient_object == "unfixed"
      and not objects["common-history-coefficient-candidate"].constructed)


section("C. Evidence ladder and readiness")

probes = {row.lane: row for row in report.probes}
calibration = probes[work.Lane.CALIBRATION]
check("C Work146 is the only present adapter",
      calibration.arrow_state is work.ArrowState.PRESENT
      and sum(row.arrow_state is work.ArrowState.PRESENT for row in report.probes) == 1)
check("C calibration retains three maps and exact defect data",
      calibration.degree_map_count == 3 and calibration.chain_square_checked
      and calibration.kernel_computed and calibration.connecting_computed)
p4 = probes[work.Lane.P4]
check("C P4 is first and chain-ready",
      report.priority_order[0] is work.Lane.P4
      and p4.readiness is work.Readiness.READY_TO_BUILD
      and p4.coefficient_map == "id_Z")
check("C P4 does not borrow an unbuilt degree map",
      p4.arrow_state is work.ArrowState.UNBUILT
      and p4.degree_map_count == 0 and not p4.chain_square_checked)
root = probes[work.Lane.ROOT_EML]
check("C root/EML waits for a shared cover",
      root.readiness is work.Readiness.NEEDS_SHARED_COVER
      and root.branch_map is None)
factor = probes[work.Lane.FACTORIZATION]
check("C factorization has semantics but no chain realization",
      factor.shared_semantic_codomain and not factor.chain_square_checked
      and factor.readiness is work.Readiness.NEEDS_CHAIN_REALIZATION)
history = probes[work.Lane.WORK2_CURRENT]
check("C Work2/current has no nontrivial coefficient map",
      history.arrow_state is work.ArrowState.ABSENT
      and history.coefficient_map is None and not history.discriminates_nonzero)
branching = probes[work.Lane.BRANCHING]
check("C branching waits for a restricted hypothesis",
      branching.readiness is work.Readiness.NEEDS_RESTRICTED_HYPOTHESIS
      and branching.arrow_state is work.ArrowState.ABSENT)
check("C no new arrow or higher cell is counted",
      report.new_literal_arrow_count == 0
      and report.supplied_new_higher_cell_count == 0)


section("D. Composition and absence boundary")

check("D exactly two composition candidates are registered",
      tuple(row.identifier for row in report.composition_candidates) == (
          "fine-coarse-neutral-p4", "relation-cover-eml-root",
      ))
check("D every composition equation remains unknown",
      all(row.commutes is None for row in report.composition_candidates))
check("D no candidate supplies a comparison cell",
      all(row.supplied_comparison_cell_count == 0
          for row in report.composition_candidates))
check("D the P4 triangle has only unbuilt arrows",
      tuple(state.value for state in (
          report.composition_candidates[0].first_arrow,
          report.composition_candidates[0].second_arrow,
          report.composition_candidates[0].direct_arrow,
      )) == ("unbuilt", "unbuilt", "unbuilt"))
check("D the root direct arrow is absent on frozen evidence",
      report.composition_candidates[1].direct_arrow is work.ArrowState.ABSENT)
check("D nine absent arrows are explicit",
      len(report.absent_arrows) == 9)
check("D no absence is declared permanent",
      not any(row.permanent_impossibility for row in report.absent_arrows))
check("D absent arrows route to Works149--154",
      {row.next_work for row in report.absent_arrows} == {149, 150, 151, 152, 153, 154})
check("D protocol is neither global nor corpus-complete",
      not report.protocol_is_global_category
      and not report.candidate_corpus_claimed_complete)


section("E. Independent reconstruction")

clean = review.build_clean_room_review()
combined = review.review_public_artifacts(clean)
check("E clean reconstruction verifies",
      review.verify_clean_room_review(clean, replay_sources=True))
check("E clean phase did not import production", not clean.production_imported)
check("E clean digest is frozen",
      clean.digest == review.EXPECTED_CLEAN_DIGEST
          == "b5ce81e66cd19481132a5ac3f366ca9eae7c671797bc4a3d139e3644380dce23")
check("E lazy public comparison verifies",
      review.verify_composable_adapter_atlas_review(
          combined, replay_sources=True, require_frozen_digest=True,
      ))
check("E all sixteen public projections agree",
      len(combined.public.comparison_rows) == 16
      and all(value for _label, value in combined.public.comparison_rows))
check("E production attacks independently replay",
      len(combined.public.production_attack_rows) == 11
      and all(value for _label, value in combined.public.production_attack_rows))
check("E public comparison digest is frozen",
      combined.public.digest == review.EXPECTED_PUBLIC_COMPARISON_DIGEST
          == "67b3a71a8441b715fbc3e62f4a6068b156e7cb0d27f1add939b1aab167026d31")
check("E combined review digest is frozen",
      combined.digest == review.EXPECTED_COMBINED_DIGEST
          == "1187173e260f65278b21b2b7a251ffb0bbd79e25e94f282a7db236bb01cb57cc")
check("E independent full self-check succeeds",
      review.self_check(replay_sources=True, compare_public=True))


section("F. Focused overpromotion attacks")

production_attacks = work.focused_attacks(report)
for label, result in production_attacks:
    attack(f"F production rejects: {label}", result)
review_attacks = review.focused_attacks(clean)
for label, result in review_attacks:
    attack(f"F reviewer rejects: {label}", result)

bad_p4 = replace(p4, arrow_state=work.ArrowState.PRESENT,
                 degree_map_count=4, chain_square_checked=True)
bad_report = work._seal(replace(
    report,
    probes=tuple(bad_p4 if row.lane is work.Lane.P4 else row
                 for row in report.probes),
    new_literal_arrow_count=1,
    digest="",
))
attack("F gate cannot promote P4 by resealing",
       not work.verify_work147_composable_adapter_atlas_report(
           bad_report, replay_sources=False, require_frozen_digest=False,
       ))


section("G. Charter and release boundary")

charter = (ROOT / "composable-adapter-atlas.md").read_text()
work_report = (ROOT / "work-147.md").read_text()
check("G charter states the governing rule",
      "freeze evidence, not ontology" in charter.lower())
check("G charter separates equation evidence from higher cells",
      "A commuting square is equation evidence" in charter
      and "supplied 2-cell" in charter)
check("G charter keeps all five lane gates",
      all(term in charter for term in (
          "colored \\(P_4\\)", "Root and EML", "Factorization",
          "Work2 and current histories", "Branching reconstruction",
      )))
check("G report preserves the exact nine-arrow boundary",
      "Nine arrows are retained as missing evidence" in work_report)
check("G report refuses every global promotion",
      "global adapter category" in work_report
      and "commuting composition triangle" in work_report
      and "supplied higher cell" in work_report)
check("G no formal theorem is claimed by this schema-only work",
      "formal theorem" not in work_report.lower())


section("H. Gate")

check("H candidate order is exactly the declared continuation",
      tuple(row.value for row in report.priority_order) == (
          "colored-p4", "root-eml", "factorization-chain-tensor",
          "work2-current", "branching-reconstruction",
      ))
check("H calibration is not counted as the second bridge",
      report.new_literal_arrow_count == 0)
check("H exact negatives remain revisable",
      all(not row.permanent_impossibility for row in report.absent_arrows))
check("H all named attacks reject",
      ATTACK_PASS == len(production_attacks) + len(review_attacks) + 1,
      ATTACK_PASS)

print(f"\nSummary: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
