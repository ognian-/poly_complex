#!/usr/bin/env python3
"""Experiment 111 -- typed detector and rescue sieve (Work 96).

Run with the project ``apoly`` environment.  The gate independently checks
the frozen fifteen-unit allocation, the six-way disposition table, each
narrow typed rescue or failure boundary, fully resealed attacks, and the
repository phase.  No diagnostic is promoted into the central ``(GK)``
obligation.
"""

from __future__ import annotations

import builtins
from dataclasses import replace
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import circuit_geometry as geometry  # noqa: E402
from apoly import fiber_detector_sieve as sieve  # noqa: E402


if len(sys.argv) != 1:
    raise SystemExit("exp111 accepts no arguments")


PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}", flush=True)


def check(label: str, condition: bool, detail: object = "") -> None:
    global PASS
    if not bool(condition):
        raise AssertionError(f"{label}: {detail!r}")
    PASS += 1
    suffix = "" if detail == "" else f" -- {detail}"
    print(f"  [PASS] {label}{suffix}", flush=True)


def file_digest(relative: str) -> str:
    return hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()


def json_digest(value: object, *, sort_keys: bool = True) -> str:
    return hashlib.sha256(json.dumps(
        value, sort_keys=sort_keys, separators=(",", ":"),
    ).encode()).hexdigest()


def facts(unit: sieve.DetectorUnitResult) -> dict[str, str]:
    return dict(unit.witness.exact_facts)


def matrix(unit: sieve.DetectorUnitResult,
           name: str) -> sieve.FrozenIntegerMatrix:
    return next(row.matrix for row in unit.witness.matrices if row.name == name)


def reseal_witness(value: sieve.DetectorWitness) -> sieve.DetectorWitness:
    return replace(value, witness_digest=sieve._digest(value.canonical_payload))


def reseal_unit(value: sieve.DetectorUnitResult) -> sieve.DetectorUnitResult:
    return replace(value, unit_digest=sieve._digest(value.canonical_payload))


def reseal_aggregate(value: sieve.FiberDetectorSieve
                     ) -> sieve.FiberDetectorSieve:
    return replace(value, aggregate_digest=sieve._digest(value.canonical_payload))


def reseal_work95_binding(value: sieve.Work95ReviewedBinding
                          ) -> sieve.Work95ReviewedBinding:
    return replace(value, binding_digest=sieve._digest(value.canonical_payload))


def altered_digest(value: str) -> str:
    return ("0" if value[0] != "0" else "1") + value[1:]


def reseal_register_row(value: sieve.CreativeRegisterRow
                        ) -> sieve.CreativeRegisterRow:
    return replace(value, row_digest=sieve._digest(value.canonical_payload))


def reseal_register(value: sieve.CreativeRegisterContract
                    ) -> sieve.CreativeRegisterContract:
    return replace(value, contract_digest=sieve._digest(value.canonical_payload))


print("Experiment 111 -- typed detector and rescue sieve", flush=True)


section("A. Frozen allocation, sources, and six-way accounting")

report = sieve.build_fiber_detector_sieve()
units = {row.unit_id: row for row in report.units}
expected_ids = (
    "assoc-1", "assoc-2", "share-1", "pit-1", "pit-2",
    "squier-1", "squier-2", "fi-1", "mono-1", "mono-2",
    "spatial-1", "kz-1", "hh-1", "matroid-1", "matroid-2",
)
check("A1 the complete Work-96 aggregate replays", report.verifies())
check("A2 all fifteen preregistered units occur once and in frozen order",
      tuple(units) == expected_ids and len(units) == 15)
check("A3 all fifteen static source pins verify",
      len(report.source_pins) == 15 and all(row.verifies()
                                            for row in report.source_pins))
binding = report.work95_binding
check("A4 the Work-95 dependency is frozen at its reviewed repository phase",
      type(binding) is sieve.Work95ReviewedBinding
      and binding.verifies()
      and binding == sieve.build_work95_reviewed_binding()
      and binding.polygraphic_source_sha256
      == sieve.FROZEN_WORK95_POLYGRAPHIC_SHA256
      and binding.labelled_source_sha256
      == sieve.FROZEN_WORK95_LABELLED_SHA256
      and binding.pac_certificate_digest
      == sieve.FROZEN_WORK95_PAC_CERTIFICATE_DIGEST
      and binding.geometric_certificate_digest
      == sieve.FROZEN_WORK95_GEOMETRIC_CERTIFICATE_DIGEST
      and binding.labelled_aggregate_digest
      == sieve.FROZEN_WORK95_LABELLED_AGGREGATE_DIGEST
      and binding.freeze_status == sieve.FROZEN_WORK95_REVIEW_STATUS)
register = report.creative_register
check("A5 the exact Audit-4 Section-8 creative register replays",
      register.verifies()
      and register == sieve.build_creative_register_contract()
      and register.source_sha256 == file_digest("audit-4.md"))
