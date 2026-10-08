"""Exact finite supplied-input receivers, not atlas inference or promotion.

Q matrix primitives are imported read-only from the frozen Theory258 module.
Only input GuardError is converted to rejection. Postcondition failures escape.
"""
from __future__ import annotations

from collections import deque
import ast
from functools import lru_cache
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import shutil
import subprocess

from theory258_constructors import (
    Q, GuardError, Matrix, columns, fields, identity, integer, inverse, matrix,
    nullspace, rational, require, rref, sequence, zero,
)


def transpose(a):
    return Matrix(a.cols, a.rows, tuple(tuple(a.data[i][j] for i in range(a.rows))
                                      for j in range(a.cols)))


def vector(raw, n, integral=False):
    sequence(raw)
    require(len(raw) == n, "vector dimension mismatch")
    return columns([tuple(Q(integer(x)) if integral else rational(x) for x in raw)], n)


def encoded_vector(a, integral=False):
    assert a.cols == 1
    return [row[0] for row in a.encoded(integral)]


def affine_input(payload, coefficient):
    fields(payload, "source_rank target_rank matrix offset rhs coefficient")
    require(payload["coefficient"] == coefficient, "coefficient mismatch")
    n, m = integer(payload["source_rank"]), integer(payload["target_rank"])
    require(n >= 0 and m >= 0, "nonnegative ranks required")
    a = matrix(payload["matrix"], m, n, coefficient == "Z")
    offset = vector(payload["offset"], m, coefficient == "Z")
    rhs = vector(payload["rhs"], m, coefficient == "Z")
    return a, offset, rhs + -offset


def rational_affine_fibre(payload):
    """Image and full fibre of x -> A*x+offset, over Q, in finite dimensions."""
    a, offset, b = affine_input(payload, "Q")
    reduced, pivots = rref(a)
    image = columns([a.column(j) for j in pivots], a.rows)
    kernel = columns(nullspace(a), a.cols)
    annihilator = transpose(columns(nullspace(transpose(a)), a.rows))
    residual = annihilator * b
    assert a * kernel == zero(a.rows, kernel.cols)
    assert annihilator * a == zero(annihilator.rows, a.cols)
    common = {"coefficient": "Q", "receiver": "finite-dimensional rational affine fibre",
              "source_rank": a.cols, "target_rank": a.rows,
              "image_offset": encoded_vector(offset), "image_basis": image.encoded(),
              "image_rank": len(pivots), "image_annihilator": annihilator.encoded(),
              "kernel_basis": kernel.encoded(), "kernel_rank": kernel.cols,
              "origin_canonical": False}
    bad = next((i for i in range(residual.rows) if residual.data[i][0]), None)
    if bad is not None:
        return {**common, "status": "obstructed", "origin": None,
                "obstruction": {"functional": [str(x) for x in annihilator.data[bad]],
                                "value_on_rhs_minus_offset": str(residual.data[bad][0])}}
    augmented = Matrix(a.rows, a.cols+1, tuple(a.data[i]+b.data[i] for i in range(a.rows)))
    solved, solved_pivots = rref(augmented)
    assert solved_pivots == pivots
    origin = [Q(0)] * a.cols
    for i, j in enumerate(pivots):
        origin[j] = solved.data[i][-1]
    origin = columns([origin], a.cols)
    assert a * origin == b
    return {**common, "status": "constructed", "origin": encoded_vector(origin),
            "fibre_parameterization": "origin + kernel_basis * t, t in Q^kernel_rank",
            "parameterization_bijective": True, "obstruction": None}


class BackendUnavailable(RuntimeError):
    pass


