"""Work 2-22 experiment: the even part of the Z correction as a
standalone object (work2-21.md section 8's named continuation — where
does the F_2-blind even burden carry topological information?).

Deterministic, fail-fast.  Sections:
  A  the canonical even/odd split and the killed/born/Theta identities
  B  the declared transport: the Work-2-20 PD-reading agreement, the
     cup-matrix class identity, the parity bridge, the S^2/pt honest
     degenerations
  C  the even-part census table over every ring/move box
  D  the boundary verdicts: full torus boxes, exhibits, the 0-chain
     mirror
  E  the on-carrier even chains: the section-8 falsification rows,
     the link identities, the Betti screens, the all-unit carriers
  F  engine-2 (sympy noncommutative): an independent recount of the
     torus 1-3 even census through the frozen cup matrix
  G  adversarial controls: tampered rows/verdicts/readings, refused
     guards, the source-level scope grep
  H  citations and nonclaims
"""

from __future__ import annotations

import ast
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import dataclasses

from apoly import phi_even as pe
from apoly import phi_m as pm
from apoly import phi_z as pz

GATES = 0


def gate(text: str) -> None:
    global GATES
    GATES += 1
    print(f"  [gate ok] {text}")


def header(title: str) -> None:
    print()
    print(title)
    print("=" * 70)


def expect_raise(fn, label: str) -> None:
    try:
        fn()
    except (pe.PhiEvenError, pz.PhiZError, pm.PhiMError) as exc:
        print(f"  [gate ok] {label}: raised -> {str(exc)[:70]}")
        return
    raise SystemExit(f"FAIL: {label} did not fail closed")


# ---------------------------------------------------------------------------

header("A  The canonical even/odd split")

torus = pz.torus_ring_z()
s2r = pz.s2_ring_z()
sig = pz.sigma2_ring_z()
pt = pz.point_ring_z()
alpha = torus.monomial_element((1, 0))
beta = torus.monomial_element((0, 1))
unit = torus.unit()

rings = {"torus": torus, "s2": s2r, "sigma2": sig, "point": pt}
menu = pe.fixture_menu()

# the -1 coefficient: the canonical split is -1 = -2 + 1 (the even part
# captures the beyond-{0,1} skeleton, NOT just the mod-2-blind defects)
witness = torus.from_payload((0, 0, 0, -1))  # -alpha*beta
split = pe.even_odd_split(torus, witness)
assert split.even == torus.from_payload((0, 0, 0, -2))
assert split.odd == torus.from_payload((0, 0, 0, 1))
assert split.nonzero_even
assert split.verifies(torus, witness)
print(f"  -alpha*beta = {split.even} + {split.odd}  (the canonical lift)")
gate("the canonical split: -1 = -2 + 1 — a -1 coefficient contributes to the even part")

# the all-ones defects (the Work-2-3 M=pt shadow, family-wide)
for move, args, expected in (
    ("1-3", (unit, unit, unit, unit), 2),
    ("2-2", (unit, unit, unit, unit), 0),
):
    defect = pe._defect(torus, move, args)
    split = pe.even_odd_split(torus, defect)
    assert defect == torus.from_payload((expected, 0, 0, 0))
    assert split.even == defect and split.odd.is_zero
    pe._screen_move_identities(torus, move, args)
print("  all-ones defects: 2 (1-3, the constant even burden), 0 (2-2, face count preserved)")
gate("the killed/born/Theta identity screens pass on the all-ones witnesses")

# the identities on every generator-box quadruple of one ring/move
box = torus.generator_box()
for w in box:
    for x in box:
        for y in box:
            for z in box:
                pe._screen_move_identities(torus, "2-2", (w, x, y, z))
gate("defect = born - killed = Theta - 2*killed screened on the full T^2 2-2 box (625)")

# ---------------------------------------------------------------------------

header("B  The declared transport")

