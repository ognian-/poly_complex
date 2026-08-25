#!/usr/bin/env python3
"""Work-124 release gate for the dimension-indexed equational kernel."""

from __future__ import annotations

import ast
import os
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
if len(sys.argv) != 1:
    raise SystemExit("exp139 accepts no arguments")

try:
    import sympy as sp  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP139_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP139_REEXEC"] = "1"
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

from dataclasses import fields, replace  # noqa: E402
import hashlib  # noqa: E402
from itertools import combinations, product  # noqa: E402
import json  # noqa: E402
import re  # noqa: E402
import subprocess  # noqa: E402
import tempfile  # noqa: E402
from unittest.mock import patch  # noqa: E402

from apoly import dimensional_equational as de  # noqa: E402


WORK124_SOURCE_SHA256 = (
    "265fc7491d53f25268059171a99be827cc69dc7e1e6e16635dc545a274bcc4bf"
)
WORK124_LEAN_SHA256 = (
    "62e1388bb0f47b79da3650d14fdfa6d56c460c816908dc129c7778f746c2e374"
)
WORK124_REPORT_SHA256 = (
    "cd77ae63671f7ef36add4024371fff0a7b648105865e3a055c6d3701e5a47105"
)
EXPECTED_CHILD_DIGESTS = (
    "73a5117b661e106b562221836b2a8ee4fb3bcfb64fd59bf6b8a34f3aabfdd6e8",
    "7548ac49791d72ff84608ba693cec488016ec34b6e0cc71ce82fbb5194193a57",
    "6f8541f40385d097f9b3d94f0214db6ac8b18103d0da720381c38515f658b933",
    "e1e66b50e63da917647be776b3d77de6a78f7df11bffceea7aadccb7c5ca934b",
    "da96cf16abb9e6714f8967c608e74dcfec817f3f8ce22adff8213bf1f8fcc4c5",
    "77ed2fcd7416e68efa42ac08a943e39b75f7f216e863335980b8fb5f26291515",
)

HISTORICAL_STATUS_PINS = (
    ("audit-4.md",
     "b851826b80380658d2fbffed14778ffc40223e4a802b5d644791c8a4bed5fbae"),
    ("work-85.md",
     "ce6f1bead733da35b82b9dae1cb1fd3f9eda5b9c7df04b3a002c58a8fb7c747d"),
    ("work-97.md",
     "e7d8898210bc428bd68bb3ba734f73137e62d4865bc27eb6ee44f92339dedfd8"),
    ("audit-8.md",
     "99b0a66db70d7eb6fa225ff2c960204bdd3bccc3f56d35afc1cee0148441741f"),
    ("audit-8-coverage.md",
     "c25039d007856c3ae548725d779d7d05a92e70a852d77686de4f30dfd44dc591"),
    ("audit-8-reviews.json",
     "02fd959195c3cee7f1c8f4344337b1ce5c1594c58930cfc2ec96640a8750f245"),
)

PASS = 0
MUTATION_PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}", flush=True)


def check(label: str, condition: bool, detail: object = "") -> None:
    global PASS
    if type(condition) is not bool or not condition:
        raise AssertionError(f"FAIL: {label}: {detail!r}")
    PASS += 1
    suffix = "" if detail == "" else f" -- {detail}"
    print(f"  [PASS] {label}{suffix}", flush=True)


def mutation_check(label: str, condition: bool) -> None:
    global MUTATION_PASS
    MUTATION_PASS += 1
    check(f"F{MUTATION_PASS} {label}", condition)


def rejects(callable_, exceptions=(TypeError, ValueError, AssertionError)) -> bool:
    try:
        callable_()
    except exceptions:
        return True
    return False


def reseal(value, digest_field: str):
    provisional = replace(value, **{digest_field: ""})
    return replace(
        provisional,
        **{digest_field: de._sha256(provisional.canonical_payload)},
    )


def replace_first_integer(value: tuple[object, ...]):
    answer = list(value)
    for index, item in enumerate(answer):
        if type(item) is int:
            answer[index] = True
            return tuple(answer), True
        if type(item) is tuple:
            nested, changed = replace_first_integer(item)
            if changed:
                answer[index] = nested
                return tuple(answer), True
    return value, False


print("Experiment 139 -- Work-124 dimensional equational kernel", flush=True)

production_source = ROOT / "apoly/dimensional_equational.py"
lean_source = ROOT / "env-lean/EnvLean/DimensionalEquational.lean"
campaign_source = ROOT / "dimension-indexed-equational-campaign.md"
incubator_source = ROOT / "dimension-indexed-equational-incubator.json"

if hashlib.sha256(production_source.read_bytes()).hexdigest() != (
    WORK124_SOURCE_SHA256
):
    raise AssertionError("the Work124 production candidate changed before replay")
if hashlib.sha256(lean_source.read_bytes()).hexdigest() != WORK124_LEAN_SHA256:
    raise AssertionError("the Work124 Lean candidate changed before replay")

report = de.build_dimensional_equational_report()
magma = report.magma_signature_certificate
category_signature = report.partial_category_signature_certificate
category_algebra = report.partial_category_algebra
tower = report.tower
transport = report.transport
interpretation = report.interpretation


section("A. Exact release identity, root, pins, digests, and scope")

check("A1 the aggregate Work124 report replays", report.verifies())
check("A2 the release identifier is exact",
      report.identifier == de.DIMENSIONAL_EQUATIONAL_IDENTIFIER)
check("A3 the immutable root is the full Work123 commit",
      report.immutable_root_commit == de.IMMUTABLE_ROOT_COMMIT
      == "94f3f619047176746d0155f31ec6dce429e13dbd")
check("A4 all eight ordered source pins replay live",
      len(de.FROZEN_SOURCE_PINS) == 8 and de._pins_verify())
check("A5 the formal Work124 source is a direct live pin",
      (de.WORK124_LEAN_SOURCE_PATH, WORK124_LEAN_SHA256)
      in de.FROZEN_SOURCE_PINS)
check("A6 Phase 2 is exact and release-enabled",
      de.WORK124_PHASE2_ENABLED is True
      and de.WORK124_LEAN_SOURCE_SHA256 == WORK124_LEAN_SHA256)
check("A7 all six selected child digests have exact order",
      report.selected_child_digests == EXPECTED_CHILD_DIGESTS)
check("A8 all seven aggregate digests are frozen",
      (
          magma.signature_digest,
          category_signature.signature_digest,
          category_algebra.algebra_digest,
          tower.tower_digest,
          transport.transport_digest,
          interpretation.interpretation_digest,
          report.report_digest,
      ) == (*EXPECTED_CHILD_DIGESTS, WORK124_REPORT_SHA256))
check("A9 all four rank kinds are exact and exhaustive",
      tuple(de.RankKind) == (
          de.RankKind.GEOMETRIC,
          de.RankKind.REWRITE,
          de.RankKind.REPRESENTATION,
          de.RankKind.CHAIN_LINEARIZATION,
      ))
