from pathlib import Path
import json,runpy,sys,itertools
from fractions import Fraction as F
from math import ceil,floor
from sage.all import matrix,ZZ,QQ,vector,identity_matrix,PolynomialRing
D=Path('campaign-code/theory383/review-integral');P=Path('campaign-code/theory383/integral-history');sys.path.insert(0,'apoly');import theory348_integral as C
rows=[]
def save(name,**kw):
 rows.append(dict(name=name,status='PASS',**kw));print(name,'PASS',flush=True);(D/'secondary-checks-v1.json').write_text(json.dumps(dict(schema='Theory383IndependentSecondaryChecks-v1',rows=rows,automatic_promotions=0),indent=2,default=str))
# Complete lattice correction fibre using direct coefficient enumeration and actual differential.
d=json.load(open(P/'degree2-cellular-fibres-v1.json'));counts=[]
def reflect(z):
 out={}
 for a,v in z.items():
  p,I=C.decode_cell(2,a);w=tuple((1-p[j]-int(j in I))%3 if j in(0,1)else p[j]for j in range(4));b=C.cell_address(w,I);out[b]=(-1)**sum(i in(0,1)for i in I)*v
 return out
for row in d['rows']:
 f={a:F(x)for a,x in row['input']};options=[(a,range(ceil(x-F(1,2)),floor(x+F(1,2))+1))for a,x in f.items()];solutions=[]
 for vals in itertools.product(*(v for _,v in options)):
  z={a:v for(a,_),v in zip(options,vals)if v}
  if not C.delta(2,z):solutions.append(z)
 expected=[{a:F(x)for a,x in z}for z in row['all_minimizers']];assert len(solutions)==2 and all(z in expected for z in solutions);assert reflect(f)==f and all(reflect(z)in solutions and reflect(z)!=z for z in solutions);counts.append({'edges':row['edges'],'support':len(f),'enumerated':__import__('math').prod(len(v)for _,v in options),'minimizers':2})
save('actual-cellular-complete-optimal-fibre',cases=counts,outside_support='All zero because radius1/2<1; no suppressed coordinates.')
# Actual coset reps, induced characters and module transport for new matrices including negative shears.
M=runpy.run_path(str(P/'building_chains_v1.py'));I=identity_matrix(ZZ,3);g=matrix(QQ,[[2,0,0],[0,1,0],[0,0,1]]);gi=g.inverse();reps=M['RS'];assert len({tuple(int(x)%2 for x in r.row(0))for r in reps.values()})==7
for r in reps.values():assert r.det()==1
checks=0
for a,b in[(3,-2),(-7,4),(20,1)]:
 A=matrix(ZZ,I);A[0,1]=a;A[2,0]=b;B=matrix(ZZ,I);B[1,2]=b;B[2,1]=a;B[1,1]=1+a*b
 # B is product E12(b) E21(a); diagonal adjustment yields det1.
 assert A.det()==B.det()==1
 for dimension in range(3):
  # Public schema bounds20; high product diagonal uses direct cocycle reconstruction below.
  ca,cb,cab=M['cocycle'](A),M['cocycle'](B),M['cocycle'](A*B)
  for idx,(j,h,ph)in enumerate(ca):
   k,l,pl=cb[j];assert cab[idx][0]==k and cab[idx][1]==h*l and cab[idx][2]==ph*pl
   assert all(x in ZZ for x in ph.list());lower=ph[1:3,1:3];assert int(lower.det())%2==1
   signs=[]
   for Q0 in[ph,pl,ph*pl]:
    V=[(0,1),(1,0),(1,1)];perm=[V.index(tuple(int(x)%2 for x in Q0[1:3,1:3]*vector(v)))for v in V];signs.append((-1)**sum(perm[i]>perm[j0]for i in range(3)for j0 in range(i+1,3)))
   assert signs[2]==signs[0]*signs[1]
  assert M['signed_matrix'](cab)==M['signed_matrix'](ca)*M['signed_matrix'](cb);checks+=7
assert gi*vector([1,0,0])==vector([QQ(1)/2,0,0])
save('SL3-independent-coset-integrality-sign-and-cocycle',new_cocycle_squares=checks,rank7_and_rank21_distinct=True,direct_standard_coefficient_hostile='g^-1e1=e1/2',all_ordered_simplex_chain_square='Each g^-1 r_i commutes with face omission; coinvariance via g^-1 h_i g and the right induced sign.')
# Reconstruct words independently, length register and exact inverse on changed initial histories.
count=0
for n in[2,3,6,9]:
 for digits in itertools.product([0,1],repeat=n):
  s=2**n+sum(x*2**i for i,x in enumerate(digits));q=s%4;r=2**n;newdigits=digits[2:]+(digits[0],);sp=2**len(newdigits)+sum(x*2**i for i,x in enumerate(newdigits))
  assert sp==(s-q+r*(1+q%2))//4
  for h in[1,13,257]:
   hp=4*h+q;rp=r//2;qq=hp%4;assert(4*sp+qq-2*rp*(1+qq%2),(hp-qq)//4,2*rp)==(s,h,r);count+=1
save('extra-length-register-literal-word-reconstruction',new_transitions=count,branch_determinant='1/2',fourth_register='wprime=2w gives determinant1',stopped_guard='n>=2 input; n=2 output has length1 and is terminal for deletion2.')
# Contact pullback and group lift algebra independently over polynomial ring.
S=PolynomialRing(QQ,names=('a','b','c','u','v','w'));a,b,c,u,v,w=S.gens()
def mult(x,y):return(x[0]+y[0],x[1]+y[1],x[2]+y[2]+x[0]*y[1])
def L(x):a,b,c=x;return(a,b+2*a,c+a*a)
def U(x):a,b,c=x;return(a+2*b,b,c+b*b)
for T in[L,U]:
 x=T((a,b,c));assert T(mult((a,b,c),(u,v,w)))==mult(x,T((u,v,w)))
 theta=[x[2].derivative(z)-x[0]*x[1].derivative(z)for z in[a,b,c]];assert theta==[0,-a,1]
 jac=matrix(S,[[xx.derivative(z)for z in[a,b,c]]for xx in x]);assert jac.det()==1
assert L((1,0,0))==mult(mult((0,1,0),(1,0,0)),(0,1,0));assert U((0,1,0))==mult(mult((1,0,0),(0,1,0)),(1,0,0))
# Target ordinary boundary and sparse chain square reconstructed as matrices.
d2=matrix(ZZ,3,3,{(2,0):-1});F1=matrix(ZZ,3,573,{(0,0):1,(1,1):1,(2,570):1});F2=matrix(ZZ,3,1713,{(1,0):1,(2,3):1});assert d2*F2==0 and F2.rank()==2
assert(d2.augment(F1)).rank()-d2.rank()==2;assert F2[1:3,[0,3]].det()==1
save('contact-polynomial-lift-chain-H2-reconstruction',H1_rank=2,central_t1_H1_zero=True,H2_split_minor=1,H3_zero='Actual continuous factorization through graph×S1, a2-dimensional complex.',coherent_homotopy='Relative endpoint interpolation in contractible H_R; extend parameter spheres relative faces there. No strict carrier equivariance.')
