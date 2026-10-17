"""Recover the two cubic sections missed by the degree-one coordinate language."""
from pathlib import Path
import json,hashlib
from sage.all import *
D=Path(__file__).resolve().parent
p0=D/'dgr_sections_probe_v2.py';raw=p0.read_bytes();exec(compile(raw.decode().split('# Preserve')[0],str(p0),'exec'))
psi=products+[P,extra[2],-bracket(H,phi[4])]
triples=[(i,j,k)for i in range(6)for j in range(i,6)for k in range(j,6)]
rows=[]
for h,g in [(1,1),(3,2)]:
 I=R.ideal(H-h,G-g)
 cubics=[I.reduce(phi[i]*phi[j]*phi[k])for i,j,k in triples]
 labels=[(i,j)for i in range(6)for j in range(24)]
 candidates=[I.reduce(phi[i]*psi[j])for i,j in labels]
 mons=sorted({m for f in cubics+candidates for m in f.monomials()},key=str)
 vec=lambda f:vector(QQ,[f.monomial_coefficient(m)for m in mons])
 B=matrix(QQ,[vec(f)for f in cubics]).row_space();assert B.dimension()==52
 additions=[]
 for ij,f in zip(labels,candidates):
  v=vec(f)
  if v not in B:
   B=B+span(QQ,[v]);additions.append(dict(factor_indices=list(ij),polynomial=str(phi[ij[0]]*psi[ij[1]]),new_rank=int(B.dimension())))
 assert B.dimension()==54 and len(additions)==2
 rows.append(dict(h=h,g=g,cubic_monomials=56,cubic_image_rank=52,linear_times_repaired_quadratic_candidates=144,full_product_rank=54,extra_sections=additions))
 print(h,g,'52to54',[(x['factor_indices'])for x in additions],flush=True)
T=PolynomialRing(QQ,'t');t=T.gen();F=T.fraction_field();sat=F(1+3*t+6*t*t+6*t**3-3*t**4-3*t**5+2*t**6)/(1-t)**3
section=1+F(6*t*(1+t))/(1-t)**3
assert section-sat==3*t*t+2*t**3
out=dict(schema='Theory430DGRCubicSectionCompletion-v1',status='PASS',rows=rows,source_conditioned_section_ring_hilbert_series=str(section),saturated_coordinate_hilbert_series=str(sat),section_ring_deficit='3*t^2+2*t^3',guards=['Hilbert comparison uses the smooth source abelian-surface identification and ample type(1,6), hence h0(nL)=6n^2 for n>0.','Exact polynomial ranks and two extra cubic functions are computed only at the named fibers.','Products of source pole-one and repaired pole-two sections have pole at most3.','No uniform exceptional-locus theorem, explicit original marking, generic ideal equality or native composition.'],automatic_promotions=0)
(D/'dgr-cubic-completion-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