@lru_cache(maxsize=128)
def smith_witness(rows, cols, entries):
    """Sage proposes Smith data; ordinary Python exactly replays every witness.

    A timeout or absent Sage is dependency-unavailable, never an obstruction.
    Cache keys contain the actual integer matrix, not a record or source ID.
    """
    executable = shutil.which("sage")
    if executable is None:
        raise BackendUnavailable("Sage Smith backend not found; install/enable Sage and retry")
    script = (
        "import json,sys\nfrom sage.all import ZZ,matrix\n"
        "p=json.load(sys.stdin)\na=matrix(ZZ,p['rows'],p['cols'],p['entries'])\n"
        "d,u,v=a.smith_form()\n"
        "out=lambda x:[[int(z) for z in row] for row in x.rows()]\n"
        "print(json.dumps({'d':out(d),'u':out(u),'v':out(v)}))\n"
    )
    try:
        run = subprocess.run([executable, "-c", script],
                             input=json.dumps({"rows": rows, "cols": cols, "entries": entries}),
                             capture_output=True, text=True, timeout=30, check=False)
    except (OSError, subprocess.TimeoutExpired) as error:
        raise BackendUnavailable("Sage backend unavailable or 30-second budget exhausted; retry") from error
    if run.returncode:
        raise BackendUnavailable("Sage backend failed; no mathematical conclusion: " + run.stderr[-500:])
    witness = json.loads(run.stdout)
    try:
        fields(witness, "d u v")
        d = matrix(witness["d"], rows, cols, True)
        u = matrix(witness["u"], rows, rows, True)
        v = matrix(witness["v"], cols, cols, True)
    except GuardError as error:
        raise AssertionError("backend returned malformed Smith witness") from error
    a = Matrix(rows, cols, tuple(tuple(Q(entries[i*cols+j]) for j in range(cols))
                                for i in range(rows)))
    ui, vi = inverse(u), inverse(v)
    assert all(x.denominator == 1 for w in (ui, vi) for row in w.data for x in row)
    assert u * ui == ui * u == identity(rows)
    assert v * vi == vi * v == identity(cols)
    assert u * a * v == d
    assert all(not d.data[i][j] for i in range(rows) for j in range(cols) if i != j)
    diagonal = [d.data[i][i] for i in range(min(rows, cols))]
    rank = sum(x != 0 for x in diagonal)
    assert all(diagonal[:rank]) and not any(diagonal[rank:])
    assert all(y % x == 0 for x, y in zip(diagonal[:rank], diagonal[1:rank]))
    return d, u, v, ui, vi, rank


def integral_affine_lift(payload):
    a, offset, b = affine_input(payload, "Z")
    # Empty dimensions need no backend, and their shapes remain explicit.
    if min(a.rows, a.cols) == 0:
        d, u, v, ui, vi, rank = a, identity(a.rows), identity(a.cols), identity(a.rows), identity(a.cols), 0
    else:
        d, u, v, ui, vi, rank = smith_witness(
            a.rows, a.cols, tuple(int(x) for row in a.data for x in row))
    transformed = u * b
    kernel = columns([v.column(j) for j in range(rank, a.cols)], a.cols)
    image = columns([(a * v).column(j) for j in range(rank)], a.rows)
    assert a * kernel == zero(a.rows, kernel.cols)
    common = {"coefficient": "Z", "receiver": "finite-rank integral affine fibre",
              "source_rank": a.cols, "target_rank": a.rows,
              "image_offset": encoded_vector(offset, True), "image_basis": image.encoded(True),
              "image_rank": rank, "kernel_basis": kernel.encoded(True), "kernel_rank": kernel.cols,
              "smith": {"diagonal_matrix": d.encoded(True), "left": u.encoded(True),
                        "right": v.encoded(True), "left_inverse": ui.encoded(True),
                        "right_inverse": vi.encoded(True), "equation": "left * A * right = diagonal_matrix"},
              "transformed_rhs": encoded_vector(transformed, True), "origin_canonical": False}
    for i in range(a.rows):
        value = int(transformed.data[i][0])
        divisor = abs(int(d.data[i][i])) if i < rank else 0
        if (divisor and value % divisor) or (not divisor and value):
            return {**common, "status": "obstructed", "origin": None,
                    "obstruction": {"row": i, "functional": [int(x) for x in u.data[i]],
                                    "value": value, "divisor": divisor,
                                    "residue": value % divisor if divisor else value,
                                    "kind": "divisibility" if divisor else "zero-row"}}
    y = columns([tuple(transformed.data[i][0]/d.data[i][i] if i < rank else Q(0)
                       for i in range(a.cols))], a.cols)
    origin = v * y
    assert a * origin == b
    return {**common, "status": "constructed", "origin": encoded_vector(origin, True),
            "fibre_parameterization": "origin + kernel_basis * t, t in Z^kernel_rank",
            "parameterization_bijective": True, "obstruction": None}


