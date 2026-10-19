"""Independent exterior-lattice reconstruction, not imported from root checker."""
from sage.all import matrix, vector, QQ, ZZ
from itertools import combinations
import json
pairs=list(combinations(range(4),2))

def wedge(u,v):return vector(QQ,[u[i]*v[j]-u[j]*v[i] for i,j in pairs])
def exterior(A):return matrix(QQ,[wedge(A.column(i),A.column(j)) for i,j in pairs]).transpose()
def sign(seq):return (-1)**sum(seq[i]>seq[j] for i in range(4) for j in range(i+1,4))
G=matrix(QQ,6,6,lambda i,j:sign(pairs[i]+pairs[j]) if len(set(pairs[i]+pairs[j]))==4 else 0)
e=[vector(QQ,[int(i==j) for i in range(4)]) for j in range(4)]

def quotient(v,ns):
 A=matrix(QQ,[v,e[1],e[2],e[3]]).transpose()
 Q=exterior(A);J=Q.transpose()*G*Q/A.det()
 assert J in matrix(ZZ,J).parent() and J.det()==-1
 classes=matrix(QQ,[Q.inverse()*c for c in ns]).transpose()
 equations=(classes.transpose()*J).change_ring(ZZ)
 K=equations.right_kernel_matrix().transpose()
 gram=K.transpose()*J*K
 assert K.ncols()==6-equations.rank()
 assert equations*K==0
 return A,Q,J,K,gram
# Nonisogenous case: NS rational span comprises the two product factors.
A,Q,J,K,generic=quotient((e[0]+e[2])/3,[wedge(e[0],e[1]),wedge(e[2],e[3])])
assert generic.det()==9 and generic.rank()==4
mixed=matrix(QQ,[wedge(e[0],e[2])/3,wedge(e[0],e[3]),wedge(e[1],e[2]),wedge(e[1],e[3])]).transpose()
U=K.solve_right(Q.inverse()*mixed)
assert U in matrix(ZZ,U).parent() and abs(U.det())==1
# CM case: zeta sends e1->e2 and e2->-e1-e2 on each elliptic factor.
ns=[wedge(e[0],e[1]),wedge(e[2],e[3]),wedge(e[0]+e[2],e[1]+e[3]),wedge(e[0]+e[3],e[1]-e[2]-e[3])]
A,Q,J,K,cm=quotient((e[0]+e[2]-e[3])/3,ns)
assert cm.det()==27 and cm.rank()==2
# Literal small unimodular reduction to the proposed A2(3) matrix.
expected=matrix(ZZ,[[6,3],[3,6]])
choices=[]
from itertools import product
for vals in product(range(-4,5),repeat=4):
 U=matrix(ZZ,2,2,vals)
 if abs(U.det())==1 and U.transpose()*cm*U==expected:choices.append(U);break
assert choices
# Hostile: using zeta-fixed points on both factors changes the CM lattice.
_,_,_,_,wrong=quotient((e[0]-e[1]+e[2]-e[3])/3,ns)
assert wrong.det()!=cm.det()
# Mod3 fixed lines of id tensor zeta, independently enumerated projectively.
Z=matrix(ZZ,[[0,-1],[1,-1]])
from sage.all import GF
F=GF(3);J3=matrix.identity(F,2).tensor_product(Z.change_ring(F))
lines=set()
for v0 in product(range(3),repeat=4):
 if not any(v0):continue
 v=vector(F,v0);i=next(i for i,x in enumerate(v) if x);v=v/v[i]
 if J3*v==v:lines.add(tuple(int(x) for x in v))
assert len(lines)==4
# Compare the shifted actual division polynomial and exact local valuations.
from sage.all import PolynomialRing, FractionField
Ra=PolynomialRing(QQ,'a');a=Ra.gen();F=FractionField(Ra);Rx=PolynomialRing(F,'x');x=Rx.gen();D=a*a-1
cubic=x**3+12*x*x-48*x/D+64/(D*D)
shift=cubic(x-4)
assert shift==x**3-48*a*a*x/D+64*a*a*(2*a*a-1)/(D*D)
vals=[]
for coef in [shift[0],shift[1]]:
 vals.append(coef.numerator().valuation(a)-coef.denominator().valuation(a))
assert vals==[2,2]
out={'schema':'Theory439IndependentK3LatticeCheck-v1','status':'PASS','generic_quotient_mixed_gram':[list(r) for r in generic],'generic_determinant':int(generic.det()),'cm_quotient_H1_basis':[list(r) for r in A],'cm_transcendental_basis_in_quotient_wedges':[list(r) for r in K],'cm_gram':[list(r) for r in cm],'cm_reduction':[list(r) for r in choices[0]],'cm_reduced_gram':[list(r) for r in expected],'cm_Kummer_gram':[list(r) for r in 2*expected],'cm_Kummer_determinant':int((2*expected).det()),'hostile_both_fixed_cm_gram':[list(r) for r in wrong],'hostile_both_fixed_cm_determinant':int(wrong.det()),'mod3_stable_lines':[list(v) for v in sorted(lines)],'cubic_shift':str(shift),'coefficient_valuations_at_zero':vals,'newton_root_valuation':'2/3','automatic_promotions':0,'authority':'Exact independent lattice/polynomial reconstruction; actual correspondence and family/Torelli arguments reviewed separately.'}
def conv(x):
 try:return int(x) if x.denominator()==1 else str(x)
 except:return str(x)
print(json.dumps(out,default=conv,indent=2))
