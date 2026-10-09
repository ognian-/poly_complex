"""Literal rational Tate-refiltered flux comparison, with old-F obstruction.

Only stdlib arithmetic. The Laurent formulas are identities for every allowed
integer exponent; the executable receipt checks a bounded supplied window.
No real-carrier homotopy is asserted to preserve the inherited filtration.
"""
from collections import defaultdict
from copy import deepcopy
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "Theory323RationalFilteredPairInput-v1"
DISK = {(0, 1, 3): 1, (1, 3, 4): -1, (0, 3, 4): 1,
        (1, 2, 4): 1, (0, 2, 4): -1}
POINTS = ((Q(1), Q(1)), (Q(-1), Q(1)), (Q(0), Q(-1)),
          (Q(0), Q(2, 3)), (Q(0), Q(0)))
DEG = {"f0": 0, "fi": 0, "g": 1, "a0": 1, "ai": 1, "b": 2}
FORM = {"f0": 0, "fi": 0, "g": 0, "a0": 1, "ai": 1, "b": 1}
KDEG = {"e": 1, "z": 2, "r": 2}


def clean(v):
    return {k: c for k, c in v.items() if c}


def add(*vectors):
    out = defaultdict(Q)
    for v in vectors:
        for k, c in v.items():
            out[k] += c
    return clean(out)


def scale(v, c):
    return clean({k: c*x for k, x in v.items()})


def extend(v, on_basis):
    return add(*(scale(on_basis(k), c) for k, c in v.items()))


def boundary(v):
    return extend(v, lambda s: {s[:i]+s[i+1:]: Q((-1)**i)
                               for i in range(len(s))} if len(s) > 1 else {})


def rank(matrix):
    a = [list(map(Q, row)) for row in matrix]
    if not a:
        return 0
    r = 0
    for c in range(len(a[0])):
        p = next((i for i in range(r, len(a)) if a[i][c]), None)
        if p is None:
            continue
        a[r], a[p] = a[p], a[r]
        z = a[r][c]
        a[r] = [x/z for x in a[r]]
        for i in range(len(a)):
            if i != r and a[i][c]:
                z = a[i][c]
                a[i] = [x-z*y for x, y in zip(a[i], a[r])]
        r += 1
        if r == len(a):
            break
    return r


def topology():
    basis = sorted({s for t in DISK for n in range(1, 4) for s in combinations(t, n)})
    u = [s for s in basis if 4 not in s]
    v = {s: c for s, c in DISK.items() if 4 in s}
    link = boundary(v)
    assert link == {(0, 3): 1, (1, 3): -1, (1, 2): 1, (0, 2): -1}
    assert all(s in u for s in link) and not boundary(link)
    assert {s for s in u if len(s) == 3} == {(0, 1, 3)}
    twice_area = Q(0)
    for t, c in DISK.items():
        a, b, d = (POINTS[i] for i in t)
        det = (b[0]-a[0])*(d[1]-a[1])-(b[1]-a[1])*(d[0]-a[0])
        assert c*det > 0
        twice_area += c*det
    assert twice_area == 4
    cone = [(0, s) for s in basis]+[(1, s) for s in u]

    def dc(cell):
        side, s = cell
        out = {}
        for t in (basis if side == 0 else u):
            if len(t) != len(s)+1:
                continue
            for i in range(len(t)):
                if t[:i]+t[i+1:] == s:
                    out[(side, t)] = Q((-1)**(side+i))
        if side == 0 and s in u:
            out[(1, s)] = Q(1)
        return out

    def degree(cell):
        return cell[0]+len(cell[1])-1

    def period(vector):
        return sum(c*(v.get(s, 0) if side == 0 else -link.get(s, 0))
                   for (side, s), c in vector.items())

    by_degree = [[s for s in cone if degree(s) == n] for n in range(4)]
    ranks = [rank([[dc(s).get(t, 0) for s in by_degree[n]]
                   for t in by_degree[n+1]]) for n in range(3)]
    betti = [len(by_degree[n])-(ranks[n-1] if n else 0)
             -(ranks[n] if n < 3 else 0) for n in range(4)]
    for s in cone:
        assert not extend(dc(s), dc)
        if degree(s) == 1:
            assert period(dc(s)) == 0
    e, z, r = (0, (1, 2)), (0, (1, 2, 4)), (1, (1, 2))
    assert dc(e) == {z: 1, r: 1} and not dc(z) and not dc(r)
    assert [period({x: Q(1)}) for x in (z, r)] == [1, -1]
    assert betti == [0, 0, 1, 0]
    return {"disk_triangles": [[list(s), c] for s, c in DISK.items()],
            "link": [[list(s), int(c)] for s, c in sorted(link.items())],
            "dimensions": list(map(len, by_degree)), "ranks": ranks, "betti": betti,
            "cone_basis_d_squared_checks": len(cone),
            "selected_flux_inclusion_is_actual_chain_map": True,
            "relative_periods_z_r": ["1", "-1"],
            "quotient": "P/U = V/L homeomorphic to P1(C)",
            "pair_homotopy_equivalence_claimed": False}