def graph_modular_homology(payload):
    """Integral forest SDR, reduced mod n; both chain and cochain conventions."""
    fields(payload, "vertices edges modulus")
    vertices, modulus = integer(payload["vertices"]), integer(payload["modulus"])
    require(vertices >= 0 and modulus >= 1, "nonnegative vertices and positive modulus required")
    edges = sequence(payload["edges"])
    for edge in edges:
        sequence(edge)
        require(len(edge) == 2, "oriented edge needs [tail,head]")
        require(all(0 <= integer(v) < vertices for v in edge), "edge endpoint outside graph")
    count = len(edges)
    d = Matrix(count, vertices, tuple(tuple(Q(int(v == head)-int(v == tail))
                for v in range(vertices)) for tail, head in edges))
    parent = list(range(vertices))

    def root(v):
        while parent[v] != v:
            v = parent[v]
        return v

    forest, chords, adjacency = [], [], [[] for _ in range(vertices)]
    for j, (tail, head) in enumerate(edges):
        a, b = root(tail), root(head)
        if a == b:
            chords.append(j)
        else:
            parent[b] = a
            forest.append(j)
            adjacency[tail].append((head, j, 1))
            adjacency[head].append((tail, j, -1))
    potentials = [[Q(0)] * count for _ in range(vertices)]
    components, roots, visited = [], [], set()
    for vertex in range(vertices):
        if vertex in visited:
            continue
        roots.append(vertex)
        comp, queue = [], deque([vertex])
        visited.add(vertex)
        while queue:
            v = queue.popleft()
            comp.append(v)
            for w, edge, sign in adjacency[v]:
                if w not in visited:
                    visited.add(w)
                    potentials[w] = list(potentials[v])
                    potentials[w][edge] += sign
                    queue.append(w)
        components.append(sorted(comp))
    c, b = len(components), len(chords)
    s = Matrix(vertices, count, tuple(map(tuple, potentials)))
    i0 = Matrix(vertices, c, tuple(tuple(Q(v in comp) for comp in components) for v in range(vertices)))
    p0 = Matrix(c, vertices, tuple(identity(vertices).data[v] for v in roots))
    i1 = columns([identity(count).column(j) for j in chords], count)
    remainder = identity(count) + -(d*s)
    p1 = Matrix(b, count, tuple(remainder.data[j] for j in chords))
    assert s*d == identity(vertices) + -(i0*p0)
    assert i1*p1 == remainder
    assert p0*i0 == identity(c) and p1*i1 == identity(b)
    assert d*i0 == zero(count, c) and p1*d == zero(b, vertices)
    assert s*i1 == zero(vertices, b) and p0*s == zero(c, count)

    def encode(a):
        return [[int(x) % modulus for x in row] for row in a.data]

    return {"status": "constructed", "receiver": "ordinary finite graph (co)homology",
            "vertices": vertices, "edges": edges, "chain_and_cochain_ranks": [vertices, count],
            "coefficient": {"ring": "Z/n", "modulus": modulus},
            "components": components, "forest_edges": forest, "chord_edges": chords,
            "free_module_ranks": [c, b], "group_orders": [modulus**c, modulus**b],
            "cochain": {"differential": encode(d), "H0_inclusion": encode(i0),
                        "H0_projection": encode(p0), "H1_inclusion": encode(i1),
                        "H1_projection": encode(p1), "homotopy": encode(s)},
            "chain": {"boundary": encode(transpose(d)), "H0_inclusion": encode(transpose(p0)),
                      "H0_projection": encode(transpose(i0)), "H1_inclusion": encode(transpose(p1)),
                      "H1_projection": encode(transpose(i1)), "homotopy": encode(transpose(s))},
            "integral_cochain_witness": {"d": d.encoded(True), "i0": i0.encoded(True),
                        "p0": p0.encoded(True), "i1": i1.encoded(True),
                        "p1": p1.encoded(True), "s": s.encoded(True)},
            "uses_field_rank": False, "coordinates_canonical": False,
            "modulus_one_guard": "rank labels specify a chosen free presentation; all modules are zero when n=1",
            "completion_or_solid_comparison": False}


