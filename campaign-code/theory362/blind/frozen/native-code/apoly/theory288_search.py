"""Pure bounded central-dual-number extension of a weighted monomial quiver.

Raw paths retain per-vertex epsilon loops. Exact normal forms are (p, bit),
where p is a surviving base path and bit is 0 or 1. No general rewriting,
source binding, filesystem access, learned policy, or atlas promotion occurs
in check_dual_path_defect. Lists are traversal order; p*q traverses q first.
"""
from copy import deepcopy
from fractions import Fraction
from hashlib import sha256
import json

try:
    from .theory287_search import (
        _fields, _int, _name, _list, _add, _path, _quiver, _basis,
        _survives, _compose,
    )
except ImportError:
    from theory287_search import (
        _fields, _int, _name, _list, _add, _path, _quiver, _basis,
        _survives, _compose,
    )


def _receiver(value):
    _fields(value, {"presentation", "base_quiver", "epsilon_loops"})
    if type(value["presentation"]) is not str or value["presentation"] != "central-dual-number":
        raise ValueError("only the certified central-dual-number presentation is supported")
    vertices, base_arrows, relations = _quiver(value["base_quiver"])
    arrows, loops, covered = dict(base_arrows), set(), set()
    for loop in _list(value["epsilon_loops"], len(vertices), len(vertices)):
        _fields(loop, {"id", "vertex"})
        aid, vertex = _name(loop["id"]), _name(loop["vertex"])
        if vertex not in vertices or vertex in covered or aid in arrows:
            raise ValueError("epsilon loops must bijectively cover vertices with fresh IDs")
        covered.add(vertex)
        loops.add(aid)
        arrows[aid] = {"source": vertex, "target": vertex, "weight": 0}
    return vertices, base_arrows, arrows, relations, loops


def _normal(path, loops, relations):
    epsilon_count = sum(a in loops for a in path[2])
    word = tuple(a for a in path[2] if a not in loops)
    if epsilon_count >= 2 or not _survives(word, relations):
        return None
    return path[0], path[1], word, epsilon_count


def _product(p, q, arrows, relations, cutoff):
    """Normal-form categorical product p*q (q first), or quotient zero."""
    if p is None or q is None or p[0] != q[1] or p[3] + q[3] >= 2:
        return None
    word = q[2] + p[2]
    if sum(arrows[a]["weight"] for a in word) > cutoff or not _survives(word, relations):
        return None
    return q[0], p[1], word, p[3] + q[3]


def _matrix(poly, basis, arrows, relations, cutoff, side, observer):
    index = {p: i for i, p in enumerate(basis)}
    matrix, attempts = {}, 0
    for column, q in enumerate(basis):
        for p, coefficient in poly.items():
            attempts += 1
            # Quotient modules factor through B/(epsilon); their epsilon action
            # is zero, not an unregistered cast to another coefficient ring.
            if observer == "augmentation" and p[3]:
                continue
            target = (_product(p, q, arrows, relations, cutoff) if side == "left"
                      else _product(q, p, arrows, relations, cutoff))
            if target is not None:
                _add(matrix, (index[target], column), coefficient)
    return matrix, attempts


def _encoded(p):
    return {"source": p[0], "target": p[1], "base_arrows": list(p[2]), "epsilon": p[3]}


def _poly_encoded(poly):
    return [{**_encoded(p), "coefficient": [c.numerator, c.denominator]}
            for p, c in sorted(poly.items())]