def laurent_basis(kind, exponent):
    if type(kind) is not str or kind not in DEG or type(exponent) is not int:
        raise ValueError("literal Laurent basis required")
    if kind in ("f0", "a0") and exponent < 0:
        raise ValueError("nonnegative U0 exponent required")
    if kind == "fi" and exponent > -1:
        raise ValueError("negative infinity-chart function exponent required")
    if kind == "ai" and exponent > -2:
        raise ValueError("infinity-chart form exponent at most -2 required")
    return kind, exponent


def dr_cell(cell):
    kind, k = laurent_basis(*cell)
    if kind == "f0":
        return add({("g", k): Q(-1)}, {("a0", k-1): Q(k)} if k else {})
    if kind == "fi":
        return {("g", k): Q(1), ("ai", k-1): Q(k)}
    if kind == "g":
        return {("b", k-1): Q(-k)} if k else {}
    if kind == "a0":
        return {("b", k): Q(-1)}
    if kind == "ai":
        return {("b", k): Q(1)}
    return {}


def dr_h_cell(cell):
    kind, k = laurent_basis(*cell)
    if kind == "g":
        return {("f0", k): Q(-1)} if k >= 0 else {("fi", k): Q(1)}
    if kind == "b":
        if k >= 0:
            return {("a0", k): Q(-1)}
        if k <= -2:
            return {("ai", k): Q(1)}
    return {}


def dr_projection(v):
    return v.get(("b", -1), Q(0))


def laurent_checks(window):
    checked = 0
    for k in range(-window, window+1):
        for kind in DEG:
            try:
                s = laurent_basis(kind, k)
            except ValueError:
                continue
            v = {s: Q(1)}
            d, h = lambda x: extend(x, dr_cell), lambda x: extend(x, dr_h_cell)
            assert not d(d(v)) and not h(h(v)) and not dr_projection(d(v))
            rhs = add(v, {("b", -1): -dr_projection(v)})
            assert add(d(h(v)), h(d(v))) == rhs
            assert all(FORM[t[0]] >= FORM[kind] for t in h(v))
            assert all(DEG[t[0]] == DEG[kind]-1 for t in h(v))
            checked += 1
    return {"exponent_window": [-window, window], "basis_checks": checked,
            "all_integer_exponents_written_proof": True,
            "differential": "D(f0,fi)=(fi-f0,df0,dfi); D(g,a0,ai)=ai-a0-dg",
            "cohomology_generator": "b[-1]=dz/z in Cech degree1, form degree1",
            "filtered_contraction": "D*h+h*D=id-i*residue; h^2=0",
            "filtration": "unshifted form degree; F1 H2=C, F2 H2=0",
            "algebraic_de_rham_complex": "[O(-infinity) -> Omega1(log infinity)(-infinity)]",
            "geometric_pair": "(P1_Q,{infinity})", "complex_weight_jump": 0,
            "cohomology_degree": 2, "cohomology_weight": 2,
            "rational_Betti_generator_to_de_rham": "(2*pi*i)^(-1)*[dz/z]",
            "period_factor_suppressed": False}


def kd_cell(word):
    out = defaultdict(Q)
    for i, letter in enumerate(word):
        if letter == "e":
            sign = (-1)**sum(KDEG[x] for x in word[:i])
            for replacement in ("z", "r"):
                out[word[:i]+(replacement,)+word[i+1:]] += sign
    return clean(out)


def kh_cell(word):
    """Sum (i*pi)^tensor j tensor h tensor id, with Koszul signs."""
    out = defaultdict(Q)
    for i, letter in enumerate(word):
        if letter != "r" or "e" in word[:i]:
            continue
        sign = (-1)**(sum(KDEG[x] for x in word[:i])+word[:i].count("r"))
        out[("z",)*i+("e",)+word[i+1:]] += sign
    return clean(out)


def k_projection(v):
    return sum(c*(-1)**word.count("r") for word, c in v.items() if "e" not in word)


