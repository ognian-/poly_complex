from pathlib import Path
from itertools import product
import json
from sage.all import PolynomialRing,ZZ,QQ,GF,matrix,vector,RealIntervalField,Zmod,EllipticCurve,sage_eval
D=Path(__file__).parent;S=Path('campaign-code/theory395/integral-history');results={}
def emit(k,v):
 results[k]=v;(D/'algebra-results-v1.json').write_text(json.dumps(dict(schema='Theory395IndependentAlgebraReview-v1',results=results,automatic_promotions=0),indent=2,default=str)+'\n');print(k,'PASS',flush=True)
# Nested expectation projectors rebuilt by vectorization and direct partial traces.
I=matrix.identity(QQ,6);units=[matrix(QQ,6,6,{(i,j):1}) for i in range(6) for j in range(6)]
def e0(x):return x.trace()/6*I
def e2(x):return matrix(QQ,2,2,lambda i,j:sum(x[3*i+k,3*j+k] for k in range(3))/3).tensor_product(matrix.identity(QQ,3))
E0=matrix(QQ,36,36,lambda i,j:e0(units[j]).list()[i]);E2=matrix(QQ,36,36,lambda i,j:e2(units[j]).list()[i]);Id=matrix.identity(QQ,36)
assert E0*E0==E0 and E2*E2==E2 and E0*E2==E2*E0==E0
L=4*(E2-E0)+8*(Id-E2);assert L==L.transpose();assert (E2-E0).rank()==3 and (Id-E2).rank()==32
# Direct source eigenvalues for alternating branching2,3 at s=2, from cylinder measures.
measures=[];m=QQ(1);branches=[2,3]*5;running=QQ(0);vals=[]
for b in branches:
 F=1/(m*m*(1-QQ(1)/b));eig=running+2*F*m;vals.append(eig);running+=2*F*m*(1-QQ(1)/b);m/=b
for k in range(5):assert vals[2*k]==QQ(26*6**k-6)/5 and vals[2*k+1]==QQ(46*6**k-6)/5
assert all(vals[i]<vals[i+1] for i in range(9))
# Negative source contrast: root coarse16 does not match either first source eigenspace.
assert [vals[0],vals[1]]==[4,8] and 16 not in vals[:2]
emit('AF',dict(projector_ranks=[1,3,32],selfadjoint=True,source_eigenvalues=list(map(str,vals)),abscissa=2,proof='Eigenvalue comparable to6^k and detail dimensions comparable to36^k; Dirichlet trace sum converges exactly Re(s)>2. Nested expectations give CP heat semigroup by positive summation by parts.',guards=['Finite tracial tail only; nontracial PF base is retained by tensor identity.','Hilbert-space trace differs from normalized state.','Original physical generator and graph inclusion absent.']))
# Witt universal polynomials reconstructed afresh from ghosts overZZ before reduction.
U=PolynomialRing(ZZ,6,'a0,a1,a2,b0,b1,b2');a0,a1,a2,b0,b1,b2=U.gens();aa=[a0,a1,a2];bb=[b0,b1,b2]
def ghosts(v):return [v[0],v[0]**2+2*v[1],v[0]**4+2*v[1]**2+4*v[2]]
def invertghost(g):
 c0=g[0];c1=U((g[1]-c0*c0)/2);c2=U((g[2]-c0**4-2*c1*c1)/4);return [c0,c1,c2]
sa=invertghost([x+y for x,y in zip(ghosts(aa),ghosts(bb))]);sm=invertghost([x*y for x,y in zip(ghosts(aa),ghosts(bb))]);F=GF(4,'alpha');R0=PolynomialRing(F,'e');R=R0.quotient(R0.gen()**10,'e');e=R.gen();zero=(R.zero(),)*3;one=(R.one(),R.zero(),R.zero())
def apply(pol,x,y):return tuple(f(*(x+y)) for f in pol)
def add(x,y):return apply(sa,x,y)
def mul(x,y):return apply(sm,x,y)
def scale(x,n):
 out=zero
 for _ in range(n%8):out=add(out,x)
 return out
def power(x,n):
 out=one
 for _ in range(n):out=mul(out,x)
 return out
