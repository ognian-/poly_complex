"""Finite, supplied-input constructors; no atlas lookup and no promotion.

Matrices are row-major. Boundaries[d-1] is C_d -> C_(d-1).
Only ``construct`` converts input errors into a rejected envelope. Internal
postcondition failures remain exceptions, never mathematical obstructions.
"""
from __future__ import annotations

from collections import deque
import ast
from dataclasses import dataclass
from fractions import Fraction as Q
import hashlib
from itertools import product
import json
from math import prod
from pathlib import Path
import re


class GuardError(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise GuardError(message)


def integer(value):
    require(type(value) is int, "integer required; booleans are not integers")
    return value


def rational(value):
    if type(value) is int:
        return Q(value)
    if type(value) is str and re.fullmatch(r"-?\d+(?:/[1-9]\d*)?", value):
        return Q(value)
    raise GuardError("exact integer or rational string required; no floats or booleans")


def fields(value, names):
    require(type(value) is dict and set(value) == set(names.split()),
            "payload fields must be exactly: " + names)


def sequence(value, message="JSON array required"):
    require(type(value) is list, message)
    return value


@dataclass(frozen=True)
class Matrix:
    rows: int
    cols: int
    data: tuple

    def __mul__(self, other):
        assert self.cols == other.rows
        return Matrix(self.rows, other.cols, tuple(tuple(
            sum((self.data[i][k] * other.data[k][j] for k in range(self.cols)), Q(0))
            for j in range(other.cols)) for i in range(self.rows)))

    def __add__(self, other):
        assert (self.rows, self.cols) == (other.rows, other.cols)
        return Matrix(self.rows, self.cols, tuple(tuple(a+b for a,b in zip(x,y))
                                                 for x,y in zip(self.data,other.data)))

    def __neg__(self):
        return Matrix(self.rows, self.cols, tuple(tuple(-a for a in x) for x in self.data))

    def column(self, j):
        return tuple(row[j] for row in self.data)

    def encoded(self, integral=False):
        if integral:
            assert all(x.denominator == 1 for row in self.data for x in row)
        return [[int(x) if integral else str(x) for x in row] for row in self.data]


def zero(rows, cols):
    return Matrix(rows, cols, tuple(tuple(Q(0) for _ in range(cols)) for _ in range(rows)))


def identity(n):
    return Matrix(n, n, tuple(tuple(Q(i == j) for j in range(n)) for i in range(n)))


def matrix(raw, rows, cols, integral=False):
    sequence(raw)
    require(len(raw) == rows, "matrix row count mismatch")
    data = []
    for row in raw:
        sequence(row)
        require(len(row) == cols, "matrix column count mismatch")
        data.append(tuple(Q(integer(x)) if integral else rational(x) for x in row))
    return Matrix(rows, cols, tuple(data))


def columns(vectors, rows):
    assert all(len(v) == rows for v in vectors)
    return Matrix(rows, len(vectors), tuple(tuple(v[i] for v in vectors) for i in range(rows)))


def rref(a):
    data = [list(row) for row in a.data]
    pivots = []
    for j in range(a.cols):
        k = len(pivots)
        pivot = next((i for i in range(k, a.rows) if data[i][j]), None)
        if pivot is None:
            continue
        data[k], data[pivot] = data[pivot], data[k]
        scale = data[k][j]
        data[k] = [x / scale for x in data[k]]
        for i in range(a.rows):
            if i != k:
                scale = data[i][j]
                data[i] = [x-scale*y for x,y in zip(data[i], data[k])]
        pivots.append(j)
    return Matrix(a.rows, a.cols, tuple(map(tuple, data))), pivots


def inverse(a):
    assert a.rows == a.cols
    n = a.rows
    augmented = Matrix(n, 2*n, tuple(a.data[i]+identity(n).data[i] for i in range(n)))
    reduced, pivots = rref(augmented)
    assert pivots == list(range(n))
    return Matrix(n, n, tuple(row[n:] for row in reduced.data))


def nullspace(a):
    reduced, pivots = rref(a)
    vectors = []
    for j in range(a.cols):
        if j in pivots:
            continue
        vector = [Q(0)] * a.cols
        vector[j] = Q(1)
        for i, pivot in enumerate(pivots):
            vector[pivot] = -reduced.data[i][j]
        vectors.append(tuple(vector))
    return vectors


def chain(raw, coefficient):
    fields(raw, "ranks boundaries coefficient")
    require(raw["coefficient"] == coefficient, "coefficient mismatch: expected " + coefficient)
    ranks = sequence(raw["ranks"])
    require(bool(ranks), "include degree zero, even for the zero complex")
    require(all(integer(n) >= 0 for n in ranks), "nonnegative finite ranks required")
    boundaries = sequence(raw["boundaries"])
    require(len(boundaries) == len(ranks)-1, "one boundary per positive degree required")
    ds = [zero(0, ranks[0])] + [matrix(raw, ranks[d-1], ranks[d], coefficient == "Z")
              for d,raw in enumerate(boundaries, 1)] + [zero(ranks[-1], 0)]
    for d in range(2, len(ranks)):
        require(ds[d-1]*ds[d] == zero(ranks[d-2], ranks[d]), "boundary does not square to zero")
    return ranks, ds


def quotient_descent(payload):
    fields(payload, "quotient target_size operation")
    q = sequence(payload["quotient"])
    m = integer(payload["target_size"])
    require(m > 0 and bool(q), "nonempty source and target required")
    require(all(0 <= integer(t) < m for t in q), "quotient target outside carrier")
    require(set(q) == set(range(m)), "quotient must be surjective onto supplied target")
    operation = sequence(payload["operation"])
    n = len(q)
    require(len(operation) == n, "operation table row count mismatch")
    for row in operation:
        sequence(row)
        require(len(row) == n and all(0 <= integer(v) < n for v in row),
                "operation must be a closed square table")
    fibres = [[] for _ in range(m)]
    for i,t in enumerate(q):
        fibres[t].append(i)
    relation, table, defect = [], [], None
    for a in range(m):
        row = []
        for b in range(m):
            output_fibres = {}
            for x,y in product(fibres[a], fibres[b]):
                output_fibres.setdefault(q[operation[x][y]], []).append([x,y])
            outputs = sorted(output_fibres)
            relation.append({"inputs": [a,b], "outputs": outputs,
                "fibres": [{"output": t, "witnesses": output_fibres[t]} for t in outputs]})
            row.append(outputs[0])
            if len(outputs) > 1 and defect is None:
                defect = {"inputs": [a,b], "representative_pairs":
                          [output_fibres[t][0] for t in outputs[:2]], "outputs": outputs[:2]}
        table.append(row)
    return {"status": "constructed", "coefficient": "finite sets", "relation": relation,
            "witness_count": n*n, "functional_descent": defect is None,
            "operation": table if defect is None else None, "congruence_defect": defect,
            "receiver": "binary operation" if defect is None else "witnessed binary relation"}


def signed_chain_fold(payload):
    fields(payload, "source target targets signs coefficient")
    require(payload["coefficient"] == "Z", "signed fold constructor is integral")
    sr, sd = chain(payload["source"], "Z")
    tr, td = chain(payload["target"], "Z")
    require(len(sr) == len(tr), "source and target must have same displayed degree range")
    targets, signs = sequence(payload["targets"]), sequence(payload["signs"])
    require(len(targets) == len(signs) == len(sr), "one signed fold in every degree required")
    maps, inclusions, selectors, base_rows, kernel_ranks = [], [], [], [], []
    for d,n in enumerate(sr):
        ts, ss = sequence(targets[d]), sequence(signs[d])
        require(len(ts) == len(ss) == n, "signed fold column count mismatch")
        require(all(0 <= integer(t) < tr[d] for t in ts), "fold target outside carrier")
        require(all(integer(s) in (-1,1) for s in ss), "orientation coefficients must be units +1/-1")
        require(set(ts) == set(range(tr[d])), "degreewise surjectivity required")
        maps.append(columns([tuple(Q(ss[j] if i == ts[j] else 0) for i in range(tr[d]))
                             for j in range(n)], tr[d]))
        bases = [ts.index(t) for t in range(tr[d])]
        others = [j for j in range(n) if j not in bases]
        vectors = []
        for j in others:
            v = [Q(0)] * n
            v[j], v[bases[ts[j]]] = Q(1), Q(-ss[j]*ss[bases[ts[j]]])
            vectors.append(tuple(v))
        inclusions.append(columns(vectors, n))
        selectors.append(Matrix(len(others), n, tuple(identity(n).data[j] for j in others)))
        base_rows.append(bases)
        kernel_ranks.append(len(others))
        assert maps[-1]*inclusions[-1] == zero(tr[d], len(others))
        assert selectors[-1]*inclusions[-1] == identity(len(others))
    for d in range(1, len(sr)):
        require(maps[d-1]*sd[d] == td[d]*maps[d], "signed fold square does not commute")
    kd = []
    for d in range(1, len(sr)):
        delta = selectors[d-1]*sd[d]*inclusions[d]
        assert inclusions[d-1]*delta == sd[d]*inclusions[d]
        kd.append(delta)
    kernel = {"ranks": kernel_ranks, "boundaries": [a.encoded(True) for a in kd], "coefficient": "Z"}
    chain(kernel, "Z")
    return {"status": "constructed", "coefficient": "Z", "kernel": kernel,
            "inclusion": [a.encoded(True) for a in inclusions],
            "fold": [a.encoded(True) for a in maps], "fibre_bases": base_rows,
            "rank_conservation": [sr[d] == tr[d]+kernel_ranks[d] for d in range(len(sr))],
            "basis_canonical": False, "kernel_subcomplex_canonical_for_supplied_map": True}


def rational_chain_contraction(payload):
    ranks, ds = chain(payload, "Q")
    changes, inverses, betti, boundary_ranks, lift_ranks = [], [], [], [], []
    for d,n in enumerate(ranks):
        _, incoming_pivots = rref(ds[d+1])
        boundary = [ds[d+1].column(j) for j in incoming_pivots]
        basis, homology = list(boundary), []
        for v in nullspace(ds[d]):
            if len(rref(columns(basis+[v], n))[1]) > len(basis):
                basis.append(v)
                homology.append(v)
        _, outgoing_pivots = rref(ds[d])
        lifts = [identity(n).column(j) for j in outgoing_pivots]
        change = columns(basis+lifts, n)
        assert change.cols == n
        changes.append(change)
        inverses.append(inverse(change))
        betti.append(len(homology))
        boundary_ranks.append(len(boundary))
        lift_ranks.append(len(lifts))
    inclusions, projections, homotopies = [], [], []
    for d,n in enumerate(ranks):
        b, h = boundary_ranks[d], betti[d]
        inclusions.append(columns([changes[d].column(j) for j in range(b,b+h)], n))
        projections.append(Matrix(h,n,tuple(inverses[d].data[j] for j in range(b,b+h))))
        if d == len(ranks)-1:
            homotopies.append(zero(0,n))
        else:
            # The incoming column basis was selected from the same pivot
            # columns whose standard vectors form the next degree's lifts.
            next_lift_start = boundary_ranks[d+1]+betti[d+1]
            lifts = columns([changes[d+1].column(j) for j in
                             range(next_lift_start, ranks[d+1])], ranks[d+1])
            b_projection = Matrix(b,n,tuple(inverses[d].data[j] for j in range(b)))
            homotopies.append(lifts*b_projection)
    for d,n in enumerate(ranks):
        i,p,h = inclusions[d], projections[d], homotopies[d]
        assert p*i == identity(betti[d])
        previous = zero(n,n) if d == 0 else homotopies[d-1]*ds[d]
        assert identity(n)+(-(i*p)) == ds[d+1]*h+previous
        assert ds[d]*i == zero(ds[d].rows, betti[d])
        assert p*ds[d+1] == zero(betti[d], ds[d+1].cols)
        assert h*i == zero(h.rows, betti[d])
        if d+1 < len(ranks):
            assert projections[d+1]*h == zero(betti[d+1],n)
            assert homotopies[d+1]*h == zero(homotopies[d+1].rows,n)
        assert n == boundary_ranks[d]+betti[d]+lift_ranks[d]
    return {"status": "constructed", "coefficient": "Q", "homology_ranks": betti,
            "homology_complex": {"ranks": betti, "boundaries": [zero(betti[d-1],betti[d]).encoded()
                                  for d in range(1,len(betti))], "coefficient": "Q"},
            "inclusion": [a.encoded() for a in inclusions],
            "projection": [a.encoded() for a in projections],
            "homotopy": [a.encoded() for a in homotopies],
            "boundary_ranks": boundary_ranks, "lift_ranks": lift_ranks,
            "decomposition": [a.encoded() for a in changes],
            "sdr_equations_checked": True, "canonical": False,
            "integral_torsion_claim": False}


def rational_hall_transport(payload):
    fields(payload, "left right support")
    left = list(map(rational, sequence(payload["left"])))
    right = list(map(rational, sequence(payload["right"])))
    require(all(x >= 0 for x in left+right), "nonnegative marginals required")
    mass = sum(left, Q(0))
    require(mass == sum(right, Q(0)), "equal total mass required")
    edges = []
    for edge in sequence(payload["support"]):
        sequence(edge)
        require(len(edge) == 2, "each support edge has two endpoints")
        i,j = map(integer, edge)
        require(0 <= i < len(left) and 0 <= j < len(right), "support outside carrier")
        edges.append((i,j))
    require(len(set(edges)) == len(edges), "duplicate support edges are not distinct channels")
    edges.sort()
    m,n = len(left),len(right)
    source, sink, size = m+n, m+n+1, m+n+2
    residual = [[Q(0)]*size for _ in range(size)]
    for i,a in enumerate(left): residual[source][i] = a
    for i,j in edges: residual[i][m+j] = mass
    for j,b in enumerate(right): residual[m+j][sink] = b
    flow, augmentations = Q(0), 0
    while True:
        parent = {source: None}
        queue = deque([source])
        while queue:
            u = queue.popleft()
            for v in range(size):
                if residual[u][v] > 0 and v not in parent:
                    parent[v] = u
                    queue.append(v)
        if sink not in parent:
            break
        path, v = [], sink
        while parent[v] is not None:
            u = parent[v]
            path.append((u,v))
            v = u
        amount = min(residual[u][v] for u,v in path)
        for u,v in path:
            residual[u][v] -= amount
            residual[v][u] += amount
        flow += amount
        augmentations += 1
    weights = [{"edge": [i,j], "weight": str(residual[m+j][i])} for i,j in edges]
    if flow == mass:
        assert all(sum((residual[m+j][i] for j in range(n)), Q(0)) == left[i] for i in range(m))
        assert all(sum((residual[m+j][i] for i in range(m)), Q(0)) == right[j] for j in range(n))
        return {"status": "constructed", "coefficient": "Q_nonnegative", "weights": weights,
                "flow_value": str(flow), "augmentations": augmentations, "marginals_recovered": True}
    subset = [i for i in range(m) if i in parent]
    neighbors = sorted({j for i,j in edges if i in subset})
    slack = sum((right[j] for j in neighbors),Q(0))-sum((left[i] for i in subset),Q(0))
    assert slack < 0
    assert mass+slack == flow
    return {"status": "obstructed", "coefficient": "Q_nonnegative", "weights": None,
            "partial_flow": weights, "flow_value": str(flow), "augmentations": augmentations,
            "cut": {"subset": subset, "neighbors": neighbors, "slack": str(slack),
                    "capacity": str(flow)}, "obstruction_scope": "supplied support and marginals"}


def finite_affine_lift(payload):
    fields(payload, "source_moduli target_moduli matrix rhs enumeration_budget")
    sm,tm = sequence(payload["source_moduli"]),sequence(payload["target_moduli"])
    require(all(integer(n)>0 for n in sm+tm), "positive moduli required")
    a = matrix(payload["matrix"], len(tm),len(sm),True)
    rhs = sequence(payload["rhs"])
    require(len(rhs) == len(tm), "target vector shape mismatch")
    rhs = tuple(integer(v)%n for v,n in zip(rhs,tm))
    budget = integer(payload["enumeration_budget"])
    require(budget >= 0, "nonnegative enumeration budget required")
    require(all(int(a.data[j][i])*sm[i] % tm[j] == 0 for j in range(len(tm)) for i in range(len(sm))),
            "matrix does not define a homomorphism on the supplied cyclic products")
    size = prod(sm)
    if size > budget:
        return {"status": "budget-stop", "coefficient": "finite abelian groups",
                "required_source_elements": size, "enumeration_budget": budget,
                "reopening": "increase the declared enumeration budget or supply a different exact solver",
                "nonexistence_claim": False}
    image, kernel, lifts = {}, [], []
    for x in product(*(range(n) for n in sm)):
        y = tuple(sum(int(a.data[j][i])*x[i] for i in range(len(sm))) % tm[j] for j in range(len(tm)))
        image.setdefault(y,[]).append(x)
        if not any(y): kernel.append(x)
        if y == rhs: lifts.append(x)
    common = {"coefficient": "finite abelian groups", "source_moduli": sm, "target_moduli": tm,
              "rhs": list(rhs), "image": [list(y) for y in sorted(image)],
              "kernel": list(map(list,kernel)), "lifts": list(map(list,lifts)),
              "enumerated_source_elements": size, "cokernel_order": prod(tm)//len(image)}
    if not lifts:
        return dict(common,status="obstructed",obstruction={"rhs_not_in_enumerated_image": True},
                    chosen_origin=None, torsor_bijection=None)
    origin = lifts[0]
    translated = [tuple((origin[i]+k[i]) % sm[i] for i in range(len(sm))) for k in kernel]
    assert set(translated) == set(lifts) and len(translated) == len(lifts)
    return dict(common,status="constructed", chosen_origin=list(origin),
                torsor_bijection=[{"kernel_element": list(k), "lift": list(x)} for k,x in zip(kernel,translated)],
                origin_canonical=False)


CONSTRUCTORS = {
    "quotient_descent": quotient_descent,
    "signed_chain_fold": signed_chain_fold,
    "rational_chain_contraction": rational_chain_contraction,
    "rational_hall_transport": rational_hall_transport,
    "finite_affine_lift": finite_affine_lift,
}


def construct(kind, payload):
    """Return an exact finite witness, scoped obstruction, rejection or stop."""
    try:
        require(type(kind) is str and kind in CONSTRUCTORS, "no constructor for the requested receiver")
        result = CONSTRUCTORS[kind](payload)
    except GuardError as error:
        result = {"status": "rejected", "reason": str(error), "coefficient": None}
    return dict(result, constructor=kind, schema="Theory258FiniteConstructor-v1",
                automatic_promotions=0, authority="exact finite supplied-input construction/check only")


def _fold_retraction(payload):
    fold = signed_chain_fold(payload)
    kernel = dict(fold["kernel"], coefficient="Q")
    contraction = rational_chain_contraction(kernel)
    common = {"coefficient":"Q", "fold_output":fold, "kernel_input":kernel,
              "kernel_contraction":contraction, "automatic_promotions":0,
              "scalar_extension":"Z -> Q; integral torsion is not retained",
              "canonical":False,"integral_homotopy_equivalence_claim":False}
    if any(contraction["homology_ranks"]):
        return dict(common,status="obstructed",obstruction={
            "nonzero_kernel_homology_ranks":contraction["homology_ranks"],
            "cycle_representatives":contraction["inclusion"],
            "scope":"the supplied degreewise-surjective fold has no rational chain-homotopy inverse",
            "reopening":"change the actual fold/chain presentation, or retain the nonzero kernel residual"})
    sr,sd = chain(payload["source"],"Z")
    tr,td = chain(payload["target"],"Z")
    kr,kd = chain(kernel,"Q")
    q = [matrix(a,tr[d],sr[d],True) for d,a in enumerate(fold["fold"])]
    inc = [matrix(a,sr[d],kr[d],True) for d,a in enumerate(fold["inclusion"])]
    hk = [matrix(a,kr[d+1] if d+1 < len(kr) else 0,kr[d])
          for d,a in enumerate(contraction["homotopy"])]
    graded_sections, selectors = [], []
    for d,n in enumerate(sr):
        bases = fold["fibre_bases"][d]
        vectors=[]
        for b in bases:
            vectors.append(tuple(Q(payload["signs"][d][b] if j==b else 0) for j in range(n)))
        graded_sections.append(columns(vectors,n))
        others=[j for j in range(n) if j not in bases]
        selectors.append(Matrix(kr[d],n,tuple(identity(n).data[j] for j in others)))
    errors, corrected = [], []
    for d,n in enumerate(sr):
        if d==0:
            errors.append(zero(0,tr[d]))
            corrected.append(graded_sections[d])
        else:
            e=sd[d]*graded_sections[d]+(-(graded_sections[d-1]*td[d]))
            e_kernel=selectors[d-1]*e
            assert inc[d-1]*e_kernel == e
            errors.append(e_kernel)
            corrected.append(graded_sections[d]+(-(inc[d]*hk[d-1]*e_kernel)))
    residuals=[identity(n)+(-(corrected[d]*q[d])) for d,n in enumerate(sr)]
    hs=[]
    for d,n in enumerate(sr):
        if d+1 == len(sr):
            hs.append(zero(0,n))
        else:
            hs.append(inc[d+1]*hk[d]*selectors[d]*residuals[d])
    for d,n in enumerate(sr):
        assert q[d]*corrected[d] == identity(tr[d])
        if d:
            assert sd[d]*corrected[d] == corrected[d-1]*td[d]
        previous=zero(n,n) if d==0 else hs[d-1]*sd[d]
        assert sd[d+1]*hs[d]+previous == residuals[d]
        assert hs[d]*corrected[d] == zero(hs[d].rows,tr[d])
        if d+1 < len(sr):
            assert q[d+1]*hs[d] == zero(tr[d+1],n)
            assert hs[d+1]*hs[d] == zero(hs[d+1].rows,n)
    return dict(common,status="constructed",projection=[a.encoded() for a in q],
                section=[a.encoded() for a in corrected],homotopy=[a.encoded() for a in hs],
                graded_section=[a.encoded() for a in graded_sections],
                chain_section_error_in_kernel=[a.encoded() for a in errors],
                section_correction_formula="s' = s - inclusion * h_kernel * error_kernel",
                homotopy_formula="H = inclusion * h_kernel * selector * (1 - s' * q)",
                full_sdr_equations_checked=True)


def rational_fold_retraction(payload):
    """Compose the integral fold kernel with a Q-SDR and correct a section.

This is a composition of two primitive receivers, not a sixth independent
mechanism family. Its obstruction is specific to the supplied chain map.
"""
    try:
        result = _fold_retraction(payload)
    except GuardError as error:
        result = {"status":"rejected","reason":str(error),"coefficient":None}
    return dict(result,constructor="rational_fold_retraction",schema="Theory258FiniteComposite-v1",
                automatic_promotions=0,authority="exact finite composition; receiver-local proof reported separately")


BASELINE = "dc82908204e6f6958f482cb10d36b84745a2721a"
ROOT = Path(__file__).resolve().parents[1]
SOURCE_PINS = {
    "apoly/fold_chain_cones.py": "d62aada1c16b1b44e59d65295117e59c1e026da5c27f312561653c89e7e8efd6",
    "exceptional-p1-coefficient-recovery.md": "8d4844deac2a6c672921b7e09e4c9303f125e847bfe5d205b869f5a3bc8afc64",
    "theory257-portable-kernels.md": "11e9cca6dcf02294056f96342b9473307c97a78ca139e9fc987e6b3d17b579c6",
    "evidence/normalization-obstruction-v1.json": "d93af235fa48a22d21eda8847412e8f9207125916065b765e6722cc57be63794",
    "evidence/relational-residual-transfer-v1.json": "95882dc879b407380c77d1c179a431236a5060adf0d824571ba63f57d1fe3214",
    "evidence/hall-farkas-receiver-v1.json": "1d263402d8ea7c5a14f35714dac19607db79fc474c47bd8e360f38d96c975669",
    "hall-farkas-receiver-theorem.md": "1c21cc0ef29f1987fcfcd9922bd4ad07db0383f0975cc6c442459fcb88bd05c8",
    "evidence/Exceptional-P1-coefficient-recovery-v1.json": "2425d2d700b058a36fda25486b3abaa9297059382a6a4bd9081e389c7c118682",
}


def source_bytes(path):
    require(path in SOURCE_PINS, "unreviewed source")
    data = (ROOT/path).read_bytes()
    require(hashlib.sha256(data).hexdigest() == SOURCE_PINS[path], "source pin changed: " + path)
    return data


def _source_rational(value):
    fields(value, "numerator denominator")
    numerator, denominator = integer(value["numerator"]), integer(value["denominator"])
    require(denominator > 0, "positive source denominator required")
    return str(Q(numerator,denominator))


def native_inputs():
    """Decode actual pinned source matrices/data, without executing old gates."""
    for path in SOURCE_PINS:
        source_bytes(path)
    qpath = "evidence/relational-residual-transfer-v1.json"
    qsource = json.loads(source_bytes(qpath))["models"][1]
    p, subgroup = qsource["prime"], qsource["subgroup"]
    require(p == 7 and subgroup == [1,6], "reviewed native sign quotient changed")
    orbit_labels = [min((g*x)%p for g in subgroup) for x in range(p)]
    labels = sorted(set(orbit_labels))
    quotient = [labels.index(x) for x in orbit_labels]
    qinput = {"quotient": quotient, "target_size": len(labels),
              "operation": [[(x+y)%p for y in range(p)] for x in range(p)]}
    qresult = quotient_descent(qinput)
    normalized = [{"inputs": row["inputs"], "outputs": row["outputs"], "fibres":
                   [{"output": f["output"],"witnesses":f["witnesses"]} for f in row["fibres"]]}
                  for row in qsource["packets"]]
    require(qresult["relation"] == normalized, "native quotient witness fibres disagree")

    fpath = "apoly/fold_chain_cones.py"
    tree = ast.parse(source_bytes(fpath))
    function = next(node for node in tree.body if isinstance(node,ast.FunctionDef)
                    and node.name == "_factor_coordinate_chain_map")
    arrays = {}
    for node in function.body:
        if isinstance(node,ast.Assign) and isinstance(node.value,ast.Call):
            name = node.targets[0].id if isinstance(node.targets[0],ast.Name) else ""
            if name in ("d_source_1","d_target_1","f0","f1"):
                arrays[name] = [list(row) for row in ast.literal_eval(node.value.args[1])]
    require(len(arrays) == 4, "native factor slice no longer has four literal matrices")
    sr = [len(arrays["d_source_1"]), len(arrays["d_source_1"][0])]
    tr = [len(arrays["d_target_1"]), len(arrays["d_target_1"][0])]
    targets, signs = [], []
    for name in ("f0","f1"):
        a = arrays[name]
        ts, ss = [], []
        for j in range(len(a[0])):
            nz = [(i,a[i][j]) for i in range(len(a)) if a[i][j]]
            require(len(nz) == 1 and nz[0][1] in (-1,1), "native column is not a signed unit fold")
            ts.append(nz[0][0]); ss.append(nz[0][1])
        targets.append(ts); signs.append(ss)
    fold = {"source":{"ranks":sr,"boundaries":[arrays["d_source_1"]],"coefficient":"Z"},
            "target":{"ranks":tr,"boundaries":[arrays["d_target_1"]],"coefficient":"Z"},
            "targets":targets,"signs":signs,"coefficient":"Z"}

    cpath = "evidence/Exceptional-P1-coefficient-recovery-v1.json"
    csource = json.loads(source_bytes(cpath))["coefficiented_fibre"]
    degrees = sorted(map(int,csource["dims"]))
    require(degrees == list(range(len(degrees))), "native coefficient degree gap")
    contraction = {"ranks": [csource["dims"][str(d)] for d in degrees],
                   "boundaries":[csource["boundaries"][str(d)] for d in degrees[1:]],"coefficient":"Q"}

    hpath = "evidence/hall-farkas-receiver-v1.json"
    hsource = json.loads(source_bytes(hpath))
    def hall_input(row):
        return {"left":list(map(_source_rational,row["left_marginal"])),
                "right":list(map(_source_rational,row["right_marginal"])),"support":row["support"]}
    apath = "evidence/normalization-obstruction-v1.json"
    asource = json.loads(source_bytes(apath))
    def affine_input(row):
        return {"source_moduli":[row["modulus"]],"target_moduli":[row["modulus"]],
                "matrix":[[row["c"]]],"rhs":[row["rhs"]],"enumeration_budget":row["modulus"]}
    return [
        {"id":"native-F7-sign", "kind":"quotient_descent", "payload":qinput,
         "source":qpath,"anchor":"/models/1; all witness fibres independently matched"},
        {"id":"native-factor-star", "kind":"signed_chain_fold", "payload":fold,
         "source":fpath,"anchor":"_factor_coordinate_chain_map: d_source_1,d_target_1,f0,f1 literal matrices"},
        {"id":"native-P1-coefficients", "kind":"rational_chain_contraction", "payload":contraction,
         "source":cpath,"anchor":"/coefficiented_fibre; actual degrees and boundaries"},
        {"id":"native-Hall-positive", "kind":"rational_hall_transport", "payload":hall_input(hsource["frozen_panel"][0]),
         "source":hpath,"anchor":"/frozen_panel/0; R00 support and marginals"},
        {"id":"native-Hall-cut", "kind":"rational_hall_transport", "payload":hall_input(hsource["hostile_control"]),
         "source":hpath,"anchor":"/hostile_control; support and marginals"},
        {"id":"native-affine-positive", "kind":"finite_affine_lift", "payload":affine_input(asource["panels"][0]),
         "source":apath,"anchor":"/panels/0; full supplied cyclic homomorphism and rhs"},
        {"id":"native-affine-obstructed", "kind":"finite_affine_lift", "payload":affine_input(asource["panels"][1]),
         "source":apath,"anchor":"/panels/1; full supplied cyclic homomorphism and rhs"},
    ]


def constructor_hostiles(native_cases):
    """Frozen malformed neighbours and scope separators, not training volume."""
    by_id={row["id"]:row["payload"] for row in native_cases}
    def copy(name): return json.loads(json.dumps(by_id[name]))
    cases=[]
    q=copy("native-F7-sign");q["target_size"]+=1
    cases.append(("missing-target-fibre","quotient_descent",q,"rejected"))
    q=copy("native-F7-sign");q["quotient"][0]=False
    cases.append(("boolean-quotient-label","quotient_descent",q,"rejected"))
    f=copy("native-factor-star");f["signs"][1][0]=-1
    cases.append(("noncommuting-signed-square","signed_chain_fold",f,"rejected"))
    f=copy("native-factor-star");f["signs"][1][0]=2
    cases.append(("nonunit-signed-fold","signed_chain_fold",f,"rejected"))
    c={"ranks":[1,1,1],"boundaries":[[[1]],[[1]]],"coefficient":"Q"}
    cases.append(("nonzero-second-boundary","rational_chain_contraction",c,"rejected"))
    c=copy("native-P1-coefficients");c["coefficient"]="Z"
    cases.append(("integral-SDR-coercion","rational_chain_contraction",c,"rejected"))
    h={"left":[-1],"right":[-1],"support":[[0,0]]}
    cases.append(("negative-mass","rational_hall_transport",h,"rejected"))
    h={"left":[1.0],"right":[1],"support":[[0,0]]}
    cases.append(("floating-scalar","rational_hall_transport",h,"rejected"))
    a={"source_moduli":[3],"target_moduli":[2],"matrix":[[1]],"rhs":[1],"enumeration_budget":3}
    cases.append(("not-a-cyclic-homomorphism","finite_affine_lift",a,"rejected"))
    a=copy("native-affine-positive");a["enumeration_budget"]=1
    cases.append(("finite-enumeration-budget","finite_affine_lift",a,"budget-stop"))
    cases.append(("no-global-Chow-coercion","ChowCycleClassLift",{},"rejected"))
    results=[]
    for name,kind,payload,expected in cases:
        result=construct(kind,payload)
        assert result["status"]==expected
        results.append({"id":name,"kind":kind,"payload":payload,"expected_status":expected,"result":result})
    parallel={"source":{"ranks":[2,2],"boundaries":[[[-1,-1],[1,1]]],"coefficient":"Z"},
              "target":{"ranks":[2,1],"boundaries":[[[-1],[1]]],"coefficient":"Z"},
              "targets":[[0,1],[0,0]],"signs":[[1,1],[1,1]],"coefficient":"Z"}
    nonacyclic=rational_fold_retraction(parallel)
    assert nonacyclic["status"]=="obstructed"
    results.append({"id":"nonacyclic-kernel-is-not-a-retraction","kind":"rational_fold_retraction",
                    "payload":parallel,"expected_status":"obstructed","result":nonacyclic})
    torsion={"source":{"ranks":[2,2],"boundaries":[[[0,-2],[0,2]]],"coefficient":"Z"},
             "target":{"ranks":[1,1],"boundaries":[[[0]]],"coefficient":"Z"},
             "targets":[[0,0],[0,0]],"signs":[[1,1],[1,1]],"coefficient":"Z"}
    rational_only=rational_fold_retraction(torsion)
    assert rational_only["status"]=="constructed" and not rational_only["integral_homotopy_equivalence_claim"]
    results.append({"id":"rational-success-loses-integral-torsion","kind":"rational_fold_retraction",
                    "payload":torsion,"expected_status":"constructed","result":rational_only,
                    "integral_kernel_boundary":[[2]],"integral_kernel_H0":"Z/2"})
    return results


def constructor_packet():
    """Read-only reproducible receipt; the publishing caller chooses its file."""
    cases = [dict(row, result=construct(row["kind"],row["payload"])) for row in native_inputs()]
    fold = cases[1]["payload"]
    # A supplied integral orientation change, not a new native source theorem.
    eps = [[1,-1,1,-1],[1,-1,1]]
    edge_permutation = [1,0,2]
    signed = json.loads(json.dumps(fold))
    signed["signs"] = eps
    signed["source"]["boundaries"][0] = [[eps[0][i]*row[k]*eps[1][j] for j,k in enumerate(edge_permutation)]
                                         for i,row in enumerate(fold["source"]["boundaries"][0])]
    result = construct("signed_chain_fold", signed)
    rationalized = dict(result["kernel"],coefficient="Q")
    sdr = construct("rational_chain_contraction", rationalized)
    assert result["kernel"]["ranks"] == [2,2] and sdr["homology_ranks"] == [0,0]
    assert any(x != 0 for row in result["kernel"]["boundaries"][0] for x in row)
    return {"schema":"Theory258ConstructorNativeReceipt-v1", "baseline_commit":BASELINE,
            "source_pins":SOURCE_PINS,"code_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "cases":cases,"constructor_families":5,"native_source_data_cases":len(cases),
            "hostile_and_scope_controls":constructor_hostiles(cases),
            "composition":{"input":signed,"orientation_gauge":eps,"source_edge_permutation":edge_permutation,"fold_output":result,
                           "next_input":rationalized,"sdr_output":sdr,
                           "full_fold_retraction":rational_fold_retraction(signed),
                           "data_dependency":"next_input is the computed kernel with explicit Z -> Q scalar extension",
                           "lost_under_rationalization":"integral torsion; no integral acyclicity inferred from a general Q result",
                           "native_origin":"Work199 literal factor-coordinate star; signed change of source basis"},
            "automatic_promotions":0,"authority":"new exact constructors on pinned source data; general proofs separately reviewed",
            "no_claims":["natural/canonical SDR","solid/condensed cohomology","Chow cycle lifting",
                         "global Kähler or apartment construction","all TL collision complexes",
                         "new native realization from registry lookup"],
            "old_gate_replays":0}


if __name__ == "__main__":
    print(json.dumps(constructor_packet(), sort_keys=True, indent=2))