def check_dual_path_defect(value):
    """Strict, pure, exact finite receiver certificate; invalid inputs raise.

The status concerns the selected action observer, not the optimal polynomial
decision available from the separately returned exact normal form. Any
nonzero operator witnesses a nonzero element. A zero regular operator is a
separation certificate only with the declared degree and projective coverage.
Augmentation-only zero never asserts a zero element of B.
"""
    if type(value) is not dict or type(value.get("kind")) is not str:
        raise ValueError("input must be a literal request")
    kind = value["kind"]
    if kind not in {"polynomial", "right-law"}:
        raise ValueError("unsupported construction kind")
    common = {"kind", "coefficient", "receiver", "cutoff", "degree_bound",
              "side", "projectives", "observer"}
    _fields(value, common | ({"terms"} if kind == "polynomial" else {"a", "b", "order"}))
    if type(value["coefficient"]) is not str or value["coefficient"] != "Q":
        raise ValueError("coefficient must be exactly Q")
    vertices, arrows, all_arrows, relations, loops = _receiver(value["receiver"])
    cutoff = _int(value["cutoff"], 0, 6)
    bound = _int(value["degree_bound"], 0, 12)
    side, observer = value["side"], value["observer"]
    if type(side) is not str or side not in {"left", "right"}:
        raise ValueError("side must be left or right")
    if type(observer) is not str or observer not in {"regular", "augmentation"}:
        raise ValueError("observer must be regular or augmentation")
    selected = tuple(_name(v) for v in _list(value["projectives"], 1, 4))
    if len(set(selected)) != len(selected) or any(v not in vertices for v in selected):
        raise ValueError("projectives must be distinct declared vertices")
    poly, support, correct, normal_work = {}, set(), True, 0
    operands = None
    if kind == "polynomial":
        for term in _list(value["terms"], 0, 32):
            _fields(term, {"source", "target", "arrows", "coefficient"})
            raw, degree = _path({k: term[k] for k in ("source", "target", "arrows")}, vertices, all_arrows)
            pair = _list(term["coefficient"], 2, 2)
            c = Fraction(_int(pair[0], -128, 128), _int(pair[1], 1, 32))
            # Literal obligations precede cancellation, nilpotence and quotient.
            if degree > bound:
                raise ValueError("degree bound underestimates a literal term")
            support.add(raw[0] if side == "left" else raw[1])
            normal_work += len(raw[2])
            p = _normal(raw, loops, relations)
            if p is not None:
                _add(poly, p, c)
    else:
        if side != "right":
            raise ValueError("right-law requires right side")
        if type(value["order"]) is not str or value["order"] not in {"opposite", "same"}:
            raise ValueError("right order must be opposite or same")
        raw_a, da = _path(value["a"], vertices, all_arrows)
        raw_b, db = _path(value["b"], vertices, all_arrows)
        if da + db > bound:
            raise ValueError("degree bound underestimates product operands")
        support.update((raw_a[1], raw_b[1]))
        normal_work = len(raw_a[2]) + len(raw_b[2])
        a, b = _normal(raw_a, loops, relations), _normal(raw_b, loops, relations)
        operands = {"a": _encoded(a) if a else None, "b": _encoded(b) if b else None}
        correct = value["order"] == "opposite"
    base_basis, basis_attempts = _basis(vertices, arrows, relations, cutoff)
    if 2 * len(base_basis) > 512:
        raise ValueError("dual algebra basis dimension exceeds 512")
    full_basis = tuple((*p, bit) for p in base_basis for bit in (0, 1))
    endpoint = 0 if side == "left" else 1
    basis = tuple(p for p in full_basis if p[endpoint] in selected
                  and (observer == "regular" or p[3] == 0))
    composition_work = 0
    if kind == "polynomial":
        matrix, work = _matrix(poly, basis, arrows, relations, cutoff, side, observer)
    else:
        ab = _product(a, b, arrows, relations, cutoff)
        singleton = lambda p: {p: Fraction(1)} if p is not None else {}
        mab, w0 = _matrix(singleton(ab), basis, arrows, relations, cutoff, "right", observer)
        ma, w1 = _matrix(singleton(a), basis, arrows, relations, cutoff, "right", observer)
        mb, w2 = _matrix(singleton(b), basis, arrows, relations, cutoff, "right", observer)
        composed, composition_work = _compose(mb, ma) if correct else _compose(ma, mb)
        matrix = dict(mab)
        for key, coefficient in composed.items():
            _add(matrix, key, -coefficient)
        work = w0 + w1 + w2
    encoded = [[i, j, [c.numerator, c.denominator]] for (i, j), c in sorted(matrix.items())]
    witness = None
    if matrix:
        (i, j), c = next(iter(sorted(matrix.items())))
        witness = {"input_normal_path": _encoded(basis[j]), "output_normal_path": _encoded(basis[i]),
                   "coefficient": [c.numerator, c.denominator],
                   "input_is_idempotent": not basis[j][2] and basis[j][3] == 0}
    sufficient, coverage = cutoff >= bound, support.issubset(selected)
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
        if observer != "regular":
            debts.append("augmentation module annihilates the nonzero epsilon ideal")
        status = "partial-receiver" if debts else "exact-zero-with-bound-and-coverage"
    return {"schema": "Theory288DualPathDefectCertificate-v1", "automatic_promotions": 0,
            "status": status, "kind": kind, "coefficient": "Q", "side": side,
            "observer": observer, "cutoff": cutoff, "degree_bound": bound,
            "bound_sufficient": sufficient, "coverage_sufficient": coverage,
            "faithful_family": observer == "regular" and set(selected) == set(vertices),
            "regular_family_eligible": observer == "regular", "orientation_valid": correct,
            "projectives": list(selected), "residual": debts,
            "normal_form_terms": _poly_encoded(poly) if kind == "polynomial" else None,
            "normal_form_zero": not poly if kind == "polynomial" else None,
            "normal_operands": operands,
            "dimension": len(basis), "base_algebra_dimension": len(base_basis),
            "full_algebra_dimension": len(full_basis), "basis": [_encoded(p) for p in basis],
            "sparse_operator": encoded, "witness": witness,
            "operator_sha256": sha256(json.dumps(encoded, separators=(",", ":")).encode()).hexdigest(),
            "receiver_sha256": sha256(json.dumps(value["receiver"], sort_keys=True, separators=(",", ":")).encode()).hexdigest(),
            "normalization_arrow_visits": normal_work, "basis_extension_attempts": basis_attempts,
            "primitive_product_attempts": work, "composition_scalar_products": composition_work,
            "checker_calls": 1,
            "scope": "supplied Q central dual-number path quotient; not a Hodge, conormal, or infinite-series input certificate"}