t=(e,R.zero(),R.zero());v=(R.zero(),e,R.zero());w=(R.zero(),R.zero(),e);u=(R.zero(),R.zero(),e**3)
basis=[power(t,i) for i in range(10)]+[mul(power(t,i),v) for i in range(5)]+[mul(power(t,i),w) for i in range(3)]+[mul(power(t,i),u) for i in range(2)]
z=json.loads((S/'witt3-forms-v1.json').read_text());mods=z['additive_orders']
for x,n in zip(basis,mods):assert scale(x,n)==zero and scale(x,n//2)!=zero
A=PolynomialRing(ZZ,'t,v,w,u');at,av,aw,au=A.gens();mons=[at**i for i in range(10)]+[at**i*av for i in range(5)]+[at**i*aw for i in range(3)]+[at**i*au for i in range(2)];rels=[A(x) for x in z['relations']]
def reduce(p):
 ans=vector(ZZ,20)
 for (i,j,k,l),c in p.dict().items():
  if j>1:
   if j==2 and k==l==0:i+=1;c*=4;j=0
   else:continue
  if j+k+l>1:continue
  if j:ix=10+i if i<5 else None
  elif k:ix=15+i if i<3 else None
  elif l:ix=18+i if i<2 else None
  else:ix=i if i<10 else None
  if ix is not None:ans[ix]+=c
 return vector(ZZ,[ans[i]%mods[i] for i in range(20)])
def val(vec):
 out=zero
 for x,n in zip(basis,vec):out=add(out,scale(x,int(n)))
 return out
for i in range(20):
 for j in range(20):assert val(reduce(mons[i]*mons[j]))==mul(basis[i],basis[j])
# Independently prove triangular spanning, by exact leading remaining coordinate.
second=[scale(power(t,i),2) for i in range(5)]+[mul(power(t,i),v) for i in range(5)]
assert sorted(int(x[1].lift().degree()) for x in second)==list(range(10)) and all(x[0]==0 for x in second)
third=[scale(power(t,i),4) for i in range(3)]+[scale(mul(power(t,i),v),2) for i in range(2)]+[mul(power(t,i),w) for i in range(3)]+[mul(power(t,i),u) for i in range(2)]
assert sorted(int(x[2].lift().degree()) for x in third)==list(range(10)) and all(x[0]==x[1]==0 for x in third)
# Universal relative Kahler presentation, extra Witt identity not a consequence.
rr=[]
for j in range(4):
 for i,q in enumerate(mods):vv=vector(ZZ,80);vv[20*j+i]=q;rr.append(vv)
for f in rels:
 for mon in mons:rr.append(vector(ZZ,sum((list(reduce(mon*f.derivative(g))) for g in A.gens()),[])))
M=matrix(ZZ,rr).transpose();diag,T,V=M.smith_form();target=vector(ZZ,80);target[30]=1;target[0]=-2;coord=T*target;bad=[i for i in range(80) if coord[i]%diag[i,i]];assert bad
assert [abs(int(x)) for x in diag.diagonal() if abs(x)>1]==z['relative_Kahler_smith_per_Z8_constant_basis']
emit('W3',dict(universal_ghost_reconstruction=True,exact_products=400,triangular_coordinate_spanning=True,cardinality='2^60',kahler_smith=list(z['relative_Kahler_smith_per_Z8_constant_basis']),vdv_minus_2dt_nonzero=True,nonzero_smith_coordinates=bad,full_Witt_initiality=False))
# Geometric points are verified from saved coordinates and literal finite field modulus.
r=json.loads((S/'artin-deck64-v1.json').read_text());Fp=GF(3);PP=PolynomialRing(Fp,'x');modstr=r['field_modulus'];var=next(c for c in 'xc' if c in modstr);mod=PP(modstr.replace(var,'x'));K=GF(3**96,'c',modulus=mod);R64=Zmod(64)
for rec in r['rows']:
 E=EllipticCurve(K,[0,0,0,-1,K((rec['j']+1)**2)]);pts=[E([K(sage_eval(s,locals={'c':K.gen()})) for s in rec[key]]) for key in ['P64','Q64']];P0,Q0=pts
 assert 64*P0==E(0) and 32*P0!=E(0) and 64*Q0==E(0) and 32*Q0!=E(0)
 assert P0.weil_pairing(Q0,64).multiplicative_order()==64
 M=matrix(R64,rec['deck_A']);B=matrix(R64,rec['deck_B0']);scale64=matrix.diagonal(R64,[1,43]);normalized=scale64.inverse()*M*scale64
 for j,pt in enumerate(pts):assert E(pt[0]+1,pt[1])==int(M[0,j])*P0+int(M[1,j])*Q0
 assert M*M+M+1==0 and M.det()==1 and B==M**((-rec['j'])%3)
 assert normalized==matrix(R64,rec['normalized_genus3_deck_A'])
 assert scale64.inverse()*B*scale64==matrix(R64,rec['normalized_genus3_deck_B0'])
emit('Artin64',dict(curves=3,saved_points_reconstructed=True,exact_order_and_nondegenerate_pairing=True,actual_geometric_deck_action=True,raw_and_normalized_basis_checked=True,infinite_tower_not_claimed=True))