check("A6 the register has all ten exact first-map/success/kill rows",
      len(register.rows) == 10
      and all(row.first_required_map and row.success_signal
              and row.early_kill_signal and row.verifies()
              for row in register.rows))
check("A7 the register assigns all fifteen owner IDs exactly once",
      tuple(identifier for row in register.rows
            for identifier in row.owner_unit_ids) == expected_ids)
check("A8 every unit retains its Work-79 objective and capped attack",
      all(row.maximum_work.startswith("one capped source/hypothesis check")
          and row.required_attack.startswith("one preregistered")
          for row in report.units))
register_by_unit = {
    identifier: row for row in register.rows for identifier in row.owner_unit_ids
}
check("A9 every unit binds its exact Section-8 relation-row digest",
      all(row.candidate_relation == register_by_unit[row.unit_id].relation
          and row.creative_register_row_digest
          == register_by_unit[row.unit_id].row_digest
          for row in report.units))
check("A10 every unit records first-map, success, and early-kill outcomes",
      all(row.first_required_map_result.startswith((
              "constructed:", "modified-rescue:",
              "not-constructed:", "refuted:",
          ))
          and row.success_signal_result.startswith((
              "met:", "partial:", "not-met:", "conditional:",
          ))
          and row.early_kill_signal_result.startswith((
              "triggered:", "not-triggered:",
          ))
          for row in report.units))
check("A11 exactly ten Detour relations are covered with the frozen 5+5 split",
      len(report.relation_counts) == 10
      and sorted(count for _, count in report.relation_counts)
      == [1] * 5 + [2] * 5)
check("A12 all six detector panels are represented",
      len(report.panel_counts) == 6
      and sum(count for _, count in report.panel_counts) == 15)
expected_dispositions = (
    (sieve.DetectorDisposition.PROVED_MAP.value, 2),
    (sieve.DetectorDisposition.COMPUTED_MAP.value, 5),
    (sieve.DetectorDisposition.FINITE_EVIDENCE.value, 1),
    (sieve.DetectorDisposition.CONDITIONAL_BRIDGE.value, 1),
    (sieve.DetectorDisposition.EXACT_OBSTRUCTION.value, 3),
    (sieve.DetectorDisposition.REJECTED_TYPE_MISMATCH.value, 3),
)
check("A13 the disposition histogram is exactly 2/5/1/1/3/3",
      report.disposition_counts == expected_dispositions)
check("A14 the seven positive classifications are typed diagnostics",
      report.typed_map_unit_ids
      == ("assoc-1", "assoc-2", "share-1", "fi-1",
          "mono-1", "kz-1", "matroid-2"))
check("A15 matroid-2 is the sole successful new central detector",
      report.successful_central_detector_unit_ids == ("matroid-2",)
      and units["matroid-2"].central_effect.startswith("successful detector:"))
check("A16 no detector is promoted into a theorem or ledger verdict",
      report.theorem_ledger_promotion_unit_ids == ()
      and report.prior_verdict_update_unit_ids == ())
check("A17 all other detector units have no central effect",
      all(row.central_effect.startswith("none:")
          for row in report.units if row.unit_id != "matroid-2"))
check("A18 no earlier verdict or frozen move presentation was reopened",
      report.earlier_verdict_reopened is False)
check("A19 all units are complete and remain within the frozen budget",
      report.all_units_within_budget is True
      and all(row.source_ids
              and type(row.witness) is sieve.DetectorWitness
              and row.witness.attack_rejected
              and type(row.disposition) is sieve.DetectorDisposition
              for row in report.units)
      and units["squier-2"].source_ids
      == ("work72-squier-loop", "work95-reviewed")
      and units["fi-1"].source_ids == ("work95-reviewed",)
      and units["mono-2"].source_ids
      == ("work71-cluster-moduli", "work95-reviewed")
      and sum(row.source_ids.count("work95-reviewed")
              for row in report.units) == 3)


section("B. Associahedral maps and their exact boundary")

assoc1, assoc2 = units["assoc-1"], units["assoc-2"]
check("B1 assoc-1 is the exact Work-69 computed map",
      assoc1.disposition is sieve.DetectorDisposition.COMPUTED_MAP
      and assoc1.witness.kind is sieve.WitnessKind.TYPED_MAP)
check("B2 the three assoc-1 map ranks are exactly 8, 3, and 0",
      tuple(matrix(assoc1, name).rank_over_qq for name in (
          "cycles-to-raw", "cycles-to-compressed", "cycles-to-minimal",
      )) == (8, 3, 0))
check("B3 the missing interface-local Gap map remains explicit",
      "not a map into any interface-local Gap_(b,I)" in assoc1.exact_nonclaim)
