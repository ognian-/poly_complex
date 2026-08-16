"""Experiment 105 -- honest geometric path and intermediate-size bounds.

The gate replays the selected negative Work-88 branch, the exact supported
Work-89 paths, the schema-uniform tetrahedron potential, the five candidate
dispositions, and the external-bound/flat-output scope boundaries.  Freshly
resealed attacks target every overclaim named in Audit 4.
"""

from __future__ import annotations

from dataclasses import FrozenInstanceError, fields, is_dataclass, replace
from enum import Enum
import hashlib
import json
from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import boundary_fibration as bf  # noqa: E402
from apoly import kernel_bounds as kb  # noqa: E402
from apoly import kernel_paths as kp  # noqa: E402


if len(sys.argv) != 1:
    raise SystemExit("exp105 accepts no arguments")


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


def rejects(thunk, exception: type[BaseException]) -> bool:
    try:
        thunk()
    except exception:
        return True
    return False


def canonical_data(value: object) -> object:
    if isinstance(value, Enum):
        return value.value
    if is_dataclass(value) and not isinstance(value, type):
        return {field.name: canonical_data(getattr(value, field.name))
                for field in fields(value)}
    if type(value) is tuple:
        return [canonical_data(row) for row in value]
    if type(value) is list:
        return [canonical_data(row) for row in value]
    if type(value) is dict:
        return {str(key): canonical_data(row)
                for key, row in sorted(value.items(), key=lambda item: repr(item[0]))}
    if value is None or type(value) in (bool, int, str):
        return value
    raise TypeError(f"independent encoder refuses {type(value).__name__}")


def independent_digest(value: object) -> str:
    payload = json.dumps(canonical_data(value), sort_keys=True,
                         separators=(",", ":"), ensure_ascii=True).encode("ascii")
    return hashlib.sha256(payload).hexdigest()


def production_digest(value: object) -> str:
    return hashlib.sha256(repr(value).encode("utf-8")).hexdigest()


def reseal(record, digest_field: str):
    provisional = replace(record, **{digest_field: ""})
    return replace(
        provisional,
        **{digest_field: production_digest(provisional.canonical_payload)},
    )


def source_measure_panel(probe: kb.Work90Probe) -> dict[str, object]:
    section("A. Source binding and frozen measures")
    check("A1 the complete Work-90 probe replays", probe.verifies())
    check("A2 the final Work-89 source bytes are pinned",
          probe.source_binding.work89_source_sha256
          == hashlib.sha256((ROOT / "apoly/kernel_paths.py").read_bytes()).hexdigest()
          == kb.FROZEN_WORK89_SOURCE_SHA256)
    check("A3 the Work-66 source boundary is pinned independently",
          probe.source_binding.work66_complexity_source_sha256
          == hashlib.sha256((ROOT / "apoly/complexity.py").read_bytes()).hexdigest()
          == kb.FROZEN_WORK66_COMPLEXITY_SOURCE_SHA256)
    check("A4 every required Work-89 export is public and resolved",
          len(kb.REQUIRED_WORK89_EXPORTS) == len(set(kb.REQUIRED_WORK89_EXPORTS))
          and all(name in kp.__all__ and hasattr(kp, name)
                  for name in kb.REQUIRED_WORK89_EXPORTS))
    convention = probe.measure_convention
    check("A5 exactly eight measure families are frozen",
          convention.names == tuple(kb.MeasureName)
          and len(convention.names) == 8)
    check("A6 semantic cells are an ordered triple",
          "ordered triple" in convention.semantic_cells_definition)
    check("A7 intermediate maxima are coordinatewise",
          convention.incomparable_coordinates_not_summed
          and "coordinatewise" in convention.maximum_intermediate_definition)
    check("A8 proof-DAG size retains stored and unrolled coordinates",
          "stored reachable" in convention.proof_dag_size_definition
          and "unrolled" in convention.proof_dag_size_definition)
    sizes = (probe.identity_cost.source, probe.forward_cost.source,
             probe.forward_cost.target, probe.reverse_cost.target)
    check("A9 every sampled endpoint size is exact and nonnegative",
          all(size.semantic_cells.verifies()
              and min(size.maximum_face_valence, size.mesh_vertices,
                      size.tetrahedra, size.label_bit_size) >= 0
              for size in sizes))
    check("A10 the selected branch remains negative_for_M_total",
          probe.selected_branch == "negative_for_M_total"
          and probe.source_binding.selected_branch == probe.selected_branch)
    return {
        "binding": probe.source_binding.binding_digest,
        "convention": convention.convention_digest,
        "measure_names": tuple(row.value for row in convention.names),
    }


