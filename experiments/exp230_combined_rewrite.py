"""Experiment 230 — typed arithmetic/homological rewrite composition.

Sections:
  A  scope correction and frozen torus interface
  B  degree-one projection and Poincare-dual transport
  C  complete one-move arithmetic census and guarded inverses
  D  public combined steps and mixed commuting squares
  E  explicit quotient witnesses and four residual components
  F  fail-closed anti-forgery controls
  G  source boundaries, static checks, and deterministic seal
"""

import ast
from dataclasses import replace
import os
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import combined_rewrite as cr
from apoly import homology_labels as hl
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
    except (cr.CombinedRewriteError, pm.PhiMError,
            hr.HomologyRewriteError, hl.HomologyLabelError) as exc:
        gate(label, True, str(exc)[:90])
        return
    raise AssertionError(f"GATE FAILED: {label} did not raise")


def main():
    interface = cr.torus_combined_interface()
    base = cr.combined_base_carrier(interface)
    certificate = cr.certify_combined_rewrite()
    table = cr.combined_rewrite_table()

    print("== A: scope correction and the frozen interface ==")
    gate("A1 torus interface replays",
         interface.verifies()
         and interface.fixture.name == "grid torus T^2 (3x3)"
         and interface.homology.betti == (1, 2, 1))
    gate("A2 Work-2-4 primitive family is reused",
         len(hr.boundary_masks(interface.fixture)) == 18
         and len(interface.fixture.edges) == 27
         and len(interface.canonical_masks) == 4,
         "18 face pushes / 27 edges / four named H1 representatives")
    gate("A3 combined certificate independently replays",
         certificate.verifies(interface))
    gate("A4 closed labelled torus base",
         base.closed and len(base.vertices) == 9
         and len(base.face_tuple) == 18
         and base.algebra.payload(base.phi_m()) == (1, 0, 0, 1),
         "Phi(base)=1+alpha*beta, so its H1 projection is zero")

    print("== B: H1 projection and explicit PD transport ==")
    payloads = {
        "0": (0, 0, 0, 0), "1": (1, 0, 0, 0),
        "beta": (0, 1, 0, 0), "alpha": (0, 0, 1, 0),
        "top": (0, 0, 0, 1), "alpha+beta": (0, 1, 1, 0),
    }
    expected = {
        "0": (0, 0), "1": (0, 0), "beta": (1, 0),
        "alpha": (0, 1), "top": (0, 0), "alpha+beta": (1, 1),
    }
    gate("B1 degree typing discards H0 and H2 only",
         all(cr.h1_coordinates(interface, payloads[name]) == coordinates
             for name, coordinates in expected.items()))
    pd_classes = {
        name: hr.class_coordinates(
            interface.fixture, interface.dual_cocycles,
            cr.pd_h1_mask(interface, payload),
        )
        for name, payload in payloads.items()
    }
    gate("B2 crossed Poincare duality realizes named classes",
         pd_classes == expected, str(pd_classes))
    gate("B3 the four residuals are all represented",
         {cr.residual_coordinates(interface, base, mask)
          for _, mask in interface.canonical_masks} == set(cr.RESIDUALS))

    print("== C: complete arithmetic one-move star ==")
    pairs = certificate.arithmetic_pairs
    gate("C1 exact forward move census",
         certificate.forward_kind_counts == (("1-3", 288), ("2-2", 27))
         and len(pairs) == 315,
         "18 supports x 16 labels plus all 27 guarded flips")
    gate("C2 exact inverse census",
         certificate.reverse_kind_counts == (("2-2", 27), ("3-1", 288))
         and all(pair.verifies(interface, base) for pair in pairs))
    gate("C3 every full torus-ring defect occurs",
         len(certificate.full_defect_histogram) == 16
         and sum(count for _, count in certificate.full_defect_histogram) == 315)
    gate("C4 every projected H1 defect occurs",
         certificate.h1_defect_histogram
         == (((0, 0), 155), ((0, 1), 51), ((1, 0), 35), ((1, 1), 74)))
    gate("C5 all arithmetic endpoints are distinct",
         certificate.distinct_carriers == 316,
         "one base plus 315 endpoint carriers")

    print("== D: public combined steps and mixed peaks ==")
    samples = {}
    for pair in pairs:
        coordinates = cr.h1_coordinates(interface, pair.forward.defect)
        samples.setdefault(coordinates, pair)
    gate("D1 one witness move for every projected defect",
         set(samples) == set(cr.RESIDUALS))
    checked = 0
    for residual in cr.RESIDUALS:
        for coordinates in cr.RESIDUALS:
            pair = samples[coordinates]
            move = pair.forward
            phi_before = cr.h1_coordinates(
                interface, base.algebra.payload(base.phi_m())
            )
            start = interface.canonical_mask(cr._xor2(residual, phi_before))
            pushed = cr.apply_face_push(interface, base, start, checked % 18)
            push_then_move = cr.apply_arithmetic_move(
                interface, pushed.carrier_after, pushed.end_mask, move
            )
            moved = cr.apply_arithmetic_move(interface, base, start, move)
            move_then_push = cr.apply_face_push(
                interface, moved.carrier_after, moved.end_mask, checked % 18
            )
            if (not pushed.verifies(interface) or not moved.verifies(interface)
                    or push_then_move.end_mask != move_then_push.end_mask
                    or push_then_move.residual != residual
                    or move_then_push.residual != residual):
                raise AssertionError("a sampled mixed square failed")
            checked += 1
    gate("D2 public one-step certificates form commuting squares",
         checked == 16, "all residual x projected-defect samples")
    gate("D3 every homological peak joins",
         certificate.homology_peak_count == 612
         and certificate.homology_peak_joined == 612)
    gate("D4 every mixed peak joins exactly",
         certificate.mixed_peak_count == 45360
         and certificate.mixed_peak_joined == 45360,
         "630 oriented arithmetic moves x 4 residuals x 18 faces")

    print("== E: explicit transport witnesses and quotient components ==")
    witnesses = certificate.transport_witnesses
    gate("E1 one explicit witness per oriented move and residual",
         len(witnesses) == 2520
         and len({(w.move_index, w.direction, w.residual) for w in witnesses})
         == 2520)
    gate("E2 every boundary normalization replays directly",
         all(w.normalization.verifies(interface.fixture) for w in witnesses))
    gate("E3 nontrivial and identity normalizations both occur",
         certificate.nontrivial_normalizations == 1280
         and sum(not w.normalization.faces for w in witnesses) == 1240)
    gate("E4 finite quotient has exactly the four residual components",
         certificate.quotient_nodes == 1264
         and certificate.quotient_edges == 1260
         and certificate.quotient_components == 4
         and certificate.quotient_component_sizes == (316, 316, 316, 316))
    gate("E5 each component label is invariant",
         all(w.residual == cr.residual_coordinates(
             interface, cr._move_after(
                 interface.algebra,
                 pairs[w.move_index].forward if w.direction == "forward"
                 else pairs[w.move_index].reverse,
             ), w.transported_mask)
             for w in witnesses))

    print("== F: fail-closed anti-forgery controls ==")
    honest_step = cr.apply_arithmetic_move(
        interface, base, interface.canonical_mask((0, 0)), pairs[0].forward
    )
    tampered_step = replace(honest_step, digest="0" * 64)
    gate("F1 step digest tamper rejected",
         tampered_step != honest_step and not tampered_step.verifies(interface))
    resealed_step = replace(honest_step, end_mask=honest_step.end_mask ^ 1,
                            digest="pending")
    resealed_step = replace(
        resealed_step, digest=cr._digest(resealed_step._payload())
    )
    gate("F2 re-sealed semantic step forgery rejected",
         resealed_step != honest_step and not resealed_step.verifies(interface))
    honest_witness = next(w for w in witnesses if w.normalization.faces)
    forged_witness = replace(
        honest_witness, target_mask=honest_witness.target_mask ^ 1,
        digest="pending",
    )
    forged_witness = replace(
        forged_witness, digest=cr._digest(forged_witness._payload())
    )
    gate("F3 re-sealed target forgery rejected",
         forged_witness != honest_witness
         and not forged_witness.verifies(interface, pairs))
    bad_forward = replace(pairs[0].forward, digest="0" * 64)
    bad_pair = replace(pairs[0], forward=bad_forward)
    gate("F4 nested arithmetic-certificate tamper rejected",
         bad_pair != pairs[0] and not bad_pair.verifies(interface, base))
    forged_table = dict(table)
    forged_table["quotient_components"] = 3
    forged_table["digest"] = cr._digest(
        tuple(sorted((key, value) for key, value in forged_table.items()
                     if key != "digest"))
    )
    gate("F5 re-sealed summary forgery rejected",
         forged_table != table and not cr.verifies_combined_rewrite_table(forged_table))
    omitted_witness = next(
        row for row in certificate.transport_witnesses
        if not row.normalization.faces
    )
    dropped_witnesses = tuple(
        witness for witness in certificate.transport_witnesses
        if witness is not omitted_witness
    )
    dropped_certificate = replace(
        certificate, transport_witnesses=dropped_witnesses, digest="pending"
    )
    dropped_certificate = replace(
        dropped_certificate,
        digest=cr._digest(dropped_certificate._payload()),
    )
    gate("F5b re-sealed omitted-witness forgery rejected",
         len(dropped_witnesses) == 2519
         and not dropped_certificate.verifies(interface))
    noncycle = 1
    assert not hr.chain_is_cycle(interface.fixture, noncycle)
    expect_raise("F6 non-cycle combined state refused",
                 lambda: cr.apply_face_push(interface, base, noncycle, 0))
    expect_raise("F7 unknown ambient face refused",
                 lambda: cr.apply_face_push(interface, base, 0, 99))
    rp_algebra = pm.rp2_label_algebra()
    foreign = pm.CupCarrier(
        rp_algebra, "foreign", base.vertices, base.face_tuple,
        tuple((vertex, (0, 0, 0)) for vertex in base.vertices), True,
    )
    expect_raise("F8 foreign coefficient algebra refused",
                 lambda: cr.residual_coordinates(interface, foreign, 0))

    print("== G: source boundary and deterministic seal ==")
    source_path = os.path.join(os.path.dirname(__file__), "..", "apoly",
                               "combined_rewrite.py")
    with open(source_path, encoding="utf-8") as handle:
        tree = ast.parse(handle.read())
    imported = {
        alias.name
        for node in ast.walk(tree) if isinstance(node, ast.ImportFrom)
        and node.module == "apoly" for alias in node.names
    }
    gate("G1 dependency boundary is exact",
         imported == {"homology_labels", "homology_rewrite", "phi_m"},
         str(sorted(imported)))
    result = subprocess.run(
        ["/home/ogi/miniforge3/envs/apoly/bin/pyflakes", source_path, __file__],
        check=False, capture_output=True, text=True,
    )
    gate("G2 pyflakes clean", result.returncode == 0, result.stdout + result.stderr)
    gate("G3 deterministic table seal",
         cr.verifies_combined_rewrite_table(table)
         and table["digest"]
         == "847deed9f50bdc0f697bbacda04f2dc4ef42b4a9d3cfe0b206763d0cef5fb304")

    print(f"PASS: {len(GATES)} gates; combined rewrite digest {table['digest']}")


if __name__ == "__main__":
    main()
