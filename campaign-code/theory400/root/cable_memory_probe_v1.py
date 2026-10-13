from pathlib import Path
import json,hashlib
from sage.all import QQ,PolynomialRing,matrix,vector
D=Path(__file__).parent;p=Path('campaign-code/theory399/root/cable-metric-output-v1.json');x=json.load(open(p));edges=x['graph']['edges']
R=PolynomialRing(QQ,'u');u=R.gen();M=matrix(QQ,81);H0=matrix(QQ,81);checks=[]
for e in edges:
 a,b=e['orientation'];ell=QQ(e['length']);h=[1-u/ell,u/ell]
 # Solve -w''=h, Dirichlet endpoints, exactly on each actual edge.
 ws=[]
 for f in h:
  w=-f.integral().integral();w-=u*w(ell)/ell;assert w(0)==w(ell)==0 and -w.derivative(2)==f;ws.append(w)
 mg=matrix(QQ,2,2,lambda i,j:(h[i]*h[j]).integral()(ell))
 hg=matrix(QQ,2,2,lambda i,j:(h[i]*ws[j]).integral()(ell))
 assert mg==ell/6*matrix(QQ,[[2,1],[1,2]])
 assert hg==ell**3/360*matrix(QQ,[[8,7],[7,8]])
 for i,v in enumerate([a,b]):
  for j,w in enumerate([a,b]):M[v,w]+=mg[i,j];H0[v,w]+=hg[i,j]
assert M==matrix(QQ,x['low_frequency_DtN_mass']) and H0.is_positive_definite()
# Characteristic-map orientation reversal swaps endpoints and preserves both metrics.
flip=matrix(QQ,[[0,1],[1,0]])
for ell in sorted({QQ(e['length']) for e in edges}):
 hg=ell**3/360*matrix(QQ,[[8,7],[7,8]]);assert flip.T*hg*flip==hg
 checks.append(dict(length=str(ell),second_coefficient=[list(map(str,r)) for r in (-hg).rows()],orientation_compatible=True))
raw=p.read_bytes();out=dict(schema='Theory400CableInteriorMemory-v1',automatic_promotions=0,input=dict(path=str(p),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest()),actual_edges=324,vertex_dimension=81,distinct_lengths=checks,interior_Dirichlet_generator='direct sum -d²/ds² on324 actual intervals',boundary_response='Q(z)=L+zM-z² P*(A_D+z)^(-1)P',second_coefficient_negative_definite=True,second_coefficient=[[str(v) for v in r] for r in (-H0).rows()],whole_positive_z_identity='Derived by u=Px-z(A_D+z)^-1Px and Green energy identity; written proof separate.',initial_interior_rhs_required=True,original85marks='Cable full oneform representation retains old marks; this scalar boundary response alone omits independent harmonic-current coordinates.',original_physical_clock_identified=False,native_composable=False)
p=D/'cable-interior-memory-v1.json';assert not p.exists();p.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('PASS324 exact Dirichlet Green kernels, positive hiddenmemory and orientation squares')
