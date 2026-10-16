"""Evaluate and check the original cellular ternary Jacobi homotopy."""
from sage.all import *
from pathlib import Path
from itertools import product
import json,sys

def compute(req):
 if req.get('receiver','original-moment-cellular')!='original-moment-cellular':raise ValueError('Originalmomentcellularreceiverrequired')
 if req.get('coefficient_ring','Z[1/2]')!='Z[1/2]':raise ValueError('Savedternaryhomotopyrequires1/2;integralZauthoritynotprovided')
 g=req.get('g',1)
 if type(g)is not int:raise ValueError('g mustbeinteger')
 D=Path(__file__).parent;data=json.load(open(D/'moment-full-homotopy-output-v1.json'));R=PolynomialRing(QQ,'g');G=R.gen();vals={(tuple(r['degrees']),tuple(r['basis_indices'])):matrix(QQ,2,2,[R(c)(g)for c in r['value']])for r in data['skew_values']};H=matrix(QQ,[[1,0],[0,-1]]);E=matrix(QQ,[[0,1],[0,0]]);F=matrix(QQ,[[0,0],[1,0]]);P=matrix(QQ,[[1,0],[0,0]]);bs=[H,E,F];zero=zero_matrix(QQ,2);T=matrix(QQ,[[1,g],[0,1]]);ad=lambda a:T*a*T.inverse();d=lambda a:ad(a)-a;pr=lambda a:a-a.trace()*P
 def br(a,b,da,db):return a*b-b*a if da==db==0 else pr(a*b-b*ad(a))if da==0 and db==1 else-pr(b*a-a*ad(b))if da==1 and db==0 else zero
 def coords(a):return [a[0,0],a[0,1],a[1,0]]
 def tri(abc,degs):
  cs=list(map(coords,abc));return sum((cs[0][i]*cs[1][j]*cs[2][k]*vals.get((tuple(degs),(i,j,k)),zero)for i,j,k in product(range(3),repeat=3)),zero)
 for degs in product([0,1],repeat=3):
  for ids in product(range(3),repeat=3):
   a,b,c=[bs[i]for i in ids];da,db,dc=degs;J=br(a,br(b,c,db,dc),da,db+dc)-br(br(a,b,da,db),c,da+db,dc)-(-1)**(da*db)*br(b,br(a,c,da,dc),db,da+dc);abc=[a,b,c];lhs=d(tri(abc,degs))if sum(degs)==1 else zero
   for i in range(3):
    if degs[i]==0:
     aa=list(abc);aa[i]=d(aa[i]);dd=list(degs);dd[i]=1;lhs+=(-1)**sum(degs[:i])*tri(aa,dd)
   assert lhs==J
 return dict(schema='Theory421MomentTernaryCheckedInstance-v1',status='PASS',g=g,coefficient_ring='Z[1/2]',identity_tests=216,authority='Exactarity3Jacobi homotopyonly',native_composable=False,remaining='Arity4+highercoherence,integral/dividedoperations andambientFloercomparison',automatic_promotions=0)
if __name__=='__main__':
 try:print(json.dumps(compute(json.load(open(sys.argv[1]))),indent=2))
 except ValueError as e:print(json.dumps(dict(status='REJECTED',reason=str(e),automatic_promotions=0)));sys.exit(2)