tor_fixture, tor_cycles = menu["torus"]
for name, carrier in pz.frozen_carriers(torus).items():
    reading = pe.transport_split(torus, carrier.phi_m(), tor_fixture, tor_cycles)
    frozen = pz.pd_reading_z(torus, carrier, tor_fixture, tor_cycles)
    assert reading.one_chain == frozen.one_chain
    assert reading.zero_chain == frozen.zero_chain
    assert reading.class_coords == frozen.pairings
    assert reading.top_total == frozen.total_zero_weight
    print(f"  {name:12s} class {reading.class_coords} top {reading.top_total}")
gate("the split transport reproduces Work 2-20's PD readings on all four frozen carriers")

# the cup-matrix class identity on degree-1 combinations (frozen M)
table = pz.integral_duality(tor_fixture, tor_cycles)
context = pe.build_context(tor_fixture, tor_cycles)
for p in (-2, -1, 0, 1, 2):
    for q in (-2, -1, 0, 1, 2):
        element = torus.add(
            torus.from_payload((0, p, 0, 0)), torus.from_payload((0, 0, q, 0))
        )
        reading = pe.transport_split(torus, element, tor_fixture, tor_cycles)
        expected = (
            table.cup_matrix[1][0] * p + table.cup_matrix[0][0] * q,
            table.cup_matrix[1][1] * p + table.cup_matrix[0][1] * q,
        )
        assert reading.class_coords == expected
gate("class(x) == cup_matrix^T x_1 on the [-2,2]^2 degree-1 grid (frozen Work-2-20 M)")

# the parity bridge and the class shift on witnesses
args = (unit, alpha, beta, unit)
defect = pe._defect(torus, "1-3", args)
theta = pz.theta_z(torus, *args)
killed = pe.killed_value(torus, "1-3", args)
r_defect = pe.transport_split(torus, defect, tor_fixture, tor_cycles)
r_theta = pe.transport_split(torus, theta, tor_fixture, tor_cycles)
r_killed = pe.transport_split(torus, killed, tor_fixture, tor_cycles)
assert all(
    (a - b) % 2 == 0 for a, b in zip(r_defect.class_coords, r_theta.class_coords)
)
assert r_defect.class_coords == tuple(
    a - 2 * b for a, b in zip(r_theta.class_coords, r_killed.class_coords)
)
assert r_defect.top_total == r_theta.top_total - 2 * r_killed.top_total
print(f"  defect {defect}: class {r_defect.class_coords} top {r_defect.top_total}")
print(f"  killed {killed}: class {r_killed.class_coords} top {r_killed.top_total}"
      f"  (the even correction shifts the class by -2x this)")
gate("parity bridge + class-linearity identities on the witness quadruple")

# S^2: one degree-2 generator, no 1-cycles — the top reading carries everything
s2_fixture, s2_cycles = menu["s2"]
u = s2r.monomial_element((1,))
for element in (s2r.unit(), u, s2r.from_payload((3, 2))):
    reading = pe.transport_split(s2r, element, s2_fixture, s2_cycles)
    assert reading.class_coords == ()
    assert reading.one_chain == tuple(0 for _ in s2_fixture.edges)
    assert reading.top_total == element.coefficients[1]
print(f"  S^2 reading of 3 + 2u: class () top {pe.transport_split(s2r, s2r.from_payload((3, 2)), s2_fixture, s2_cycles).top_total}")
gate("S^2: the degree-2-only ring transports through the top representative alone")

# M = pt: no fixture, no reading — the honest degeneration
expect_raise(
    lambda: pe.classify_even_parts(pt, "1-3", tor_fixture, tor_cycles),
    "the point ring refuses a fixture transport (generator/cycle mismatch)",
)
gate("M = pt: the transport declares no reading (fail-closed, not silent)")

# ---------------------------------------------------------------------------

header("C  The even-part census table")

censuses = {}
for key in ("torus", "sigma2", "s2"):
    fixture, cycles = menu[key]
    for move in ("1-3", "2-2"):
        censuses[(key, move)] = pe.classify_even_parts(
            rings[key], move, fixture, cycles,
            verdict_stride=1 if key == "torus" else (64 if key == "s2" else 512),
        )
for move in ("1-3", "2-2"):
    censuses[("point", move)] = pe.classify_even_parts(
        pt, move, None, (), verdict_stride=0
    )

