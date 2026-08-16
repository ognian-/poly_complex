"""Experiment 104 -- exact proof paths, obstructions, and scoped unknowns.

The gate independently replays the Work-89 obstruction without invoking a
search, reconstructs shortest paths in the complete named ONE_FOUR induced
universe, directly replays both move directions, and attacks the proof-DAG,
inverse payload, context, endpoint, source-pin, and three-valued boundaries.
"""

from __future__ import annotations

from collections import Counter, deque
from dataclasses import FrozenInstanceError, fields, is_dataclass, replace
from enum import Enum
import hashlib
import json
from pathlib import Path
import re
import sys

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import arithmetic_macroball as am  # noqa: E402
from apoly import boundary_fibration as bf  # noqa: E402
from apoly import kernel_paths as kp  # noqa: E402
from apoly import kernel_falsifier as kf  # noqa: E402


if len(sys.argv) != 1:
    raise SystemExit("exp104 accepts no arguments")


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


def canonical_data(value: object) -> object:
    if isinstance(value, Enum):
        return value.value
    if isinstance(value, sp.Basic):
        return {"sympy-srepr": sp.srepr(value)}
    if is_dataclass(value) and not isinstance(value, type):
        return {field.name: canonical_data(getattr(value, field.name))
                for field in fields(value)}
    if type(value) is tuple:
        return [canonical_data(row) for row in value]
    if type(value) is frozenset:
        return sorted((canonical_data(row) for row in value), key=repr)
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


def all_frozen(value: object, seen: set[int] | None = None) -> bool:
    visited = set() if seen is None else seen
    marker = id(value)
    if marker in visited:
        return True
    visited.add(marker)
    if type(value) in (list, dict, set, bytearray):
        return False
    if type(value) in (tuple, frozenset):
        return all(all_frozen(row, visited) for row in value)
    if is_dataclass(value) and not isinstance(value, type):
        params = getattr(type(value), "__dataclass_params__", None)
        return bool(params and params.frozen) and all(
            all_frozen(getattr(value, field.name), visited) for field in fields(value)
        )
    return True


def independent_label(label: am.AtomicLabel) -> sp.Expr:
    if label.kind is am.LabelKind.ZERO:
        return sp.Integer(0)
    if label.kind is am.LabelKind.ONE:
        return sp.Integer(1)
    if label.kind is am.LabelKind.NEG_ONE:
        return sp.Integer(-1)
    if label.kind is am.LabelKind.ATOM and type(label.atom_code) is int:
        return sp.Symbol(f"x_{label.atom_code + 1}", integer=True)
    raise ValueError("malformed atomic label")


def independent_phi(endpoint: kp.CertifiedEndpointBinding) -> str:
    sphere = endpoint.endpoint.semantic_macroball.rebuild().semantic
    result: sp.Expr = sp.Integer(0)
    for face in sphere.faces:
        term: sp.Expr = sp.Integer(1)
        for vertex in face.cycle:
            term *= independent_label(sphere.label_map[vertex])
        result += term
    return sp.srepr(sp.expand(result))


def independent_detector(endpoint: kp.CertifiedEndpointBinding) -> tuple[object, ...]:
    sphere = endpoint.endpoint.semantic_macroball.rebuild().semantic
    labels = sphere.label_map
    occurrences = []
    for face in sphere.faces:
        face_labels = tuple(labels[vertex] for vertex in face.cycle)
        if any(label.kind is am.LabelKind.ZERO for label in face_labels):
            continue
        sign = -1 if sum(label.kind is am.LabelKind.NEG_ONE
                         for label in face_labels) % 2 else 1
        atoms = tuple(sorted(
            int(label.atom_code) for label in face_labels
            if label.kind is am.LabelKind.ATOM and label.atom_code is not None
        ))
        occurrences.append((sign, atoms))
    vertex_counts = Counter((row.kind.value, row.atom_code) for row in labels.values())
    incidence_counts = Counter(
        (labels[vertex].kind.value, labels[vertex].atom_code)
        for face in sphere.faces for vertex in face.cycle
    )
    edges = {
        tuple(sorted((face.cycle[index],
                      face.cycle[(index + 1) % len(face.cycle)])))
        for face in sphere.faces for index in range(len(face.cycle))
    }
    profile = (
        tuple(sorted((kind, atom, count)
                     for (kind, atom), count in vertex_counts.items())),
        tuple(sorted((kind, atom, count)
                     for (kind, atom), count in incidence_counts.items())),
        len(labels), len(edges), len(sphere.faces),
    )
    return tuple(sorted(occurrences)), profile