check("A10 operation roles remain five disjoint semantic layers",
      tuple(de.OperationRole) == (
          de.OperationRole.SEMANTIC,
          de.OperationRole.BOUNDARY_STRUCTURE,
          de.OperationRole.CELL_COMPOSITION,
          de.OperationRole.AGGREGATION,
          de.OperationRole.CHAIN_LINEARIZATION,
      ))
check("A11 the three evidence scopes remain separately tagged",
      tuple(de.LawScope) == (
          de.LawScope.GENERAL,
          de.LawScope.FINITE,
          de.LawScope.BOUNDED_PANEL,
      ))
nonclaim_fields = (
    "all_finite_magma_implications_classified",
    "bounded_implication_atlas_complete",
    "tower_relative_implication_atlas_complete",
    "etp_cross_check_complete",
    "ordinary_derivations_constructed",
    "comparison_cells_attached",
    "eml_compiler_constructed",
    "rank_skip_repaired",
    "geometric_realization_constructed",
    "historical_audit_status_changed",
)
check("A12 all ten Work125-and-later promotion flags are false",
      all(getattr(report, name) is False for name in nonclaim_fields))
check("A13 all six historical status artifacts retain root bytes",
      all(
          hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == digest
          for path, digest in HISTORICAL_STATUS_PINS
      ))
ancestor = subprocess.run(
    ["git", "merge-base", "--is-ancestor", de.IMMUTABLE_ROOT_COMMIT, "HEAD"],
    cwd=ROOT,
    text=True,
    capture_output=True,
    check=False,
)
check("A14 Work123 remains an ancestor of the active lineage",
      ancestor.returncode == 0, ancestor.stdout + ancestor.stderr)
campaign_text = campaign_source.read_text()
check("A15 the campaign records the immutable root, governing rule, and both gates",
      de.IMMUTABLE_ROOT_COMMIT in campaign_text
      and "freeze evidence, not ontology" in campaign_text
      and "**Gate A:**" in campaign_text
      and "**Gate B:**" in campaign_text
      and all(f"| {work} |" in campaign_text for work in range(124, 131)))
incubator = json.loads(incubator_source.read_text())
expected_statuses = (
    "candidate",
    "bounded-observed",
    "proved",
    "refuted-at-frozen-cut",
    "promoted",
    "archived",
)
check("A16 the incubator schema, root, rule, and status vocabulary are exact",
      type(incubator) is dict
      and incubator.get("schema_version") == 1
      and incubator.get("campaign")
          == "dimension-indexed-equational-geometry/v1"
      and incubator.get("immutable_root_commit") == de.IMMUTABLE_ROOT_COMMIT
      and incubator.get("governing_rule") == "freeze evidence, not ontology"
      and type(incubator.get("updated_through_work")) is int
      and incubator.get("updated_through_work") >= 124
      and tuple(incubator.get("allowed_statuses", ())) == expected_statuses)
ledger_entries = incubator.get("entries", ())
expected_work124_dispositions = {
    "die.typed-kernel.v1": "proved",
    "die.rank-protocol.v1": "proved",
    "die.transport.t1.v1": "proved",
    "die.xor-tower.fixture.v1": "bounded-observed",
    "die.interpretation.square.v1": "proved",
    "die.etp.micro-atlas.v1": "candidate",
    "die.proof-cell-compiler.v1": "candidate",
    "die.eml.compiler.v1": "candidate",
    "die.alternative-bases.v1": "candidate",
    "die.group-per-dimension.v1": "candidate",
    "die.rank-factorization.v1": "candidate",
    "die.work97-frozen-reconnection.v1": "refuted-at-frozen-cut",
    "die.geometry-successor.v1": "candidate",
    "die.option-equality-partial-laws.v1": "archived",
}
entry_by_id = {row.get("id"): row for row in ledger_entries}
check("A17 fourteen stable IDs retain the exact Work124 disposition prefix",
      type(ledger_entries) is list
      and len(entry_by_id) == len(ledger_entries)
      and set(expected_work124_dispositions).issubset(entry_by_id)
      and all(
          type(entry_by_id[identifier].get("status_history")) is list
          and bool(entry_by_id[identifier]["status_history"])
          and entry_by_id[identifier]["status_history"][0].get("work") == 124
          and entry_by_id[identifier]["status_history"][0].get("status")
              == disposition
          for identifier, disposition in expected_work124_dispositions.items()
      )
      and not any(
          history.get("work", 10**9) <= 124
          and history.get("status") == "promoted"
          for row in ledger_entries
          for history in row.get("status_history", ())
      ))
check("A18 every current ledger status agrees with its append-only history tail",
      all(
          type(row.get("status_history")) is list
          and bool(row["status_history"])
          and row["status_history"][-1].get("status")
              == row.get("current_status")
          and row.get("current_status") in expected_statuses
          for row in ledger_entries
      ))
ledger_evidence = tuple(
    evidence
    for row in ledger_entries
    for evidence in row.get("evidence", ())
)
check("A19 every file-backed incubator evidence hash replays live",
      bool(ledger_evidence)
      and all(
          type(evidence) is dict
          and type(evidence.get("path")) is str
          and type(evidence.get("sha256")) is str
          and re.fullmatch(r"[0-9a-f]{64}", evidence["sha256"])
              is not None
          and (ROOT / evidence["path"]).is_file()
          and hashlib.sha256(
              (ROOT / evidence["path"]).read_bytes()
          ).hexdigest() == evidence["sha256"]
          for evidence in ledger_evidence
      ))
expected_nonclaim_prefixes = {
    "die.typed-kernel.v1": (
        "generic decidability for infinite carriers",
        "one preferred partial-equation convention for every application",
    ),
    "die.rank-protocol.v1": (
        "a coercion or equivalence between rank kinds",
        "numeric rank determines semantic role",
    ),
    "die.transport.t1.v1": (
        "arbitrary target theory from an image-only map",
        "partial reflection from forward preservation alone",
    ),
    "die.xor-tower.fixture.v1": (
        "all dimension-indexed magmas have this form",
        "tower operation is geometric composition",
        "tower boundaries are Work-123 chain differentials",
    ),
    "die.interpretation.square.v1": (
        "syntactic interpretation alone transports laws",
        "mapped-valuation satisfaction gives whole-target satisfaction without sortwise surjectivity",
        "numerical agreement is identity evidence",
    ),
    "die.etp.micro-atlas.v1": (
        "the full Equational Theories Project graph",
        "unbounded finite implication",
        "general implication",
    ),
    "die.proof-cell-compiler.v1": (
        "semantic implication determines a derivation",
        "parallel derivations are equal",
        "a cellular cycle manufactures a filler",
    ),
    "die.eml.compiler.v1": (
        "EML is total",
        "EML is optimal",
        "numerical tests prove identities",
        "an EML compiler is a geometric morphism",
    ),
    "die.alternative-bases.v1": (
        "bounded coverage is completeness",
        "shortest syntax is best geometry",
        "all bases share a domain",
    ),
    "die.group-per-dimension.v1": (
        "every geometric rank is a group",
        "Dold--Kan applies nonabelianly",
        "chain differentials are globular source/target maps",
    ),
    "die.rank-factorization.v1": (
        "acyclic chain repair is geometric equivalence",
        "one phantom always suffices",
        "exp/log are automatic boundaries",
    ),
    "die.work97-frozen-reconnection.v1": (
        "the refutation covers a versioned successor presentation",
        "the ETP/EML detour changes historical status",
    ),
    "die.geometry-successor.v1": (
        "chain homotopy implies geometric reconnection",
        "representation equivalence preserves Phi automatically",
    ),
    "die.option-equality-partial-laws.v1": (
        "Option equality is never useful operationally",
        "strong satisfaction is the only possible partial-equation semantics",
    ),
}
check("A20 all exact Work124 nonclaim prefixes remain append-only",
      all(
          tuple(entry_by_id[identifier].get("retained_nonclaims", ()))
              [:len(prefix)] == prefix
          for identifier, prefix in expected_nonclaim_prefixes.items()
      ))


