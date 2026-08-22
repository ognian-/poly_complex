"""Experiment 231 — full graded surface-chain combined rewrite interface.

Sections:
  A  graded torus interface and complete PD table
  B  factorwise homological rewrite systems
  C  full arithmetic defect transport and public steps
  D  explicit three-degree normalization witnesses
  E  sixteen-class quotient and all degree-correct peaks
  F  fail-closed anti-forgery controls
  G  dependency boundary, static checks, and deterministic seal
"""

import ast
from dataclasses import replace
import os
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import combined_rewrite as cr
from apoly import graded_combined_rewrite as gr
from apoly import homology_rewrite as hr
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
    except (gr.GradedCombinedError, cr.CombinedRewriteError,
            hr.HomologyRewriteError, pm.PhiMError) as exc:
        gate(label, True, str(exc)[:100])
        return
    raise AssertionError(f"GATE FAILED: {label} did not raise")


def main():
    interface = gr.graded_interface()
    parent = cr.certify_combined_rewrite()
    base = cr.combined_base_carrier(interface.parent)
    certificate = gr.certify_graded_combined()
    table = gr.graded_combined_table()

    print("== A: graded interface and complete Poincare duality ==")
    gate("A1 graded torus interface replays",
         interface.verifies()
         and len(interface.zero_boundary_masks) == 27
         and len(interface.one_boundary_masks) == 18)
    gate("A2 degree-correct primitive rule profile",
         table["homological_rule_counts_by_degree"] == (27, 18, 0))
    gate("A3 all sixteen canonical classes replay",
         all(gr.graded_class_coordinates(
             interface, gr.canonical_cycle(interface, coordinates)
         ) == coordinates for coordinates in gr.FULL_RESIDUALS))
    gate("A4 the complete PD table realizes all sixteen classes",
         all(gr.graded_class_coordinates(
             interface, gr.pd_transport_cycle(interface, payload)
         ) == payload for payload in gr.FULL_RESIDUALS))
    unit = gr.pd_transport_cycle(interface, (1, 0, 0, 0))
    top = gr.pd_transport_cycle(interface, (0, 0, 0, 1))
    gate("A5 endpoint degrees are typed",
         unit.c2_mask == interface.fundamental_mask
         and unit.c1_mask == unit.c0_mask == 0
         and top.c0_mask == interface.point_mask
         and top.c2_mask == top.c1_mask == 0,
         "PD(1)=[T2], PD(alpha*beta)=[pt]")

    print("== B: factorwise homological rewrite systems ==")
    zero = certificate.zero_profile
    gate("B1 full zero-chain state space enumerated",
         zero[:4] == (512, 27, 13824, 13824))
    gate("B2 every zero-chain peak joins",
         zero[4:6] == (179712, 179712))
    gate("B3 zero-chain components are exactly H0",
         zero[6:9] == (2, (256, 256), (0, 1)))
    gate("B4 two-cycle factor has no primitive move",
         certificate.two_state_count == 2
         and certificate.two_rule_count == 0
         and certificate.two_component_sizes == (1, 1))
    gate("B5 factorized full state and component counts",
         certificate.factor_state_counts == (2, 524288, 512)
         and certificate.factor_component_counts == (2, 4, 2)
         and certificate.factor_component_sizes == (1, 131072, 256)
         and certificate.full_cycle_state_count == 536870912
         and certificate.full_residual_count == 16)
    sample = gr.canonical_cycle(interface, (1, 1, 0, 1))
    zero_step = gr.apply_homological_move(interface, base, sample, 0, 0)
    one_step = gr.apply_homological_move(interface, base, sample, 1, 0)
    gate("B6 public degree-zero and degree-one steps replay",
         zero_step.verifies(interface) and one_step.verifies(interface)
         and zero_step.residual == one_step.residual)
    expect_raise("B7 degree-two primitive move explicitly refused",
                 lambda: gr.apply_homological_move(interface, base, sample, 2, 0))

    print("== C: full arithmetic defect transport ==")
    gate("C1 predecessor certificate is pinned",
         certificate.parent_digest == parent.digest
         == "847deed9f50bdc0f697bbacda04f2dc4ef42b4a9d3cfe0b206763d0cef5fb304")
    full_defects = {tuple(pair.forward.defect) for pair in parent.arithmetic_pairs}
    gate("C2 every full torus-ring defect occurs",
         full_defects == set(gr.FULL_RESIDUALS))
    gate("C3 every defect transports to its complete PD class",
         all(gr.graded_class_coordinates(
             interface, gr.pd_transport_cycle(interface, defect)
         ) == defect for defect in full_defects))
    samples = {}
    for pair in parent.arithmetic_pairs:
        samples.setdefault(tuple(pair.forward.defect), pair.forward)
    checked = 0
    phi_base = tuple(base.algebra.payload(base.phi_m()))
    for residual in gr.FULL_RESIDUALS:
        move = samples[residual]
        start = gr.canonical_cycle(interface, gr._xor4(residual, phi_base))
        step = gr.apply_arithmetic_move(interface, base, start, move)
        if not step.verifies(interface) or step.residual != residual:
            raise AssertionError("a public full-defect arithmetic step failed")
        checked += 1
    gate("C4 public arithmetic steps cover all full defects", checked == 16)

    print("== D: explicit normalization in every degree ==")
    witnesses = certificate.witnesses
    gate("D1 one witness per oriented move and residual",
         len(witnesses) == 10080
         and len({(w.move_index, w.direction, w.residual) for w in witnesses})
         == 10080)
    gate("D2 every zero-boundary witness replays",
         all(w.zero_witness.verifies(interface) for w in witnesses))
    gate("D3 every face-boundary witness replays",
         all(w.one_witness.verifies(interface.parent.fixture) for w in witnesses))
    gate("D4 exact nontrivial normalization counts",
         certificate.nontrivial_zero_normalizations == 4928
         and certificate.nontrivial_one_normalizations == 5120
         and certificate.nontrivial_two_normalizations == 0)
    gate("D5 degree two normalizes by equality only",
         all(w.transported.c2_mask == w.target.c2_mask for w in witnesses))

    print("== E: sixteen quotient classes and every peak ==")
    gate("E1 quotient dimensions",
         certificate.quotient_nodes == 5056
         and certificate.quotient_edges == 5040)
    gate("E2 exactly sixteen residual components",
         certificate.quotient_components == 16
         and certificate.quotient_component_sizes == (316,) * 16)
    gate("E3 every homological peak joins",
         certificate.homology_peak_count == 15840
         and certificate.homology_peak_joined == 15840)
    gate("E4 homological peak types are complete",
         certificate.homology_peak_types
         == (((0, 0), 5616), ((0, 1), 7776), ((1, 1), 2448)))
    gate("E5 every arithmetic/homological peak joins",
         certificate.mixed_peak_count == 453600
         and certificate.mixed_peak_joined == 453600,
         "630 oriented moves x 16 residuals x 45 rules")

    print("== F: fail-closed anti-forgery controls ==")
    honest_step = gr.apply_arithmetic_move(
        interface, base, gr.canonical_cycle(interface, phi_base),
        parent.arithmetic_pairs[0].forward,
    )
    tampered_step = replace(honest_step, digest="0" * 64)
    gate("F1 step seal tamper rejected",
         tampered_step != honest_step and not tampered_step.verifies(interface))
    resealed_step = replace(
        honest_step,
        end=replace(honest_step.end, c0_mask=honest_step.end.c0_mask ^ 1),
        digest="pending",
    )
    resealed_step = replace(
        resealed_step, digest=gr._digest(resealed_step._payload())
    )
    gate("F2 re-sealed wrong-degree transport rejected",
         resealed_step != honest_step and not resealed_step.verifies(interface))
    honest_witness = next(w for w in witnesses if w.zero_witness.edges)
    bad_zero = replace(
        honest_witness.zero_witness,
        end_mask=honest_witness.zero_witness.end_mask ^ 1,
    )
    forged_witness = replace(
        honest_witness, zero_witness=bad_zero, digest="pending"
    )
    forged_witness = replace(
        forged_witness, digest=gr._digest(forged_witness._payload())
    )
    gate("F3 re-sealed zero-boundary forgery rejected",
         forged_witness != honest_witness
         and not forged_witness.verifies(interface, parent))
    omitted = witnesses[0]
    dropped = tuple(w for w in witnesses if w is not omitted)
    forged_certificate = replace(
        certificate, witnesses=dropped, digest="pending"
    )
    forged_certificate = replace(
        forged_certificate, digest=gr._digest(forged_certificate._payload())
    )
    gate("F4 re-sealed omitted witness rejected",
         len(dropped) == 10079
         and not forged_certificate.verifies(interface))
    forged_table = dict(table)
    forged_table["quotient_components"] = 15
    forged_table["digest"] = gr._digest(tuple(sorted(
        (key, value) for key, value in forged_table.items() if key != "digest"
    )))
    gate("F5 re-sealed summary forgery rejected",
         forged_table != table
         and not gr.verifies_graded_combined_table(forged_table))
    invalid_two = gr.GradedCycle(1, 0, 0)
    gate("F6 noncycle two-chain rejected",
         not gr.graded_cycle_is_valid(interface, invalid_two))
    expect_raise("F7 malformed residual refused",
                 lambda: gr.canonical_cycle(interface, (0, 0, 0)))
    expect_raise("F8 unknown zero-chain rule refused",
                 lambda: gr.apply_homological_move(interface, base, sample, 0, 99))

    print("== G: source boundary and deterministic seal ==")
    source_path = os.path.join(os.path.dirname(__file__), "..", "apoly",
                               "graded_combined_rewrite.py")
    with open(source_path, encoding="utf-8") as handle:
        source = handle.read()
    tree = ast.parse(source)
    imports = {
        alias.name
        for node in ast.walk(tree) if isinstance(node, ast.ImportFrom)
        and node.module == "apoly" for alias in node.names
    }
    gate("G1 exact dependency boundary",
         imports == {"combined_rewrite", "homology_labels",
                     "homology_rewrite", "phi_m"}, str(sorted(imports)))
    gate("G2 arithmetic/arithmetic nonclaim is explicit",
         "Arithmetic/arithmetic peaks remain outside" in source)
    result = subprocess.run(
        ["/home/ogi/miniforge3/envs/apoly/bin/pyflakes", source_path, __file__],
        check=False, capture_output=True, text=True,
    )
    gate("G3 pyflakes clean", result.returncode == 0,
         result.stdout + result.stderr)
    gate("G4 deterministic table seal",
         gr.verifies_graded_combined_table(table)
         and table["digest"]
         == "c58f6e3727e207afbb1b73f344a0e3468bddab131d75abd17cc1ac8305f6c694")

    print(f"PASS: {len(GATES)} gates; graded digest {table['digest']}")


if __name__ == "__main__":
    main()
