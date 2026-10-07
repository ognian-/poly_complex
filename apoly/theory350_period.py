"""Coupled retained-period lifts and exact Latin-cut distances.

This module keeps the actual retained C4=0 receiver.  Its sharp theorem is
for a declared one-third attachment / single torus-phase family, not for the
whole rank84 period quotient.  No source retrieval or atlas promotion occurs.
"""
from argparse import ArgumentParser
from copy import deepcopy
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

import theory349_integral as prior
from theory316_services import literal

old = prior.old
ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "Theory350CoupledPeriodInput-v1"
INPUT_SORT = "Theory350CoupledPeriodInput"
OUTPUT_SORT = "Theory350CoupledPeriodConstruction"
MODES = ("coupled-latin-period-lift",)
RETAINED = old.RETAINED
ADJACENT_NEGATIVE_THRESHOLD = Fraction(2, 21)
FAMILY_MAXIMUM = Fraction(19, 216)


def axis_guard(axis):
    if type(axis) is not int or axis not in range(4):
        raise ValueError("literal distinguished signed-flux axis0..3")


def signed_flux(periods, axis):
    return (-1) ** axis * periods[("torus", tuple(a for a in range(4) if a != axis))]


def family_class(cochain, axis):
    """Check all81 attachment phases and all four primitive flux phases."""
    axis_guard(axis)
    old.chain_guard(3, cochain, RETAINED, integral=False)
    periods = prior.periods(cochain)
    phases = {prior.phase(periods[("attachment", vertex)]) for vertex in range(81)}
    if phases not in ({Fraction(1, 3)}, {Fraction(2, 3)}):
        raise ValueError("all81 entered attachment phases must be1/3 or all2/3")
    polarity = 1 if phases == {Fraction(1, 3)} else -1
    if any(prior.phase(signed_flux(periods, j)) for j in range(4) if j != axis):
        raise ValueError("three other actual primitive signed torus phases must be zero")
    parameter = prior.centered(polarity * signed_flux(periods, axis))
    return periods, polarity, parameter


def family_input(parameter=Fraction(1, 6), axis=0, polarity=1):
    """An actual cochain representative, with literal nonzero outgoing defect."""
    axis_guard(axis)
    if type(parameter) not in (int, Fraction) or type(polarity) is not int or polarity not in (-1, 1):
        raise ValueError("exact rational phase parameter and polarity+/-1")
    parameter = prior.centered(parameter)
    cochain = {}
    for point in old.VERTICES:
        flow = polarity * (Fraction(point[axis], 3) + parameter / 27)
        if flow:
            cochain[prior.edge_address(axis, point)] = (-1) ** axis * flow
    old.chain_guard(3, cochain, RETAINED, integral=False)
    return cochain


def coupled_cochain(parameter, axis=0, polarity=1):
    """All four directions participate; these are not parallel-circle shifts."""
    axis_guard(axis)
    if type(parameter) not in (int, Fraction) or not -Fraction(1, 2) <= parameter <= Fraction(1, 2):
        raise ValueError("exact centered phase in[-1/2,1/2]")
    if type(polarity) is not int or polarity not in (-1, 1):
        raise ValueError("literal polarity+/-1")
    parameter = Fraction(parameter)
    output = {}
    for missing in range(4):
        for point in old.VERTICES:
            color = sum(point) % 3
            if color == 0:
                flow = Fraction(1, 12) + parameter / 108
            elif color == 1:
                flow = -Fraction(1, 12) + parameter / 108
            else:
                flow = 5 * parameter / 54 if missing == axis else -parameter / 54
            if flow:
                output[prior.edge_address(missing, point)] = polarity * (-1) ** missing * flow
    return output


