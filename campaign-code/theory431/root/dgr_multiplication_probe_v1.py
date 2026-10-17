"""Actual graded multiplication on the DGR section-ring deficit."""
from pathlib import Path
import json,hashlib
from sage.all import *
D=Path(__file__).resolve().parent
src=D.parents[1]/'theory430/root/dgr_sections_probe_v2.py'
raw=src.read_bytes();exec(compile(raw.decode().split('# Preserve')[0],str(src),'exec'))
extras=[P,extra[2],-bracket(H,phi[4])]
triples=[(i,j,k)for i in range(6)for j in range(i,6)for k in range(j,6)]
rows=[]
for hv,gv in [(1,1),(2,5)]:
 I=R.ideal(H-hv,G-gv)
 cubics=[I.reduce(phi[i]*phi[j]*phi[k])for i,j,k in triples]
 mult=[I.reduce(f*s)for f in phi for s in extras]
 extra3=[I.reduce(P),I.reduce(Q*P)]
 mons=sorted({m for f in cubics+mult+extra3 for m in f.monomials()},key=str)
 vec=lambda f:vector(QQ,[f.monomial_coefficient(m)for m in mons])
 C=matrix(QQ,[vec(f)for f in cubics]);ix=list(C.pivot_rows());assert len(ix)==52
 B=matrix(QQ,[C.row(i)for i in ix]+[vec(f)for f in extra3]);assert B.rank()==54
 coords=[B.solve_left(vec(f))for f in mult]
 assert all(c*B==vec(f)for c,f in zip(coords,mult))
 action=matrix(QQ,[[coords[3*i+j][52+k]for j in range(3)for k in range(2)]for i in range(6)])
 kernel=action.left_kernel();bad=next(i for i in range(6)if action.row(i)!=0)
 rows.append(dict(h=hv,g=gv,cubic_basis_indices=ix,cubic_basis_labels=[list(triples[i])for i in ix],
  deficit_degree2=['P','S','W04'],deficit_degree3=['P','Q*P'],
  multiplication_coordinates=[[str(v)for v in c]for c in coords],
  deficit_action=[[str(v)for v in row]for row in action.rows()],
  conductor_linear_dimension=int(kernel.dimension()),conductor_linear_basis=[[str(v)for v in row]for row in kernel.basis()],
  hostile_nonconductor_phi_index=int(bad),all_exact_reconstructions=True,full_R1_R2_rank=54))
 print(hv,gv,'conductor linear dimension',kernel.dimension(),flush=True)
out=dict(schema='Theory431DGRDeficitMultiplication-v1',status='PASS',source_code_sha256=hashlib.sha256(raw).hexdigest(),rows=rows,
 guards=['Exact quotient multiplication only at named fibers.','Calling this a conductor of coordinate ring in the full section ring additionally uses source image equality, section membership, normality and the full Hilbert deficit.','No uniform exceptional-locus or original marking claim.'],automatic_promotions=0)
(D/'dgr-multiplication-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