def independent_adjacency(universe: kf.FiniteUniverseCertificate):
    adjacency = {row.state_key: [] for row in universe.states}
    for edge in universe.edges:
        adjacency[edge.source_key].append((
            edge.target_key, edge.forward_occurrence_digest,
        ))
        adjacency[edge.target_key].append((
            edge.source_key, edge.inverse_occurrence_digest,
        ))
    return {key: tuple(sorted(rows)) for key, rows in adjacency.items()}


def independent_distances(adjacency, source):
    queue = deque([source])
    distance = {source: 0}
    while queue:
        current = queue.popleft()
        for target, _ in adjacency[current]:
            if target not in distance:
                distance[target] = distance[current] + 1
                queue.append(target)
    return distance


def independent_replay_vertical(
    source: kp.InducedEndpointBinding,
    ground: kp.GroundMoveOccurrence,
) -> bf.CertifiedFibreCarrier:
    cursor = source.endpoint.endpoint.certified_fibre
    matches = tuple(
        row for row in bf.vertical_neighbors(cursor.current)
        if row.source.oriented_tetrahedra == ground.source_key[1]
        and row.target.oriented_tetrahedra == ground.target_key[1]
        and row.site == ground.site
        and row.inverse_site == ground.inverse_site
        and row.guard.digest == ground.guard_digest
    )
    if len(matches) != 1:
        raise AssertionError("independent occurrence replay was not unique")
    return bf.transport_vertical(cursor, matches[0])


def source_union_panel() -> tuple[kp.Work89SourceBinding, dict[str, object]]:
    section("A. Source binding and exact answer union")
    binding = kp.work89_source_binding()
    check("A1 the Work-89 source binding replays", binding.verifies())
    check("A2 both dependency hashes match independent source bytes",
          hashlib.sha256((ROOT / "apoly/kernel_falsifier.py").read_bytes()).hexdigest()
          == binding.work87_source_sha256 == kp.FROZEN_WORK87_SOURCE_SHA256
          and hashlib.sha256(
              (ROOT / "apoly/geometric_kernel_classification.py").read_bytes()
          ).hexdigest() == binding.work88_source_sha256
          == kp.FROZEN_WORK88_SOURCE_SHA256)
    check("A3 the binding selects only the reviewed negative branch",
          binding.selected_verdict.value == "negative_for_M_total"
          and binding.presentation_digest == kf.FROZEN_WORK85_TOTAL_DIGEST)
    check("A4 required dependency exports are unique and public",
          len(kp.REQUIRED_WORK87_EXPORTS) == len(set(kp.REQUIRED_WORK87_EXPORTS))
          and len(kp.REQUIRED_WORK88_EXPORTS) == len(set(kp.REQUIRED_WORK88_EXPORTS))
          and all(name in kp._work87.__all__ for name in kp.REQUIRED_WORK87_EXPORTS)
          and all(name in kp._work88.__all__ for name in kp.REQUIRED_WORK88_EXPORTS))
    check("A5 the answer enum is exactly Path/Obstruction/ScopedUnknown",
          tuple(row.value for row in kp.AnswerKind)
          == ("Path", "Obstruction", "ScopedUnknown"))
    check("A6 validator rejects values outside the exact union",
          not kp.validate_answer(object()))
    check("A7 production records are recursively immutable", all_frozen(binding))
    return binding, {
        "binding_digest": binding.binding_digest,
        "work87_source": binding.work87_source_sha256,
        "work88_source": binding.work88_source_sha256,
    }