check("B4 assoc-2 is the chosen-root/site computed rescue",
      assoc2.disposition is sieve.DetectorDisposition.COMPUTED_MAP
      and assoc2.witness.identifier == "assoc-chosen-root-site-rescue")
check("B5 its degreewise matrices have exact ranks 5, 5, and 1",
      tuple(matrix(assoc2, name).rank_over_qq for name in (
          "ear-f0", "ear-f1", "ear-f2",
      )) == (5, 5, 1))
check("B6 the root, site, cellularity, and defect naturality are retained",
      facts(assoc2)["source-root-edge"] == "(0, 1)"
      and facts(assoc2)["insertion-site"] == "2"
      and facts(assoc2)["ear-cellular-map"] == "True"
      and facts(assoc2)["ear-defects-natural"] == "True")
check("B7 erasing root/site is the rejected adversarial attack",
      assoc2.witness.attack_rejected
      and "root/site" in assoc2.witness.adversarial_attack)
check("B8 the rescue still denies a Gap encoder and unchosen family",
      "no map into a local Gap_(b,I)" in assoc2.exact_nonclaim
      and "unchosen natural family" in assoc2.exact_nonclaim)


section("C. Sharing and the two PIT exits")

share, pit1, pit2 = units["share-1"], units["pit-1"], units["pit-2"]
check("C1 share-1 is the general charged forgetful proved map",
      share.disposition is sieve.DetectorDisposition.PROVED_MAP
      and share.witness.identifier == "charged-forgetful-expansion")
check("C2 the p3 control charges all eight expanded active faces",
      facts(share)["source-node-records"] == "9"
      and facts(share)["circuit-operations"] == "5"
      and facts(share)["charged-expansion-active-faces"] == "8")
check("C3 Phi and the occurrence-section square both commute",
      facts(share)["evaluator-commutes"] == "True"
      and facts(share)["occurrence-section-commutes"] == "True")
check("C4 the nonpoint fanout control still loses four vertices",
      facts(share)["lost-naively-shared-Newton-vertices"] == "4"
      and share.witness.attack_rejected)
check("C5 no five-way size identification is claimed",
      all(word in share.exact_nonclaim for word in (
          "proof-DAG", "EF", "operation", "face", "move-distance",
      )))
check("C6 pit-1 is the unchanged-flat exact obstruction",
      pit1.disposition is sieve.DetectorDisposition.EXACT_OBSTRUCTION
      and facts(pit1)["polynomial-flat-output-encoder"] == "False")
flat = geometry.flat_encoder_boundary()
check("C7 the obstruction is backed by the all-n theorem, not a cutoff",
      flat.verify()
      and facts(pit1)["asymptotic-theorem"] == flat.asymptotic_theorem
      and "2**n" in facts(pit1)["all-n-target-lower-bound"])
check("C8 scalar PIT equivalence is retained only as a positive control",
      facts(pit1)["scalar-PIT-positive-control"] == "True"
      and "do not supply geometry" in pit1.exact_nonclaim)
check("C9 pit-2 is the succinct conditional bridge",
      pit2.disposition is sieve.DetectorDisposition.CONDITIONAL_BRIDGE
      and pit2.witness.identifier == "pit-succinct-circuit-macroball")
check("C10 the succinct evaluator and charged forgetful map are exact",
      facts(pit2)["exact-evaluator"] == "True"
      and facts(pit2)["exact-forgetful-expansion"] == "True"
      and facts(pit2)["expansion-size-charged"] == "True")
partial = geometry.PITConnectivityEvidence(
    True, True, False, False, True, False,
)
all_true = geometry.PITConnectivityEvidence(True, True, True, True, True, True)
check("C11 the actual partial premise record is inactive",
      not geometry.pit_connectivity_boundary(partial).implication_active)
check("C12 the conditional activates only when all six premises are assumed",
      geometry.pit_connectivity_boundary(all_true).implication_active)
check("C13 deleting one premise deactivates the conditional",
      not geometry.pit_connectivity_boundary(replace(
          all_true, evaluator_commutation=False,
      )).implication_active
      and pit2.witness.attack_rejected)
check("C14 all remaining move/connectivity/certificate debts are named",
      all(fragment in pit2.witness.first_missing_map for fragment in (
          "local circuit moves", "geometric lifts", "kernel completeness",
          "connectivity-certificate bound",
      )))


section("D. Squier and honest finite-pointed labels")

squier1, squier2, fi = units["squier-1"], units["squier-2"], units["fi-1"]
check("D1 squier-1 remains finite evidence only",
      squier1.disposition is sieve.DetectorDisposition.FINITE_EVIDENCE)
check("D2 the ground loop is primitive H1=Z and its repair kills H1",
      facts(squier1)["current-H1-rank"] == "1"
      and facts(squier1)["separator-pairing"] in ("-1", "1")
      and facts(squier1)["repaired-H1-rank"] == "0")