section("B. Sorted syntax, total and partial algebras, and satisfaction")

check("B1 the magma signature is exactly one-sorted and binary",
      magma.sorts == ("U",)
      and tuple(
          (row.identifier, row.input_sorts, row.output_sort,
           row.partial, row.role)
          for row in magma.operations
      ) == (("mul", ("U", "U"), "U", False,
             de.OperationRole.SEMANTIC),))
check("B2 the partial category signature has the exact two sorts",
      category_signature.sorts == ("O", "A"))
check("B3 the partial category has the exact four operation profiles and roles",
      tuple(
          (row.identifier, row.input_sorts, row.output_sort,
           row.partial, row.role)
          for row in category_signature.operations
      ) == (
          ("src", ("A",), "O", False,
           de.OperationRole.BOUNDARY_STRUCTURE),
          ("tgt", ("A",), "O", False,
           de.OperationRole.BOUNDARY_STRUCTURE),
          ("id", ("O",), "A", False,
           de.OperationRole.CELL_COMPOSITION),
          ("comp", ("A", "A"), "A", True,
           de.OperationRole.CELL_COMPOSITION),
      ))
check("B4 its carrier sizes are exactly two objects and four arrows",
      tuple(len(row.elements) for row in category_algebra.carriers) == (2, 4))
check("B5 its four operation tables contain 4/4/2/16 rows",
      tuple(len(table.rows) for table in category_algebra.operation_tables)
      == (4, 4, 2, 16))
comp_rows = category_algebra.table("comp").rows
check("B6 composition is split into exactly eight defined and eight undefined rows",
      sum(row.status is de.EvaluationStatus.DEFINED for row in comp_rows) == 8
      and sum(row.status is de.EvaluationStatus.UNDEFINED for row in comp_rows)
      == 8
      and report.partial_defined_compositions == 8
      and report.partial_undefined_compositions == 8)
