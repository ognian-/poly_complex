"""Exact finite normalization control, not verification of the source paper."""
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path


def mul(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def serial(a):
    return [[str(x) for x in row] for row in a]


if __name__ == "__main__":
    source = Path("../poly-assist/sources/arxiv/2609.16399v1/source/main.tex")
    expected = "b0169ac8d1781aed0d74a9721fe42d0fabf8c814664daaa26645ae77e0f8c3ad"
    assert hashlib.sha256(source.read_bytes()).hexdigest() == expected
    # The constant and sign functions are orthonormal for uniform mean measure.
    # Row rescaling to standard Euclidean normalization does not affect conjugacy.
    b = [[F(1), F(1)], [F(1), F(-1)]]
    bt = [list(row) for row in zip(*b)]
    bt_inv = [[x / 2 for x in row] for row in bt]
    lam = [[F(0), F(0)], [F(0), F(2)]]
    native = [[F(1), F(-1)], [F(-1), F(1)]]
    recovered = mul(mul(bt, lam), bt_inv)
    printed = [[x / 2 for x in row] for row in recovered]
    assert recovered == native
    assert printed != native
    assert mul(native, bt) == mul(bt, lam)
    sign = [[F(1)], [F(-1)]]
    assert mul(native, sign) == [[F(2)], [F(-2)]]
    assert mul(printed, sign) == [[F(1)], [F(-1)]]
    # Actual primitive idempotents in this basis: (1 +/- sign)/2.
    one, sig = [F(1), F(1)], [F(1), F(-1)]
    vertices = [[(x + y) / 2 for x, y in zip(one, sig)],
                [(x - y) / 2 for x, y in zip(one, sig)]]
    assert vertices == [[F(1), F(0)], [F(0), F(1)]]
    assert [x * x for x in vertices[0]] == vertices[0]
    assert [x * y for x, y in zip(*vertices)] == [F(0), F(0)]
    print(json.dumps({
        "schema": "SeptemberExactFiniteControl-v1",
        "paper_id": "2609.16399v1",
        "source_sha256": expected,
        "source_line": 1934,
        "arithmetic": "fractions.Fraction",
        "basis": serial(b),
        "diagonal": serial(lam),
        "native_laplacian": serial(native),
        "conjugation": serial(recovered),
        "printed_extra_factor": serial(printed),
        "primitive_idempotents": serial(vertices),
        "conclusion": "Printed 1/n conjugation rescales the given spectrum; primitive-idempotent reconstruction itself survives this finite control.",
        "full_source_theorem_verified": False,
        "automatic_promotions": 0,
        "native_atlas_checker_calls": 0
    }, indent=2))
