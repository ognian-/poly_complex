"""Constructive zero-map kernel corrections for literal general ruling seams."""
import sys
import json
from pathlib import Path
from fractions import Fraction as Q
from collections import defaultdict
ROOT = Path.cwd(); OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "apoly"))
sys.path.insert(0, str(ROOT / "campaign-code/theory366/higher-history"))
import theory350_geometry as M
import theory351_geometry as A
import general_filler_lift_probe_v1 as L
import filler_budget_v1 as Budget


def collect(*chains):
    return M._domain_collect(tuple(x for chain in chains for x in chain))


def tup(d):
    return tuple((c, vs) for vs, c in d.items() if c)


def domain(k, l, m):
    K = k * l * m
    D = L.lift(A.four_filler(k*l, m, axis=0), K)
    D += tuple((-c, vs) for c, vs in L.lift(A.four_filler(k, l*m, axis=0), K))
    D += tuple((-c, vs) for c, vs in L.lift(A.cover_push(A.four_filler(l,m,axis=0),k), K))
    for j in range(m):
        D += L.lift(A.four_filler(k,l,axis=0), K, phase_shift=j*k*l)
    return D, K


def shift(chain, d=Q(1)):
    return tuple((c,tuple((u,t+d,e) for u,t,e in vs)) for c,vs in chain)


def negate(chain):
    return tuple((-c,vs) for c,vs in chain)


def kernel_correct(D, K):
    """Fill dD by an actual four-chain E with F_K#E literally zero.

    Polar corner cycles are closed first. The remaining closed phase chain
    is filled twice with paired apices, so its complete mapped cones cancel.
    """
    bd = M._domain_boundary(D)
    sides = {x:[] for x in ["pole0","pole1","phase0","phase1","other"]}
    for vs,c in bd.items():
        kind = "pole0" if all(v[0]==0 for v in vs) else "pole1" if all(v[0]==1 for v in vs) else "phase0" if all(v[1]==0 for v in vs) else "phase1" if all(v[1]==1 for v in vs) else "other"
        sides[kind].append((c,vs))
    if sides['other']:
        raise ValueError('unresolved interior domain seam')
    assert not collect(shift(sides['phase0']),sides['phase1'])
    corner_fillers = []
    pole_fillers = []
    phase0_corners = []
    for u, name in [(Q(0),'pole0'),(Q(1),'pole1')]:
        P = tuple(sides[name]); q = M._domain_boundary(P)
        q0 = tuple((c,vs)for vs,c in q.items()if all(v[1]==0 for v in vs))
        q1 = tuple((c,vs)for vs,c in q.items()if all(v[1]==1 for v in vs))
        assert len(q0)+len(q1)==len(q)
        assert not collect(shift(q0),q1)
        assert not M._domain_boundary(q0)
        assert sum(c for c,vs in q0)==0
        J0 = M._cone((u,Q(0),Q(1)),q0)
        J = J0 + negate(shift(J0))
        assert M._domain_boundary(J)==q
        closed = P+negate(J)
        assert not M._domain_boundary(closed)
        assert sum(c for c,vs in closed)==0
        pole_cone = M._cone((u,Q(0),Q(1)),closed)
        assert M._domain_boundary(pole_cone)==collect(closed)
        # F is constant at a pole, but unnormalized constant simplexes do
        # not vanish individually. The exact zero coefficient sum is used.
        assert not M.chain_dictionary(L.target(pole_cone,K))
        corner_fillers.append(J); pole_fillers.append(pole_cone);phase0_corners.append(J0)
    S = tuple(sides['phase0'])+tuple(x for chain in phase0_corners for x in chain)
    assert not M._domain_boundary(S)
    phase_cone = M._cone((Q(0),Q(0),Q(1)),S)
    paired_phase = phase_cone+negate(shift(phase_cone))
    assert not M.chain_dictionary(L.target(paired_phase,K))
    E = tuple(x for chain in pole_fillers for x in chain)+paired_phase
    assert M._domain_boundary(E)==bd
    assert not M.chain_dictionary(L.target(E,K))
    closed_D = D+negate(E)
    assert not M._domain_boundary(closed_D)
    G = M._cone((Q(0),Q(0),Q(1)),closed_D)
    assert M._domain_boundary(G)==collect(closed_D)
    return G, E, {'side_counts':{x:len(v)for x,v in sides.items()},
                  'corner_fillers':sum(len(v)for v in corner_fillers),
                  'zero_map_correction_simplices':len(E),
                  'five_domain_simplices':len(G),
                  'domain_l1':sum(abs(c)for c,vs in D),
                  'correction_l1':sum(abs(c)for c,vs in E),
                  'five_l1_bound':sum(abs(c)for c,vs in G)}


def five_filler(k,l,m,axis=0,reduced=None,max_simplexes=100000):
    estimate=Budget.guard_five([k,l,m],max_simplexes)
    D,K=domain(k,l,m)
    G,E,detail=kernel_correct(D,K)
    chain=A._mapped(G,K,lambda v:v[2],axis=axis,reduced=reduced)
    expected=A.triple_residual(k,l,m,axis=axis,reduced=reduced)
    assert M.boundary(chain)==M.chain_dictionary(expected)
    assert len(chain)<=estimate['five_precollection_upper']
    detail['preallocation_resource_estimate']=estimate
    return chain,detail


def main():
    rows = []
    fixtures=[(k,l,m)for k in range(1,4)for l in range(1,4)for m in range(1,4)]+[(5,2,3),(2,5,3),(3,2,5)]
    for k,l,m in fixtures:
        D,K = domain(k,l,m); bd = M._domain_boundary(D)
        sides = {x:[] for x in ["pole0","pole1","phase0","phase1","other"]}
        for vs,c in bd.items():
            kind = "pole0" if all(v[0]==0 for v in vs) else "pole1" if all(v[0]==1 for v in vs) else "phase0" if all(v[1]==0 for v in vs) else "phase1" if all(v[1]==1 for v in vs) else "other"
            sides[kind].append((c,vs))
        pair = collect(shift(sides['phase0'],Q(1)),sides['phase1'])
        G,E,detail=kernel_correct(D,K)
        actual=L.target(G,K)
        expected=A.triple_residual(k,l,m,axis=0)
        assert M.boundary(actual)==M.chain_dictionary(expected)
        rows.append({'powers':[k,l,m],'common_winding':K,'complete_actual_map_boundary':True,
                     'phase_pair_residual':len(pair),'correction_maps_literally_zero':True,**detail})
        print((k,l,m),'literal five filler',len(actual),'zero-map correction',len(E),'PASS',flush=True)
        if (k,l,m)==(2,3,2):
            (OUT/'general5-actual-232-chain-v1.json').write_text(json.dumps({'powers':[k,l,m],'actual_chain':M.encode_chain(actual),'domain_chain':L.enc(G),'zero_map_correction':L.enc(E)},indent=2)+'\n')
    (OUT/'general5-kernel-seam-receipt-v1.json').write_text(json.dumps({'schema':'Theory367LiteralGeneralRulingFiveFiller-v1','automatic_promotions':0,'rows':rows,'universal_scope':'Every positive integer triple; arbitrary finite exact rational descriptor output; no bounded power normalization imported','complete_target_maps_not_vertex_interpolation':True,'unnormalized_constant_chains_retained':True,'actual_original_Work2_C4_added':0},indent=2)+'\n')


if __name__ == '__main__':main()
