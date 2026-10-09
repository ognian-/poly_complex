"""Native algebraic relative cone and literal bifiltered gauge homotopies.

All arithmetic is rational. The infinite Laurent identities have a written
proof; this service checks a bounded window and never certifies a smooth
real carrier, a symplectic theorem, or an automatic atlas promotion.
"""
from collections import defaultdict
from copy import deepcopy
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "Theory324NativeRelativePairInput-v1"
DEG = {"f0": 0, "fi": 0, "g": 1, "a0": 1, "ai": 1,
       "c0": 1, "ci": 1, "b": 2}
FORM = {k: int(k in ("a0", "ai", "b")) for k in DEG}
WEIGHT = {k: -int(k in ("c0", "ci")) for k in DEG}
FDEG = {"e": 0, "c0": 1, "ci": 1, "v": 2}
FFORM = {k: int(k == "v") for k in FDEG}
FWEIGHT = {k: -int(k in ("c0", "ci")) for k in FDEG}


def clean(v):
    return {k: c for k, c in v.items() if c}


def add(*vectors):
    out = defaultdict(Q)
    for vector in vectors:
        for k, c in vector.items():
            out[k] += c
    return clean(out)


def scale(vector, c):
    return clean({k: c*x for k, x in vector.items()})


def extend(vector, on_basis):
    return add(*(scale(on_basis(k), c) for k, c in vector.items()))


def basis(kind, exponent):
    if type(kind) is not str or kind not in DEG or type(exponent) is not int:
        raise ValueError("literal Laurent basis required")
    if kind in ("f0", "a0") and exponent < 0:
        raise ValueError("finite-chart exponent must be nonnegative")
    if kind == "fi" and exponent > 0:
        raise ValueError("infinity-chart function exponent must be nonpositive")
    if kind == "ai" and exponent > -2:
        raise ValueError("infinity-chart form exponent must be at most -2")
    if kind in ("c0", "ci") and exponent != 0:
        raise ValueError("point functions have only exponent zero")
    return kind, exponent


def d_cell(cell):
    kind, k = basis(*cell)
    if kind == "f0":
        return add({("g", k): Q(-1)},
                   {("a0", k-1): Q(k)} if k else {("c0", 0): Q(1)})
    if kind == "fi":
        return add({("g", k): Q(1)},
                   {("ai", k-1): Q(k)} if k else {("ci", 0): Q(1)})
    if kind == "g":
        return {("b", k-1): Q(-k)} if k else {}
    if kind == "a0":
        return {("b", k): Q(-1)}
    if kind == "ai":
        return {("b", k): Q(1)}
    return {}


def h_cell(cell, gauge=Q(0)):
    kind, k = basis(*cell)
    if kind == "g":
        if k == 0:
            return clean({("f0", 0): gauge-1, ("fi", 0): gauge})
        return {("f0", k): Q(-1)} if k > 0 else {("fi", k): Q(1)}
    if kind == "b" and k >= 0:
        return {("a0", k): Q(-1)}
    if kind == "b" and k <= -2:
        return {("ai", k): Q(1)}
    return {}


def p_cell(cell, gauge=Q(0)):
    kind, k = basis(*cell)
    if k == 0 and kind in ("c0", "ci"):
        return {kind: Q(1)}
    if k == 0 and kind == "f0":
        return clean({"e": gauge})
    if k == 0 and kind == "fi":
        return clean({"e": 1-gauge})
    if k == 0 and kind == "g":
        return clean({"c0": 1-gauge, "ci": -gauge})
    if cell == ("b", -1):
        return {"v": Q(1)}
    return {}


def fd_cell(cell):
    if cell not in FDEG:
        raise ValueError("unknown finite generator")
    return {"c0": Q(1), "ci": Q(1)} if cell == "e" else {}


def i_cell(cell):
    if cell not in FDEG:
        raise ValueError("unknown finite generator")
    if cell == "e":
        return {("f0", 0): Q(1), ("fi", 0): Q(1)}
    if cell == "v":
        return {("b", -1): Q(1)}
    return {(cell, 0): Q(1)}