print("  ring    move  total zero | e_ne (f2-blind + odd) vis invis pure-0"
      " | k_cls k_top")
for (key, move), row in sorted(censuses.items()):
    print(f"  {key:7s} {move:4s} {row.total:5d} {row.defect_zero:4d} | "
          f"{row.e_nonzero:4d} ({row.f2_blind_nonzero:2d} + {row.e_with_odd_defect:3d}) "
          f"{row.e_class_visible:3d} {row.e_invisible:3d} {row.e_pure_constant:5d} | "
          f"{row.killed_class_nonzero:5d} {row.killed_top_nonzero:5d}")

for row in censuses.values():
    assert row.e_nonzero == row.f2_blind_nonzero + row.e_with_odd_defect
    assert row.e_class_visible + row.e_invisible == row.e_nonzero
    assert row.e_invisible == row.e_pure_constant  # no mixed-invisible witness on any box
    assert row.identity_screens_passed and row.parity_screens_passed
    assert row.fast_path_screen_passed
gate("census closure: e_ne = f2-blind + odd; visible + invisible = e_ne;")
gate("every invisible even part is a PURE CONSTANT on every declared box (no kernel witness)")

# the torus witnesses, displayed
row = censuses[("torus", "1-3")]
NAME = {(0, 0): "1", (1, 0): "a", (0, 1): "b", (1, 1): "ab"}


def show(payloads):
    return "(" + ", ".join(
        "+".join(f"{c}*{NAME[m]}" for m, c in zip(torus.basis, p) if c) or "0"
        for p in payloads
    ) + ")"


for key in ("e_class_visible", "e_pure_constant", "killed_class", "killed_top"):
    print(f"  lex-first {key}: {show(row.witnesses[key])}")
gate("lexicographic-first witnesses recorded for every census category")

# S^2 has no degree-1 classes: killed_class is exactly 0 there
assert censuses[("s2", "1-3")].killed_class_nonzero == 0
assert censuses[("s2", "2-2")].killed_class_nonzero == 0
assert censuses[("s2", "1-3")].killed_top_nonzero > 0
gate("S^2: the even correction shifts only the TOP reading (no degree-1 classes)")

# ---------------------------------------------------------------------------

header("D  Boundary verdicts")

row = censuses[("torus", "1-3")]
print(f"  torus 1-3: {row.boundary_checked} verdicts, agreement {row.boundary_agreement},"
      f" canonical-integral {row.canonical_integral_count}")
row22 = censuses[("torus", "2-2")]
print(f"  torus 2-2: {row22.boundary_checked} verdicts, agreement {row22.boundary_agreement},"
      f" canonical-integral {row22.canonical_integral_count}")
for r in (row, row22):
    assert r.boundary_agreement and r.zero_boundary_agreement
    assert r.boundary_checked == r.total
gate("full torus boxes: solvable <=> class vanishes on every one of the 1250 verdicts")

# exhibits: the zero cycle, a class-visible cycle, a top-only cycle
zero = tuple(0 for _ in tor_fixture.edges)
v_zero = pe.boundary_verdict(tor_fixture, zero, context.duals)
assert v_zero.solvable and v_zero.canonical_integral and v_zero.agreement
element = torus.from_payload((0, -2, 0, 0))  # -2 alpha
v_class = pe.boundary_verdict(
    tor_fixture, pe.transport_split(torus, element, tor_fixture, tor_cycles).one_chain,
    context.duals,
)
assert (not v_class.solvable) and any(v_class.class_coords)
element_top = torus.from_payload((0, 0, 0, -2))  # -2 alpha*beta
r_top = pe.transport_split(torus, element_top, tor_fixture, tor_cycles)
assert r_top.one_chain == zero and r_top.top_total == -2
v_top = pe.boundary_verdict(tor_fixture, r_top.one_chain, context.duals)
assert v_top.solvable and v_top.canonical_integral
assert not pe.zero_boundary_verdict(tor_fixture, r_top.zero_chain)
print(f"  -2a: verdict solvable={v_class.solvable} class={v_class.class_coords} (unsolvable,")
print("        nonvanishing class — the agreement holds in both directions)")
print(f"  -2ab: 1-cycle zero (bounds trivially, integral), 0-chain total {r_top.top_total}"
      " is NOT a boundary")