def obstruction_panel() -> tuple[kp.Obstruction, dict[str, object]]:
    section("B. Search-free obstruction and all-degree compiler")
    classification = kp.build_geometric_kernel_classification()
    witness = classification.decision.negative_for_m_total.decisive_witness
    request = kp.make_request(witness.source.gball, witness.target.gball)
    answer = kp.answer_request(request)
    check("B1 K0/G(empty) returns the Obstruction branch",
          type(answer) is kp.Obstruction and kp.validate_answer(answer))
    assert type(answer) is kp.Obstruction
    source_detector = independent_detector(request.source)
    target_detector = independent_detector(request.target)
    check("B2 an independent evaluator confirms exact equal Phi",
          independent_phi(request.source) == independent_phi(request.target)
          == sp.srepr(sp.Integer(0)))
    check("B3 an independent detector reconstruction separates the endpoints",
          source_detector != target_detector
          and source_detector[0] == target_detector[0] == ())
    check("B4 the obstruction carries no failed search trace",
          answer.search_trace is None and answer.derivation.search_invoked is False)
    check("B5 every frozen Mv schema is present in the derivation",
          tuple(row[0] for row in answer.derivation.vertical_schema_rows)
          == kf.FROZEN_VERTICAL_IDS)
    check("B6 the empty Mh family is literal",
          answer.derivation.horizontal_schema_rows == ())
    check("B7 both Egeom directions and arbitrary path induction are retained",
          tuple(row[0] for row in answer.derivation.structural_equation_rows)
          == kf.FROZEN_STRUCTURAL_IDS
          and answer.derivation.arbitrary_finite_path_length
          and answer.derivation.arbitrary_intermediate_size)
    check("B8 the conclusion is only for exact frozen M_total",
          answer.no_frozen_mtotal_path
          and not answer.negative_for_all_finite_locality
          and not answer.inherited_connectivity_settled)
    compiler = kp.parametric_obstruction_compiler()
    check("B9 the all-degree compiler is theorem-bound and scope-safe",
          compiler.verifies() and compiler.accepts_every_exact_nonnegative_degree
          and not compiler.all_finite_locality_claim
          and not compiler.inherited_connectivity_claim)
    degree_seven = kp.compile_cancellation_obstruction(7)
    check("B10 an unseen degree-seven member returns a checked obstruction",
          degree_seven.verifies()
          and degree_seven.supporting_family_degree == 7
          and degree_seven.source_detector != degree_seven.target_detector)
    check("B11 Boolean and negative family degrees fail exact admission",
          rejects(lambda: kp.compile_cancellation_obstruction(True), TypeError, "exact")
          and rejects(lambda: kp.compile_cancellation_obstruction(-1), ValueError,
                      "nonnegative"))
    check("B12 the decisive witness is not mislabeled as family-dependent",
          answer.supporting_family_degree is None
          and answer.supporting_family_member_digest is None)
    return answer, {
        "obstruction_digest": answer.answer_digest,
        "derivation_digest": answer.derivation.derivation_digest,
        "degree7_digest": degree_seven.answer_digest,
    }


