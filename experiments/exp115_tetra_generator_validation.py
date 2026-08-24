#!/usr/bin/env python3
"""Work-100 gate for all atomic semantic and carrier certificates."""

from __future__ import annotations

from dataclasses import replace
import hashlib
import itertools
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import arithmetic_macroball as am  # noqa: E402
from apoly import boundary_fibration as bf  # noqa: E402
from apoly import post_audit4_contracts as pc  # noqa: E402
from apoly import tetra_generator_validation as tv  # noqa: E402


if len(sys.argv) != 1:
    raise SystemExit("exp115 accepts no arguments")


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


def rejects(thunk, exception: type[BaseException], text: str = "") -> bool:
    try:
        thunk()
    except exception as error:
        return not text or text in str(error)
    return False


def reseal_semantic(
    value: tv.PhiPreservationCertificate,
) -> tv.PhiPreservationCertificate:
    return replace(value, certificate_digest=tv._sha256(value.canonical_payload))


def reseal_carrier(
    value: tv.CertifiedCarrierIdentityLift,
) -> tv.CertifiedCarrierIdentityLift:
    return replace(value, certificate_digest=tv._sha256(value.canonical_payload))


def reseal_disposition(
    value: tv.GeneratorValidationDisposition,
) -> tv.GeneratorValidationDisposition:
    return replace(value, disposition_digest=tv._sha256(value.canonical_payload))


def reseal_report(
    value: tv.AtomicGeneratorValidationReport,
) -> tv.AtomicGeneratorValidationReport:
    return replace(value, report_digest=tv._sha256(value.canonical_payload))