check("D3 squier-2 records the exact filler obstruction",
      squier2.disposition is sieve.DetectorDisposition.EXACT_OBSTRUCTION
      and facts(squier2)["before-H1-rank"] == "1"
      and facts(squier2)["after-H1-rank"] == "0")
check("D4 no persistent labelled/context family is inferred",
      "raw occurrence inclusion" in squier2.witness.first_missing_map
      and "persistent Squier class" in squier2.exact_nonclaim)
check("D5 fi-1 is a proved map on the exact FI_*^str category",
      fi.disposition is sieve.DetectorDisposition.PROVED_MAP
      and tuple(matrix(fi, name).rank_over_qq for name in ("F0", "F1", "F2"))
      == (3, 3, 1))
check("D6 generic identity, composition, and chain laws are executable",
      all(facts(fi)[name] == "True" for name in (
          "identity-law", "composition-law", "chain-naturality",
      )))
check("D7 representation stability remains unclaimed",
      facts(fi)["representation-stability"] == "False"
      and "representation stability" in fi.exact_nonclaim)


section("E. Monodromy, spatial input debt, KZ rescue, and HH kill control")

mono1, mono2 = units["mono-1"], units["mono-2"]
spatial, kz, hh = units["spatial-1"], units["kz-1"], units["hh-1"]
check("E1 mono-1 is a nontrivial computed rank-two local system",
      mono1.disposition is sieve.DetectorDisposition.COMPUTED_MAP
      and facts(mono1)["local-system-rank"] == "2"
      and facts(mono1)["refinement-changed"] == "True")
check("E2 mono-1 explicitly stops before G_total generator naturality",
      "not yet a functor on Work95 geometric move generators"
      in mono1.exact_nonclaim)
check("E3 mono-2 rejects the missing common realization functor",
      mono2.disposition is sieve.DetectorDisposition.REJECTED_TYPE_MISMATCH
      and "naturality square" in mono2.witness.first_missing_map)
check("E4 spatial-1 is the exact current-input obstruction",
      spatial.disposition is sieve.DetectorDisposition.EXACT_OBSTRUCTION
      and int(facts(spatial)["missing-data-count"]) > 0
      and facts(spatial)["spectrum-constructed"] == "False")
check("E5 the spatial result is not a universal no-spectrum theorem",
      "not a theorem that no spatial refinement" in spatial.exact_nonclaim)
check("E6 kz-1 is the modified Legendre hypergeometric computed rescue",
      kz.disposition is sieve.DetectorDisposition.COMPUTED_MAP
      and kz.witness.identifier == "legendre-hypergeometric-rescue")
check("E7 its exact nonidentity intertwiner has full rank",
      matrix(kz, "nonidentity-intertwiner").rank_over_qq == 2
      and matrix(kz, "nonidentity-intertwiner").entries
      != ((1, 0), (0, 1)))
check("E8 Picard-Fuchs and projective intertwining checks both pass",
      facts(kz)["exact-Picard-Fuchs-identity"] == "True"
      and facts(kz)["projective-intertwining"] == "True")
check("E9 no KZ connection, conformal block, or tensor functor is claimed",
      all(word in kz.exact_nonclaim for word in (
          "KZ connection", "conformal-block", "tensor compatibility",
      )))
check("E10 hh-1 is rejected at the presentation/cochain type boundary",
      hh.disposition is sieve.DetectorDisposition.REJECTED_TYPE_MISMATCH
      and "degree-preserving cochain map" in hh.witness.first_missing_map)
check("E11 the nonzero square cochain is killed by zero HH3",
      facts(hh)["square-cochain-nonzero"] == "True"
      and facts(hh)["HH3-obstruction-zero"] == "True"
      and hh.witness.attack_rejected)


section("F. Matroid rejection and the Work-87 face-composition shadow")

mat1, mat2 = units["matroid-1"], units["matroid-2"]
check("F1 matroid-1 rejects the absent natural rigidity-to-cycle map",
      mat1.disposition is sieve.DetectorDisposition.REJECTED_TYPE_MISMATCH
      and "ground-set-to-flip-cycle map" in mat1.witness.first_missing_map)
check("F2 matroid-2 is the computed Work-87 endpoint/profile shadow",
      mat2.disposition is sieve.DetectorDisposition.COMPUTED_MAP
      and mat2.witness.identifier == "face-composition-represented-matroid")
k0 = matrix(mat2, "K0-face-columns")
g0 = matrix(mat2, "Gempty-face-columns")
mutated = matrix(mat2, "mutated-Gempty-face-columns")
check("F3 K0 has four columns (1,0) and rational rank one",
      k0.entries == ((1, 1, 1, 1), (0, 0, 0, 0))
      and int(sp.Matrix(k0.entries).rank()) == k0.rank_over_qq == 1)
