"""Exact retained top-period lifts; no atlas mutation or promotions.

The dual H(4,3) graph is only a signed readdressing of the existing 324
three-cells.  No degree-four cell is inserted into the retained receiver.
"""
from argparse import ArgumentParser
from copy import deepcopy
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import re

import theory348_integral as old
from theory316_services import literal as literal_envelope

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "Theory349IntegralReceiverInput-v1"
INPUT_SORT = "Theory349IntegralReceiverInput"
OUTPUT_SORT = "Theory349IntegralReceiverConstruction"
RETAINED = old.RETAINED
MODES = ("retained-top-period-lift", "sharp-radial-period-class")
UPPER = Fraction(55, 162)
LOWER = Fraction(10, 81)
add = old.add


def integer_text(value):
    """Exact decimal serialization without Python's digit cap on arithmetic outputs."""
    if not value:
        return "0"
    sign, magnitude = ("-", -value) if value < 0 else ("", value)
    chunks = []
    while magnitude:
        magnitude, remainder = divmod(magnitude, 10 ** 9)
        chunks.append(remainder)
    return sign + str(chunks[-1]) + "".join(f"{chunk:09d}" for chunk in reversed(chunks[:-1]))


def encode(value):
    if isinstance(value, Fraction):
        numerator, denominator = integer_text(value.numerator), integer_text(value.denominator)
        return numerator if value.denominator == 1 else numerator + "/" + denominator
    if isinstance(value, dict):
        if any(type(key) is not str for key in value):
            return [[encode(list(key)) if isinstance(key, tuple) else key, encode(item)]
                    for key, item in sorted(value.items())]
        return {key: encode(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [encode(item) for item in value]
    return value


def arithmetic_guard(degree, cochain, receiver=RETAINED):
    """Validate derived exact cochains; the256-bit bound applies only at ingress."""
    old.degree_guard(degree, receiver)
    if type(cochain) is not dict:
        raise ValueError("sparse addressed exact arithmetic cochain")
    for address, coefficient in cochain.items():
        if type(address) is not int or not 0 <= address < old.CELL_COUNTS[degree]:
            raise ValueError("literal derived cell address")
        if type(coefficient) not in (int, Fraction) or not coefficient:
            raise ValueError("nonzero exact derived rational coefficients; no bool/float")


def arithmetic_delta(degree, cochain, receiver=RETAINED):
    arithmetic_guard(degree, cochain, receiver)
    if degree == (3 if receiver == RETAINED else 4):
        return {}
    return {address: value for address, column in enumerate(old.boundary_columns(degree + 1, receiver))
            if (value := old.evaluate(cochain, column))}


def arithmetic_dual_contraction(degree, cochain):
    arithmetic_guard(degree, cochain)
    if degree == 0:
        raise ValueError("positive derived dual-contraction input degree")
    return {address: value for address in range(old.CELL_COUNTS[degree - 1])
            if (value := old.evaluate(cochain, old.contraction(degree - 1, {address: 1}, RETAINED)))}


def phase(q):
    q = Fraction(q)
    return q - q.numerator // q.denominator


def centered(q):
    return phase(Fraction(q) + Fraction(1, 2)) - Fraction(1, 2)


def edge_address(axis, point):
    """Edge point-e_axis -> point has coefficient (-1)^axis times cell value."""
    if type(axis) is not int or axis not in range(4):
        raise ValueError("literal missing axis0..3")
    return old.cell_address(tuple(point), tuple(a for a in range(4) if a != axis))


def circles(axis):
    """All27 actual directed length-three circles in this axis."""
    for others in product(range(3), repeat=3):
        points = []
        for value in range(3):
            point, iterator = [], iter(others)
            for a in range(4):
                point.append(value if a == axis else next(iterator))
            points.append(tuple(point))
        yield tuple(edge_address(axis, point) for point in points)


def union(intervals):
    intervals = sorted((Fraction(a), Fraction(b)) for a, b in intervals if a <= b)
    result = []
    for lo, hi in intervals:
        if result and lo <= result[-1][1]:
            result[-1] = (result[-1][0], max(hi, result[-1][1]))
        else:
            result.append((lo, hi))
    return result


def circle_interval(lo, hi):
    lo, hi = Fraction(lo), Fraction(hi)
    if hi < lo:
        return []
    if hi - lo >= 1:
        return [(Fraction(0), Fraction(1))]
    start = phase(lo)
    end = start + hi - lo
    if end < 1:
        result = [(start, end)]
        if start == 0:
            result.append((Fraction(1), Fraction(1)))
        return union(result)
    return union([(start, Fraction(1)), (Fraction(0), end - 1)])


def intersection(left, right):
    return union((max(a, c), min(b, d)) for a, b in left for c, d in right
                 if max(a, c) <= min(b, d))


def minkowski(left, right):
    return union(interval for a, b in left for c, d in right
                 for interval in circle_interval(a + c, b + d))


def feasible_shifts(values, radius=UPPER):
    if len(values) != 3:
        raise ValueError("three actual edges per native coordinate circle")
    feasible = [(Fraction(0), Fraction(1))]
    for value in values:
        feasible = intersection(feasible, circle_interval(-radius - value, radius - value))
    return feasible


def measure(intervals):
    return sum((hi - lo for lo, hi in union(intervals)), Fraction(0))


def choose_zero_sum(shifts):
    """Exact interval addition/backtracking, with actual centers returned."""
    levels = [[(Fraction(0), Fraction(0)), (Fraction(1), Fraction(1))]]
    for possible in shifts:
        levels.append(minkowski(levels[-1], possible))
    if not any(lo <= 0 <= hi for lo, hi in levels[-1]):
        raise ArithmeticError("circle sumset did not contain the required zero period")
    chosen, target = [], Fraction(0)
    for index in range(len(shifts) - 1, -1, -1):
        found = None
        for a, b in levels[index]:
            for c, d in shifts[index]:
                for winding in (-1, 0, 1, 2):
                    total = target + winding
                    lo, hi = max(a, total - d), min(b, total - c)
                    if lo <= hi:
                        previous = lo
                        found = previous, total - previous
                        break
                if found:
                    break
            if found:
                break
        if found is None:
            raise ArithmeticError("exact sumset witness reconstruction failed")
        target, value = found
        chosen.append(value)
    chosen.reverse()
    if sum(chosen, Fraction(0)).denominator != 1:
        raise ArithmeticError("circle shifts changed a torus period nonintegrally")
    return chosen, levels


def periods(cochain):
    arithmetic_guard(3, cochain)
    result = {("attachment", v): old.evaluate(cochain, old.boundary(4, {v: 1}, old.COMPLETED))
              for v in range(81)}
    result.update({("torus", axes): old.evaluate(cochain, old.coordinate_inclusion(3, {axes: 1}))
                   for axes in old.AXIS_SETS[3]})
    return result


def simple_lift(cochain):
    """Alternate proof route: individual shortest arcs plus uniform flux repair."""
    old.chain_guard(3, cochain, RETAINED, integral=False)
    output, receipts = {}, []
    for axis in range(4):
        axis_circles = list(circles(axis))
        values = [tuple(Fraction((-1) ** axis * cochain.get(a, 0)) for a in circle)
                  for circle in axis_circles]
        centers = []
        for triple in values:
            points = sorted(phase(value) for value in triple)
            gaps = [(points[(i + 1) % 3] + int(i == 2) - points[i], i) for i in range(3)]
            _, index = max(gaps)
            start, end = points[(index + 1) % 3], points[index] + int(index != 2)
            centers.append(-(start + end) / 2)
        repair = centered(-sum(centers, Fraction(0))) / 27
        if abs(repair) > Fraction(1, 54):
            raise ArithmeticError("simple flux repair exceeds its bound")
        for circle, triple, center in zip(axis_circles, values, centers):
            for address, value in zip(circle, triple):
                result = centered(value + center + repair)
                if abs(result) > Fraction(19, 54):
                    raise ArithmeticError("shortest-arc alternate lift exceeds bound")
                if result:
                    output[address] = (-1) ** axis * result
        receipts.append(dict(axis=axis, circle_centers=centers, common_repair=repair,
                             total_shift=sum(centers, Fraction(0)) + 27 * repair))
    before, after = periods(cochain), periods(output)
    differences = {label: after[label] - value for label, value in before.items()}
    if any(value.denominator != 1 for value in differences.values()):
        raise ArithmeticError("simple alternate lift changed a period nonintegrally")
    return dict(receiver=RETAINED, input_cochain=cochain, lifted_cochain=output,
                norm=old.inf_norm(output), universal_bound=Fraction(19, 54),
                axis_receipts=receipts, integral_period_difference=differences,
                noncanonical_choice=True, automatic_promotions=0)


def lift(cochain, root=old.DEFAULT_ROOT):
    old.chain_guard(3, cochain, RETAINED, integral=False)
    old.root_guard(root)
    output, axis_receipts, integer_difference = {}, [], {}
    for axis in range(4):
        axis_circles = list(circles(axis))
        signed_values = [tuple(Fraction((-1) ** axis * cochain.get(a, 0)) for a in addresses)
                         for addresses in axis_circles]
        feasible = [feasible_shifts(values) for values in signed_values]
        if any(measure(possible) < Fraction(1, 27) for possible in feasible):
            raise ArithmeticError("native circle feasible-set measure bound failed")
        chosen, levels = choose_zero_sum(feasible)
        witnesses = []
        for addresses, values, shift, possible in zip(axis_circles, signed_values, chosen, feasible):
            edge_integers = []
            for address, value in zip(addresses, values):
                result = centered(value + shift)
                if abs(result) > UPPER:
                    raise ArithmeticError("circle representative exceeds proved bound")
                if result:
                    output[address] = (-1) ** axis * result
                correction = result - value - shift
                if correction.denominator != 1:
                    raise ArithmeticError("cell rounding was nonintegral")
                if correction:
                    integer_difference[address] = int((-1) ** axis * correction)
                edge_integers.append(int(correction))
            witnesses.append(dict(addresses=addresses, signed_input=values, feasible=possible,
                                  common_shift=shift, integer_edge_corrections=edge_integers))
        axis_receipts.append(dict(axis=axis, circles=witnesses, shift_sum=sum(chosen, Fraction(0)),
                                  final_sumset=levels[-1], all_sumsets=levels))
    input_periods, output_periods = periods(cochain), periods(output)
    period_difference = {label: output_periods[label] - value for label, value in input_periods.items()}
    if any(value.denominator != 1 for value in period_difference.values()):
        raise ArithmeticError("native integral top period guard failed")
    # Produce an actual integral-period representative and an exact coboundary primitive.
    integral_period_cochain = {}
    for label, dual in old.top_dual(root).items():
        value = period_difference[("attachment", label[1])] if label[0] == "boundary" else period_difference[label]
        if value:
            integral_period_cochain = add((integral_period_cochain, 1), (dual, int(value)))
    residual = add((output, 1), (cochain, -1), (integral_period_cochain, -1))
    primitive = arithmetic_dual_contraction(3, residual)
    if arithmetic_delta(2, primitive) != residual:
        raise ArithmeticError("retained exact coboundary primitive failed")
    return dict(receiver=RETAINED, input_cochain=cochain, lifted_cochain=output,
                actual_norm=old.inf_norm(output), universal_bound=UPPER,
                input_periods=input_periods, output_periods=output_periods,
                integral_period_difference=period_difference,
                integral_period_cochain=integral_period_cochain,
                coboundary_primitive=primitive, literal_coboundary=residual,
                integer_cell_corrections=integer_difference, axis_receipts=axis_receipts,
                chosen_omitted_root=root,
                retained_four_cells=0, sharp_unrestricted_norm_claimed=False,
                noncanonical_choice=True, natural_section_claimed=False,
                automatic_promotions=0, formal_verification=False)


def radial_class(root=0):
    old.root_guard(root)
    root_point = old.VERTICES[root]
    coefficients = {1: Fraction(10, 81), 2: Fraction(1, 54),
                    3: Fraction(1, 162), 4: Fraction(1, 324)}
    def distance(point):
        return sum(a != b for a, b in zip(point, root_point))
    cochain = {}
    for axis in range(4):
        for point in old.VERTICES:
            previous = tuple((value - int(a == axis)) % 3 for a, value in enumerate(point))
            before, after = distance(previous), distance(point)
            flow = coefficients[before] if before > after else -coefficients[after] if before < after else 0
            if flow:
                cochain[edge_address(axis, point)] = (-1) ** axis * flow
    actual_periods = periods(cochain)
    expected = {("attachment", v): Fraction(1, 81) - int(v == root) for v in range(81)}
    if any(actual_periods[label] != value for label, value in expected.items()):
        raise ArithmeticError("radial vertex period certificate failed")
    if old.inf_norm(cochain) != LOWER:
        raise ArithmeticError("sharp radial lift does not attain lower bound")
    return dict(root=root, root_vertex=root_point, cochain=cochain, periods=actual_periods,
                hamming_layers=[1, 8, 24, 32, 16], layer_cut_edges=[8, 48, 96, 64],
                inward_layer_coefficients=coefficients, exact_distance=LOWER,
                lower_certificate=dict(all_attachment_period_phases=Fraction(1, 81),
                    sum_actual_attachment_periods=0, integer_shift_sum=-1,
                    forced_negative_period_at_most=Fraction(-80, 81),
                    every_attachment_cycle_l1=8, implication="every lift has norm>=10/81"),
                exact_universal_norm_claimed=False, automatic_promotions=0)


def restricted_sharp_class():
    """Sharp only if adjustments use the108 circle circulations and integers."""
    cochain = {}
    for circle in circles(0):
        for value, address in enumerate(circle):
            cochain[address] = Fraction(value, 3) + Fraction(1, 162)
    result = lift(cochain)
    if result["actual_norm"] != UPPER:
        raise ArithmeticError("restricted sharp family did not attain its exact upper bound")
    return dict(cochain=cochain, construction=result, restricted_exact_distance=UPPER,
                feasible_centers_at_radius_one_third="-1/162 + k/3 modulo1",
                sum_centers_at_radius_one_third="-1/6 + k/3 modulo1; zero impossible",
                necessary_extra_radius=Fraction(1, 162),
                admissible_restricted_changes="integer cells and differences of parallel circle circulations",
                unrestricted_retained_distance_claimed=False, automatic_promotions=0)


def polynomial_examples():
    closed, defective = {}, {}
    for address in range(324):
        point, axes = old.decode_cell(3, address)
        if axes != (1, 2, 3):
            continue
        coefficient = 1
        for axis in axes:
            coefficient *= point[axis] * (point[axis] - 1) // 2
        if coefficient:
            closed[address] = Fraction(coefficient, 2)
        if point[0]:
            defective[address] = Fraction(point[0], 5)
    result = []
    for name, cochain in (("one-half polynomial period witness", closed),
                          ("one-fifth polynomial attachment-defect witness", defective)):
        construction = lift(cochain)
        repaired = add((construction["lifted_cochain"], 1), (construction["integral_period_cochain"], -1))
        input_delta = old.delta(3, cochain, old.COMPLETED)
        repaired_delta = old.delta(3, repaired, old.COMPLETED)
        if repaired_delta != input_delta:
            raise ArithmeticError("actual polynomial attachment defect was lost")
        result.append(dict(name=name, construction=construction,
            original_completed_delta=input_delta, integral_period_repaired_cochain=repaired,
            repaired_completed_delta=repaired_delta,
            period_phases_before={label: phase(value) for label, value in periods(cochain).items()},
            period_phases_after={label: phase(value) for label, value in periods(construction["lifted_cochain"]).items()},
            actual_completed_extension_repaired=not input_delta,
            native_class_modZ_admits_completed_extension=all(phase(value) == 0
                for label, value in periods(cochain).items() if label[0] == "attachment")))
    return result


def admitted_input_regression():
    path = ROOT / "theory349-integral-admitted-input.json"
    data = json.loads(path.read_text())
    cochain = {int(address): Fraction(value) for address, value in data["cochain"].items()}
    old.chain_guard(3, cochain, RETAINED, integral=False)
    construction = lift(cochain)
    return dict(origin="fresh skeptical reconstruction; seed0 independently chosen31-bit prime denominators",
        input_path=path.name, input_sha256=sha256(path.read_bytes()).hexdigest(),
        prior_failure="pinned256-bit ingress guard incorrectly reapplied to derived period/primitive arithmetic",
        unchanged_ingress_max_bits=256,
        input_max_bits=max(max(abs(value.numerator).bit_length(), value.denominator.bit_length())
                           for value in cochain.values()),
        lifted_max_bits=max(max(abs(value.numerator).bit_length(), value.denominator.bit_length())
                            for value in construction["lifted_cochain"].values()),
        primitive_max_bits=max(max(abs(value.numerator).bit_length(), value.denominator.bit_length())
                               for value in construction["coboundary_primitive"].values()),
        input_periods=construction["input_periods"], output_periods=construction["output_periods"],
        integral_period_difference=construction["integral_period_difference"],
        actual_norm=construction["actual_norm"], universal_bound=UPPER,
        lifted_cochain=construction["lifted_cochain"],
        integral_period_cochain=construction["integral_period_cochain"],
        coboundary_primitive=construction["coboundary_primitive"],
        literal_coboundary=construction["literal_coboundary"],
        periods_checked=85, literal_primitive_addresses_checked=324,
        derived_exact_arithmetic_unbounded=True, automatic_promotions=0)


def exact_fixture(mode=MODES[0]):
    """Internal exact-mathematics fixture; native transport uses fixture()."""
    if mode not in MODES:
        raise ValueError("literal349 mode")
    cochain = {a: Fraction((17 * a * a + 5 * a + 13) % 101 - 50, 37) for a in range(324)
               if (17 * a * a + 5 * a + 13) % 101 != 50}
    return dict(schema=SCHEMA, mode=mode, receiver=RETAINED,
                cochain=cochain if mode == MODES[0] else radial_class()["cochain"],
                root=old.DEFAULT_ROOT if mode == MODES[0] else 0)


def cochain_rows(cochain):
    old.chain_guard(3, cochain, RETAINED, integral=False)
    return [[address, encode(Fraction(value))] for address, value in sorted(cochain.items())]


def fixture(mode=MODES[0]):
    """JSON-native address/rational-string rows, accepted by shared literal()."""
    packet = exact_fixture(mode)
    packet["cochain"] = cochain_rows(packet["cochain"])
    return packet


def decode_cochain(rows):
    """Native ingress only; internal derived cochains never pass this decoder."""
    if type(rows) is not list or len(rows) > 324:
        raise ValueError("at most324 literal address/rational-string rows")
    cochain = {}
    for row in rows:
        if type(row) is not list or len(row) != 2:
            raise ValueError("literal [address,rational-string] row")
        address, text = row
        if type(address) is not int or not 0 <= address < 324 or address in cochain:
            raise ValueError("distinct literal retained three-cell addresses0..323")
        if (type(text) is not str or len(text) > 160 or
                re.fullmatch(r"-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?", text) is None):
            raise ValueError("bounded exact rational string; no floats, decimal or symbolic aliases")
        cochain[address] = Fraction(text)
    old.chain_guard(3, cochain, RETAINED, integral=False)
    return cochain


def receive_packet(packet):
    literal_envelope(packet)
    if type(packet) is not dict or set(packet) != {"schema", "mode", "receiver", "cochain", "root"}:
        raise ValueError("literal native349 input fields")
    if packet["schema"] != SCHEMA or packet["receiver"] != RETAINED or packet["mode"] not in MODES:
        raise ValueError("retained top receiver; completed receiver is a separate construction")
    old.root_guard(packet["root"])
    cochain = decode_cochain(packet["cochain"])
    if packet["mode"] == MODES[0]:
        construction = lift(cochain, packet["root"])
    else:
        construction = radial_class(packet["root"])
        if cochain != construction["cochain"]:
            raise ValueError("sharp radial mode requires the actual entered signed radial cochain")
    result = dict(output_sort=OUTPUT_SORT, mode=packet["mode"], construction=encode(construction),
                  authority="receiver-local proved bounds and exact construction; not formally verified",
                  automatic_promotions=0)
    return dict(accepted=True, analysis=dict(input=deepcopy(packet), result=result), automatic_promotions=0)


def native_transport_receipts():
    receipts = []
    for mode in MODES:
        packet = json.loads(json.dumps(fixture(mode)))
        literal_envelope(packet)
        received = receive_packet(packet)
        payload = json.dumps(received, sort_keys=True, separators=(",", ":"))
        if json.loads(payload) != received or received["analysis"]["input"] != packet:
            raise ArithmeticError("native JSON input/output roundtrip failed")
        result = received["analysis"]["result"]
        if result["output_sort"] != OUTPUT_SORT or result["mode"] != mode:
            raise ArithmeticError("native integral output sort/mode guard failed")
        receipts.append(dict(mode=mode, packet=packet, accepted=received["accepted"],
            output_sort=result["output_sort"], encoded_output_bytes=len(payload.encode()),
            encoded_output_sha256=sha256(payload.encode()).hexdigest(),
            shared_literal_ingress_checked=True, json_output_roundtrip_checked=True,
            mathematical_family="companion native transport receipt, not independent mathematical sample",
            automatic_promotions=0))
    return receipts


def certificate():
    radial = radial_class()
    return encode(dict(schema="Theory349IntegralEvidence-v1",
        dependencies={name: sha256((ROOT / name).read_bytes()).hexdigest() for name in (
            "apoly/theory348_integral.py", "apoly/theory345_overlap.py", "apoly/theory347_primary.py")},
        authority="receiver-local proved bounds with exact computational witnesses; not formally verified",
        origin="autonomous internal signed dual-graph construction; no new source transfer",
        retained_top_rank=84, retained_four_cells=0,
        global_lower=LOWER, global_upper=UPPER, exact_universal_norm_open=True,
        sharp_class=radial, universal_lift=lift(exact_fixture()["cochain"]),
        alternate_simple_universal_lift=simple_lift(exact_fixture()["cochain"]),
        polynomial_class_examples=polynomial_examples(),
        admitted_input_regression=admitted_input_regression(),
        native_transport=dict(schema=SCHEMA, cochain_encoding="distinct [address, rational-string] rows",
            output_envelope="accepted; analysis.input; analysis.result.output_sort/mode/construction; automatic_promotions0",
            prior_failure="exact Python fixture and bare construction were not shared JSON-native service packets",
            ingress_max_bits=256, generated_arithmetic_reuses_ingress_guard=False,
            all_modes_json_roundtrip_checked=True, direct_math_helper="exact_fixture",
            mode_receipts=native_transport_receipts()),
        translated_sharp_classes=[radial_class(root) for root in (1, 40, 79, 80)],
        restricted_sharp=restricted_sharp_class(),
        completed_delta_of_sharp_retained_class=old.delta(3, radial["cochain"], old.COMPLETED),
        guards=["actual324 signed retained three-cells and primitive84 period coordinates",
                "homological periods moduloZ, not coefficient rounding or completed lifting",
                "restricted108-circle family sharpness is not unrestricted sharpness",
                "real subfield theorem; executable exact rational inputs only",
                "256-bit ingress unchanged; derived exact arithmetic and serialization have no256-bit cutoff",
                "no retained degree-four cells, quadrature or automatic promotions"],
        reopening="coupled non-circle curl flows or exact covering of the full84-period zonotope",
        automatic_promotions=0, formal_verification=False))


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--output", type=Path)
    arguments = parser.parse_args()
    payload = json.dumps(certificate(), indent=2, sort_keys=True) + "\n"
    if arguments.output:
        arguments.output.write_text(payload)
        print(json.dumps(dict(path=str(arguments.output), bytes=len(payload.encode()),
                              sha256=sha256(payload.encode()).hexdigest(), automatic_promotions=0)))
    else:
        print(payload, end="")