def layer_cycle(signs=(1, 1, 1, 1), color=0, offset=0):
    """Actual108-cell integral retained3cycle for one affine color-edge layer."""
    if (type(signs) is not tuple or len(signs) != 4 or
            any(type(s) is not int or s not in (-1, 1) for s in signs) or
            type(color) is not int or color not in range(3) or
            type(offset) is not int or offset not in range(3)):
        raise ValueError("four literal+/- signs and colors/offsets0..2")
    chain = {}
    for axis in range(4):
        for point in old.VERTICES:
            endpoint_color = (sum(s * v for s, v in zip(signs, point)) - offset + int(signs[axis] == -1)) % 3
            if endpoint_color == color:
                chain[prior.edge_address(axis, point)] = signs[axis] * (-1) ** axis
    if len(chain) != 108 or old.boundary(3, chain):
        raise ArithmeticError("literal Latin layer is not a108-cell retained cycle")
    return chain


def negative_set(signs, offset):
    return tuple(vertex for vertex, point in enumerate(old.VERTICES)
                 if (sum(s * v for s, v in zip(signs, point)) - offset) % 3 == 0)


def independence_receipts():
    """All24 affine maximum independent sets; completeness is the written lemma."""
    receipts = []
    # Simultaneously negating signs/offset describes the same set. Fix sign0=+1.
    for tail in product((-1, 1), repeat=3):
        signs = (1,) + tail
        for offset in range(3):
            vertices = negative_set(signs, offset)
            vertex_set = set(vertices)
            if len(vertices) != 27:
                raise ArithmeticError("maximum independent set cardinality")
            for vertex in vertices:
                point = old.VERTICES[vertex]
                for axis in range(4):
                    neighbor = tuple((v + int(j == axis)) % 3 for j, v in enumerate(point))
                    if old.VERTICES.index(neighbor) in vertex_set:
                        raise ArithmeticError("affine negative set contains an adjacent pair")
            cycles = [layer_cycle(signs, c, offset) for c in range(3)]
            receipts.append(dict(signs=signs, offset=offset, negative_vertices=vertices,
                color_cardinalities=[27, 27, 27], layer_cycle_support_sizes=[len(c) for c in cycles],
                literal_layer_cycles=cycles,
                cycle_boundaries=[old.boundary(3, c) for c in cycles],
                retained_coordinates=[old.top_coordinates(c) for c in cycles]))
    if len({r["negative_vertices"] for r in receipts}) != 24:
        raise ArithmeticError("affine independent-set representatives were duplicated")
    return receipts


def compare_classes(input_cochain, output_cochain, root=old.DEFAULT_ROOT):
    old.root_guard(root)
    before, after = prior.periods(input_cochain), prior.periods(output_cochain)
    differences = {label: after[label] - value for label, value in before.items()}
    if any(q.denominator != 1 for q in differences.values()):
        raise ArithmeticError("coupled flow changed an actual primitive period nonintegrally")
    integral = {}
    for label, dual in old.top_dual(root).items():
        value = differences[("attachment", label[1])] if label[0] == "boundary" else differences[label]
        if value:
            integral = prior.add((integral, 1), (dual, int(value)))
    residual = prior.add((output_cochain, 1), (input_cochain, -1), (integral, -1))
    primitive = prior.arithmetic_dual_contraction(3, residual)
    if prior.arithmetic_delta(2, primitive) != residual:
        raise ArithmeticError("literal retained delta2 primitive failed")
    repaired = prior.add((output_cochain, 1), (integral, -1))
    input_defect = prior.arithmetic_delta(3, input_cochain, old.COMPLETED)
    repaired_defect = prior.arithmetic_delta(3, repaired, old.COMPLETED)
    if input_defect != repaired_defect:
        raise ArithmeticError("integral-repaired output lost the literal original attachment defect")
    return dict(input_periods=before, output_periods=after, integral_period_difference=differences,
                integral_period_cochain=integral, coboundary_primitive=primitive,
                literal_coboundary=residual, integral_repaired_cochain=repaired,
                original_attachment_defect=input_defect, repaired_attachment_defect=repaired_defect,
                periods_checked=85, literal_cell_equalities_checked=324)