def no_total_panel(probe: kb.Work90Probe) -> dict[str, object]:
    section("B. No total upper-bound specification")
    record = probe.no_total_upper
    check("B1 the no-total-bound consequence replays", record.verifies())
    check("B2 its decisive payload is a Work-89 obstruction",
          type(record.obstruction) is kp.Obstruction
          and record.obstruction.no_frozen_mtotal_path)
    check("B3 the decisive endpoints have certified equal Phi",
          record.obstruction.request.equality.equality_replayed is True)
    check("B4 validity explicitly requires a path witness",
          record.valid_specification_requires_path_witness)
    check("B5 the quantifier is every certified equal-Phi frozen pair",
          record.quantifier is kb.BoundQuantifier.ALL_CERTIFIED_EQUAL_PHI)
    check("B6 no numeric upper function is fabricated",
          record.path_length_upper_function is None
          and record.maximum_intermediate_upper_function is None
          and record.proof_dag_upper_function is None)
    check("B7 all three total valid specifications fail for the same witness",
          record.no_valid_total_path_length_upper_specification
          and record.no_valid_total_intermediate_upper_specification
          and record.no_valid_total_proof_dag_upper_specification)
    check("B8 no infinite-distance convention is used",
          not record.infinite_distance_convention_used)
    check("B9 disconnectedness is not called unbounded connected distance",
          not record.connected_distances_unbounded_claim
          and not probe.unrestricted_connected_distance_bound_claim)
    check("B10 no asymptotic or complexity lower bound is inferred",
          not record.asymptotic_claim and not record.complexity_lower_bound_claim
          and not record.polynomial_bound_claim)
    check("B11 inherited connectivity and other presentations remain open",
          not record.inherited_connectivity_settled
          and not record.all_presentations_claim)
    return {"digest": record.certificate_digest,
            "obstruction": record.obstruction.answer_digest,
            "reason": record.reason}


