"""Exact sign-character projectors; finite representations are not Chow receivers."""
from fractions import Fraction
import json
import re
from itertools import product
import sympy as s


def rat(value):
    if type(value) is int:
        q = Fraction(value)
    elif (type(value) is str and len(value) <= 320
          and re.fullmatch(r"-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?", value)):
        try:
            q = Fraction(value)
        except (ValueError, ZeroDivisionError):
            raise ValueError("exact rational literal required") from None
    else:
        raise ValueError("exact rational literal required")
    if max(abs(q.numerator).bit_length(), q.denominator.bit_length()) > 512:
        raise ValueError("rational exceeds 512-bit bound")
    return s.Rational(q.numerator, q.denominator)


def matrix(value):
    if type(value) is not list or not 1 <= len(value) <= 16:
        raise ValueError("matrix has 1..16 rows")
    n = len(value)
    if any(type(row) is not list or len(row) != n for row in value):
        raise ValueError("square literal matrix required")
    return s.Matrix([[rat(x) for x in row] for row in value])


def encode(M):
    return [[str(M[i, j]) for j in range(M.cols)] for i in range(M.rows)]


def projectors(generators):
    """Return all characters of an explicitly supplied commuting involution action."""
    if not 1 <= len(generators) <= 4:
        raise ValueError("one to four explicit generators required")
    n = generators[0].rows
    if not 1 <= n <= 16 or any(A.shape != (n, n) for A in generators):
        raise ValueError("one common 1..16-dimensional carrier required")
    if any(any(x.is_Rational is not True for x in A) for A in generators):
        raise ValueError("rational coefficient carrier required")
    I = s.eye(n)
    if any(A * A != I for A in generators):
        raise ValueError("every generator must be an actual involution")
    if any(A * B != B * A for A in generators for B in generators):
        raise ValueError("generators must commute")
    out = {}
    for bits in product((0, 1), repeat=len(generators)):
        P = I
        for bit, A in zip(bits, generators):
            P = P * (I + (-1)**bit * A) / 2
        out[bits] = P
    return out


def certificate(payload):
    fields = {"coefficient", "receiver", "generators"}
    if type(payload) is not dict or set(payload) != fields:
        raise ValueError("exact sign-projector input fields required")
    if payload["coefficient"] != "Q" or payload["receiver"] != "finite-rational-commuting-involutions":
        raise ValueError("wrong coefficient or native receiver")
    raw = payload["generators"]
    if type(raw) is not list or not 1 <= len(raw) <= 4:
        raise ValueError("one to four literal generators required")
    generators = [matrix(A) for A in raw]
    Ps = projectors(generators)
    I = s.eye(generators[0].rows)
    Z = s.zeros(I.rows)
    assert sum(Ps.values(), Z) == I
    assert all(P * Q == (P if bits == other else Z)
               for bits, P in Ps.items() for other, Q in Ps.items())
    rows = [{"character": list(bits), "projector": encode(P),
             "rank": int(P.rank()), "trace": str(s.trace(P))} for bits, P in Ps.items()]
    return {"status": "constructed", "group": f"(Z/2)^{len(generators)}",
            "dimension": I.rows, "projectors": rows,
            "orthogonal_idempotents": True, "sum_is_identity": True,
            "coefficient": "Q", "automatic_promotions": 0,
            "scope": "literal rational representation, not geometric Chow realization or perverse splitting"}


def nodal_control(eta=(1, 0, 0, 0)):
    if type(eta) is not tuple or len(eta) != 4 or any(type(b) is not int or b not in (0, 1) for b in eta) or not any(eta):
        raise ValueError("nontrivial four-bit character required")
    base = (1, 3, 4, 3, 1)
    extra = (0, 0, 1, 2, 1)
    rows = []
    for degree, (a, b) in enumerate(zip(base, extra)):
        generators = [s.diag(*([1]*a + [(-1)**bit]*b)) for bit in eta]
        Ps = projectors(generators)
        rows.append({"degree": degree, "total": a+b,
                     "trivial_rank": Ps[(0, 0, 0, 0)].rank(), "eta_rank": Ps[eta].rank(),
                     "other_nonzero": [list(bits) for bits, P in Ps.items()
                                       if bits not in ((0, 0, 0, 0), eta) and P.rank()]})
    return rows


def build_receipt():
    from theory257_adjudication import ROOT, file_sha, install, json_data
    pin = lambda p: {"path": p, "sha256": file_sha(ROOT/p)}
    rows = nodal_control()
    install("theory307-characters.json", json_data({
        "schema": "Theory307SignCharacterControl-v1", "basis": "explicit diagonal model of inherited cohomological characters",
        "source_inputs": [pin("theory306-prym.md"), pin("theory306-prym.json")],
        "implementation": pin("apoly/theory307_characters.py"),
        "central": [r["total"] for r in rows], "trivial": [int(r["trivial_rank"]) for r in rows],
        "eta": [int(r["eta_rank"]) for r in rows],
        "actual_Chow_projectors_computed_by_this_code": False,
        "geometric_authority": "separate written rational-coefficient proof and inherited geometric character calculation",
        "automatic_promotions": 0,
    }))


if __name__ == "__main__":
    build_receipt()
