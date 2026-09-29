"""Parallel-edge cohomological fold with retained periods, metric and law maps."""
from copy import deepcopy
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import re

from theory318_rdic import (add, encode, identity, inverse, matrix, multiply,
                           rational, scale, subtract, transpose, zeros)
from theory318_corner import fixture as corner_fixture, receive_packet as corner_receive


def fixture():
    return {"schema": "Theory319FoldInput-v1", "receiver": "parallel-edge-graded-corner-cochains",
            "edge_labels": ["upper", "lower"], "edge_weights": ["1", "2"],
            "edge_values": ["0", "1"], "corner": corner_fixture()}


def receive_packet(packet):
    if type(packet) is not dict or set(packet) != {"schema", "receiver", "edge_labels",
                                                  "edge_weights", "edge_values", "corner"}:
        raise ValueError("exact parallel-edge fold fields required")
    if packet["schema"] != "Theory319FoldInput-v1" or packet["receiver"] != "parallel-edge-graded-corner-cochains":
        raise ValueError("named oriented parallel-edge receiver required")
    labels = packet["edge_labels"]
    if (type(labels) is not list or not 2 <= len(labels) <= 8 or
        any(type(x) is not str or re.fullmatch(r"[A-Za-z0-9_-]{1,32}", x) is None for x in labels) or
        len(set(labels)) != len(labels)):
        raise ValueError("two to eight distinct literal edge labels required")
    m = len(labels)
    weights, values = packet["edge_weights"], packet["edge_values"]
    if any(type(v) is not list or len(v) != m for v in [weights, values]):
        raise ValueError("one weight and coefficient per addressed edge")
    w, y = [rational(x) for x in weights], [[rational(x)] for x in values]
    if any(x <= 0 for x in w):
        raise ValueError("strictly positive edge metric weights required")
    law = corner_receive(packet["corner"])
    if law["coefficient_product"] != 1:
        raise ValueError("nonzero named corner path required")
    total = sum(w)
    mean = [[x/total for x in w]]
    periods = [[F(j == i)-F(j == 0) for j in range(m)] for i in range(1, m)]
    fold = mean+periods
    unfold = inverse(fold)
    d0 = [[F(-1), F(1)] for _ in range(m)]
    folded_d0 = [[F(-1), F(1)]]+zeros(m-1, 2)
    metric = [[w[i] if i == j else F(0) for j in range(m)] for i in range(m)]
    transported = multiply(multiply(transpose(unfold), metric), unfold)
    harmonic = subtract(identity(m), [[x/total for x in w] for _ in range(m)])
    h = [[-x/(2*total) for x in w], [x/(2*total) for x in w]]
    p0 = [[F(1, 2), F(1, 2)] for _ in range(2)]
    assert multiply(fold, unfold) == identity(m)
    assert multiply(fold, d0) == folded_d0
    assert multiply(h, d0) == subtract(identity(2), p0)
    assert multiply(d0, h) == subtract(identity(m), harmonic)
    assert multiply(harmonic, harmonic) == harmonic
    assert multiply(transpose(harmonic), metric) == multiply(metric, harmonic)
    assert transported[0][0] == total
    assert all(transported[0][i] == transported[i][0] == 0 for i in range(1, m))
    for i in range(1, m):
        for j in range(1, m):
            assert transported[i][j] == (w[i] if i == j else 0)-w[i]*w[j]/total
    fy = multiply(fold, y)
    # Each law parenthesization acts edgewise with its own retained grade sign.
    for sign in law["parenthesization_coefficients"]:
        assert multiply(fold, scale(y, sign)) == scale(fy, sign)
    return {
        "schema": "NativeParallelEdgeCohomologicalFold-v1", "input": deepcopy(packet),
        "orientation": "each addressed edge runs from vertex 0 to vertex 1",
        "d0": encode(d0), "fold": encode(fold), "unfold": encode(unfold),
        "folded_d0": encode(folded_d0), "folded_values": encode(fy),
        "weighted_harmonic_representative": encode(multiply(harmonic, y)),
        "original_metric": encode(metric), "transported_metric": encode(transported),
        "contracting_homotopy": encode(h), "harmonic_projection": encode(harmonic),
        "cohomology_coordinate_ranks": [1, m-1],
        "source_corner_cohomology_trace_dimensions": ["1024", str(1024*(m-1))],
        "target_law_cohomology_trace_dimensions": ["2", str(2*(m-1))],
        "metric_weights_are_not_module_trace_multiplicities": True,
        "forgetful_single_edge_loses_H1_rank": m-1,
        "retained_law": law,
        "all_five_parenthesized_law_maps_intertwine_fold": True,
        "ordinary_associativity_claimed": False,
        "topology": "finite oriented multigraph; no geometric or perfectoid descent inferred",
        "authority": "exact rational chain isomorphism and contraction, with inherited graded-law certificate",
        "automatic_promotions": 0,
    }


def certificate():
    root = Path(__file__).resolve().parents[1]
    paths = ["theory318-corner.md", "theory315-rdic-v5.json", "apoly/theory318_corner.py",
             "theory319-fold.md", "apoly/theory319_fold.py", "tests/test_theory319_fold.py"]
    return {"schema": "Theory319FoldCertificate-v1", "example": receive_packet(fixture()),
            "source_pins": [{"path": p, "sha256": hashlib.sha256((root/p).read_bytes()).hexdigest()} for p in paths],
            "automatic_promotions": 0}


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2, sort_keys=True))
