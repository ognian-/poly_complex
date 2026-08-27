#!/usr/bin/env python3
"""Experiment 170: Work-155 faithful-interface release gate."""

from __future__ import annotations

from collections import Counter
from dataclasses import replace
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile


if len(sys.argv) != 1:
    raise SystemExit("exp170 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]

try:
    import sage.all  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP170_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP170_REEXEC"] = "1"
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    os.execve(loader, (str(loader), "--library-path", ":".join((
        str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
        str(scientific_root / "lib"))), str(python),
        str(Path(__file__).resolve())), environment)

sys.path.insert(0, str(ROOT))

from apoly import faithful_interface_reconstruction as work  # noqa: E402
from apoly import faithful_interface_reconstruction_review as review  # noqa: E402


EXPECTED_HASHES = {
    "apoly/faithful_interface_reconstruction.py":
        "6b08d39fae5548146a30b7dbf8ab4e2700081d2e1ff5a0474cd3327fe3ec9de9",
    "apoly/faithful_interface_reconstruction_review.py":
        "45180034b7bebd1f148a745b2ee8f965177154c283af1205664f2ea6e6c16cb4",
    "env-lean/EnvLean/FaithfulInterfaceReconstruction.lean":
        "2e7e38c669f895b0ad9c574edf0bcc8a1e8023a2d4638750614e39cc25546198",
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


section("A. Frozen Work-155 cut")

for relative, expected in EXPECTED_HASHES.items():
    actual = file_sha(relative)
    check(f"A hash {relative}", actual == expected, actual)
report = work.self_check(replay_sources=True)
check("A production report verifies",
      work.verify_work155_faithful_interface_reconstruction_report(
          report, replay_sources=True))
check("A identifier is exact", report.identifier
      == "Coh_poly/work155-faithful-interface-reconstruction/v1")
check("A report digest is frozen", report.digest
      == work.EXPECTED_REPORT_DIGEST
      == "99cbdc33783fc227ce5c2b9812e0f82828ae8cc919559ebd2b7e96da82c7640a")
check("A all six source pins replay", len(report.source_pins) == 6
      and all(file_sha(row.path) == row.sha256 for row in report.source_pins))
check("A repeated literal hypotheses are established",
      report.same_literal_theorem_hypotheses_in_distinct_sectors)
check("A arrangement-plus-adapter theorem is promoted",
      report.arrangement_plus_adapter_theorem_promoted)
check("A no cross-sector arrow is constructed", not report.cross_sector_arrow_constructed)
check("A no global ontology is claimed", not report.global_ontology_claimed)


section("B. Literal theorem statement")

check("B theorem name is explicit", report.theorem_name
      == "Faithful common-interface reconstruction and arrangement-transport theorem")
check("B four hypotheses are retained", len(report.theorem_hypotheses) == 4)
check("B total common-interface maps are required", "total maps" in report.theorem_hypotheses[0])
check("B bijectivity is required", "bijections" in report.theorem_hypotheses[1])
check("B domains and labels are required", "domain" in report.theorem_hypotheses[2]
      and "labels" in report.theorem_hypotheses[2])
check("B arrangement factors through interface", "defined on S" in report.theorem_hypotheses[3])
check("B four conclusions are retained", len(report.theorem_conclusions) == 4)
check("B adapter uniqueness is concluded", "unique adapter" in report.theorem_conclusions[0])
check("B bijectivity and inverse are concluded", "bijective" in report.theorem_conclusions[1])
check("B exact composition is concluded", "compose exactly" in report.theorem_conclusions[2])
check("B preservation and reflection are concluded",
      "preserved and reflected" in report.theorem_conclusions[3])


section("C. Nine faithful representations")

representations = report.representations
check("C three positive sectors are present", report.positive_sector_count == 3)
check("C every positive sector is represented",
      {row.sector for row in representations} == set(work.PositiveSector))
check("C nine representations are retained", report.representation_count
      == len(representations) == 9)
check("C three representations occur per sector", Counter(row.sector for row in representations)
      == {work.PositiveSector.ROOT: 3, work.PositiveSector.FACTOR: 3,
          work.PositiveSector.BRANCHING: 3})
check("C all identifiers are unique", len({row.identifier for row in representations}) == 9)
check("C all representation maps are total", all(row.total_function for row in representations))
check("C all representation maps are injective", all(row.injective for row in representations))
check("C all representation maps are surjective", all(row.surjective for row in representations))
check("C all representation maps are bijective", all(row.bijective for row in representations))
check("C each source and interface count agree", all(
      row.source_count == row.interface_count for row in representations))
check("C every image fills its interface", all(
      row.image_count == row.interface_count for row in representations))
check("C every fiber is singleton", all(
      row.fiber_census == ((1, row.interface_count),) for row in representations))
check("C all map tables cover source points exactly", all(
      {source for source, _target in row.map_table} == set(row.source_points)
      and len(row.map_table) == len(row.source_points)
      for row in representations))
check("C all evidence digests are present", all(row.evidence_digests
                                                 for row in representations))
check("C every domain is explicit", all(row.domain for row in representations))
check("C every branch/label policy is explicit", all(
      row.branch_or_label_policy for row in representations))
check("C no unrestricted global scope is claimed outside finite factor maps", all(
      not row.global_unrestricted_scope_claimed
      for row in representations if row.sector != work.PositiveSector.FACTOR))


section("D. Three genuinely distinct finite instances")

instances = report.instances
check("D three instances are retained", len(instances) == 3)
check("D instance identifiers are unique", len({row.identifier for row in instances}) == 3)
check("D interface sizes are 18, 27, and 8",
      tuple(row.interface_count for row in instances) == (18, 27, 8))
check("D total released interface points are 53", report.interface_point_count == 53)
check("D each instance has three representations", all(row.representation_count == 3
                                                         for row in instances))
check("D every instance map is total", all(row.every_map_total for row in instances))
check("D every instance map is bijective", all(row.every_map_bijective for row in instances))
check("D common interfaces are literal", all(row.common_interface_literal for row in instances))
check("D domains and labels are retained", all(row.domains_and_labels_retained
                                                for row in instances))
check("D arrangements factor through interfaces", all(
      row.arrangements_factor_through_interface for row in instances))
check("D all literal hypotheses hold", all(row.same_literal_hypotheses_satisfied
                                            for row in instances))
check("D no instance claims sector identification", all(
      not row.global_sector_identification_claimed for row in instances))


section("E. Twenty-seven canonical adapters")

adapters = report.adapters
check("E 27 adapters are retained", report.canonical_adapter_count
      == len(adapters) == 27)
check("E nine adapters occur per sector", Counter(row.sector for row in adapters)
      == {work.PositiveSector.ROOT: 9, work.PositiveSector.FACTOR: 9,
          work.PositiveSector.BRANCHING: 9})
check("E adapter identifiers are unique", len({row.identifier for row in adapters}) == 27)
check("E every adapter table covers its source", all(
      row.map_count == row.interface_commutation_checks for row in adapters))
check("E every adapter square commutes", all(
      row.interface_commutation_failures == 0 for row in adapters))
check("E every target fiber choice is checked", all(
      row.target_fiber_choice_checks == row.map_count for row in adapters))
check("E no alternative commuting choices remain", all(
      row.alternative_choice_count == 0 for row in adapters))
check("E every commuting adapter is unique", all(
      row.unique_interface_commuting_map for row in adapters))
check("E every canonical adapter is injective", all(row.injective for row in adapters))
check("E every canonical adapter is surjective", all(row.surjective for row in adapters))
check("E every canonical adapter is bijective", all(row.bijective for row in adapters))
check("E nine self-adapters are identities", sum(row.identity_adapter for row in adapters) == 9)
check("E every adapter names its inverse", all(row.inverse_adapter_identifier
                                                for row in adapters))
check("E every adapter is exact on its released fiber", all(
      row.exact_on_released_fiber for row in adapters))
check("E no adapter claims global representation equivalence", all(
      not row.global_representation_equivalence_claimed for row in adapters))


section("F. Identity, inverse, and composition laws")

families = tuple(row.adapter_family for row in instances)
check("F each family has three representations and nine adapters", all(
      row.representation_count == 3 and row.canonical_adapter_count == 9
      for row in families))
check("F each family has three identities", all(row.identity_adapter_count == 3
                                                 for row in families))
check("F identity point checks are 54, 81, and 24",
      tuple(row.identity_point_checks for row in families) == (54, 81, 24))
check("F every identity check passes", all(row.identity_failures == 0
                                           for row in families))
check("F nine inverse pairs are checked per family", all(row.inverse_pair_checks == 9
                                                          for row in families))
check("F inverse point checks are 162, 243, and 72",
      tuple(row.inverse_point_checks for row in families) == (162, 243, 72))
check("F every inverse check passes", all(row.inverse_failures == 0
                                          for row in families))
check("F 27 composition triples are checked per family", all(
      row.composition_triple_count == 27 for row in families))
check("F 81 composition triples are checked globally",
      report.composition_triple_count == 81)
check("F point-check counts are 486, 729, and 216",
      tuple(row.composition_point_checks for row in families) == (486, 729, 216))
check("F 1,431 composition points are checked globally",
      report.composition_point_checks == 1431)
check("F every composition check passes", report.composition_failures == 0
      and all(row.composition_failures == 0 for row in families))
check("F all adapters are unique in every family", all(row.all_adapters_unique
                                                        for row in families))
check("F all adapters are bijective in every family", all(row.all_adapters_bijective
                                                           for row in families))
check("F identities are exact", all(row.identities_exact for row in families))
check("F inverses are exact", all(row.inverses_exact for row in families))
check("F compositions are exact", all(row.composition_exact for row in families))
check("F each released fiber has its canonical thin groupoid", all(
      row.canonical_thin_groupoid_on_released_fiber for row in families))
check("F no global groupoid is claimed", all(not row.global_groupoid_claimed
                                              for row in families))


section("G. Arrangement transport")

arrangements = tuple(row.arrangement_transport for row in instances)
check("G relation counts are 4, 5, and 4",
      tuple(row.relation_count for row in arrangements) == (4, 5, 4))
check("G thirteen named relations are screened", report.arrangement_relation_count == 13)
check("G every screen uses nine adapters", all(row.adapter_count == 9
                                               for row in arrangements))
check("G ordered interface pair counts are exact",
      tuple(row.ordered_interface_pair_count for row in arrangements)
      == (18 ** 2, 27 ** 2, 8 ** 2))
check("G screen counts are 11,664, 32,805, and 2,304",
      tuple(row.preservation_reflection_checks for row in arrangements)
      == (11664, 32805, 2304))
check("G 46,773 relation checks are made globally",
      report.arrangement_transport_checks == 46773)
check("G every relation check passes", report.arrangement_transport_failures == 0
      and all(row.preservation_reflection_failures == 0 for row in arrangements))
check("G every relation is defined on its interface", all(
      row.every_relation_defined_on_common_interface for row in arrangements))
check("G every relation is preserved", all(row.every_relation_preserved
                                            for row in arrangements))
check("G every relation is reflected", all(row.every_relation_reflected
                                            for row in arrangements))
check("G relation ontologies are not merged", all(
      not row.relation_ontology_shared_across_sectors for row in arrangements))
check("G root relations include deck partnership", "deck partners" in arrangements[0].interface_relation_names)
check("G factor relations include Hamming adjacency", "Hamming distance one" in arrangements[1].interface_relation_names)
check("G branch relations include support comparability", "comparable vertex support" in arrangements[2].interface_relation_names)


section("H. Sharp nonfaithful controls")

controls = report.controls
check("H six controls are retained", report.control_count == len(controls) == 6)
check("H control identifiers are unique", len({row.identifier for row in controls}) == 6)
check("H every control fails injectivity", all(not row.injective for row in controls))
check("H every control remains surjective on its declared finite/rank target", all(
      row.surjective for row in controls))
check("H no control is bijective", all(not row.bijective for row in controls))
check("H every control fails a literal hypothesis", all(row.failed_literal_hypothesis
                                                         for row in controls))
check("H no control is admitted", all(not row.theorem_admitted for row in controls))
check("H kernel/collision measures are exact",
      tuple(row.kernel_size_or_rank for row in controls) == (10, 4, 54, 8, 4, 4))
check("H P4 control is 70 to 60 with rank 60", (controls[0].source_size_or_rank,
      controls[0].target_size_or_rank, controls[0].image_size_or_rank) == (70, 60, 60))
check("H root chart erasure is 18 to 14", (controls[1].source_size_or_rank,
      controls[1].target_size_or_rank) == (18, 14))
check("H raw fresh factor control is 81 to 27", (controls[2].source_size_or_rank,
      controls[2].target_size_or_rank) == (81, 27))
check("H Work2 projection is 16 to 2", (controls[3].source_size_or_rank,
      controls[3].target_size_or_rank) == (16, 2))
check("H current residue projection is 8 to 2", (controls[4].source_size_or_rank,
      controls[4].target_size_or_rank) == (8, 2))
check("H sink-only summary is 8 to 4", (controls[5].source_size_or_rank,
      controls[5].target_size_or_rank) == (8, 4))


section("I. Independent review and attacks")

clean = review.build_clean_room_review()
check("I clean review verifies", review.verify_clean_room_review(clean))
check("I clean phase did not import production", not clean.production_imported)
check("I clean digest is frozen", clean.digest
      == review.EXPECTED_CLEAN_DIGEST
      == "68181b58765651cc5ae57527e3c8249450d747453a464106a08955b2e4839a60")
check("I clean sector counts are exact", tuple(row.interface_count for row in clean.sectors)
      == (18, 27, 8))
check("I clean adapters and triples are exact", clean.adapter_count == 27
      and clean.composition_triple_count == 81
      and clean.composition_point_checks == 1431
      and clean.composition_failures == 0)
check("I clean arrangements are exact", clean.relation_count == 13
      and clean.arrangement_checks == 46773 and clean.arrangement_failures == 0)
check("I clean controls reject injectivity", clean.all_controls_fail_injectivity)
check("I clean review recommends promotion", clean.theorem_promotion_recommended)
combined = review.review_public_artifacts()
check("I combined review verifies",
      review.verify_faithful_interface_reconstruction_review(combined))
check("I eighteen public comparisons pass", len(combined.public.comparison_rows) == 18
      and all(value for _name, value in combined.public.comparison_rows))
check("I twelve production attacks are observed", len(combined.public.production_attack_rows) == 12
      and all(value for _name, value in combined.public.production_attack_rows))
check("I public digest is frozen", combined.public.digest
      == review.EXPECTED_PUBLIC_COMPARISON_DIGEST
      == "712f41eb48607df42addccff6d30f563e59f103fb71d67b6b70b0250cc889845")
check("I combined digest is frozen", combined.digest
      == review.EXPECTED_COMBINED_DIGEST
      == "0e476264d8921f4983bb75d245dbbe77a58fcafe0f5a69eaac9a13c9b7f6846e")
for label, result in work.focused_attacks(report):
    attack(f"I production rejects: {label}", result)
for label, result in review.focused_attacks(combined):
    attack(f"I reviewer rejects: {label}", result)
bad = work._seal(replace(report, global_ontology_claimed=True, digest=""))
attack("I gate rejects ontology promotion",
       not work.verify_work155_faithful_interface_reconstruction_report(
           bad, replay_sources=False, require_frozen_digest=False))


section("J. Focused formal compilation and scope")

lean_path = ROOT / "env-lean/EnvLean/FaithfulInterfaceReconstruction.lean"
lean_source = lean_path.read_text()
escape = re.compile(
    r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
    re.MULTILINE)
check("J Lean source contains no proof escape", not escape.search(lean_source))
check("J all five formal theorem anchors are present", all(
      name.rsplit(".", 1)[-1] in lean_source for name in report.formal_theorem_names))
check("J identity and inverse theorems are also present", all(name in lean_source for name in (
      "canonicalAdapter_self", "canonicalAdapter_inverse",
      "interfaceFamily_preserved_reflected", "parityProjection_not_injective",
      "eraseChart_not_injective", "noSemanticHigherCell")))
lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
with tempfile.TemporaryDirectory(prefix="work155-lean-") as temporary:
    temporary_path = Path(temporary)
    output = temporary_path / "EnvLean/FaithfulInterfaceReconstruction.olean"
    output.parent.mkdir(parents=True, exist_ok=True)
    environment = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1",
        "LEAN_PATH": ":".join(str(item) for item in (
            temporary_path, ROOT / "env-lean/.lake/build/lib/lean",
            lean_root / "lib/lean", *package_paths))}
    command = [str(loader), "--library-path", ":".join((
        str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
        str(lean_root / "lib/lean"))), str(lean_bin / "lean"),
        "-DwarningAsError=true", "-o", str(output), str(lean_path)]
    compiled = subprocess.run(command, cwd=ROOT, env=environment, text=True,
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                              check=False)
    check("J Lean module compiles", compiled.returncode == 0 and output.is_file(),
          compiled.stdout)
check("J five claims are promoted", len(report.promoted_claims) == 5)
check("J eight nonclaims are retained", len(report.retained_nonclaims) == 8)
check("J P4 usefulness despite nonfaithfulness is retained", any(
      "P4" in row for row in report.retained_nonclaims))
check("J coefficient usefulness despite nonfaithfulness is retained", any(
      "coefficient cospan" in row for row in report.retained_nonclaims))
check("J no semantic higher cell is inferred", any(
      "higher cell" in row for row in report.retained_nonclaims))
check("J every focused attack was rejected", ATTACK_PASS == 21, ATTACK_PASS)

print(f"\nSummary: {PASS} passed, {FAIL} failed; "
      f"{ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