check("F4 G(empty) has two (1,2), two (1,1), and rank two",
      tuple(zip(*g0.entries)) == ((1, 2), (1, 2), (1, 1), (1, 1))
      and int(sp.Matrix(g0.entries).rank()) == g0.rank_over_qq == 2)
check("F5 the map factors through the oriented face-label profile",
      facts(mat2)["factors-through-oriented-face-label-profile"] == "True")
check("F6 all four vertical schemas use literal semantic boundary",
      facts(mat2)["vertical-schema-count"] == "4"
      and facts(mat2)["vertical-literal-boundary-factor"] == "True")
check("F7 both structural equations use total face/label transport",
      facts(mat2)["structural-equation-count"] == "2"
      and facts(mat2)["structural-total-face-label-factor"] == "True")
check("F8 the resulting matroid is conserved up to ground-set relabelling",
      facts(mat2)["conserved-up-to-ground-set-relabeling"] == "True")
check("F9 a one-vertex face-label mutation changes the serialized columns",
      mutated != g0 and mat2.witness.attack_rejected)
check("F10 the result is not promoted to Work-77 Hodge rigidity",
      "not the Work77 rigidity/Hodge bridge" in mat2.exact_nonclaim)


section("G. Fully resealed adversarial mutations")

base = units["matroid-2"]
bad_matrix = sieve.FrozenIntegerMatrix(
    g0.nrows, g0.ncols,
    (g0.entries[0], g0.entries[1][:-1] + (g0.entries[1][-1] + 1,)),
)
named = next(row for row in base.witness.matrices
             if row.name == "Gempty-face-columns")
bad_named = replace(named, matrix=bad_matrix)
bad_matrices = tuple(bad_named if row.name == named.name else row
                     for row in base.witness.matrices)
bad_witness = reseal_witness(replace(
    base.witness, matrices=bad_matrices, witness_digest="",
))
bad_unit = reseal_unit(replace(
    base, witness=bad_witness, unit_digest="",
))
check("G1 a shape-valid resealed endpoint matrix mutation is rejected",
      bad_matrix.verifies_shape() and bad_witness.verifies_shape()
      and not bad_unit.verifies())

bad_disposition = reseal_unit(replace(
    base, disposition=sieve.DetectorDisposition.PROVED_MAP, unit_digest="",
))
check("G2 a fully resealed disposition promotion is rejected",
      not bad_disposition.verifies())

bad_attack = reseal_witness(replace(
    base.witness, attack_rejected=False, witness_digest="",
))
bad_attack_unit = reseal_unit(replace(
    base, witness=bad_attack, unit_digest="",
))
check("G3 a fully resealed failed adversarial control is rejected",
      not bad_attack.verifies_shape() and not bad_attack_unit.verifies())


class WitnessDuck:
    witness_digest = base.witness.witness_digest

    def verifies_shape(self) -> bool:
        return True

    def __eq__(self, other: object) -> bool:
        return True


duck_unit = reseal_unit(replace(
    base, witness=WitnessDuck(), unit_digest="",  # type: ignore[arg-type]
))
check("G4 an equality/verifier duck cannot replace a unit witness",
      not duck_unit.verifies())


class UnitDuck:
    unit_digest = report.units[0].unit_digest

    def verifies(self) -> bool:
        return True

    def __eq__(self, other: object) -> bool:
        return True


duck_aggregate = reseal_aggregate(replace(
    report, units=(UnitDuck(),) + report.units[1:],  # type: ignore[arg-type]
    aggregate_digest="",
))
check("G5 an equality/verifier duck cannot replace an aggregate unit",
      not duck_aggregate.verifies())


class SourcePinDuck:
    identifier = report.source_pins[0].identifier
    module = report.source_pins[0].module
    artifact = report.source_pins[0].artifact
    source_sha256 = report.source_pins[0].source_sha256
    role = report.source_pins[0].role

    def verifies(self) -> bool:
        return True

    def __eq__(self, other: object) -> bool:
        return True


duck_pin_aggregate = reseal_aggregate(replace(
    report,
    source_pins=(SourcePinDuck(),) + report.source_pins[1:],  # type: ignore[arg-type]
    aggregate_digest="",
))
check("G6 an equality/verifier duck cannot replace a source pin",
      not duck_pin_aggregate.verifies())


class BindingDuck:
    binding_digest = report.work95_binding.binding_digest

    def verifies(self) -> bool:
        return True

    def __eq__(self, other: object) -> bool:
        return True


