#!/usr/bin/env python3
"""Experiment 150: Work-135 witnessed operation-fold release gate."""

from __future__ import annotations

from dataclasses import replace
import ast
import hashlib
import os
from pathlib import Path
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp150 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]

try:
    import sympy as sp  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP150_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP150_REEXEC"] = "1"
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    os.execve(
        loader,
        (
            str(loader), "--library-path",
            ":".join((
                str(glibc_root / "lib64"),
                str(glibc_root / "usr/lib64"),
                str(scientific_root / "lib"),
            )),
            str(python), str(Path(__file__).resolve()),
        ),
        environment,
    )

sys.path.insert(0, str(ROOT))

from apoly import operation_fold as core  # noqa: E402
from apoly import operation_fold_review as review  # noqa: E402
from apoly import operation_fold_work135 as work  # noqa: E402


EXPECTED_CORE_SHA256 = "7763699ab64e1d21f143dfeb99d472288c97490949a31c70ef794ef3d8d348fd"
EXPECTED_ADAPTER_SHA256 = "ff5e565b4a3999a0e4f4fe29adc89486df6b7fa5dfdea3341a0156d2d59a55e0"
EXPECTED_REVIEW_SHA256 = "ac0f7b16afb0ff6b548aa94704d5c08d30a91d9fc2a738c789bfeddbfa6a987c"
EXPECTED_CHARTER_SHA256 = "853e990cbd8685a21404d376c7b43e321ddf163c2eba79703206294c7506dd34"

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
    check(label, condition, detail)
    if condition is True:
        ATTACK_PASS += 1


def tag(name: str) -> core.Tag:
    return core.Tag("experiment150", name, 1)


def build_toy_self_loop() -> core.OperationFold:
    history_id = "experiment150/toy-nary-carrier"
    sort = tag("toy-sort")
    argument = tag("argument")
    result = tag("result")
    ports = (
        core.PortDecl("in", core.PortPolarity.INPUT, sort, argument, 0),
        core.PortDecl("out", core.PortPolarity.OUTPUT, sort, result, 0),
    )
    occurrence = core._seal(core.Occurrence(
        core.OccurrenceRef(history_id, "pulse"), tag("pulse-operation"),
        tag("toy-operation-role"), ports, ("state", 7), (), None, None, (), "",
    ))
    incidence = core._seal(core.Incidence(
        core.IncidenceRef(history_id, "feedback"), tag("feedback-incidence"),
        (
            core.IncidenceEnd(
                core.PortRef(history_id, "pulse", "out", False),
                tag("producer"), 0,
            ),
            core.IncidenceEnd(
                core.PortRef(history_id, "pulse", "in", False),
                tag("consumer"), 1,
            ),
        ),
        ("induced-self-incidence",), "",
    ))
    history = core.make_history(
        history_id, tag("novel-nary-carrier"), tag("toy-presentation"),
        tag("toy-adapter"), (), (occurrence,), (incidence,),
        (core.NormalizedEncoding(tag("toy-normalizer"), ("pulse-loop",)),),
        ("experiment150/toy-control",),
    )
    stored_spec = core._seal(core.KeySpec(
        tag("stored-key"), core.KeyRole.STORED, tag("toy-adapter"),
        tag("toy-normalizer"), (tag("full-local-state"),), (), "",
    ))
    candidate_spec = core._seal(core.KeySpec(
        tag("candidate-key"), core.KeyRole.CANDIDATE, tag("toy-adapter"),
        tag("toy-normalizer"), (tag("operation-only"),), (), "",
    ))
    stored = core.make_key_assignments(
        (history,), stored_spec,
        ((occurrence.ref, (
            "pulse",
            tuple((port.local_id, port.polarity.value, port.sort,
                   port.role, port.ordinal) for port in ports),
            7,
        )),),
    )
    candidate = core.make_key_assignments(
        (history,), candidate_spec, ((occurrence.ref, ("pulse",)),),
    )
    return core.build_operation_fold(
        "experiment150/toy-fold", tag("toy-schema"), tag("toy-fold-presentation"),
        (history,), stored_spec, candidate_spec, stored, candidate, (),
        (("toy/class", (occurrence.ref,)),), tag("explicit-only"),
    )


