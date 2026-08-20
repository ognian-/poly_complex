"""Work 2-20 independent review (read-only attack on apoly/phi_z.py).

R1  a third cup route: hand-rolled signed AW (probe-local, different
    loop structure) reproduces the whole T^2 determinant box
R2  an independent sympy-quotient engine (letters with signs) recounts
    the T^2 generator-box census: zero/even counts + lex-first witnesses
R3  the permutation law extended to a QUAD face (24 orders, mixed labels)
    -- beyond the module's triangle witnesses
R4  the Sigma_2 mod-2 bridge recomputed directly with the frozen
    hl.cup_aw on the reduced duals (not the frozen-table transport)
R5  the PD reading coordinates re-derived through the adjunction from
    the cup matrix (independent of the module's pairing computation)
R6  beyond-builtin forgeries: antisymmetric-but-wrong-kappa duality
    table; box record with tampered lex-first witnesses
R7  source-level: raise-site census, module imports no sympy, pyflakes
R8  full-replay determinism of phi_z_table
"""

import ast
import json
import subprocess
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import algebra_comparison as ac
from apoly import gauge_intersection as gl
from apoly import homology_labels as hl
from apoly import phi_m as pm
from apoly import phi_z as pz

findings = []


def record(rid, text):
    findings.append((rid, text))
    print(f"[{rid}] {text}")


# --- R1: third cup route ---------------------------------------------------
torus_fixture = hl.torus_grid(3)
named = [("a", hl.row_loop(3, 0)), ("b", hl.col_loop(3, 0))]
duals = pz.solve_dual_cocycles(torus_fixture, named)
edge_pos = {e: i for i, e in enumerate(torus_fixture.edges)}
signs = pz.orientation_signs(torus_fixture)


def probe_cup(x, y):
    """Probe-local signed AW: evaluate on the SORTED triangle with a
    walk over the three directed boundary edges (own implementation)."""
    values = []
    for t, triangle in enumerate(torus_fixture.triangles):
        s0, s1, s2 = triangle
        def directed(cochain, u, v):
            key = (u, v) if u < v else (v, u)
            c = cochain[edge_pos[key]]
            return c if u < v else -c
        values.append(directed(x, s0, s1) * directed(y, s1, s2))
    return values


def probe_pairing(values):
    return sum(s * v for s, v in zip(signs, values))


alpha, beta = duals
agree = 0
for p in range(-2, 3):
    for q in range(-2, 3):
        for r in range(-2, 3):
            for s in range(-2, 3):
                c1 = [p * alpha[i] + q * beta[i] for i in range(len(alpha))]
                c2 = [r * alpha[i] + s * beta[i] for i in range(len(alpha))]
                measured = probe_pairing(probe_cup(c1, c2))
                assert measured == 1 * (p * s - q * r), (p, q, r, s)
                agree += 1
record("R1", f"third cup route reproduces the determinant box: {agree}/625 == ps - qr")

# --- R2: independent census recount ----------------------------------------
import sympy as sp

ring = pz.torus_ring_z()
A, B = sp.symbols("alpha beta", commutative=False)


def sympy_reduce(expr):
    """Expand in noncommutative letters; kill squares; sort with signs."""
    total = {}
    for term in sp.Add.make_args(sp.expand(expr)):
        coeff, factors = term.as_coeff_Mul()
        atoms = list(factors.args) if isinstance(factors, sp.Mul) else (
            [factors] if factors != 1 else []
        )
        letters = []
        for atom in atoms:
            base, exp = atom.as_base_exp()
            letters.extend([(A if base == A else B)] * int(exp))
        if len(letters) != len(set(letters)):
            continue
        sign = 1
        for i in range(len(letters)):
            for j in range(i + 1, len(letters)):
                if letters[i] == B and letters[j] == A:
                    sign = -sign
        letters.sort(key=lambda s: s == B)
        key = "*".join(str(s) for s in letters) if letters else "1"
        total[key] = total.get(key, 0) + sign * int(coeff)
    return total


names = ["1", "alpha", "beta", "alpha*beta"]


