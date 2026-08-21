"""Independent read-only attack on Work 2-26 / Experiment 225."""

import ast
from collections import Counter, defaultdict
from dataclasses import replace
from itertools import combinations
import os
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import phi_critical_coherence as crit
from apoly import phi_m as pm
from apoly import phi_move_coherence as coh
from apoly import phi_movegraph as mg
from apoly import phi_z as pz


FINDINGS = []


def record(identifier, message):
    FINDINGS.append((identifier, message))
    print(f"[{identifier}] {message}")


def _canonicalize(ring, carrier):
    key, _ = mg._canonical_form_memo(carrier.face_tuple, carrier.labels)
    faces, labels = key
    target = pm.CupCarrier(
        ring, carrier.name + " (probe canonical)",
        tuple(range(len(labels))), faces, labels, carrier.closed,
    )
    tau = mg.transporting_renumbering(
        carrier.face_tuple, carrier.labels,
        target.face_tuple, target.labels,
    )
    return target, tuple(tau)


def _probe_inventory(ring, carrier, policy):
    source, _ = _canonicalize(ring, carrier)
    old = set(source.vertices)
    steps = tuple(step for step, _ in mg.enumerate_steps(ring, source, policy))
    branches = {}
    for first in steps:
        after, _ = mg._apply_step(ring, source, first)
        births = set(after.vertices) - old
        continuations = []
        for residual, _ in mg.enumerate_steps(ring, after, policy):
            support = set(coh.step_support(after, residual))
            final, _ = mg._apply_step(ring, after, residual)
            endpoint = mg._canonical_key_memo(
                final.face_tuple, final.labels
            )
            continuations.append((tuple(residual), support, births,
                                  endpoint, final))
        branches[tuple(first)] = (after, tuple(continuations))
    overlap = 0
    resolved = 0
    multi = 0
    pair_kinds = Counter()
    resolved_kinds = Counter()
    specs = []
    for step_a, step_b in combinations(steps, 2):
        support_a = set(coh.step_support(source, step_a))
        support_b = set(coh.step_support(source, step_b))
        if support_a.isdisjoint(support_b):
            continue
        overlap += 1
        pair_kind = f"{step_a[0]}/{step_b[0]}"
        pair_kinds[pair_kind] += 1
        after_a, continuations_a = branches[tuple(step_a)]
        after_b, continuations_b = branches[tuple(step_b)]
        bucket_a = defaultdict(list)
        bucket_b = defaultdict(list)
        for residual, support, births, endpoint, final in continuations_a:
            if support & old == support_b & set(after_a.vertices) \
                    and support - old <= births \
                    and support <= support_a | support_b | births:
                bucket_a[endpoint].append((residual, final))
        for residual, support, births, endpoint, final in continuations_b:
            if support & old == support_a & set(after_b.vertices) \
                    and support - old <= births \
                    and support <= support_a | support_b | births:
                bucket_b[endpoint].append((residual, final))
        local = []
        for endpoint in set(bucket_a) & set(bucket_b):
            for residual_a, final_ab in bucket_a[endpoint]:
                for residual_b, final_ba in bucket_b[endpoint]:
                    local.append((
                        tuple(step_a), tuple(step_b),
                        residual_a, residual_b,
                        after_a, after_b, final_ab, final_ba,
                    ))
        if local:
            resolved += 1
            resolved_kinds[pair_kind] += 1
        multi += len(local) > 1
        specs.extend(local)
    specs.sort(key=lambda item: str(item[:4]))
    return {
        "source": source, "steps": steps, "overlap": overlap,
        "resolved": resolved, "multi": multi,
        "pair_kinds": pair_kinds, "resolved_kinds": resolved_kinds,
        "specs": tuple(specs),
    }


def _probe_edge(ring, canonical_source, step):
    raw, certificate = mg._apply_step(ring, canonical_source, step)
    target, tau = _canonicalize(ring, raw)
    transition = coh._difference(
        ring, ring.payload(target.phi_m()), ring.payload(raw.phi_m())
    )
    change = coh._difference(
        ring, ring.payload(target.phi_m()),
        ring.payload(canonical_source.phi_m()),
    )
    assert coh._add_payloads(ring, certificate.defect, transition) == change
    return raw, target, tau, tuple(certificate.defect), transition, change


