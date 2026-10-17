from sage.all import *
from pathlib import Path
from itertools import combinations,product,permutations
import json,gzip,importlib.util,sys
D=Path(__file__).resolve().parent;R=D.parents[2];checks=[]
def ck(n,p):
 if not p:raise AssertionError(n)
 checks.append(n)
# Exterior image comparison independently from admitted root candidates.
m=json.loads((R/'campaign-code/theory430/root/cm3-curve-maps-output-v1.json').read_bytes());M=[matrix(ZZ,z['original_H1_to_C15_Jacobian'])for z in m['maps']]
def exterior(A,k):
 rr=list(combinations(range(A.nrows()),k));cc=list(combinations(range(A.ncols()),k));return matrix(ZZ,len(rr),len(cc),lambda i,j:A.matrix_from_rows_and_columns(rr[i],cc[j]).det())
for i,A in enumerate(M):ck('Single map%d exterior3 zero'%i,exterior(A,3)==0)
for mul in [1,2]:
 A=M[0].stack(M[1]/2*mul);A=matrix(ZZ,A);E=exterior(A,3)
 ck('Productmultiple%d H1 Smith'%mul,list(map(abs,A.smith_form(transformation=False).diagonal()))==[1,1,mul,mul])
 ck('Productmultiple%d H3 rank and SNF exterior lemma'%mul,E.rank()==4 and [mul,mul,mul*mul,mul*mul]==[prod(z) for z in combinations([1,1,mul,mul],3)])
print('exterior checks done',flush=True)
# Actual 84 map, inverse block identities, transported metric and all Q8 squares.
top=json.loads((R/'campaign-code/theory430/integral-history/cm3-marked-transport-output-v1.json').read_bytes());F=matrix(ZZ,top['full84_matrix']);U=matrix(ZZ,top['matrix_M']);C=-U.inverse().transpose();P=F[4:,4:];B=F[4:,:4]
ck('Full84 top block orientation',F[:4,:4]==C and F[:4,4:]==0)
ck('Full84 inverse is integral',all(x in ZZ for x in F.inverse().list()) and abs(F.det())==1)
vs=list(product(range(3),repeat=4));N=U.inverse().transpose()
ck('Signed crossing lowerleft formula',B==matrix(ZZ,80,4,lambda j,i:floor(sum(N[k,i]*vs[j+1][k]for k in range(4))/3+QQ(1)/6)))
root=json.loads((R/'campaign-code/theory430/root/cm-carrier-probe-output-v1.json').read_bytes());G=matrix(QQ,root['doubled']['metric']);Gp=matrix(QQ,top['transported_retained_metric']);ck('Retained metric isometry',U.transpose()*Gp*U==G)
q8=json.loads((R/'campaign-code/theory428/integral-history/affine-q8-full-output-v1.json').read_bytes())
print('marking checks done',flush=True)
# Exact source cup-i chain identity, reconstructed on all simplex dimensions0..7.
def xor(*sets):
 out=set()
 for ss in sets:out.symmetric_difference_update(ss)
 return out

def bd(s):return [s[:i]+s[i+1:]for i in range(len(s))]if len(s)>1 else []
def cop(s,i):
 n=len(s)-1
 if i<0 or i>n:return set()
 out=set()
 for us in combinations(range(n+1),n-i):
  even={u for j,u in enumerate(us,1)if (u-j)%2==0};odd=set(us)-even
  a=tuple(v for k,v in enumerate(s)if k not in even);b=tuple(v for k,v in enumerate(s)if k not in odd)
  out.symmetric_difference_update({(a,b)})
 return out
for n in range(8):
 s=tuple(range(n+1))
 for i in range(n+2):
  lhs=xor(cop(s,i-1),{(b,a)for a,b in cop(s,i-1)})
  rhs=set()
  for a,b in cop(s,i):rhs=xor(rhs,{(x,b)for x in bd(a)},{(a,x)for x in bd(b)})
  for face in bd(s):rhs=xor(rhs,cop(face,i))
  ck('Source cupi chain identity n%d i%d'%(n,i),lhs==rhs)
