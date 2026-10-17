"""2609.31389 hollow quadratic rounding on actual retained metric receivers."""
from sage.all import *
from pathlib import Path
from itertools import product
import json
D=Path(__file__).resolve().parent;R=D.parents[2];RB=RealBallField(256)
old=json.load(open(R/'campaign-code/theory428/integral-history/metric-minor-output-v1.json'))
def rounded(M,v):
 if M.nrows()!=len(v)or any(M[i,i]for i in range(len(v)))or any(abs(x)>1 for x in v):raise ValueError('symmetric hollow and cube guards')
 x=vector(RB,list(v));before=x*M*x;trace=[]
 for i in range(len(x)):
  a=sum(M[i,j]*x[j]for j in range(len(x))if j!=i);b=x*M*x;old=x[i];assert a==0 or a>0 or a<0;x[i]=1 if a>=0 else -1;c=x*M*x;increment=2*(x[i]-old)*a;assert increment==0 or increment>0;trace.append(dict(coordinate=i,chosen=1 if x[i]>0 else -1,value=str(c)))
 assert x*M*x>=before;return x,trace
rows=[]
for rr in [old['rows'][0],old['rows'][2]]:
 G=matrix(QQ,rr['Gram']);assert G.is_symmetric() and G.is_positive_definite();n=G.nrows();N=diagonal_matrix(RB,[1/RB(G[i,i]).sqrt()for i in range(n)]);U=N*G*N;assert all(1 in U[i,i] for i in range(n));
 for i in range(n):U[i,i]=1
 M=U-identity_matrix(RB,n)
 for changed in [False,True]:
  v=vector(RB,[QQ((-1)**i*(i+1))/QQ(n+2+(1 if changed else 0))for i in range(n)]);eps,trace=rounded(M,v);initial=v*M*v;value=eps*M*eps;maximum=max(vector(RB,s)*M*vector(RB,s)for s in product([-1,1],repeat=n));assert value>=initial
  rows.append(dict(receiver=rr['receiver'],changed=changed,Gram=rr['Gram'],unit_Gram=[[str(z)for z in row]for row in U],initial=list(map(str,v)),signs=[1 if z>0 else -1 for z in eps],hollow_before=str(initial),hollow_after=str(value),normalized_signed_squared_length=str(n+value),exhaustive_maximum=str(maximum),trace=trace))
# Use the genuine two-parameter KKT box: coordinate rounding stays inside it.
p=json.load(open(R/'campaign-code/theory428/integral-history/work2-two-parameter-output-v1.json'));PP=PolynomialRing(QQ,names=('a','b'));a,b=PP.gens();E=PP(p['energy']);da,db=QQ(p['a_halfwidth']),QQ(p['b_halfwidth']);F=E(a*da,b*db);H=matrix(QQ,3,3);H[0,1]=H[1,0]=F.monomial_coefficient(a)/2;H[0,2]=H[2,0]=F.monomial_coefficient(b)/2;H[1,2]=H[2,1]=F.monomial_coefficient(a*b)/2
# Keep constant coordinate0=1; linearity of hollow expression permits conditional rounding1,2.
box=[]
for av,bv in [(QQ(1)/3,-QQ(2)/5),(-QQ(1)/2,QQ(1)/4)]:
 x=vector(QQ,[1,av,bv]);before=F(av,bv)
 for i in [1,2]:x[i]=1 if sum(H[i,j]*x[j]for j in range(3)if j!=i)>=0 else -1
 after=F(x[1],x[2]);assert after>=before
 box.append(dict(input=[str(av*da),str(bv*db)],rounded=[str(x[1]*da),str(x[2]*db)],energy_before=str(before),energy_after=str(after),full81_sector_KKT_box_retained=True))
try:rounded(-identity_matrix(QQ,2),vector(QQ,[0,0]));raise AssertionError('nonhollow accepted')
except ValueError:pass
out=dict(schema='Theory429ActualMetricSignRounding-v1',status='PASS',source='2609.31389 lemma rounding lines149-158',rows=rows,actual_Work2_box_corners=box,hostile_negative_diagonal='M=-I,v=0 has all sign values -n<0; hollow guard is essential',guard='Exact formal radical unit normalization with 256-bit certified ball sign/energy bounds, distinct actual Grams. Conditional rounding does not identify metrics or minimize the Work2 objective; it selects a valid boundary point with no smaller energy. Not a full parameter fan.',automatic_promotions=0)
(D/'metric-rounding-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS4normalizedmetrics2actualphasecorners',flush=True)
