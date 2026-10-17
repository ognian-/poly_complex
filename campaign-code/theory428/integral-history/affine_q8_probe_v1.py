from sage.all import *
from pathlib import Path
from itertools import product
D=Path(__file__).resolve().parent;R=D.parents[2]
s=(R/'campaign-code/theory426/integral-history/q8_metric_transport_v1.py').read_text();ns={'__file__':str(R/'campaign-code/theory426/integral-history/q8_metric_transport_v1.py')};exec(s[:s.index('if len(sys.argv)==2:')],ns)
P,E,rho=ns['P'],ns['E0'],ns['rho'];qs=[P*A*E for A in rho];vs=list(product(range(3),repeat=4));out=[]
for Q in qs:
 C=Q.inverse().T; B=matrix(ZZ,80,4,lambda a,i:-floor(sum(C[j,i]*vs[a+1][j]for j in range(4))/3+QQ(1)/6));perm=[vs.index(tuple(int(v%3)for v in Q*vector(ZZ,x)))for x in vs];Z=matrix(ZZ,80,80,lambda i,j:int(perm[j+1]==i+1));F=block_matrix([[C,zero_matrix(ZZ,4,80)],[B,Z]]);out.append(F)
for a in range(8):
 for b in range(8):
  c=qs.index(qs[a]*qs[b]);err=out[a]*out[b]-out[c]
  if err:print('FAIL',a,b,len(err.dict()));raise SystemExit(1)
print('PASS exact full84 representation',[(i,len(F[4:,:4].dict()))for i,F in enumerate(out)])
