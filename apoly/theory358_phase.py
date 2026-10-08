"""Actual Kummer-affine points to addressed cubical phase skeleton.

Exact cyclotomic validation and rational angle operations. Written topological
and metric arguments are separate; no inverse, full period or weight map is
inferred from this pointwise construction.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import lcm
from itertools import permutations

import theory348_integral as native

INPUT_SORT = "Theory358AffinePhaseInput"
OUTPUT_SORT = "Theory358AffinePhaseConstruction"


def fixture():
    return {"schema": "Theory358AffinePhaseInput-v1",
            "phase_turns": ["1/9", "8/9", "0", "0"],
            "cubed_moduli": ["3", "3", "1", "1"],
            "time": "1", "automatic_promotions": 0}


def trim(p):
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def remainder(p, divisor):
    p = [Q(v) for v in p]
    while len(p) >= len(divisor) and any(p):
        c, shift = p[-1] / divisor[-1], len(p) - len(divisor)
        for i, d in enumerate(divisor):
            p[shift+i] -= c*d
        trim(p)
    return trim(p)


def quotient(p, divisor):
    p = [Q(v) for v in p]
    out = [Q(0)] * (len(p)-len(divisor)+1)
    while len(p) >= len(divisor) and any(p):
        c, shift = p[-1] / divisor[-1], len(p)-len(divisor)
        out[shift] += c
        for i, d in enumerate(divisor):
            p[shift+i] -= c*d
        trim(p)
    if any(p):
        raise ArithmeticError("exact cyclotomic polynomial division")
    return tuple(trim(out))


@lru_cache(None)
def cyclotomic(n):
    p = [-1] + [0]*(n-1) + [1]
    for d in range(1, n):
        if n % d == 0:
            p = quotient(p, cyclotomic(d))
    return tuple(p)


def rational(value):
    if type(value) is not str or len(value) > 64:
        raise ValueError("bounded canonical rational string")
    v = Q(value)
    if str(v) != value or abs(v.numerator) > 10**6 or v.denominator > 10**6:
        raise ValueError("bounded canonical rational string")
    return v


def modulo(v):
    return v - v.numerator // v.denominator


def actual_affine_point(phases, cubed_moduli):
    if len(phases) != 4 or len(cubed_moduli) != 4:
        raise ValueError("four actual coordinate phases and positive cubed moduli")
    if any(not 0 <= a < 1 for a in phases) or any(r <= 0 for r in cubed_moduli):
        raise ValueError("canonical phases and strictly positive cubed moduli")
    conductor = lcm(*(a.denominator for a in phases))
    if conductor > 120:
        raise ValueError("finite cyclotomic ingress conductor at most120")
    polynomial = [Q(0)] * conductor
    polynomial[0] = Q(1)
    for a, r in zip(phases, cubed_moduli):
        exponent = 3 * int(a*conductor) % conductor
        polynomial[exponent] += r
    residual = remainder(polynomial, cyclotomic(conductor))
    if any(residual):
        raise ValueError("literal point fails 1+sum z_i^3=0")
    return conductor


def phase_retract(phases, time=Q(1)):
    """Map punctured phase cubes; affine clearance is checked by receiver."""
    if (len(phases) != 4 or any(type(a) is not Q for a in phases)
            or type(time) is not Q or not 0 <= time <= 1):
        raise ValueError("exact four-angle phase path and time in[0,1]")
    centers, offsets = [], []
    for a in phases:
        k = (3*a+Q(1, 2)).numerator // (3*a+Q(1, 2)).denominator
        centers.append(Q(k, 3))
        offsets.append(a-Q(k, 3))
    radius = max(abs(a) for a in offsets)
    if radius == 0:
        raise ValueError("excluded cubic-grid centre")
    scale = 1-time+time/(6*radius)
    return tuple(modulo(c+scale*d) for c, d in zip(centers, offsets)), radius


def addressed_point(angles):
    """Native origin phases v/3+1/6, orientation in increasing axes."""
    coordinates = tuple(modulo(a-Q(1, 6)) for a in angles)
    scaled = tuple(3*a for a in coordinates)
    vertex = tuple(a.numerator // a.denominator for a in scaled)
    local = tuple(a-v for a, v in zip(scaled, vertex))
    axes = tuple(i for i, a in enumerate(local) if a)
    if len(axes) > 3:
        raise ValueError("phase point is outside native three-skeleton")
    address = native.cell_address(vertex, axes, native.RETAINED)
    return {"degree": len(axes), "address": address, "origin": list(vertex),
            "axes": list(axes), "local_coordinates": [str(local[i]) for i in axes]}


def simplex_key(vertices):
    """Affine torus simplex modulo one common lattice translation.

    Independent endpoint wrapping would lose paths and is forbidden.
    """
    shift = tuple(a.numerator // a.denominator for a in vertices[0])
    return tuple(tuple(a-k for a, k in zip(v, shift)) for v in vertices)


def add_chains(*chains):
    result = {}
    for chain, coefficient in chains:
        for simplex, value in chain.items():
            result[simplex] = result.get(simplex, 0)+coefficient*value
    return {s: c for s, c in result.items() if c}


def cellular_triangulation(degree, chain):
    """Literal integral cellular→singular geometric carrier chain map."""
    native.chain_guard(degree, chain, native.RETAINED)
    result = []
    for address, value in chain.items():
        vertex, axes = native.decode_cell(degree, address, native.RETAINED)
        origin = tuple(Q(v, 3)+Q(1, 6) for v in vertex)
        for order in permutations(axes):
            sign = (-1)**sum(order[i] > order[j]
                            for i in range(degree) for j in range(i+1, degree))
            points = [origin]
            for axis in order:
                point = list(points[-1])
                point[axis] += Q(1, 3)
                points.append(tuple(point))
            result.append(({simplex_key(tuple(points)): value*sign}, 1))
    return add_chains(*result)


def singular_boundary(chain):
    result = []
    for simplex, value in chain.items():
        if len(simplex) == 1:
            continue
        for i in range(len(simplex)):
            face = simplex[:i]+simplex[i+1:]
            result.append(({simplex_key(face): value*(-1)**i}, 1))
    return add_chains(*result)


def receive_packet(packet):
    if type(packet) is not dict or set(packet) != set(fixture()):
        raise ValueError("exact affine phase packet fields")
    if packet["schema"] != fixture()["schema"]:
        raise ValueError("affine phase schema")
    if type(packet["automatic_promotions"]) is not int or packet["automatic_promotions"] != 0:
        raise ValueError("automatic promotion forbidden")
    if any(type(packet[k]) is not list for k in ("phase_turns", "cubed_moduli")):
        raise ValueError("literal phase/modulus lists")
    phases = tuple(rational(a) for a in packet["phase_turns"])
    moduli = tuple(rational(a) for a in packet["cubed_moduli"])
    time = rational(packet["time"])
    conductor = actual_affine_point(phases, moduli)
    endpoint, radius = phase_retract(phases)
    path_point, _ = phase_retract(phases, time)
    if not radius > Q(1, 12):
        raise ArithmeticError("actual affine phase clearance lemma")
    construction = {"actual_point": "z_i=r_i^(1/3)*exp(2pi*i*theta_i),positive real cube root",
                    "conductor": conductor, "affine_equation_exact": True,
                    "phase_path_turns": [str(a) for a in path_point],
                    "endpoint_turns": [str(a) for a in endpoint],
                    "chamber_radius": str(radius), "strict_radius_lower": "1/12",
                    "native_endpoint": addressed_point(endpoint),
                    "original_C4_added": 0, "singular_chain_map": "composition with the actual continuous phase-collapse map",
                    "metric_bound_written": "target flat angular path length <=4 times actual logarithmic path length",
                    "deck_group": "coordinate mu3^4, native origin shifts by same integer vector modulo3",
                    "homotopy_inverse_supplied": False, "full84_integral_period_map_supplied": False,
                    "native_weight_assignment_supplied": False}
    return {"accepted": True, "automatic_promotions": 0,
            "analysis": {"result": {"output_sort": OUTPUT_SORT,
                                    "authority": "exact literal affine point and native phase construction; written topological/metric proof separate",
                                    "construction": construction}}}