duck_binding_aggregate = reseal_aggregate(replace(
    report, work95_binding=BindingDuck(),  # type: ignore[arg-type]
    aggregate_digest="",
))
binding_mutations = (
    reseal_work95_binding(replace(
        binding,
        polygraphic_source_sha256=altered_digest(
            binding.polygraphic_source_sha256
        ),
        binding_digest="",
    )),
    reseal_work95_binding(replace(
        binding,
        pac_certificate_digest=altered_digest(binding.pac_certificate_digest),
        geometric_certificate_digest=altered_digest(
            binding.geometric_certificate_digest
        ),
        binding_digest="",
    )),
    reseal_work95_binding(replace(
        binding,
        labelled_aggregate_digest=altered_digest(
            binding.labelled_aggregate_digest
        ),
        binding_digest="",
    )),
    reseal_work95_binding(replace(
        binding,
        freeze_status="dynamic-pending-work95-final-review",
        binding_digest="",
    )),
)
binding_mutation_aggregates = tuple(reseal_aggregate(replace(
    report, work95_binding=value, aggregate_digest="",
)) for value in binding_mutations)
check("G7 Work-95 binding type, source, certificates, and phase fail closed",
      not duck_binding_aggregate.verifies()
      and all(not value.verifies() for value in binding_mutations)
      and all(not value.verifies() for value in binding_mutation_aggregates))

reordered = reseal_aggregate(replace(
    report, units=tuple(reversed(report.units)), aggregate_digest="",
))
check("G8 a fully resealed unit-order mutation is rejected",
      not reordered.verifies())

bad_pin = replace(report.source_pins[0], role="forged role")
bad_pin_aggregate = reseal_aggregate(replace(
    report, source_pins=(bad_pin,) + report.source_pins[1:],
    aggregate_digest="",
))
check("G9 all five source-pin fields are bound by replay and aggregate seal",
      not bad_pin.verifies() and not bad_pin_aggregate.verifies())

foreign_import_calls: list[str] = []
original_import = builtins.__import__


def guarded_import(name: str, *args: object, **kwargs: object) -> object:
    if name == "work96_forbidden_side_effect":
        foreign_import_calls.append(name)
    return original_import(name, *args, **kwargs)


foreign_module_pin = replace(
    report.source_pins[0], module="work96_forbidden_side_effect",
)
try:
    builtins.__import__ = guarded_import
    foreign_module_result = foreign_module_pin.verifies()
finally:
    builtins.__import__ = original_import
check("G10 noncanonical pin metadata is rejected before any foreign import",
      not foreign_module_result and foreign_import_calls == [])

bad_central = reseal_aggregate(replace(
    report, theorem_ledger_promotion_unit_ids=("assoc-1",),
    aggregate_digest="",
))
check("G11 a resealed theorem/ledger-promotion forgery is rejected",
      not bad_central.verifies())

bad_effect = reseal_unit(replace(
    units["assoc-1"],
    central_effect="successful detector: forged central effect",
    unit_digest="",
))
check("G12 a resealed per-unit central-effect forgery is rejected",
      not bad_effect.verifies())

try:
    sieve.build_detector_unit(1)  # type: ignore[arg-type]
except TypeError:
    nonstring_rejected = True
else:
    nonstring_rejected = False
check("G13 the public unit API fails closed on foreign identifier types",
      nonstring_rejected)


class EqualitySignalDuck:
    def __bool__(self) -> bool:
        return True

    def __eq__(self, other: object) -> bool:
        return True

    def __repr__(self) -> str:
        return "EqualitySignalDuck()"


register_row = register.rows[0]
changed_register_row = reseal_register_row(replace(
    register_row,
    first_required_map=register_row.first_required_map + " [forged]",
    row_digest="",
))
changed_register = reseal_register(replace(
    register, rows=(changed_register_row,) + register.rows[1:],
    contract_digest="",
))
changed_register_aggregate = reseal_aggregate(replace(
    report, creative_register=changed_register, aggregate_digest="",
))
check("G14 an exact-string Section-8 criterion mutation is rejected",
      not changed_register_row.verifies()
      and not changed_register.verifies()
      and not changed_register_aggregate.verifies())

bad_signal_row = reseal_register_row(replace(
    register_row,
    success_signal=EqualitySignalDuck(),  # type: ignore[arg-type]
    row_digest="",
))
bad_signal_contract = reseal_register(replace(
    register, rows=(bad_signal_row,) + register.rows[1:], contract_digest="",
))
bad_signal_aggregate = reseal_aggregate(replace(
    report, creative_register=bad_signal_contract, aggregate_digest="",
))
check("G15 a resealed equality-duck success signal is rejected at every layer",
      not bad_signal_row.verifies()
      and not bad_signal_contract.verifies()
      and not bad_signal_aggregate.verifies())


class RegisterRowDuck:
    row_digest = register.rows[0].row_digest

    def verifies(self) -> bool:
        return True

    def __eq__(self, other: object) -> bool:
        return True


bad_row_contract = reseal_register(replace(
    register,
    rows=(RegisterRowDuck(),) + register.rows[1:],  # type: ignore[arg-type]
    contract_digest="",
))
bad_row_aggregate = reseal_aggregate(replace(
    report, creative_register=bad_row_contract, aggregate_digest="",
))
check("G16 a resealed verifier/equality duck cannot replace a register row",
      not bad_row_contract.verifies() and not bad_row_aggregate.verifies())