gate("verdict exhibits: zero cycle, nonvanishing-class cycle, top-only reading")
gate("the 1-cycle and 0-chain readings decouple: -2ab bounds as a cycle, not as a 0-chain")

# the 0-chain mirror agreement over the strided samples (recorded in the census)
assert row.zero_boundary_checked > 0 and row.zero_boundary_agreement
gate("the 0-chain verdict agrees with its total on every sampled quadruple")

# ---------------------------------------------------------------------------

header("E  The on-carrier even chains (the section-8 falsification)")

chain_rows = {
    "tetra 1-3": pe.measure_even_chain(
        "tetrahedron boundary, 1-3 on (0,1,2)", torus,
        pz.frozen_carriers(torus)["tetrahedron"], ("1-3", (0, 1, 2), unit),
    ),
    "octa 1-3": pe.measure_even_chain(
        "octahedron, 1-3 on (0,1,2)", torus,
        pz.frozen_carriers(torus)["octahedron"], ("1-3", (0, 1, 2), unit),
    ),
    "octa 2-2": pe.measure_even_chain(
        "octahedron, 2-2 on (0,1)", torus,
        pz.frozen_carriers(torus)["octahedron"], ("2-2", (0, 1)),
    ),
    "grid 1-3": pe.measure_even_chain(
        "torus grid carrier, 1-3 on the lex-first face, all-unit labels", torus,
        pe.carrier_from_fixture(tor_fixture, torus, "grid", None),
        ("1-3", tor_fixture.triangles[0], unit),
    ),
    "grid 2-2": pe.measure_even_chain(
        "torus grid carrier, 2-2 on the scan-first legal edge", torus,
        pe.carrier_from_fixture(tor_fixture, torus, "grid", None),
        ("2-2", pe._first_flippable_edge(
            pe.carrier_from_fixture(tor_fixture, torus, "grid", None)
        )),
    ),
}
print("  row        kind ornt link closed bounds canon-int b1   defect        even?")
for key, r in chain_rows.items():
    print(f"  {key:10s} {r.move_kind:4s} {r.orientation_sign:4d} {r.link_identity_sign:4d}"
          f" {str(r.even_chain_closed):5s} {str(r.link_bounds):5s}"
          f" {str(r.link_canonical_integral):9s} {r.betti1_before}->{r.betti1_after}"
          f"  {str(torus.from_payload(r.defect_payload)):12s} {r.even_defect_nonzero}")

for r in chain_rows.values():
    assert not r.even_chain_closed          # the literal section-8 phrasing: FALSIFIED
    assert r.link_bounds and r.killed_link_bounds and r.link_canonical_integral
    assert r.identity_screens_passed
    assert r.betti1_before == r.betti1_after
gate("the even chain 2x(born) is NOT closed on any declared carrier (d = 2xlink != 0)")
gate("the link cycle BOUNDS (the born chain itself; canonical solve integral, n = 1)")
gate("beta_1 is preserved by every measured move (2 -> 2 on the grid, 0 -> 0 on spheres)")

grid13 = chain_rows["grid 1-3"]
assert grid13.defect_payload == (2, 0, 0, 0) and grid13.even_defect_nonzero
assert chain_rows["grid 2-2"].defect_payload == (0, 0, 0, 0)
print("  the all-unit genus-1 carrier: 1-3 defects the constant 2 (class-invisible),")
print("  2-2 defects 0 (a flip preserves the face count) — both chain-unobstructed")
gate("the constant even defect 2 on a real closed genus-1 carrier, chain-unobstructed")

# the orientation/link signs are measured data, not forced
assert {r.orientation_sign for r in chain_rows.values()} == {-1, 1}
assert {r.link_identity_sign for r in chain_rows.values()} == {-1, 1}
gate("both global signs occur across the fixture menu (measured, never normalized)")

# ---------------------------------------------------------------------------

header("F  Engine-2 recount (sympy noncommutative)")