def _request(design, job, arm):
    payload = {k: deepcopy(v) for k, v in job.items()
               if k not in {"id", "relations", "extra_base_arrow"}}
    receiver = deepcopy(design["receiver"])
    receiver["base_quiver"]["relations"] = deepcopy(job.get("relations", []))
    if "extra_base_arrow" in job:
        receiver["base_quiver"]["arrows"].append(deepcopy(job["extra_base_arrow"]))
    payload.update(coefficient="Q", receiver=receiver,
                   cutoff=0 if arm == "cutoff-zero" else job["degree_bound"],
                   projectives=["E"] if arm == "single-E-projective" else list(receiver["base_quiver"]["vertices"]),
                   observer="augmentation" if arm == "augmentation-only" else "regular")
    if payload["kind"] == "right-law":
        payload["order"] = "same" if arm == "wrong-variance" else "opposite"
    return payload


def _probe(payload):
    try:
        result = check_dual_path_defect(payload)
    except ValueError as exc:
        return {"status": "rejected-input", "reason": str(exc), "checker_calls": 1,
                "automatic_promotions": 0}
    # Literal inputs plus deterministic code preserve full-column reconstruction.
    result.pop("basis")
    result.pop("sparse_operator")
    return result


def run_workload(design):
    """Explicit authored frozen panel; not a default ranker or source binder."""
    arms = []
    for arm in design["arms"]:
        runs = []
        for job in design["jobs"]:
            payload = _request(design, job, arm["id"])
            runs.append({"job": job["id"], "literal_input": payload, "receipt": _probe(payload)})
        counts = {}
        for run in runs:
            status = run["receipt"]["status"]
            counts[status] = counts.get(status, 0) + 1
        arms.append({"arm": arm["id"], "checker_calls": len(runs), "status_counts": counts, "runs": runs})
    feedback = []
    for item in design["feedback"]:
        job = next(j for j in design["jobs"] if j["id"] == item["job"])
        before = next(r["receipt"] for a in arms if a["arm"] == item["parent_arm"]
                      for r in a["runs"] if r["job"] == item["job"])
        payload = _request(design, job, "guarded-regular")
        feedback.append({**item, "before": before, "changed_recipe": payload, "after": _probe(payload)})
    return {"schema": "Theory288DualPathWorkloadResult-v1", "automatic_promotions": 0,
            "arms": arms, "feedback": feedback,
            "checker_calls": sum(a["checker_calls"] for a in arms) + len(feedback),
            "mathematical_family_count": 1, "independent_holdout": False,
            "learned_policy": False, "default_ranker_changed": False,
            "automatic_source_bindings": 0,
            "warning": "observer statuses are conservative; exact returned normal forms also supply direct algebraic evidence"}


if __name__ == "__main__":
    import argparse
    from pathlib import Path
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path)
    group.add_argument("--workload", type=Path)
    args = parser.parse_args()
    raw = json.loads((args.input or args.workload).read_text())
    print(json.dumps(check_dual_path_defect(raw) if args.input else run_workload(raw), indent=2, sort_keys=True))