def signed_bicomplex_totalization(payload):
    fields(payload, "coefficient variance cells horizontal vertical")
    require(payload["coefficient"] in ("Z", "Q"), "only exact Z or Q coefficients supported")
    require(payload["variance"] == "cochain", "cochain variance required, both maps raise degree")
    integral = payload["coefficient"] == "Z"
    cells = {}
    for cell in sequence(payload["cells"]):
        fields(cell, "p q rank")
        p, q, rank = integer(cell["p"]), integer(cell["q"]), integer(cell["rank"])
        require(rank >= 0, "nonnegative cell rank required")
        require((p, q) not in cells, "duplicate bidegree")
        cells[p, q] = rank
    require(bool(cells), "supply at least one cell, even for the zero bicomplex")

    def maps(raw, shift):
        result = {}
        for arrow in sequence(raw):
            fields(arrow, "source matrix")
            source = sequence(arrow["source"])
            require(len(source) == 2, "source must be a bidegree")
            source = tuple(integer(x) for x in source)
            require(source in cells and source not in result, "unknown or duplicate arrow source")
            target = (source[0]+shift[0], source[1]+shift[1])
            result[source] = matrix(arrow["matrix"], cells.get(target, 0), cells[source], integral)
        require(set(result) == set(cells), "provide every cell's outgoing map, including zero maps")
        return result

    horizontal = maps(payload["horizontal"], (1, 0))
    vertical = maps(payload["vertical"], (0, 1))

    def get(data, cell, shift):
        return data.get(cell, zero(cells.get((cell[0]+shift[0], cell[1]+shift[1]), 0), 0))

    for p, q in cells:
        h, v = horizontal[p, q], vertical[p, q]
        require(get(horizontal, (p+1, q), (1, 0))*h == zero(cells.get((p+2, q), 0), cells[p, q]),
                "horizontal differential does not square to zero")
        require(get(vertical, (p, q+1), (0, 1))*v == zero(cells.get((p, q+2), 0), cells[p, q]),
                "vertical differential does not square to zero")
        require(get(vertical, (p+1, q), (0, 1))*h == get(horizontal, (p, q+1), (1, 0))*v,
                "bicomplex square must commute before the (-1)^p sign twist")
    low, high = min(p+q for p, q in cells), max(p+q for p, q in cells)
    bases, addresses = {}, {}
    for degree in range(low, high+1):
        bases[degree] = [(p, q, j) for (p, q), rank in sorted(cells.items())
                         if p+q == degree for j in range(rank)]
        addresses[degree] = {triple: j for j, triple in enumerate(bases[degree])}
    differentials = []
    for degree in range(low, high):
        data = [[Q(0)] * len(bases[degree]) for _ in bases[degree+1]]
        for j, (p, q, column) in enumerate(bases[degree]):
            for maps_, target, sign in ((horizontal, (p+1, q), 1),
                                         (vertical, (p, q+1), -1 if p % 2 else 1)):
                for i in range(cells.get(target, 0)):
                    data[addresses[degree+1][target+(i,)]][j] += sign*maps_[p, q].data[i][column]
        differentials.append(Matrix(len(data), len(bases[degree]), tuple(map(tuple, data))))
    for left, right in zip(differentials, differentials[1:]):
        assert right*left == zero(right.rows, left.cols)
    return {"status": "constructed", "receiver": "finite signed total cochain complex",
            "coefficient": payload["coefficient"], "variance": "cochain",
            "degree_min": low, "degree_max": high,
            "ranks": [len(bases[d]) for d in range(low, high+1)],
            "basis_addresses": [[list(x) for x in bases[d]] for d in range(low, high+1)],
            "differentials": [d.encoded(integral) for d in differentials],
            "sign_convention": "D = horizontal + (-1)^p vertical on C^(p,q)",
            "squares_checked": ["horizontal^2=0", "vertical^2=0", "vertical*horizontal=horizontal*vertical", "D^2=0"],
            "infinite_totalization_claim": False}


