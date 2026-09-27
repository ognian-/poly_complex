"""Bounded rational monomial-quiver regular receiver; pure checks, no atlas I/O.

Paths store traversal order. Algebra p*q traverses q then p. Sparse matrices
use columns; right multiplication is consequently an opposite action.
"""
from copy import deepcopy
from fractions import Fraction
from hashlib import sha256
import json


def _fields(value, names):
    if type(value) is not dict or set(value) != set(names):
        raise ValueError("missing or unexpected fields")


def _int(value, low, high):
    if type(value) is not int or not low <= value <= high:
        raise ValueError(f"expected literal integer in [{low},{high}]")
    return value


def _name(value):
    if (type(value) is not str or not 1 <= len(value) <= 24
            or not value.isascii() or not value.replace("_", "a").isalnum()):
        raise ValueError("expected short ASCII identifier")
    return value


def _list(value, low, high):
    if type(value) is not list or not low <= len(value) <= high:
        raise ValueError(f"expected literal list of length [{low},{high}]")
    return value


def _add(out, key, coefficient):
    if coefficient:
        out[key] = out.get(key, Fraction(0)) + coefficient
        if not out[key]:
            del out[key]


def _path(value, vertices, arrows):
    _fields(value, {"source", "target", "arrows"})
    source, target = _name(value["source"]), _name(value["target"])
    if source not in vertices or target not in vertices:
        raise ValueError("unknown path endpoint")
    word = tuple(_name(a) for a in _list(value["arrows"], 0, 12))
    current, weight = source, 0
    for aid in word:
        if aid not in arrows or arrows[aid]["source"] != current:
            raise ValueError("noncomposable literal path")
        current = arrows[aid]["target"]
        weight += arrows[aid]["weight"]
    if current != target:
        raise ValueError("path endpoint mismatch")
    if weight > 12:
        raise ValueError("literal path weight exceeds twelve")
    return (source, target, word), weight


def _quiver(value):
    _fields(value, {"vertices", "arrows", "relations"})
    vertices = tuple(_name(v) for v in _list(value["vertices"], 1, 4))
    if len(set(vertices)) != len(vertices):
        raise ValueError("duplicate vertex")
    arrows = {}
    for a in _list(value["arrows"], 0, 6):
        _fields(a, {"id", "source", "target", "weight"})
        aid = _name(a["id"])
        source, target = _name(a["source"]), _name(a["target"])
        if aid in arrows or source not in vertices or target not in vertices:
            raise ValueError("duplicate arrow or unknown endpoint")
        arrows[aid] = {"source": source, "target": target,
                       "weight": _int(a["weight"], 0, 3)}
    # Acyclic zero-weight subquiver is sufficient even with redundant ideals.
    reached = {v: set() for v in vertices}
    for a in arrows.values():
        if a["weight"] == 0:
            reached[a["source"]].add(a["target"])
    for middle in vertices:
        for source in vertices:
            if middle in reached[source]:
                reached[source].update(reached[middle])
    if any(v in reached[v] for v in vertices):
        raise ValueError("zero-weight directed cycle: finite-basis guard failed")
    relations = []
    for raw in _list(value["relations"], 0, 8):
        p, _ = _path(raw, vertices, arrows)
        if not p[2]:
            raise ValueError("relations must be nonempty paths")
        relations.append(p[2])
    return vertices, arrows, tuple(relations)


def _survives(word, relations):
    return not any(word[i:i + len(r)] == r
                   for r in relations for i in range(len(word) - len(r) + 1))


def _weight(path, arrows):
    return sum(arrows[a]["weight"] for a in path[2])


def _product(p, q, arrows, relations, cutoff):
    """Categorical product p*q (q first), including quotient zero."""
    if p[0] != q[1]:
        return None
    word = q[2] + p[2]
    if (sum(arrows[a]["weight"] for a in word) > cutoff
            or not _survives(word, relations)):
        return None
    return q[0], p[1], word


def _basis(vertices, arrows, relations, cutoff):
    # Iterative traversal makes every prefix paid. Zero-DAG gives termination.
    basis = [(v, v, ()) for v in vertices]
    weights, attempts, cursor = [0] * len(basis), 0, 0
    outgoing = {v: [] for v in vertices}
    for aid in sorted(arrows):
        outgoing[arrows[aid]["source"]].append(aid)
    while cursor < len(basis):
        source, target, word = basis[cursor]
        degree = weights[cursor]
        cursor += 1
        for aid in outgoing[target]:
            attempts += 1
            if attempts > 8192:
                raise ValueError("basis extension budget exceeded")
            d = degree + arrows[aid]["weight"]
            new = word + (aid,)
            if d <= cutoff and _survives(new, relations):
                basis.append((source, arrows[aid]["target"], new))
                weights.append(d)
                if len(basis) > 512:
                    raise ValueError("basis dimension exceeds 512")
    return tuple(sorted(basis, key=lambda p: (_weight(p, arrows), p))), attempts