def gauge_cell(cell, gauge_from, gauge_to):
    """Degree -1 T with p_to-p_from=dT+Td; F and W preserving."""
    basis(*cell)
    return clean({"e": gauge_from-gauge_to}) if cell == ("g", 0) else {}


def laurent_checks(window, gauge):
    checked = 0
    d = lambda v: extend(v, d_cell)
    h = lambda v: extend(v, lambda s: h_cell(s, gauge))
    p = lambda v: extend(v, lambda s: p_cell(s, gauge))
    p0 = lambda v: extend(v, p_cell)
    inc = lambda v: extend(v, i_cell)
    fd = lambda v: extend(v, fd_cell)
    trans = lambda v: extend(v, lambda s: gauge_cell(s, Q(0), gauge))
    for k in range(-window, window+1):
        for kind in DEG:
            try:
                cell = basis(kind, k)
            except ValueError:
                continue
            v = {cell: Q(1)}
            assert not d(d(v)) and not h(h(v)) and not p(h(v))
            assert p(d(v)) == fd(p(v))
            assert add(d(h(v)), h(d(v))) == add(v, scale(inc(p(v)), -1))
            assert add(p(v), scale(p0(v), -1)) == add(fd(trans(v)), trans(d(v)))
            for mapping in (d(v), h(v)):
                assert all(FORM[s[0]] >= FORM[kind] and WEIGHT[s[0]] <= WEIGHT[kind]
                           for s in mapping)
            for mapping in (p(v), trans(v)):
                assert all(FFORM[s] >= FORM[kind] and FWEIGHT[s] <= WEIGHT[kind]
                           for s in mapping)
            assert all(DEG[s[0]] == DEG[kind]-1 for s in h(v))
            assert all(FDEG[s] == DEG[kind]-1 for s in trans(v))
            checked += 1
    for cell in FDEG:
        v = {cell: Q(1)}
        assert p(inc(v)) == v and not h(inc(v))
        assert d(inc(v)) == inc(fd(v))
        assert all(FORM[s[0]] >= FFORM[cell] and WEIGHT[s[0]] <= FWEIGHT[cell]
                   for s in inc(v))
    return {"exponent_window": [-window, window], "basis_checks": checked,
            "gauge_parameter": str(gauge), "D_squared_zero": True,
            "bifiltered_SDR_to_four_generator_cone": True,
            "gauge_chain_homotopy": "p_q-p_0=dT+Td; T(g[0])=-q*e",
            "gauge_homotopy_preserves_F_and_W": True,
            "all_integer_exponents_proved_in_written_derivation": True}


def local_fibre_checks():
    """Exact rational discriminant companions; no Kodaira oracle is hidden."""
    cases = []
    for a, t in ((Q(-7, 8), Q(5, 4)), (Q(-9, 8), Q(3, 2)),
                 (Q(2), Q(3)), (Q(3), Q(5))):
        roots = (Q(1), t, a, t/a)
        disc = (a*t)**6
        for r, s in combinations(roots, 2):
            disc *= (r-s)**2
        expected = t**8*(a-1)**4*(t-1)**2*(t-a)**4*(t-a*a)**2
        assert disc == expected
        cases.append({"a": str(a), "t": str(t), "discriminant": str(disc)})
    # |a+1|<1/8 gives |a^2-1|<17/64<1/2, |a-1|>15/8.
    assert Q(1, 8)*(2+Q(1, 8)) == Q(17, 64) < Q(1, 2)
    assert 2-Q(1, 8) == Q(15, 8) > Q(1, 2)
    return {"quartic": "y^2=t(x-1)(x-t)(x-a)(a*x-t)",
            "quartic_discriminant": "t^8(a-1)^4(t-1)^2(t-a)^4(t-a^2)^2",
            "rational_companions": cases,
            "generic_nonzero_fibres": {"t=1": "I2", "t=a": "I4", "t=a^2": "I2"},
            "central_near_one": "I4 at a=-1,t=1",
            "parameter_guard": "0<|a+1|<1/8",
            "fixed_disk": "|t-1|<1/2",
            "moving_fibre_distance_bound": "|a^2-1|<17/64",
            "other_I4_distance_bound": "|a-1|>15/8",
            "generic_singular_fibres_in_fixed_disk": 2,
            "central_singular_fibres_in_fixed_disk": 1,
            "three_I2_collision": False,
            "uniform_one_fibre_disk_radius": False,
            "single_fibre_wrapped_source_applies_to_generic_fixed_disk": False,
            "separately_shrinking_I2_disks_available": True,
            "degeneration_functor_constructed": False,
            "global_K3_category_equivalence": False}