def path_panel() -> tuple[kp.Path, kp.Path, kp.ProofDAGSharingCertificate, dict[str, object]]:
    section("C. Exact induced BFS, ground replay, and literal endpoints")
    universe = kp.replay_named_induced_universe(kf.UniverseStage.ONE_FOUR)
    edge = universe.edges[0]
    root = kp.build_induced_endpoint(kf.UniverseStage.ONE_FOUR, edge.source_key)
    child = kp.build_induced_endpoint(kf.UniverseStage.ONE_FOUR, edge.target_key)
    check("C1 the named induced universe is exact and fully loaded",
          universe.bound.expected_state_count == len(universe.states) == 468
          and universe.bound.expected_edge_count == len(universe.edges) == 432
          and universe.exhausts_declared_universe
          and not universe.exhausts_all_certified_balls)
    check("C2 both requested endpoints carry local replay certificates",
          root.verifies() and child.verifies()
          and root.endpoint.locally_replayable_certificate
          and child.endpoint.locally_replayable_certificate
          and not root.endpoint.trusted_recognition_used_as_certificate
          and not child.endpoint.trusted_recognition_used_as_certificate)
    forward = kp.answer_request(kp.make_induced_request(root, child))
    reverse = kp.answer_request(kp.make_induced_request(child, root))
    check("C3 both edge directions return exact Path answers",
          type(forward) is kp.Path and kp.validate_answer(forward)
          and type(reverse) is kp.Path and kp.validate_answer(reverse))
    assert type(forward) is kp.Path and type(reverse) is kp.Path
    adjacency = independent_adjacency(universe)
    distances = independent_distances(adjacency, edge.source_key)
    reverse_distances = independent_distances(adjacency, edge.target_key)
    check("C4 an independent complete BFS proves both distances are one",
          distances[edge.target_key] == reverse_distances[edge.source_key] == 1
          == forward.bfs.shortest_distance == reverse.bfs.shortest_distance)
    check("C5 shortestness uses the entire named graph without pruning",
          forward.bfs.all_universe_states_loaded
          and forward.bfs.all_universe_edges_loaded
          and forward.bfs.pruning_reasons == ()
          and len(forward.bfs.distance_rows) == 13)
    f_ground = kp.unroll_proof_dag(forward.proof_dag, forward.bfs.stage)
    r_ground = kp.unroll_proof_dag(reverse.proof_dag, reverse.bfs.stage)
    check("C6 each one-edge DAG unrolls to one fully ground occurrence",
          len(f_ground) == len(r_ground) == 1
          and f_ground[0].substitution == r_ground[0].substitution == ()
          and f_ground[0].context_embedding == r_ground[0].context_embedding
          == kp.GROUND_CONTEXT)
    check("C7 forward/reverse payloads are literal inverses",
          f_ground[0].direction is kp.GroundDirection.FORWARD
          and r_ground[0].direction is kp.GroundDirection.REVERSE
          and f_ground[0].occurrence_payload_digest
          == r_ground[0].inverse_payload_digest
          and f_ground[0].inverse_payload_digest
          == r_ground[0].occurrence_payload_digest)
    direct_forward = independent_replay_vertical(root, f_ground[0])
    direct_reverse = independent_replay_vertical(child, r_ground[0])
    check("C8 direct boundary-fibration replay reaches both requested states",
          direct_forward.current == child.endpoint.endpoint.certified_fibre.current
          and direct_reverse.current == root.endpoint.endpoint.certified_fibre.current)
    check("C9 every intermediate canonical key is retained",
          forward.intermediate_canonical_keys
          == (edge.source_key, edge.target_key)
          and reverse.intermediate_canonical_keys
          == (edge.target_key, edge.source_key))
    check("C10 reverse replay accepts proof-history difference only",
          reverse.terminal_match.semantic_snapshot_literal
          and reverse.terminal_match.oriented_carrier_state_literal
          and reverse.terminal_match.certification_history_may_differ
          and reverse.terminal_match.work79_isomorphism_contract
          == kp.WORK79_ENDPOINT_ISOMORPHISM_CONTRACT)
    identity = kp.answer_request(kp.make_request(
        root.endpoint.endpoint, root.endpoint.endpoint
    ))
    check("C11 a global literal identity receives the exact empty Path",
          type(identity) is kp.Path and identity.verifies()
          and identity.bfs is None and identity.global_shortest_claim
          and identity.frozen_step_digests == ())
    sharing = kp.build_sharing_fixture()
    check("C12 the proof DAG shares one repeated ground subpath",
          sharing.verifies() and sharing.repeated_subpath_shared
          and sharing.unique_step_nodes == 2 < sharing.unrolled_step_count == 3)
    check("C13 deterministic unrolling preserves the repeated order",
          sharing.unrolled_occurrence_digests[0]
          == sharing.unrolled_occurrence_digests[2]
          and sharing.unrolled_occurrence_digests[0]
          != sharing.unrolled_occurrence_digests[1])
    check("C14 DAG sharing makes no shortest/circuit/EF claim",
          not sharing.shortest_path_claim
          and not sharing.circuit_or_extension_complexity_claim
          and not forward.global_shortest_claim
          and not forward.universal_path_compiler_claim)
    return forward, reverse, sharing, {
        "universe_digest": universe.certificate_digest,
        "forward_path": forward.answer_digest,
        "reverse_path": reverse.answer_digest,
        "sharing_digest": sharing.certificate_digest,
    }


def unknown_panel(forward: kp.Path) -> tuple[kp.ScopedUnknown, dict[str, object]]:
    section("D. Typed global unknown")
    source = forward.request.source.endpoint
    target = forward.request.target.endpoint
    request = kp.make_request(source, target)
    answer = kp.answer_request(request)
    check("D1 equal-detector endpoints outside a named request return ScopedUnknown",
          type(answer) is kp.ScopedUnknown and kp.validate_answer(answer))
    assert type(answer) is kp.ScopedUnknown
    check("D2 unknown carries exact missing global obligations",
          answer.reason is kp.UnknownReason.GLOBAL_COMPILER_UNAVAILABLE
          and answer.bfs is None and len(answer.missing_obligations) == 2)
    check("D3 unknown is never serialized as false",
          not answer.global_no_path_claim and not answer.serialized_as_false
          and not answer.all_finite_locality_claim)
    check("D4 no induced-universe no-path fact is fabricated",
          not answer.induced_universe_exhausted and not answer.induced_no_path)
    check("D5 endpoint equality is exact even though global connectivity is open",
          request.equality.verifies(request.source, request.target)
          and request.source.endpoint.occurrence_tokens
          == request.target.endpoint.occurrence_tokens
          and request.source.endpoint.profile == request.target.endpoint.profile)
    return answer, {"unknown_digest": answer.answer_digest,
                    "reason": answer.reason.value}


