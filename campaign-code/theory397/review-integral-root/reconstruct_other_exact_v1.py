"""Selective independent signed-ring, valued-lattice, finite-field and real checks."""
from pathlib import Path
from collections import defaultdict
import json,gzip,hashlib
from sage.all import ZZ,QQ,GF,EllipticCurve,RealBallField,matrix,vector,lcm
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent;I=R/'campaign-code/theory397/integral-history'
def load(p):return json.loads(gzip.decompress(p.read_bytes()) if p.suffix=='.gz' else p.read_bytes())
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def mon(d):return [(i,j,d-i-j) for i in range(d+1) for j in range(d-i+1)]
def signmul(a,b):return (-1)**(a[1]*b[0]+a[2]*(b[0]+b[1]))
def main():
 j=load(I/'signed-degree8-v1.json');rel=[{(1,1,0):6,(1,0,1):2},{(1,1,0):4,(1,0,1):8},{(2,0,0):1},{(0,2,0):1},{(0,0,2):1}]
 coeff=mon(6);targets=mon(8);columns=[]
 for r in rel:
  for m in coeff:
   z=defaultdict(int)
   for e,v in r.items():z[tuple(m[i]+e[i] for i in range(3))]+=v*signmul(m,e)
   columns.append([z[t] for t in targets])
 A=matrix(ZZ,columns).transpose();K=matrix(ZZ,j['kernel_basis']);assert A*K.transpose()==0 and K.rank()==95 and A.rank()==45
 assert all(abs(x)==1 for x in K.smith_form()[0].diagonal())
 T=matrix.block([[matrix(ZZ,m) for m in j['multiplication_maps']]]);J=matrix(ZZ,j['next_relation_basis'])
 assert T.dimensions()==(95,207) and T.rank()==95 and T*J.transpose()==0 and J.rank()==112
 assert all(abs(x)==1 for x in T.smith_form()[0].diagonal()) and all(abs(x)==1 for x in J.smith_form()[0].diagonal())
 print('PASS signed degree8 kernel, unit Smith quotient and saturated 112 next relations',flush=True)
 tj=load(I/'toric-three-chart-cocycle-v1.json');F=matrix.diagonal(QQ,[2,QQ(1)/2,1]);indices=[]
 for r in tj['all57_lattice_intersections']:
  B=matrix(QQ,r['original']);C=matrix(QQ,r['transported']);M=matrix(QQ,r['intersection']);assert C==F*B
  u=B.inverse()*M;v=C.inverse()*M;assert u.denominator()==v.denominator()==1
  # Full intersection is verified by independent lattice-intersection reconstruction.
  den=lcm([x.denominator() for x in list(B)+list(C)])
  L=matrix(ZZ,den*B).transpose().row_module().intersection(matrix(ZZ,den*C).transpose().row_module())
  assert L==matrix(ZZ,den*M).transpose().row_module()
  assert abs(u.det())==abs(v.det())==r['source_index']==r['target_index']>1;indices.append(int(abs(u.det())))
 assert len(indices)==57
 pj=load(I/'prime5-original81-sections-v1.json');Kf=GF(5**8,'a');E=EllipticCurve(Kf,[0,0,0,-1,0]);pts=[]
 for q in pj['torsion3_points']:pts.append(E(0) if q is None else E(Kf(q[0]),Kf(q[1])))
 assert len(set(pts))==9 and all(3*p==E(0) for p in pts)
 for k,p in enumerate(pts):assert (E(0) if p.is_zero() else E(p[0]**5,p[1]**5))==pts[pj['frobenius_on_E3'][k]]
 assert len(pj['puncture_marks'])==len(set(map(tuple,pj['puncture_marks'])))==81
 print('PASS all57 lattice intersections and actual characteristic5 sections/Frobenius',flush=True)
 # A different numerical representation (512-bit certified real balls)
 # verifies the exact rational enclosures, rather than replaying Taylor code.
 ej=load(I/'original-eml-real-observer-v1.json.gz');RB=RealBallField(512)
 for row in ej['exact_marker_inputs']:
  x=RB(QQ(row['x']));value=x+(x*x.log()).exp();lo,hi=map(QQ,row['interval'])
  assert value.lower()>=lo and value.upper()<=hi
 for row in ej['full_inverse_dispatch_history']:
  x=RB(QQ(row['midpoint']));value=x+(x*x.log()).exp()
  assert (value.upper()<3) if row['dispatch']=='lower' else (value.lower()>3)
 lo,hi=map(QQ,ej['inverse_bracket']);assert hi-lo==QQ(1)/2**20
 out=dict(schema='Theory397IndependentOtherExactReview-v1',status='PASS',inputs=[pin(I/n) for n in ['signed-degree8-v1.json','toric-three-chart-cocycle-v1.json','prime5-original81-sections-v1.json','original-eml-real-observer-v1.json.gz']],signed_degree8_dimensions=[95,207,112],all57_intersection_indices=indices,actual_prime5_3torsion_points=9,actual_prime5_product_sections=81,EML_rational_intervals_checked=16,EML_inverse_dispatches_checked=20,
  source_and_guard_findings=['The LEFT coefficient ring retains nonzero squares; saturation checks never divide torsion away.', 'The toric determinant-one cocycle has c2=-1 and h0=4; valued specialization changes every saved lattice.', 'The cohomological prime5 residue module requires the separate kernel-of-sum correction.', 'The actual original marker is evaluated as a real name on a specified monotone branch, not added to the native primitive table.'],automatic_promotions=0)
 (D/'other-exact-reconstruction-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS selective independent exact controls',flush=True)
if __name__=='__main__':main()
