"""A changed general-unitary direction at the actual continued NPT center."""
from pathlib import Path
import os,json
ROOT=Path('/home/ogi-agent/github/poly_complex');D=ROOT/'campaign-code/theory406/analytic';os.chdir(ROOT)
src=Path('campaign-code/theory404/analytic/npt_work2_spatial_v1.py').read_text()
ns={'__file__':str(D/'npt_rotation_v1.py')};exec(src[:src.index('H=Hs[0];rows=[]')],ns)
QQ,AA,R,matrix,blocks,spectral,q,lam,enc=[ns[k]for k in ['QQ','AA','R','matrix','blocks','spectral','q','lam','enc']]

def evaluate(t,which):
    U=matrix(AA,[[1-t*t,-2*t],[2*t,1-t*t]])/(1+t*t)
    As=[[A if k!=which else U*A*U.transpose() for k,(_,A)in enumerate(blocks[r])]for r in range(2)]
    ent=R(0);prod=R(0)
    for r in range(2):
        for k,A in enumerate(As[r]):
            ell=spectral(A,matrix(AA,A.nrows()))[0]
            logrel=ell+R(QQ(27)/(q if r==0 else 1-q)).log()*matrix.identity(R,A.nrows())
            Ar=A.change_ring(R)
            G=lam*(Ar-matrix.diagonal(R,Ar.diagonal()))+Ar-R(q if r==0 else 1-q)*(As[0][k]+As[1][k]).change_ring(R)
            ent+=(Ar*logrel).trace();prod+=(G*logrel).trace()
    pt=[]
    for r in range(2):
        C=matrix(AA,3)
        for ii in range(3):
            ix=10*ii;kk=next(kk for kk,(ids,_)in enumerate(blocks[r])if ix in ids);pos=blocks[r][kk][0].index(ix);C[ii,ii]=As[r][kk][pos,pos]
        for kk,(ii,jj)in enumerate(ns['ns']['pairs']):C[ii,jj]=C[jj,ii]=As[r][kk][0,1]
        pt.append(min(C.eigenvalues()))
    return ent,prod,pt,min(e for br in As for A in br for e in A.eigenvalues())

base=evaluate(QQ(0),0);rows=[]
for block in [0,1,2]:
    for t in [QQ(1)/1000,-QQ(1)/1000,QQ(1)/500,-QQ(1)/500]:
        ent,prod,pt,floor=evaluate(t,block)
        assert ent.overlaps(base[0]) and floor>0 and min(pt)<0
        rows.append({'rotated_block':block,'Cayley_parameter':str(t),'entropy':enc(ent),
                     'production':enc(prod),'quotient':enc(prod/ent),
                     'quotient_difference':enc(prod/ent-base[1]/base[0]),
                     'improved':(prod/ent).upper()<(base[1]/base[0]).lower(),
                     'positive_floor':enc(floor),'partial_transpose_minima':[enc(v)for v in pt]})
out={'schema':'Theory406ActualNPTGeneralRotation-v1','automatic_promotions':0,'checks':rows,
     'baseline_quotient':enc(base[1]/base[0]),'improvements':sum(x['improved']for x in rows),
     'receiver':'Actual completed403 54-state center tensored constantly over the original81-state L81, same reference q2/5 and lambda17/10.',
     'constructor':'Conjugate one actual real2x2 block by the rational orthogonal Cayley rotation U(t) in both reset corners. This unitary is generally not local for M9|M3; NPT is verified afresh.',
     'proof':'Spectrum, positivity and corner-scalar reference entropy are preserved exactly. Reset production is invariant under common conjugation. Pinching production changes: writing A=mI+z sigma_z+x sigma_x and logA=c0 I+c1(z sigma_z+x sigma_x), its contribution is2 lambda c1*x(t)^2. A constant spatial field has zero original L81 production. The certified ratios include the complete internal generator.',
     'guards':['This supplies changed finite general-unitary witnesses, not the all-direction optimum or a global minimum.','NPT is checked, not inferred from nonlocal-unitary invariance.','The fixed smooth geometric encoding remains excluded by the separate local-diffusion obstruction.'], 'native_ports':0}
(D/'npt-rotation-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS 12 positive NPT rotations;',out['improvements'],'strict improvements')
