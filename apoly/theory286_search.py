"""Literal finite regular-module receiver; no atlas reads, writes or promotion.

Words are tuples of positive generator weights in the abstract signed-source
generators y_n = -e0**(n-1)e1. Sparse matrices use column-vector convention.
"""
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
from itertools import product
import json
from pathlib import Path


def _integer(x, lo, hi):
    if type(x) is not int or not lo <= x <= hi:
        raise ValueError(f"expected literal integer in [{lo},{hi}]")
    return x


def _word(x):
    if type(x) is not list or len(x) > 12:
        raise ValueError("word must be a list of at most twelve weights")
    ans = tuple(_integer(n, 1, 12) for n in x)
    if sum(ans) > 12:
        raise ValueError("word weight exceeds twelve")
    return ans


def _rational(x):
    if type(x) is not list or len(x) != 2:
        raise ValueError("coefficient must be a literal [numerator,denominator]")
    return Fraction(_integer(x[0], -128, 128), _integer(x[1], 1, 32))


def _fields(x, fields):
    if type(x) is not dict or set(x) != set(fields):
        raise ValueError("missing or unexpected fields")


def _add(poly, key, value):
    if value:
        poly[key] = poly.get(key, Fraction(0)) + value
        if not poly[key]:
            del poly[key]


@lru_cache(maxsize=7)
def words(cutoff):
    """Basis ordered first by weight, then lexicographically; 2**cutoff words."""
    _integer(cutoff, 0, 6)
    def compositions(n):
        if n == 0:
            return [()]
        return [(k,) + tail for k in range(1, n + 1)
                for tail in compositions(n - k)]
    return tuple(w for n in range(cutoff + 1) for w in compositions(n))


def _matrix(poly, basis, cutoffs, side):
    index = {w: i for i, w in enumerate(basis)}
    out = {}
    work = 0
    for col, v in enumerate(basis):
        for w, c in poly.items():
            work += 1
            target = tuple(a + b if side == "left" else b + a
                           for a, b in zip(w, v))
            if all(sum(t) <= n for t, n in zip(target, cutoffs)):
                _add(out, (index[target], col), c)
    return out, work


def _compose(a, b):
    """Column matrices: a composed after b, including paid scalar products."""
    a_columns = {}
    for (i, j), c in a.items():
        a_columns.setdefault(j, []).append((i, c))
    out, work = {}, 0
    for (j, k), d in b.items():
        for i, c in a_columns.get(j, []):
            work += 1
            _add(out, (i, k), c * d)
    return out, work


def _encode_matrix(m):
    return [[i, j, [c.numerator, c.denominator]]
            for (i, j), c in sorted(m.items())]