print("Experiment 150 -- Work-135 witnessed operation-fold", flush=True)
report = work.build_work135_operation_fold_report()
independent = review.build_independent_review()
etp = report.etp_fixture.certificate.fold
scalar = report.scalar_fixture.certificate.fold


section("A. Release identity and narrow frozen boundary")
paths = (
    (ROOT / "apoly/operation_fold.py", EXPECTED_CORE_SHA256),
    (ROOT / "apoly/operation_fold_work135.py", EXPECTED_ADAPTER_SHA256),
    (ROOT / "apoly/operation_fold_review.py", EXPECTED_REVIEW_SHA256),
    (ROOT / "operation-fold-geometry.md", EXPECTED_CHARTER_SHA256),
)
check("A1 exact production, adapter, review, and charter bytes retained",
      all(hashlib.sha256(path.read_bytes()).hexdigest() == expected
          for path, expected in paths))
check("A2 exact aggregate report digest retained",
      report.digest == work.EXPECTED_REPORT_DIGEST, report.digest)
check("A3 exact three import and fourteen child seals retained",
      tuple(row.digest for row in report.imports) == work.EXPECTED_IMPORT_DIGESTS
      and work.EXPECTED_CHILD_DIGESTS == (
          *(row.digest for row in report.imports),
          report.etp_fixture.digest, report.scalar_fixture.digest,
          *(row.digest for row in report.views),
          *(row.digest for row in report.comparisons),
      ) and len(work.EXPECTED_CHILD_DIGESTS) == 14)
check("A4 aggregate verifier checks the direct changed cone",
      work.verify_work135_operation_fold_report(
          report, replay_sources=True, enforce_release_digest=True,
      ))
check("A5 production and clean-room module self-checks pass",
      work.self_check() and review.self_check())
check("A6 Work44, Work126, and Work132 are frozen, not recursively replayed",
      tuple(row.replay_policy for row in report.imports) == (
          "frozen-provenance; adapt occurrences in Work136; no recursive replay",
          "frozen-report identity plus literal selected fixture translation",
          "frozen-report identity plus literal selected fixture translation",
      ))


section("B. Generic typed quotient contract")
check("B1 both occurrence unfolds are literal source coproducts",
      len(etp.unfold.occurrence_refs) == sum(len(row.occurrences) for row in etp.histories)
      and len(scalar.unfold.occurrence_refs)
          == sum(len(row.occurrences) for row in scalar.histories))
check("B2 q is total, functional, and surjective on both fixtures",
      all(
          len(fold.quotient.occurrence_classes) == len(fold.unfold.occurrence_refs)
          and len({ref for ref, _class_id in fold.quotient.occurrence_classes})
              == len(fold.unfold.occurrence_refs)
          and {class_id for _ref, class_id in fold.quotient.occurrence_classes}
              == {row.identifier for row in fold.classes}
          for fold in (etp, scalar)
      ))
check("B3 every quotient incidence has retained source preimages",
      all(row.source_members for fold in (etp, scalar) for row in fold.incidences))
check("B4 every source incidence maps exactly once",
      all(
          len(fold.quotient.incidence_images) == len(fold.unfold.incidence_refs)
          and {source for source, _target in fold.quotient.incidence_images}
              == set(fold.unfold.incidence_refs)
          for fold in (etp, scalar)
      ))
check("B5 candidate and stored assignments remain separate exact covers",
      all(
          fold.stored_key_spec.role is core.KeyRole.STORED
          and fold.candidate_key_spec.role is core.KeyRole.CANDIDATE
          and len(fold.stored_assignments) == len(fold.candidate_assignments)
              == len(fold.unfold.occurrence_refs)
          for fold in (etp, scalar)
      ))