def action_input(payload):
    fields(payload, "group action")
    fields(payload["group"], "table identity")
    table = sequence(payload["group"]["table"])
    order = len(table)
    unit = integer(payload["group"]["identity"])
    require(order > 0 and 0 <= unit < order, "nonempty finite group with actual identity required")
    for row in table:
        sequence(row)
        require(len(row) == order and all(0 <= integer(x) < order for x in row), "closed group table required")
    require(all(table[unit][g] == table[g][unit] == g for g in range(order)), "invalid group identity")
    inverses = []
    for g in range(order):
        candidates = [h for h in range(order) if table[g][h] == table[h][g] == unit]
        require(bool(candidates), "every group element needs a two-sided inverse")
        inverses.append(candidates[0])
    require(all(table[table[g][h]][k] == table[g][table[h][k]]
                for g in range(order) for h in range(order) for k in range(order)), "nonassociative group table")
    action = sequence(payload["action"])
    require(len(action) == order, "one action permutation per group element required")
    for row in action:
        sequence(row)
    size = len(action[unit])
    require(all(len(row) == size and all(0 <= integer(x) < size for x in row)
                and set(row) == set(range(size)) for row in action), "action rows must be permutations")
    require(action[unit] == list(range(size)), "identity must act identically")
    require(all(action[g][action[h][x]] == action[table[g][h]][x]
                for g in range(order) for h in range(order) for x in range(size)), "action law fails")
    return table, unit, inverses, action, size


def finite_action_groupoid(payload):
    table, unit, inverses, action, size = action_input(payload)
    orbits, remaining = [], set(range(size))
    while remaining:
        representative = min(remaining)
        orbit = sorted({row[representative] for row in action})
        orbits.append(orbit)
        remaining.difference_update(orbit)
    isotropy = []
    for orbit in orbits:
        x = orbit[0]
        elements = [g for g, row in enumerate(action) if row[x] == x]
        labels = {g: i for i, g in enumerate(elements)}
        isotropy.append({"object": x, "elements": elements, "order": len(elements),
                         "identity": labels[unit],
                         "table": [[labels[table[g][h]] for h in elements] for g in elements],
                         "inverses": [labels[inverses[g]] for g in elements]})
        assert len(orbit)*len(elements) == len(table)
    hom = [{"source": x, "target": y, "elements": [g for g, row in enumerate(action) if row[x] == y]}
           for x in range(size) for y in range(size)]
    return {"status": "constructed", "receiver": "finite action groupoid with isotropy",
            "group_order": len(table), "object_count": size, "orbits": orbits,
            "isotropy_at_representatives": isotropy, "hom_sets": hom,
            "arrow_encoding": "(g,x): x -> action[g][x]",
            "composition": "(h, action[g][x]) after (g,x) is (table[h][g],x)",
            "coarse_orbits_determine_equivalence": False}


