"""Joint block rotations and population tests at the actual54-state center."""
from pathlib import Path
import os,json
ROOT=Path('/home/ogi-agent/github/poly_complex');D=ROOT/'campaign-code/theory407/analytic';os.chdir(ROOT)
src=Path('campaign-code/theory406/analytic/npt_rotation_v1.py').read_text()
# Load original stored center and its evaluator, without rerunning old tests.
ns={'__file__':str(D/'npt_joint_v1.py')};exec(src[:src.index('base=evaluate')],ns)
QQ,AA,R,matrix,blocks,spectral,q,lam,enc=[ns[k]for k in ['QQ','AA','R','matrix','blocks','spectral','q','lam','enc']]
def evaluate(t,pop=QQ(0)):
    Us=[matrix(AA,[[1-v*v,-2*v],[2*v,1-v*v]])/(1+v*v)for v in t]
    As=[[Us[k]*A*Us[k].transpose() if k<3 else A for k,(_,A)in enumerate(blocks[r])]for r in range(2)]
    for r in range(2):
        # Actual diagonal population direction in one retained2x2 block;
        # each corner trace stays fixed, so normalization/reference are unchanged.
        As[r][0]=As[r][0]+pop*matrix(AA,[[1,0],[0,-1]])
    floor=min(e for br in As for A in br for e in A.eigenvalues())
    if floor<=0:return {'admissible':False,'positive_floor':enc(floor)}
    ent=R(0);prod=R(0)
    for r in range(2):
        for k,A in enumerate(As[r]):
            ell=spectral(A,matrix(AA,A.nrows()))[0]
            lr=ell+R(QQ(27)/(q if r==0 else 1-q)).log()*matrix.identity(R,A.nrows());Ar=A.change_ring(R)
            G=lam*(Ar-matrix.diagonal(R,Ar.diagonal()))+Ar-R(q if r==0 else 1-q)*(As[0][k]+As[1][k]).change_ring(R)
            ent+=(Ar*lr).trace();prod+=(G*lr).trace()
    pt=[]
    for r in range(2):
        C=matrix(AA,3)
        for i in range(3):
            ix=10*i;k=next(k for k,(ids,_)in enumerate(blocks[r])if ix in ids);pos=blocks[r][k][0].index(ix);C[i,i]=As[r][k][pos,pos]
        for k,(i,j)in enumerate(ns['ns']['ns']['pairs']):C[i,j]=C[j,i]=As[r][k][0,1]
        pt.append(min(C.eigenvalues()))
    return {'admissible':True,'entropy':enc(ent),'production':enc(prod),'quotient':enc(prod/ent),'positive_floor':enc(floor),'NPT':[enc(v)for v in pt],'NPT_verified':min(pt)<0}
base=evaluate([QQ(0)]*3);baseR=R(*[QQ(x)for x in base['quotient']]);rows=[]
for step in [QQ(1)/500,QQ(1)/100,QQ(1)/50]:
    for pop in [QQ(0),QQ(1)/100000,-QQ(1)/100000]:
        t=[step,step,-step];res=evaluate(t,pop)
        if res['admissible']:res['strict_improvement']=R(*[QQ(x)for x in res['quotient']]).upper()<baseR.lower()
        rows.append({'parameters':list(map(str,t)),'population':str(pop),**res})
assert all(x['admissible'] and x['NPT_verified']for x in rows)
out={'schema':'Theory407ActualJointNPTDirections-v1','automatic_promotions':0,'baseline':base,'checks':rows,'strict_improvements':sum(x['strict_improvement']for x in rows),
 'receiver':'Actual54-state center, q2/5,lambda17/10, constant tensor field on original81-state L81. All3 actual2x2 blocks rotate simultaneously and one diagonal population direction is varied.',
 'proof':'Cayley rotations preserve spectra at pop0; nonzero population is evaluated with full matrix logarithms, corner reset and pinching terms. Positive eigenvalues and actual partial transpose witness are checked for every input. Constant spatial field has exactly zero original L81 production.',
 'guard':'Nine explicit new positive NPT witnesses are not an all-direction/global optimum or the original smooth angular generator identification.','native_composable':False}
(D/'npt-joint-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS9 joint rotations/populations, strict improvements',out['strict_improvements'])