check("B6 display support and multiset commitments are distinct domains",
      all(
          certificate.display.support_fingerprint.kind
              != certificate.display.multiset_fingerprint.kind
          and certificate.display.support_fingerprint.sha256
              != certificate.display.multiset_fingerprint.sha256
          for certificate in (
              report.etp_fixture.certificate, report.scalar_fixture.certificate,
          )
      ))
check("B7 all ten exactness axes are explicit and no implication is imported",
      all(
          len(certificate.exactness.claims) == 10
          and certificate.exactness.certified_implication_ids == ()
          for certificate in (
              report.etp_fixture.certificate, report.scalar_fixture.certificate,
          )
      ))


section("C. Literal selected adapters and non-arrows")
etp_projection = dict(report.etp_fixture.neutral_projection)
scalar_projection = dict(report.scalar_fixture.neutral_projection)
check("C1 Work126 short/long paths remain two histories and five occurrences",
      (etp_projection["source_histories"], etp_projection["unfold_occurrences"],
       etp_projection["fold_classes"]) == (2, 5, 4))
check("C2 only the byte-identical terminal E4 step is folded",
      tuple(len(row.members) for row in etp.classes) == (1, 1, 1, 2)
      and sum(len(row.members) > 1 for row in etp.classes) == 1)
check("C3 shared endpoints manufacture no comparison cell",
      etp_projection["declared_comparison_cells"] == 0
      and "no higher comparison cell inferred from shared endpoints"
          in report.etp_fixture.certificate.retained_nonclaims)
check("C4 Work132 tree fold is the exact 9-occurrence/5-class fixture",
      (scalar_projection["unfold_occurrences"], scalar_projection["fold_classes"])
      == (9, 5))
check("C5 the tree quotient and explicit-copy DAG retain different edge counts",
      scalar_projection["quotient_incidences"] == 10
      and len(report.scalar_fixture.related_histories[0].incidences) == 9)
check("C6 the DAG has five semantic nodes plus one structural copy occurrence",
      (scalar_projection["semantic_DAG_nodes"],
       scalar_projection["explicit_copy_cells"],
       scalar_projection["explicit_DAG_occurrences"]) == (5, 1, 6))
check("C7 source/EML/direct-five remains a cospan with no target arrow",
      {row.identifier for row in report.comparisons if row.disposition == "proved"}
      == {"comparison/source-to-eml", "comparison/source-to-direct5"}
      and next(row for row in report.comparisons
               if row.identifier == "absence/eml-to-direct5").disposition
          == "not-claimed")
check("C8 no positive ETP-to-EML cross-component arrow exists",
      report.positive_cross_component_arrows == 0
      and next(row for row in report.comparisons
               if row.identifier == "absence/etp-to-eml").disposition == "absent")
check("C9 Work44 remains the exact future anchor rather than a core axiom",
      dict(report.imports[0].literal_facts)["fiber_objects"] == 50
      and dict(report.imports[0].literal_facts)["internal_occurrence_edges"] == 111
      and dict(report.imports[0].literal_facts)["native_two_cells"] == 83
      and dict(report.imports[0].literal_facts)["H2"] == "Z^21")


section("D. Independent implementation and open ontology")
review_tree = ast.parse((ROOT / "apoly/operation_fold_review.py").read_text())
review_imports = tuple(
    node.module or ""
    for node in ast.walk(review_tree) if isinstance(node, ast.ImportFrom)
) + tuple(
    alias.name for node in ast.walk(review_tree) if isinstance(node, ast.Import)
    for alias in node.names
)
check("D1 clean-room review imports no Work135 production module",
      not any("operation_fold" in name for name in review_imports), review_imports)
check("D2 independent ETP neutral projection agrees exactly",
      independent.etp_fixture.neutral_projection
          == report.etp_fixture.neutral_projection)
check("D3 independent scalar neutral projection agrees exactly",
      independent.scalar_fixture.neutral_projection
          == report.scalar_fixture.neutral_projection)
