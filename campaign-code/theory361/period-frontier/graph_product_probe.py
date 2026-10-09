"""New actual root-curve graph products; exact dual-edge native pushforward.

All products are actual compact maps on X. Written geometry and marking proof
are separate. This does not promote primitive saturation vectors to geometry.
"""
from sage.all import ZZ, QQ, matrix, vector, prod
from itertools import product, permutations
from pathlib import Path
import json
import theory348_integral as native
import theory359_periods as prior

D = Path('campaign-code/theory361/period-frontier')
VERTS = list(product(range(3), repeat=2))
EDGES = [(v, a) for v in VERTS for a in range(2)]
VI = {v: i for i, v in enumerate(VERTS)}
EI = {e: i for i, e in enumerate(EDGES)}

def end(e):
    v, a = e
    return tuple((v[j] + int(j == a)) % 3 for j in range(2))

# Tree has all nonwrapping horizontal edges, and two vertical edges at x=0.
tree = [e for e in EDGES if (e[1] == 0 and e[0][0] < 2) or
        (e[1] == 1 and e[0][0] == 0 and e[0][1] < 2)]
assert len(tree) == 8
adj = {v: [] for v in VERTS}
for e in tree:
    adj[e[0]].append((end(e), e, 1))
    adj[end(e)].append((e[0], e, -1))

def tree_path(start, finish):
    todo = [(start, [])]; seen = {start}
    while todo:
        v, path = todo.pop()
        if v == finish:
            return path
        for w, e, c in adj[v]:
            if w not in seen:
                seen.add(w); todo.append((w, path + [(e, c)]))
    raise AssertionError('connected tree')

LOOPS = []
for e in EDGES:
    if e not in tree:
        q = {e: 1}
        for f, c in tree_path(end(e), e[0]):
            q[f] = q.get(f, 0) + c
        LOOPS.append({f: c for f, c in q.items() if c})
inc = matrix(ZZ, 9, 18)
for e in EDGES:
    inc[VI[end(e)], EI[e]] += 1
    inc[VI[e[0]], EI[e]] -= 1
loopmat = matrix(ZZ, [[q.get(e, 0) for e in EDGES] for q in LOOPS])
assert inc * loopmat.transpose() == 0 and loopmat.rank() == 10
assert loopmat.row_module() == inc.right_kernel().basis_matrix().row_module()

L = matrix(ZZ, [[1, 0, 0, 0, 0, 0], [0, 1, 1, 0, 0, 0],
                [0, 1, 0, 1, 1, 0], [0, 1, 0, 1, 0, 1]])
delta = vector(QQ, [QQ(1)/100, QQ(2)/100, QQ(4)/100, QQ(8)/100])
half = vector(QQ, [QQ(1)/2]*4)
labels = native.top_labels()

def base_cube(pattern, perm):
    """Signed native 3-cell intersections with increasing oriented dual edges.

    Three root-curve graph edges have independent domain orientation. The
    exact cell coefficient is det of the three tangent rows other than r.
    """
    T = matrix(ZZ, prior.phase_matrix(perm))
    c = T*(half + delta)
    A = T*matrix(ZZ, [L.column(2*j + pattern[j]) for j in range(3)]).transpose()
    out = {}
    for r in range(4):
        axes = tuple(j for j in range(4) if j != r)
        B = matrix(QQ, [A.row(j) for j in axes]); determinant = B.det()
        if not determinant:
            continue
        assert abs(determinant) == 1
        ranges = [range(int((c[j]+sum(min(0, a) for a in A.row(j))).ceil()),
                        int((c[j]+sum(max(0, a) for a in A.row(j))).floor())+1)
                  for j in axes]
        for k in product(*ranges):
            t = B.solve_right(vector(QQ, k)-vector(QQ, [c[j] for j in axes]))
            if all(0 < q < 1 for q in t):
                p = c + A*t
                assert p[r].denominator() != 1
                v = [0]*4
                for j, q in zip(axes, k):
                    v[j] = (q-1) % 3
                v[r] = int(p[r].floor()) % 3
                address = native.cell_address(tuple(v), axes)
                out[address] = out.get(address, 0) + int(determinant)
    return {a: c for a, c in out.items() if c}