import sympy as sp

A, B = sp.symbols("alpha beta", commutative=False)


def as_expr(element):
    c = element.coefficients
    return c[0] + c[1] * A + c[2] * B + c[3] * A * B


def reduce_engine(expression):
    """Letter-count a noncommutative expansion with alpha < beta and the
    Koszul sign for every beta passing an alpha; squares die."""
    total = {}
    expanded = sp.expand(expression)
    terms = expanded.args if expanded.func == sp.Add else (expanded,)
    for term in terms:
        if term == 0:
            continue
        coeff, factors = term.as_coeff_Mul()
        atoms = list(factors.args) if isinstance(factors, sp.Mul) else (
            [factors] if factors != 1 else []
        )
        letters = []
        for atom in atoms:
            base, expo = atom.as_base_exp()
            letters.extend([base] * int(expo))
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


KEYS = ("1", "alpha", "beta", "alpha*beta")
counts = {"e_ne": 0, "f2b": 0, "odd": 0, "vis": 0, "k_cls": 0, "k_top": 0}
for w in box:
    for x in box:
        for y in box:
            for z in box:
                a, b, c, u = (as_expr(e) for e in (w, x, y, z))
                defect = reduce_engine(sp.expand((a * b + a * c + b * c) * u - a * b * c))
                coeffs = [defect.get(k, 0) for k in KEYS]
                even = [x0 - x0 % 2 for x0 in coeffs]
                odd_lift = [x0 % 2 for x0 in coeffs]
                if any(even):
                    counts["e_ne"] += 1
                if coeffs and any(x0 for x0 in coeffs) and all(x0 % 2 == 0 for x0 in coeffs):
                    counts["f2b"] += 1
                elif any(even):
                    counts["odd"] += 1
                killed = reduce_engine(sp.expand(a * b * c))
                kcoeffs = [killed.get(k, 0) for k in KEYS]
                # class(x) = M^T x_1 with the frozen M = ((0,1),(-1,0)):
                # class = (-x_beta, x_alpha); top_total = x_{alpha beta}
                e_class = (-even[2], even[1])
                e_top = even[3]
                if any(even) and (any(e_class) or e_top):
                    counts["vis"] += 1
                if (-kcoeffs[2], kcoeffs[1]) != (0, 0):
                    counts["k_cls"] += 1
                if kcoeffs[3]:
                    counts["k_top"] += 1
print(f"  engine-2 torus 1-3 recount: {counts}")
row = censuses[("torus", "1-3")]
assert counts["e_ne"] == row.e_nonzero
assert counts["f2b"] == row.f2_blind_nonzero
assert counts["odd"] == row.e_with_odd_defect
assert counts["vis"] == row.e_class_visible
assert counts["k_cls"] == row.killed_class_nonzero
assert counts["k_top"] == row.killed_top_nonzero
gate("engine-2 recounts the whole torus 1-3 even census (625) through the frozen cup matrix")

# ---------------------------------------------------------------------------

header("G  Adversarial controls")

# G1: tampered census rows fail replay
tampered = dataclasses.replace(row, e_class_visible=row.e_class_visible + 1)
assert tampered != row and not tampered.verifies(
    torus, "1-3", tor_fixture, tor_cycles, 1, 256
)
tampered = dataclasses.replace(row, killed_class_nonzero=row.killed_class_nonzero + 1)
assert not tampered.verifies(torus, "1-3", tor_fixture, tor_cycles, 1, 256)
gate("tampered census rows (visible count, killed-class count) fail full replay")

# G2: tampered verdicts fail replay
tampered_v = dataclasses.replace(v_class, solvable=True, agreement=True)
assert tampered_v != v_class and not tampered_v.verifies(tor_fixture, context.duals)
tampered_v = dataclasses.replace(v_zero, canonical_integral=False)
assert not tampered_v.verifies(tor_fixture, context.duals)
gate("tampered boundary verdicts (forced solvable, forced fractional) fail replay")