def action_groupoid_comparison(payload):
    fields(payload, "source target object_map group_map")
    st, su, _, sa, sn = action_input(payload["source"])
    tt, tu, _, ta, tn = action_input(payload["target"])
    objects, groups = sequence(payload["object_map"]), sequence(payload["group_map"])
    require(len(objects) == sn and all(0 <= integer(x) < tn for x in objects), "invalid object map")
    require(len(groups) == len(st) and all(0 <= integer(g) < len(tt) for g in groups), "invalid group map")
    require(groups[su] == tu and all(groups[st[g][h]] == tt[groups[g]][groups[h]]
                for g in range(len(st)) for h in range(len(st))), "group map must be a homomorphism")
    require(all(objects[sa[g][x]] == ta[groups[g]][objects[x]]
                for g in range(len(st)) for x in range(sn)), "object map is not equivariant")
    source, target = finite_action_groupoid(payload["source"]), finite_action_groupoid(payload["target"])
    target_orbit = {x: j for j, orbit in enumerate(target["orbits"]) for x in orbit}
    orbit_map = [target_orbit[objects[orbit[0]]] for orbit in source["orbits"]]
    essential = set(orbit_map) == set(range(len(target["orbits"])))
    orbit_bijection = essential and len(set(orbit_map)) == len(orbit_map)
    failures = []
    for x in range(sn):
        for y in range(sn):
            source_hom = [g for g in range(len(st)) if sa[g][x] == y]
            target_hom = [g for g in range(len(tt)) if ta[g][objects[x]] == objects[y]]
            images = [groups[g] for g in source_hom]
            if len(set(images)) != len(images) or set(images) != set(target_hom):
                failures.append({"source": x, "target": y, "source_hom": source_hom,
                                 "target_hom": target_hom, "images": images,
                                 "injective": len(set(images)) == len(images),
                                 "surjective": set(images) == set(target_hom)})
    return {"status": "constructed", "receiver": "audit of a supplied finite action-groupoid functor",
            "source_audit": source, "target_audit": target, "orbit_map": orbit_map,
            "coarse_orbit_map_bijective": orbit_bijection, "fully_faithful": not failures,
            "essentially_surjective": essential, "supplied_functor_is_equivalence": essential and not failures,
            "hom_set_failures": failures,
            "other_functors_or_abstract_equivalence_decided": False}


def exterior_degree(payload):
    fields(payload, "generator_degrees degree coefficient")
    require(payload["coefficient"] == "Q", "this receiver is an ordinary exterior algebra over Q")
    degrees = sequence(payload["generator_degrees"])
    require(all(integer(d) > 0 for d in degrees), "positive integral auxiliary generator weights required")
    degree = integer(payload["degree"])
    require(degree >= 0, "nonnegative requested degree required")
    basis = [list(indices) for size in range(len(degrees)+1)
             for indices in combinations(range(len(degrees)), size)
             if sum(degrees[i] for i in indices) == degree]
    return {"status": "constructed", "receiver": "weighted degree piece of an ordinary exterior Q-algebra",
            "coefficient": "Q", "degree": degree, "generator_degrees": degrees,
            "wedge_basis": basis, "dimension": len(basis), "nonzero": bool(basis),
            "degree_zero_unit": basis == [[]], "empty_generator_space": not degrees,
            "positive_degree_vacuous": degree > 0 and not basis,
            "grading_guard": "ordinary alternating exterior multiplication; weights are auxiliary, not super-commutativity parity"}


KINDS = {
    "rational_affine_fibre": rational_affine_fibre,
    "integral_affine_lift": integral_affine_lift,
    "graph_modular_homology": graph_modular_homology,
    "signed_bicomplex_totalization": signed_bicomplex_totalization,
    "finite_action_groupoid": finite_action_groupoid,
    "action_groupoid_comparison": action_groupoid_comparison,
    "exterior_degree": exterior_degree,
}