def lift(cochain, axis=0, root=old.DEFAULT_ROOT):
    input_periods, polarity, parameter = family_class(cochain, axis)
    output = coupled_cochain(parameter, axis, polarity)
    exact_distance = Fraction(1, 12) + abs(parameter) / 108
    if old.inf_norm(output) != exact_distance or not exact_distance <= FAMILY_MAXIMUM < ADJACENT_NEGATIVE_THRESHOLD:
        raise ArithmeticError("sharp family producer norm bound failed")
    comparison = compare_classes(cochain, output, root)
    cycles = [layer_cycle(color=c) for c in range(3)]
    cycle_pairings = [old.evaluate(output, cycle) for cycle in cycles]
    if cycle_pairings != [polarity * (9 + parameter), polarity * (-9 + parameter), polarity * parameter]:
        raise ArithmeticError("literal108-cell primal/dual cycle pairings failed")
    return dict(receiver=RETAINED, retained_four_cells=0, retained_top_rank=84,
        input_cochain=cochain, lifted_cochain=output, distinguished_signed_flux_axis=axis,
        attachment_phase=Fraction(1, 3) if polarity == 1 else Fraction(2, 3),
        polarity=polarity, centered_signed_flux_parameter=parameter, actual_norm=exact_distance,
        exact_unrestricted_family_distance=exact_distance, family_maximum=FAMILY_MAXIMUM,
        actual_layer_cycles=cycles, actual_layer_pairings=cycle_pairings,
        actual_layer_l1_norms=[108, 108, 108], literal_layer_boundaries=[old.boundary(3, z) for z in cycles],
        lower_certificate=dict(adjacent_negative_threshold=ADJACENT_NEGATIVE_THRESHOLD,
            below_threshold_allowed_divergences=[Fraction(-2, 3), Fraction(1, 3)],
            forced_negative_vertex_count=27, maximum_independent_set_size=27,
            independent_set_classification="affine +/- Latin coloring; written order3 rigidity proof",
            each_color_divergence_sums=[-18, 9, 9], each_edge_layer_size=108,
            layer_pairings="Y0=9+S, Y1=-9+S, Y2=S; S=+/-t+integer",
            forced_lower_bound=exact_distance, literal_cycle_bound="max(|9+S|,|-9+S|)/108"),
        class_comparison=comparison, chosen_omitted_root=root,
        uses_coupled_non_circle_curls=True, global_retained_upper_unchanged=prior.UPPER,
        global_retained_lower_unchanged=prior.LOWER, full_rank84_optimum_claimed=False,
        noncanonical_choice=True, natural_section_claimed=False, formal_verification=False,
        automatic_promotions=0)


def candidate_check(candidate, original, axis=0):
    """Exact bounded probe; rejects wrong classes before classifying low-radius data."""
    _, polarity, parameter = family_class(original, axis)
    prior.arithmetic_guard(3, candidate)
    before, after = prior.periods(original), prior.periods(candidate)
    if any((after[label] - before[label]).denominator != 1 for label in before):
        return dict(same_period_class=False, obstruction="actual85period comparison", automatic_promotions=0)
    normalized = {a: polarity * Fraction(q) for a, q in candidate.items()}
    radius = old.inf_norm(normalized)
    receipt = dict(same_period_class=True, norm=radius,
                   exact_family_distance=Fraction(1, 12) + abs(parameter) / 108,
                   below_adjacent_negative_threshold=radius < ADJACENT_NEGATIVE_THRESHOLD,
                   automatic_promotions=0)
    if radius >= ADJACENT_NEGATIVE_THRESHOLD:
        receipt["classification"] = "high-radius candidate; low-radius rigidity not invoked"
        return receipt
    p = prior.periods(normalized)
    divergence = [p[("attachment", v)] for v in range(81)]
    if set(divergence) != {Fraction(-2, 3), Fraction(1, 3)}:
        raise ArithmeticError("exact low-radius divergence alternatives failed")
    negatives = tuple(v for v, b in enumerate(divergence) if b == -Fraction(2, 3))
    descriptions = [(signs, offset) for tail in product((-1, 1), repeat=3)
                    for signs in ((1,) + tail,) for offset in range(3)
                    if negative_set(signs, offset) == negatives]
    if len(negatives) != 27 or len(descriptions) != 1:
        raise ArithmeticError("low-radius candidate contradicts independent-set rigidity")
    signs, offset = descriptions[0]
    cycles = [layer_cycle(signs, c, offset) for c in range(3)]
    values = [old.evaluate(normalized, z) for z in cycles]
    total_flux = sum(signs[j] * signed_flux(p, j) for j in range(4))
    if values != [9 + total_flux, -9 + total_flux, total_flux]:
        raise ArithmeticError("actual affine-layer/flux identity failed")
    if radius < (9 + abs(total_flux)) / 108:
        raise ArithmeticError("exact cochain violated its actual108cell dual certificate")
    receipt.update(classification="maximum independent Latin set", negative_vertices=negatives,
        signs=signs, offset=offset, literal_layer_cycles=cycles, layer_pairings=values,
        total_signed_flux=total_flux, literal_cycle_lower_bound=(9 + abs(total_flux)) / 108)
    return receipt


