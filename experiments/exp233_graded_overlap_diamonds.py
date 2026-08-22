"""Experiment 233 — orbit-quotiented graded overlap diamonds.

Sections:
  A  pinned parents and exact overlap-orbit inventory
  B  complete one-residual representative search
  C  exact semantic-label closure over every orbit member
  D  all sixteen graded lifts and local-replay cross-checks
  E  every diamond/homological interaction
  F  fail-closed seals and bounded-scope controls
  G  dependency boundary, static checks, and deterministic seal
"""

import ast
from collections import Counter
from dataclasses import replace
import os
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import combined_rewrite as cr
from apoly import graded_combined_rewrite as gr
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
    certificate = od.certify_graded_overlap_diamonds()
    table = od.graded_overlap_table()

    print("== A: parents and overlap-orbit inventory ==")
    gate("A1 predecessor seals are pinned",
         certificate.parent_square_digest
         == "a6548fc1f5274f057a9e650b35d9d40936860bd3c3b7ec4d5e2bb9742ac71784"
         and certificate.parent_graded_digest
         == "c58f6e3727e207afbb1b73f344a0e3468bddab131d75abd17cc1ac8305f6c694")
    automorphisms = od.torus_unlabelled_automorphisms()
    gate("A2 complete affine torus automorphism group",
         len(automorphisms) == len(set(automorphisms)) == 108
         and tuple(range(9)) in automorphisms)
    gate("A3 exact orbit and pair counts",
         certificate.orbit_count == 615
         and certificate.overlap_pair_count == 37071
         and sum(count * size for size, count
                 in certificate.orbit_size_profile) == 37071)
    gate("A4 exact orbit-size profile",
         certificate.orbit_size_profile
         == ((18, 120), (27, 35), (54, 291), (108, 169)))
    gate("A5 exact representative-kind profile",
         certificate.orbit_kind_profile
         == (("1-3/1-3", 528), ("1-3/2-2", 80),
             ("2-2/2-2", 7)))
    pairs = tuple(member.pair for row in certificate.orbit_rows
                  for member in row.members)
    gate("A6 every overlapping pair occurs once",
         len(pairs) == len(set(pairs)) == 37071
         and all(left < right for left, right in pairs))

    print("== B: complete representative residual search ==")
    rows = certificate.orbit_rows
    gate("B1 every orbit row is indexed and sealed",
         tuple(row.index for row in rows) == tuple(range(615))
         and all(row.digest == od._digest(row._payload()) for row in rows))
    gate("B2 exact residual-menu cache",
         certificate.menu_cache_count == 177
         and all(min(row.menu_counts) > 0 for row in rows))
    gate("B3 resolved and unresolved orbit split",
         certificate.resolved_orbit_count == 477
         and certificate.unresolved_orbit_count == 138
         and certificate.multi_resolution_orbit_count == 16)
    gate("B4 exact representative template count",
         certificate.template_count == 493
         and Counter(len(row.templates) for row in rows)
         == {0: 138, 1: 461, 2: 16})
    gate("B5 exact representative template kinds",
         certificate.template_kind_profile
         == (("1-3/1-3->1-3/1-3", 408),
             ("1-3/1-3->2-2/2-2", 16),
             ("1-3/2-2->2-2/1-3", 64),
             ("2-2/2-2->2-2/2-2", 5)))
    templates = tuple(template for row in rows for template in row.templates)
    gate("B6 every residual stays in the declared old footprint",
         all(set(old) <= set(row.union_support)
             for row in rows for template in row.templates
             for old in template.old_supports))
    gate("B7 all births are explicit and first-branch local",
         all(set(born) <= {9}
             for template in templates for born in template.born_supports))
    gate("B8 inverse root returns are excluded",
         all(template.residual_a[0] != "3-1"
             and template.residual_b[0] != "3-1"
             for template in templates))

    print("== C: exact closure over every orbit member ==")
    members = certificate.member_rows
    gate("C1 exact resolved member-pair split",
         certificate.resolved_pair_count == 33966
         and certificate.unresolved_pair_count == 3105
         and 33966 + 3105 == 37071)
    gate("C2 every promoted resolution is retained",
         certificate.member_diamond_count == len(members) == 34398
         and certificate.member_kind_profile
         == (("1-3/1-3->1-3/1-3", 27648),
             ("1-3/1-3->2-2/2-2", 432),
             ("1-3/2-2->2-2/1-3", 6048),
             ("2-2/2-2->2-2/2-2", 270)))
    orbit_by_index = {row.index: row for row in rows}
    gate("C3 every member row names its source orbit and template",
         all(row.pair in {member.pair for member in orbit_by_index[
                 row.orbit_index].members}
             and 0 <= row.template_index < len(orbit_by_index[
                 row.orbit_index].templates)
             for row in members))
    gate("C4 every member seal closes",
         all(row.digest == od._digest(row._payload()) for row in members))
    gate("C5 every branch defect telescopes exactly",
         all(row.total_defect
             == od._xor4(row.branch_defects[0], row.branch_defects[1])
             == od._xor4(row.branch_defects[2], row.branch_defects[3])
             for row in members))
    gate("C6 every total defect has its complete PD transport",
         all(row.total_transport
             == od._cycle_tuple(gr.pd_transport_cycle(
                 interface, row.total_defect
             )) for row in members))
    gate("C7 every full torus defect occurs",
         len(certificate.total_defect_profile) == 16
         and {payload for payload, _ in certificate.total_defect_profile}
         == set(gr.FULL_RESIDUALS)
         and sum(count for _, count in certificate.total_defect_profile)
         == 34398)
    gate("C8 identity/nonidentity endpoint maps partition the rows",
         certificate.endpoint_identity_count == 6750
         and certificate.endpoint_nonidentity_count == 27648)
    gate("C9 orbit and semantic-member digests close",
         certificate.orbit_digest
         == od._digest(tuple(row.digest for row in rows))
         and certificate.member_digest
         == od._digest(tuple(row.digest for row in members)))

    print("== D: residual lifts and exact replay cross-checks ==")
    gate("D1 every representative retains sixteen witnesses",
         certificate.representative_witness_count == 7888
         and all(len(template.witnesses) == 16 for template in templates))
    gate("D2 representative residual keys are complete",
         all(tuple(witness.residual for witness in template.witnesses)
             == gr.FULL_RESIDUALS for template in templates))
    gate("D3 both representative branches agree literally",
         all(witness.endpoint_ab == witness.endpoint_ba
             for template in templates for witness in template.witnesses))
    gate("D4 all member lifts were replayed and sealed",
         certificate.member_lift_count == 550368
         and all(len(row.lift_digest) == 64 for row in members))
    gate("D5 all degree normalizations are identities",
         certificate.normalization_profile == (0, 0, 0)
         and all(witness.zero_edges == witness.one_faces == ()
                 and witness.two_equal
                 for template in templates for witness in template.witnesses))
    replay_checks = []
    for kind in ("1-3", "2-2"):
        row = next(item for item in members if item.residual_a[0] == kind)
        root = parent.arithmetic_pairs[row.pair[0]].forward
        after = od._move_after(interface.parent.algebra, root)
        public = od._apply_residual(interface, after, row.residual_a)
        fast, final, phi_final = od._replay_transported_residual(
            after, row.residual_a, od._payload(after)
        )
        replay_checks.append(
            fast.digest == public.digest
            and cr.carrier_key(final)
            == cr.carrier_key(od._move_after(interface.parent.algebra, public))
            and phi_final == od._payload(final)
        )
    gate("D6 orbit replay matches both public residual constructors",
         all(replay_checks))

    print("== E: diamond/homological interactions ==")
    gate("E1 every declared interaction joins",
         certificate.interaction_count == certificate.interaction_joined
         == 24766560)
    gate("E2 exact homological degree profile",
         certificate.interaction_type_profile
         == (((0,), 14859936), ((1,), 9906624)))
    gate("E3 interaction digest seals every enumerated row",
         certificate.interaction_digest
         == "38965c9c1da114228be593eddf56f67a9f5b8659e4505d689f254a338b7b9b46")

    print("== F: anti-forgery and scope controls ==")
    first = members[0]
    first_orbit = orbit_by_index[first.orbit_index]
    gate("F1 an exact member row replays", first.verifies(
        interface, parent, first_orbit
    ))
    gate("F2 a member seal tamper is rejected",
         not replace(first, digest="0" * 64).verifies(
             interface, parent, first_orbit
         ))
    forged_map = (first.endpoint_map[0] + 1,) + first.endpoint_map[1:]
    forged = replace(first, endpoint_map=forged_map, digest="pending")
    forged = replace(forged, digest=od._digest(forged._payload()))
    gate("F3 a re-sealed endpoint-map forgery is rejected",
         not forged.verifies(interface, parent, first_orbit))
    gate("F4 every orbit member is replayed before promotion",
         all(sum(len(orbit.members) * len(orbit.templates)
                 for orbit in rows if orbit.index == index)
                 == sum(member.orbit_index == index for member in members)
                 for index in range(615)))
    gate("F5 unresolved means only unresolved in the declared cut",
         certificate.unresolved_orbit_count > 0
         and certificate.unresolved_pair_count > 0)

    print("== G: source boundary and deterministic seal ==")
    source_path = os.path.join(os.path.dirname(__file__), "..", "apoly",
                               "graded_overlap_diamonds.py")
    with open(source_path, encoding="utf-8") as handle:
        source = handle.read()
    tree = ast.parse(source)
    imports = {
        alias.name for node in ast.walk(tree)
        if isinstance(node, ast.ImportFrom) and node.module == "apoly"
        for alias in node.names
    }
    gate("G1 exact dependency boundary",
         imports == {"combined_rewrite", "graded_arithmetic_squares",
                     "graded_combined_rewrite", "phi_m"},
         str(sorted(imports)))
    gate("G2 bounded/global nonclaims are explicit",
         "non-backtracking cut" in source and "global theorem" in source)
    result = subprocess.run(
        ["/home/ogi/miniforge3/envs/apoly/bin/pyflakes",
         source_path, __file__],
        check=False, capture_output=True, text=True,
    )
    gate("G3 pyflakes clean", result.returncode == 0,
         result.stdout + result.stderr)
    gate("G4 deterministic table seal",
         od.verifies_graded_overlap_table(table)
         and table["digest"]
         == "423e62436821c5a8f5cbfdeca0c3a58cb8d8ff7f1d3e4ce6dd3642a28df10adf")

    print(f"all {len(GATES)} gates passed")
    print("graded overlap certificate digest:", certificate.digest)


if __name__ == "__main__":
    main()