def native_cases(root=None):
    """New receiver inputs from actual native primitives; never replay old gates.

    Returned sources must be pinned by the caller before treating these as an
    evidence packet. Fresh controls are explicitly separate from native data.
    """
    root = Path(root) if root is not None else Path(__file__).resolve().parents[1]
    source_paths = ["apoly/theory256_tower.py", "apoly/normalization_obstruction.py",
                    "apoly/elliptic_superconnection_common.py",
                    "evidence/mixed-de-Rham-Dolbeault-bicomplex-v1.json",
                    "apoly/finite_action_groupoid_residual.py"]
    pins = [{"path": path, "sha256": sha256((root/path).read_bytes()).hexdigest()} for path in source_paths]
    graph_tree = ast.parse((root/source_paths[0]).read_text())
    graphs = next(ast.literal_eval(node.value) for node in graph_tree.body
                  if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "GRAPHS" for t in node.targets))
    cases = []
    for name, (vertices, edges) in graphs.items():
        cases.append({"id": "native-graph-"+name+"-mod4", "kind": "graph_modular_homology",
                      "source": {"path": source_paths[0], "address": "GRAPHS/"+name},
                      "payload": {"vertices": vertices, "edges": [list(e) for e in edges], "modulus": 4}})
    normalization_tree = ast.parse((root/source_paths[1]).read_text())
    call = next(node.value for node in ast.walk(normalization_tree)
                if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "hostile" for t in node.targets))
    assert isinstance(call, ast.Call) and isinstance(call.func, ast.Name) and call.func.id == "panel"
    c, modulus, rhs = [ast.literal_eval(arg) for arg in call.args]
    for value in (rhs, 0):
        cases.append({"id": "native-modular-lift-as-Z-equation-rhs-"+str(value), "kind": "integral_affine_lift",
                      "source": {"path": source_paths[1], "address": "payload/hostile",
                                 "adaptation": "c*w = rhs mod n iff c*w - n*k = rhs over Z"},
                      "payload": {"source_rank": 2, "target_rank": 1, "matrix": [[c, -modulus]],
                                  "offset": [0], "rhs": [value], "coefficient": "Z"}})
    cases.append({"id": "native-normalizer-explicit-Q-extension", "kind": "rational_affine_fibre",
                  "source": {"path": source_paths[1], "address": "payload/hostile",
                             "adaptation": "changed coefficient receiver: c*w=rhs over Q, not mod n"},
                  "payload": {"source_rank": 1, "target_rank": 1, "matrix": [[c]],
                              "offset": [0], "rhs": [rhs], "coefficient": "Q"}})
    # This helper is only a matrix-data constructor; it executes no old build,
    # gate, publication, or artifact-writing function.
    from elliptic_superconnection_common import mixed_interval_bicomplex
    model = mixed_interval_bicomplex()
    encode = lambda a: [[int(x) for x in row] for row in a]
    cells = [{"p": p, "q": q, "rank": rank} for (p, q), rank in model["bidegree_dimensions"].items()]
    bicomplex = {"coefficient": "Z", "variance": "cochain", "cells": cells,
                 "horizontal": [{"source": [p, q], "matrix": encode(model["d_r_00"] if q == 0 else model["d_r_01"]) if p == 0 else []}
                                for p, q in model["bidegree_dimensions"]],
                 "vertical": [{"source": [p, q], "matrix": encode(model["d_b_00"] if p == 0 else model["d_b_10"]) if q == 0 else []}
                              for p, q in model["bidegree_dimensions"]]}
    # Our lexicographic degree-one basis is (0,1),(1,0); the old one is
    # (1,0),(0,1). Check the actual permutation, not just common dimensions.
    total = signed_bicomplex_totalization(bicomplex)
    archive = json.loads((root/source_paths[3]).read_text())
    assert total["differentials"][0] == [archive["total_d0"][j] for j in (2, 3, 0, 1)]
    assert total["differentials"][1] == [[archive["total_d1"][0][j] for j in (2, 3, 0, 1)]]
    cases.append({"id": "native-mixed-interval-totalization", "kind": "signed_bicomplex_totalization",
                  "source": {"path": source_paths[2], "address": "mixed_interval_bicomplex",
                             "degree_one_permutation_from_archived_total": [2, 3, 0, 1]}, "payload": bicomplex})
    group_tree = ast.parse((root/source_paths[4]).read_text())
    prime, _ = next(ast.literal_eval(node.value) for node in group_tree.body
                    if isinstance(node, ast.Assign) and any(isinstance(t, ast.Tuple) and [x.id for x in t.elts] == ["P", "D"] for t in node.targets))
    assert prime == 5
    native_act = next(node for node in group_tree.body if isinstance(node, ast.FunctionDef) and node.name == "act")
    # Pin the exact source formula used by the adapter, rather than reading P
    # and silently continuing if the native action definition has changed.
    expected_act = ast.parse("def act(g, x):\n    return x if g == 0 else tuple((-a) % P for a in x)\n").body[0]
    assert ast.dump(native_act, include_attributes=False) == ast.dump(expected_act, include_attributes=False)
    objects = [(a, b) for a in range(prime) for b in range(prime)]
    indices = {x: i for i, x in enumerate(objects)}
    action = [list(range(len(objects))), [indices[tuple((-a) % prime for a in x)] for x in objects]]
    native_group = {"group": {"table": [[0, 1], [1, 0]], "identity": 0}, "action": action}
    cases.append({"id": "native-quadratic-C2-action", "kind": "finite_action_groupoid",
                  "source": {"path": source_paths[4], "address": "P,D and act(g,x)",
                             "object_order": [list(x) for x in objects]}, "payload": native_group})
    cases.append({"id": "native-fixed-zero-forget-isotropy", "kind": "action_groupoid_comparison",
                  "source": {"path": source_paths[4], "address": "act(g,(0,0))",
                             "adaptation": "restrict to fixed zero and compare to the one-point coarse orbit groupoid"},
                  "payload": {"source": {"group": native_group["group"], "action": [[0], [0]]},
                              "target": {"group": {"table": [[0]], "identity": 0}, "action": [[0]]},
                              "object_map": [0], "group_map": [0, 0]}})
    for degree in (0, 1):
        cases.append({"id": "fresh-empty-exterior-degree-"+str(degree), "kind": "exterior_degree",
                      "source": None, "provenance": "fresh exact zero-generator control, no source-realization claim",
                      "payload": {"generator_degrees": [], "degree": degree, "coefficient": "Q"}})
    return pins, cases


