"""Exact retained integral coordinates on the literal Work2 mark presentation.

Anchor values are not averages. This changes the full retained basis, not the
original averaging quotient or the degree of the original cycle generators.
"""
from pathlib import Path
from hashlib import sha256
import json, sys
from sage.all import ZZ, QQ, matrix, vector, block_diagonal_matrix

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).parent
sys.path.insert(0, str(ROOT / 'campaign-code/theory391/root'))
from adjacent_cube_gluing_v1 import C

def pin(p):
    b = (ROOT / p).read_bytes()
    return dict(path=p, bytes=len(b), sha256=sha256(b).hexdigest())

def enc(A):
    return [[str(x) for x in row] for row in A.rows()]

def groups(merged, n=81):
    seen = {i for g in merged for i in g}
    return merged + [[i] for i in range(n) if i not in seen]

def anchored(gs, n):
    if sorted(i for g in gs for i in g) != list(range(n)) or any(not g for g in gs):
        raise ValueError('A disjoint full partition is required')
    S = matrix(ZZ, n, n)
    col = len(gs)
    for j, g in enumerate(gs):
        for i in g:
            S[i, j] = 1
        for i in g[1:]:
            S[i, col] = 1
            col += 1
    assert col == n and abs(S.det()) == 1 and S.inverse().denominator() == 1
    return S

def schur(A, rhs, k):
    D = A[k:, k:]
    return (A[:k, :k] - A[:k, k:] * D.inverse() * A[k:, :k],
            rhs[:k] - A[:k, k:] * D.inverse() * rhs[k:])

def nested(L, M, W, B3, fine, coarse):
    n = L.nrows()
    relative = [[j for j, g in enumerate(fine) if set(g) <= set(h)] for h in coarse]
    if sorted(j for g in relative for j in g) != list(range(len(fine))):
        raise ValueError('Fine blocks must lie in coarse blocks')
    F = anchored(fine, n)
    R = block_diagonal_matrix(anchored(relative, len(fine)), matrix.identity(ZZ, n-len(fine)))
    S = F * R
    direct = anchored(coarse, n)
    transition = direct.inverse() * S
    assert abs(S.det()) == abs(transition.det()) == 1
    assert transition.denominator() == transition.inverse().denominator() == 1
    a, b, c = len(coarse), len(fine)-len(coarse), n-len(fine)
    assert b > 0 and c > 0
    J = S[:, :a]
    avg = (J.T * J).inverse() * J.T * S
    assert avg[:, :a] == matrix.identity(QQ, a)
    assert avg[:, a:] != 0
    G = S.T * S
    A = S.inverse() * L * S
    assert G * A == A.T * G
    U = block_diagonal_matrix(S, matrix.identity(ZZ, 4))
    marks = M * U
    assert marks * U.inverse() == M and B3 * marks == 0
    old_relation = vector(ZZ, [1]*81+[0]*4)
    relation = U.inverse() * old_relation
    assert marks * relation == 0 and relation in (ZZ**85)
    assert marks.T * W * marks == U.T * (M.T * W * M) * U
    init = vector(QQ, [(7*j+3) % 17 - 8 for j in range(n)])
    init[a:] = vector(QQ, [j+1 for j in range(n-a)])
    physical = S * init
    rhs = S.T * physical
    rows = []
    for z in [QQ(2), QQ(7)]:
        # Source block-inverse identity applies to this symmetric positive matrix.
        H = S.T * (z*matrix.identity(QQ, n)+L) * S
        first, rfirst = schur(H, rhs, a+b)
        sequential, rseq = schur(first, rfirst, a)
        direct_op, rdirect = schur(H, rhs, a)
        assert sequential == direct_op and rseq == rdirect
        _, forgotten = schur(H, vector(QQ, list(rhs[:a])+[0]*(n-a)), a)
        wrong_metric = z*matrix.identity(QQ, n)+S.T*L*S
        wrong_op, _ = schur(wrong_metric, rhs, a)
        rows.append(dict(z=str(z), sequential_operator_equals_direct=True,
            sequential_initialized_rhs_equals_direct=True,
            omitted_hidden_rhs_changes_result=bool(forgotten != rdirect),
            omitted_Gram_changes_operator=bool(wrong_op != direct_op)))
    assert any(r['omitted_hidden_rhs_changes_result'] for r in rows)
    assert all(r['omitted_Gram_changes_operator'] for r in rows)
    return dict(fine_groups=fine, coarse_groups=coarse, dimensions=[a,b,c],
        determinant=int(S.det()), direct_to_nested_index=1,
        inverse_integral=True, marked_cycle_count=85, original_cycle_boundary_zero=True,
        all_original_marks_reconstructed=True, full_original_weighted_Gram_retained=True,
        sole_relation=list(map(str, relation)), averaging_readout=enc(avg[:,a:]),
        averaging_denominator=int(avg.denominator()), average_is_not_anchor=True,
        transformed_generator_positive_offdiagonal_entries=sum(1 for i in range(n) for j in range(n) if i!=j and A[i,j]>0),
        resolvents=rows, basis=enc(S), metric=enc(G),
        no_full_original_graded_cup_or_native_map_claimed=True)

