"""Exact retained-memory construction on the literal 81-puncture Work2 metric.

No atlas admission. Rational coordinates retain their non-Euclidean Gram matrices.
"""
from pathlib import Path
import hashlib, json
from sage.all import QQ, ZZ, matrix, vector, block_matrix

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).parent

def enc(a):
    return [[str(x) for x in row] for row in a.rows()]

def pin(p):
    raw = p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)), bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())

def certificate(L, groups, zs=(QQ(2), QQ(5))):
    n = L.nrows()
    assert L.ncols() == n and L == L.T
    assert sorted(x for g in groups for x in g) == list(range(n))
    assert all(g for g in groups)
    m = len(groups)
    J = matrix(QQ, n, m)
    U = matrix(QQ, n, n-m)
    col = 0
    for a, group in enumerate(groups):
        for i in group:
            J[i, a] = 1
        for i in group[:-1]:
            U[i, col], U[group[-1], col] = 1, -1
            col += 1
    G, H = J.T*J, U.T*U
    P, Q = G.inverse()*J.T, H.inverse()*U.T
    A, B, C, D = P*L*J, P*L*U, Q*L*J, Q*L*U
    assert G*B == C.T*H and H*D == D.T*H
    assert J*P + U*Q == matrix.identity(QQ, n)
    powers = []
    V = matrix(QQ, n-m, 0)
    K = C
    ranks = []
    for k in range(n-m+1):
        powers.append(K)
        W = V.augment(K)
        pivots = W.pivots()
        Vnew = W.matrix_from_columns(pivots)
        ranks.append(Vnew.ncols())
        if Vnew.ncols() == V.ncols():
            break
        V = Vnew
        K = D*K
    r = V.ncols()
    HV = V.T*H*V
    left = HV.inverse()*V.T*H
    dm, bm, cm = left*D*V, B*V, left*C
    assert V*cm == C and V*dm == D*V
    assert HV*dm == dm.T*HV and G*bm == cm.T*HV
    moments = []
    for k in range(2*(n-m)+2):
        assert B*(D**k)*C == bm*(dm**k)*cm
        moments.append(B*(D**k)*C)
    reachable = block_matrix([powers])
    gram = reachable.T*H*reachable
    assert gram.rank() == r
    # This is the positive weighted block Hankel matrix of the memory moments.
    for i in range(len(powers)):
        for j in range(len(powers)):
            assert powers[i].T*H*powers[j] == G*moments[i+j]
    resolvents = []
    for z in zs:
        full = P*(z*matrix.identity(QQ,n)+L).inverse()*J
        effective = z*matrix.identity(QQ,m)+A-bm*(z*matrix.identity(QQ,r)+dm).inverse()*cm
        assert effective*full == matrix.identity(QQ,m)
        resolvents.append(dict(z=str(z), exact=True))
    S = J.augment(U).change_ring(ZZ)
    smith = S.smith_form()[0]
    index = abs(S.det())
    expected = ZZ(1)
    for g in groups:
        expected *= len(g)
    assert index == expected
    E = J*P
    comm = E*L-L*E
    return dict(groups=groups, coarse_dimension=m, hidden_dimension=n-m,
                minimal_memory_dimension=r, Krylov_ranks=ranks,
                weighted_Hankel_rank=r, coarse_Gram=enc(G), hidden_Gram=enc(H),
                reduced_hidden_Gram=enc(HV), reduced_hidden_generator=enc(dm),
                reduced_input=enc(cm), reduced_output=enc(bm),
                all_checked_memory_moments=len(moments), resolvents=resolvents,
                integer_coordinate_index=str(index),
                Smith_diagonal=[str(smith[i,i]) for i in range(n)],
                boundary_metric_obstruction_rank=comm.rank(),
                exact_lumping=not bool(comm),
                initial_hidden_response_rank=bm.rank(),
                initial_detail_must_be_retained=bool(bm),
                native_RDIC_generator_claim=False)

def main():
    p = ROOT/'campaign-code/theory393/root/experiments/double-periodic-cup-v1.json'
    M = matrix(QQ,json.loads(p.read_bytes())['full_marked_comparison']['columns'])
    boundary = M[:,:81]
    weights = matrix.diagonal(QQ,[(1+QQ(j%3)/5)**2 for j in range(324)])
    L = boundary.T*weights*boundary
    previous = ROOT/'campaign-code/theory398/root/marked-flux-metric-v1.json'
    assert L == matrix(QQ,json.loads(previous.read_bytes())['boundary_capacitance'])
    cases = []
    for merged in [[[0,1],[3,4]], [[0,1,2]], [[0,1],[2,3],[4,5]], [list(range(81))]]:
        used = {i for g in merged for i in g}
        groups = merged+[[i] for i in range(81) if i not in used]
        if len(groups)==1:
            # Constant projection is an exact invariant control, with no memory.
            assert L*matrix(QQ,81,1,[1]*81)==0
            cases.append(dict(groups=groups,coarse_dimension=1,hidden_dimension=80,
                              minimal_memory_dimension=0,exact_lumping=True,
                              invariant_constant_control=True))
        else:
            result=certificate(L,groups)
            cases.append(result)
            print('CASE',merged,'minimal memory',result['minimal_memory_dimension'],flush=True)
    # A connected symmetric three-vertex graph has a decoupled hidden mode.
    triangle=matrix(QQ,[[2,-1,-1],[-1,2,-1],[-1,-1,2]])
    control=certificate(triangle,[[0,1],[2]])
    assert control['minimal_memory_dimension']==0 and control['hidden_dimension']==1
    # Orthogonal chain transport would force E L = L E. All changed actual
    # merges above violate it, while a purely linear nonorthogonal lift exists.
    n=81;I=matrix.identity(QQ,n);ones=matrix(QQ,n,n,[QQ(1)/n]*(n*n))
    Linv=(L+ones).inverse()-ones
    J=matrix(QQ,n,n-1);J[0,0]=J[1,0]=1
    for k in range(2,n):J[k,k-1]=1
    E=J*(J.T*J).inverse()*J.T
    F=boundary*E*Linv*boundary.T*weights
    assert F*boundary==boundary*E and F*F==F
    assert weights*F != F.T*weights
    result=dict(schema='Theory399MinimalRetainedMemoryProbe-v1',automatic_promotions=0,
                inputs=[pin(p),pin(previous)],cases=cases,
                hostile_invariant_nonzero_hidden=control,
                chain_comparison=dict(nonorthogonal_idempotent_lift_exists=True,
                    orthogonal_chain_lift_impossible_for_noncommuting_projection=True,
                    changed_receiver='finite scalar puncture graph; original 85-period and cup comparison remains separate'),
                authority='Exact rational reconstruction; written minimality proof and independent review required',
                whole_parent_closed=False,native_composable=False)
    target=OUT/'minimal-memory-output-v1.json'
    assert not target.exists()
    target.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print('PASS exact minimal memory, moments, resolvents, lattice indices and chain/metric separator')

if __name__=='__main__':
    main()