def receiver_receipt(root=None):
    root = Path(root) if root is not None else Path(__file__).resolve().parents[1]
    pins, cases = native_cases(root)
    output = [{**case, "output": construct(case["kind"], case["payload"])} for case in cases]
    assert all(case["output"]["status"] in ("constructed", "obstructed") for case in output)
    return {"schema": "Theory259ReceiverNativeReceipt-v1",
            "baseline": "c908a55c36be8fbb3a0c946af17f99a9159f9ae9", "automatic_promotions": 0,
            "current_publication": {"path": "theory258-publication.json",
                                    "sha256": sha256((root/"theory258-publication.json").read_bytes()).hexdigest()},
            "code": {"path": "apoly/theory259_receivers.py",
                     "sha256": sha256((root/"apoly/theory259_receivers.py").read_bytes()).hexdigest()},
            "sources": pins, "cases": output, "historical_gates_replayed": 0,
            "authority": "exact finite computations and supplied witness equations; main adjudication required",
            "hard_benchmark_gates_discharged": []}


def construct(kind, payload):
    try:
        require(type(kind) is str and kind in KINDS, "unknown Theory259 receiver kind")
        result = KINDS[kind](payload)
    except GuardError as error:
        result = {"status": "rejected", "reason": str(error)}
    except BackendUnavailable as error:
        result = {"status": "dependency-unavailable", "reason": str(error),
                  "no_nonexistence_claim": True, "reopening": "enable working Sage backend or retry with a larger backend time budget"}
    return {"schema": "Theory259FiniteReceiver-v1", "kind": kind,
            "automatic_promotions": 0, **result}


if __name__ == "__main__":
    import sys
    request = json.load(sys.stdin)
    fields(request, "kind payload")
    print(json.dumps(construct(request["kind"], request["payload"]), sort_keys=True, indent=2))