check("D4 reviewer recomputes totality, surjectivity, sigma, and incidence image",
      all((independent.etp_fixture.q_total,
           independent.etp_fixture.q_surjective,
           independent.etp_fixture.sigma_homogeneous,
           independent.etp_fixture.incidence_exact_image,
           independent.scalar_fixture.q_total,
           independent.scalar_fixture.q_surjective,
           independent.scalar_fixture.sigma_homogeneous,
           independent.scalar_fixture.incidence_exact_image)))
check("D5 clean-room review rejects all twelve focused mutations",
      len(independent.negative_controls) == 12
      and independent.all_negative_controls_rejected)
check("D6 support stays fixed while truthful source duplication changes multiset",
      independent.duplicate_support_fixed_multiset_changed)
check("D7 candidate collision is legal when no automatic merge occurs",
      independent.candidate_collision_without_merge)
toy = build_toy_self_loop()
check("D8 a novel carrier and induced self-incidence pass the generic kernel",
      core.operation_fold_valid(toy) and len(toy.incidences) == 1
      and toy.incidences[0].class_ends[0].owner_id == "toy/class"
      and toy.incidences[0].class_ends[1].owner_id == "toy/class")


section("E. Fail-closed production attacks")
invented = core._seal(core.FoldIncidence(
    "invented", scalar.incidences[0].kind,
    scalar.incidences[0].class_ends, (),
    scalar.incidences[0].source_members, "",
))
bad_incidences = core._seal(replace(
    scalar, digest="", incidences=(*scalar.incidences, invented),
))
attack("E1 invented quotient incidence is rejected",
       not core.operation_fold_valid(bad_incidences))

dropped_incidences = core._seal(replace(
    scalar, digest="", incidences=scalar.incidences[:-1],
))
attack("E2 dropped quotient incidence is rejected",
       not core.operation_fold_valid(dropped_incidences))

bad_quotient = core._seal(replace(
    scalar.quotient, digest="",
    occurrence_classes=scalar.quotient.occurrence_classes[:-1],
))
bad_mapping = core._seal(replace(scalar, digest="", quotient=bad_quotient))
attack("E3 a partial q is rejected", not core.operation_fold_valid(bad_mapping))

first_class = scalar.classes[0]
orphan = core._seal(replace(
    first_class, digest="", identifier="orphan-class",
    members=(first_class.members[0],),
))
bad_orphan = core._seal(replace(
    scalar, digest="", classes=(*scalar.classes, orphan),
))
attack("E4 an orphan/duplicated quotient class is rejected",
       not core.operation_fold_valid(bad_orphan))

foreign_sort = tag("foreign-sort")
bad_port = replace(first_class.class_ports[0], sort=foreign_sort)
bad_class = core._seal(replace(
    first_class, digest="", class_ports=(bad_port, *first_class.class_ports[1:]),
))
bad_classes = core._seal(replace(
    scalar, digest="", classes=(bad_class, *scalar.classes[1:]),
))
attack("E5 resealed typed-port drift is rejected",
       not core.operation_fold_valid(bad_classes))

first_decision = scalar.merge_decisions[0]
bad_decision = core._seal(replace(
    first_decision, digest="", witness_history_ids=(),
))
bad_decisions = core._seal(replace(
    scalar, digest="",
    merge_decisions=(bad_decision, *scalar.merge_decisions[1:]),
))
attack("E6 an admitted merge without its source witness is rejected",
       not core.operation_fold_valid(bad_decisions))

display = report.scalar_fixture.certificate.display
first_record = display.records[0]
unlifted = core._seal(replace(
    first_record, digest="", source_lift_ids=(),
))
bad_display = core._seal(replace(
    display, digest="", records=(unlifted,),
))
attack("E7 source-lifted policy rejects an unlifted display",
       not core.display_snapshot_valid(bad_display, scalar))

wrong_multiset = core._seal(replace(
    display, digest="", multiset_fingerprint=display.support_fingerprint,
))
attack("E8 support commitment cannot substitute for multiset commitment",
       not core.display_snapshot_valid(wrong_multiset, scalar))