def _matrix(poly, basis, arrows, relations, cutoff, side):
    index = {p: i for i, p in enumerate(basis)}
    matrix, attempts = {}, 0
    for column, q in enumerate(basis):
        for p, coefficient in poly.items():
            attempts += 1
            target = (_product(p, q, arrows, relations, cutoff) if side == "left"
                      else _product(q, p, arrows, relations, cutoff))
            if target is not None:
                _add(matrix, (index[target], column), coefficient)
    return matrix, attempts


def _compose(a, b):
    columns = {}
    for (i, j), c in a.items():
        columns.setdefault(j, []).append((i, c))
    answer, products = {}, 0
    for (j, k), d in b.items():
        for i, c in columns.get(j, []):
            products += 1
            if products > 262144:
                raise ValueError("composition product budget exceeded")
            _add(answer, (i, k), c * d)
    return answer, products


def _encoded_path(p):
    return {"source": p[0], "target": p[1], "arrows": list(p[2])}


def check_path_defect(value):
    """Pure finite native receiver. Malformed/oversized input raises ValueError.

    A nonzero operator coefficient is always sound. A zero requires both
    literal-degree adequacy and all relevant vertex projectives. This is a
    sufficient, not necessary, coverage condition. Monomial reduction is exact.
    """
    if type(value) is not dict or type(value.get("kind")) is not str:
        raise ValueError("input must be a literal request")
    kind = value["kind"]
    if kind not in {"polynomial", "right-law"}:
        raise ValueError("unsupported construction kind")
    fields = {"kind", "coefficient", "quiver", "cutoff", "degree_bound", "side", "projectives"}
    _fields(value, fields | ({"terms"} if kind == "polynomial" else {"a", "b", "order"}))
    if type(value["coefficient"]) is not str or value["coefficient"] != "Q":
        raise ValueError("coefficient must be exactly Q")
    vertices, arrows, relations = _quiver(value["quiver"])
    cutoff, bound = _int(value["cutoff"], 0, 6), _int(value["degree_bound"], 0, 12)
    side = value["side"]
    if type(side) is not str or side not in {"left", "right"}:
        raise ValueError("side must be left or right")
    selected = tuple(_name(v) for v in _list(value["projectives"], 1, 4))
    if len(set(selected)) != len(selected) or any(v not in vertices for v in selected):
        raise ValueError("projectives must be distinct declared vertices")
    poly, support_vertices, correct = {}, set(), True
    if kind == "polynomial":
        for term in _list(value["terms"], 0, 32):
            _fields(term, {"source", "target", "arrows", "coefficient"})
            p, degree = _path({k: term[k] for k in ("source", "target", "arrows")}, vertices, arrows)
            raw = _list(term["coefficient"], 2, 2)
            c = Fraction(_int(raw[0], -128, 128), _int(raw[1], 1, 32))
            # Validate raw support even for cancelled/zero/killed terms.
            if degree > bound:
                raise ValueError("degree bound underestimates a literal term")
            support_vertices.add(p[0] if side == "left" else p[1])
            _add(poly, p, c)
    else:
        if side != "right":
            raise ValueError("right-law requires right side")
        if type(value["order"]) is not str or value["order"] not in {"opposite", "same"}:
            raise ValueError("right order must be opposite or same")
        a, da = _path(value["a"], vertices, arrows)
        b, db = _path(value["b"], vertices, arrows)
        if da + db > bound:
            raise ValueError("degree bound underestimates product operands")
        support_vertices.update((a[1], b[1]))
        correct = value["order"] == "opposite"
    full_basis, basis_attempts = _basis(vertices, arrows, relations, cutoff)
    endpoint = 0 if side == "left" else 1
    basis = tuple(p for p in full_basis if p[endpoint] in selected)
    composition_work = 0
    if kind == "polynomial":
        matrix, work = _matrix(poly, basis, arrows, relations, cutoff, side)
    else:
        ab = _product(a, b, arrows, relations, cutoff)
        mab, w0 = _matrix({ab: Fraction(1)} if ab is not None else {}, basis, arrows, relations, cutoff, "right")
        ma, w1 = _matrix({a: Fraction(1)}, basis, arrows, relations, cutoff, "right")
        mb, w2 = _matrix({b: Fraction(1)}, basis, arrows, relations, cutoff, "right")
        composed, composition_work = _compose(mb, ma) if correct else _compose(ma, mb)
        matrix = dict(mab)
        for key, c in composed.items():
            _add(matrix, key, -c)
        work = w0 + w1 + w2
    encoded = [[i, j, [c.numerator, c.denominator]] for (i, j), c in sorted(matrix.items())]
    witness = None
    if matrix:
        (i, j), c = next(iter(sorted(matrix.items())))
        witness = {"input_path": _encoded_path(basis[j]), "output_path": _encoded_path(basis[i]),
                   "coefficient": [c.numerator, c.denominator], "input_is_idempotent": not basis[j][2]}
    sufficient, coverage = cutoff >= bound, support_vertices.issubset(selected)
    debts = []
    if not correct:
        status, debts = "rejected-orientation", ["restore opposite right composition"]
    elif witness is not None:
        status = "nonzero-witness"
    else:
        if not sufficient:
            debts.append("cutoff below supplied literal degree bound")
        if not coverage:
            debts.append("required source/target vertex projectives omitted")
        status = "partial-receiver" if debts else "exact-zero-with-bound-and-coverage"
    return {"schema": "Theory287PathDefectCertificate-v1", "automatic_promotions": 0,
            "status": status, "kind": kind, "coefficient": "Q", "side": side,
            "cutoff": cutoff, "degree_bound": bound, "bound_sufficient": sufficient,
            "projectives": list(selected), "coverage_sufficient": coverage,
            "orientation_valid": correct, "residual": debts,
            "dimension": len(basis), "full_algebra_dimension": len(full_basis),
            "basis": [_encoded_path(p) for p in basis], "sparse_operator": encoded,
            "operator_sha256": sha256(json.dumps(encoded, separators=(",", ":")).encode()).hexdigest(),
            "witness": witness, "basis_extension_attempts": basis_attempts,
            "primitive_product_attempts": work, "composition_scalar_products": composition_work,
            "checker_calls": 1,
            "scope": "supplied finite Q monomial-quiver quotient; not a native Hodge or completed-series certificate"}


