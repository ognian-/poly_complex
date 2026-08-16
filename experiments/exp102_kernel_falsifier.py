"""Experiment 102 -- independent escalating falsifier and invariant discovery.

This no-argument Work-87 gate attacks the final Work-85 presentation from a
second representation.  It keeps every bounded search at ``UNKNOWN``, replays
the all-schema ``(U, profile)`` invariant, exercises an arbitrary-degree
cancellation family, recomputes the final Work-83 lattice gap, and audits the
typed factorization without issuing Work 88's classification verdict.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import FrozenInstanceError, fields, is_dataclass, replace
from enum import Enum
import hashlib
import itertools
import json
import math
from pathlib import Path
import re
import sys

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import arithmetic_macroball as am  # noqa: E402
from apoly import boundary_fibration as bf  # noqa: E402
from apoly import geometric_polygraph as gp  # noqa: E402
from apoly import kernel_falsifier as kf  # noqa: E402
from apoly import kernel_gadgets as kg  # noqa: E402
from apoly import kernel_gap as kgo  # noqa: E402
from apoly import proof_recognition as pr  # noqa: E402


if len(sys.argv) != 1:
    raise SystemExit("exp102 accepts no arguments")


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
        return {
            field.name: canonical_data(getattr(value, field.name))
            for field in fields(value)
        }
    if type(value) is tuple:
        return [canonical_data(item) for item in value]
    if type(value) is frozenset:
        return sorted(
            (canonical_data(item) for item in value),
            key=lambda item: json.dumps(item, sort_keys=True),
        )
    if type(value) is dict:
        return {
            str(key): canonical_data(item)
            for key, item in sorted(value.items(), key=lambda row: repr(row[0]))
        }
    if value is None or type(value) in (bool, int, str):
        return value
    raise TypeError(f"independent encoder refuses {type(value).__name__}")


def independent_digest(value: object) -> str:
    payload = json.dumps(
        canonical_data(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")
    return hashlib.sha256(payload).hexdigest()


def all_frozen(value: object, seen: set[int] | None = None) -> bool:
    visited = set() if seen is None else seen
    marker = id(value)
    if marker in visited:
        return True
    visited.add(marker)
    if type(value) in (list, dict, set, bytearray):
        return False
    if type(value) in (tuple, frozenset):
        return all(all_frozen(item, visited) for item in value)
    if is_dataclass(value) and not isinstance(value, type):
        params = getattr(type(value), "__dataclass_params__", None)
        return bool(params and params.frozen) and all(
            all_frozen(getattr(value, field.name), visited) for field in fields(value)
        )
    return True


def permutation_sign(permutation: tuple[int, ...]) -> int:
    inversions = sum(
        permutation[left] > permutation[right]
        for left in range(len(permutation))
        for right in range(left + 1, len(permutation))
    )
    return -1 if inversions % 2 else 1


def reindex_labeling(
    labeling: tuple[kf.LabelToken, ...], permutation: tuple[int, ...]
) -> tuple[kf.LabelToken, ...]:
    target: list[kf.LabelToken | None] = [None] * 4
    for source, destination in enumerate(permutation):
        target[destination] = labeling[source]
    if any(item is None for item in target):
        raise AssertionError("independent permutation missed a vertex")
    return tuple(target)  # type: ignore[return-value]


INDEPENDENT_TETRA_FACES = (
    (1, 2, 3), (0, 3, 2), (0, 1, 3), (0, 2, 1),
)


def independent_label_signature(
    token: kf.LabelToken,
) -> tuple[str, int | None]:
    return {
        kf.LabelToken.ZERO: (am.LabelKind.ZERO.value, None),
        kf.LabelToken.ONE: (am.LabelKind.ONE.value, None),
        kf.LabelToken.NEG_ONE: (am.LabelKind.NEG_ONE.value, None),
        kf.LabelToken.X0: (am.LabelKind.ATOM.value, 0),
    }[token]


def independent_label_polynomial(token: kf.LabelToken) -> sp.Expr:
    return {
        kf.LabelToken.ZERO: sp.Integer(0),
        kf.LabelToken.ONE: sp.Integer(1),
        kf.LabelToken.NEG_ONE: sp.Integer(-1),
        kf.LabelToken.X0: sp.Symbol("x_1", integer=True),
    }[token]


def independent_rotation(values: tuple[object, ...]) -> tuple[object, ...]:
    return min(values[index:] + values[:index] for index in range(len(values)))


def independent_seed_phi(labeling: tuple[kf.LabelToken, ...]) -> sp.Expr:
    return sp.expand(sum(
        math.prod(independent_label_polynomial(labeling[vertex])
                  for vertex in face)
        for face in INDEPENDENT_TETRA_FACES
    ))


def independent_seed_profile(labeling: tuple[kf.LabelToken, ...]) -> tuple[object, ...]:
    signatures = tuple(independent_label_signature(token) for token in labeling)
    vertices = Counter(signatures)
    incidences = Counter(
        signatures[vertex]
        for face in INDEPENDENT_TETRA_FACES
        for vertex in face
    )
    cycles = tuple(sorted(
        independent_rotation(tuple(signatures[vertex] for vertex in face))
        for face in INDEPENDENT_TETRA_FACES
    ))
    edges = {
        tuple(sorted((face[index], face[(index + 1) % len(face)])))
        for face in INDEPENDENT_TETRA_FACES
        for index in range(len(face))
    }
    return (
        tuple(sorted((kind, atom, count)
                     for (kind, atom), count in vertices.items())),
        tuple(sorted((kind, atom, count)
                     for (kind, atom), count in incidences.items())),
        cycles,
        tuple(sorted(len(face) for face in INDEPENDENT_TETRA_FACES)),
        4,
        len(edges),
        len(INDEPENDENT_TETRA_FACES),
    )


def generic_tetrahedron(name: str = "exp102-generic-x7") -> am.SemanticSphere:
    labels = (
        am.AtomicLabel.one(), am.AtomicLabel.one(),
        am.AtomicLabel.atom(0), am.AtomicLabel.atom(7),
    )
    return am.SemanticSphere(
        tuple(am.SemanticVertex(index, label) for index, label in enumerate(labels)),
        tuple(am.SemanticFace(index, cycle)
              for index, cycle in enumerate(INDEPENDENT_TETRA_FACES)),
        name,
    )


def graph_degree_sequence(sphere: am.SemanticSphere) -> tuple[int, ...]:
    edges = {
        tuple(sorted((face.cycle[index], face.cycle[(index + 1) % len(face.cycle)])))
        for face in sphere.faces
        for index in range(len(face.cycle))
    }
    counts = Counter(vertex for edge in edges for vertex in edge)
    return tuple(sorted(counts[vertex.identifier] for vertex in sphere.vertices))


def independent_carrier_boundary(
    oriented_tetrahedra: tuple[tuple[int, int, int, int], ...],
) -> tuple[tuple[tuple[int, int, int], int], ...]:
    """Reconstruct the signed simplicial boundary without Work-87 helpers."""

    coefficients: Counter[tuple[int, int, int]] = Counter()
    for tetrahedron in oriented_tetrahedra:
        for removed in range(4):
            face = tetrahedron[:removed] + tetrahedron[removed + 1:]
            support = tuple(sorted(face))
            permutation = tuple(support.index(vertex) for vertex in face)
            coefficients[support] += (-1 if removed % 2 else 1) * permutation_sign(
                permutation
            )
    return tuple(sorted((support, value) for support, value in coefficients.items()
                        if value))


def independent_quotient_signature(
    ambient_rank: int, columns: tuple[tuple[int, ...], ...]
) -> tuple[int, tuple[int, ...], int, tuple[int, ...]]:
    matrix = sp.Matrix(
        ambient_rank, len(columns), lambda row, column: columns[column][row]
    )
    rank = int(matrix.rank())
    divisors: list[int] = []
    for size in range(1, rank + 1):
        divisor = 0
        for rows in itertools.combinations(range(ambient_rank), size):
            for selected in itertools.combinations(range(len(columns)), size):
                divisor = math.gcd(
                    divisor, abs(int(matrix.extract(rows, selected).det()))
                )
        divisors.append(divisor)
    previous = 1
    torsion = []
    for divisor in divisors:
        factor = divisor // previous
        if factor > 1:
            torsion.append(factor)
        previous = divisor
    return ambient_rank - rank, tuple(torsion), rank, tuple(divisors)


def frozen_input_and_orbits_panel() -> dict[str, object]:
    section("A. Frozen input, independent A4 quotient, and generic labels")
    check("A1 the exact final Work-85 total digest is pinned",
          kf.FROZEN_WORK85_TOTAL_DIGEST
          == "9c038e4f46702668735c22832a17e3d56844d2ab2ae570e46077dc1cd105eac8")
    guard = kf.require_frozen_presentation(kf.FROZEN_WORK85_TOTAL_DIGEST)
    check("A2 the dynamic frozen-presentation guard accepts the final digest",
          guard.accepts(kf.FROZEN_WORK85_TOTAL_DIGEST))
    check("A3 the earlier Work-84 candidate digest fails closed",
          rejects(lambda: kf.require_frozen_presentation(
              kf.FROZEN_WORK84_CANDIDATE_DIGEST), ValueError,
              "only the final Work-85"))
    check("A4 a mutated frozen census cannot replay",
          not replace(guard, census=(18, 16, 2, 4, 2, 0, 3)).verifies())
    check("A5 the exact 18/16/2/4/2/0/4 census and 4/0/2 grammar survive",
          guard.census == (18, 16, 2, 4, 2, 0, 4)
          and (len(guard.vertical_schema_ids), len(guard.horizontal_schema_ids),
               len(guard.structural_equation_ids)) == (4, 0, 2))

    permutations = tuple(
        row for row in itertools.permutations(range(4))
        if permutation_sign(row) == 1
    )
    production_permutations = kf.orientation_preserving_tetra_permutations()
    check("A6 independent parity produces exactly the same 12-element A4",
          len(permutations) == 12 and permutations == production_permutations)
    check("A7 independent composition closes the derived A4",
          {tuple(left[right[index]] for index in range(4))
           for left in permutations for right in permutations} == set(permutations))
    alphabet = tuple(kf.LabelToken)
    independent_orbits: dict[tuple[int, ...], set[tuple[kf.LabelToken, ...]]] = {}
    for labeling in itertools.product(alphabet, repeat=4):
        orbit = {reindex_labeling(labeling, permutation)
                 for permutation in permutations}
        key = min(tuple(item.value for item in row) for row in orbit)
        independent_orbits.setdefault(key, set()).update(orbit)
    seeds = kf._tetra_seeds()
    check("A8 the independent quotient has 36 orbits covering all 256 labelings",
          len(independent_orbits) == len(seeds) == 36
          and sum(len(orbit) for orbit in independent_orbits.values()) == 256)
    check("A9 production representatives equal the independent canonical keys",
          tuple(row.key for row in seeds) == tuple(sorted(independent_orbits)))
    check("A10 every seed satisfies orbit-stabilizer and has an exact profile",
          all(len(row.orbit) * len(row.stabilizer) == 12
              and row.profile.vertices == 4 and row.profile.faces == 4
              for row in seeds))

    generic = generic_tetrahedron()
    profile = kf.independent_boundary_profile(generic)
    x0, x7 = sp.symbols("x_1 x_8", integer=True)
    check("A11 the generic profile retains atom code 7 beyond the finite alphabet",
          profile.count_label_vertices(am.LabelKind.ATOM, 7) == 1
          and profile.count_label_incidences(am.LabelKind.ATOM, 7) == 3)
    check("A12 generic independent Phi uses both atom codes exactly",
          sp.expand(kf.independent_phi(generic))
          == sp.expand(2 * x0 * x7 + x0 + x7))
    check("A13 generic U retains four literal signed monomial occurrences",
          kf.independent_occurrences(generic)
          == ((1, (0,)), (1, (0, 7)), (1, (0, 7)), (1, (7,))))
    return {
        "guard": guard,
        "a4": permutations,
        "seed_keys": tuple(row.key for row in seeds),
        "generic_profile": profile,
    }


def finite_universe_panel(probe: kf.Work87Probe) -> dict[str, object]:
    section("B. Exact finite universes, trust separation, and move audits")
    universes = probe.universes
    check("B1 the three preregistered state/edge censuses are exact",
          tuple((len(row.states), len(row.edges)) for row in universes)
          == ((36, 0), (468, 432), (828, 792)))
    check("B2 stages retain their declared order and immutable bounds",
          tuple(row.bound.stage for row in universes) == tuple(kf.UniverseStage)
          and all(row.bound.verifies() for row in universes))
    check("B3 every stage starts from all 36 independently ordered seeds",
          all(tuple(seed.key for seed in row.seeds) == row.component_seed_keys
              and len(row.component_seed_keys) == 36 for row in universes))
    check("B4 every full state key and independent digest is unique",
          all(len({state.state_key for state in row.states}) == len(row.states)
              and len({state.state_digest for state in row.states}) == len(row.states)
              for row in universes))
    check("B5 production state digests are independently audited as injective",
          all(row.canonical_digest_collision_count == 0
              and len({state.production_state_digest for state in row.states})
              == len(row.states) for row in universes))
    check("B6 roots and successors retain distinct construction trust classes",
          all((state.history_depth == 0)
              is (state.trust_class is
                  kf.RecognitionTrustClass.CANONICAL_CONE_CERTIFICATE)
              for row in universes for state in row.states))
    check("B7 recognition and certificate-found subsets are separately serialized",
          all(row.recognized_state_keys == tuple(state.state_key for state in row.states)
              and row.certificate_found_state_keys == row.recognized_state_keys
              and all(state.trusted_backend_invoked and state.certificate_found
                      for state in row.states) for row in universes))

    first_seed = universes[0].seeds[0]
    sphere = kf._tetra_semantic_sphere(first_seed.labeling, "exp102-trust-seam")
    certified = bf.canonical_fibre_carrier(sphere)
    recognized = pr.recognize_trusted(certified.carrier)
    check("B8 RecognizedBall and CertifiedFibreCarrier remain different types",
          type(recognized) is pr.RecognizedBall
          and type(certified) is bf.CertifiedFibreCarrier
          and not isinstance(recognized, bf.CertifiedFibreCarrier))
    check("B9 trusted recognition does not pretend to be locally replayable",
          recognized.verifies_trusted_adapter()
          and recognized.locally_replayable is False
          and certified.verifies())

    edges = universes[-1].edges
    kinds = {row.identifier: row.kind for row in bf.M_V}
    state_by_key = {row.state_key: row for row in universes[-1].states}
    check("B10 every retained edge stores its literal inverse kind and sites",
          all(kinds[edge.inverse_schema_identifier]
              is kinds[edge.schema_identifier].inverse
              and edge.site == edge.independent_move_audit.site
              and edge.inverse_site == edge.independent_move_audit.inverse_site
              for edge in edges))
    check("B11 every edge independently preserves the signed carrier boundary",
          all(independent_carrier_boundary(edge.source_key[1])
              == independent_carrier_boundary(edge.target_key[1])
              == edge.independent_move_audit.common_boundary_chain
              == state_by_key[edge.source_key].carrier_audit.boundary_chain
              == state_by_key[edge.target_key].carrier_audit.boundary_chain
              and edge.independent_move_audit.removed_supports
              and edge.independent_move_audit.added_supports for edge in edges))
    check("B12 all four frozen directed move identifiers occur in the full stage",
          {edge.schema_identifier for edge in edges}
          | {edge.inverse_schema_identifier for edge in edges}
          == set(kf.FROZEN_VERTICAL_IDS))

    victim = universes[1]
    forged_states = list(victim.states)
    forged_states[1] = replace(
        forged_states[1],
        production_state_digest=forged_states[0].production_state_digest,
    )
    forged_collision = replace(victim, states=tuple(forged_states), certificate_digest="")
    forged_collision = replace(
        forged_collision,
        certificate_digest=kf._sha256(forged_collision.canonical_payload),
    )
    check("B13 a production-digest alias is rejected even with a fresh outer digest",
          not kf._universe_certificate_shape(forged_collision))
    omitted = replace(victim, edges=victim.edges[:-1], certificate_digest="")
    omitted = replace(omitted, certificate_digest=kf._sha256(omitted.canonical_payload))
    check("B14 deleting one inverse-backed edge invalidates exact universe shape",
          not kf._universe_certificate_shape(omitted))
    first_edge = victim.edges[0]
    forged_edge = replace(
        first_edge,
        inverse_occurrence_digest="0" * 64,
        undirected_edge_digest="",
    )
    forged_edge = replace(
        forged_edge,
        undirected_edge_digest=kf._sha256(forged_edge.canonical_payload),
    )
    inverse_omitted_edges = (forged_edge,) + victim.edges[1:]
    inverse_omitted = replace(
        victim, edges=inverse_omitted_edges, certificate_digest=""
    )
    inverse_omitted = replace(
        inverse_omitted,
        certificate_digest=kf._sha256(inverse_omitted.canonical_payload),
    )
    check("B15 an omitted inverse occurrence is rejected despite fresh nested seals",
          not kf._universe_certificate_shape(inverse_omitted))
    reordered = replace(victim, states=tuple(reversed(victim.states)), certificate_digest="")
    reordered = replace(reordered,
                        certificate_digest=kf._sha256(reordered.canonical_payload))
    check("B16 state order cannot detach from the canonical recognized-key order",
          not kf._universe_certificate_shape(reordered))

    original_neighbors = bf.vertical_neighbors
    bf.vertical_neighbors = lambda state: ()
    try:
        cache_attack_rejected = not victim.verifies()
    finally:
        bf.vertical_neighbors = original_neighbors
    check("B17 cached universe data cannot hide a changed neighbour dependency",
          cache_attack_rejected)
    promoted = replace(
        victim, exhausts_all_certified_balls=True, certificate_digest=""
    )
    promoted = replace(
        promoted, certificate_digest=kf._sha256(promoted.canonical_payload)
    )
    check("B18 a bounded certificate cannot be resealed as universal coverage",
          not kf._universe_certificate_shape(promoted))
    check("B19 every universe exhausts only its declared induced object set",
          all(row.exhausts_declared_universe is True
              and row.exhausts_all_certified_balls is False
              and row.global_verdict is kf.GlobalVerdict.UNKNOWN
              for row in universes))
    return {
        "counts": tuple((len(row.states), len(row.edges)) for row in universes),
        "digests": tuple(row.certificate_digest for row in universes),
    }


def finite_search_panel(probe: kf.Work87Probe) -> dict[str, object]:
    section("C. All-seed bounded searches and explicit exits")
    searches = probe.searches
    check("C1 every finite search retains the global verdict UNKNOWN",
          all(row.global_verdict is kf.GlobalVerdict.UNKNOWN for row in searches))
    check("C2 every declared universe is exhausted from all 36 roots",
          all(row.exhausted_declared_universe
              and row.component_count == 36
              and len(row.visited_state_keys) == row.bound.expected_state_count
              for row in searches))
    check("C3 exhaustive runs serialize exhaustion, depth, and boundary exits together",
          all(set(row.exits) == {
              kf.SearchExit.EXHAUSTED_DECLARED_UNIVERSE,
              kf.SearchExit.DEPTH_LIMIT,
              kf.SearchExit.BOUNDARY_LIMIT,
          } for row in searches))
    check("C4 every run supplies a concrete replayable outgoing frontier occurrence",
          all(len(row.frontier_witnesses) == 1
              and row.frontier_witnesses[0].outside_declared_keys
              and row.frontier_witnesses[0].crosses_depth_bound
              and row.frontier_witnesses[0].crosses_tetrahedron_bound
              for row in searches))
    seed_rows = tuple(
        (
            seed.key,
            sp.srepr(independent_seed_phi(seed.labeling)),
            independent_seed_profile(seed.labeling),
        )
        for seed in probe.universes[-1].seeds
    )
    independent_equal_phi = {
        tuple(sorted((left[0], right[0])))
        for index, left in enumerate(seed_rows)
        for right in seed_rows[index + 1:]
        if left[1] == right[1]
    }
    independent_separated = {
        tuple(sorted((left[0], right[0])))
        for index, left in enumerate(seed_rows)
        for right in seed_rows[index + 1:]
        if left[1] == right[1] and left[2] != right[2]
    }
    stored_pairs, stored_candidates, _ = kf._finite_candidates(
        probe.universes[-1].seeds
    )
    stored_separated = {
        (row.source_seed, row.target_seed) for row in stored_candidates
    }
    check("C5 a raw-label reconstruction gives the exact stored 59 separated pairs",
          all(row[1] == seed.phi_srepr
              and row[2] == seed.profile.canonical_payload
              for row, seed in zip(seed_rows, probe.universes[-1].seeds))
          and len(independent_equal_phi) == len(independent_separated) == 59
          and independent_equal_phi == independent_separated
          == set(stored_pairs) == stored_separated
          and all(row.equal_phi_cross_component_pair_count == 59
                  and row.profile_separated_pair_count == 59
                  for row in searches))
    check("C6 the requested K0/G0 normalization pair remains empty-U/equal-Phi",
          all(row.normalization_target_candidate is not None
              and row.normalization_target_candidate.source_seed == (0, 0, 0, 0)
              and row.normalization_target_candidate.target_seed == (0, 0, 1, 1)
              and row.normalization_target_candidate.source_occurrences == ()
              and row.normalization_target_candidate.target_occurrences == ()
              for row in searches))
    check("C7 every minimized finite witness is explicitly induced-subgraph only",
          all(row.minimized_candidate is not None
              and row.minimized_candidate.status
              == "induced-subgraph-separation-only" for row in searches))

    universe = probe.universes[-1]
    budget = kf.SearchBudget.exhaustive_for(universe.bound)
    depth = kf._run_finite_search_primitive(
        universe, replace(budget, maximum_depth=budget.maximum_depth - 1)
    )
    queue = kf._run_finite_search_primitive(
        universe, replace(budget, maximum_queue=budget.maximum_queue - 1)
    )
    states = kf._run_finite_search_primitive(
        universe, replace(budget, maximum_states=budget.maximum_states - 1)
    )
    boundary = kf._run_finite_search_primitive(
        universe,
        replace(budget,
                maximum_carrier_tetrahedra=budget.maximum_carrier_tetrahedra - 1),
    )
    check("C8 a tight depth cap produces only a typed depth exit",
          depth.exits == (kf.SearchExit.DEPTH_LIMIT,)
          and not depth.exhausted_declared_universe)
    check("C9 a tight simultaneous-frontier cap produces only a queue exit",
          queue.exits == (kf.SearchExit.QUEUE_LIMIT,)
          and queue.visited_state_keys == ())
    check("C10 a tight state cap produces only a state-count exit",
          states.exits == (kf.SearchExit.STATE_LIMIT,)
          and states.expanded_state_count == 0)
    check("C11 a tight carrier box produces only a boundary exit",
          boundary.exits == (kf.SearchExit.BOUNDARY_LIMIT,)
          and boundary.frontier_witnesses == ())

    forward = kf._finite_candidates(universe.seeds)
    reverse = kf._finite_candidates(tuple(reversed(universe.seeds)))
    check("C12 reversing the seed scan leaves the equal-Phi pair set unchanged",
          set(forward[0]) == set(reverse[0]) and len(forward[0]) == 59)
    check("C13 reversing the seed scan leaves all profile-separated pairs unchanged",
          {(row.source_seed, row.target_seed) for row in forward[1]}
          == {(row.source_seed, row.target_seed) for row in reverse[1]})
    return {
        "search_digests": tuple(row.certificate_digest for row in searches),
        "pair_count": searches[-1].equal_phi_cross_component_pair_count,
        "frontier": searches[-1].frontier_witnesses[0].witness_digest,
    }


def invariant_panel(probe: kf.Work87Probe) -> dict[str, object]:
    section("D. Universal all-schema invariant and typed path transport")
    theorem = probe.invariant
    check("D1 the theorem covers exactly four vertical, zero horizontal, two structural rows",
          (len(theorem.vertical_proofs), len(theorem.horizontal_schema_ids),
           len(theorem.structural_proofs)) == (4, 0, 2))
    check("D2 every local proof has universal schema-occurrence scope",
          all(row.scope is kf.SchemaProofScope.ALL_SCHEMA_OCCURRENCES
              for row in theorem.vertical_proofs + theorem.structural_proofs)
          and theorem.scope is kf.SchemaProofScope.ALL_SCHEMA_OCCURRENCES)
    coverage = theorem.step_coverage
    check("D3 final-step coverage is identity-only and context-free",
          coverage.vertical_schema_ids == kf.FROZEN_VERTICAL_IDS
          and coverage.horizontal_schema_ids == ()
          and coverage.structural_equation_ids == kf.FROZEN_STRUCTURAL_IDS
          and coverage.permitted_whiskering == ("identity-whisker",)
          and coverage.context_generators == ())
    check("D4 the finite path induction explicitly covers arbitrary length",
          theorem.path_induction.arbitrary_finite_length
          and theorem.path_induction.final_step_coverage_digest
          == coverage.coverage_digest)
    check("D5 both stored structural fixtures derive U/profile/Phi preservation",
          len(theorem.structural_realizations) == 2
          and all(kf.verify_whole_structural_invariant(row, theorem.guard)
                  for row in theorem.structural_realizations))
    stored_steps = tuple(
        coverage.dispatch(theorem, row.source, row)
        for row in theorem.structural_realizations
    )
    check("D6 both exact Egeom directions pass the typed structural dispatcher",
          tuple(row.structural_occurrence.equation.identifier for row in stored_steps)
          == kf.FROZEN_STRUCTURAL_IDS)

    sphere = generic_tetrahedron("exp102-generic-history-source")
    root_fibre = bf.canonical_fibre_carrier(sphere)
    root_object = kf.certified_gball_object(root_fibre)
    one_four = min(
        (row for row in bf.vertical_neighbors(root_fibre.current)
         if row.kind is bf.VerticalMoveKind.ONE_FOUR),
        key=lambda row: (row.site, row.inverse_site),
    )
    vertical_step = coverage.dispatch(theorem, root_object, one_four)
    check("D7 a generic-x7 1->4 occurrence is admitted by the typed dispatcher",
          vertical_step.kind is kf.FrozenTotalStepKind.VERTICAL
          and vertical_step.source.profile == vertical_step.target.profile
          and vertical_step.source.occurrence_tokens
          == vertical_step.target.occurrence_tokens)
    check("D8 the generic vertical target retains its certified one-step history",
          len(vertical_step.target.certified_fibre.steps) == 1
          and vertical_step.target.certified_fibre.current == one_four.target)

    equation = kg.build_total_move_presentation().structural_theory.equations[0]
    source_embedding = kf.GroundPatchEmbedding(
        (("p", 0), ("q", 1), ("x", 2)), (("f", 3),)
    )
    target_embedding = kf.GroundPatchEmbedding(
        (("r0", 1), ("r1", 2), ("r2", 0)), (("f", 3),)
    )
    structural = kf.construct_whole_sphere_structural_occurrence(
        equation,
        vertical_step.target,
        source_embedding,
        target_embedding,
        ((0, 1), (1, 2), (2, 0), (3, 3)),
        tuple((index, index) for index in range(4)),
        target_name="exp102-generic-history-target",
        guard=theorem.guard,
    )
    check("D9 the public constructor transports a nontrivial canonical-rooted history",
          structural.verifies_against_guard(theorem.guard)
          and len(structural.source.certified_fibre.steps)
          == len(structural.target.certified_fibre.steps) == 1)
    check("D10 this generic x7 occurrence is not one of the two nonvacuity fixtures",
          structural.occurrence_digest
          not in {row.occurrence_digest for row in theorem.structural_realizations}
          and structural.source.profile.count_label_vertices(am.LabelKind.ATOM, 7) == 1)
    check("D11 preservation is derived after admission for the third occurrence",
          kf.verify_whole_structural_invariant(structural, theorem.guard)
          and structural.source.profile == structural.target.profile
          and structural.source.occurrence_tokens == structural.target.occurrence_tokens)

    structural_step = coverage.dispatch(theorem, structural.source, structural)
    inverse_one_four = structural.target.certified_fibre.steps[-1].inverse()
    inverse_vertical_step = coverage.dispatch(
        theorem, structural.target, inverse_one_four
    )
    path = theorem.certify_path(
        root_object, (vertical_step, structural_step, inverse_vertical_step)
    )
    check("D12 the noncanonical 1->4/Egeom/4->1 composite is a typed path",
          path.induction_depth == 3
          and path.source == root_object
          and path.target == inverse_vertical_step.target
          and path.source.profile == path.target.profile)
    two_three = min(
        (row for row in bf.vertical_neighbors(root_fibre.current)
         if row.kind is bf.VerticalMoveKind.TWO_THREE),
        key=lambda row: (row.site, row.inverse_site),
    )
    two_three_step = coverage.dispatch(theorem, root_object, two_three)
    three_two_step = coverage.dispatch(
        theorem, two_three_step.target, two_three.inverse()
    )
    check("D13 all four vertical kinds dispatch on exact forward/inverse occurrences",
          {vertical_step.vertical_occurrence.kind,
           inverse_vertical_step.vertical_occurrence.kind,
           two_three_step.vertical_occurrence.kind,
           three_two_step.vertical_occurrence.kind}
          == set(bf.VerticalMoveKind))
    empty_path = theorem.certify_path(root_object, ())
    check("D14 empty paths retain literal endpoint identity",
          empty_path.source == empty_path.target and empty_path.induction_depth == 0)
    partial = replace(structural, complement_policy="partial complement")
    check("D15 a partial structural occurrence is rejected before dispatch",
          rejects(lambda: coverage.dispatch(theorem, partial.source, partial),
                  ValueError, "foreign or partial"))
    check("D16 noncomposable individually valid steps cannot form a typed path",
          rejects(lambda: theorem.certify_path(
              root_object, (structural_step, vertical_step)), ValueError,
              "do not compose"))
    forged_object = replace(
        vertical_step.target,
        profile=probe.k0_g0.target.gball.profile,
        object_digest="",
    )
    forged_object = replace(
        forged_object, object_digest=kf._sha256(forged_object.canonical_payload)
    )
    check("D17 a profile-forged endpoint fails semantic replay after resealing",
          not forged_object.verifies())
    forged_step = replace(
        vertical_step, target=root_object, step_digest=""
    )
    forged_step = replace(
        forged_step, step_digest=kf._sha256(forged_step.canonical_payload)
    )
    check("D18 a hash-only step endpoint splice fails after resealing",
          not forged_step.verifies(theorem))
    forged_path = replace(
        path,
        steps=(structural_step, vertical_step, inverse_vertical_step),
        path_digest="",
    )
    forged_path = replace(
        forged_path, path_digest=kf._sha256(forged_path.canonical_payload)
    )
    check("D19 a noncomposable path splice fails after a fresh outer seal",
          not forged_path.verifies(theorem))
    check("D20 contexts outside the frozen identity-only grammar fail closed",
          rejects(lambda: coverage.dispatch(
              theorem, root_object, one_four, contexts=("foreign-context",)),
              ValueError, "outside"))
    check("D21 a nonidentity whisker fails closed",
          rejects(lambda: coverage.dispatch(
              theorem, root_object, one_four, whisker="foreign-whisker"),
              ValueError, "outside"))
    mutated_coverages = tuple(
        replace(row, coverage_digest=kf._sha256(row.canonical_payload))
        for row in (
            replace(coverage, horizontal_schema_ids=("Mh/forged",),
                    coverage_digest=""),
            replace(coverage, vertical_schema_ids=coverage.vertical_schema_ids[:-1],
                    coverage_digest=""),
            replace(coverage,
                    structural_equation_ids=coverage.structural_equation_ids[:-1],
                    coverage_digest=""),
        )
    )
    check("D22 inserted Mh, omitted Mv, and omitted Egeom coverage all fail resealing",
          all(not row.verifies(theorem.guard) for row in mutated_coverages))
    check("D23 recognition cannot be passed where a certified fibre object is required",
          rejects(lambda: kf.certified_gball_object(
              pr.recognize_trusted(root_fibre.carrier)), TypeError,
              "certified"))
    return {
        "invariant_digest": theorem.certificate_digest,
        "coverage_digest": coverage.coverage_digest,
        "third_structural_digest": structural.occurrence_digest,
        "path_digest": path.path_digest,
    }


def separation_and_family_panel(probe: kf.Work87Probe) -> dict[str, object]:
    section("E. K0/G0 obstruction and all-n cancellation theorem")
    witness = probe.k0_g0
    check("E1 K0 and G(empty) are genuine independently certified endpoints",
          type(witness.source.recognized_ball) is pr.RecognizedBall
          and type(witness.target.recognized_ball) is pr.RecognizedBall
          and witness.source.gball.certified_fibre.verifies()
          and witness.target.gball.certified_fibre.verifies())
    check("E2 K0 and G(empty) have the same empty U and zero Phi",
          witness.source_u == witness.target_u == ()
          and witness.common_phi_srepr == sp.srepr(sp.Integer(0)))
    check("E3 their exact constant incidence profiles differ 12/0 from 6/6",
          witness.source_constant_incidence_counts == (0, 0, 12)
          and witness.target_constant_incidence_counts == (0, 6, 6)
          and witness.source.gball.profile != witness.target.gball.profile)
    check("E4 the certificate records separation but delegates classification to Work 88",
          witness.no_frozen_total_path is True
          and witness.work88_handoff_only is True
          and witness.classification_verdict_issued is False)

    family = probe.cancellation_family
    recurrence = family.constructor_recurrence
    check("E5 the all-n theorem binds the full Work-80 source and seven constructor ASTs",
          recurrence.source_binding.module_source_digest
          == kf.FROZEN_ARITHMETIC_MACROBALL_SOURCE_DIGEST
          and len(recurrence.source_binding.ast_digests) == 7
          and recurrence.source_binding.verifies())
    check("E6 base and step deltas derive the affine recurrence",
          recurrence.affine_induction.verifies(recurrence)
          and dict(recurrence.source_shape_delta) == {
              "vertices": kf.AffineCount(0, 2),
              "edges": kf.AffineCount(0, 4),
              "faces": kf.AffineCount(0, 2),
              "tau-triangles": kf.AffineCount(0, 8),
              "carrier-tetrahedra": kf.AffineCount(0, 8),
          })
    members = tuple(family.instantiate(degree) for degree in (0, 1, 7, 53))
    check("E7 the compiler instantiates unseen degree 53, not only stored samples",
          tuple(row.degree for row in members) == (0, 1, 7, 53))
    check("E8 every source has the exact opposite monomial occurrence pair",
          all(row.source_u
              == ((-1, (0,) * row.degree), (1, (0,) * row.degree))
              and row.target_u == () for row in members))
    check("E9 every compiled member has common zero Phi and distinct profiles",
          all(row.common_phi_srepr == sp.srepr(sp.Integer(0))
              and row.source.gball.profile != row.target.gball.profile
              for row in members))
    check("E10 every source shape follows the five exact affine formulas",
          all(row.source_shape == (
              2 * row.degree + 7,
              4 * row.degree + 13,
              2 * row.degree + 8,
              8 * row.degree + 26,
              8 * row.degree + 26,
          ) for row in members))
    check("E11 the canonical zero target shape is constant at 4/6/4/12/12",
          all(row.target_shape == (4, 6, 4, 12, 12) for row in members))
    check("E12 distinct degrees and every source/target pair are symbolically separated",
          family.profiles_distinct(7, 53)
          and recurrence.separates_target(0)
          and recurrence.separates_target(53))
    check("E13 a member cannot be relabelled to a stale degree",
          not replace(members[2], degree=8).verifies(family))
    check("E14 negative family degrees fail closed",
          rejects(lambda: family.instantiate(-1), TypeError,
                  "exact nonnegative integer"))
    check("E15 boolean True is not silently accepted as degree one",
          rejects(lambda: family.instantiate(True), TypeError,
                  "exact nonnegative integer"))
    forged_blueprint = replace(
        recurrence.positive, fixed_one_base_vertices=3
    )
    check("E16 a mutated monomial blueprint fails its typed base/step contract",
          not forged_blueprint.verifies())

    original_g = am.G

    def altered_g(occurrences):
        exact = tuple(occurrences)
        degree = max((len(row.atoms) for row in exact), default=0)
        return original_g(()) if degree >= 2 else original_g(exact)

    am.G = altered_g
    try:
        source_mutation_rejected = not recurrence.source_binding.verifies()
        agrees_at_small_degrees = all(
            altered_g((
                am.SignedOccurrence(1, (0,) * degree),
                am.SignedOccurrence(-1, (0,) * degree),
            )).semantic.canonical_digest()
            == original_g((
                am.SignedOccurrence(1, (0,) * degree),
                am.SignedOccurrence(-1, (0,) * degree),
            )).semantic.canonical_digest()
            for degree in (0, 1)
        )
        changes_degree_two = altered_g((
            am.SignedOccurrence(1, (0, 0)),
            am.SignedOccurrence(-1, (0, 0)),
        )).semantic.canonical_digest() != original_g((
            am.SignedOccurrence(1, (0, 0)),
            am.SignedOccurrence(-1, (0, 0)),
        )).semantic.canonical_digest()
    finally:
        am.G = original_g
    check("E17 a wrapper agreeing at n=0,1 but changing n>=2 breaks the source pin",
          source_mutation_rejected and agrees_at_small_degrees and changes_degree_two)
    check("E18 the theorem claims infinitely many frozen separations, not Work-88's verdict",
          family.infinite_zero_phi_components is True
          and family.universal_compiler is True
          and family.work88_handoff_only is True)
    return {
        "k0_g0": witness.certificate_digest,
        "family": family.certificate_digest,
        "members": tuple((row.degree, row.member_digest) for row in members),
    }


def gap_detector_factorization_panel(probe: kf.Work87Probe) -> dict[str, object]:
    section("F. Final integral gap, detector dispositions, and factorization")
    gap = probe.final_gap_tower
    check("F1 final dPhi and its three displayed integral kernel vectors are exact",
          gap.dphi == (-1, -1, 0, 0)
          and gap.kernel_basis == (
              (1, -1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1),
          )
          and all(sum(left * right for left, right in zip(gap.dphi, vector)) == 0
                  for vector in gap.kernel_basis))
    check("F2 all three Work-83 interface bounds are retained",
          tuple(row.bound_coordinates for row in gap.comparisons) == (
              (1, 1, 3, 3, 1, 1),
              (2, 2, 4, 6, 2, 1),
              (3, 3, 5, 9, 3, 1),
          ))
    expected_signatures = ((3, (), 0, ()), (1, (2,), 2, (1, 2)),
                           (0, (), 3, (1, 1, 1)))
    first = gap.comparisons[0]
    observed_signatures = tuple(
        (layer.signature.free_rank,
         layer.signature.torsion_invariant_factors,
         layer.signature.column_rank,
         layer.signature.determinantal_divisors)
        for layer in (first.final_horizontal, first.algebraic_seed, first.all_exact)
    )
    check("F3 final/seed/AllExact signatures are Z3, Z+Z/2, and zero",
          observed_signatures == expected_signatures)
    check("F4 an independent gcd-of-minors computation reproduces every signature",
          all(tuple(independent_quotient_signature(
              3, layer.kernel_coordinate_columns
          ) for layer in (comparison.final_horizontal,
                          comparison.algebraic_seed,
                          comparison.all_exact)) == expected_signatures
              for comparison in gap.comparisons))
    check("F5 AllExact has exactly 13 oriented {-1,0,1} kernel columns",
          len(first.all_exact.occurrence_columns) == 13
          and first.all_exact.exhaustive_coefficient_ceiling is True)
    check("F6 final M_h is empty and vertical schemas are excluded from its columns",
          gap.final_horizontal_schema_ids == ()
          and gap.vertical_schema_ids_excluded_from_columns == kf.FROZEN_VERTICAL_IDS
          and first.final_horizontal.occurrence_columns == ())
    check("F7 all nine Work-83 structural digests match the frozen source pins",
          tuple(row.work83_structural_digests for row in gap.comparisons)
          == kf.FROZEN_WORK83_STRUCTURAL_DIGESTS)
    check("F8 the exact gap remains panel-relative, with no global finite-generation claim",
          gap.global_finite_generation_claim is False)

    work83_panel = kgo.build_kernel_gap_fixture_panel()
    rebuilt_rows = []
    for seed_presentation, seed_gap, all_presentation, all_gap in zip(
        work83_panel.seed_presentations,
        work83_panel.seed_gaps,
        work83_panel.all_exact_presentations,
        work83_panel.all_exact_gaps,
    ):
        final_parameter = kgo.PresentationParameter.final(
            "M_h.Work85-empty-v1", kf.FROZEN_WORK85_HORIZONTAL_DIGEST
        )
        final_presentation = kgo.build_kernel_presentation(
            seed_presentation.bound,
            seed_presentation.interface,
            seed_presentation.occurrences,
            seed_presentation.evaluation_basis.keys,
            seed_presentation.d_phi,
            (),
            final_parameter,
        )
        final_gap = kgo.certify_integral_gap(final_presentation)
        rebuilt_rows.append((
            seed_gap.basis_independent_signature,
            final_gap.basis_independent_signature,
            all_gap.basis_independent_signature,
            seed_presentation.structural_digest,
            final_presentation.structural_digest,
            all_presentation.structural_digest,
        ))
    check("F9 the typed Work-83 API directly rebuilds seed/final/AllExact for all bounds",
          len(rebuilt_rows) == 3
          and all(row[:3] == ((1, (2,)), (3, ()), (0, ()))
                  for row in rebuilt_rows)
          and tuple(row[3:] for row in rebuilt_rows)
          == kf.FROZEN_WORK83_STRUCTURAL_DIGESTS)

    original_backend = kgo.INTEGRAL_BACKEND
    kgo.INTEGRAL_BACKEND = original_backend + " altered"
    try:
        gap_source_mutation_rejected = not kf._kernel_gap_source_binding()
    finally:
        kgo.INTEGRAL_BACKEND = original_backend
    check("F10 a stale Work-83 backend/source binding fails closed",
          gap_source_mutation_rejected)
    original_source_pin = kf.FROZEN_KERNEL_GAP_SOURCE_DIGEST
    kf.FROZEN_KERNEL_GAP_SOURCE_DIGEST = "0" * 64
    try:
        source_digest_mutation_rejected = not kf._kernel_gap_source_binding()
    finally:
        kf.FROZEN_KERNEL_GAP_SOURCE_DIGEST = original_source_pin
    check("F11 a mutated full Work-83 source digest pin fails closed",
          source_digest_mutation_rejected)
    bad_structural = replace(
        gap.comparisons[0],
        work83_structural_digests=("0" * 64,) + gap.comparisons[0].work83_structural_digests[1:],
        comparison_digest="",
    )
    bad_structural = replace(
        bad_structural,
        comparison_digest=kf._sha256(bad_structural.canonical_payload),
    )
    bad_gap = replace(
        gap,
        comparisons=(bad_structural,) + gap.comparisons[1:],
        certificate_digest="",
    )
    bad_gap = replace(
        bad_gap, certificate_digest=kf._sha256(bad_gap.canonical_payload)
    )
    check("F12 a resealed mutated Work-83 structural digest fails tower replay",
          not bad_gap.verifies())

    detectors = probe.detectors
    by_family = {row.family: row for row in detectors}
    check("F13 the campaign covers each of the seven detector families exactly once",
          tuple(row.family for row in detectors) == tuple(kf.DetectorFamily)
          and len(by_family) == 7)
    check("F14 only the generic U/incidence profile is promoted universally",
          tuple(row.family for row in detectors
                if row.outcome is kf.DetectorOutcome.PROMOTED_UNIVERSAL)
          == (kf.DetectorFamily.INCIDENCE_PROFILE,))
    parity = by_family[kf.DetectorFamily.PARITY_TORSION]
    check("F15 parity is honestly narrowed to an executable mod-2 supporting shadow",
          parity.outcome is kf.DetectorOutcome.SUPPORTING_ONLY
          and parity.coordinates == ("coordinatewise-counts-mod-2",)
          and parity.evidence.target_value == (0, 1, 1, 0, 1))
    normal = by_family[kf.DetectorFamily.NORMAL_SURFACE]
    check("F16 raw normal ambient rank changes exactly 84 to 105",
          normal.evidence.source_value == (84,)
          and normal.evidence.target_value == (105,)
          and "transported/topological normal invariants remain untested and open"
          in normal.reason)
    link = by_family[kf.DetectorFamily.LINK_DATA]
    check("F17 the link detector is only a raw vertex-link census with open caveat",
          link.coordinates[0] == "raw-combinatorial-vertex-link-census"
          and link.evidence.source_value != link.evidence.target_value
          and "transported/topological link invariants remain untested and open"
          in link.reason)
    check("F18 gap and path-order detectors remain supporting/rejected with typed evidence",
          by_family[kf.DetectorFamily.GAP_MODULE].outcome
          is kf.DetectorOutcome.SUPPORTING_ONLY
          and by_family[kf.DetectorFamily.PATH_ORDER].outcome
          is kf.DetectorOutcome.REJECTED
          and by_family[kf.DetectorFamily.PATH_ORDER].evidence.source_value
          != by_family[kf.DetectorFamily.PATH_ORDER].evidence.target_value)

    original_reducer = kf._coordinatewise_mod_two

    def altered_mod_two(values):
        return tuple(0 for _ in values)

    kf._coordinatewise_mod_two = altered_mod_two
    try:
        reducer_mutation_rejected = not parity.evidence.verifies_for(parity.family)
    finally:
        kf._coordinatewise_mod_two = original_reducer
    check("F19 changing the mod-2 reducer invalidates the stored detector evidence",
          reducer_mutation_rejected)
    forged_normal_evidence = replace(
        normal.evidence,
        target_value=normal.evidence.source_value,
        evidence_digest="",
    )
    forged_normal_evidence = replace(
        forged_normal_evidence,
        evidence_digest=kf._sha256(forged_normal_evidence.canonical_payload),
    )
    check("F20 a resealed detector counterexample with equal endpoint ranks fails",
          not forged_normal_evidence.verifies_for(normal.family))

    factor = probe.factorization
    check("F21 the factorization has exactly four stages and three typed arrows",
          factor.stages == tuple(kf.FactorizationStage)
          and tuple(row.kind for row in factor.arrows)
          == tuple(kf.FactorizationArrowKind))
    check("F22 each arrow source and target literally match adjacent stages",
          tuple((row.source, row.target) for row in factor.arrows)
          == tuple(zip(factor.stages, factor.stages[1:])))
    properties = {row.arrow: row for row in factor.property_audits}
    check("F23 arrow injectivity statuses are OPEN, REFUTED, REFUTED",
          tuple(row.injectivity for row in factor.property_audits) == (
              kf.ArrowPropertyStatus.OPEN,
              kf.ArrowPropertyStatus.REFUTED,
              kf.ArrowPropertyStatus.REFUTED,
          ))
    check("F24 no factorization arrow makes a surjectivity claim",
          all(row.surjectivity is kf.ArrowPropertyStatus.NOT_CLAIMED
              for row in factor.property_audits))

    boundary_witness = kf.boundary_detector_strictness_witness()
    octa = boundary_witness.octahedral.semantic_macroball.rebuild().semantic
    stacked = boundary_witness.stacked.semantic_macroball.rebuild().semantic
    check("F25 independent graph reconstruction gives 4^6 versus 3,3,4,4,5,5",
          graph_degree_sequence(octa) == (4, 4, 4, 4, 4, 4)
          and graph_degree_sequence(stacked) == (3, 3, 4, 4, 5, 5))
    check("F26 the nonisomorphic zero spheres have the same U/profile/Phi detector",
          boundary_witness.common_occurrences == ()
          and boundary_witness.octahedral.occurrence_tokens
          == boundary_witness.stacked.occurrence_tokens == ()
          and boundary_witness.octahedral.profile
          == boundary_witness.stacked.profile
          and boundary_witness.common_phi_srepr == sp.srepr(sp.Integer(0)))
    check("F27 the boundary strictness witness is bound to the REFUTED audit",
          properties[kf.FactorizationArrowKind.BOUNDARY_TO_DETECTOR].witness_digests
          == (boundary_witness.witness_digest,)
          and factor.boundary_detector_witness_digest
          == boundary_witness.witness_digest)
    check("F28 K0/G0 and the all-n family bind the detector-to-Phi refutation",
          properties[kf.FactorizationArrowKind.DETECTOR_TO_PHI].witness_digests
          == (probe.k0_g0.certificate_digest,
              probe.cancellation_family.certificate_digest))
    stale_property = replace(
        properties[kf.FactorizationArrowKind.BOUNDARY_TO_DETECTOR],
        injectivity=kf.ArrowPropertyStatus.OPEN,
    )
    check("F29 a stale OPEN middle-arrow status is rejected by the typed audit",
          not stale_property.verifies(
              probe.k0_g0.certificate_digest,
              probe.cancellation_family.certificate_digest,
              boundary_witness.witness_digest,
          ))

    evaluator_arrow = next(
        row for row in factor.arrows
        if row.kind is kf.FactorizationArrowKind.DETECTOR_TO_PHI
    )
    original_evaluator = kf._phi_from_occurrence_tokens

    def altered_evaluator(occurrences):
        return sp.Integer(0)

    kf._phi_from_occurrence_tokens = altered_evaluator
    try:
        evaluator_mutation_rejected = not evaluator_arrow.verifies(probe.invariant)
    finally:
        kf._phi_from_occurrence_tokens = original_evaluator
    check("F30 changing the independent U-to-Phi evaluator breaks its AST-bound arrow",
          evaluator_mutation_rejected)
    path_arrow = factor.arrows[0]
    forged_arrow = replace(path_arrow, proof_basis="hash-only assertion")
    check("F31 a factor arrow cannot change its proof basis while retaining a digest",
          not forged_arrow.verifies(probe.invariant))
    forged_boundary = replace(
        boundary_witness,
        octahedral_degree_sequence=(3, 3, 4, 4, 5, 5),
        witness_digest="",
    )
    forged_boundary = replace(
        forged_boundary,
        witness_digest=kf._sha256(forged_boundary.canonical_payload),
    )
    check("F32 a resealed strictness witness with collapsed degree data fails",
          not forged_boundary.verifies())
    forged_factor = replace(
        factor,
        boundary_detector_witness_digest="0" * 64,
        factorization_digest="",
    )
    forged_factor = replace(
        forged_factor,
        factorization_digest=kf._sha256(forged_factor.canonical_payload),
    )
    check("F33 a resealed factor payload cannot detach from its boundary witness",
          not forged_factor.verifies())
    return {
        "gap": gap.certificate_digest,
        "detectors": tuple(row.attempt_digest for row in detectors),
        "boundary_witness": boundary_witness.witness_digest,
        "factorization": factor.factorization_digest,
    }


def repository_panel(probe: kf.Work87Probe) -> dict[str, object]:
    section("G. Aggregate gate, repository parity, and nonclaims")
    required = (
        "apoly/kernel_falsifier.py",
        "experiments/exp102_kernel_falsifier.py",
        "work-87.md",
        "audit-4.md",
        "audit-4-coverage.md",
        "theorem-ledger.json",
    )
    check("G1 all Work-87 production, experiment, log, and campaign surfaces exist",
          all((ROOT / path).is_file() for path in required))
    audit = (ROOT / "audit-4.md").read_text(encoding="utf-8")
    check("G2 Audit 4 names the Work-87 objective and all three primary artifacts",
          "Work 87" in audit
          and "independent escalating falsifier" in audit
          and all(path in audit for path in required[:3]))
    work = " ".join((ROOT / "work-87.md").read_text(encoding="utf-8").split())
    plain_work = work.replace("`", "")
    check("G3 the Work log records finite UNKNOWN and universal symbolic separation",
          all(fragment in plain_work for fragment in (
              "Every exhaustive bounded run returns UNKNOWN",
              "all-parameter equal-Phi family",
              "infinitely many separated zero-Phi components",
          )))
    check("G4 the Work log preserves the all-certified, gap, and Work-88 nonclaims",
          all(fragment in plain_work for fragment in (
              "no exhaustion of all certified balls",
              "presentation- and finite-panel-relative",
              "does not issue the classification verdict",
              "must not mutate M_total",
          )))
    source = (ROOT / required[0]).read_text(encoding="utf-8")
    check("G5 production uses no random, numerical, floating, or timed fallback",
          all(token not in source for token in (
              "import random", "from random", "numpy", "float(",
              "time.time", "lambdify", ".subs({sample",
          )))
    check("G6 production publishes unique fully resolved public exports",
          len(kf.__all__) == len(set(kf.__all__))
          and all(hasattr(kf, name) for name in kf.__all__))
    check("G7 the aggregate probe is cached and has one deterministic digest",
          kf.build_work87_probe() is probe
          and re.fullmatch(r"[0-9a-f]{64}", probe.probe_digest) is not None)
    check("G8 the aggregate probe explicitly hands off without a classification verdict",
          probe.work88_handoff_only is True
          and probe.classification_verdict_issued is False)
    check("G9 every public probe payload is recursively immutable", all_frozen(probe))
    check("G10 frozen dataclass fields reject direct mutation",
          rejects(lambda: setattr(probe, "probe_digest", "0" * 64),
                  FrozenInstanceError))
    stale_probe = replace(probe, classification_verdict_issued=True)
    check("G11 a stale aggregate verdict bit cannot retain the aggregate seal",
          stale_probe.probe_digest != kf._sha256(stale_probe.canonical_payload))

    ledger = json.loads((ROOT / "theorem-ledger.json").read_text(encoding="utf-8"))
    row = next(item for item in ledger["records"]
               if item["id"] == "geometry.kernel-falsifier")
    planned = ledger["updated_after_work"] <= 86 and row["status"] == "open"
    implemented = (
        ledger["updated_after_work"] >= 87
        and row["status"] == "computed"
        and set(required[:3]) <= set(row["evidence"])
        and set(required[:3]) <= set(ledger["artifact_index"][row["id"]])
    )
    check("G12 machine ledger permits only the planned or evidence-bound Work-87 phase",
          planned or implemented)
    coverage = (ROOT / "audit-4-coverage.md").read_text(encoding="utf-8")
    stage = next(line for line in coverage.splitlines()
                 if line.startswith("| 87 | `exp102` |"))
    check("G13 cumulative coverage retains one phase-aware Work-87 row",
          coverage.count("| 87 | `exp102` |") == 1
          and any(word in stage for word in ("planned", "live", "complete")))

    digests = {
        path: hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
        for path in required[:3]
    }
    check("G14 all three primary artifact hashes are exact and pairwise distinct",
          all(re.fullmatch(r"[0-9a-f]{64}", value) for value in digests.values())
          and len(set(digests.values())) == 3)
    check("G15 the aggregate retains no success verdict beyond its typed children",
          all(search.global_verdict is kf.GlobalVerdict.UNKNOWN
              for search in probe.searches)
          and probe.final_gap_tower.global_finite_generation_claim is False
          and probe.k0_g0.classification_verdict_issued is False)
    return {
        "artifacts": digests,
        "probe": probe.probe_digest,
        "ledger_phase": (ledger["updated_after_work"], row["status"]),
    }


print("Experiment 102 -- independent escalating falsifier and invariant discovery",
      flush=True)
_orbits = frozen_input_and_orbits_panel()
print("\nBuilding the complete Work-87 probe (exact Regina/Sage replay)...", flush=True)
_probe = kf.build_work87_probe()
check("P1 the aggregate builder completed its internal full replay", _probe is not None)
_universes = finite_universe_panel(_probe)
_searches = finite_search_panel(_probe)
_invariant = invariant_panel(_probe)
_family = separation_and_family_panel(_probe)
_gap_factor = gap_detector_factorization_panel(_probe)
_repository = repository_panel(_probe)


EXPECTED_CHECKS = 135
if PASS != EXPECTED_CHECKS:
    raise AssertionError(f"expected {EXPECTED_CHECKS} checks, observed {PASS}")
_manifest = {
    "orbits": {
        "a4": _orbits["a4"],
        "seed_keys": _orbits["seed_keys"],
    },
    "universes": _universes,
    "searches": _searches,
    "invariant": _invariant,
    "family": _family,
    "gap_factorization": _gap_factor,
    "repository": _repository,
}
MANIFEST_SHA256 = independent_digest(_manifest)
print(f"\nExperiment 102 complete: {PASS} PASS, 0 FAIL", flush=True)
print(f"Manifest SHA-256: {MANIFEST_SHA256}", flush=True)
