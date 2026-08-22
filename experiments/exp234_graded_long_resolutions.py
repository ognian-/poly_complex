"""Experiment 234 — graded depth-two overlap resolutions.

Sections:
  A  pinned Work-2-34 miss inventory
  B  exact/one-ring first-meeting search
  C  semantic-member replay and endpoint arithmetic
  D  all sixteen graded lifts
  E  every polygon/homological interaction
  F  representative path complex and higher relations
  G  anti-forgery, dependency boundary, and deterministic seal
"""

import ast
from dataclasses import replace
import os
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import combined_rewrite as cr
from apoly import graded_combined_rewrite as gr
from apoly import graded_long_resolutions as lr
from apoly import graded_overlap_diamonds as od


GATES = []


def gate(label, condition, detail=""):
    if not condition:
        raise AssertionError(f"GATE FAILED: {label} {detail}")
    GATES.append(label)
    print(f"gate ok ({len(GATES):02d}) - {label}"
          f"{(' - ' + detail) if detail else ''}")


def main():
    interface = gr.graded_interface()
    parent = cr.certify_combined_rewrite()
    certificate = lr.certify_graded_long_resolutions()
    overlap = lr._pinned_overlap_parent(interface)
    table = lr.graded_long_resolution_table()

    print("== A: pinned bounded-miss inventory ==")
    gate("A1 Work-2-34 and graded parents are pinned",
         certificate.parent_overlap_digest
         == "423e62436821c5a8f5cbfdeca0c3a58cb8d8ff7f1d3e4ce6dd3642a28df10adf"
         and certificate.parent_graded_digest
         == "c58f6e3727e207afbb1b73f344a0e3468bddab131d75abd17cc1ac8305f6c694")
    predecessor = tuple(row for row in overlap.orbit_rows if not row.templates)
    gate("A2 exact predecessor miss census",
         certificate.input_orbit_count == len(predecessor) == 138
         and certificate.input_pair_count
         == sum(len(row.members) for row in predecessor) == 3105)
    rows = certificate.orbit_rows
    gate("A3 every predecessor orbit occurs once",
         tuple(row.parent_orbit_index for row in rows)
         == tuple(row.index for row in predecessor)
         and tuple(member.pair for row in rows for member in row.members)
         == tuple(member.pair for row in predecessor for member in row.members))
    gate("A4 root-kind profile is a complete partition",
         certificate.input_kind_profile
         == (("1-3/1-3", 120), ("1-3/2-2", 16),
             ("2-2/2-2", 2)))

    print("== B: first-meeting depth-two search ==")
    gate("B1 every orbit row and retained path is sealed",
         tuple(row.index for row in rows) == tuple(range(138))
         and all(row.digest == lr._digest(row._payload()) for row in rows)
         and all(path.digest == lr._digest(path._payload())
                 for row in rows for stratum in row.strata
                 for path in stratum.paths_a + stratum.paths_b))
    gate("B2 exact tier partition",
         certificate.tier_orbit_profile
         == (("exact", 137), ("one_ring", 1))
         and certificate.tier_pair_profile
         == (("exact", 3051), ("one_ring", 54))
         and certificate.unresolved_orbit_count
         == certificate.unresolved_pair_count == 0)
    gate("B3 exact support is tried before one-ring escalation",
         all(row.allowed_old == row.union_support for row in rows
             if row.tier == "exact")
         and all(row.allowed_old
                 == lr._one_ring(cr.combined_base_carrier(interface.parent),
                                 row.union_support)
                 for row in rows if row.tier != "exact"))
    gate("B4 every promoted stratum is a first meeting",
         certificate.depth_profile == (((3, 2), 136), ((4, 2), 2))
         and all(stratum.depth_pair[0] in (0, 1, 2)
                 and stratum.depth_pair[1] in (0, 1, 2)
                 and (sum(stratum.depth_pair), max(stratum.depth_pair))
                 == (row.minimal_total_depth, row.minimal_max_depth)
                 for row in rows for stratum in row.strata))
    source_key = lr._provenance_key(
        cr.combined_base_carrier(interface.parent),
        cr.combined_base_carrier(interface.parent),
    )
    gate("B5 retained paths have no source return or adjacent backtrack",
         all(source_key not in path.node_keys[1:]
                 and all(path.node_keys[index] != path.node_keys[index - 2]
                         for index in range(2, len(path.node_keys)))
                 for row in rows for stratum in row.strata
                 for path in stratum.paths_a + stratum.paths_b))
    gate("B6 all endpoint orbits and path-pair multiplicities are retained",
         certificate.endpoint_orbit_count == 1056
         and certificate.meeting_stratum_count == 1056
         and certificate.representative_polygon_count == 1792
         and certificate.endpoint_orbit_count
         == sum(row.endpoint_orbit_count for row in rows)
         and certificate.meeting_stratum_count
         == sum(len(row.strata) for row in rows)
         and certificate.representative_polygon_count
         == sum(stratum.path_pair_count for row in rows
                for stratum in row.strata)
         and all(stratum.path_pair_count
                 == len(stratum.paths_a) * len(stratum.paths_b)
                 for row in rows for stratum in row.strata))
    gate("B7 endpoint admission is labelled and defect-exact",
         certificate.resolution_guard_profile
         == ((('1-3/1-3', ('1-3', '2-2'), ('1-3',)), 720),
             (('1-3/1-3', ('1-3',), ('1-3', '2-2')), 720),
             (('1-3/2-2', ('2-2', '2-2'), ('1-3',)), 32),
             (('1-3/2-2', ('2-2',), ('1-3', '2-2')), 32),
             (('2-2/2-2', ('1-3', '2-2'),
               ('1-3', '2-2')), 272),
             (('2-2/2-2', ('2-2', '2-2'),
               ('2-2', '2-2')), 16))
         and all(len(stratum.endpoint_map) > 0
                 and stratum.total_transport
                 == lr._cycle_tuple(gr.pd_transport_cycle(
                     interface, stratum.total_defect
                 ))
                 for row in rows for stratum in row.strata))

    print("== C: semantic-label closure ==")
    members = certificate.member_rows
    orbit_by_index = {row.index: row for row in rows}
    gate("C1 every promoted path-pair polygon is replayed on every member",
         certificate.member_polygon_count == len(members) == 44064
         == sum(row.raw_path_pair_count * len(row.members) for row in rows))
    gate("C2 every semantic row names a genuine source and stratum",
         all(row.pair in {member.pair for member in
                          orbit_by_index[row.orbit_index].members}
                 and 0 <= row.stratum_index
                 < len(orbit_by_index[row.orbit_index].strata)
                 and 0 <= row.path_pair_index
                 < orbit_by_index[row.orbit_index].strata[
                     row.stratum_index].path_pair_count
                 for row in members))
    gate("C3 every semantic row seal closes",
         all(row.digest == lr._digest(row._payload()) for row in members))
    gate("C4 both branch defects telescope to the same total",
         all(row.total_defect == lr._xor4(*row.branch_defects[0])
                 == lr._xor4(*row.branch_defects[1])
                 and row.phi_paths[0][-1] == row.phi_paths[1][-1]
                 for row in members))
    gate("C5 every total has its complete PD transport",
         all(row.total_transport == lr._cycle_tuple(
             gr.pd_transport_cycle(interface, row.total_defect)
         ) for row in members))
    gate("C6 identity and birth-permuting endpoints partition closure",
         certificate.endpoint_identity_count == 18144
         and certificate.endpoint_nonidentity_count == 25920
         and certificate.endpoint_identity_count
         + certificate.endpoint_nonidentity_count == len(members)
         and certificate.endpoint_identity_count
         == sum(row.endpoint_map_identity for row in members))
    gate("C7 orbit and member digests close",
         certificate.orbit_digest
         == lr._digest(tuple(row.digest for row in rows))
         == "93f52052d3a89101dfbac11214f61eb304261d9691effee3496c7aff9cecc27c"
         and certificate.member_digest
         == lr._digest(tuple(row.digest for row in members))
         == "4d1c6d1f098a290e2bdda739458e7be9be6bd96a4f03a807af1c93392632dccd")

    print("== D: complete graded lifts ==")
    gate("D1 every semantic polygon has sixteen lifts",
         certificate.member_lift_count == 705024 == 16 * len(members)
         and all(len(row.lift_digest) == 64 for row in members))
    gate("D2 all degree normalizations remain identities",
         certificate.normalization_profile == (0, 0, 0))
    gate("D3 every retained defect is in the full torus ring",
         set(payload for payload, _ in certificate.total_defect_profile)
         == set(gr.FULL_RESIDUALS)
         and sum(count for _, count in certificate.total_defect_profile)
         == len(members))
    sample_kinds = {
        step[0] for row in members for side in row.steps for step in side
    }
    public_checks = []
    for kind in sample_kinds:
        row = next(item for item in members
                   if any(step[0] == kind for side in item.steps for step in side))
        side = next(index for index, steps in enumerate(row.steps)
                    if any(step[0] == kind for step in steps))
        root_index = row.pair[side]
        root = parent.arithmetic_pairs[root_index].forward
        carrier = od._move_after(interface.parent.algebra, root)
        phi = lr._payload(carrier)
        for descriptor in row.steps[side]:
            fast, final, phi = od._replay_transported_residual(
                carrier, descriptor, phi
            )
            public = od._apply_residual(interface, carrier, descriptor)
            public_checks.append(
                fast.digest == public.digest
                and cr.carrier_key(final)
                == cr.carrier_key(od._move_after(
                    interface.parent.algebra, public
                ))
            )
            carrier = final
    gate("D4 transported replay matches each surviving public constructor kind",
         public_checks and all(public_checks))

    print("== E: polygon/homological interactions ==")
    gate("E1 every declared interaction joins",
         certificate.interaction_count == certificate.interaction_joined
         == len(members) * 16 * 45 == 31726080)
    gate("E2 exact homological degree partition",
         certificate.interaction_type_profile
         == (((0,), 19035648), ((1,), 12690432)))
    gate("E3 the interaction stream is sealed",
         certificate.interaction_digest
         == "c3964c3c041e2f5eed75dc830b054867b75e4657278f34de8c6f6de5b0cab72f")

    print("== F: path complex and higher relations ==")
    complex_row = certificate.path_complex
    gate("F1 path-complex seal closes",
         complex_row.digest == lr._digest(complex_row._payload()))
    gate("F2 every raw first-meeting polygon enters the complex",
         complex_row.polygon_count
         == certificate.representative_polygon_count == 1792
         and (complex_row.vertex_count, complex_row.edge_count,
              complex_row.component_count) == (1588, 3379, 1))
    gate("F3 graph cycle rank is exact",
         complex_row.graph_cycle_rank
         == complex_row.edge_count - complex_row.vertex_count
         + complex_row.component_count)
    gate("F4 polygon boundaries lie in the graph cycle space",
         complex_row.boundary_rank == complex_row.graph_cycle_rank == 1792
         and complex_row.h1_rank
         == complex_row.graph_cycle_rank - complex_row.boundary_rank)
    gate("F5 higher relations are the measured boundary kernel",
         complex_row.h1_rank == complex_row.higher_relation_rank == 0
         and complex_row.distinct_boundary_count == 1792
         and complex_row.duplicate_polygon_count
         == complex_row.zero_boundary_polygon_count == 0
         and complex_row.higher_relation_rank
         == complex_row.polygon_count - complex_row.boundary_rank
         and sum(multiplicity * classes for multiplicity, classes
                 in complex_row.boundary_multiplicity_profile)
         == complex_row.polygon_count)
    gate("F6 edge and boundary streams are sealed",
         complex_row.edge_digest
         == "457b092f6a37e46eaeeedb67f21af8cede2732df4bef9b83d1bb8acefc89fffa"
         and complex_row.boundary_digest
         == "cd71ae663c42a39144dc02449f88fd469220750b3b67e95ff95ceb47a57e6704"
         and complex_row.digest
         == "541c0ee849baccbe8202c696d994d332f76a094883ee375a16b4c93b4a339fd9")

    print("== G: anti-forgery and bounded-scope controls ==")
    first = members[0]
    first_orbit = orbit_by_index[first.orbit_index]
    gate("G1 an exact member polygon replays",
         first.verifies(interface, parent, first_orbit))
    gate("G2 a member seal tamper is rejected",
         not replace(first, digest="0" * 64).verifies(
             interface, parent, first_orbit
         ))
    forged = replace(first, steps=((), first.steps[1]), digest="pending")
    forged = replace(forged, digest=lr._digest(forged._payload()))
    gate("G3 a re-sealed path forgery is rejected",
         not forged.verifies(interface, parent, first_orbit))
    source_path = os.path.join(os.path.dirname(__file__), "..", "apoly",
                               "graded_long_resolutions.py")
    with open(source_path, encoding="utf-8") as handle:
        source = handle.read()
    tree = ast.parse(source)
    imports = {
        alias.name for node in ast.walk(tree)
        if isinstance(node, ast.ImportFrom) and node.module == "apoly"
        for alias in node.names
    }
    gate("G4 exact dependency boundary",
         imports == {"combined_rewrite", "graded_combined_rewrite",
                     "graded_overlap_diamonds", "phi_m"},
         str(sorted(imports)))
    gate("G5 bounded/global and higher-completeness nonclaims are explicit",
         "no completeness of higher coherence is claimed" in source
         and "global confluence" in source)
    result = subprocess.run(
        ["/home/ogi/miniforge3/envs/apoly/bin/pyflakes",
         source_path, __file__],
        check=False, capture_output=True, text=True,
    )
    gate("G6 pyflakes clean", result.returncode == 0,
         result.stdout + result.stderr)
    gate("G7 deterministic table seal",
         lr.verifies_graded_long_resolution_table(table)
         and table["digest"] == certificate.digest
         == "f3dc7d27b2a34979216c41041c2844ee7d7e16a2ef5385b4bef58478e3af1c01")

    print(f"all {len(GATES)} gates passed")
    for key in (
        "input_kind_profile", "tier_orbit_profile", "tier_pair_profile",
        "depth_profile", "resolution_guard_profile",
        "endpoint_orbit_count", "meeting_stratum_count",
        "representative_polygon_count", "member_polygon_count",
        "member_lift_count", "total_defect_profile",
        "endpoint_identity_count", "endpoint_nonidentity_count",
        "interaction_count", "interaction_type_profile",
        "interaction_digest", "path_complex", "path_complex_digest",
        "orbit_digest", "member_digest",
    ):
        print(f"{key}:", table[key])
    print("graded long-resolution certificate digest:", certificate.digest)


if __name__ == "__main__":
    main()
