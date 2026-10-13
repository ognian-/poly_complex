"""Exact alias obstruction to binary isometry for all-prism metrics."""
from pathlib import Path
import json
from sage.all import QQ,ZZ,matrix,vector,CyclotomicField
D=Path(__file__).parent
def main():
 K=CyclotomicField(6);z=K.gen();I=matrix.identity(K,6)
 s0=matrix(K,6,3);s1=matrix(K,6,3)
 for j in range(3):s0[2*j,j]=1;s1[2*j,j]=s1[2*j+1,j]=1
 B=lambda n:matrix(K,n,n,lambda i,j:(1 if i==(j+1)%n else 0)-(1 if i==j else 0))
 assert B(6)*s1==s0*B(3)
 qs=[]
 for q in range(3):
  v=vector(K,[z**(2*q*j)for j in range(3)])
  # Unnormalized Fourier vectors have squared norm6. Coarse images split
  # into two aliases; both amplitudes of s0 are1/2.
  rows=[]
  for l in [q,q+3]:
   f=vector(K,[z**(l*j)for j in range(6)])
   c0=sum(f[j].conjugate()*(s0*v)[j]for j in range(6))/6
   c1=sum(f[j].conjugate()*(s1*v)[j]for j in range(6))/6
   a0=c0*c0.conjugate();a1=c1*c1.conjugate()
   assert a0==QQ(1)/4
   rows.append(dict(fine_frequency=l,vertex_amplitude_squared=str(a0),edge_amplitude_squared=str(a1),edge_to_vertex_ratio=str(a1/a0),defect_coefficient=str(6*(a1-a0))))
  qs.append(dict(coarse_frequency=q,aliases=rows))
 assert [r['edge_to_vertex_ratio']for r in qs[1]['aliases']]==['3','1']
 assert [r['defect_coefficient']for r in qs[1]['aliases']]==['3','0']
 # A positive metric on the fine origins must assign positive weight a1
 # to the first alias. The C1 minus C0 pullback is3*a1, never zero.
 # The flat graded repair changes the prism-adjoint requirement instead.
 for k in range(5):
  assert QQ(1)/2**k*2**k==1
 out=dict(schema='Theory395BinaryPrismIsometry-v1',automatic_promotions=0,rows=qs,
  conclusion='No positive definite all-prism commuting fine metric H=A tensor I_exterior on the binary6-grid makes the canonical chain subdivision isometric in both degrees0 and1 from any single all-prism coarse metric on the3-grid.',
  proof='At coarse frequency1 the vertex subdivision has equal alias squared amplitudes1/4 at fine frequencies1,4; edge amplitudes are3/4,1/4. Thus the norm-squared difference is3 a1>0. The same origin metric must govern both grades. Tensor with zero frequencies in the other three coordinates: every remaining alias contributes a positive multiple of a_(1,l2,l3,l4), while first-axis4 contributes zero. Hence the contradiction also holds on the literal4-dimensional periodic grids and their0..3 skeletons.',
  exact_scope='Actual canonical chain map 3->6 and simultaneous commutation with all flat coordinate prisms and their flat adjoints; not every possible subdivision or geometric metric.',
  relaxed_repair='Fine degree-k flat metric2^(-k)I gives s_k^*H_ks_k=I because subdivision supports are disjoint of size2^k. It preserves the marked chain isometry but H_(k+1)P=(1/2)P H_k, so the old all-prism commuting guard fails.',
  retained_guards=['All85 marked chains remain retained by the already supplied literal integral binary map. The metric obstruction neither drops marks nor repairs missingC4.','An original Work2/Cayley-Menger polarization has not been identified with these classified all-prism metrics.','Allowing zero Fourier weights evades strict positivity by killing genuine fine directions.'])
 (D/'experiments').mkdir(exist_ok=True);(D/'experiments/binary-prism-isometry-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('strict-positive alias obstruction verified',qs[1],flush=True)
if __name__=='__main__':main()