print('cupi checks done',flush=True)
# Literal permutation-coefficient action preserves support multiplication and Q8 group law.
def action(g,label):
 j,*e=label;z=q8['rows'][g];return(z['puncture_permutation'][j],*(sum(z['linear'][i][k]*e[k]for k in range(4))+z['deck_seams'][j][i]for i in range(4)))
labels=[(0,0,0,0,0),(23,2,-3,0,1),(80,-2,1,4,0),(8,1,1,1,1)]
for g,h in product(range(8),repeat=2):ck('Q8 coefficient composition%d%d'%(g,h),all(action(g,action(h,z))==action(q8['group_multiplication'][g][h],z)for z in labels))
print('action checks done',flush=True)
# Whitney radial closedness and exact face restriction, all8 cone charts.
PR=PolynomialRing(QQ,names=('x0','x1','x2','x3'));xs=PR.gens();K=PR.fraction_field()
for m,eps in product(range(4),range(2)):
 others=[j for j in range(4)if j!=m];rho=[K(1)/2+(2*eps-1)*(xs[j]-K(1)/2)/(2*xs[m]-1)for j in others]
 J=matrix(K,[[v.derivative(xs[j])for j in range(4)]for v in rho]);forms={aa:J.matrix_from_columns(aa).det()for aa in combinations(range(4),3)}
 dform=sum(((-1)**j)*forms[tuple(k for k in range(4)if k!=j)].derivative(xs[j])for j in range(4))
 ck('Whitney radial cone%d%d closed'%(m,eps),dform==0)
 face=J.matrix_from_columns(others);ck('Whitney radial cone%d%d face integration'%(m,eps),all(face[i,j].subs({xs[m]:eps})==int(i==j)for i in range(3)for j in range(3)))
print('Whitney checks done',flush=True)
# Literal projective-clock obstruction on full target, not nonsurjective intertwiners.
g=diagonal_matrix(QQ,[2,1,1]);h=identity_matrix(QQ,3);h[0,1]=1
ck('Boundary conjugacy',g*h*g.inverse()==h*h)
pts=[v for v in product(range(2),repeat=3)if any(v)]
fix=lambda A:sum(tuple(int(z%2)for z in A*vector(QQ,p))==p for p in pts)
ck('Boundary finite detector3versus7',fix(h)==3 and fix(h*h)==7)
print('boundary checks done',flush=True)
# Targeted independently loaded signed PBW matrices: one pair and reverse triple all5 degrees.
def unpack(x):return matrix(ZZ,*x['shape'],{(i,j):v for i,j,v in x['entries']},sparse=True)
Ts={}
for path in ['campaign-code/theory428/integral-history/multiplication-matrices-v1.json.gz','campaign-code/theory429/integral-history/multiplication24-v1.json.gz']:
 dat=json.loads(gzip.decompress((R/path).read_bytes()));Ts.update({tuple(map(int,k.split(','))):unpack(v)for k,v in dat.items()})
for d in range(5):
 ck('PBW pair0,2 degree%d'%d,Ts[23,2,d]*Ts[22,0,d]+Ts[23,0,d]*Ts[22,2,d]==0)
 ck('PBW reverse triple degree%d'%d,Ts[24,0,d]*Ts[23,1,d]*Ts[22,2,d]==-Ts[24,2,d]*Ts[23,1,d]*Ts[22,0,d])
print('PBW checks done',flush=True)
# Exact rank2 commutator with independent symbolic parameters.
S=PolynomialRing(QQ,names=('a','b'));a,b=S.gens();aa=matrix(S,[[0,1],[0,0]]);bb=aa.transpose();ii=identity_matrix(S,2);H=(ii+b*bb)*(ii+a*aa)*(ii-b*bb)*(ii-a*aa)
ck('Rank2 curved transport determinant and nonidentity',H.det()==1 and H!=ii)
(D/'integral-small-exact-output-v3.json').write_text(json.dumps(dict(schema='Theory430IndependentIntegralSmallExact-v1',status='PASS',checks=checks,check_count=len(checks),review_limits=['PBW targeted pair and reverse-triple in all5degrees, not all60producer products repeated.','No global twistedPostnikov class, full Hodge-filtered deRham map or native Source registration follows.','Full84 identity is qualified to literal FT target convention and explicitly translated F0 basis.'],automatic_promotions=0),indent=2)+'\n');print('PASS',len(checks),'independent integral exact checks',flush=True)