def path_cost_panel(probe: kb.Work90Probe) -> dict[str, object]:
    section("C. Exact supported paths and certificate sizes")
    costs = (probe.identity_cost, probe.forward_cost, probe.reverse_cost)
    paths = (probe.identity_path, probe.forward_path, probe.reverse_path)
    check("C1 all three exact path costs replay",
          all(cost.verifies(path) for cost, path in zip(costs, paths)))
    check("C2 identity has exact global shortest length zero",
          probe.identity_cost.path_length == 0
          and probe.identity_cost.exact_shortest_lower_bound == 0
          and probe.identity_cost.shortest_scope is kb.ShortestScope.GLOBAL_IDENTITY)
    check("C3 forward ONE_FOUR has exact induced length one",
          probe.forward_cost.path_length == 1
          and probe.forward_cost.exact_shortest_lower_bound == 1)
    check("C4 reverse FOUR_ONE has exact induced length one",
          probe.reverse_cost.path_length == 1
          and probe.reverse_cost.exact_shortest_lower_bound == 1)
    check("C5 nonidentity shortest claims remain induced-only",
          probe.forward_cost.shortest_scope
          is kb.ShortestScope.NAMED_INDUCED_UNIVERSE
          and probe.reverse_cost.shortest_scope
          is kb.ShortestScope.NAMED_INDUCED_UNIVERSE
          and not probe.forward_path.global_shortest_claim
          and not probe.reverse_path.global_shortest_claim)
    check("C6 each exact cost disclaims a global/asymptotic upper bound",
          all(not row.global_bound_claim and not row.asymptotic_claim
              for row in costs))
    check("C7 endpoint tetrahedron change is independently three",
          abs(probe.forward_cost.target.tetrahedra
              - probe.forward_cost.source.tetrahedra) == 3)
    key_tetrahedra = tuple(len(key[1])
                           for key in probe.forward_path.intermediate_canonical_keys)
    check("C8 intermediate tetrahedron maximum comes from the literal keys",
          probe.forward_cost.maximum_intermediate_sizes.tetrahedra
          == max(key_tetrahedra))
    check("C9 semantic and label intermediate coordinates are unchanged",
          probe.forward_cost.maximum_intermediate_sizes.semantic_cells
          == probe.forward_cost.source.semantic_cells
          == probe.forward_cost.target.semantic_cells
          and probe.forward_cost.maximum_intermediate_sizes.label_bit_size
          == probe.forward_cost.source.label_bit_size
          == probe.forward_cost.target.label_bit_size)
    check("C10 ordinary one-edge paths store one step node and unroll once",
          all(row.proof_dag_size.stored_ground_step_nodes == 1
              and row.proof_dag_size.unrolled_ground_steps == 1
              for row in (probe.forward_cost, probe.reverse_cost)))
    sharing = probe.sharing_boundary
    check("C11 the sharing fixture separates 3 stored nodes, 2 leaves, 3 steps",
          sharing.stored_reachable_nodes == 3
          and sharing.stored_ground_step_nodes == 2
          and sharing.unrolled_ground_steps == 3
          and sharing.sharing_savings == 1)
    check("C12 sharing supplies no shortest, circuit, EF, or path bound",
          not sharing.shortest_path_claim
          and not sharing.arithmetic_circuit_claim
          and not sharing.extension_complexity_claim
          and not sharing.path_bound_claim)
    return {
        "cost_digests": tuple(row.cost_digest for row in costs),
        "lengths": tuple(row.path_length for row in costs),
        "forward_tetrahedra": key_tetrahedra,
        "sharing": sharing.certificate_digest,
    }