def _decode_input(value):
    if type(value) is not dict:
        raise ValueError("input must be a dictionary")
    kind = value.get("kind")
    extras = {"polynomial": {"terms"}, "tensor-polynomial": {"terms"},
              "right-law": {"a", "b", "order"},
              "tensor-right-law": {"a", "b", "order"},
              "harmonic-defect": {"generator"}}
    if type(kind) is not str or kind not in extras:
        raise ValueError("unsupported literal construction kind")
    _fields(value, {"kind", "coefficient", "degree_bound", "cutoffs"} | extras[kind])
    if value["coefficient"] != "Q" or type(value["coefficient"]) is not str:
        raise ValueError("coefficient must be exactly Q")
    rank = 2 if kind in {"tensor-polynomial", "tensor-right-law", "harmonic-defect"} else 1
    bounds, cutoffs = value["degree_bound"], value["cutoffs"]
    if type(bounds) is not list or type(cutoffs) is not list or len(bounds) != rank or len(cutoffs) != rank:
        raise ValueError("ordered bounds and cutoffs must have receiver rank")
    bounds = tuple(_integer(n, 0, 12) for n in bounds)
    cutoffs = tuple(_integer(n, 0, 6) for n in cutoffs)
    if rank == 2 and sum(cutoffs) > 8:
        raise ValueError("tensor cutoff sum exceeds eight")
    poly, a, b = {}, None, None
    raw_keys = []
    if kind in {"polynomial", "tensor-polynomial"}:
        terms = value["terms"]
        if type(terms) is not list or len(terms) > 32:
            raise ValueError("supply zero to thirty-two literal terms")
        for term in terms:
            _fields(term, {"word", "coefficient"} if rank == 1 else {"left", "right", "coefficient"})
            key = (_word(term["word"]),) if rank == 1 else (_word(term["left"]), _word(term["right"]))
            raw_keys.append(key)
            _add(poly, key, _rational(term["coefficient"]))
    elif kind == "harmonic-defect":
        n = _integer(value["generator"], 1, 12)
        for i in range(1, n):
            key = ((i,), (n-i,))
            raw_keys.append(key)
            _add(poly, key, Fraction(1))
    else:
        if type(value["order"]) is not str or value["order"] not in {"opposite", "same"}:
            raise ValueError("right-action order must be opposite or same")
        if rank == 1:
            a, b = (_word(value["a"]),), (_word(value["b"]),)
        else:
            if type(value["a"]) is not list or type(value["b"]) is not list or len(value["a"]) != 2 or len(value["b"]) != 2:
                raise ValueError("tensor right-law requires two ordered words per operand")
            a, b = tuple(map(_word, value["a"])), tuple(map(_word, value["b"]))
        ab = tuple(x+y for x, y in zip(a, b))
        raw_keys.append(ab)
        # The independently specified right-law target is R_ab - R_b R_a.
        # Its polynomial defect is zero; the full operators are still built.
    if any(any(sum(w) > d for w, d in zip(key, bounds)) for key in raw_keys):
        raise ValueError("supplied degree bound underestimates a literal term")
    return kind, rank, bounds, cutoffs, poly, a, b


def check_regular_defect(value):
    """Pure checked function on strict literal input. ValueError means bad input.

    The returned full sparse matrix is actual receiver evidence. An identity
    uses both sufficient literal degree bounds and zero matrix; otherwise zero
    is only a partial. Opposite-action orientation is a hard semantic guard.
    """
    kind, rank, bounds, cutoffs, poly, a, b = _decode_input(value)
    basis = tuple(product(*(words(n) for n in cutoffs)))
    dimension = len(basis)
    work, composition_work = 0, 0
    if kind in {"right-law", "tensor-right-law"}:
        ab = tuple(x+y for x, y in zip(a, b))
        mab, w0 = _matrix({ab: Fraction(1)}, basis, cutoffs, "right")
        ma, w1 = _matrix({a: Fraction(1)}, basis, cutoffs, "right")
        mb, w2 = _matrix({b: Fraction(1)}, basis, cutoffs, "right")
        correct = value["order"] == "opposite"
        composed, composition_work = _compose(mb, ma) if correct else _compose(ma, mb)
        matrix = dict(mab)
        for key, coefficient in composed.items():
            _add(matrix, key, -coefficient)
        work = w0 + w1 + w2
    else:
        matrix, work = _matrix(poly, basis, cutoffs, "left")
        correct = True
    encoded = _encode_matrix(matrix)
    unit_column = [(i, c) for (i, j), c in sorted(matrix.items()) if j == 0]
    witness = None
    if unit_column:
        i, c = unit_column[0]
        witness = {"words": [list(w) for w in basis[i]], "coefficient": [c.numerator, c.denominator], "on_unit": True}
    sufficient = all(n >= d for n, d in zip(cutoffs, bounds))
    if not correct:
        status = "rejected-orientation"
    elif witness is not None:
        status = "nonzero-witness"
    elif sufficient:
        status = "exact-zero-with-degree-bound"
    else:
        status = "partial-cutoff"
    return {
        "schema": "Theory286RegularDefectCertificate-v1", "automatic_promotions": 0,
        "coefficient": "Q", "generator_convention": "abstract y_n=-e0^(n-1)e1",
        "status": status, "kind": kind, "cutoffs": list(cutoffs), "degree_bound": list(bounds),
        "bound_sufficient": sufficient, "orientation_valid": correct,
        "dimension": dimension, "basis": [[list(w) for w in v] for v in basis],
        "sparse_operator": encoded, "sparse_entry_count": len(matrix),
        "operator_sha256": sha256(json.dumps(encoded, separators=(",", ":")).encode()).hexdigest(),
        "witness": witness, "primitive_product_attempts": work,
        "matrix_composition_scalar_products": composition_work, "checker_calls": 1,
        "residual": [] if status in {"nonzero-witness", "exact-zero-with-degree-bound"} else (["restore opposite right-action order"] if not correct else ["increase each deficient cutoff to the independently supplied literal degree bound"]),
        "scope": "supplied finite rational algebra only; not a completed-series, Hodge or KZ certificate",
    }