def attack_panel(
    obstruction: kp.Obstruction,
    forward: kp.Path,
    unknown: kp.ScopedUnknown,
    sharing: kp.ProofDAGSharingCertificate,
) -> dict[str, object]:
    section("E. Freshly resealed adversarial attacks")
    binding = replace(kp.work89_source_binding(), work88_source_sha256="0" * 64)
    binding = reseal(binding, "binding_digest")
    check("E1 a stale Work-88 source pin is rejected", not binding.verifies())
    binding = replace(kp.work89_source_binding(),
                      required_work87_exports=kp.REQUIRED_WORK87_EXPORTS[:-1])
    binding = reseal(binding, "binding_digest")
    check("E2 a missing dependency export is rejected", not binding.verifies())

    endpoint = replace(forward.request.source, carrier_state_digest="0" * 64)
    endpoint = reseal(endpoint, "binding_digest")
    request = replace(forward.request, source=endpoint,
                      source_binding_digest=endpoint.binding_digest)
    request = reseal(request, "request_digest")
    check("E3 a stale carrier certificate cannot enter a request",
          not request.verifies())
    equality = replace(forward.request.equality,
                       target_phi_srepr=sp.srepr(sp.Integer(7)))
    equality = reseal(equality, "evidence_digest")
    request = replace(forward.request, equality=equality)
    request = reseal(request, "request_digest")
    check("E4 a forged equal-Phi witness is rejected", not request.verifies())

    stage = forward.bfs.stage
    universe = kp.replay_named_induced_universe(stage)
    invariant = kf.fixed_presentation_invariant()
    ground = kp.unroll_proof_dag(forward.proof_dag, stage)[0]
    mutated = replace(ground, inverse_payload_digest="0" * 64)
    mutated = reseal(mutated, "occurrence_digest")
    check("E5 a missing inverse payload fails ground replay",
          not mutated.verifies(universe, invariant))
    mutated = replace(ground, context_embedding="foreign-context")
    mutated = reseal(mutated, "occurrence_digest")
    check("E6 a context mismatch fails ground replay",
          not mutated.verifies(universe, invariant))
    mutated = replace(ground, substitution=(("target", "oracle"),))
    mutated = reseal(mutated, "occurrence_digest")
    check("E7 a hidden target substitution fails ground replay",
          not mutated.verifies(universe, invariant))
    mutated = replace(ground, certificate_dependencies=ground.certificate_dependencies[:-1])
    mutated = reseal(mutated, "occurrence_digest")
    check("E8 a dropped certificate dependency fails ground replay",
          not mutated.verifies(universe, invariant))

    dag = sharing.dag
    root = next(row for row in dag.nodes if row.node_id == dag.root_node_id)
    cyclic_root = replace(root, dependencies=(root.node_id,))
    cyclic_root = reseal(cyclic_root, "node_digest")
    cyclic = replace(dag, nodes=tuple(
        cyclic_root if row.node_id == root.node_id else row for row in dag.nodes
    ))
    cyclic = reseal(cyclic, "dag_digest")
    check("E9 a freshly sealed proof-DAG cycle is rejected",
          not cyclic.verifies(universe, invariant))
    hidden_id = production_digest(("exp104-hidden-cycle", dag.dag_digest))
    hidden = kp.ProofDAGNode(
        hidden_id,
        kp.DagNodeKind.CONCAT,
        dag.source_key,
        dag.source_key,
        None,
        (hidden_id,),
        "",
    )
    hidden = reseal(hidden, "node_digest")
    unreachable_cycle = replace(dag, nodes=dag.nodes + (hidden,))
    unreachable_cycle = reseal(unreachable_cycle, "dag_digest")
    check("E10 an unreachable freshly sealed DAG cycle is rejected",
          not unreachable_cycle.verifies(universe, invariant))
    missing = replace(dag, nodes=tuple(row for row in dag.nodes
                                      if row.node_id != dag.nodes[0].node_id))
    missing = reseal(missing, "dag_digest")
    check("E11 a missing referenced DAG leaf is rejected",
          not missing.verifies(universe, invariant))

    match = replace(forward.terminal_match, requested_target_digest="0" * 64)
    match = reseal(match, "match_digest")
    path = replace(forward, terminal_match=match)
    path = reseal(path, "answer_digest")
    check("E12 a preferred representative cannot replace literal L",
          not path.verifies())
    bfs = replace(forward.bfs, pruning_reasons=("exit-pruned",))
    bfs = reseal(bfs, "bfs_digest")
    path = replace(forward, bfs=bfs)
    path = reseal(path, "answer_digest")
    check("E13 shortestness after pruning exits is rejected", not path.verifies())

    forged_unknown = replace(unknown, serialized_as_false=True)
    forged_unknown = reseal(forged_unknown, "answer_digest")
    check("E14 unknown cannot be serialized as false", not forged_unknown.verifies())
    forged_unknown = replace(unknown, global_no_path_claim=True)
    forged_unknown = reseal(forged_unknown, "answer_digest")
    check("E15 finite or missing search cannot become global no-path",
          not forged_unknown.verifies())
    forged_unknown = replace(unknown, kind=kp.AnswerKind.OBSTRUCTION)
    forged_unknown = reseal(forged_unknown, "answer_digest")
    check("E16 answer branches cannot be relabelled", not kp.validate_answer(forged_unknown))

    foreign_key = next(
        row.state_key for row in universe.states
        if row.seed_key != forward.bfs.source_key[0]
    )
    foreign_bfs = kp.replay_induced_bfs(
        stage, forward.bfs.source_key, foreign_key
    )
    forged_unknown = replace(
        unknown,
        reason=kp.UnknownReason.NO_PATH_IN_NAMED_INDUCED_UNIVERSE,
        bfs=foreign_bfs,
        missing_obligations=(
            "coverage of paths whose intermediates leave the named induced universe",
        ),
        induced_universe_exhausted=True,
        induced_no_path=True,
    )
    forged_unknown = reseal(forged_unknown, "answer_digest")
    check("E17 a valid but foreign unreachable BFS cannot bind a global request",
          foreign_bfs.verifies()
          and not foreign_bfs.reachable_in_induced_universe
          and not forged_unknown.verifies())
    forged_unknown = replace(unknown, request=forward.request)
    forged_unknown = reseal(forged_unknown, "answer_digest")
    check("E18 global-compiler unknown rejects an induced request domain",
          not forged_unknown.verifies())
    forged_unknown = replace(unknown, request=obstruction.request)
    forged_unknown = reseal(forged_unknown, "answer_digest")
    check("E19 ScopedUnknown cannot overlap a detector obstruction",
          not forged_unknown.verifies())

    forged_obstruction = replace(obstruction, search_trace=("failed-BFS",))
    forged_obstruction = reseal(forged_obstruction, "answer_digest")
    check("E20 an obstruction cannot carry a failed search trace",
          not forged_obstruction.verifies())
    forged_obstruction = replace(obstruction, negative_for_all_finite_locality=True)
    forged_obstruction = reseal(forged_obstruction, "answer_digest")
    check("E21 fixed-M_total failure cannot become all-finite locality",
          not forged_obstruction.verifies())
    derivation = replace(obstruction.derivation, search_invoked=True)
    derivation = reseal(derivation, "derivation_digest")
    forged_obstruction = replace(obstruction, derivation=derivation)
    forged_obstruction = reseal(forged_obstruction, "answer_digest")
    check("E22 the invariant derivation cannot hide a search",
          not forged_obstruction.verifies())
    derivation = replace(obstruction.derivation,
                         vertical_schema_rows=obstruction.derivation.vertical_schema_rows[:-1])
    derivation = reseal(derivation, "derivation_digest")
    forged_obstruction = replace(obstruction, derivation=derivation)
    forged_obstruction = reseal(forged_obstruction, "answer_digest")
    check("E23 dropping one Mv case invalidates the obstruction",
          not forged_obstruction.verifies())
    check("E24 frozen answers reject direct mutation",
          rejects(lambda: setattr(forward, "answer_digest", "0" * 64),
                  FrozenInstanceError))
    return {"attack_count": 24, "cycle_dag": cyclic.dag_digest,
            "unreachable_cycle_dag": unreachable_cycle.dag_digest,
            "foreign_bfs": foreign_bfs.bfs_digest}