def independent_products(bits: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(
        bits[cycle[0]] * bits[cycle[1]] * bits[cycle[2]]
        for cycle in pc.TETRA_FACES
    )


print("Experiment 115 -- Work-100 tetra-generator validation gate")

report = tv.build_atomic_generator_validation()
contract = pc.build_post_audit4_contract()
universe = contract.universe


section("A. Complete atomic validation aggregate")

check("A1 the complete Work-100 report verifies", report.verifies())
check("A2 the exact Work-99 contract remains its source",
      report.contract_digest == contract.contract_digest
      == tv.WORK99_CONTRACT_DIGEST)
check("A3 the exact finite universe remains bound",
      report.universe_digest == universe.universe_digest)
check("A4 the Work-99 production source byte pin remains exact",
      report.work99_source_sha256 == tv.WORK99_SOURCE_SHA256)
check("A5 every one of the sixteen universe generators has one disposition",
      len(report.dispositions) == len(universe.generators) == 16
      and tuple(row.generator_identifier for row in report.dispositions)
      == tuple(row.identifier for row in universe.generators))
check("A6 all sixteen semantic classifications are proved exact facewise",
      report.semantic_proved_count == 16
      and all(row.semantic_status
              is tv.SemanticValidationStatus.PROVED_EXACT_FACEWISE
              for row in report.dispositions))
check("A7 all sixteen carrier classifications are certified identity lifts",
      report.carrier_proved_count == 16
      and all(row.carrier_status
              is tv.CarrierValidationStatus.PROVED_CERTIFIED_IDENTITY_LIFT
              for row in report.dispositions))
check("A8 the accepted/rejected partition is total and disjoint",
      report.accepted_count == 16
      and report.accepted_generator_identifiers
      == tuple(row.identifier for row in universe.generators)
      and report.rejected_generator_identifiers == ())
check("A9 exactly the first two Work-99 obligations are discharged",
      report.work99_obligations_discharged
      == universe.downstream_obligations[:2])
check("A10 exactly the Work-101 obligations remain",
      report.retained_obligations == universe.downstream_obligations[2:])


section("B. Independent face-by-face semantic reconstruction")

all_face_rows = tuple(
    face
    for disposition in report.dispositions
    for face in disposition.semantic.face_audits
)
check("B1 every disposition carries exactly four ordered face audits",
      len(all_face_rows) == 16 * 4
      and all(tuple(row.face_identifier for row in disposition.semantic.face_audits)
              == (0, 1, 2, 3) for disposition in report.dispositions))
check("B2 all 64 source and target face products are literal zero",
      all(row.source_product_srepr == row.target_product_srepr == "Integer(0)"
          for row in all_face_rows))
check("B3 an independent integer multiplication audit agrees for every source",
      all(independent_products(generator.lower_bits) == (0, 0, 0, 0)
          for generator in universe.generators))
check("B4 an independent integer multiplication audit agrees for every target",
      all(independent_products(generator.upper_bits) == (0, 0, 0, 0)
          for generator in universe.generators))
check("B5 each changed vertex occurs in exactly three tetrahedral faces",
      all(sum(row.changed_vertex_incident for row in disposition.semantic.face_audits) == 3
          for disposition in report.dispositions))
check("B6 every changed incident face retains a distinct zero shield",
      all(row.shield_zero_vertices
          for row in all_face_rows if row.changed_vertex_incident))
check("B7 shield vertices never name the changed vertex",
      all(disposition.semantic.face_audits[face].shield_zero_vertices
          and generator.changed_vertex
          not in disposition.semantic.face_audits[face].shield_zero_vertices
          for disposition, generator in zip(report.dispositions, universe.generators)
          for face in range(4)
          if disposition.semantic.face_audits[face].changed_vertex_incident))
check("B8 source and target endpoint snapshots rebuild literally",
      all(row.semantic.source_macroball.rebuild()
          == pc.tetra_macroball(generator.lower_bits)
          and row.semantic.target_macroball.rebuild()
          == pc.tetra_macroball(generator.upper_bits)
          for row, generator in zip(report.dispositions, universe.generators)))
check("B9 direct Work-80 Phi recomputation is zero at every endpoint",
      all(am.phi_semantic(row.semantic.source_macroball.rebuild()) == 0
          and am.phi_semantic(row.semantic.target_macroball.rebuild()) == 0
          for row in report.dispositions))
check("B10 every exact defect is zero without quotient or debt evidence",
      all(row.semantic.defect_srepr == "Integer(0)"
          and row.semantic.forward_facewise_equal
          and row.semantic.reverse_facewise_equal
          for row in report.dispositions))
check("B11 all semantic certificate digests are distinct",
      len({row.semantic.certificate_digest for row in report.dispositions}) == 16)
check("B12 every semantic certificate independently replays",
      all(row.semantic.verifies() for row in report.dispositions))


section("C. Independent certified-carrier identity reconstruction")

check("C1 every lift retains two independently verified certified fibres",
      all(row.carrier.source.verifies() and row.carrier.target.verifies()
          for row in report.dispositions))
check("C2 every lift retains two independently verified certified roots",
      all(row.carrier.source.root_ball.verifies()
          and row.carrier.target.root_ball.verifies()
          for row in report.dispositions))
check("C3 source and target abstract carriers are literally equal per edge",
      all(row.carrier.source.carrier == row.carrier.target.carrier
          == row.carrier.common_carrier for row in report.dispositions))
check("C4 every edge uses the same fixed tetrahedral carrier digest",
      len({row.carrier.common_carrier_digest for row in report.dispositions}) == 1
      and report.dispositions[0].carrier.common_carrier_digest
      == contract.baseline.common_carrier_digest)
check("C5 the identity map is total on every carrier vertex set",
      all(tuple(left for left, _ in row.carrier.identity_vertex_map)
          == tuple(sorted({vertex for tetrahedron in row.carrier.common_carrier.tetrahedra
                           for vertex in tetrahedron}))
          and all(left == right for left, right in row.carrier.identity_vertex_map)
          for row in report.dispositions))
check("C6 every oriented tetrahedron is fixed literally",
      all(row.carrier.common_oriented_tetrahedra
          == row.carrier.source.current.oriented_tetrahedra
          == row.carrier.target.current.oriented_tetrahedra
          for row in report.dispositions))
check("C7 every signed boundary chain is fixed literally",
      all(row.carrier.common_boundary_chain
          == row.carrier.source.current.boundary_chain
          == row.carrier.target.current.boundary_chain
          for row in report.dispositions))
check("C8 every source/target boundary-code registry is identical",
      all(row.carrier.source.base.boundary_codes
          == row.carrier.target.base.boundary_codes
          for row in report.dispositions))
check("C9 exactly one semantic decoration code changes per edge",
      all(len(row.carrier.changed_decoration_codes) == 1
          for row in report.dispositions))
check("C10 the changed decoration code is exactly the changed semantic vertex",
      all(next(code.code for code in row.carrier.source.base.boundary_codes
               if code.sort == "semantic"
               and code.source_identifier == generator.changed_vertex)
          == row.carrier.changed_decoration_codes[0]
          for row, generator in zip(report.dispositions, universe.generators)))
check("C11 mesh and interior decorations remain literal fixed data",
      all(row.carrier.mesh_decorations_fixed
          and row.carrier.interior_decorations_fixed
          and row.carrier.source.current.decorations.mesh_policies
          == row.carrier.target.current.decorations.mesh_policies
          and row.carrier.source.current.decorations.interior_policies
          == row.carrier.target.current.decorations.interior_policies
          for row in report.dispositions))
check("C12 every identity lift replays in both directions",
      all(row.carrier.forward_identity_replay
          and row.carrier.reverse_identity_replay
          for row in report.dispositions))
check("C13 every lift is bound to its semantic certificate",
      all(row.carrier.semantic_certificate_digest
          == row.semantic.certificate_digest for row in report.dispositions))
check("C14 all carrier certificate digests are distinct",
      len({row.carrier.certificate_digest for row in report.dispositions}) == 16)
check("C15 every carrier certificate independently replays",
      all(row.carrier.verifies(row.semantic) for row in report.dispositions))


section("D. Canonical certificate commitments and scope")

vector = tuple(
    (row.semantic.certificate_digest,
     row.carrier.certificate_digest,
     row.disposition_digest)
    for row in report.dispositions
)
vector_digest = hashlib.sha256(json.dumps(
    vector, separators=(",", ":")
).encode("ascii")).hexdigest()
check("D1 the ordered 16-row certificate vector is frozen",
      vector_digest
      == "60a381286d7590d82f0a20b73d42ca235b6680c3f4433ae371ae43f61620a288")
check("D2 the complete report digest is frozen",
      report.report_digest
      == "d5fc7583ad17eced3a692b7ea8c302da65c4d2e3edee95eb243f34306d9637e3")
check("D3 atomic validation does not decide presentation connectivity",
      report.nonclaims[0].startswith("atomic soundness does not decide"))
check("D4 ground lifts do not manufacture a variable-context schema",
      "do not provide a variable-context schema" in report.nonclaims[1])
check("D5 accepting all atoms is not universal normalization",
      "does not prove universal normalization or kernel completeness"
      in report.nonclaims[2])
check("D6 Work 100 does not select M_total",
      report.nonclaims[3]
      == "Work100 does not select or construct the versioned M_total presentation")


section("E. Fully resealed adversarial mutations")

first = report.dispositions[0]
semantic = first.semantic
carrier = first.carrier

bad_face = replace(semantic.face_audits[0], source_product_srepr="Integer(1)")
bad_semantic = reseal_semantic(replace(
    semantic, face_audits=(bad_face,) + semantic.face_audits[1:]
))
check("E1 resealing cannot forge one face product", not bad_semantic.verifies())

incident_index = next(
    index for index, row in enumerate(semantic.face_audits)
    if row.changed_vertex_incident
)
bad_shield_row = replace(
    semantic.face_audits[incident_index], shield_zero_vertices=()
)
bad_rows = list(semantic.face_audits)
bad_rows[incident_index] = bad_shield_row
check("E2 resealing cannot remove an incident zero shield",
      not reseal_semantic(replace(
          semantic, face_audits=tuple(bad_rows)
      )).verifies())
check("E3 resealing cannot forge the total semantic defect",
      not reseal_semantic(replace(
          semantic, defect_srepr="Integer(1)"
      )).verifies())
check("E4 resealing cannot drop reverse semantic replay",
      not reseal_semantic(replace(
          semantic, reverse_facewise_equal=False
      )).verifies())
check("E5 resealing cannot replace the target endpoint snapshot",
      not reseal_semantic(replace(
          semantic, target_macroball=semantic.source_macroball
      )).verifies())

check("E6 resealing cannot truncate the identity vertex map",
      not reseal_carrier(replace(
          carrier, identity_vertex_map=carrier.identity_vertex_map[:-1]
      )).verifies(semantic))
check("E7 resealing cannot forge the common carrier digest",
      not reseal_carrier(replace(
          carrier, common_carrier_digest="0" * 64
      )).verifies(semantic))
check("E8 resealing cannot redirect the changed decoration code",
      not reseal_carrier(replace(
          carrier,
          changed_decoration_codes=(carrier.changed_decoration_codes[0] + 1,),
      )).verifies(semantic))
check("E9 resealing cannot drop fixed mesh decorations",
      not reseal_carrier(replace(
          carrier, mesh_decorations_fixed=False
      )).verifies(semantic))
check("E10 resealing cannot drop reverse identity replay",
      not reseal_carrier(replace(
          carrier, reverse_identity_replay=False
      )).verifies(semantic))
check("E11 resealing cannot bind a lift to another semantic certificate",
      not reseal_carrier(replace(
          carrier,
          semantic_certificate_digest=report.dispositions[1].semantic.certificate_digest,
      )).verifies(semantic))
check("E12 a mismatched semantic certificate is rejected at construction",
      rejects(lambda: tv.certify_carrier_identity_lift(
          universe.generators[0], report.dispositions[1].semantic
      ), ValueError, "different generator"))

bad_disposition = reseal_disposition(replace(
    first, accepted_for_work101=False
))
bad_dispositions = (bad_disposition,) + report.dispositions[1:]
check("E13 resealing cannot reject a proved row while retaining the report",
      not reseal_report(replace(
          report,
          dispositions=bad_dispositions,
          accepted_generator_identifiers=report.accepted_generator_identifiers[1:],
          rejected_generator_identifiers=(first.generator_identifier,),
          accepted_count=15,
      )).verifies())
check("E14 resealing cannot omit one generator disposition",
      not reseal_report(replace(
          report,
          dispositions=report.dispositions[:-1],
          accepted_generator_identifiers=report.accepted_generator_identifiers[:-1],
          semantic_proved_count=15,
          carrier_proved_count=15,
          accepted_count=15,
      )).verifies())
check("E15 resealing cannot claim the Work-101 debts are discharged",
      not reseal_report(replace(
          report,
          work99_obligations_discharged=universe.downstream_obligations,
          retained_obligations=(),
      )).verifies())
check("E16 resealing cannot remove the kernel-completeness nonclaim",
      not reseal_report(replace(
          report, nonclaims=report.nonclaims[:2] + report.nonclaims[3:]
      )).verifies())
check("E17 resealing cannot substitute a foreign Work-99 source hash",
      not reseal_report(replace(
          report, work99_source_sha256="0" * 64
      )).verifies())


section("F. Fresh predecessor replay")

with tempfile.TemporaryDirectory(prefix="apoly-exp115-predecessor-") as cache:
    environment = os.environ.copy()
    environment["PYTHONPYCACHEPREFIX"] = cache
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    environment["PYTHONHASHSEED"] = "0"
    predecessor = subprocess.run(
        [sys.executable, str(ROOT / "experiments/exp114_post_audit4_contracts.py")],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
check("F1 exp114 replays in a fresh external cache",
      predecessor.returncode == 0
      and predecessor.stdout.rstrip().endswith("SUMMARY: 70 PASS, 0 FAIL"),
      predecessor.stderr[-500:])
check("F2 predecessor replay emits no failure marker",
      "FAIL:" not in predecessor.stdout and not predecessor.stderr)


if PASS != 62:
    raise AssertionError(f"FAIL: expected exactly 62 checks, observed {PASS}")
print(f"\nSUMMARY: {PASS} PASS, 0 FAIL", flush=True)