class RegisterDuck:
    contract_digest = register.contract_digest

    def verifies(self) -> bool:
        return True

    def __eq__(self, other: object) -> bool:
        return True


bad_register_aggregate = reseal_aggregate(replace(
    report, creative_register=RegisterDuck(),  # type: ignore[arg-type]
    aggregate_digest="",
))
check("G17 a resealed verifier/equality duck cannot replace the register",
      not bad_register_aggregate.verifies())

changed_unit_signal = reseal_unit(replace(
    units["assoc-1"],
    success_signal_result=units["assoc-1"].success_signal_result + " [forged]",
    unit_digest="",
))
check("G18 an exact-string per-unit outcome mutation is rejected",
      not changed_unit_signal.verifies())

bad_unit_signal = reseal_unit(replace(
    units["assoc-1"],
    success_signal_result=EqualitySignalDuck(),  # type: ignore[arg-type]
    unit_digest="",
))
check("G19 a resealed equality-duck unit outcome signal is rejected",
      not bad_unit_signal.verifies())


section("H. Repository phase, artifacts, and predecessor replay")

required = (
    "apoly/fiber_detector_sieve.py",
    "experiments/exp111_fiber_detector_sieve.py",
    "work-96.md",
)
check("H1 all three primary Work-96 artifacts exist",
      all((ROOT / path).is_file() for path in required))
production = (ROOT / required[0]).read_text(encoding="utf-8")
check("H2 production uses no random, float, timeout, or numerical fallback",
      all(token not in production for token in (
          "import random", "from random", "numpy", "float(",
          "time.time", "timeout=",
      )))

ledger = json.loads((ROOT / "theorem-ledger.json").read_text(encoding="utf-8"))
records = ledger["records"]
artifact_items = list(ledger["artifact_index"].items())
check("H3 the exact inherited Work-0--95 ledger prefix remains frozen",
      json_digest(records[:100])
      == "e0a7f6c3d3f188d1e99a27c344406dd0e1215ef16be79c2b58a83eadbe60fb0f"
      and json_digest(dict(artifact_items[:100]))
      == "6adcb2ccf2af1f38168a528f6a54f517aedf6387f85b6693b2ec47ec299d2a6e"
      and json_digest(artifact_items[:100], sort_keys=False)
      == "dee2349db18b83347053d34bc59c41d0edce9481e3ce070b98ed384a3c3c5b88")

target = "geometry.detector-sieve"
records_by_id = {row["id"]: row for row in records}
planned_row = {
    "id": target,
    "status": "open",
    "object": "fifteen-unit typed detector and rescue sieve for ten Detour-derived candidate relations",
    "hypotheses": [
        "the Work-79 preregistered owner and unit IDs",
        "each proposal begins with its required typed map",
        "kill criteria and maximum effort remain binding",
    ],
    "quantifiers": "not established; planned Work 96 must complete all fifteen units and all ten relation dispositions",
    "scope": "planned bounded creative lane; a successful detector changes an earlier result only through controlled reopening and review",
    "evidence": ["audit-4.md", "audit-4-coverage.md"],
    "permitted_wording": "all ten Detour-derived relations receive a bounded typed research attempt in Work 96",
    "forbidden_wording": "a numerical resemblance, promising analogy, or bounded screen is a theorem edge or may delay the central verdict",
}
promoted_row = {
    "id": target,
    "status": "computed",
    "object": "fifteen-unit typed detector and rescue sieve for ten Detour-derived candidate relations",
    "hypotheses": [
        "the exact Work-79 fifteen-unit allocation and six-way bridge vocabulary",
        "the SHA-256-bound Audit-4 Section-8 register with exact first required map, success signal, and early kill signal for every relation",
        "the byte-pinned Works 65, 69-72, 74-77, 79-80, 83, 87, 90-91 sources and frozen Work-95 binding",
        "every unit carries one typed map, exact computation, or first type failure and one executable adversarial attack",
    ],
    "quantifiers": "exactly fifteen bounded research units covering all ten creative-register relations and all six panels; dispositions are proved-map 2, computed-map 5, finite-evidence 1, conditional-bridge 1, exact-obstruction 3, and rejected-type-mismatch 3",
    "scope": "seven narrow typed diagnostic maps; matroid-2 is the sole successful new central detector, while theorem/ledger promotions, prior-verdict updates, and discharges of M_total or (GK) are empty; the remaining results are one bounded Squier class, one six-premise PIT conditional, three exact current-data obstructions, and three rejected type mismatches",
    "evidence": list(required),
    "permitted_wording": "Work 96 completes all fifteen bounded detector units; matroid-2 is a new all-schema central detector shadow, with zero theorem/ledger promotion, prior-verdict update, or GK discharge",
    "forbidden_wording": "a narrow polygon, sharing, local-system, or matroid shadow map discharges the original Gap, geometric-natural, KZ tensor, or unrestricted-connectivity obligation",
}
planned = (
    ledger["updated_after_work"] == 95
    and records_by_id[target] == planned_row
    and ledger["artifact_index"][target]
    == ["audit-4.md", "audit-4-coverage.md"]
)
promoted = (
    ledger["updated_after_work"] >= 96
    and records_by_id[target] == promoted_row
    and ledger["artifact_index"][target] == list(required)
)
check("H4 Work 96 is only in its exact planned or promoted phase",
      planned or promoted)

