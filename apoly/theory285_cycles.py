"""Exact cubical face equations for the native Theory285 Bloch primitive.

Requires the existing pure-Python SymPy package. Prints; never writes.
"""
from hashlib import sha256
from pathlib import Path
import json
import sys
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
MIRROR = ROOT.parent / "poly-assist" / "sources" / "arxiv"


def pin(path):
    return {"path": str(path), "sha256": sha256(path.read_bytes()).hexdigest()}


def face_equations():
    Z0, Z1, S0, S1, W0, W1 = sp.symbols("Z0 Z1 S0 S1 W0 W1")
    equation = Z1*(W0*S0-W1*S0+W1*S1)-Z0*W0*S1
    faces = {
        "s=0": sp.factor(equation.subs({S0: 0, S1: 1})),
        "s=infinity": sp.factor(equation.subs({S0: 1, S1: 0})),
        "w=0": sp.factor(equation.subs({W0: 0, W1: 1})),
        "w=infinity": sp.factor(equation.subs({W0: 1, W1: 0})),
    }
    expected = {"s=0": Z1*W1-Z0*W0, "s=infinity": Z1*(W0-W1),
                "w=0": Z1*(S1-S0), "w=infinity": Z1*S0-Z0*S1}
    assert all(sp.expand(faces[k]-expected[k]) == 0 for k in faces)
    doubles = {}
    for s_label, s_coords in [("0", (0, 1)), ("infinity", (1, 0))]:
        for w_label, w_coords in [("0", (0, 1)), ("infinity", (1, 0))]:
            value = sp.expand(equation.subs({S0: s_coords[0], S1: s_coords[1],
                                             W0: w_coords[0], W1: w_coords[1]}))
            assert value in (Z0, -Z0, Z1, -Z1) and value != 0
            doubles[f"s={s_label},w={w_label}"] = str(value)
    # The z=1 fiber is entirely excluded: (s-1)(w-1)=0.
    assert sp.expand(equation.subs({Z0: 1, Z1: 1}) - (S0-S1)*(W0-W1)) == 0
    return equation, faces, doubles


def run():
    a, b, t, u, v, x = sp.symbols("a b t u v x")
    c = a-b
    t_of_v = (b*v-a)/(v-1)
    assert sp.cancel(((t-a)/(t-b)).subs(t, t_of_v)-v) == 0
    ell = u/((t-a)*(t-b))
    assert sp.cancel(ell.subs({u: c**2*x, t: t_of_v})-x*(1-v)**2/v) == 0
    equation, faces, doubles = face_equations()
    # Formal free-chain basis: no inverse function is silently made additive-negative.
    basis = ("x0:v", "xinf:v", "xinf:1/v", "v0:x", "v0:1/x", "vinf:x")
    graph = (1, -1, 0, -1, 0, 1)
    inversion_xinf = (0, 1, 1, 0, 0, 0)
    inversion_v0 = (0, 0, 0, 1, 1, 0)
    corrected = tuple(sum(row[i] for row in (graph, inversion_xinf, inversion_v0))
                      for i in range(len(basis)))
    assert corrected == (1, 0, 1, 0, 1, 1)
    return {
        "campaign": "Theory285", "lane": "cycles", "status": "advisory",
        "baseline": "4363af2c3", "automatic_promotions": 0,
        "authority": "exact projective face/coordinate checks plus separate written admissibility proof",
        "runtime": {"python": sys.version, "executable": sys.executable,
                    "sympy": sp.__version__, "sympy_path": sp.__file__},
        "coordinates": {"x": "u/(a-b)^2", "v": "(t-a)/(t-b)",
                        "ell": "x*(1-v)^2/v"},
        "inversion_surface_equation": str(equation),
        "codimension_one_faces": {k: str(val) for k, val in faces.items()},
        "codimension_two_faces": doubles,
        "double_face_dimensions": [0, 0, 0, 0],
        "z_equal_one_fiber_entirely_excluded": True,
        "raw_inversion_boundary": "[C,z]+[C,1/z]-2*([z=infinity] x cube)",
        "degenerate_components_identified_before_quotient": True,
        "free_chain_basis": list(basis), "graph_boundary": list(graph),
        "inversion_corrections": [list(inversion_xinf), list(inversion_v0)],
        "corrected_boundary": list(corrected),
        "primitive": "Gamma(x,v)+W_(x=infinity,z=v)+W_(v=0,z=x)",
        "coefficient_guard": "integral native cubical identity; inherited Lambda comparison only rational",
        "source_pins": [dict(pin(MIRROR / "2311.07567v2/source/main.tex"), lines="105-112; 804-811")],
        "pins": [pin(ROOT / p) for p in ["theory285-cycles-design.md",
                 "theory285-cycles.md", "theory284-cycles.md", "apoly/theory285_cycles.py"]],
        "no_claims": ["admissibility of graph(ell,f)", "flat admissible moving family",
                      "general reverse Bloch-Lambda comparison", "modulus adapter",
                      "nonzero regulator", "integral Lambda alteration vanishing"],
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
