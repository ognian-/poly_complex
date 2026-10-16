"""Full unprojected octic infinitesimal Hodge test, exact coefficient field."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent
Q=PolynomialRing(QQ,'a');K=NumberField(Q.gen()**4+2,'a');a=K.gen()
Y=PolynomialRing(K,'z');E=K.extension(Y.gen()**2-a*a*Y.gen()-1,'z');z=E.gen();a=E(a)
assert a**4==-2 and z**4==-1 and z+z**3==a*a
P=PolynomialRing(E,names=tuple('x'+str(i)for i in range(6)));x=P.gens()
q1=x[2]**2-a*x[0]*x[3];q2=x[5]**2-a*x[1]*x[4]
g1=-sum(x[2]**(2*(3-j))*(a*x[0]*x[3])**j for j in range(4))
g2=-sum(x[5]**(2*(3-j))*(a*x[1]*x[4])**j for j in range(4))
U=x[0]**4+x[3]**4;V=x[1]**4+x[4]**4
factors=[q1,g1,q2,g2,U+z*z*V,U-z*z*V]
F=sum(s*v**8 for s,v in zip([1,1,-1,1,1,-1],x))
assert sum(factors[2*j]*factors[2*j+1]for j in range(3))==F
def reduce(poly):return P({e:c for e,c in poly.dict().items()if max(e)<=6})
def pull(poly,axis):return P({e:c*z**(e[axis]+1)for e,c in poly.dict().items()})
raw=matrix(P,[[f.derivative(v)for v in x]for f in factors]).determinant()
A=reduce(raw);B=pull(A,2);C=pull(A,0);DD=pull(B,0);columns=[A,B,C,DD]
assert all(reduce(A*f)==0 for f in factors)
qs=x[0]**4*x[1]**4;qt=x[3]**4*x[4]**4
def project(poly):
 ann={tuple(n*v%8 for v in [-1,-1,2,2])for n in [1,3,5,7]}
 return P({e:c for e,c in poly.dict().items()if tuple((e[j]+1)%8 for j in [3,4,2,5])in ann})
def poly_matrix(cols):
 rows=sorted(set(e for p in cols for e in p.dict()));return rows,matrix(E,[[p.dict().get(e,0)for p in cols]for e in rows])
def encode(p):return [[list(e),str(c)]for e,c in sorted(p.dict().items())]
results=[]
for kval in [QQ(1),QQ(2),QQ(-1),QQ(1)/2,QQ(0)]:
 kap=-(1+a*a*kval)/(1-a*a*kval);deformation=qs+kap*qt
 full=[reduce(deformation*p)for p in columns]
 selected=[reduce(deformation*project(p))for p in columns]
 ef,M=poly_matrix(full);ep,N=poly_matrix(selected)
 v0=vector(E,[1,0,kval,-kval]);v1=vector(E,[0,1,kval,kval])
 assert N*v0==0 and N*v1==0
 witness=[]
 for v in [v0,v1]:
  response=M*v
  nz=next((i for i,t in enumerate(response)if t),None)
  witness.append(None if nz is None else dict(monomial=list(ef[nz]),coefficient=str(response[nz]),dual_test_monomial=[6-n for n in ef[nz]]))
 results.append(dict(k=str(kval),tangent_slope=str(kap),full_rank=int(M.rank()),full_kernel=[[str(y)for y in row]for row in M.right_kernel().basis_matrix()],selected_rank=int(N.rank()),selected_kernel=[[str(y)for y in row]for row in N.right_kernel().basis_matrix()],compatible_v0_v1_nonzero_witnesses=witness,full_output_monomials=len(ef),selected_output_monomials=len(ep)))
# The first complex tangent matrix has rank3; rational restriction is checked separately.
kap=-(1+a*a)/(1-a*a);terms,M=poly_matrix([reduce((qs+kap*qt)*p)for p in columns]);inds=M.transpose().pivots();minor=M[list(inds),:]
out=dict(schema='Theory426FullUnprojectedOcticTangent-v1',status='PASS',coefficient_field='Q(a,z)/(a^4+2,z^2-a^2*z-1); a^2=z+z^3',receiver='Literal four unprojected degree(2,2,4) surfaces from294 and actual diagonal pullbacks including volume determinant',polynomial_degree=18,primitive_polynomial_terms=len(A.dict()),full_columns=list(map(encode,columns)),tangent_results=results,k1_rank_certificate=dict(row_monomials=[list(terms[i])for i in inds],matrix=[[str(t)for t in row]for row in minor],determinant=str(minor.det())if minor.is_square()else None),actual_containment_and_factor_annihilation=True,automatic_promotions=0,root_adjudicated=False,guards=['Infinitesimal Jacobian-ring multiplication on full primitive classes; includes unselected complement.','A nonzero first response obstructs flat Hodge transport of that named rational class on the whole curved germ; it does not obstruct the alreadyproved selected relative cycles.','No global Hodge conjecture, alloriginaldiagonalorbitspan,2-primarymonodromySmith,24/Pham marking or Chow equality supplied.'])
(D/'octic-full-tangent-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(status='PASS',results=results)),flush=True)