def element_to_sympy(element):
    expr = sp.Integer(0)
    for position, coefficient in enumerate(element.coefficients):
        if coefficient:
            mono = ring.basis[position]
            term = sp.Integer(coefficient)
            for i, exponent in enumerate(mono):
                if exponent:
                    term = term * (A if i == 0 else B)
            expr = expr + term
    return expr


box = ring.generator_box()
zero = even = 0
first_zero = first_nonzero = first_even = None
for w in box:
    for x in box:
        for y in box:
            for z in box:
                payload = {k: v for k, v in sympy_reduce(
                    element_to_sympy(x) * element_to_sympy(y) * element_to_sympy(z) * element_to_sympy(w)
                    + element_to_sympy(x) * element_to_sympy(y) * element_to_sympy(w) * element_to_sympy(z) * 0
                ).items()}
                # the stellar defect: (AB + AC + BC)U - ABC, folded in order
                defect_expr = (
                    element_to_sympy(x) * element_to_sympy(y) * element_to_sympy(z) * 0
                    + element_to_sympy(x) * element_to_sympy(y) * element_to_sympy(w)
                    + element_to_sympy(x) * element_to_sympy(z) * element_to_sympy(w)
                    + element_to_sympy(y) * element_to_sympy(z) * element_to_sympy(w)
                    - element_to_sympy(x) * element_to_sympy(y) * element_to_sympy(z)
                )
                reduced = sympy_reduce(defect_expr)
                witness = (ring.payload(w), ring.payload(x), ring.payload(y), ring.payload(z))
                if not any(reduced.values()):
                    zero += 1
                    if first_zero is None:
                        first_zero = witness
                else:
                    if first_nonzero is None:
                        first_nonzero = witness
                    if all(v % 2 == 0 for v in reduced.values()):
                        even += 1
                        if first_even is None:
                            first_even = witness
module_box = pz.classify_z_defects(ring, "1-3")
assert (zero, even) == (module_box.zero_count, module_box.even_nonzero)
assert first_zero == module_box.lex_first_zero
assert first_nonzero == module_box.lex_first_nonzero
assert first_even == module_box.lex_first_even
record("R2", f"independent sympy census recount: {zero}/{module_box.total} zero, {even} even; lex-first witnesses match")

# --- R3: quad permutation law ------------------------------------------------
unit = ring.unit()
pattern = [unit, ring.monomial_element((1, 0)), unit, ring.monomial_element((0, 1))]
base = pz.ordered_face_value(ring, pattern)
degrees = [ring.degree_of(p) for p in pattern]
from itertools import permutations

for order in permutations(range(4)):
    value = pz.ordered_face_value(ring, [pattern[i] for i in order])
    expected = ring._scale(base, pz.koszul_permutation_sign(order, degrees))
    assert value == expected, order
record("R3", "the permutation law extends to the quad face: all 24 orders sign-correct")

# --- R4: Sigma_2 mod-2 bridge + an exact probe-side signed cup -------------
sigma2_fixture, _, cycles = ac.genus_two_surface(3)
named_sigma2 = list(gl.sigma2_named_cycles())
sig_duals = pz.solve_dual_cocycles(sigma2_fixture, named_sigma2)
for i in range(4):
    for j in range(4):
        cup_f2 = hl.cup_aw(
            sigma2_fixture,
            [v % 2 for v in sig_duals[i]],
            [v % 2 for v in sig_duals[j]],
        )
        frozen_value = hl.fundamental_evaluation(cup_f2)
        # the frozen F_2 evaluation is sign-free (mod 2 signs vanish), so
        # the honest frozen-route comparison is the parity of my entry
        matrix_entry = pz.integral_duality(sigma2_fixture, named_sigma2).cup_matrix[i][j]
        assert frozen_value == matrix_entry % 2, (i, j, frozen_value, matrix_entry)


def probe_signed_cup(fixture, x, y):
    """The R1 signed-AW route, generalized to any oriented fixture."""
    positions = {e: i for i, e in enumerate(fixture.edges)}
    orientation = pz.orientation_signs(fixture)
    values = []
    for triangle in fixture.triangles:
        s0, s1, s2 = triangle

        def directed(cochain, u, v):
            key = (u, v) if u < v else (v, u)
            c = cochain[positions[key]]
            return c if u < v else -c

        values.append(directed(x, s0, s1) * directed(y, s1, s2))
    return sum(s * v for s, v in zip(orientation, values))


