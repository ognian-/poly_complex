#!/usr/bin/env python3
"""A finite filtered quotient-descent hostile beside the native ETP routes."""
from __future__ import annotations

from theory241_common import ROOT, file_digest, load, seal, write_json


A = 3


def mul_t(x):
    return (0, x[0], x[1])


def neg(x):
    return tuple(-v for v in x)


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def q(pair):
    return add(*pair)


def signed_return(pair):
    return (mul_t(pair[0]), neg(mul_t(pair[1])))


def uniform_return(pair):
    return (mul_t(pair[0]), mul_t(pair[1]))


def lift(b, return_map):
    x = ((0,) * A, (0,) * A)
    for _ in range(A):
        rx = return_map(x)
        x = (add(b[0], rx[0]), add(b[1], rx[1]))
    assert x == (add(b[0], return_map(x)[0]),
                 add(b[1], return_map(x)[1]))
    return x


def build(write=False):
    archive = load("evidence/matrix-Schubert-ETP-critical-coherence-v1.json")
    multiroute = [f for f in archive["fibres"] if len(f["paths"]) > 1]
    assert len(archive["fibres"]) == 222 and len(multiroute) == 26
    assert sum(len(f["paths"]) for f in archive["fibres"]) == 256
    selected = multiroute[0]
    assert selected["id"] == "ETP-Coh-4-1-4-3-2-0-2"
    assert selected["paths"] == [[2, 0], [2, 3]]
    assert not any("grade" in f or "filtration" in f for f in archive)
    one = (1, 0, 0)
    b = (one, neg(one))
    assert q(b) == (0, 0, 0)
    signed = lift(b, signed_return)
    uniform = lift(b, uniform_return)
    assert q(signed) == (0, 2, 0)
    assert q(uniform) == (0, 0, 0)
    assert q(signed_return(b)) == (0, 2, 0)
    assert q(uniform_return(b)) == (0, 0, 0)
    result = seal({
        "schema": "Theory252-ETP-filtered-descent-guard-v1",
        "archive": "evidence/matrix-Schubert-ETP-critical-coherence-v1.json",
        "archive_sha256": file_digest("evidence/matrix-Schubert-ETP-critical-coherence-v1.json"),
        "native_archive": {"fibres": 222, "multiroute_fibres": 26,
                           "complete_paths": 256,
                           "selected_fibre": selected["id"],
                           "selected_ordered_paths": selected["paths"],
                           "additive_grade_certificate_found": False},
        "synthetic_filtered_receiver": {
            "ring": "Z[t]/(t^3)", "module": "R e_a + R e_b",
            "grade": "F^r=t^r X", "target": A,
            "endpoint_map": "q(e_a)=q(e_b)=e",
            "input_b": [list(b[0]), list(b[1])],
            "endpoint_b": list(q(b)),
            "signed_return": "t diag(1,-1)",
            "signed_solution": [list(signed[0]), list(signed[1])],
            "signed_endpoint_solution": list(q(signed)),
            "signed_endpoint_return_on_kernel": list(q(signed_return(b))),
            "uniform_return": "t identity",
            "uniform_endpoint_solution": list(q(uniform)),
            "uniform_endpoint_return_on_kernel": list(q(uniform_return(b))),
            "descent_guard": "ker(q) must be R-stable modulo t^A",
        },
        "scope": "synthetic exact obstruction to endpoint-only descent; not a native grade on ETP",
        "automatic_promotions": 0,
    })
    if write:
        write_json(ROOT / "theory252-proof-fibre.json", result)
    return result


if __name__ == "__main__":
    print(build(True)["digest"])
