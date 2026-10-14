"""Actual six-angle derivative and simultaneous descent at the412 witness."""
from pathlib import Path
import json
D=Path(__file__).resolve().parent
src=Path('campaign-code/theory412/analytic/npt_corner_v1.py').read_text();ns={'__file__':str(D/'npt_tangent_v1.py')};exec(src[:src.index('E,P=evaluate')],ns)
QQ,AA,R,matrix,spectral,q,lam,seed,evaluate=[ns[k]for k in ['QQ','AA','R','matrix','spectral','q','lam','seed','evaluate']]
old=json.load(open('campaign-code/theory412/analytic/npt-corner-output-v1.json'))['best'];r,k,t=old['corner'],old['block'],QQ(old['cayley_parameter']);U=matrix(AA,[[1-t*t,-2*t],[2*t,1-t*t]])/(1+t*t)
seed[r][k]=U*seed[r][k]*U.T;E,P=evaluate(seed);K=matrix(R,[[0,-1],[1,0]]);der=[]
for r in range(2):
 for k in range(3):
  B=seed[r][k].change_ring(R);dA=2*(K*B-B*K);logs=[]
  for rr in range(2):
   pr=q if rr==0 else 1-q;A=seed[rr][k];logs.append(spectral(A,matrix.identity(AA,2))[0]+R(QQ(27)/pr).log()*matrix.identity(R,2))
  pr=q if r==0 else 1-q;G=lam*(B-matrix.diagonal(R,B.diagonal()))+B-R(pr)*(seed[0][k]+seed[1][k]).change_ring(R)
  dGself=lam*(dA-matrix.diagonal(R,dA.diagonal()))+(1-R(pr))*dA
  dGother=-R(1-pr)*dA;dlog=2*(K*logs[r]-logs[r]*K)
  dp=(dGself*logs[r]+G*dlog+dGother*logs[1-r]).trace();dq=dp/E
  assert not dq.contains_zero();der.append(dict(corner=r,block=k,quotient_derivative_ball=str(dq),sign=1 if dq.lower()>0 else -1))
arr=[[A for A in row]for row in seed]
for row in der:
 r,k=row['corner'],row['block'];t=-QQ(row['sign'])/100000;U=matrix(AA,[[1-t*t,-2*t],[2*t,1-t*t]])/(1+t*t);arr[r][k]=U*arr[r][k]*U.T;row['changed_parameter']=str(t)
e,p=evaluate(arr);gain=P/E-p/e;assert gain.lower()>0 and(e-E).contains_zero()
init=Path('campaign-code/theory409/analytic/npt_independent_v1.py').read_text();bb={'__file__':str(D/'npt_tangent_v1.py')};exec(init[:init.index('center=')],bb);blocks=bb['blocks'];cs=[]
for rr in range(2):
 C=matrix(AA,3)
 for i in range(3):
  ix=10*i;kk=next(kk for kk,(ids,_)in enumerate(blocks[rr])if ix in ids);pos=blocks[rr][kk][0].index(ix);C[i,i]=arr[rr][kk][pos,pos]
 for kk,(i,j)in enumerate([(0,1),(0,2),(1,2)]):C[i,j]=C[j,i]=arr[rr][kk][0,1]
 cs.append(C.det())
assert any(x<0 for x in cs)
out=dict(schema='Theory413ActualNPTSixAngleTangent-v1',status='PASS',input='Actual412improvedindependentrotationstate, with411populationdelta retained; q2/5,lambda17/10.',old_quotient=str(P/E),analytic_derivatives=der,new_quotient=str(p/e),certified_gain=str(gain),entropy_unchanged=True,PT_determinants=list(map(lambda x:str(R(x)),cs)),NPT_exact=True,formula='dA=2[K,A],dlogA=2[K,logA]; differentiatebothstates resetcrosscoupling andpinchingproduction, then dividebyfixedentropy.',hostile='Droppingthe otherstates resetderivative -p_other*dA omits anactualterm; coordinates areindependentanglevariations, not oneglobalrotation.',remaining='All54state constrainedstationarity, globaloptimum, independentpopulationdirections, originalsmoothmetric andphysicalclock remain; nooptimumfromstrictdescent.',automatic_promotions=0,native_composable=False)
(D/'npt-tangent-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS new six-angle descent',gain)