def translate(chain, shift):
    out = {}
    for address, coefficient in chain.items():
        v, axes = native.decode_cell(3, address)
        w = tuple(int((v[j]+shift[j]) % 3) for j in range(4))
        a = native.cell_address(w, axes)
        out[a] = out.get(a, 0) + coefficient
    return out

def family_for_permutation(perm):
    T = matrix(ZZ, prior.phase_matrix(perm)); LT = T*L
    base = {p: base_cube(p, perm) for p in product(range(2), repeat=3)}
    cache = {}
    for es in product(EDGES, repeat=3):
        shift = LT*vector(ZZ, [s for e in es for s in e[0]])
        cache[es] = translate(base[tuple(e[1] for e in es)], shift)
    columns = []
    for ii in product(range(10), repeat=3):
        loops = [LOOPS[i] for i in ii]
        chain = native.add(*[(cache[es], prod(q[e] for q, e in zip(loops, es)))
                             for es in product(*(list(q) for q in loops))])
        assert native.boundary(3, chain) == {}, (perm, ii)
        coords = native.top_coordinates(chain)
        columns.append(tuple(coords.get(l, 0) for l in labels))
    return columns, base

def smith(B):
    S, U, V = B.smith_form(); assert U*B*V == S
    ds = [int(S[i, i]) for i in range(min(S.dimensions())) if S[i, i]]
    return dict(rank=len(ds), smith=ds,
                index_if_full_rank=int(abs(B.det())) if B.dimensions() == (84, 84) else None)

def main():
    prior_data = json.load(open('campaign-code/theory360/period-hodge/full84-actual-period-matrix.json'))
    old = matrix(ZZ, prior_data['native_columns'])
    identity = tuple(range(5))
    cols, bases = family_for_permutation(identity)
    B = matrix(ZZ, cols).row_module().basis_matrix()
    joint = old.stack(B).row_module().basis_matrix()
    out = {'schema': 'Theory361ActualRootCurveGraphProducts-v1',
           'curve_graph_vertices': 9, 'curve_graph_edges': 18,
           'curve_integral_H1_basis_rank': 10, 'all_graph_H1_generated_integrally': True,
           'root_curve_basis_loops': [[{'start': list(e[0]), 'axis': e[1], 'coefficient': c}
                                      for e, c in q.items()] for q in LOOPS],
           'identity_product_count': 1000,
           'identity_product_columns': [list(c) for c in cols],
           'identity_product_lattice': smith(B),
           'identity_with_actual160': smith(joint),
           'identity_basis_cubes': [{'pattern': list(p), 'chain': {str(a): c for a, c in q.items()}}
                                    for p, q in bases.items()],
           'all_product_boundaries_exact_zero': True,
           'all84_native_coordinate_comparisons': 84000,
           'source_rational_weight_cast': False, 'automatic_promotions': 0,
           'geometric_authority': 'advisory written actual rootcurve maps and dual-edge marking; independent reconstruction and root adjudication required'}
    (D/'graph-product-identity.json').write_text(json.dumps(out, indent=2)+'\n')
    print(json.dumps({k: v for k, v in out.items() if k not in ('identity_product_columns','root_curve_basis_loops','identity_basis_cubes')}, indent=2), flush=True)
    if joint.rank() == 84 and abs(joint.det()) == 1:
        return
    allcols = set(cols)
    for i, p in enumerate(permutations(range(5))):
        if p == identity:
            continue
        new, _ = family_for_permutation(p); allcols.update(new)
        if i % 10 == 0:
            print('projective placements checked', i+1, 'distinct columns', len(allcols), flush=True)
    full = matrix(ZZ, list(allcols)).row_module().basis_matrix()
    withold = old.stack(full).row_module().basis_matrix()
    out2 = {'schema': 'Theory361AllProjectiveRootCurveProducts-v1',
            'actual_products_checked': 120000, 'distinct_integral_native_columns': len(allcols),
            'family_lattice': smith(full), 'family_with_actual160': smith(withold),
            'family_hnf': [list(map(int, r)) for r in full], 'automatic_promotions': 0}
    (D/'graph-product-projective.json').write_text(json.dumps(out2, indent=2)+'\n')
    print(json.dumps({k:v for k,v in out2.items() if k != 'family_hnf'},indent=2),flush=True)

if __name__ == '__main__':
    main()