def _probe_endpoint_map(source, after_a, final_ab, after_b, final_ba):
    vertices_ab = tuple(final_ab.vertices)
    vertices_ba = tuple(final_ba.vertices)
    base_tuple = mg.transporting_renumbering(
        final_ab.face_tuple, final_ab.labels,
        final_ba.face_tuple, final_ba.labels,
    )
    base = dict(zip(vertices_ab, base_tuple))

    def provenance(after, final, first, residual):
        old = set(source.vertices)
        born_first = set(after.vertices) - old
        born_residual = set(final.vertices) - set(after.vertices)
        result = {}
        for vertex in final.vertices:
            if vertex in old:
                result[vertex] = ("old", vertex)
            elif vertex in born_first:
                result[vertex] = ("move", first)
            else:
                assert vertex in born_residual
                result[vertex] = ("move", residual)
        return result

    provenance_ab = provenance(after_a, final_ab, "A", "B")
    provenance_ba = provenance(after_b, final_ba, "B", "A")
    automorphisms = (vertices_ba,) + mg.automorphism_maps(
        final_ba.face_tuple, final_ba.labels, limit=200000
    )
    candidates = []
    for automorphism in automorphisms:
        auto = dict(zip(vertices_ba, automorphism))
        mapping = tuple(auto[base[vertex]] for vertex in vertices_ab)
        table = dict(zip(vertices_ab, mapping))
        score = (
            sum(provenance_ab[v] == provenance_ba[table[v]]
                for v in vertices_ab),
            sum(provenance_ab[v][0] == "old"
                and provenance_ab[v] == provenance_ba[table[v]]
                for v in vertices_ab),
            sum(provenance_ab[v][0] == "move"
                and provenance_ab[v] == provenance_ba[table[v]]
                for v in vertices_ab),
        )
        candidates.append((score, mapping))
    best = max(score for score, _ in candidates)
    return min(mapping for score, mapping in candidates if score == best)