def _request(job, arm):
    payload = {k: v for k, v in job.items() if k != "id"}
    bounds = job["degree_bound"]
    if arm == "augmentation":
        cutoffs = [0] * len(bounds)
    elif arm == "fixed-one":
        cutoffs = [1] * len(bounds)
    elif arm == "symmetric-min" and len(bounds) == 2:
        cutoffs = [min(bounds)] * 2
    else:
        cutoffs = list(bounds)
    payload["cutoffs"] = cutoffs
    if job["kind"] in {"right-law", "tensor-right-law"}:
        payload["order"] = "same" if arm == "wrong-right-order" else "opposite"
    return payload


def run_workload(design):
    """Explicit frozen-workload runner, not a default search policy."""
    results = []
    for arm in design["arms"]:
        runs = []
        for job in design["jobs"]:
            payload = _request(job, arm["id"])
            receipt = check_regular_defect(payload)
            receipt.pop("basis")
            receipt.pop("sparse_operator")
            runs.append({"job": job["id"], "literal_input": payload, "receipt": receipt})
        results.append({"arm": arm["id"], "checker_calls": sum(r["receipt"]["checker_calls"] for r in runs), "decisive_valid": sum(r["receipt"]["status"] in {"nonzero-witness", "exact-zero-with-degree-bound"} for r in runs), "runs": runs})
    feedback = []
    for jobid, parent in [("Q7-asymmetric-bidegree", "symmetric-min"), ("Q4-right-order", "wrong-right-order")]:
        job = next(j for j in design["jobs"] if j["id"] == jobid)
        payload = _request(job, "guarded-regular")
        receipt = check_regular_defect(payload)
        receipt.pop("basis")
        receipt.pop("sparse_operator")
        feedback.append({"job": jobid, "parent_arm": parent, "changed_recipe": payload, "receipt": receipt})
    return {"schema": "Theory286RegularWorkloadResult-v1", "automatic_promotions": 0, "arms": results, "feedback": feedback, "independent_mathematical_families": 1, "automatic_source_bindings": 0, "default_ranker_changed": False}


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path)
    parser.add_argument("--workload", type=Path)
    args = parser.parse_args()
    if (args.input is None) == (args.workload is None):
        parser.error("supply exactly one of --input or --workload")
    path = args.input or args.workload
    raw = path.read_bytes()
    try:
        result = check_regular_defect(json.loads(raw)) if args.input else run_workload(json.loads(raw))
    except (ValueError, TypeError, KeyError) as exc:
        print(json.dumps({"status": "rejected-input", "reason": str(exc), "automatic_promotions": 0}))
        raise SystemExit(2)
    result["input_sha256"] = sha256(raw).hexdigest()
    result["code_sha256"] = sha256(Path(__file__).read_bytes()).hexdigest()
    print(json.dumps(result, sort_keys=True, indent=2))