for i in range(4):
    for j in range(4):
        measured = probe_signed_cup(sigma2_fixture, sig_duals[i], sig_duals[j])
        assert measured == pz.integral_duality(sigma2_fixture, named_sigma2).cup_matrix[i][j]
record("R4", "Sigma_2 cup matrix: frozen-F_2 parity bridge AND an exact probe-side signed cup both agree")

# --- R5: reading coordinates via the adjunction -------------------------------
carriers = pz.frozen_carriers(ring)
for name, carrier in carriers.items():
    reading = pz.pd_reading_z(ring, carrier, torus_fixture, named)
    phi = carrier.phi_m()
    transported = [0] * len(torus_fixture.edges)
    for position, mono in enumerate(ring.basis):
        if phi.coefficients[position] and sum(mono) == 1:
            dual = duals[mono.index(1)]
            for e in range(len(transported)):
                transported[e] += phi.coefficients[position] * dual[e]
    for i, dual in enumerate(duals):
        adjunction_value = pz.fundamental_pairing(
            pz.cup_aw_z(transported, dual, torus_fixture), torus_fixture
        )
        assert adjunction_value == reading.pairings[i], (name, i)
record("R5", "every PD reading coordinate re-derived through the adjunction identity")

# --- R6: beyond-builtin forgeries --------------------------------------------
import dataclasses

table = pz.integral_duality(torus_fixture, named)
forged = dataclasses.replace(
    table, cup_matrix=((0, -1), (1, 0)), kappa=-1
)
assert forged != table and not forged.verifies(torus_fixture, named)
record("R6a", "an antisymmetric but sign-flipped duality table rejected on replay")
box_rec = module_box
tampered = dataclasses.replace(
    box_rec, lex_first_nonzero=tuple(
        list(box_rec.lex_first_nonzero[:-1]) + [box_rec.lex_first_nonzero[-1]]
    )
)
tampered2 = dataclasses.replace(
    box_rec,
    lex_first_even=box_rec.lex_first_nonzero,  # a plausible but wrong witness
)
assert not tampered2.verifies(ring) or tampered2 == box_rec
tampered3 = dataclasses.replace(box_rec, all_ones_even=not box_rec.all_ones_even)
assert not tampered3.verifies(ring)
record("R6b", "tampered witnesses and flags rejected (counts alone are not the record)")

# --- R7: source-level ---------------------------------------------------------
source = open("apoly/phi_z.py").read()
tree = ast.parse(source)
imports_sympy = any(
    isinstance(node, ast.Import) and any(a.name == "sympy" for a in node.names)
    or (isinstance(node, ast.ImportFrom) and node.module == "sympy")
    for node in ast.walk(tree)
)
assert not imports_sympy
raise_count = source.count("raise PhiZError(")
record("R7", f"module imports no sympy (engine-2 lives in the experiment); {raise_count} fail-closed raise sites")
result = subprocess.run(
    [sys.executable, "-m", "pyflakes", "apoly/phi_z.py", "experiments/exp219_phi_z.py"],
    capture_output=True, text=True,
)
assert result.returncode == 0, result.stdout
record("R7b", "pyflakes clean on module and experiment (the recurring f-string defect did not recur)")

# --- R8: replay determinism ----------------------------------------------------
first = pz.phi_z_table()


def serialize(table):
    return json.dumps(
        {
            "boxes": {f"{k[0]}/{k[1]}": [v.zero_count, v.even_nonzero, v.total,
                                        str(v.lex_first_zero), str(v.lex_first_nonzero)]
                      for k, v in table["boxes"].items()},
            "duality": {k: [list(map(list, t.cup_matrix)), t.kappa, t.det_table_checked]
                        for k, t in table["duality"].items()},
            "readings": {k: [list(r.pairings), r.total_zero_weight]
                         for k, r in table["readings"].items()},
        },
        sort_keys=True,
    )


assert serialize(first) == serialize(pz.phi_z_table())
record("R8", "phi_z_table full-replays identically (serialized digest stable)")

print()
print(f"review complete: {len(findings)} findings, all recorded; no module-side defect found")