def main():
    ring = pz.torus_ring_z()
    zero = coh._zero_payload(ring)
    fixtures = mg.movegraph_fixtures(ring)

    # R1: independent enumeration and support/birth join.
    inventories = []
    overlap = resolved = multi = cells = 0
    pair_kinds = Counter()
    resolved_kinds = Counter()
    resolution_kinds = Counter()
    for carrier in fixtures:
        for policy in ("inert", "letter"):
            inventory = _probe_inventory(ring, carrier, policy)
            inventories.append((carrier, policy, inventory))
            overlap += inventory["overlap"]
            resolved += inventory["resolved"]
            multi += inventory["multi"]
            cells += len(inventory["specs"])
            pair_kinds.update(inventory["pair_kinds"])
            resolved_kinds.update(inventory["resolved_kinds"])
            for step_a, step_b, residual_a, residual_b, *_ in inventory["specs"]:
                resolution_kinds[
                    f"{step_a[0]}/{step_b[0]}->"
                    f"{residual_a[0]}/{residual_b[0]}"
                ] += 1
    assert (overlap, resolved, multi, cells) == (2166, 1788, 90, 1878)
    assert pair_kinds == {
        "1-3/1-3": 276, "1-3/2-2": 1056, "2-2/2-2": 834,
    }
    assert resolved_kinds == {
        "1-3/1-3": 276, "1-3/2-2": 900, "2-2/2-2": 612,
    }
    assert resolution_kinds == {
        "1-3/1-3->1-3/1-3": 276,
        "1-3/1-3->2-2/2-2": 90,
        "1-3/2-2->2-2/1-3": 900,
        "2-2/2-2->2-2/2-2": 588,
        "2-2/2-2->3-1/3-1": 24,
    }
    record("R1", "probe-local enumeration recounts 2166 overlaps, 1788 "
           "resolvable pairs, 90 multi-resolution pairs, and 1878 diamonds")

    # R2: independent canonical transition subtraction on all diamonds.
    transition_values = Counter()
    move_nonzero = 0
    raw_nonzero = 0
    for _, _, inventory in inventories:
        source = inventory["source"]
        first_edges = {
            step: _probe_edge(ring, source, step)
            for step in inventory["steps"]
        }
        for step_a, step_b, residual_a, residual_b, after_a, after_b, \
                final_ab, final_ba in inventory["specs"]:
            edge_a = first_edges[step_a]
            edge_b = first_edges[step_b]
            canonical_residual_a = coh.transport_step(
                residual_a, dict(zip(after_a.vertices, edge_a[2]))
            )
            canonical_residual_b = coh.transport_step(
                residual_b, dict(zip(after_b.vertices, edge_b[2]))
            )
            second_a = _probe_edge(ring, edge_a[1], canonical_residual_a)
            second_b = _probe_edge(ring, edge_b[1], canonical_residual_b)
            transition = coh._add_payloads(
                ring, edge_a[4], second_a[4],
                coh._neg_payload(ring, edge_b[4]),
                coh._neg_payload(ring, second_b[4]),
            )
            move = coh._add_payloads(
                ring, edge_a[3], second_a[3],
                coh._neg_payload(ring, edge_b[3]),
                coh._neg_payload(ring, second_b[3]),
            )
            assert coh._add_payloads(ring, transition, move) == zero
            transition_values[transition] += 1
            move_nonzero += move != zero
            raw_nonzero += ring.payload(final_ab.phi_m()) \
                != ring.payload(final_ba.phi_m())
    two_ab = tuple(ring.payload(
        ring._scale(ring.monomial_element((1, 1)), 2)
    ))
    four_ab = tuple(ring.payload(
        ring._scale(ring.monomial_element((1, 1)), 4)
    ))
    minus_two = coh._neg_payload(ring, two_ab)
    minus_four = coh._neg_payload(ring, four_ab)
    assert transition_values == {
        zero: 1860, minus_four: 7, minus_two: 6,
        two_ab: 4, four_ab: 1,
    }
    assert move_nonzero == 18 and raw_nonzero == 0
    record("R2", "independent endpoint subtraction reproduces 18 canonical "
           "curvatures and their -4/-2/+2/+4 profile; move curvature cancels")

    # R3: attack the module's complete lift census without row replay.
    table = crit.critical_coherence_table(replay_rows=False)
    totals = Counter()
    fields = (
        "resolution_cells", "source_lift_observations",
        "source_lift_curvature_varying",
        "source_lift_curvature_ever_nonzero",
        "source_lift_curvature_stable_nonzero",
        "source_lift_raw_nonzero", "source_lift_raw_sign_active",
        "source_lift_holonomy_cycle_varying",
        "source_lift_holonomy_value_nonzero",
        "source_lift_holonomy_sign_active", "gauge_shift_checks",
    )
    stable_values = Counter()
    for row in table["rows"]:
        for field in fields:
            totals[field] += row[field]
        stable_values.update({tuple(value): count
                              for value, count
                              in row["source_lift_stable_values"]})
        assert row["all_corrected_zero"] and row["all_gauge_invariant"]
        assert row["all_even"] and row["all_f2_zero"]
    assert totals["resolution_cells"] == 1878
    assert totals["source_lift_observations"] == 11268
    assert totals["source_lift_curvature_varying"] == 825
    assert totals["source_lift_curvature_ever_nonzero"] == 833
    assert totals["source_lift_curvature_stable_nonzero"] == 8
    assert stable_values == {minus_four: 7, four_ab: 1}
    assert totals["source_lift_raw_nonzero"] == 0
    assert totals["source_lift_raw_sign_active"] == 0
    assert totals["source_lift_holonomy_cycle_varying"] == 0
    assert totals["source_lift_holonomy_value_nonzero"] == 0
    assert totals["source_lift_holonomy_sign_active"] == 0
    assert totals["gauge_shift_checks"] == 7512
    record("R3", "all 11268 module lift certificates attacked: 825 diamonds "
           "vary, 833 are ever nonzero, and eight stay nonzero on six lifts")

    # R4: independent provenance endpoint map and cycle census.
    cycles = Counter()
    raw_sign = 0
    holonomy_value_nonzero = 0
    for _, _, inventory in inventories:
        source = inventory["source"]
        for _, _, _, _, after_a, after_b, final_ab, final_ba \
                in inventory["specs"]:
            endpoint = _probe_endpoint_map(
                source, after_a, final_ab, after_b, final_ba
            )
            _, _, flips = coh._decode_isomorphism(
                ring, final_ab, final_ba, endpoint
            )
            raw_sign += flips > 0
            canonical_ab, tau_ab = _canonicalize(ring, final_ab)
            canonical_ba, tau_ba = _canonicalize(ring, final_ba)
            map_ab = dict(zip(final_ab.vertices, tau_ab))
            map_ba = dict(zip(final_ba.vertices, tau_ba))
            explicit = dict(zip(final_ab.vertices, endpoint))
            inverse_ab = {target: original
                          for original, target in map_ab.items()}
            holonomy = tuple(
                map_ba[explicit[inverse_ab[vertex]]]
                for vertex in canonical_ab.vertices
            )
            value, _, _ = coh._decode_isomorphism(
                ring, canonical_ab, canonical_ba, holonomy
            )
            holonomy_value_nonzero += value != zero
            cycles[coh._cycle_type(holonomy, canonical_ab.vertices)] += 1
    nonidentity = {
        cycle: count for cycle, count in cycles.items()
        if any(length > 1 for length in cycle)
    }
    assert raw_sign == 0 and holonomy_value_nonzero == 0
    assert nonidentity == {
        (2, 2, 1, 1): 2,
        (2, 2, 2, 1, 1): 2,
        (2, 2, 2, 2, 1, 1, 1): 18,
    }
    record("R4", "probe-local provenance maps find 22 nonidentity endpoint "
           "permutations in three cycle types, all Phi-invisible")

    # R5: targeted stable/varying candidates and anti-forgery.
    tetra = fixtures[2]
    tetra_inventory = crit.critical_specs(ring, tetra, "letter")
    rows = [crit.measure_critical_diamond(ring, tetra, "letter", *spec)
            for spec in tetra_inventory["specs"]]
    stable = next(row for row in rows
                  if row.source_lift_curvature_stable_nonzero)
    varying = next(row for row in rows
                   if not row.source_lift_curvature_invariant)
    assert set(stable.source_lift_transition_curvatures) == {minus_four}
    assert len(set(varying.source_lift_transition_curvatures)) > 1
    forged = replace(stable, transition_curvature=zero)
    assert not forged.verifies(ring, tetra)
    forged = replace(forged, digest=crit._digest(forged._digest_input()))
    assert not forged.verifies(ring, tetra)
    record("R5", "stable and varying witnesses replay; field-tampered and "
           "re-sealed semantic forgeries both fail verification")

    # R6: frozen source boundary and deterministic row replay.
    here = os.path.dirname(os.path.abspath(__file__))
    module_path = os.path.join(
        here, "..", "apoly", "phi_critical_coherence.py"
    )
    with open(module_path) as handle:
        source_text = handle.read()
    tree = ast.parse(source_text)
    imports = set()
    for node in tree.body:
        if isinstance(node, ast.ImportFrom) and node.module == "apoly":
            imports.update(f"apoly.{alias.name}" for alias in node.names)
    assert imports == {
        "apoly.phi_m", "apoly.phi_move_coherence",
        "apoly.phi_movegraph", "apoly.phi_z",
    }
    assert "sympy" not in source_text
    for target in (module_path, os.path.abspath(__file__)):
        result = subprocess.run(
            [sys.executable, "-m", "pyflakes", target],
            capture_output=True, text=True,
        )
        assert result.returncode == 0, result.stdout
    again = crit.classify_critical_coherence(
        ring, tetra, "letter", replay_rows=False
    )
    assert again.resolution_cells == 12
    assert again.source_lift_curvature_stable_nonzero == 1
    record("R6", "frozen imports only; no sympy; pyflakes clean; "
           "tetrahedron-letter census replays deterministically")

    print()
    print(f"review complete: {len(FINDINGS)} findings, all recorded")


if __name__ == "__main__":
    main()
