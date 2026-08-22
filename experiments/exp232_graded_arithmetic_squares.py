"""Experiment 232 — graded arithmetic path lifting and disjoint squares.

Sections:
  A  pinned parents, descriptors, and finite stopping rule
  B  reusable path telescoping and full graded lifting
  C  every support-disjoint arithmetic square
  D  all sixteen residual lifts and degree-wise normalizations
  E  every square/homological interaction
  F  fail-closed anti-forgery and scope controls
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
from apoly import graded_arithmetic_squares as sq
from apoly import graded_combined_rewrite as gr
from apoly import phi_m as pm


GATES = []


def gate(label, condition, detail=""):
    if not condition:
        raise AssertionError(f"GATE FAILED: {label} {detail}")
    GATES.append(label)
    print(f"gate ok ({len(GATES):02d}) - {label}"
          f"{(' - ' + detail) if detail else ''}")


def expect_raise(label, function):
    try:
        function()
    except (sq.GradedSquareError, gr.GradedCombinedError,
            cr.CombinedRewriteError, pm.PhiMError) as exc:
        gate(label, True, str(exc)[:110])
        return
    raise AssertionError(f"GATE FAILED: {label} did not raise")


def main():
    interface = gr.graded_interface()
    arithmetic_parent = cr.certify_combined_rewrite()
    graded_parent = gr.certify_graded_combined()
    certificate = sq.certify_graded_arithmetic_squares()
    table = sq.graded_arithmetic_square_table()
    descriptors = sq.arithmetic_descriptors(arithmetic_parent)
    base = cr.combined_base_carrier(interface.parent)

    print("== A: parents, descriptors, and stopping rule ==")
    gate("A1 both predecessor seals are pinned",
         certificate.parent_arithmetic_digest == arithmetic_parent.digest
         == "847deed9f50bdc0f697bbacda04f2dc4ef42b4a9d3cfe0b206763d0cef5fb304"
         and certificate.parent_graded_digest == graded_parent.digest
         == "c58f6e3727e207afbb1b73f344a0e3468bddab131d75abd17cc1ac8305f6c694")
    gate("A2 exact forward descriptor menu",
         len(descriptors) == len(set(descriptors)) == 315
         and Counter(descriptor[0] for descriptor in descriptors)
         == {"1-3": 288, "2-2": 27})
    gate("A3 all descriptors agree with the pinned root certificates",
         all(
             descriptor
             == (("1-3", tuple(pair.forward.descriptor[1]),
                  tuple(pair.forward.descriptor[3]))
                 if pair.forward.kind == "1-3"
                 else ("2-2", tuple(pair.forward.descriptor[1])))
             for descriptor, pair in zip(
                 descriptors, arithmetic_parent.arithmetic_pairs
             )
         ))
    gate("A4 all unordered pairs are classified",
         certificate.unordered_pair_count == 49455
         and certificate.independent_pair_count == 12384
         and certificate.overlapping_pair_count == 37071
         and 12384 + 37071 == 315 * 314 // 2)
    gate("A5 independent and overlap kind profiles are exact",
         certificate.independent_kind_counts
         == (("1-3/1-3", 11520), ("1-3/2-2", 864))
         and certificate.overlapping_kind_counts
         == (("1-3/1-3", 29808), ("1-3/2-2", 6912),
             ("2-2/2-2", 351)))

    print("== B: arbitrary arithmetic paths and their graded lifts ==")
    first = certificate.rows[0]
    left, right = first.move_indices
    move_left = arithmetic_parent.arithmetic_pairs[left].forward
    after_left = sq._move_after(interface.parent.algebra, move_left)
    move_right_after_left = sq.apply_descriptor(
        interface, after_left, descriptors[right]
    )
    path = sq.certify_arithmetic_path(
        interface, base, (move_left, move_right_after_left)
    )
    gate("B1 public two-step path certificate replays", path.verifies(interface))
    gate("B2 path defect telescopes from endpoints",
         path.total_defect == sq._xor4(*path.defects)
         and sq._payload(path.endpoint)
         == sq._xor4(sq._payload(path.source), path.total_defect))
    gate("B3 path transport realizes the full PD class",
         gr.graded_class_coordinates(interface, path.total_transport)
         == path.total_defect)
    lifts = tuple(
        sq.lift_arithmetic_path(interface, path, witness.start)
        for witness in first.residual_witnesses
    )
    gate("B4 all sixteen public path lifts replay",
         len(lifts) == 16 and all(lift.verifies(interface) for lift in lifts))
    gate("B5 every intermediate preserves its residual",
         all(lift.residual == residual
             for lift, residual in zip(lifts, gr.FULL_RESIDUALS)))
    roundtrip_pair = arithmetic_parent.arithmetic_pairs[0]
    roundtrip = sq.certify_arithmetic_path(
        interface, base, (roundtrip_pair.forward, roundtrip_pair.reverse)
    )
    roundtrip_start = gr.canonical_cycle(interface, sq._payload(base))
    roundtrip_lift = sq.lift_arithmetic_path(
        interface, roundtrip, roundtrip_start
    )
    gate("B6 forward/inverse path has zero total transport",
         roundtrip.total_defect == (0, 0, 0, 0)
         and roundtrip_lift.end == roundtrip_start)

    print("== C: every support-disjoint arithmetic square ==")
    rows = certificate.rows
    gate("C1 complete square row set retained",
         len(rows) == 12384
         and tuple(row.index for row in rows) == tuple(range(12384)))
    gate("C2 every stored support pair is disjoint",
         all(set(row.supports[0]).isdisjoint(row.supports[1]) for row in rows))
    gate("C3 both two-step paths are retained per square",
         all(len(row.path_ab_move_digests) == len(row.path_ba_move_digests) == 2
             and len(row.path_ab_digest) == len(row.path_ba_digest) == 64
             for row in rows))
    gate("C4 every endpoint has an explicit creator identification",
         certificate.endpoint_identity_count == 864
         and certificate.endpoint_creator_swap_count == 11520
         and all(len(row.endpoint_interchange) in (10, 11) for row in rows))
    gate("C5 the two branch defects and transports agree",
         all(row.total_defect_ab == row.total_defect_ba
             and row.total_transport
             == sq._cycle_tuple(gr.pd_transport_cycle(
                 interface, row.total_defect_ab
             )) for row in rows))
    gate("C6 all sixteen total arithmetic defects occur",
         len(certificate.total_defect_profile) == 16
         and {payload for payload, _ in certificate.total_defect_profile}
         == set(gr.FULL_RESIDUALS)
         and sum(count for _, count in certificate.total_defect_profile)
         == 12384)
    gate("C7 square row digest closes over every row",
         certificate.rows_digest
         == sq._digest(tuple(row.digest for row in rows)))

    print("== D: every residual lift and degree-wise normalization ==")
    gate("D1 one lift witness per square and residual",
         certificate.residual_lift_count == 198144
         and all(len(row.residual_witnesses) == 16 for row in rows))
    gate("D2 residual keys are complete in every row",
         all(tuple(w.residual for w in row.residual_witnesses)
             == gr.FULL_RESIDUALS for row in rows))
    gate("D3 both branch endpoints agree at raw chain level",
         all(w.endpoint_ab == w.endpoint_ba for row in rows
             for w in row.residual_witnesses))
    gate("D4 all degree-zero normalizations are explicit identities",
         certificate.nonempty_zero_normalizations == 0
         and all(w.zero_edges == () for row in rows
                 for w in row.residual_witnesses))
    gate("D5 all degree-one normalizations are explicit identities",
         certificate.nonempty_one_normalizations == 0
         and all(w.one_faces == () for row in rows
                 for w in row.residual_witnesses))
    gate("D6 degree two agrees literally without a fictitious rule",
         certificate.nontrivial_two_normalizations == 0
         and all(w.two_equal for row in rows for w in row.residual_witnesses))

    print("== E: square/homological interactions ==")
    gate("E1 every declared interaction joins",
         certificate.interaction_count == certificate.interaction_joined
         == 8916480)
    gate("E2 interaction kind/degree profile is complete",
         certificate.interaction_type_counts
         == ((('1-3/1-3', 0), 4976640),
             (('1-3/1-3', 1), 3317760),
             (('1-3/2-2', 0), 373248),
             (('1-3/2-2', 1), 248832)))
    gate("E3 interaction digest seals every enumerated row",
         certificate.interaction_digest
         == "a33d4d671cd87bf83f78251365351d34cff7b33f15dafd04c6d6ad84ec20db81")

    print("== F: anti-forgery and scope controls ==")
    bad_path = replace(path, total_defect=(0, 0, 0, 0), digest="pending")
    bad_path = replace(bad_path, digest=sq._digest(bad_path._payload()))
    gate("F1 re-sealed path telescope forgery rejected",
         bad_path != path and not bad_path.verifies(interface))
    tampered_row = replace(first, digest="0" * 64)
    gate("F2 square row seal tamper rejected",
         not tampered_row.verifies(interface, arithmetic_parent))
    forged_witness = replace(
        first.residual_witnesses[0],
        endpoint_ba=replace(
            first.residual_witnesses[0].endpoint_ba,
            c0_mask=first.residual_witnesses[0].endpoint_ba.c0_mask ^ 1,
        ),
    )
    forged_row = replace(
        first,
        residual_witnesses=(forged_witness,) + first.residual_witnesses[1:],
        digest="pending",
    )
    forged_row = replace(forged_row, digest=sq._digest(forged_row._payload()))
    gate("F3 re-sealed residual witness forgery rejected",
         not forged_row.verifies(interface, arithmetic_parent))
    dropped = replace(certificate, rows=rows[:-1], digest="pending")
    dropped = replace(dropped, digest=sq._digest(dropped._payload()))
    gate("F4 re-sealed omitted square rejected", not dropped.verifies(interface))
    overlap = next(
        (left, right) for left in range(315) for right in range(left + 1, 315)
        if set(sq.descriptor_support(interface, base, descriptors[left]))
        & set(sq.descriptor_support(interface, base, descriptors[right]))
    )
    expect_raise("F5 overlapping root pair refused",
                 lambda: sq.measure_arithmetic_square(interface, *overlap))
    expect_raise("F6 malformed descriptor refused",
                 lambda: sq.apply_descriptor(interface, base, ("1-3", (0, 1, 2))))

    print("== G: source boundary and deterministic seal ==")
    source_path = os.path.join(os.path.dirname(__file__), "..", "apoly",
                               "graded_arithmetic_squares.py")
    with open(source_path, encoding="utf-8") as handle:
        source = handle.read()
    tree = ast.parse(source)
    imports = {
        alias.name for node in ast.walk(tree)
        if isinstance(node, ast.ImportFrom) and node.module == "apoly"
        for alias in node.names
    }
    gate("G1 exact dependency boundary",
         imports == {"combined_rewrite", "graded_combined_rewrite", "phi_m"},
         str(sorted(imports)))
    gate("G2 overlapping/global nonclaims are explicit",
         "Overlapping pairs" in source and "global confluence" in source)
    result = subprocess.run(
        ["/home/ogi/miniforge3/envs/apoly/bin/pyflakes", source_path, __file__],
        check=False, capture_output=True, text=True,
    )
    gate("G3 pyflakes clean", result.returncode == 0,
         result.stdout + result.stderr)
    gate("G4 deterministic table seal",
         sq.verifies_graded_arithmetic_square_table(table)
         and table["digest"]
         == "a6548fc1f5274f057a9e650b35d9d40936860bd3c3b7ec4d5e2bb9742ac71784")

    print(f"PASS: {len(GATES)} gates; square digest {table['digest']}")


if __name__ == "__main__":
    main()