check("B7 every defined composite has the exact endpoint encoding",
      all(
          row.output_index == 2 * (row.inputs[0] // 2) + row.inputs[1] % 2
          for row in comp_rows
          if row.status is de.EvaluationStatus.DEFINED
      ))
check("B8 definedness is exactly the composability condition",
      all(
          (row.status is de.EvaluationStatus.DEFINED)
          is (row.inputs[0] % 2 == row.inputs[1] // 2)
          for row in comp_rows
      ))
category_laws = de._partial_category_laws(category_signature)
assoc, left_identity, right_identity, undefined_reflexive = category_laws
check("B9 all four partial-category laws are intrinsically sorted",
      tuple(law.identifier for law in category_laws) == (
          "partial-category-associativity",
          "partial-category-left-identity",
          "partial-category-right-identity",
          "partial-category-undefined-is-not-evidence",
      ) and all(law.verifies(category_signature) for law in category_laws))
assoc_guard = de._partial_category_assoc_guard()
check("B10 exactly sixteen composable triples form the association guard",
      len(assoc_guard) == report.composable_triple_count == 16)
check("B11 guarded partial associativity holds by exact evaluation",
      de.strongly_satisfies(
          category_signature, category_algebra, assoc, assoc_guard
      ) is report.guarded_associativity_holds is True)
check("B12 both total identity laws hold on all four arrows",
      de.strongly_satisfies(
          category_signature, category_algebra, left_identity
      ) is report.left_identity_holds is True
      and de.strongly_satisfies(
          category_signature, category_algebra, right_identity
      ) is report.right_identity_holds is True)
undefined_valuation = (
    de.ValuationEntry("f", "A", 0),
    de.ValuationEntry("g", "A", 2),
)
undefined_result = de.evaluate_term(
    category_signature,
    category_algebra,
    undefined_reflexive.left,
    undefined_reflexive.variables,
    undefined_valuation,
)
check("B13 undefined evaluation has an explicit tagged result",
      undefined_result == de.EvaluationResult.undefined("A"))
check("B14 undefined equals undefined is not strong identity evidence",
      report.undefined_reflexive_rejected is True
      and not de.strongly_satisfies_at(
          category_signature,
          category_algebra,
          undefined_reflexive,
          undefined_valuation,
      )
      and not de.strongly_satisfies(
          category_signature, category_algebra, undefined_reflexive
      ))
arrow = de.Term.variable("f", "A")
check("B15 a typed unary source term evaluates in the object carrier",
      de.evaluate_term(
          category_signature,
          category_algebra,
          de.Term.application(category_signature, "src", (arrow,)),
          (de.VariableDecl("f", "A"),),
          (de.ValuationEntry("f", "A", 3),),
      ) == de.EvaluationResult.defined("O", 1))
check("B16 operation-node counts preserve syntax rather than evaluator values",
      assoc.left.operation_node_count() == 2
      and assoc.right.operation_node_count() == 2
      and left_identity.left.operation_node_count() == 3)
empty_signature = de._seal_signature(
    "work124-gate-empty-one-sorted-signature", ("U",), ()
)
check("B17 finite signatures may honestly have zero operations",
      empty_signature.verifies()
      and empty_signature.sorts == ("U",)
      and empty_signature.operations == ())


section("C. Rank nonconflation and the exact globular tower")

check("C1 all four rank references share level one but remain distinct",
      tuple(rank.level for rank in report.rank_refs_at_one) == (1, 1, 1, 1)
      and len(set(report.rank_refs_at_one)) == 4
      and all(left != right
              for left, right in combinations(report.rank_refs_at_one, 2)))
check("C2 the selected tower certificate replays", tower.verifies())
check("C3 its three geometric ranks are exact",
      tower.ranks == tuple(
          de.RankRef(de.RankKind.GEOMETRIC, level) for level in range(3)
      ))
check("C4 carrier cardinalities are exactly 2/8/16",
      tower.carrier_sizes == (2, 8, 16)
      and tuple(len(algebra.carrier("U").elements)
                for algebra in tower.algebras) == (2, 8, 16))
independent_operation_rows = sum(
    len(table.rows)
    for algebra in tower.algebras
    for table in algebra.operation_tables
)
check("C5 the independently recounted operation panel has 324 rows",
      tower.operation_row_count == independent_operation_rows == 324)
maps_with_ends = (
    (tower.source_one, tower.algebras[1], tower.algebras[0]),
    (tower.target_one, tower.algebras[1], tower.algebras[0]),
    (tower.source_two, tower.algebras[2], tower.algebras[1]),
    (tower.target_two, tower.algebras[2], tower.algebras[1]),
)
check("C6 the independently recounted boundary panel has 48 rows",
      tower.boundary_row_count
      == sum(len(mapping.rows) for mapping, _source, _target in maps_with_ends)
      == 48)
check("C7 all four boundary maps are homomorphic and surjective",
      all(
          mapping.verifies(source, target, tower.signature)
          and mapping.is_surjective(source, target, tower.signature)
          and not mapping.is_injective(source, target, tower.signature)
          for mapping, source, target in maps_with_ends
      ))
check("C8 the exhaustive homomorphism pair count is 640",
      tower.homomorphism_pair_checks
      == sum(len(source.carrier("U").elements) ** 2
             for _mapping, source, _target in maps_with_ends)
      == 640)
s1 = tower.source_one._row_map()
t1 = tower.target_one._row_map()
s2 = tower.source_two._row_map()
t2 = tower.target_two._row_map()
globularity_checks = tuple(
    equality
    for value in range(16)
    for equality in (
        s1[("U", s2[("U", value)])]
            == s1[("U", t2[("U", value)])],
        t1[("U", s2[("U", value)])]
            == t1[("U", t2[("U", value)])],
    )
)
check("C9 all 32 globularity components replay independently",
      len(globularity_checks) == tower.globularity_component_checks == 32
      and all(globularity_checks))
independent_disagreements = (
    sum(s1[("U", value)] != t1[("U", value)] for value in range(8)),
    sum(s2[("U", value)] != t2[("U", value)] for value in range(16)),
)
check("C10 source and target are genuinely distinct at 4/8 inputs",
      tower.source_target_disagreements
      == independent_disagreements == (4, 8))
magma_laws = de._magma_laws(tower.signature)
idempotence, commutativity, associativity = magma_laws
check("C11 the XOR tower satisfies commutativity at all 324 valuations",
      sum(len(de._all_valuations(commutativity, algebra))
          for algebra in tower.algebras) == 324
      and all(de.strongly_satisfies(
          tower.signature, algebra, commutativity
      ) for algebra in tower.algebras))
check("C12 the XOR tower satisfies associativity at all 4616 valuations",
      sum(len(de._all_valuations(associativity, algebra))
          for algebra in tower.algebras) == 4616
      and all(de.strongly_satisfies(
          tower.signature, algebra, associativity
      ) for algebra in tower.algebras))
check("C13 idempotence is not manufactured by the tower",
      sum(len(de._all_valuations(idempotence, algebra))
          for algebra in tower.algebras) == 26
      and all(not de.strongly_satisfies(
          tower.signature, algebra, idempotence
      ) for algebra in tower.algebras))
check("C14 every tower operation is tagged semantic, not cellular or linear",
      all(
          operation.role is de.OperationRole.SEMANTIC
          for operation in tower.signature.operations
      )
      and de.OperationRole.SEMANTIC
          not in (
              de.OperationRole.CELL_COMPOSITION,
              de.OperationRole.AGGREGATION,
              de.OperationRole.CHAIN_LINEARIZATION,
          ))


section("D. Exact transport directions and sharp countermodels")

check("D1 the transport suite replays", transport.verifies())
expected_directions = (
    de.TransportDirection.IMAGE,
    de.TransportDirection.SURJECTIVE,
    de.TransportDirection.INJECTIVE,
    de.TransportDirection.ISOMORPHIC,
    de.TransportDirection.NEGATIVE_NON_SURJECTIVE,
    de.TransportDirection.NEGATIVE_NON_INJECTIVE,
    de.TransportDirection.NEGATIVE_NON_HOMOMORPHIC,
    de.TransportDirection.NEGATIVE_PARTIAL_FORWARD,
)
check("D2 all eight directions have exact order",
      tuple(row.direction for row in transport.witnesses)
      == expected_directions)
check("D3 exactly four theorem rows and four countermodel rows are retained",
      transport.positive_witness_count == 4
      and transport.countermodel_count == 4
      and transport.theorem_directions == expected_directions[:4])
expected_profiles = (
    (True, True, False, True, True, False, True),
    (True, True, True, True, False, True, True),
    (True, True, True, True, True, False, True),
    (True, True, True, True, True, True, True),
    (True, True, False, True, True, False, True),
    (False, True, True, True, False, True, True),
    (True, False, False, False, True, True, True),
    (False, True, True, True, True, True, False),
)
actual_profiles = tuple(
    (
        row.source_satisfies,
        row.image_satisfies,
        row.target_satisfies,
        row.map_homomorphic,
        row.injective,
        row.surjective,
        row.domain_exact,
    )
    for row in transport.witnesses
)
check("D4 every logical profile is independently frozen",
      actual_profiles == expected_profiles)
check("D5 all eight witnesses recompute their full finite semantics",
      all(
          row.verifies(
              transport.partial_signature
              if row.direction is de.TransportDirection.NEGATIVE_PARTIAL_FORWARD
              else transport.signature,
              transport.partial_law
              if row.direction is de.TransportDirection.NEGATIVE_PARTIAL_FORWARD
              else transport.law,
          )
          for row in transport.witnesses
      ))
check("D6 arbitrary homomorphism transport stops exactly at the image",
      actual_profiles[0] == (True, True, False, True, True, False, True)
      and transport.witnesses[0].failing_side == "target")
check("D7 surjectivity descends and injectivity reflects in opposite directions",
      actual_profiles[1][0:3] == (True, True, True)
      and actual_profiles[1][5] is True
      and actual_profiles[2][0:3] == (True, True, True)
      and actual_profiles[2][4] is True)
check("D8 the isomorphism row is homomorphic, bijective, and domain-exact",
      actual_profiles[3] == (True, True, True, True, True, True, True)
      and transport.witnesses[3].mapping.is_isomorphism(
          transport.witnesses[3].source,
          transport.witnesses[3].target,
          transport.signature,
      ))
check("D9 the non-surjective target failure lies outside the image",
      transport.witnesses[4].failing_valuation == (
          de.ValuationEntry("x", "U", 0),
          de.ValuationEntry("y", "U", 1),
      ))
check("D10 the noninjective collapse blocks reflection",
      transport.witnesses[5].failing_side == "source"
      and not transport.witnesses[5].injective
      and transport.witnesses[5].target_satisfies
      and not transport.witnesses[5].source_satisfies)
nonhom = transport.witnesses[6]
check("D11 a raw bijection is retained but rejected as a homomorphism",
      nonhom.mapping.verifies(
          nonhom.source, nonhom.target, transport.signature,
          require_homomorphism=False,
      )
      and not nonhom.mapping.verifies(
          nonhom.source, nonhom.target, transport.signature,
      ))
check("D12 forward-only partial preservation is not domain-exact reflection",
      transport.witnesses[7].map_homomorphic
      and transport.witnesses[7].injective
      and transport.witnesses[7].surjective
      and not transport.witnesses[7].domain_exact
      and not transport.witnesses[7].source_satisfies
      and transport.witnesses[7].target_satisfies)


section("E. Term interpretation and evaluator square")

check("E1 the interpretation certificate replays", interpretation.verifies())
check("E2 the target basis is exactly unary not plus binary and",
      tuple(
          (row.identifier, row.input_sorts, row.output_sort, row.partial)
          for row in interpretation.target_signature.operations
      ) == (
          ("not", ("U",), "U", False),
          ("and", ("U", "U"), "U", False),
      ))
check("E3 the carrier map is the exact two-row identity",
      interpretation.carrier_rows == (
          de.CarrierMapRow("U", 0, 0),
          de.CarrierMapRow("U", 1, 1),
      ))
check("E4 all four evaluator inputs occur in lexicographic order",
      tuple(row.source_inputs for row in interpretation.evaluator_rows)
      == ((0, 0), (0, 1), (1, 0), (1, 1)))
check("E5 the source computes the exact Boolean-or truth table",
      tuple(row.source_result.value_index
            for row in interpretation.evaluator_rows) == (0, 1, 1, 1))
check("E6 every target result agrees in both definedness and value",
      all(row.source_result == row.target_result
          for row in interpretation.evaluator_rows))
template = interpretation.interpretation.operation_rows[0].target_term
check("E7 the De Morgan template has exactly four operation nodes",
      template.operation_node_count()
      == interpretation.template_operation_node_count == 4)
check("E8 the three translated law identifiers and 14 valuations are exact",
      interpretation.translated_law_identifiers == (
          "translated-idempotence",
          "translated-commutativity",
          "translated-associativity",
      ) and interpretation.translated_valuation_count == 14)
check("E9 the bad and-only compiler fails exactly two inputs",
      interpretation.bad_interpretation_mismatches == 2)
check("E10 the partial target exposes exactly one definedness mismatch",
      interpretation.partial_definedness_mismatches == 1)
source_context = (
    de.VariableDecl("x", "U"), de.VariableDecl("y", "U")
)
x = de.Term.variable("x", "U")
y = de.Term.variable("y", "U")
source_term = de.Term.application(
    interpretation.source_signature, "mul", (x, y)
)
translated_term = de.translate_term(
    interpretation.source_signature,
    interpretation.target_signature,
    interpretation.interpretation,
    source_term,
    source_context,
)
check("E11 term translation produces a typed target term",
      translated_term.verifies(
          interpretation.target_signature, source_context
      ) and translated_term.operation_node_count() == 4)


section("F. Adversarial construction, type, digest, cache, pin, and scope attacks")

# Construction-time typing and exact-container controls.
mutation_check("a Boolean is not an integer rank level",
               not de.RankRef(de.RankKind.GEOMETRIC, True).verifies())
mutation_check("a string is not a rank kind",
               not de.RankRef("geometric", 1).verifies())
mutation_check("an integer is not an operation partiality Boolean",
               not de.OperationSymbol(
                   "mul", ("U", "U"), "U", 0, de.OperationRole.SEMANTIC
               ).verifies(("U",)))
mutation_check("a string is not an operation role",
               not de.OperationSymbol(
                   "mul", ("U", "U"), "U", False, "semantic-operation"
               ).verifies(("U",)))
mutation_check("duplicate signature sorts are rejected",
               not reseal(
                   replace(magma, sorts=("U", "U")), "signature_digest"
               ).verifies())
mutation_check("duplicate operation identifiers are rejected",
               not reseal(
                   replace(magma, operations=magma.operations * 2),
                   "signature_digest",
               ).verifies())
mutation_check("an operation mentioning an unknown sort is rejected",
               not reseal(
                   replace(
                       magma,
                       operations=(replace(
                           magma.operations[0], output_sort="V"
                       ),),
                   ),
                   "signature_digest",
               ).verifies())
mutation_check("a list cannot alias a signature sort tuple",
               not reseal(
                   replace(magma, sorts=list(magma.sorts)),
                   "signature_digest",
               ).verifies())
mutation_check("term application requires an exact child tuple",
               rejects(lambda: de.Term.application(
                   magma, "mul", [x, y]
               )))
mutation_check("term application rejects the wrong arity",
               rejects(lambda: de.Term.application(magma, "mul", (x,))))
wrong_sort = de.Term.variable("p", "P")
mutation_check("term application rejects a wrong input sort",
               rejects(lambda: de.Term.application(
                   magma, "mul", (x, wrong_sort)
               )))
mutation_check("a variable absent from context is not a typed term",
               not de.Term.variable("missing", "U").verifies(
                   magma, (de.VariableDecl("x", "U"),)
               ))
mutation_check("a law cannot identify terms of different sorts",
               not de.Law(
                   "bad-sorted-law",
                   (de.VariableDecl("f", "A"),),
                   de.Term.variable("f", "A"),
                   de.Term.application(
                       category_signature, "src",
                       (de.Term.variable("f", "A"),),
                   ),
                   de.LawScope.GENERAL,
               ).verifies(category_signature))
mutation_check("a string cannot alias a law scope",
               not replace(transport.law, scope="all-models").verifies(magma))

# Algebra rows are complete, ordered, typed, and explicit about undefinedness.
bad_comp_table = replace(
    category_algebra.operation_tables[-1],
    rows=category_algebra.operation_tables[-1].rows[:-1],
)
bad_algebra = reseal(
    replace(
        category_algebra,
        operation_tables=category_algebra.operation_tables[:-1]
            + (bad_comp_table,),
    ),
    "algebra_digest",
)
mutation_check("an incomplete partial operation table is rejected",
               not bad_algebra.verifies(category_signature))
list_rows_table = replace(
    category_algebra.operation_tables[-1],
    rows=list(category_algebra.operation_tables[-1].rows),
)
list_rows_algebra = reseal(
    replace(
        category_algebra,
        operation_tables=category_algebra.operation_tables[:-1]
            + (list_rows_table,),
    ),
    "algebra_digest",
)
mutation_check("a list cannot alias an operation-row tuple",
               not list_rows_algebra.verifies(category_signature))
first_comp = comp_rows[0]
bool_input_row = replace(first_comp, inputs=(True, first_comp.inputs[1]))
bool_input_table = replace(
    category_algebra.operation_tables[-1],
    rows=(bool_input_row,) + comp_rows[1:],
)
bool_input_algebra = reseal(
    replace(
        category_algebra,
        operation_tables=category_algebra.operation_tables[:-1]
            + (bool_input_table,),
    ),
    "algebra_digest",
)
mutation_check("a Boolean cannot alias an operation-table index",
               not bool_input_algebra.verifies(category_signature))
undefined_total_row = replace(
    tower.algebras[0].operation_tables[0].rows[0],
    status=de.EvaluationStatus.UNDEFINED,
    output_index=-1,
)
undefined_total_table = replace(
    tower.algebras[0].operation_tables[0],
    rows=(undefined_total_row,)
        + tower.algebras[0].operation_tables[0].rows[1:],
)
undefined_total_algebra = reseal(
    replace(tower.algebras[0], operation_tables=(undefined_total_table,)),
    "algebra_digest",
)
mutation_check("undefinedness cannot be inserted into a total operation",
               not undefined_total_algebra.verifies(tower.signature))
mutation_check("a list guard is rejected instead of sampled",
               not de.strongly_satisfies(
                   category_signature, category_algebra, assoc,
                   list(assoc_guard),
               ))
mutation_check("an empty guard is not vacuous satisfaction evidence",
               not de.strongly_satisfies(
                   category_signature, category_algebra, assoc, ()
               ))
mutation_check("the Boolean-signature option requires an exact Boolean",
               rejects(lambda: de.boolean_signature(1)))

# Raw maps remain distinguishable from checked homomorphisms.
surjective_row = transport.witnesses[1]
missing_map = replace(
    surjective_row.mapping, rows=surjective_row.mapping.rows[:-1]
)
mutation_check("a map missing one source row is rejected",
               not missing_map.verifies(
                   surjective_row.source,
                   surjective_row.target,
                   transport.signature,
                   require_homomorphism=False,
               ))
bool_map_row = replace(
    surjective_row.mapping.rows[0], source_index=True
)
bool_map = replace(
    surjective_row.mapping,
    rows=(bool_map_row,) + surjective_row.mapping.rows[1:],
)
mutation_check("a Boolean cannot alias a carrier-map index",
               not bool_map.verifies(
                   surjective_row.source,
                   surjective_row.target,
                   transport.signature,
                   require_homomorphism=False,
               ))
mutation_check("the homomorphism requirement itself needs an exact Boolean",
               not surjective_row.mapping.verifies(
                   surjective_row.source,
                   surjective_row.target,
                   transport.signature,
                   require_homomorphism=1,
               ))
bad_interp = replace(
    interpretation.interpretation,
    sort_rows=list(interpretation.interpretation.sort_rows),
)
mutation_check("a list cannot alias interpretation sort rows",
               not bad_interp.verifies(
                   interpretation.source_signature,
                   interpretation.target_signature,
               ))
missing_interp = replace(
    interpretation.interpretation, operation_rows=()
)
mutation_check("an interpretation must cover every source operation",
               not missing_interp.verifies(
                   interpretation.source_signature,
                   interpretation.target_signature,
               ))


def swap_parameter_variables(term: de.Term) -> de.Term:
    if term.kind is de.TermKind.VARIABLE:
        if term.symbol == "p0":
            return replace(term, symbol="p1")
        if term.symbol == "p1":
            return replace(term, symbol="p0")
        return term
    return replace(
        term,
        children=tuple(swap_parameter_variables(child)
                       for child in term.children),
    )


selected_operation = interpretation.interpretation.operation_rows[0]
swapped_operation = replace(
    selected_operation,
    target_term=swap_parameter_variables(selected_operation.target_term),
)
swapped_term_interpretation = replace(
    interpretation.interpretation, operation_rows=(swapped_operation,)
)
swapped_interpretation_certificate = reseal(
    replace(
        interpretation, interpretation=swapped_term_interpretation
    ),
    "interpretation_digest",
)
mutation_check(
    "a re-signed swapped-parameter De Morgan template is rejected by the selected cut",
    swapped_term_interpretation.verifies(
        interpretation.source_signature,
        interpretation.target_signature,
    ) and not swapped_interpretation_certificate.verifies(),
)

# Six digest-bearing verifier surfaces are attacked uniformly.
surface_rows = (
    ("signature", magma, "signature_digest", de._SIGNATURE_VALID_CACHE,
     lambda value: value.verifies()),
    ("algebra", category_algebra, "algebra_digest", de._ALGEBRA_VALID_CACHE,
     lambda value: value.verifies(category_signature)),
    ("tower", tower, "tower_digest", de._TOWER_VALID_CACHE,
     lambda value: value.verifies()),
    ("transport", transport, "transport_digest", de._TRANSPORT_VALID_CACHE,
     lambda value: value.verifies()),
    ("interpretation", interpretation, "interpretation_digest",
     de._INTERPRETATION_VALID_CACHE, lambda value: value.verifies()),
    ("report", report, "report_digest", de._REPORT_VALID_CACHE,
     lambda value: value.verifies()),
)

warm_mutations = (
    replace(magma, identifier="work124-wrong-magma"),
    replace(category_algebra, identifier="work124-wrong-category"),
    replace(tower, carrier_sizes=(2, 8, 15)),
    replace(transport, positive_witness_count=3),
    replace(interpretation, translated_valuation_count=13),
    replace(report, etp_cross_check_complete=True),
)
for (name, _value, _digest_field, _cache, verify), mutant in zip(
    surface_rows, warm_mutations
):
    mutation_check(
        f"the warm {name} cache rejects wrong data under a valid digest",
        not verify(mutant),
    )

class SHA256Subclass(str):
    pass


for name, value, digest_field, cache, verify in surface_rows:
    saved = dict(cache)
    cache.clear()
    try:
        subclass = type(
            f"Work124{type(value).__name__}Subclass",
            (type(value),),
            {"__slots__": ()},
        )
        subclass_value = subclass(
            *(getattr(value, field.name) for field in fields(value))
        )
        mutation_check(
            f"a cold {name} dataclass subclass is rejected exactly",
            not verify(subclass_value),
        )
        sha_subclass_value = replace(
            value,
            **{digest_field: SHA256Subclass(getattr(value, digest_field))},
        )
        mutation_check(
            f"a cold {name} SHA string subclass is rejected exactly",
            not verify(sha_subclass_value),
        )
        unhashable_value = replace(
            value, **{digest_field: [getattr(value, digest_field)]}
        )
        mutation_check(
            f"a cold {name} unhashable digest fails closed",
            not verify(unhashable_value),
        )
        wrong_digest_value = replace(value, **{digest_field: "0" * 64})
        mutation_check(
            f"a cold {name} valid-looking wrong digest is rejected",
            not verify(wrong_digest_value),
        )
    finally:
        cache.clear()
        cache.update(saved)

# Exact scalar and tuple types on every digest-bearing surface.
for name, value, digest_field, _cache, verify in surface_rows:
    for field in fields(value):
        actual = getattr(value, field.name)
        if type(actual) is bool:
            mutant = reseal(replace(value, **{field.name: 1}), digest_field)
            mutation_check(
                f"the {name} Boolean `{field.name}` rejects integer one",
                not verify(mutant),
            )
        elif type(actual) is int:
            bool_mutant = reseal(
                replace(value, **{field.name: True}), digest_field
            )
            mutation_check(
                f"the {name} integer `{field.name}` rejects bool aliasing",
                not verify(bool_mutant),
            )
            mutation_check(
                f"the {name} integer `{field.name}` rejects float aliasing",
                rejects(lambda value=value, field=field,
                        digest_field=digest_field: reseal(
                    replace(value, **{
                        field.name: float(getattr(value, field.name))
                    }), digest_field
                )),
            )
        elif type(actual) is tuple:
            list_mutant = reseal(
                replace(value, **{field.name: list(actual)}), digest_field
            )
            mutation_check(
                f"the {name} tuple `{field.name}` rejects list aliasing",
                not verify(list_mutant),
            )
            changed_value, changed = replace_first_integer(actual)
            if changed:
                bool_mutant = reseal(
                    replace(value, **{field.name: changed_value}),
                    digest_field,
                )
                mutation_check(
                    f"the {name} tuple `{field.name}` rejects nested bool aliasing",
                    not verify(bool_mutant),
                )

# A different valid algebraic ontology may pass the generic tower verifier,
# but it cannot replace the report's selected XOR evidence by resealing.
alternate_algebras = tuple(
    de._binary_table(
        f"work124-gate-xnor-level-{level}",
        size,
        lambda left, right, mask=size - 1: left ^ right ^ mask,
    )
    for level, size in enumerate((2, 8, 16))
)


def map_images(mapping: de.FiniteAlgebraMap) -> tuple[int, ...]:
    return tuple(row.target_index for row in mapping.rows)


alternate_s1 = de._seal_map(
    "work124-gate-xnor-s1", alternate_algebras[1], alternate_algebras[0],
    (map_images(tower.source_one),), tower.signature,
)
alternate_t1 = de._seal_map(
    "work124-gate-xnor-t1", alternate_algebras[1], alternate_algebras[0],
    (map_images(tower.target_one),), tower.signature,
)
alternate_s2 = de._seal_map(
    "work124-gate-xnor-s2", alternate_algebras[2], alternate_algebras[1],
    (map_images(tower.source_two),), tower.signature,
)
alternate_t2 = de._seal_map(
    "work124-gate-xnor-t2", alternate_algebras[2], alternate_algebras[1],
    (map_images(tower.target_two),), tower.signature,
)
alternate_tower = reseal(
    replace(
        tower,
        identifier="work124-gate-three-level-xnor-globular-tower",
        algebras=alternate_algebras,
        source_one=alternate_s1,
        target_one=alternate_t1,
        source_two=alternate_s2,
        target_two=alternate_t2,
    ),
    "tower_digest",
)
alternate_nested_report = reseal(
    replace(report, tower=alternate_tower), "report_digest"
)
mutation_check(
    "a valid alternate XNOR tower remains generic but cannot replace the selected report tower",
    alternate_tower.verifies() and not alternate_nested_report.verifies(),
)
alternate_children = (
    report.selected_child_digests[:3]
    + (alternate_tower.tower_digest,)
    + report.selected_child_digests[4:]
)
alternate_selected_report = reseal(
    replace(
        report,
        tower=alternate_tower,
        selected_child_digests=alternate_children,
    ),
    "report_digest",
)
mutation_check(
    "even a self-consistent alternate child panel cannot impersonate the frozen report cut",
    not alternate_selected_report.verifies(),
)

# Re-signed semantic and scope mutations must fail the exact aggregate cuts.
resigned_mutations = (
    ("a re-signed wrong tower carrier count is rejected", "tower",
     reseal(replace(tower, carrier_sizes=(2, 8, 15)), "tower_digest")),
    ("a re-signed wrong tower rank kind is rejected", "tower",
     reseal(replace(
         tower,
         ranks=(de.RankRef(de.RankKind.REWRITE, 0),) + tower.ranks[1:],
     ), "tower_digest")),
    ("a re-signed false transport count is rejected", "transport",
     reseal(replace(transport, positive_witness_count=5),
            "transport_digest")),
    ("a re-signed transport direction mutation is rejected", "transport",
     reseal(replace(
         transport,
         theorem_directions=tuple(reversed(transport.theorem_directions)),
     ), "transport_digest")),
    ("a re-signed evaluator count mutation is rejected", "interpretation",
     reseal(replace(interpretation, bad_interpretation_mismatches=1),
            "interpretation_digest")),
    ("a re-signed wrong evaluator row is rejected", "interpretation",
     reseal(replace(
         interpretation,
         evaluator_rows=interpretation.evaluator_rows[:-1],
     ), "interpretation_digest")),
    ("a re-signed wrong child digest panel is rejected", "report",
     reseal(replace(
         report,
         selected_child_digests=("0" * 64,)
             + report.selected_child_digests[1:],
     ), "report_digest")),
)
verify_by_name = {name: verify for name, _value, _field, _cache, verify
                  in surface_rows}
for label, name, mutant in resigned_mutations:
    mutation_check(label, not verify_by_name[name](mutant))

for field_name in nonclaim_fields:
    mutant = reseal(
        replace(report, **{field_name: True}), "report_digest"
    )
    mutation_check(
        f"the promoted nonclaim `{field_name}` is rejected",
        not mutant.verifies(),
    )

# Live release boundary checks precede all warm cache paths.
with patch.object(de, "WORK124_PHASE2_ENABLED", 1):
    mutation_check("integer-valued Phase2 configuration is rejected",
                   not report.verifies())
with patch.object(de, "WORK124_LEAN_SOURCE_PATH", "wrong.lean"):
    mutation_check("wrong Work124 Lean path is rejected",
                   not report.verifies())
with patch.object(de, "WORK124_LEAN_SOURCE_SHA256", "0" * 64):
    mutation_check("wrong Work124 Lean SHA is rejected",
                   not report.verifies())
with patch.object(de, "IMMUTABLE_ROOT_COMMIT", "0" * 40):
    mutation_check("wrong immutable root commit is rejected",
                   not report.verifies())
with patch.object(de, "FROZEN_SOURCE_PINS", list(de.FROZEN_SOURCE_PINS)):
    mutation_check("an equal source-pin list is rejected exactly",
                   not report.verifies())
bad_pins = ((de.FROZEN_SOURCE_PINS[0][0], "0" * 64),
            *de.FROZEN_SOURCE_PINS[1:])
with patch.object(de, "FROZEN_SOURCE_PINS", bad_pins):
    mutation_check("a wrong live source pin is rejected",
                   not report.verifies())

real_read_bytes = Path.read_bytes


def corrupt_work124_lean(path: Path) -> bytes:
    payload = real_read_bytes(path)
    if path.resolve() == lean_source.resolve():
        return payload + b"\n"
    return payload


with patch.object(Path, "read_bytes", corrupt_work124_lean):
    mutation_check("warm report cache still checks live pinned bytes",
                   not report.verifies())


def fail_work124_read(path: Path) -> bytes:
    if path.resolve() == lean_source.resolve():
        raise OSError("deliberate Work124 pin read failure")
    return real_read_bytes(path)


with patch.object(Path, "read_bytes", fail_work124_read):
    mutation_check("source-pin read I/O failure is closed",
                   not report.verifies())

real_is_file = Path.is_file


def fail_work124_is_file(path: Path) -> bool:
    if path.resolve() == lean_source.resolve():
        raise OSError("deliberate Work124 pin is_file failure")
    return real_is_file(path)


with patch.object(Path, "is_file", fail_work124_is_file):
    mutation_check("source-pin stat I/O failure is closed",
                   not report.verifies())


section("G. Static audit and strict isolated formal rebuild")

python_text = production_source.read_text()
lean_text = lean_source.read_text()

check("G1 Python matches its external release commitment",
      hashlib.sha256(production_source.read_bytes()).hexdigest()
      == WORK124_SOURCE_SHA256)
check("G2 Lean matches its external and live source commitment",
      hashlib.sha256(lean_source.read_bytes()).hexdigest()
      == WORK124_LEAN_SHA256 == de.WORK124_LEAN_SOURCE_SHA256)
python_tree = ast.parse(python_text)
imported_modules = tuple(
    node.module or ""
    for node in ast.walk(python_tree)
    if isinstance(node, ast.ImportFrom)
) + tuple(
    alias.name
    for node in ast.walk(python_tree)
    if isinstance(node, ast.Import)
    for alias in node.names
)
check("G3 production imports no geometric or predecessor implementation",
      all(
          not isinstance(node, ast.ImportFrom) or node.level == 0
          for node in ast.walk(python_tree)
      )
      and not any(
          module.endswith((
              "bounded_globular_three_cell",
              "typed_two_quotient",
              "ac_equation_proofs",
          ))
          for module in imported_modules
      ))
check("G4 the four grading and five artifact-role literals are materialized",
      all(token in python_text for token in (
          'GEOMETRIC = "geometric"',
          'REWRITE = "rewrite"',
          'REPRESENTATION = "representation"',
          'CHAIN_LINEARIZATION = "chain-linearization"',
          'SEMANTIC = "semantic-operation"',
          'BOUNDARY_STRUCTURE = "boundary-structure"',
          'CELL_COMPOSITION = "cell-composition"',
          'AGGREGATION = "carrier-aggregation"',
      )))
check("G5 formal Work124 imports only Mathlib",
      lean_text.startswith("import Mathlib\n"))
check("G6 formal syntax, partiality, transport, interpretation, and tower layers exist",
      all(token in lean_text for token in (
          "structure FiniteSignature",
          "inductive Term",
          "structure TotalAlgebra",
          "structure PartialAlgebra",
          "def PartialAlgebra.StronglySatisfies",
          "def PartialAlgebra.StronglySatisfiesOnGuard",
          "structure TotalHom",
          "structure Interpretation",
          "structure EvaluatorSquare",
          "structure GlobularTower",
      )))
check("G7 all four theory-transport directions are formal declarations",
      all(token in lean_text for token in (
          "theorem satisfies_on_image",
          "theorem satisfaction_descends_of_surjective",
          "theorem satisfaction_reflects_of_injective",
          "theorem Iso.satisfaction_iff",
          "theorem EvaluatorSquare.satisfaction_reflects_of_injective",
          "theorem EvaluatorSquare.satisfaction_iff_of_bijective",
          "theorem GlobularTower.sourceTheory_descends_of_surjective",
          "theorem GlobularTower.targetTheory_descends_of_surjective",
      )))
check("G8 both required sharp formal counterexamples are present",
      "theorem nonSurjective_transport_counterexample" in lean_text
      and "theorem nonInjective_reflection_counterexample" in lean_text
      and "theorem undefinedBoth_not_strongSatisfaction" in lean_text
      and "theorem successor_not_addMagma_hom" in lean_text)
escape_pattern = re.compile(
    r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
    re.MULTILINE,
)
check("G9 no proof escape occurs in the Work124 Lean source",
      escape_pattern.search(lean_text) is None)
check("G10 all nineteen exact axiom queries are retained",
      lean_text.count("#print axioms ") == 19)

lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted(
    (ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean")
)

with tempfile.TemporaryDirectory(prefix="work124-lean-") as temporary:
    isolated_root = Path(temporary)
    isolated_module = isolated_root / "EnvLean"
    isolated_module.mkdir()
    output = isolated_module / "DimensionalEquational.olean"
    interface = isolated_module / "DimensionalEquational.ilean"
    targets_initially_absent = not output.exists() and not interface.exists()
    lean_paths = [isolated_root, lean_root / "lib/lean", *package_paths]
    command = [
        str(loader),
        "--library-path",
        ":".join((
            str(glibc_root / "lib64"),
            str(glibc_root / "usr/lib64"),
            str(lean_root / "lib/lean"),
        )),
        str(lean_bin / "lean"),
        "-DwarningAsError=true",
        "-o",
        str(output),
        str(lean_source),
    ]
    environment = {
        **os.environ,
        "PYTHONDONTWRITEBYTECODE": "1",
        "LEAN_PATH": ":".join(str(path) for path in lean_paths),
    }
    completed = subprocess.run(
        command,
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    formal_output = completed.stdout + completed.stderr
    check("G11 the isolated Work124 target begins absent",
          targets_initially_absent)
    check("G12 Work124 rebuilds alone with warnings as errors",
          completed.returncode == 0 and output.is_file(), formal_output)
    check("G13 the isolated build output contains no proof escape",
          "sorryAx" not in formal_output
          and "native_decide" not in formal_output,
          formal_output)
    normalized_formal_output = re.sub(
        r"'[^']+' does not depend on any axioms",
        "depends on axioms: []",
        formal_output,
    )
    printed_axiom_sets = tuple(
        tuple(item.strip() for item in block.split(","))
        if block.strip() else ()
        for block in re.findall(
            r"depends on axioms:\s*\[([^]]*)\]", normalized_formal_output
        )
    )
    quotient = ("Quot.sound",)
    choice_quotient = ("Classical.choice", "Quot.sound")
    propext_quotient = ("propext", "Quot.sound")
    expected_axiom_sets = (
        quotient,
        quotient,
        choice_quotient,
        quotient,
        choice_quotient,
        choice_quotient,
        quotient,
        choice_quotient,
        quotient,
        choice_quotient,
        quotient,
        choice_quotient,
        choice_quotient,
        choice_quotient,
        (),
        ("propext",),
        ("propext",),
        propext_quotient,
        propext_quotient,
    )
    check("G14 all nineteen declarations print exact frozen axiom sets",
          printed_axiom_sets == expected_axiom_sets, formal_output)


print(
    "\nDigests: "
    f"signature={magma.signature_digest} "
    f"partial_signature={category_signature.signature_digest} "
    f"partial_algebra={category_algebra.algebra_digest} "
    f"tower={tower.tower_digest} "
    f"transport={transport.transport_digest} "
    f"interpretation={interpretation.interpretation_digest} "
    f"report={report.report_digest}",
    flush=True,
)
print(
    f"Experiment 139 complete: {PASS} PASS, 0 FAIL "
    f"({MUTATION_PASS} adversarial checks)",
    flush=True,
)