pair_claim = report.scalar_fixture.certificate.exactness.claims[2]
false_promotion = core._seal(replace(
    pair_claim, digest="", verdict=core.Verdict.CERTIFIED_TRUE,
))
bad_vector = core._seal(replace(
    report.scalar_fixture.certificate.exactness, digest="",
    claims=(
        *report.scalar_fixture.certificate.exactness.claims[:2],
        false_promotion,
        *report.scalar_fixture.certificate.exactness.claims[3:],
    ),
))
attack("E9 exactness cannot be promoted without evidence",
       not core.exactness_vector_valid(bad_vector))

first_pin = report.imports[0].source_pins[0]
forged_pin = core._seal(replace(first_pin, digest="", sha256="0" * 64))
forged_import = core._seal(replace(
    report.imports[0], digest="",
    source_pins=(forged_pin, *report.imports[0].source_pins[1:]),
))
forged_report = core._seal(replace(
    report, digest="", imports=(forged_import, *report.imports[1:]),
))
attack("E10 an outer-resealed frozen source drift is rejected",
       not work.verify_work135_operation_fold_report(
           forged_report, replay_sources=False, enforce_release_digest=False,
       ))

absence_index = next(index for index, row in enumerate(report.comparisons)
                     if row.identifier == "absence/etp-to-eml")
invented_arrow = core._seal(replace(
    report.comparisons[absence_index], digest="", disposition="proved",
    kind="invented-semantic-arrow",
))
bad_comparisons = tuple(
    invented_arrow if index == absence_index else row
    for index, row in enumerate(report.comparisons)
)
arrow_report = core._seal(replace(
    report, digest="", comparisons=bad_comparisons,
    positive_cross_component_arrows=1,
))
attack("E11 a resealed ETP-to-EML arrow is rejected",
       not work.verify_work135_operation_fold_report(
           arrow_report, replay_sources=False, enforce_release_digest=False,
       ))

dag = report.scalar_fixture.related_histories[0]
copy_index = next(index for index, row in enumerate(dag.occurrences)
                  if row.operation.name == "copy")
copy = dag.occurrences[copy_index]
semantic_copy = core._seal(replace(
    copy, digest="", operation_role=work.SCALAR_OPERATION_ROLE,
))
bad_dag = core._seal(replace(
    dag, digest="", occurrences=tuple(
        semantic_copy if index == copy_index else row
        for index, row in enumerate(dag.occurrences)
    ),
))
bad_fixture = core._seal(replace(
    report.scalar_fixture, digest="",
    related_histories=(bad_dag, *report.scalar_fixture.related_histories[1:]),
))
copy_report = core._seal(replace(report, digest="", scalar_fixture=bad_fixture))
attack("E12 structural copy cannot be relabelled as multiplication/semantics",
       not work.verify_work135_operation_fold_report(
           copy_report, replay_sources=False, enforce_release_digest=False,
       ))


section("F. Promotion boundary")
check("F1 structural OFG0 is the independent promotion recommendation",
      independent.promotion_recommendation.startswith(
          "promote OFG0 structural substrate only"
      ))
check("F2 all six campaign nonclaims remain literal",
      len(report.retained_nonclaims) == 6
      and "no Work44 occurrence fold until Work136" in report.retained_nonclaims
      and "no joint-display or self-witnessing theorem" in report.retained_nonclaims)
check("F3 no object-identity operation appears in either Work135 implementation",
      all(
          not any(isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                  and node.func.id == "id" for node in ast.walk(ast.parse(path.read_text())))
          for path in (
              ROOT / "apoly/operation_fold.py",
              ROOT / "apoly/operation_fold_work135.py",
              ROOT / "apoly/operation_fold_review.py",
          )
      ))


print(f"\nSummary: {PASS} PASS, {FAIL} FAIL, {ATTACK_PASS} attacks rejected", flush=True)
if FAIL:
    raise SystemExit(1)
