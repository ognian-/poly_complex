"""A new literal general ruling-triple parameter-lift/seam probe.

Target map equality is checked separately from equality of lifted faces.
No abstract vanishing homology assertion emits the missing five-chain.
"""
import sys,json
from pathlib import Path
from fractions import Fraction as Q
from collections import Counter
ROOT=Path.cwd();OUT=Path(__file__).resolve().parent;sys.path.insert(0,str(ROOT/'apoly'))
import theory350_geometry as M,theory351_geometry as A
def lift(chain,K,phase_shift=0):
    return tuple((c,tuple((u,(phase+phase_shift)/K,e)for u,e,phase in maps[0]))for c,maps in chain)
def target(domain,K):return A._mapped(domain,K,lambda v:v[2],axis=0)
def enc(domain):return [[int(c),[[str(v)for v in q]for q in vs]]for c,vs in domain]
def main():
    k,l,m=2,3,2;K=k*l*m
    z=A.triple_residual(k,l,m,axis=0)
    D=lift(A.four_filler(k*l,m,axis=0),K)
    D+=tuple((-c,vs)for c,vs in lift(A.four_filler(k,l*m,axis=0),K))
    D+=tuple((-c,vs)for c,vs in lift(A.cover_push(A.four_filler(l,m,axis=0),k),K))
    for j in range(m):D+=lift(A.four_filler(k,l,axis=0),K,phase_shift=j*k*l)
    assert M.chain_dictionary(target(D,K))==M.chain_dictionary(z)
    assert not M.boundary(z)
    d=M._domain_boundary(D)
    C=M._cone((Q(0),Q(0),Q(1)),D);naive=target(C,K)
    residual=M._difference(M.boundary(naive),M.chain_dictionary(z)) if hasattr(M,'_difference') else None
    if residual is None:
        residual=dict(M.boundary(naive))
        for a,c in M.chain_dictionary(z).items():residual[a]=residual.get(a,0)-c
        residual={a:c for a,c in residual.items()if c}
    face_types=Counter()
    for vs,c in d.items():
        kind='pole0'if all(v[0]==0 for v in vs)else'pole1'if all(v[0]==1 for v in vs)else'phase0'if all(v[1]==0 for v in vs)else'phase1'if all(v[1]==1 for v in vs)else'other-seam'
        face_types[kind]+=1
    out=dict(schema='Theory366GeneralRulingLiftSeamProbe-v1',automatic_promotions=0,actual_triple=[k,l,m],common_total_winding=K,complete_actual_Z4_simplexes=len(z),lifted_domain_simplexes=len(D),target_complete_map_equality=True,target_boundary_zero=True,lifted_boundary_nonzero=bool(d),lifted_boundary_face_counts=dict(face_types),naive_cone_target_residual_nonzero=bool(residual),naive_cone_residual_map_count=len(residual),actual_missing_producer='A literal correction chain for cone(lifted boundary), retaining pole collapses and phase-sheet gluing; only then does coning produce the requested original Z4 five-filler.',all_lifted_domain_operands=enc(D),native_general_five_filler=False,ambient_general_seven_filler=False)
    (OUT/'general-filler-lift-probe-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')
    print('new actual general triple',k,l,m,'lifted faces',len(d),'naive target residual',len(residual),'bounded seam probe PASS')
if __name__=='__main__':main()
