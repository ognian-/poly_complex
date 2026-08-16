"""Experiment 94 -- Audit-4 definitions, sources, allocation, and ledger gate.

This no-argument experiment is pure Python and fail-fast.  It independently
freezes the reviewed Work-79 digest and historical prefix hashes, exercises
the locality/type constructors with malformed inputs, attacks canonical
manifests through well-typed replacements, and checks live JSON/Markdown
parity.  It proves no geometric-kernel or carrier-recognition theorem.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import FrozenInstanceError, asdict, replace
from enum import Enum
import hashlib
import json
from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import audit4_contracts as ac  # noqa: E402


if len(sys.argv) != 1:
    raise SystemExit("exp94 accepts no arguments")


PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}", flush=True)


def check(label: str, condition: bool, detail: object = "") -> None:
    global PASS
    if not condition:
        raise AssertionError(f"{label}: {detail!r}")
    PASS += 1
    suffix = "" if detail == "" else f" -- {detail}"
    print(f"  [PASS] {label}{suffix}", flush=True)


def rejects(thunk, exception: type[BaseException], text: str = "") -> bool:
    try:
        thunk()
    except exception as error:
        return not text or text in str(error)
    return False


def independent_encode(value: object) -> object:
    if isinstance(value, Enum):
        return value.value
    if hasattr(value, "__dataclass_fields__"):
        return {key: independent_encode(item) for key, item in asdict(value).items()}
    if isinstance(value, dict):
        return {str(key): independent_encode(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [independent_encode(item) for item in value]
    return value


def independent_digest(manifest: ac.ContractManifest) -> str:
    payload = json.dumps(
        independent_encode(manifest), sort_keys=True,
        separators=(",", ":"), ensure_ascii=True,
    ).encode("ascii")
    return hashlib.sha256(payload).hexdigest()


def strict_json(path: Path) -> dict:
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"duplicate JSON key {key!r}")
            result[key] = value
        return result

    value = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)
    if type(value) is not dict:
        raise TypeError("ledger must contain one JSON object")
    return value


ROW = re.compile(
    r"^\| `([^`]+)` \| `([^`]+)` \| `([^`]+)` \| (.+) \|$", re.MULTILINE
)


def coverage_rows(name: str) -> tuple[tuple[str, str, str, str], ...]:
    text = (ROOT / name).read_text(encoding="utf-8")
    block = text.split("## Machine-record parity", 1)[1].split(
        "## Live headline theorem ledger", 1
    )[0]
    return tuple(ROW.findall(block))


print("Experiment 94 -- Audit-4 Work-79 contract gate")

section("A. Exact immutable vocabularies and object boundary")

manifest = ac.build_contract_manifest()
report = ac.audit_contract_manifest()
check("A1 the canonical contract manifest replays", report.verify())
check("A2 all headline manifest cardinalities are frozen",
      (report.source_count, report.stage_count, report.new_record_count,
       report.guarded_update_count, report.research_unit_count)
      == (6, 20, 22, 5, 100), report)
check("A3 the canonical digest matches an independent encoder",
      report.digest == independent_digest(manifest))
check("A4 the reviewed digest is load-bearing",
      report.digest
      == "cd9035c9ecf69e76ae0217d12692201d9b8b4008991ea548e1dbf1c6f36dbc4f",
      report.digest)
check("A5 the machine vocabulary is exact and ordered",
      manifest.vocabulary.machine_statuses == (
          "proved", "computed", "finite_evidence", "conditional", "open",
          "refuted", "retracted", "definition", "screen", "presentation_only",
      ))
check("A6 the human coverage vocabulary is separate and exact",
      manifest.vocabulary.markdown_dispositions == (
          "corrected", "proved", "computed", "counterexample", "planned", "deferred",
      ))
check("A7 every machine status has its historically frozen disposition",
      dict(manifest.vocabulary.machine_to_markdown) == {
          "proved": "proved", "computed": "computed",
          "finite_evidence": "corrected", "conditional": "corrected",
          "open": "planned", "refuted": "counterexample",
          "retracted": "corrected", "definition": "corrected",
          "screen": "corrected", "presentation_only": "corrected",
      })
obj = manifest.kernel_object
check("A8 the theorem ring, labels, and connected zero representative are explicit",
      obj.coefficient_ring.startswith("Z[X]")
      and obj.atomic_labels == ("0", "1", "-1", "x_i (i a positive integer atom)")
      and "connected" in obj.zero_representative)
check("A9 semantic Phi is theorem-level and mesh Phi diagnostic-only",
      obj.theorem_evaluator is ac.PhiLevel.SEMANTIC_MACROFACE
      and obj.mesh_evaluator is ac.PhiLevel.FINE_MESH_DIAGNOSTIC)
distinctions = {item.identifier: item for item in manifest.distinctions}
check("A10 all five mandatory type distinctions are present",
      set(distinctions) == {
          "semantic-versus-mesh-phi", "recognized-versus-certified",
          "exact-versus-quotient", "exact-versus-debt", "schema-versus-occurrence",
      })
check("A11 recognition cannot silently become certification",
      distinctions["recognized-versus-certified"].left == "RecognizedBall"
      and distinctions["recognized-versus-certified"].right == "CertifiedBall"
      and "opaque backend Boolean" in distinctions["recognized-versus-certified"].forbidden_coercion)
check("A12 frozen records reject ordinary mutation",
      rejects(lambda: setattr(manifest.kernel_object, "carrier", "forged"),
              FrozenInstanceError))
check("A13 mutable containers are rejected at the vocabulary boundary",
      rejects(lambda: ac.VocabularyContract(
          list(manifest.vocabulary.machine_statuses),  # type: ignore[arg-type]
          manifest.vocabulary.markdown_dispositions,
          manifest.vocabulary.machine_to_markdown,
      ), TypeError, "tuple"))

section("B. Bounded locality and mutually exclusive move types")

locality = manifest.locality
schema = ac.make_contract_schema_fixture()
check("B1 locality uses per-family finite bounds, never a campaign maximum",
      locality.bound_policy is ac.BoundPolicy.PER_SCHEMA_UNIFORM_FINITE
      and "No campaign-wide numeric maximum" in locality.explicit_nonclaim)
check("B2 matching is a closed finite patch/interface AST, not a callable slot",
      schema.level is ac.GeneratorLevel.SCHEMA
      and type(schema.before) is ac.FinitePatchPattern
      and type(schema.after) is ac.FinitePatchPattern
      and not hasattr(schema, "matcher")
      and not hasattr(schema, "matching_algorithm_id"))
check("B3 each schema's bounds are derived from its literal AST",
      schema.bound.changed_incidence_bound
      == max(schema.before.finite_size, schema.after.finite_size)
      and schema.bound.outer_interface_bound == len(schema.before.interface_nodes)
      and "audit4.contract-fixture-family" in schema.bound.derived_from)
larger_before = replace(
    schema.before,
    nodes=schema.before.nodes + (
        ac.PatchNode("extra", ac.PatchNodeSort.MESH_VERTEX,
                     ac.LabelTerm(ac.LabelTermKind.INERT, "inert")),
    ),
)
larger_after = replace(
    schema.after,
    nodes=schema.after.nodes + (
        ac.PatchNode("extraafter", ac.PatchNodeSort.MESH_VERTEX,
                     ac.LabelTerm(ac.LabelTermKind.INERT, "inert")),
    ),
)
larger_schema = ac.LocalSchema(
    "audit4.larger-constructor-fixture", "audit4.larger-fixture-family",
    ac.GeneratorLevel.SCHEMA, larger_before, larger_after,
    ac.BoundPolicy.PER_SCHEMA_UNIFORM_FINITE,
)
check("B4 a different family derives a different finite bound without changing policy",
      larger_schema.bound.changed_incidence_bound == schema.bound.changed_incidence_bound + 1
      and larger_schema.bound.policy is ac.BoundPolicy.PER_SCHEMA_UNIFORM_FINITE)
check("B5 mutable or recursively extensible node lists are unrepresentable",
      rejects(lambda: ac.FinitePatchPattern(
          list(schema.before.nodes), schema.before.incidences,  # type: ignore[arg-type]
          schema.before.interface_nodes,
      ), TypeError, "tuple"))
check("B6 an unbounded list metavariable cannot be encoded as a patch node",
      rejects(lambda: ac.PatchNode(
          "*rest", ac.PatchNodeSort.FACE, None,
      ), ValueError, "plain local identifier"))
check("B7 target/evaluator guards cannot inhabit the closed guard AST",
      rejects(lambda: ac.StructuralGuard(
          "Phi(source)==Phi(target)", "port", "oldzero",  # type: ignore[arg-type]
      ), TypeError, "closed structural"))
check("B8 a whole-input splice token is rejected by representation",
      rejects(lambda: ac.PatchNode(
          "whole.input", ac.PatchNodeSort.FACE, None,
      ), ValueError, "plain local identifier"))
after_nodes = list(schema.after.nodes)
after_nodes[0] = ac.PatchNode(
    "port", ac.PatchNodeSort.SEMANTIC_VERTEX,
    ac.LabelTerm(ac.LabelTermKind.ATOM_VARIABLE, "y"),
)
redecorated_interface = replace(schema.after, nodes=tuple(after_nodes))
check("B9 hidden interface redecoration fails structural equality",
      rejects(lambda: replace(schema, after=redecorated_interface), ValueError,
              "cannot be redecorated"))
fresh_nodes = list(schema.after.nodes)
fresh_nodes[1] = ac.PatchNode(
    "newzero", ac.PatchNodeSort.SEMANTIC_VERTEX,
    ac.LabelTerm(ac.LabelTermKind.ATOM_VARIABLE, "fresh"),
)
fresh_after = replace(schema.after, nodes=tuple(fresh_nodes))
check("B10 a fresh arbitrary after-label cannot be smuggled into the patch",
      rejects(lambda: replace(schema, after=fresh_after), ValueError,
              "fresh arbitrary label"))
registry = manifest.forward_schema_registry
declared = registry.declarations[0]
check("B11 the fixture is admitted only as its exact frozen forward declaration",
      declared.schema == schema and registry.admits(declared))
swapped_schema = replace(
    schema, identifier="audit4.swapped-inverse-forgery",
    before=schema.after, after=schema.before,
)
swapped_declaration = replace(declared, schema=swapped_schema)
check("B12 swapped endpoints cannot masquerade as an admitted forward schema",
      not registry.admits(swapped_declaration)
      and swapped_declaration.schema_digest != declared.schema_digest)
reverse_traversal = ac.SchemaTraversal(
    declared.declaration_id, declared.schema_digest, "occurrence.fixture.1",
    ac.TraversalDirection.REVERSE,
)
check("B13 reverse motion references the declared forward schema without copying it",
      reverse_traversal.verifies(registry)
      and not hasattr(reverse_traversal, "schema")
      and not hasattr(reverse_traversal, "before")
      and not hasattr(reverse_traversal, "after"))
check("B14 campaign-wide, input-dependent, and unbounded policies fail closed",
      all(rejects(lambda policy=policy: replace(schema, bound_policy=policy),
                  ValueError, "own uniform finite AST bound")
          for policy in (
              ac.BoundPolicy.CAMPAIGN_GLOBAL_MAXIMUM,
              ac.BoundPolicy.INPUT_DEPENDENT,
              ac.BoundPolicy.UNBOUNDED_METAVARIABLE,
          )))
check("B15 a ground occurrence cannot masquerade as finite generation",
      rejects(lambda: replace(schema, level=ac.GeneratorLevel.GROUND_OCCURRENCE),
              ValueError, "schema"))
check("B16 malformed or dimension-reversing incidence is rejected",
      rejects(lambda: ac.FinitePatchPattern(
          schema.before.nodes,
          schema.before.incidences + (ac.PatchIncidence("oldedge", "port"),),
          schema.before.interface_nodes,
      ), ValueError, "increase cell dimension"))
move_by_type = {item.move_class: item for item in manifest.move_typings}
check("B17 exact, quotient, and debt are three distinct exhaustive types",
      tuple(move_by_type) == tuple(ac.MoveClass))
check("B18 only M_exact is eligible for the geometric kernel",
      tuple(item.eligible_for_geometric_kernel for item in manifest.move_typings)
      == (True, False, False))
check("B19 quotient-soundness cannot be forged into M_exact",
      rejects(lambda: replace(
          move_by_type[ac.MoveClass.QUOTIENT], eligible_for_geometric_kernel=True,
      ), ValueError, "invalid typing"))
check("B20 path-balanced debt cannot be forged edgewise exact",
      rejects(lambda: replace(
          move_by_type[ac.MoveClass.DEBT], preserves_phi_per_edge=True,
      ), ValueError, "invalid typing"))

section("C. Source-local pins and hypothesis adapters")

sources = manifest.sources
source_by_id = {item.identifier: item for item in sources}
adapters = manifest.source_adapters
adapter_by_id = {item.identifier: item for item in adapters}
expected_source_urls = {
    "casali-fixed-boundary-1995": "https://doi.org/10.1007/BF01263566",
    "pachner-shellings-1991": "https://doi.org/10.1016/S0195-6698(13)80080-7",
    "squier-otto-kobayashi-1994": "https://doi.org/10.1016/0304-3975(94)90175-9",
    "guiraud-malbos-fdt-v2": "https://arxiv.org/abs/0810.1442v2",
    "dupont-malbos-modulo-v3": "https://arxiv.org/abs/1810.08184v3",
    "mijatovic-s3-bounds-v1": "https://arxiv.org/abs/math/0008107v1",
}
check("C1 all six primary sources have exact pinned identifiers and locators",
      {item.identifier: item.url for item in sources} == expected_source_urls)
check("C2 every pin names one exact typed adapter and a nonclaim",
      len(adapters) == 6
      and all(item.hypotheses and item.adapter_identifier in adapter_by_id
              and item.explicit_nonclaim for item in sources))
adapter_audits = tuple(
    ac.audit_source_adapter(source, adapter_by_id[source.adapter_identifier])
    for source in sources
)
check("C3 every Work-79 adapter fails closed with all evidence debt visible",
      all(not item.ready and not item.errors and item.remaining
          for item in adapter_audits))
check("C4 Casali retains the equal-boundary hypothesis and typed obligations",
      any("boundary triangulations agree" in item
          for item in source_by_id["casali-fixed-boundary-1995"].hypotheses)
      and {item.kind for item in adapter_by_id["adapter.casali-fixed-boundary"].obligations}
      >= {ac.AdapterObligationKind.BOUNDARY_HYPOTHESIS,
          ac.AdapterObligationKind.MOVE_TRANSLATION,
          ac.AdapterObligationKind.DECORATION_TRANSPORT})
check("C5 Pachner is not promoted to a decorated fixed-boundary theorem",
      "does not itself prove semantic horizontal generation"
      in source_by_id["pachner-shellings-1991"].explicit_nonclaim)
check("C6 Squier retains raw-path and exact-presentation obligations",
      any("raw path" in item
          for item in source_by_id["squier-otto-kobayashi-1994"].hypotheses)
      and any(item.kind is ac.AdapterObligationKind.RAW_PATH_DATA
              for item in adapter_by_id["adapter.squier-fdt"].obligations))
check("C7 Guiraud--Malbos retains computadic finiteness and Tietze debt",
      {item.kind for item in adapter_by_id["adapter.guiraud-malbos-fdt"].obligations}
      >= {ac.AdapterObligationKind.FINITE_COMPUTAD,
          ac.AdapterObligationKind.TIETZE_TRANSFER})
check("C8 Dupont--Malbos requires raw paths and equation-action evidence",
      {item.kind for item in adapter_by_id["adapter.dupont-malbos-modulo"].obligations}
      >= {ac.AdapterObligationKind.RAW_PATH_DATA,
          ac.AdapterObligationKind.EQUATION_ACTION})
check("C9 Mijatovic remains scoped to S3 and a typed size/move adapter",
      source_by_id["mijatovic-s3-bounds-v1"].hypotheses[0] == "the carrier is S^3"
      and {item.kind for item in adapter_by_id["adapter.mijatovic-s3-bound"].obligations}
      >= {ac.AdapterObligationKind.DIMENSION_SCOPE,
          ac.AdapterObligationKind.SIZE_MEASURE,
          ac.AdapterObligationKind.MOVE_TRANSLATION})
casali = source_by_id["casali-fixed-boundary-1995"]
weakened_casali = replace(casali, hypotheses=casali.hypotheses[:1])
weakened_sources = tuple(
    weakened_casali if item.identifier == casali.identifier else item for item in sources
)
check("C10 deleting Casali's boundary hypothesis invalidates the canonical manifest",
      not ac.audit_contract_manifest(replace(manifest, sources=weakened_sources)).valid)
check("C11 an unversioned arXiv locator fails closed",
      rejects(lambda: replace(
          source_by_id["guiraud-malbos-fdt-v2"],
          url="https://arxiv.org/abs/0810.1442",
      ), ValueError, "version-qualified"))
casali_adapter = adapter_by_id["adapter.casali-fixed-boundary"]
check("C12 an empty typed obligation set fails at construction",
      rejects(lambda: replace(casali_adapter, obligations=()), TypeError,
              "typed obligations"))
check("C13 later code cannot consume an adapter while one obligation remains",
      rejects(lambda: ac.require_discharged_adapter(
          casali, casali_adapter, (), workspace_root=ROOT,
      ), RuntimeError, "indexed evidence only"))
fake_artifact = ROOT / "apoly/audit4_contracts.py"
fake_digest = hashlib.sha256(fake_artifact.read_bytes()).hexdigest()
complete_discharges = tuple(
    ac.AdapterDischarge(
        item.identifier, item.required_evidence, "apoly/audit4_contracts.py",
        fake_digest, item.local_predicate_id,
    ) for item in casali_adapter.obligations
)
fake_audit = ac.audit_source_adapter(
    casali, casali_adapter, complete_discharges, workspace_root=ROOT,
)
check("C14 matching hashes and predicate substrings remain evidence pointers, not proofs",
      not fake_audit.ready and not fake_audit.errors
      and not fake_audit.remaining
      and fake_audit.evidence_indexed
      and fake_audit.verification_debt
      == tuple(item.identifier for item in casali_adapter.obligations))
check("C15 even a complete fake-manifest pointer set cannot discharge Casali",
      rejects(lambda: ac.require_discharged_adapter(
          casali, casali_adapter, complete_discharges, workspace_root=ROOT,
      ), RuntimeError, "verification_debt"))
check("C16 a missing evidence pointer remains fail-closed",
      bool(ac.audit_source_adapter(
          casali, casali_adapter, complete_discharges[:-1], workspace_root=ROOT,
      ).remaining))
bad_digest = replace(complete_discharges[0], artifact_sha256="0" * 64)
check("C17 a forged evidence digest is rejected",
      bool(ac.audit_source_adapter(
          casali, casali_adapter, (bad_digest,) + complete_discharges[1:],
          workspace_root=ROOT,
      ).errors))
wrong_predicate = replace(
    complete_discharges[0], assertion_identifier="forged.predicate",
)
check("C18 an evidence pointer cannot substitute a different predicate assertion",
      bool(ac.audit_source_adapter(
          casali, casali_adapter, (wrong_predicate,) + complete_discharges[1:],
          workspace_root=ROOT,
      ).errors))
check("C19 evidence pointers without a replay root cannot certify an import",
      not ac.audit_source_adapter(
          casali, casali_adapter, complete_discharges,
      ).ready)

section("D. Exact Work, experiment, and ledger-action manifest")

stages = manifest.stages
check("D1 Works 79 through 98 occur once in dependency-order numbering",
      tuple(item.work for item in stages) == tuple(range(79, 99)))
check("D2 experiments are exactly exp94 through exp113 with Work+15 numbering",
      tuple(int(re.search(r"exp([0-9]+)_", item.experiment).group(1))
            for item in stages) == tuple(range(94, 114)))
check("D3 every stage binds its experiment and exact Work log as artifacts",
      all(item.experiment in item.required_artifacts
          and item.log == f"work-{item.work}.md"
          and item.log in item.required_artifacts for item in stages))
actions = tuple(action for stage in stages for action in stage.ledger_actions)
new_ids = tuple(item.stable_identifier for item in actions
                if item.kind is ac.LedgerActionKind.NEW_RECORD)
update_ids = tuple(item.stable_identifier for item in actions
                   if item.kind is ac.LedgerActionKind.GUARDED_UPDATE)
expected_new_ids = (
    "audit4.contracts", "geometry.macroball-contract",
    "carrier.local-proof-recognition", "geometry.boundary-fibration",
    "geometry.kernel-gap", "geometry.semantic-move-presentation",
    "geometry.finite-move-presentation", "geometry.kernel-gadgets",
    "geometry.kernel-reduction", "geometry.kernel-falsifier",
    "geometry.kernel-finite-generation", "geometry.kernel-paths",
    "geometry.kernel-path-complexity", "geometry.circuit-encoder",
    "rewrite.ac-proof-presentation", "rewrite.ac-mixed-completion",
    "rewrite.geometric-mixed-completion", "rewrite.geometric-fdt",
    "rewrite.higher-linearization", "geometry.detector-sieve",
    "category.geometric-uapoly", "audit4.capstone",
)
check("D4 the 22 new stable identifiers are exact and ordered",
      new_ids == expected_new_ids)
check("D5 the five inherited updates remain guarded and disjoint",
      update_ids == (
          "rewrite.unrestricted-evaluation-connectivity",
          "rewrite.four-rule-ac-convergence", "rewrite.four-rule-fdt",
          "rewrite.fdt", "category.uapoly-universality",
      ) and not set(new_ids) & set(update_ids))
check("D6 only audit4.contracts begins as a definition",
      tuple(item.initial_status.value for item in actions
            if item.kind is ac.LedgerActionKind.NEW_RECORD)
      == ("definition",) + ("open",) * 21)
check("D7 planned totals preserve 81 history rows and append exactly 22",
      manifest.planned_new_record_count == 22
      and manifest.planned_total_record_count == 103
      and manifest.audit4_started_after_work == 79)
check("D8 Work/experiment renumbering is rejected",
      rejects(lambda: replace(
          stages[1], experiment="experiments/exp999_forged.py",
          required_artifacts=("experiments/exp999_forged.py", "work-80.md"),
      ), ValueError, "Work+15"))
forged_action = ac.LedgerAction(
    "geometry.macroball-contract", ac.LedgerActionKind.NEW_RECORD,
    ac.MachineStatus.DEFINITION, "narrow but locally well-formed replacement",
)
forged_actions = (forged_action,) + stages[1].ledger_actions[1:]
forged_stage2 = replace(stages[1], ledger_actions=forged_actions)
forged_stages = stages[:1] + (forged_stage2,) + stages[2:]
check("D9 a locally valid status promotion changes and invalidates the manifest",
      not ac.audit_contract_manifest(replace(manifest, stages=forged_stages)).valid)
forged_broad = ac.LedgerAction(
    "rewrite.unrestricted-evaluation-connectivity",
    ac.LedgerActionKind.NEW_RECORD, ac.MachineStatus.PROVED,
    "forged narrow result overwrites inherited broad record",
)
forged_stage3 = replace(stages[0], ledger_actions=(forged_broad,))
check("D10 a new narrow record cannot overwrite a broad inherited identifier",
      not ac.audit_contract_manifest(replace(
          manifest, stages=(forged_stage3,) + stages[1:],
      )).valid)

section("E. Auditable 65/20/15 research allocation")

units = manifest.research_units
unit_ids = tuple(item.identifier for item in units)
lane_counts = Counter(item.lane for item in units)
owners = manifest.owners
owner_by_id = {item.owner_id: item for item in owners}
check("E1 exactly 100 allocation rows have unique immutable identifiers",
      len(units) == 100 and len(set(unit_ids)) == 100)
check("E2 central, coherence, and rescue units split exactly 65/20/15",
      tuple(lane_counts[item] for item in ac.EffortLane) == (65, 20, 15))
detector_ids = tuple(item.identifier for item in units if item.work == 96)
check("E3 all fifteen preregistered Work-96 IDs are exact",
      detector_ids == (
          "assoc-1", "assoc-2", "share-1", "pit-1", "pit-2",
          "squier-1", "squier-2", "fi-1", "mono-1", "mono-2",
          "spatial-1", "kz-1", "hh-1", "matroid-1", "matroid-2",
      ))
relation_counts = Counter(item.candidate_relation for item in units if item.work == 96)
check("E4 the ten creative rows receive baseline plus five declared extra units",
      len(relation_counts) == 10
      and sorted(relation_counts.values()) == [1] * 5 + [2] * 5)
check("E5 all twenty Works have distinct planned implementation/review role slots",
      len(owners) == 40 and len(owner_by_id) == 40
      and all(
          {owner.duty for owner in owners if owner.work == work} == set(ac.OwnerDuty)
          for work in range(79, 99)
      )
      and all(owner.runtime_assignee_required
              and owner.attestation_artifact == f"work-{owner.work}.md"
              for owner in owners))
check("E6 candidate relations occur only in the bounded detector lane",
      all((item.candidate_relation is not None)
          == (item.lane is ac.EffortLane.DETECTOR_RESCUE)
          for item in units))
check("E7 every unit separates accountable IDs from task/review roles and caps",
      all(item.implementer_owner_id in owner_by_id
          and item.reviewer_owner_id in owner_by_id
          and item.implementer_owner_id != item.reviewer_owner_id
          and item.objective_id and item.objective
          and item.task_role and item.review_role
          and "source/hypothesis check" in item.maximum_work
          and "written disposition" in item.maximum_work
          and item.required_attack
          for item in units))
check("E8 unit owner duties and Work numbers are independently consistent",
      all(owner_by_id[item.implementer_owner_id].duty is ac.OwnerDuty.IMPLEMENTER
          and owner_by_id[item.reviewer_owner_id].duty
              is ac.OwnerDuty.INDEPENDENT_REVIEWER
          and owner_by_id[item.implementer_owner_id].work == item.work
          and owner_by_id[item.reviewer_owner_id].work == item.work
          for item in units))
central = units[0]
reallocated = replace(central, lane=ac.EffortLane.COHERENCE)
forged_units = (reallocated,) + units[1:]
check("E9 a locally valid budget reallocation invalidates the frozen manifest",
      not ac.audit_contract_manifest(replace(
          manifest, research_units=forged_units,
      )).valid)
check("E10 duplicate unit IDs are detected independently",
      len(set(unit_ids[:-1] + (unit_ids[0],))) != len(units))
objective_keys = tuple((item.work, item.objective_id) for item in units)
check("E11 all 100 charged objectives are concrete and unique",
      len(set(objective_keys)) == len(units)
      and len({item.objective for item in units}) == len(units))
cloned_objective = replace(
    units[1], objective_id=units[0].objective_id, objective=units[0].objective,
)
check("E12 a second ID cannot double-charge an existing Work objective",
      not ac.audit_contract_manifest(replace(
          manifest, research_units=(units[0], cloned_objective) + units[2:],
      )).valid)
check("E13 a unit cannot assign implementation and review to one owner",
      rejects(lambda: replace(
          central, reviewer_owner_id=central.implementer_owner_id,
      ), ValueError, "disjoint"))
wrong_work_review = replace(
    central, reviewer_owner_id="audit4.w80.review",
)
check("E14 a locally formed but cross-Work reviewer fails manifest audit",
      not ac.audit_contract_manifest(replace(
          manifest, research_units=(wrong_work_review,) + units[1:],
      )).valid)
check("E15 role IDs are closed, while runtime assignees require Work-log attestations",
      rejects(lambda: ac.AccountableOwner(
          "the person reviewing Work 79", 79, ac.OwnerDuty.INDEPENDENT_REVIEWER,
          "review task", True, "work-79.md",
      ), ValueError, "stable"))

section("F. Historical-prefix and live repository parity")

surface = ac.audit_repository_surfaces(ROOT)
check("F1 the live ledger, three coverage files, and audit plan agree",
      surface.valid, surface.errors)
check("F2 exact cumulative row counts are 70, 81, and 103",
      (surface.audit3_row_count, surface.detour_row_count,
       surface.audit4_row_count, surface.ledger_record_count)
      == (70, 81, 103, 103), surface)
check("F3 all twenty exact stage headings and experiment paths occur in audit-4.md",
      surface.audit4_stage_mentions == 20)
ledger = strict_json(ROOT / "theorem-ledger.json")
records = ledger["records"]
artifact_items = list(ledger["artifact_index"].items())
check("F4 Work-79 metadata begins Audit 4 without rewriting old campaign markers",
      ledger["audit4_started_after_work"] == 79
      and 79 <= ledger["updated_after_work"] <= 98
      and ledger["audit3_completed_after_work"] == 67
      and ledger["detour1_completed_after_work"] == 78)
audit3 = coverage_rows("audit-3-coverage.md")
detour = coverage_rows("detour-1-coverage.md")
audit4 = coverage_rows("audit-4-coverage.md")
check("F5 Detour and Audit-4 preserve complete ordered human-row prefixes",
      detour[:70] == audit3 and audit4[:81] == detour)
check("F6 the machine ledger preserves the exact Detour identifier prefix",
      tuple(item["id"] for item in records[:81])
      == tuple(item[0] for item in detour))
records_hash = hashlib.sha256(json.dumps(
    records[:81], sort_keys=True, separators=(",", ":"),
).encode()).hexdigest()
artifacts_hash = hashlib.sha256(json.dumps(
    dict(artifact_items[:81]), sort_keys=True, separators=(",", ":"),
).encode()).hexdigest()
check("F7 the inherited 81-record payload hash is exact",
      records_hash == "d3bdbcc6a46749279ef307be8080dca37455a232c4dc62989ff073f278d339bc",
      records_hash)
check("F8 the inherited 81-artifact payload hash is exact",
      artifacts_hash == "68731e4c91b3912d63fdb7df4e2ca32d1ebc5e71d9fe391bd892f48afffabda9",
      artifacts_hash)
ordered_artifacts_hash = hashlib.sha256(json.dumps(
    artifact_items[:81], separators=(",", ":"),
).encode()).hexdigest()
check("F8b the inherited artifact-key order has its own exact digest",
      tuple(key for key, _paths in artifact_items) == tuple(
          item["id"] for item in records
      )
      and ordered_artifacts_hash
      == "664ae141a745a34f433052f90ed343ebb6e0d84e3e76bd20a5c5d8861cd2c661",
      ordered_artifacts_hash)
check("F9 the appended machine and human identifier orders are exact",
      tuple(item["id"] for item in records[81:]) == expected_new_ids
      and tuple(item[0] for item in audit4[81:]) == expected_new_ids
      and tuple(key for key, _paths in artifact_items[81:]) == expected_new_ids)
mapping = ledger["markdown_disposition_mapping"]
check("F10 all 103 machine statuses map to their displayed human disposition",
      all(row[0] == record["id"] and row[1] == record["status"]
          and row[2] == mapping[record["status"]]
          for row, record in zip(audit4, records)))
if ledger["updated_after_work"] == 79:
    initial_artifacts = tuple(
        ledger["artifact_index"][identifier] for identifier in expected_new_ids[1:]
    )
    check("F11 future open rows cite only the existing plan/parity documents",
          all(item == ["audit-4.md", "audit-4-coverage.md"]
              for item in initial_artifacts))
    check("F12 the Work-79 definition cites its complete declared artifact set",
          ledger["artifact_index"]["audit4.contracts"] == [
              "apoly/audit4_contracts.py",
              "env-lean/EnvLean/GeometricKernelContracts.lean",
              "experiments/exp94_audit4_contracts.py",
              "audit-4.md", "audit-4-coverage.md", "work-79.md",
          ])
else:
    check("F11 later completed Works may replace their planned artifact entries",
          ledger["updated_after_work"] > 79)
    check("F12 the Work-79 artifact entry remains present after later Works",
          "apoly/audit4_contracts.py"
          in ledger["artifact_index"]["audit4.contracts"])
check("F13 every currently cited artifact exists",
      all((ROOT / path).exists()
          for paths in ledger["artifact_index"].values() for path in paths))

section("G. Canonical forgery panel and exact nonclaim")

forged_vocabulary = replace(
    manifest.vocabulary,
    machine_statuses=manifest.vocabulary.machine_statuses[::-1],
    machine_to_markdown=manifest.vocabulary.machine_to_markdown[::-1],
)
check("G1 a consistently reordered vocabulary still fails canonical equality",
      not ac.audit_contract_manifest(replace(
          manifest, vocabulary=forged_vocabulary,
      )).valid)
check("G2 deleting a mandatory type distinction fails closed",
      not ac.audit_contract_manifest(replace(
          manifest, distinctions=manifest.distinctions[:-1],
      )).valid)
forged_prefix = replace(manifest.historical_prefixes[-1], record_count=80)
check("G3 shrinking the immutable Detour prefix fails closed",
      not ac.audit_contract_manifest(replace(
          manifest,
          historical_prefixes=manifest.historical_prefixes[:-1] + (forged_prefix,),
      )).valid)
forged_digest_report = replace(report, digest="0" * 64)
check("G4 callers cannot forge a digest-bearing verified audit",
      not forged_digest_report.verify())
check("G5 the canonical nonclaim remains theorem-strength limiting",
      "proves neither recognition nor geometric-kernel generation"
      in manifest.nonclaim)

EXPECTED_PASS = 97
check("G6 the pre-summary check count is frozen", PASS == EXPECTED_PASS - 1, PASS)

print(f"\nExperiment 94 complete: {PASS} PASS, 0 FAIL")