coverage = (ROOT / "audit-4-coverage.md").read_text(encoding="utf-8")
stage_rows = tuple(line for line in coverage.splitlines()
                   if line.startswith("| 96 | `exp111` |"))
check("H5 coverage has exactly one phase-aware Work-96 stage row",
      len(stage_rows) == 1
      and any(word in stage_rows[0] for word in ("planned", "live", "complete")))
work = " ".join((ROOT / "work-96.md").read_text(
    encoding="utf-8").split()).replace("`", "")
check("H6 the Work log records all dispositions and central nonpromotion",
      all(fragment in work for fragment in (
          "2 proved maps", "5 computed maps", "1 finite-evidence",
          "1 conditional bridge", "3 exact obstructions",
          "3 rejected type mismatches", "sole successful new central detector",
          "zero theorem/ledger promotions", "zero prior-verdict updates",
          "does not discharge (GK)",
      )))
check("H7 the Work log ends in the exact Work-97 scope",
      all(fragment in work for fragment in (
          "Recommended next scope", "Work 97", "pi0(M_total)",
          "Work-94 double coherence", "globular coherence",
          "finite derivation type", "separately",
      )))

predecessor_paths = tuple(
    next((ROOT / "experiments").glob(f"exp{number}_*.py"))
    for number in range(94, 111)
)
predecessor_env = {
    **os.environ,
    "PATH": (
        f"{Path(sys.executable).resolve().parent}:"
        f"{os.environ.get('PATH', '')}"
    ),
}
predecessor_runs = tuple(subprocess.run(
    [sys.executable, str(path)], cwd=ROOT, text=True,
    stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
    env=predecessor_env,
) for path in predecessor_paths)
predecessor_failures = tuple(
    (path.name, run.returncode, run.stdout[-700:])
    for path, run in zip(predecessor_paths, predecessor_runs)
    if run.returncode != 0 or "0 FAIL" not in run.stdout
)
check("H8 every Audit-4 predecessor exp94 through exp110 passes",
      not predecessor_failures, predecessor_failures)

hashes = {path: file_digest(path) for path in required}
check("H9 every primary artifact has a distinct lowercase SHA-256",
      all(re.fullmatch(r"[0-9a-f]{64}", value) for value in hashes.values())
      and len(set(hashes.values())) == len(hashes))


section("I. Determinism and final nonclaims")

check("I1 the aggregate builder is deterministic and cached",
      sieve.build_fiber_detector_sieve() is report)
check("I2 all unit, witness, binding, source, and aggregate seals are SHA-256",
      all(re.fullmatch(r"[0-9a-f]{64}", value) for value in (
          report.aggregate_digest,
          report.creative_register.contract_digest,
          *(row.row_digest for row in report.creative_register.rows),
          report.work95_binding.binding_digest,
          *(pin.source_sha256 for pin in report.source_pins),
          *(unit.unit_digest for unit in report.units),
          *(unit.witness.witness_digest for unit in report.units),
      )))
check("I3 every unit attack is executable and retained",
      all(row.witness.attack_rejected for row in report.units))
check("I4 exact nonclaims deny equivalence, stability, redetour, and reopening",
      all(any(fragment in claim for claim in report.exact_nonclaims)
          for fragment in (
              "global equivalence", "stable range", "second detour",
              "reopens an earlier verdict", "no unit discharges (GK)",
              "independently reviewed source and certificate digests",
          )))

print("\nDisposition table", flush=True)
for row in report.units:
    print(f"  {row.unit_id:10s} {row.disposition.value:24s} {row.unit_digest}",
          flush=True)
print("\nArtifact SHA-256", flush=True)
for path, value in hashes.items():
    print(f"  {path}: {value}", flush=True)
print(f"  aggregate: {report.aggregate_digest}", flush=True)

EXPECTED_CHECKS = 101
if EXPECTED_CHECKS >= 0 and PASS != EXPECTED_CHECKS:
    raise AssertionError(f"expected {EXPECTED_CHECKS} checks, observed {PASS}")
print(f"\nSUMMARY: {PASS} PASS, 0 FAIL", flush=True)
