"""Actual Q2 lattice panels with original g,h,l and boundary coefficient maps."""
from sage.all import *
from pathlib import Path
from itertools import product
import json
D=Path(__file__).resolve().parent;R=D.parents[2];F=GF(2);I=identity_matrix(QQ,3);pts=[vector(F,v)for v in product(range(2),repeat=3)if any(v)];planes=[v for v in pts]
def basis(columns):return matrix(ZZ,3,len(columns),lambda i,j:ZZ(columns[j][i])).column_module().basis_matrix().T.change_ring(QQ)
def integral2(M):return all(not a or a.valuation(2)>=0 for a in M.list())
def red(B,v):
 z=B.inverse()*v;z*=QQ(2)**(-min(a.valuation(2)for a in z if a));return tuple(int(F(a))for a in z)
Ls=[basis(list((2*I).columns())+[v])for v in pts];Ps=[basis(list((2*I).columns())+[v for v in pts if n*v==0])for n in planes];G=diagonal_matrix(QQ,[2,1,1]);H=matrix(QQ,[[1,1,0],[0,1,0],[0,0,1]]);L=H.T;gens=dict(g=G,h=H,l=L,ginv=G.inverse(),hinv=H.inverse(),linv=L.inverse())
chambers=[(i,j)for i,v in enumerate(pts)for j,n in enumerate(planes)if n*v==0];assert len(chambers)==21
rows=[];points=[vector(QQ,v)for v in product(range(4),repeat=3)if any(x%2 for x in v)]
for name,A in gens.items():
 for scalar in [QQ(1),QQ(2),QQ(1)/2]:
  AA=scalar*A
  for i,j in chambers:
   LL,PP,OO=AA*Ls[i],AA*Ps[j],AA
   assert integral2(OO.inverse()*PP)and integral2(PP.inverse()*LL)and integral2(LL.inverse()*(2*OO))
   assert (OO.inverse()*PP).det().valuation(2)==1 and(PP.inverse()*LL).det().valuation(2)==1
   for v in points[::7]:assert red(OO,AA*v)==red(I,v)and red(LL,AA*v)==red(Ls[i],v)and red(PP,AA*v)==red(Ps[j],v)
  rows.append(dict(generator=name,central_scalar=str(scalar),actual_lattice_chambers=21,projective_direction_squares=21*3*len(points[::7])))
# The g step changes vertex; this is not an automorphism of the old one-star Fano graph.
assert not integral2(G.inverse())
# A named adjacent overlap contains common lattice flag Lline<Lplane<L0.
example=chambers[0];i,j=example
out=dict(schema='Theory428OriginalBuildingPanel-v1',status='PASS',actual_receiver='Affine building of PGL3(Q2): homothetyclasses of Z2lattices; originalg=diag(2,1,1),h=upper12shear,l=lower21shear',original_star=dict(lines=[list(map(int,v))for v in pts],plane_normals=[list(map(int,v))for v in planes],line_lattices=[list(map(list,B))for B in Ls],plane_lattices=[list(map(list,B))for B in Ps],incident_chambers=chambers),changed_generator_checks=rows,coefficient_map='For projective[v] and vertex[L=B Z2³], normalize B^-1v to primitive and reduce modulo2. This is the first outgoing line coefficient. (AB)^-1Av=B^-1v proves equivariance under actual full lattice action; scalar2 changes no projective direction.',fixed_star_obstruction='g L0 is not homothetic to L0: elementary divisors(1,0,0) modulo common shift. Therefore g doesnot act by permutation of the original14neighbors alone; the actual vertex must move.',source_guard='2610.01460 amenableAF and2609.12133 stationaryinneraction hypotheses not inferred: actualmoving latticepanels do not establish an AF receiver or a normal invariant PF state. Original nonuniformintegrability remains.',remaining='Explicit373 receiver identification, full operator/core and source state/clock maps; normality/uniformintegrability beyond finite translated references.',automatic_promotions=0)
# Fractions use textual entries, all incidence matrices are exact.
(D/'building-panel-output-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n');print('PASS378actualchambers9072directions',flush=True)