def _request(design, job, arm):
    value = {k: deepcopy(v) for k, v in job.items() if k not in {"id", "relations"}}
    value.update(coefficient="Q", quiver=deepcopy(design["quiver"]),
                 cutoff=0 if arm == "cutoff-zero" else job["degree_bound"],
                 projectives=["E"] if arm == "single-E-projective" else list(design["quiver"]["vertices"]))
    value["quiver"]["relations"] = deepcopy(job.get("relations", []))
    if job["kind"] == "right-law":
        value["order"] = "same" if arm == "wrong-variance" else "opposite"
    if arm == "erase-vertices":
        value["quiver"]["vertices"] = ["E"]
        value["projectives"] = ["E"]
        for p in value["quiver"]["arrows"] + value["quiver"]["relations"] + value.get("terms", []):
            p["source"] = p["target"] = "E"
        for key in ("a", "b"):
            if key in value:
                value[key]["source"] = value[key]["target"] = "E"
    return value


def _probe(value):
    try:
        receipt = check_path_defect(value)
    except ValueError as exc:
        return {"status": "rejected-input", "reason": str(exc), "checker_calls": 1,
                "automatic_promotions": 0}
    receipt.pop("basis")
    receipt.pop("sparse_operator")
    return receipt


def run_workload(design):
    """Authored frozen panel, never a ranking or automatic source-binding path."""
    arms = []
    for arm in design["arms"]:
        runs = []
        for job in design["jobs"]:
            payload = _request(design, job, arm["id"])
            runs.append({"job": job["id"], "literal_input": payload,
                         "changed_receiver": arm["id"] == "erase-vertices", "receipt": _probe(payload)})
        arms.append({"arm": arm["id"], "checker_calls": len(runs), "runs": runs})
    feedback = []
    for item in design["feedback"]:
        job = next(j for j in design["jobs"] if j["id"] == item["job"])
        payload = _request(design, job, "guarded-projectives")
        before = next(r["receipt"] for a in arms if a["arm"] == item["parent_arm"]
                      for r in a["runs"] if r["job"] == item["job"])
        feedback.append({**item, "before": before, "changed_recipe": payload, "after": _probe(payload)})
    return {"schema": "Theory287PathWorkloadResult-v1", "automatic_promotions": 0,
            "arms": arms, "feedback": feedback, "checker_calls": sum(a["checker_calls"] for a in arms) + len(feedback),
            "mathematical_family_count": 1, "independent_holdout": False,
            "default_ranker_changed": False, "automatic_source_bindings": 0}


if __name__ == "__main__":
    import argparse
    from pathlib import Path
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path)
    group.add_argument("--workload", type=Path)
    args = parser.parse_args()
    raw = json.loads((args.input or args.workload).read_text())
    print(json.dumps(check_path_defect(raw) if args.input else run_workload(raw), indent=2, sort_keys=True))