def repository_panel() -> dict[str, object]:
    section("F. Repository and phase-aware manifest")
    required = (
        "apoly/kernel_paths.py",
        "experiments/exp104_kernel_paths.py",
        "work-89.md",
    )
    check("F1 all three primary Work-89 artifacts exist",
          all((ROOT / row).is_file() for row in required))
    production = (ROOT / required[0]).read_text(encoding="utf-8")
    check("F2 production defines the exact three answer payloads",
          all(f"class {name}:" in production
              for name in ("Path", "Obstruction", "ScopedUnknown")))
    check("F3 production contains no random, timed, or numeric fallback",
          all(token not in production for token in (
              "import random", "from random", "time.time", "numpy", "float("
          )))
    check("F4 public exports are unique and resolved",
          len(kp.__all__) == len(set(kp.__all__))
          and all(hasattr(kp, name) for name in kp.__all__))
    work = " ".join((ROOT / required[2]).read_text(encoding="utf-8").split()).replace("`", "")
    check("F5 the Work log records all three exact branches",
          all(fragment in work for fragment in (
              "Path", "Obstruction", "ScopedUnknown", "negative_for_M_total"
          )))
    check("F6 the Work log retains central nonclaims",
          all(fragment in work for fragment in (
              "all finite local presentations", "global shortest",
              "arithmetic-circuit", "extension-complexity"
          )))
    ledger = json.loads((ROOT / "theorem-ledger.json").read_text(encoding="utf-8"))
    row = next(item for item in ledger["records"]
               if item["id"] == "geometry.kernel-paths")
    implementation = set(required)
    planned = ledger["updated_after_work"] <= 88 and row["status"] == "open"
    promoted = (
        ledger["updated_after_work"] >= 89
        and row["status"] in {"computed", "refuted"}
        and implementation <= set(row["evidence"])
        and implementation <= set(ledger["artifact_index"][row["id"]])
    )
    check("F7 the ledger permits only pre-review open or scoped promotion",
          planned or promoted)
    inherited = next(item for item in ledger["records"]
                     if item["id"] == "rewrite.unrestricted-evaluation-connectivity")
    check("F8 inherited unrestricted connectivity remains open",
          inherited["status"] == "open")
    coverage = (ROOT / "audit-4-coverage.md").read_text(encoding="utf-8")
    row89 = next(line for line in coverage.splitlines()
                 if line.startswith("| 89 | `exp104` |"))
    check("F9 cumulative coverage retains one phase-aware Work-89 row",
          coverage.count("| 89 | `exp104` |") == 1
          and any(word in row89 for word in ("planned", "live", "complete")))
    digests = {row: hashlib.sha256((ROOT / row).read_bytes()).hexdigest()
               for row in required}
    check("F10 artifact hashes are exact and pairwise distinct",
          len(set(digests.values())) == 3
          and all(re.fullmatch(r"[0-9a-f]{64}", value)
                  for value in digests.values()))
    return {"artifact_digests": digests,
            "ledger_phase": (ledger["updated_after_work"], row["status"])}


print("Experiment 104 -- exact kernel path answers", flush=True)
_binding, _source = source_union_panel()
_obstruction, _obstruction_manifest = obstruction_panel()
_forward, _reverse, _sharing, _path_manifest = path_panel()
_unknown, _unknown_manifest = unknown_panel(_forward)
_attacks = attack_panel(_obstruction, _forward, _unknown, _sharing)
_repository = repository_panel()


EXPECTED_CHECKS = 72
if PASS != EXPECTED_CHECKS:
    raise AssertionError(f"expected {EXPECTED_CHECKS} checks, observed {PASS}")
_manifest = {
    "source": _source,
    "obstruction": _obstruction_manifest,
    "paths": _path_manifest,
    "unknown": _unknown_manifest,
    "attacks": _attacks,
    "repository": _repository,
}
MANIFEST_SHA256 = independent_digest(_manifest)
print(f"\nExperiment 104 complete: {PASS} PASS, 0 FAIL", flush=True)
print(f"Manifest SHA-256: {MANIFEST_SHA256}", flush=True)
