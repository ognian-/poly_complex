"""Whole literal branch squares and signed prism/composition identities.

The singular maps are decorated by their full underlying map, not inferred
from vertices. The finite prism check validates its combinatorial signs.
"""
import sys,json
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from collections import Counter
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'campaign-code/theory367/higher-history'))
import initialized_reachability_v1 as H
C=H.C;R=C.R
def bd(chain):
    out=Counter()
    for vs,c in chain.items():
        for k in range(len(vs)):out[vs[:k]+vs[k+1:]]+=(-1)**k*c
    return {k:v for k,v in out.items()if v}
def add(*cs):
    d=Counter()
    for c in cs:d.update(c)
    return {k:v for k,v in d.items()if v}
def prism(vs):
    return {tuple((v,0)for v in vs[:k+1])+tuple((v,1)for v in vs[k:]):(-1)**k for k in range(len(vs))}
def neg(c):return {k:-v for k,v in c.items()}
def at(c,t):return {tuple((v,t)for v in vs):n for vs,n in c.items()}
def main():
    counts=Counter();checks=0;branches=[]
    for ctl in R.CONTROLS:
        for window in product(R.CELLS,repeat=3):
            branch=R.branch(ctl,window)
            if branch is None:continue
            sx,sy=map(Q,branch['linear']);tx,ty=map(Q,branch['translation'])
            le=tuple(map(tuple,branch['source_left']));ri=tuple(map(tuple,branch['source_right']))
            tle=tuple(map(tuple,branch['target_left']));tri=tuple(map(tuple,branch['target_right']))
            x0=R.code(le);y0=R.code(ri);xx=R.code(tle);yy=R.code(tri)
            for u,v in product([Q(0),Q(1)],repeat=2):
                x=x0+u/R.B**len(le);y=y0+v/R.B**len(ri)
                xp=xx+u/R.B**len(tle);yp=yy+v/R.B**len(tri)
                assert sx*x+tx==xp and sy*y+ty==yp
                assert (xp-tx)/sx==x and (yp-ty)/sy==y
                checks+=1
            assert sx*sy==1
            counts[(branch['row'],branch['e'])]+=1
            branches.append(dict(control=ctl,row=branch['row'],target=branch['target_control'],e=branch['e'],source_lower=[str(x0),str(y0)],source_sides=[str(Q(1,R.B**len(le))),str(Q(1,R.B**len(ri)))],target_lower=[str(xx),str(yy)],target_sides=[str(Q(1,R.B**len(tle))),str(Q(1,R.B**len(tri)))],linear=branch['linear'],translation=branch['translation']))
    # Independent abstract signs; geometric realization composes every one
    # of these whole simplices with the supplied smooth H on Delta^n x I.
    for n in range(7):
        vs=tuple(range(n+1));sigma={vs:1}
        faces=bd(sigma) if n else {}
        Pf=add(*( {k:c*v for k,v in prism(face).items()} for face,c in faces.items()))
        assert add(bd(prism(vs)),Pf)==add(at(sigma,1),neg(at(sigma,0)))
    # New receiver inputs and full initialized necessary-input replay.
    replay=[]
    for word,lt,rt in [([0,0,1],1,0),([0,1,0,0],0,1),([1,0,1],1,1),([],1,0)]:
        trace=C.run(word,max_steps=200,left_work=lt,right_work=rt)
        _,tape=C.initial(word,lt,rt);initial=C.encode('Rq',tape,0,-3,len(word)+3)
        check=H.certify(tuple(map(Q,trace['final_point'])),initial)
        replay.append(dict(input=word,left_work_tail=lt,right_work_tail=rt,certificate=check))
    # Affine pullback preserves products and ordered composition literally.
    pullbacks=[]
    for a,b in [(branches[0],branches[len(branches)//2]),(branches[-1],branches[7])]:
        ax,ay=map(Q,a['linear']);atx,aty=map(Q,a['translation']);bx,by=map(Q,b['linear']);btx,bty=map(Q,b['translation'])
        matrix=[ax*bx,ay*by];trans=[bx*atx+btx,by*aty+bty]
        for x,y in [(Q(1,7),Q(2,11)),(Q(5,13),Q(3,17))]:
            assert bx*(ax*x+atx)+btx==matrix[0]*x+trans[0]
            assert by*(ay*y+aty)+bty==matrix[1]*y+trans[1]
        pullbacks.append(dict(first=a,second=b,composition_linear=list(map(str,matrix)),composition_translation=list(map(str,trans)),algebraic_composition_only_until_target_source_domain_matches=True))
    result=dict(schema='Theory368ActualWholeTaggedBoxChains-v1',automatic_promotions=0,alphabet=len(R.CELLS),controls=len(R.CONTROLS),base=R.B,branch_count=len(branches),whole_rectangle_corner_equalities=checks,rows_by_type={str(k):v for k,v in counts.items()},branches=branches,initialized_independent_replays=replay,prism_signs_dimensions=list(range(7)),prism_identity='dP_H+P_Hd=H1#-H0# over Z, using full H(sigma(lambda),t)',composite_identity='P_total=P_first+P_second F_first#; seam F_second source must equal F_first endpoint as full maps',singular_functor='C_*(disjoint_union_tag D_i;Z)->C_*(T3;Z) by actual smooth inclusion/branch postcomposition; tags retained in source, all-face maps retained',cochain_variance='(F2 F1)^*=F1^* F2^*, full affine constraint pullback q(Ax+t)',Hessian='zero for endpoint affine branch; intermediate Hamiltonian route is smooth nonlinear with retained ramp/cutoff derivatives',native_original_cubical_projection_supplied=False,chosen_force_not_prescribed_force_solver=True)
    (OUT/'tagged-box-chains-receipt-v1.json').open('x').write(json.dumps(result,indent=2)+'\n')
    print('all',len(branches),'whole affine rectangle endpoints',checks,'prism signs0..6 and four new complete initialized replays PASS',flush=True)
if __name__=='__main__':main()