def fixture(mode=MODES[0]):
    if mode not in MODES:
        raise ValueError("literal350period mode")
    return dict(schema=SCHEMA, mode=mode, receiver=RETAINED, axis=0, root=old.DEFAULT_ROOT,
                cochain=prior.cochain_rows(family_input()))


def receive_packet(packet):
    literal(packet)
    if type(packet) is not dict or set(packet) != {"schema", "mode", "receiver", "axis", "root", "cochain"}:
        raise ValueError("exact350period input fields")
    if packet["schema"] != SCHEMA or packet["mode"] not in MODES or packet["receiver"] != RETAINED:
        raise ValueError("explicit retained350schema/mode; completed casts rejected")
    axis_guard(packet["axis"])
    old.root_guard(packet["root"])
    cochain = prior.decode_cochain(packet["cochain"])
    construction = lift(cochain, packet["axis"], packet["root"])
    return dict(accepted=True, analysis=dict(input=deepcopy(packet), result=dict(output_sort=OUTPUT_SORT,
        mode=packet["mode"], construction=prior.encode(construction))), automatic_promotions=0)


def certificate():
    samples = []
    for parameter in (Fraction(0), Fraction(1, 6), Fraction(-1, 6), Fraction(1, 2), Fraction(7, 31)):
        for axis in range(4):
            result = lift(family_input(parameter, axis), axis)
            check = candidate_check(result["lifted_cochain"], result["input_cochain"], axis)
            samples.append(dict(parameter=parameter, axis=axis, construction=result,
                                independent_low_radius_candidate_probe=check))
    return dict(theory=350, schema="Theory350CoupledPeriodEvidence-v1", automatic_promotions=0,
        dependencies={p: sha256((ROOT / p).read_bytes()).hexdigest() for p in
                      ("apoly/theory349_integral.py", "apoly/theory348_integral.py", "theory349-integral.md")},
        discovery_origin="receiver-local coupled curl/Latin coloring attack; no source imports",
        sharp_family_samples=samples, maximum_independent_set_and_literal_cycle_receipts=independence_receipts(),
        prior_restricted_hostile_distance=prior.UPPER, new_unrestricted_hostile_distance=Fraction(55, 648),
        old_global_bounds_retained=[prior.LOWER, prior.UPPER], full_rank84_covering_radius_open=True,
        successor="arbitrary attachment phases and simultaneous four fluxes; cut/flow mixed-integer geometry",
        native_fixture_roundtrip=receive_packet(fixture()))


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--certificate", action="store_true")
    parser.add_argument("--output")
    arguments = parser.parse_args()
    result = prior.encode(certificate() if arguments.certificate else receive_packet(fixture()))
    serialized = json.dumps(result, sort_keys=True, indent=2) + "\n"
    if arguments.output:
        Path(arguments.output).write_text(serialized)
    else:
        print(serialized)
