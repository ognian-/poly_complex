"""Changed genuine3-primary singular Witt receiver; coefficient and differential guards."""
from itertools import product
from pathlib import Path
import json,random
D=Path(__file__).parent;n=10
zero=(0,)*n;one=(1,)+(0,)*(n-1);e=(0,1)+(0,)*(n-2)
def add(a,b):return tuple((x+y)%3 for x,y in zip(a,b))
def neg(a):return tuple(-x%3 for x in a)
def mul(a,b):return tuple(sum(a[i]*b[k-i]for i in range(k+1))%3 for k in range(n))
def power(a,k):
 r=one
 for _ in range(k):r=mul(r,a)
 return r
def wadd(a,b):return(add(a[0],b[0]),add(add(a[1],b[1]),neg(add(mul(power(a[0],2),b[0]),mul(a[0],power(b[0],2))))))
def wmul(a,b):return(mul(a[0],b[0]),add(mul(power(a[0],3),b[1]),mul(power(b[0],3),a[1])))
def F(a):return power(a[0],3)
def V(a):return(zero,a)
Z=(zero,zero);O=(one,zero);rng=random.Random(399)
inputs=[(tuple(rng.randrange(3)for _ in range(n)),tuple(rng.randrange(3)for _ in range(n)))for _ in range(32)]
for a,b,c in zip(inputs,inputs[1:]+inputs[:1],inputs[2:]+inputs[:2]):
 assert wadd(wadd(a,b),c)==wadd(a,wadd(b,c));assert wmul(a,wadd(b,c))==wadd(wmul(a,b),wmul(a,c));assert wmul(wmul(a,b),c)==wmul(a,wmul(b,c))
 assert F(V(a[0]))==zero and wadd(wadd(a,a),a)==V(F(a))
 assert wmul(V(a[0]),b)==V(mul(a[0],F(b)))
 assert V(add(a[0],b[0]))==wadd(V(a[0]),V(b[0]))
# Literal residue square with constants, without importing an inverse Frobenius.
def residue(a):return(tuple([a[0][0]]+[0]*(n-1)),tuple([a[1][0]]+[0]*(n-1)))
for a,b in zip(inputs,inputs[1:]+inputs[:1]):
 assert residue(wadd(a,b))==wadd(residue(a),residue(b))
 assert residue(wmul(a,b))==wmul(residue(a),residue(b))
 assert F(residue(a))[0]==F(a)[0]
 assert residue(V(a[0]))==V(tuple([a[0][0]]+[0]*(n-1)))
# Explicit failure of inverse Frobenius and of smooth Cartier at the singular target.
mons=[tuple(int(j==i)for j in range(n))for i in range(n)]
frob=[power(x,3)for x in mons];d=[[0]*n for _ in range(9)]
for i in range(1,n):
 if i-1<9:d[i-1][i]=i%3
rank=sum(i%3!=0 for i in range(1,10));H0=[i for i in range(n)if i%3==0];H1=[i for i in range(9)if (i+1)%3==0]
assert rank==6 and H0==[0,3,6,9]and H1==[2,5,8]
assert all(x[1]==0 for x in frob)
# Constant Witt subring has exact characteristic9.
w=Z;ints=[]
for k in range(10):ints.append(w);w=wadd(w,O)
assert ints[9]==Z and ints[3]!=Z and ints[1]!=Z
out={'schema':'Theory399TernarySingularWitt-v1','changed_receiver':'W2(F3[e]/e^10), not the previous W3(F4[e]/e^10)','random_seed':399,'changed_valid_triples':32,'formulas':{'addition':'(a0+b0,a1+b1-a0^2*b0-a0*b0^2)','multiplication':'(a0*b0,a0^3*b1+b0^3*a1)','F':'F(a0,a1)=a0^3 in W1','V':'V(a)=(0,a)','p':'3*(a0,a1)=(0,a0^3)'},'identities_checked':['associativity','distributivity','3=VF at correct lengths','V(a)*b=V(a*F(b))','V additivity'],'literal_residue_ring_F_V_checks':32,'constant_Z9_embedding':[list(map(list,a))for a in ints[:9]],'differential_matrix_W1':d,'W1_Omega1_dimension':9,'deRham_kernel_monomials':H0,'deRham_cokernel_forms':[f'e^{i} de'for i in H1],'Frobenius_image_basis_monomials':[0,3,6,9],'Frobenius_missing_preimage':'e is not in image F: all cubes have zero e coefficient','Cartier_failure':'Domain Omega1_R^(1) has dimension9; target H1(Omega_R) dimension3. The smooth Cartier isomorphism cannot be transported to this singular receiver.','comparison':'Residue e->0 is a Witt ring map to W2(F3)=Z/9, suitable only for a3-primary target modulo9. A unital map from characteristic9 W2 to characteristic0 Ainf is impossible because9*1 must map to0. Infinite compatible Witt levels and actual cotangent/derived operators are retained obligations.','hostile_guards':['Reject p=2 coefficient source as p=3 target','Reject Frobenius inverse of e','Reject char9 source to char0 unital inclusion','Do not identify degree0 F/V with initial higher-form Witt operators'],'automatic_promotions':0}
(D/'ternary-singular-witt-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('W2 p3 exact32triples, deRham dims4/3, hostile inverse and Cartier')
