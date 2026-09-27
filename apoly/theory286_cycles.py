"""Exact homogeneous face and collision companions for Theory286. Prints only."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json
import sys
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
MIRROR = ROOT.parent / "poly-assist" / "sources" / "arxiv"
U0, U1, Y0, Y1, S0, S1, W0, W1, c = sp.symbols("U0 U1 Y0 Y1 S0 S1 W0 W1 c")
A = W0*S0-W1*S0+W1*S1
GU = U0*S1-c*c*U1*S0
GY = Y0*(W0-W1)+c*Y1*W1
F1 = Y0*(S0-S1)*(W0-W1)+c*Y1*W0*S1
F2 = c*c*U1*A-U0*W0*S1
FACES = {"s=0": {S0: 0, S1: 1}, "s=infinity": {S0: 1, S1: 0},
         "w=0": {W0: 0, W1: 1}, "w=infinity": {W0: 1, W1: 0}}


def pin(path):
    return {"path": str(path), "sha256": sha256(path.read_bytes()).hexdigest()}


def face_checks():
    eqs = {"Gamma_u": GU, "Gamma_y": GY, "W1": F1, "W2": F2}
    faces = {name: {face: sp.factor(eq.subs(sub)) for face, sub in FACES.items()}
             for name, eq in eqs.items()}
    assert faces["Gamma_u"]["s=infinity"] == -U1*c*c
    assert sp.expand(faces["W2"]["s=infinity"]-c*c*U1*(W0-W1)) == 0
    assert sp.expand(faces["W2"]["w=0"]-c*c*U1*(S1-S0)) == 0
    assert sp.expand(faces["W2"]["s=0"]-(c*c*U1*W1-U0*W0)) == 0
    doubles = {}
    for name, eq in eqs.items():
        doubles[name] = []
        for sface in ("s=0", "s=infinity"):
            for wface in ("w=0", "w=infinity"):
                doubles[name].append(sp.factor(eq.subs(FACES[sface] | FACES[wface])))
    assert doubles["W2"] == [U1*c*c, -U0, -U1*c*c, U1*c*c]
    assert doubles["W1"] == [Y0, -Y0+Y1*c, -Y0, Y0]
    # Generic degrees of c along all three vertical face components.
    orders = [sp.Poly(faces["Gamma_u"]["s=infinity"], c).monoms()[0][0],
              sp.Poly(faces["W2"]["s=infinity"], c).monoms()[0][0],
              sp.Poly(faces["W2"]["w=0"], c).monoms()[0][0]]
    assert orders == [2, 2, 2]
    return faces, doubles, orders


def closure_checks():
    # Coprimality excludes spurious generic graph factors.
    assert sp.gcd(A, W0*S1) == 1
    assert sp.gcd(c*c*A, W0*S1) == 1
    assert sp.expand(F1.subs(c, 0)-Y0*(S0-S1)*(W0-W1)) == 0
    assert sp.expand(F2.subs(c, 0)+U0*W0*S1) == 0
    assert sp.expand(GU.subs(c, 0)-U0*S1) == 0
    # Each distinct factor has exponent one in the flat central fibre.
    factors = sp.factor_list(F2.subs(c, 0))[1]
    assert sorted(exponent for _, exponent in factors) == [1, 1, 1]
    a, b, t, u, x, v = sp.symbols("a b t u x v")
    determinant = sp.Matrix([[1, -a], [1, -b]]).det()
    assert determinant == a-b
    inverse_t = (b*v-a)/(v-1)
    assert sp.cancel(((t-a)/(t-b)).subs(t, inverse_t)-v) == 0
    assert sp.cancel((u/(a-b)**2).subs(u, (a-b)**2*x)-x) == 0
    return {"mobius_determinant": str(determinant),
            "flat_W2_factors": [[str(p), e] for p, e in factors],
            "flat_limit_B": {"P0_times_cube2": 2, "Pinf_times_cube2": 1,
                             "s_infinity_face_surface": 2, "w_zero_face_surface": 1},
            "flat_limit_Z": {"P0_times_cube": 3, "Pinf_times_cube": 1,
                             "z_zero_face_curve": 1, "z_infinity_face_curve": 1}}


def boundary_checks():
    # Each list is s0, sinf, w0, winf, with DELETED coordinate renamed to z.
    tables = {
        "Gamma": [{"Z1": 1}, {"uinf_v": 1, "V": 2}, {"Xa": 1}, {"Z4": 1}],
        "W1": [{"Z2": 1}, {"Db": 1}, {"Db": 1}, {"uinf_v": 1}],
        "W2": [{"Z3": 1}, {"Da": 1, "V": 2}, {"Da": 1, "V": 2}, {"Xa": 1}],
    }
    total = Counter()
    for faces in tables.values():
        for sign, face in zip((1, -1, -1, 1), faces):
            for name, value in face.items():
                total[name] += sign*value
    total = {k: v for k, v in total.items() if v}
    assert total == {"Z1": 1, "V": -6, "Z4": 1, "Z2": 1,
                     "Db": -2, "Z3": 1, "Da": -2}
    return {"raw_face_table": tables, "raw_total_boundary": total,
            "vertical_correction": -6,
            "degenerate_on_total_space": ["Da", "Db", "V"],
            "nonadmissible_on_special_fibre": ["2 V_s", "V_w"]}


def run():
    faces, doubles, orders = face_checks()
    return {"campaign": "Theory286", "lane": "cycles", "status": "advisory",
            "baseline": "602b9d734", "automatic_promotions": 0,
            "authority": "exact polynomial/chain companion to separate all-parameter proof",
            "runtime": {"python": sys.version, "executable": sys.executable,
                        "sympy": sp.__version__, "sympy_path": sp.__file__},
            "closure_equations": {k: str(v) for k, v in
                                  {"Gamma_u": GU, "Gamma_y": GY, "W1": F1, "W2": F2}.items()},
            "single_faces": {k: {f: str(v) for f, v in fs.items()} for k, fs in faces.items()},
            "double_faces": {k: [str(v) for v in vals] for k, vals in doubles.items()},
            "vertical_face_multiplicities": orders,
            "closure": closure_checks(), "boundary": boundary_checks(),
            "source_pins": [dict(pin(MIRROR / "2311.07567v2/source/main.tex"),
                                 lines="105-112; 804-811")],
            "pins": [pin(ROOT / p) for p in ["theory286-cycles-design.md", "theory286-cycles.md",
                       "apoly/theory286_cycles.py", "theory285-cycles.md", "theory284-cycles.md"]],
            "coefficient_guard": "integral native cubical formulas; no integral Lambda claim",
            "residual": "relative moving corrections to eliminate 2 V_s+V_w on c=0",
            "no_claims": ["admissible literal special fibre", "canonical chain specialization",
                         "reverse Lambda arrow", "modulus comparison", "nonzero regulator"]}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