def krylov(L, merged, selected):
    old = groups(merged)
    if any(sum(i in selected for i in g)>1 for g in old):
        raise ValueError('The original DPP coordinate selection must be independent')
    split = []
    for g in old:
        hit = [i for i in g if i in selected]
        split.extend([hit, [i for i in g if i not in selected]] if hit and len(g)>1 else [g])
    S = anchored(split, 81)
    J = S[:, :len(split)].change_ring(QQ)
    space = J.column_space()
    ranks = [space.dimension()]
    while ranks[-1] < 81:
        basis = space.basis_matrix().T
        newspace = basis.augment(L*basis).column_space()
        ranks.append(newspace.dimension())
        if ranks[-1] == ranks[-2]:
            break
        space = newspace
    E = J*(J.T*J).inverse()*J.T
    return dict(merged=merged, selected=selected, join_rank=J.ncols(),
        exact_rational_Krylov_ranks=ranks, final_dimension=ranks[-1],
        metric_commutator_rank=int((L*E-E*L).rank()),
        arbitrary_commuting_range_extension_is_identity=(ranks[-1]==81),
        extra_dimensions_required=81-J.ncols(),
        guards=['Only these four joins and the unchanged 81-dimensional metric operator.',
                'Augmented state spaces, changed metrics and noncommuting readouts are not excluded.'])

def main():
    mp = 'campaign-code/theory393/root/experiments/double-periodic-cup-v1.json'
    lp = 'campaign-code/theory398/root/marked-flux-metric-v1.json'
    M = matrix(ZZ, json.loads((ROOT/mp).read_bytes())['full_marked_comparison']['columns'])
    B = M[:,:81]
    W = matrix.diagonal(QQ, [(1+QQ(j%3)/5)**2 for j in range(324)])
    L = B.T*W*B
    assert L == matrix(QQ, json.loads((ROOT/lp).read_bytes())['boundary_capacitance'])
    B3 = matrix(ZZ,486,324,{(i,j):v for j in range(324) for i,v in C.boundary(3,{j:1}).items()})
    assert B3*M == 0 and M.rank()==84
    nr=[]
    for f,c in [([[0,1]],[[0,1,2]]), ([[0,1],[3,4]],[[0,1,2],[3,4,5]]), ([[0,1,2]],[[0,1,2,3,4]])]:
        row=nested(L,M,W,B3,groups(f),groups(c));nr.append(row)
        print('anchored',row['dimensions'],'index',row['direct_to_nested_index'],'average denominator',row['averaging_denominator'],flush=True)
    kr=[]
    for g,s in [([[0,1,2],[4,5]],[0]), ([[0,1,2],[4,5]],[0,4]), ([[0,1,2,3],[5,6,7]],[2,6]), ([[0,1,2]],[4])]:
        row=krylov(L,g,s);kr.append(row);print('Krylov',row['exact_rational_Krylov_ranks'],flush=True)
    hostile=[]
    for name,fn in [('overlapping-partition',lambda:anchored([[0,1],[1]],2)),('nonnested',lambda:nested(L,M,W,B3,groups([[0,1]]),groups([[0,2]]))),('dependent-DPP-selection',lambda:krylov(L,[[0,1,2]],[0,1]))]:
        try:fn()
        except ValueError as e:hostile.append(dict(name=name,rejected=str(e)))
        else:raise AssertionError('Hostile accepted: '+name)
    out=dict(schema='Theory401IntegralRetainedMemory-v1',automatic_promotions=0,
        inputs=[pin(mp),pin(lp),pin('campaign-code/theory391/root/adjacent_cube_gluing_v1.py')],
        actual_receiver='Original 324 degree-three cell coordinates with 81 boundary-star and four ambient cycle columns; no fourth cells added to the retained complex.',
        nested=nr,DPP_Krylov=kr,hostile=hostile,native_composable=False,whole_parent_closed=False,
        authority='Exact finite rational/integer construction pending independent/root review; full basis retention is distinct from integral averaging or a full graded native adapter.')
    p=OUT/'integral-retained-memory-output-v2.json';assert not p.exists();p.write_text(json.dumps(out,sort_keys=True,indent=2,default=lambda x: int(x) if x in ZZ else str(x))+'\n')

if __name__=='__main__':main()
