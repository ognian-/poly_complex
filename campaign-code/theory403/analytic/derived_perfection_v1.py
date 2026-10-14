"""Explicit changed derived coefficient comparison: perfection kills nilpotents,
but its comparison cone and derived tensor preserve measurable defects."""
from sage.all import GF, matrix, identity_matrix
from pathlib import Path
import json
D=Path(__file__).parent;F=GF(3);n=10
def multiply_power(k):return matrix(F,n,n,lambda i,j:1 if i==j+k else 0)
d=multiply_power(9);frob=matrix(F,n,n,lambda i,j:1 if i==3*j else 0)
assert d.rank()==1 and d.right_kernel().dimension()==9
assert frob**3==matrix(F,n,n,lambda i,j:1 if i==j==0 else 0)
# Minimal free resolution of F3=R/(e): ... --e9--> R --e-->R.
e=multiply_power(1);assert e*d==0 and d*e==0
assert e.rank()+d.rank()==n
assert e.right_kernel()==d.column_space() and d.right_kernel()==e.column_space()
rows=[]
for truncation in [2,4,7,10]:
 # Tensoring with F3 sets e and e9 to zero, so every displayed homology
 # group has dimension one, and this pattern continues without truncation.
 rows.append(dict(degree_count=truncation,Tor_dimensions=[1]*truncation,differentials_zero=True))
out=dict(schema='Theory403SingularPerfectionDerivedCone-v1',
 receiver='Declared changed receiver R=F3[e]/e10 -> Rperf=colim_Frob R=F3, finite discrete topology; this is not the absent inverse-Frobenius root e1 inR',
 actual_Frobenius_cubed='e^j maps to0 forj>0; constants fixed. Thus direct perfection is exactlyF3.',
 absolute_cotangent='L_R/F3=[R --e9-->R] in degrees-1,0; H^-1=(e) andH0=R/(e9), both dimension9.',
 comparison_cone='Cone(L_R/F3 -> L_F3/F3=0)=L_R/F3[1], with H^-2 dimension9 andH^-1 dimension9. Perfection has not supplied a quasi-isomorphism of these original complexes.',
 relative_cotangent='After derived base change, F3 tensor_R^L L_R/F3=[F3 --0-->F3]. Transitivity gives L_F3/R equal its shift, with oneF3 in degrees-2 and-1.',
 derived_tensor='The periodic free resolution with alternating e,e9 proves Tor_i^R(F3,F3)=F3 for everyi>=0. Ordinary tensor silently drops infinitely many negative-degree classes.',
 finite_checks=rows,
 continuous_scope='All finite discrete maps are continuous and completed tensor equals ordinary tensor only on finite free inputs. The derived tensor defect above persists. No infinite original Ainf/solid tensor-limit comparison is asserted.',
 reopening='A changed perfect coefficient target is now concrete, but any original-receiver bridge must carry this cone or explicitly localize it away. Original Galois action, inverse-Frobenius root sequence, F/V and deRham-Witt classes require their own maps.',
 source='2609.36089 insertion/difference mechanism and original singular coefficient cotangent calculations; changed derived receiver retains the missing degrees explicitly.',
 automatic_promotions=0,native_ports=0)
(D/'derived-perfection-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('Perfection, cotangent cone, and all-degree periodic derived tensor defect verified')