def tensor_checks(n):
    for word in product("ezr", repeat=n):
        v = {word: Q(1)}
        d, h = lambda x: extend(x, kd_cell), lambda x: extend(x, kh_cell)
        assert not d(d(v)) and not h(h(v)) and not k_projection(d(v))
        assert add(d(h(v)), h(d(v))) == add(v, {("z",)*n: -k_projection(v)})
        assert all(sum(KDEG[x] for x in w) == sum(KDEG[x] for x in word)-1 for w in h(v))
    star = {s: c for s, c in DISK.items() if 4 in s}
    link = boundary(star)
    bulk_periods = []
    for word in product("ez", repeat=n):
        value = Q(1)
        for letter in word:
            value *= link[(1, 2)] if letter == "e" else DISK[(1, 2, 4)]
        assert value == 1
        bulk_periods.append(str(value))
    return {"tensor_power": n, "basis_checks": 3**n, "generator_degree": 2*n,
            "cohomology_weight": 2*n, "complex_weight_jump": 0,
            "new_Tate_F_jump": n, "old_shifted_class_F_at_least": 2*n,
            "flux_tensor_period": str((-1)**n), "Thom_tensor_period": "1",
            "projection": "pi(e)=0, pi(z)=u, pi(r)=-u",
            "section": "i(u)=z", "homotopy": "h(r)=e,h(e)=h(z)=0",
            "product_pair": "((P1)^m,union coordinate-infinity divisors)",
            "comparison_period": "(2*pi*i)^(-m)",
            "bulk_disk_link_periods": bulk_periods,
            "bulk_periods_are_source_side_auxiliary_data": True,
            "mixed_bulk_period_cube_transported_by_comparison": False,
            "bulk_test_chains_relabelled_relative_cycles": False,
            "old_filtration_preserved": False, "Tate_refiltered_SDR": True}


def fixture():
    return {"schema": SCHEMA, "receiver": "P1-infinity-compact-support-with-costar-flux",
            "source": "theory322-full-costar-selected-flux-module",
            "coefficient": "Q-Betti-and-Q-deRham-compared-over-C",
            "filtration": "explicit-Tate-refiltration-not-inherited-Ftilde",
            "orientation": "complex-positive", "retain_flux": True,
            "comparison_period": "2*pi*i", "tensor_power": 3, "exponent_window": 12}


def receive_packet(packet):
    expected = fixture()
    if type(packet) is not dict or set(packet) != set(expected):
        raise ValueError("exact literal fields required")
    for key in expected:
        if key not in ("tensor_power", "exponent_window"):
            if type(packet[key]) is not type(expected[key]) or packet[key] != expected[key]:
                raise ValueError("named receiver, rational comparison and explicit refiltration required")
    for key, bound in (("tensor_power", 3), ("exponent_window", 64)):
        if type(packet[key]) is not int or not 1 <= packet[key] <= bound:
            raise ValueError("bounded integer required for "+key)
    return {"input": deepcopy(packet), "topology": topology(),
            "algebraic_comparison": laurent_checks(packet["exponent_window"]),
            "flux_tensor": tensor_checks(packet["tensor_power"]),
            "old_F2_class_nonzero": True,
            "inherited_filtered_quasiisomorphism_obstructed": True,
            "refiltered_selected_module_is_mixed_Hodge_complex": True,
            "inherited_whole_smooth_cone_is_mixed_Hodge_complex": False,
            "arbitrary_smooth_forms_have_rational_integrals": False,
            "geometric_carrier_homotopy_filtered": False,
            "multiplicative_DGA_comparison_claimed": False,
            "full_costar_flux_killed": False,
            "native_categorical_Kahler_arrow": False,
            "automatic_promotions": 0,
            "authority": "explicit receiver-local written proof with exact finite companions"}


def evidence():
    paths = ("theory323-fold.md", "apoly/theory323_fold.py", "tests/test_theory323_fold.py",
             "theory322-fold.md", "apoly/theory319_geometry.py", "theory323-blind-halo.json")
    return {"schema": "Theory323RationalFilteredPairEvidence-v1",
            "pins": [{"path": p, "sha256": sha256((ROOT/p).read_bytes()).hexdigest()} for p in paths],
            "example": receive_packet(fixture()),
            "tensor_cases": [tensor_checks(n) for n in range(1, 4)],
            "automatic_promotions": 0}


if __name__ == "__main__":
    print(json.dumps(evidence(), sort_keys=True, indent=2))
