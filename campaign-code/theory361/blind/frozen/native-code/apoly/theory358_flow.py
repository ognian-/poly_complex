"""Sharp complete-period correction for the native one-edge phase family.

The coefficient witness covers the actual324cells/all85periods. Arbitrary
rank84 phase classes remain a separate optimization problem.
"""
from fractions import Fraction as Q
from pathlib import Path
import json

import theory348_integral as native
import theory349_integral as period

ROOT = Path(__file__).resolve().parents[1]
CERTIFICATE = "campaign-code/theory358/work2/unit-flow-certificate.json"
INPUT_SORT = "Theory358NativeFlowInput"
OUTPUT_SORT = "Theory358NativeFlowConstruction"


def encode(chain):
    return [[a, str(v)] for a, v in sorted(chain.items())]


def decode(degree, rows, integral=False):
    if type(rows) is not list or len(rows) > native.CELL_COUNTS[degree]:
        raise ValueError("bounded native cochain list")
    result = {}
    for row in rows:
        if type(row) is not list or len(row) != 2:
            raise ValueError("literal address and canonical coefficient")
        address, value = row
        if type(address) is not int or type(value) is not str or len(value) > 64:
            raise ValueError("literal address and bounded coefficient")
        v = Q(value)
        if not v or str(v) != value or max(abs(v.numerator), v.denominator) > 10**6:
            raise ValueError("nonzero bounded canonical rational coefficient")
        if integral and v.denominator != 1:
            raise ValueError("literal integral cochain")
        if address in result:
            raise ValueError("duplicate cell address")
        result[address] = int(v) if integral else v
    native.chain_guard(degree, result, native.RETAINED, integral=integral)
    return result


def certificate():
    d = json.loads((ROOT / CERTIFICATE).read_text())
    g = decode(3, d["unit_flow"])
    h = decode(2, d["coboundary_primitive"])
    f = {d["template_edge_address"]: 1}
    if (native.inf_norm(g) != Q(1, 8) or period.periods(g) != period.periods(f)
            or period.arithmetic_delta(2, h) != native.add((g, 1), (f, -1))):
        raise ValueError("changed actual rational unit-flow witness")
    return f, g, h


def transport(degree, chain, missing_axis, origin):
    permutation = list(range(4))
    permutation[0], permutation[missing_axis] = permutation[missing_axis], permutation[0]
    out = {}
    for address, value in chain.items():
        vertex, axes = native.decode_cell(degree, address, native.RETAINED)
        moved = [0]*4
        for i, v in enumerate(vertex):
            moved[permutation[i]] = (v+origin[permutation[i]]) % 3
        word = tuple(permutation[i] for i in axes)
        sign = (-1)**sum(word[i] > word[j]
                        for i in range(degree) for j in range(i+1, degree))
        target = native.cell_address(tuple(moved), tuple(sorted(word)), native.RETAINED)
        out[target] = sign*value
    return out


def family_input(edge=3, parameter=Q(1, 10), dense=True):
    h = {a: Q(a % 19-9, 37) for a in range(486) if a % 19 != 9} if dense else {}
    integer = {a: a % 7-3 for a in range(324) if a % 7 != 3} if dense else {}
    f = native.add(({edge: parameter} if parameter else {}, 1),
                   (period.arithmetic_delta(2, h), 1), (integer, 1))
    return f, h, integer


def fixture():
    f, h, integer = family_input()
    return {"schema": "Theory358NativeFlowInput-v1", "edge": 3, "parameter": "1/10",
            "input_cochain": encode(f), "given_primitive": encode(h),
            "given_integer_cochain": encode(integer), "automatic_promotions": 0}


def receive_packet(packet):
    if type(packet) is not dict or set(packet) != set(fixture()):
        raise ValueError("exact native flow packet fields")
    if packet["schema"] != "Theory358NativeFlowInput-v1":
        raise ValueError("native flow schema")
    if type(packet["automatic_promotions"]) is not int or packet["automatic_promotions"] != 0:
        raise ValueError("automatic promotion forbidden")
    edge, text = packet["edge"], packet["parameter"]
    if type(edge) is not int or not 0 <= edge < 324 or type(text) is not str or len(text) > 64:
        raise ValueError("actual native edge address and centered rational phase")
    t = Q(text)
    if str(t) != text or abs(t) > Q(1, 2) or max(abs(t.numerator), t.denominator) > 10**6:
        raise ValueError("canonical parameter in[-1/2,1/2]")
    f = decode(3, packet["input_cochain"])
    given_h = decode(2, packet["given_primitive"])
    given_integer = decode(3, packet["given_integer_cochain"], integral=True)
    single = {edge: t} if t else {}
    if f != native.add((single, 1), (period.arithmetic_delta(2, given_h), 1), (given_integer, 1)):
        raise ValueError("input outside proved one-edge phase family")
    template_f, unit_g, unit_h = certificate()
    origin, axes = native.decode_cell(3, edge, native.RETAINED)
    missing = next(a for a in range(4) if a not in axes)
    moved_f = transport(3, template_f, missing, origin)
    if set(moved_f) != {edge}:
        raise ArithmeticError("actual signed cell transport")
    sign = moved_f[edge]
    g = {a: t*sign*v for a, v in transport(3, unit_g, missing, origin).items() if t*v}
    h = native.add(({a: t*sign*v for a, v in transport(2, unit_h, missing, origin).items() if t*v}, 1),
                   (given_h, -1))
    correction = {a: -v for a, v in given_integer.items()}
    residual = native.add((g, 1), (f, -1), (correction, -1))
    if period.arithmetic_delta(2, h) != residual:
        raise ArithmeticError("full native integral correction square")
    before, after = period.periods(f), period.periods(g)
    if any((after[a]-before[a]).denominator != 1 for a in before):
        raise ArithmeticError("all85native periods must be retained")
    lower = native.boundary(4, {native.cubical.VERTEX_INDEX[origin]: 1}, native.COMPLETED)
    value = native.evaluate(f, lower)
    if (sum(abs(v) for v in lower.values()) != 8
            or abs(period.centered(value)) != abs(t)
            or native.inf_norm(g) != abs(t)/8):
        raise ArithmeticError("sharp modular cycle lower and attained upper")
    construction = {"input_cochain": encode(f), "output_cochain": encode(g),
                    "integral_correction": encode(correction), "coboundary_primitive": encode(h),
                    "exact_family_optimum": str(abs(t)/8), "lower_cycle": encode(lower),
                    "lower_cycle_l1": 8, "input_cycle_period": str(value),
                    "all85periods_retained": True, "all324literal_equations": True,
                    "original_C4_added": 0,
                    "lower_cycle_scope": "boundary of ambientcell is an existing retained3cycle; no ambientcell adjoined",
                    "arbitrary_rank84_optimum_supplied": False,
                    "chosen_unit_flow_noncanonical": True}
    return {"accepted": True, "automatic_promotions": 0,
            "analysis": {"result": {"output_sort": OUTPUT_SORT,
                                    "authority": "actual exact native family constructor plus written global modular lower bound",
                                    "construction": construction}}}