def potential_panel(probe: kb.Work90Probe) -> dict[str, object]:
    section("D. Uniform potential and candidate campaign")
    potential = probe.potential
    expected_changes = tuple(
        row.changed_tetrahedra_after - row.changed_tetrahedra_before
        for row in bf.M_V
    )
    check("D1 the tetrahedron potential theorem replays", potential.verifies())
    check("D2 vertical rows bind all four frozen schema identifiers",
          tuple(row.schema_identifier for row in potential.vertical_rows)
          == tuple(row.identifier for row in bf.M_V))
    check("D3 signed changes are independently +3,-3,+1,-1",
          tuple(row.signed_change for row in potential.vertical_rows)
          == expected_changes == (3, -3, 1, -1))
    check("D4 the sharp displayed one-step constant is three",
          potential.change_constant == max(map(abs, expected_changes)) == 3)
    check("D5 both structural directions have zero change",
          len(potential.structural_rows) == 2
          and all(row.signed_change == row.absolute_change == 0
                  for row in potential.structural_rows))
    check("D6 substitution, context, and occurrence scope are total",
          potential.all_substitution_instances
          and potential.all_context_instances
          and all(row.substitutions_covered and row.contexts_covered
                  for row in potential.vertical_rows + potential.structural_rows))
    check("D7 the forward and reverse potential lower bounds are one",
          probe.forward_potential_lower.lower_bound == 1
          and probe.reverse_potential_lower.lower_bound == 1)
    check("D8 the identity potential lower bound is zero",
          probe.identity_potential_lower.lower_bound == 0)
    check("D9 all sampled lower certificates remain conditional on a path",
          all(row.conditional_on_path_existence and not row.global_shortest_claim
              for row in (probe.identity_potential_lower,
                          probe.forward_potential_lower,
                          probe.reverse_potential_lower)))
    rows = probe.candidate_rows
    check("D10 every preregistered candidate receives exactly one disposition",
          tuple(row.family for row in rows) == tuple(kb.CandidateFamily))
    check("D11 only tetrahedral complexity is promoted",
          [row.family for row in rows if row.promoted_to_path_length_bound]
          == [kb.CandidateFamily.TETRAHEDRAL])
    check("D12 Newton/support is retained as conserved-only",
          rows[-1].disposition is kb.PotentialDisposition.CONSERVED_ONLY
          and rows[-1].uniform_change_constant == 0
          and not rows[-1].promoted_to_path_length_bound)
    check("D13 every unavailable/dead-end row keeps a rescue route",
          all(bool(row.rescue_route) for row in rows))
    check("D14 ceiling division rounds remainder one and two upward",
          tuple((variation + 2) // 3 for variation in (1, 2)) == (1, 1)
          == tuple(-(-variation // 3) for variation in (1, 2)))
    return {"potential": potential.certificate_digest,
            "changes": expected_changes,
            "candidates": tuple((row.family.value, row.disposition.value)
                                for row in rows)}


def boundary_panel(probe: kb.Work90Probe) -> dict[str, object]:
    section("E. External PL and flat-output boundaries")
    casali, mijatovic = probe.external_rows
    check("E1 both external audit rows replay",
          casali.verifies() and mijatovic.verifies())
    check("E2 Casali remains qualitative fixed-boundary existence",
          casali.status is kb.ExternalBoundStatus.QUALITATIVE_ONLY
          and casali.bound_formula is None and not casali.applied_to_frozen_presentation)
    check("E3 the Casali hypotheses stay explicit", len(casali.hypotheses) == 3)
    check("E4 Mijatovic remains an unavailable S3 adapter",
          mijatovic.status is kb.ExternalBoundStatus.UNAVAILABLE_ADAPTER
          and "S^3" in mijatovic.source_domain
          and not mijatovic.adapter_available_for_quantitative_bound)
    check("E5 no external row fabricates an effective bound",
          all(row.bound_formula is None and not row.applied_to_frozen_presentation
              for row in probe.external_rows))
    flat = probe.flat_output_boundary
    check("E6 the Work-66 flat-output boundary replays", flat.verifies())
    check("E7 sample rows independently satisfy 2^n versus 2n-1",
          flat.sample_rows == tuple(
              (n, 2 ** n, 0 if n == 0 else 2 * n - 1)
              for n in range(7)))
    check("E8 output size is explicitly not move distance",
          flat.output_measure != flat.path_measure
          and not flat.path_length_lower_bound_claim
          and not flat.intermediate_size_lower_bound_claim)
    check("E9 Work 90 does not import the Work-91 circuit result",
          not flat.uses_work91_result
          and "circuit_geometry" not in (ROOT / "apoly/kernel_bounds.py").read_text())
    check("E10 the upper/lower summary serializes quantifiers and constants",
          probe.summary.verifies()
          and all(row.quantifier_class for row in
                  probe.summary.upper_rows + probe.summary.lower_rows)
          and probe.summary.lower_rows[0].one_step_constant == 3)
    return {"external": tuple(row.audit_digest for row in probe.external_rows),
            "flat": flat.certificate_digest,
            "summary": probe.summary.summary_digest}


def attack_panel(probe: kb.Work90Probe) -> dict[str, object]:
    section("F. Freshly resealed adversarial controls")
    convention = replace(probe.measure_convention,
                         incomparable_coordinates_not_summed=False)
    convention = reseal(convention, "convention_digest")
    check("F1 incomparable measures cannot be silently summed",
          not convention.verifies())

    source = replace(probe.source_binding, work89_source_sha256="0" * 64)
    source = reseal(source, "binding_digest")
    check("F2 a stale Work-89 source pin fails closed", not source.verifies())

    no_total = replace(probe.no_total_upper, complexity_lower_bound_claim=True)
    no_total = reseal(no_total, "certificate_digest")
    check("F3 disconnection cannot be relabelled a complexity lower bound",
          not no_total.verifies())

    no_total = replace(probe.no_total_upper, path_length_upper_function=0)
    no_total = reseal(no_total, "certificate_digest")
    check("F4 a numeric value without the missing path is not a valid total bound",
          not no_total.verifies())

    cost = replace(probe.forward_cost, global_bound_claim=True)
    cost = reseal(cost, "cost_digest")
    check("F5 an induced one-edge path cannot become a global upper bound",
          not cost.verifies(probe.forward_path))

    cost = replace(probe.forward_cost,
                   shortest_scope=kb.ShortestScope.GLOBAL_IDENTITY)
    cost = reseal(cost, "cost_digest")
    check("F6 induced BFS shortestness cannot be promoted globally",
          not cost.verifies(probe.forward_path))

    vertical = replace(probe.potential.vertical_rows[0],
                       substitutions_covered=False)
    vertical = reseal(vertical, "row_digest")
    potential = replace(probe.potential,
                        vertical_rows=(vertical,) + probe.potential.vertical_rows[1:])
    potential = reseal(potential, "certificate_digest")
    check("F7 a substitution-dependent potential proof is rejected",
          not potential.verifies())

    potential = replace(probe.potential, change_constant=2)
    potential = reseal(potential, "certificate_digest")
    check("F8 the +3 tetrahedron move defeats a forged constant two",
          not potential.verifies())

    candidate = replace(probe.candidate_rows[-1],
                        promoted_to_path_length_bound=True)
    candidate = reseal(candidate, "candidate_digest")
    check("F9 a zero-change conserved statistic cannot become a length bound",
          not candidate.verifies_shape())

    external = replace(probe.external_rows[1],
                       adapter_available_for_quantitative_bound=True,
                       applied_to_frozen_presentation=True)
    external = reseal(external, "audit_digest")
    check("F10 an undischarged S3 adapter cannot be applied", not external.verifies())

    flat = replace(probe.flat_output_boundary,
                   path_length_lower_bound_claim=True,
                   uses_work91_result=True)
    flat = reseal(flat, "certificate_digest")
    check("F11 flat output growth cannot be imported as Work-90 move distance",
          not flat.verifies())

    sharing = replace(probe.sharing_boundary,
                      stored_size_equals_unrolled_size_claim=True)
    sharing = reseal(sharing, "certificate_digest")
    check("F12 a shared DAG cannot hide its distinct unrolled size",
          not sharing.verifies())

    summary = replace(probe.summary, regression_fit_used_as_theorem=True)
    summary = reseal(summary, "summary_digest")
    check("F13 regression data cannot become an asymptotic theorem",
          not summary.verifies())

    check("F14 frozen records reject direct mutation",
          rejects(lambda: setattr(probe.summary, "summary_digest", "0" * 64),
                  FrozenInstanceError))
    return {"attack_count": 14,
            "mutated_source": source.binding_digest,
            "mutated_potential": potential.certificate_digest}


def repository_panel() -> dict[str, object]:
    section("G. Repository, Lean, and phase-aware records")
    required = (
        "apoly/kernel_bounds.py",
        "env-lean/EnvLean/GeometricPathComplexity.lean",
        "experiments/exp105_kernel_bounds.py",
        "work-90.md",
    )
    check("G1 all four primary Work-90 artifacts exist",
          all((ROOT / row).is_file() for row in required))
    production = (ROOT / required[0]).read_text(encoding="utf-8")
    check("G2 production contains no random, timed, or floating fallback",
          all(token not in production for token in (
              "import random", "from random", "time.time", "numpy", "float("
          )))
    check("G3 public exports are unique and resolved",
          len(kb.__all__) == len(set(kb.__all__))
          and all(hasattr(kb, name) for name in kb.__all__))
    lean = (ROOT / required[1]).read_text(encoding="utf-8")
    check("G4 Lean states the no-total-bound consequence and Lipschitz lemma",
          "theorem noTotalFiniteUpperBounds" in lean
          and "theorem lipschitz_path_length_lower_bound" in lean
          and "theorem tetrahedron_path_length_lower_bound_formula" in lean
          and "theorem tetrahedron_ceiling_remainder_regression" in lean)
    check("G5 the new Lean module has no sorry or custom axiom",
          not re.search(r"\bsorry\b|\baxiom\b", lean))
    root_imports = (ROOT / "env-lean/EnvLean.lean").read_text(encoding="utf-8")
    check("G6 the root imports the formal module exactly once",
          root_imports.count("import EnvLean.GeometricPathComplexity") == 1)
    work = " ".join((ROOT / required[3]).read_text(encoding="utf-8").split()).replace("`", "")
    check("G7 the Work log retains central nonclaims",
          all(fragment in work for fragment in (
              "negative_for_M_total", "infinite-distance", "global shortest",
              "polynomial", "Work 91", "S^3"
          )))
    ledger = json.loads((ROOT / "theorem-ledger.json").read_text(encoding="utf-8"))
    row = next(item for item in ledger["records"]
               if item["id"] == "geometry.kernel-path-complexity")
    implementation = set(required)
    planned = ledger["updated_after_work"] <= 89 and row["status"] == "open"
    promoted = (
        ledger["updated_after_work"] >= 90
        and row["status"] in {"computed", "refuted"}
        and implementation <= set(row["evidence"])
        and implementation <= set(ledger["artifact_index"][row["id"]])
    )
    check("G8 the ledger permits only pre-review open or scoped promotion",
          planned or promoted)
    inherited = next(item for item in ledger["records"]
                     if item["id"] == "rewrite.unrestricted-evaluation-connectivity")
    check("G9 inherited unrestricted connectivity remains open",
          inherited["status"] == "open")
    coverage = (ROOT / "audit-4-coverage.md").read_text(encoding="utf-8")
    row90 = next(line for line in coverage.splitlines()
                 if line.startswith("| 90 | `exp105` |"))
    check("G10 cumulative coverage retains one phase-aware Work-90 row",
          coverage.count("| 90 | `exp105` |") == 1
          and any(word in row90 for word in ("planned", "live", "complete")))
    digests = {row: hashlib.sha256((ROOT / row).read_bytes()).hexdigest()
               for row in required}
    check("G11 artifact hashes are exact and pairwise distinct",
          len(set(digests.values())) == 4
          and all(re.fullmatch(r"[0-9a-f]{64}", value)
                  for value in digests.values()))
    return {"artifact_digests": digests,
            "ledger_phase": (ledger["updated_after_work"], row["status"])}


print("Experiment 105 -- honest geometric path bounds", flush=True)
_probe = kb.build_work90_probe()
_source = source_measure_panel(_probe)
_no_total = no_total_panel(_probe)
_paths = path_cost_panel(_probe)
_potential = potential_panel(_probe)
_boundaries = boundary_panel(_probe)
_attacks = attack_panel(_probe)
_repository = repository_panel()


EXPECTED_CHECKS = 82
if PASS != EXPECTED_CHECKS:
    raise AssertionError(f"expected {EXPECTED_CHECKS} checks, observed {PASS}")
_manifest = {
    "source": _source,
    "no_total": _no_total,
    "paths": _paths,
    "potential": _potential,
    "boundaries": _boundaries,
    "attacks": _attacks,
    "repository": _repository,
}
MANIFEST_SHA256 = independent_digest(_manifest)
print(f"\nExperiment 105 complete: {PASS} PASS, 0 FAIL", flush=True)
print(f"Manifest SHA-256: {MANIFEST_SHA256}", flush=True)