def fixture():
    return {"schema": SCHEMA, "source": "native-algebraic-pair-P1-Q-with-0-infinity",
            "receiver": "relative-MHC-four-generator-cone",
            "coefficient": "Q-Betti-and-Q-deRham-compared-over-C",
            "Hodge_filtration": "unshifted-form-degree",
            "weight_filtration": "cone-boundary-complex-weight-minus-one",
            "comparison_period": "H1:1;H2:2*pi*i", "orientation": "complex-positive",
            "retain_diagonal_pair": True, "old_real_cone_algebraized": False,
            "gauge_parameter": "1/3", "exponent_window": 12}


def receive_packet(packet):
    expected = fixture()
    if type(packet) is not dict or set(packet) != set(expected):
        raise ValueError("exact literal packet fields required")
    for key in expected:
        if key not in ("exponent_window", "gauge_parameter"):
            if type(packet[key]) is not type(expected[key]) or packet[key] != expected[key]:
                raise ValueError("native algebraic receiver and retained guards required: "+key)
    window = packet["exponent_window"]
    if type(window) is not int or not 1 <= window <= 64:
        raise ValueError("integer exponent window 1..64 required")
    raw = packet["gauge_parameter"]
    if type(raw) is not str or len(raw) > 12:
        raise ValueError("bounded canonical rational gauge string required")
    try:
        gauge = Q(raw)
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError("rational gauge required") from exc
    if str(gauge) != raw or abs(gauge.numerator) > 64 or gauge.denominator > 64:
        raise ValueError("canonical gauge numerator/denominator bounded by 64 required")
    return {"input": deepcopy(packet), "native_relative_pair": "(P1_Q,{0,infinity})",
            "complex": "Cone(RGamma_dR(P1)->Q^2)[-1]",
            "exact_checks": laurent_checks(window, gauge),
            "finite_model": {"basis": ["e", "c0", "ci", "v"],
                             "degrees": [0, 1, 1, 2], "F_levels": [0, 0, 0, 1],
                             "complex_W_levels": [0, -1, -1, 0], "d_e": "c0+ci"},
            "cohomology": {"H1": {"rank": 1, "type": [0, 0], "weight": 0,
                                    "generator": "[c0]=-[ci]=[g[0]]", "period": "1"},
                           "H2": {"rank": 1, "type": [1, 1], "weight": 2,
                                    "generator": "[dz/z]", "period": "2*pi*i"}},
            "weight_filtered_SDR_to_cohomology_obstructed": True,
            "obstruction": "GrW_0 has H0=Q in finite cone, H0=0 in cohomology skeleton",
            "compact_support_kernel": "Omega(log{0,infinity})(-{0,infinity})=[O(-2)->Omega1]",
            "kernel_naive_induced_weight_is_native": False,
            "old_Ftilde_obstruction_unchanged": True,
            "old_real_cone_algebraized": False,
            "arbitrary_smooth_gauge_homotopy_filtered": False,
            "multiplicative_DGA_comparison_claimed": False,
            "native_categorical_Kahler_arrow": False,
            "automatic_promotions": 0,
            "authority": "receiver-local written proof and exact rational companions"}


def evidence():
    paths = ("theory324-fold.md", "apoly/theory324_fold.py", "tests/test_theory324_fold.py",
             "theory323-fold.md", "theory324-blind-halo.json")
    return {"schema": "Theory324NativeRelativePairEvidence-v1",
            "baseline_commit": "2788d9a7daa350fe35cee007c260806c3a6a4238",
            "pins": [{"path": p, "sha256": sha256((ROOT/p).read_bytes()).hexdigest()} for p in paths],
            "example": receive_packet(fixture()), "orthogonal_geometry": local_fibre_checks(),
            "automatic_promotions": 0}


if __name__ == "__main__":
    print(json.dumps(evidence(), sort_keys=True, indent=2))