# G3: tampered readings fail replay
tampered_r = dataclasses.replace(
    r_top, top_total=r_top.top_total + 2, zero_chain=tuple(
        c if i else c + 1 for i, c in enumerate(r_top.zero_chain)
    )
)
assert tampered_r != r_top
assert not tampered_r.verifies(torus, element_top, tor_fixture, tor_cycles)
gate("tampered transported readings (shifted 0-chain) fail replay")

# G4: the guards
expect_raise(
    lambda: pe.boundary_verdict(
        tor_fixture,
        tuple(1 if i == 0 else 0 for i in range(len(tor_fixture.edges))),
        context.duals,
    ),
    "the boundary verdict refuses a non-cycle",
)
expect_raise(
    lambda: pe._measure_transport(torus, alpha, tor_fixture, tor_cycles[:1]),
    "the transport refuses a cycle/generator mismatch",
)
bad_split = pe.EvenSplit(
    torus.from_payload((2, 0, 0, 0)), torus.from_payload((2, 0, 0, 0)), True
)
assert not bad_split.verifies(torus, torus.from_payload((4, 0, 0, 0)))
wrong_flag = pe.EvenSplit(torus.zero(), torus.zero(), True)
assert not wrong_flag.verifies(torus, torus.zero())
gate("forged EvenSplit objects fail the reconstruction screens; guards refuse non-cycles")

# G5: the module's import roots (AST-level; top-level vs lazy)
source = open(os.path.join(os.path.dirname(__file__), "..", "apoly", "phi_even.py")).read()
tree = ast.parse(source)
top_level = set()
lazy = set()
for node in tree.body:
    if isinstance(node, ast.ImportFrom) and node.module and node.module.startswith("apoly"):
        if node.module == "apoly":
            top_level.update(f"apoly.{alias.name}" for alias in node.names)
        else:
            top_level.add(node.module)
    if isinstance(node, ast.Import):
        for alias in node.names:
            if alias.name.startswith("apoly"):
                top_level.add(alias.name)
for node in ast.walk(tree):
    if isinstance(node, ast.ImportFrom) and node.module and node.module.startswith("apoly"):
        if node not in tree.body:
            if node.module == "apoly":
                lazy.update(f"apoly.{alias.name}" for alias in node.names)
            else:
                lazy.add(node.module)
assert top_level == {"apoly.phi_m", "apoly.phi_z"}, top_level
assert lazy <= {"apoly.homology_labels", "apoly.algebra_comparison",
                "apoly.gauge_intersection"}, lazy
print(f"  top-level roots: {sorted(top_level)} (lazy fixtures: {sorted(lazy)})")
gate("the module reads only apoly.phi_m + apoly.phi_z at its roots (fixtures lazy)")

# G6: fail-closed raise census
raise_count = source.count("raise PhiEvenError(")
print(f"  fail-closed raise sites: {raise_count}")
assert raise_count >= 50
gate("the module is fail-closed throughout (raise-site census)")

# ---------------------------------------------------------------------------

header("H  Citations and nonclaims")

print("""  CITED, never re-proved: the Work-2-20 transport (dual cocycles,
  cap products, the top representative), the Work-2-20 duality tables
  (the cup matrix M and kappa), the Work-2-20 defect formulas, the
  Work-2-3/2-6 carriers and move guards, the frozen fixtures
  (torus grid, Sigma_2, S^2) and their named cycles.
  NONCLAIMS: no move-invariance claim of any kind (the Work-2-3/2-20
  verdicts stand); the censuses are box-scoped; the boundary verdicts
  are the canonical solver's verdicts plus explicit witnesses — no
  lattice/saturation claim; the boundary/class agreement screens are
  fixture-scoped (free H_1 measured on the declared fixtures); no
  claim that the declared transport sees every even part beyond the
  boxes (no mixed-invisible witness arose, but no kernel claim);
  no Z labels on non-orientable carriers; no state sums, covers,
  rewrite systems, or dimension 3; no Phi-recovery (W58); no
  succinctness claims (W91); constructor stance throughout.""")

print()
print(f"PASS — all {GATES} gates green; the even part of the Z correction is a")
print("standalone object: class-visible whenever non-constant on every declared")
print("box, chain-unobstructed on every declared carrier — a value-level burden.")
