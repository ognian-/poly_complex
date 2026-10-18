"""New finite-strand carry, Bockstein and nonfree-boundary tests with original guards."""
from sage.all import *
from pathlib import Path
import json,gzip,sys
D=Path(__file__).resolve().parent;R=D.parents[2];sys.path.insert(0,str(R/'apoly'));import theory348_integral as C
z=json.loads(gzip.decompress((R/'campaign-code/theory429/integral-history/signed25-matrices-v1.json.gz').read_bytes()))
def unpack(a):return matrix(ZZ,*a['shape'],{(i,j):v for i,j,v in a['entries']},sparse=True)
d2,d3=unpack(z['d2']),unpack(z['d3']);i=next(i for i in range(d2.nrows())if d2.row(i));e=vector(ZZ,d2.nrows(),{i:1});RND=lambda a:vector(ZZ,[floor(x+QQ(1)/2)for x in a]);carry=lambda a,b:RND(a+b)-RND(a)-RND(b);carryrows=[]
for order in[3,5,7,11]:
 a=vector(QQ,e)/order;total=sum((carry(k*a,a)for k in range(order)),zero_vector(ZZ,len(e)));assert total==e and d2.T*total and d3.T*d2.T*total==0
 carryrows.append(dict(order=order,source_coordinate=i,total_carry=list(total),nonzero_integral_coboundary_coordinates=[[j,int(v)]for j,v in enumerate(d2.T*total)if v],nontrivial_m_fold_additivity_defect=True))
# Construct Bockstein fillers on changed original marked integral cochains.
counts=C.CELL_COUNTS[:4];dd={k:matrix(ZZ,counts[k+1],counts[k],{(j,i):v for j,col in enumerate(C.boundary_columns(k+1))for i,v in col.items()},sparse=True)for k in range(3)};bock=[]
for k,p,seed in[(1,3,17),(2,3,23),(1,81,29),(2,81,31)]:
 a=vector(ZZ,[((i+2)*seed)%11-5 for i in range(counts[k])]);b=vector(ZZ,[((i+3)*(seed+2))%13-6 for i in range(counts[k-1])]);lift=p*a+dd[k-1]*b;delta=dd[k]*lift;assert all(x%p==0 for x in delta);beta=delta/p;assert beta==dd[k]*a and beta
 bock.append(dict(degree=k,modulus=p,seed=seed,beta_nonzero_as_cochain=True,beta_integrally_exact=True,explicit_nullhomotopy=list(map(int,a)),guard='Coefficient Bockstein only; this is not Sq2 or a global Postnikov k-invariant.'))
# A literal nonfree action repairs probability equivariance by losing information.
rho=vector(QQ,json.loads(gzip.decompress((R/'campaign-code/theory423/integral-history/building-boundary-kernel-v1.json.gz').read_bytes()))['source_state']);assert len(rho)==373 and sum(rho)==1 and min(rho)>0
K=matrix(QQ,[rho for _ in range(6)]);assert K.rank()==1
f=vector(ZZ,373,{0:1});g=vector(ZZ,373,{1:1});h=f*rho[1]-g*rho[0];assert h and K*h==0
out=dict(schema='Theory433ChangedIntegralGuards-v1',status='PASS',unit=dict(actual_receiver='Original signedstrand25 marked cochains',source='2610.02987 integral filling moduloF/Z with centered lifts',rows=carryrows,universal='For every m>=3 and integral coordinatee, sum_(k=0)^(m-1)C(k e/m,e/m)=e. Applying actual delta gives a nonzero forced m-fold additivity defect. Triple carry coherence survives; no uniform additive/modulelinear integerization is created.',remaining='Uniform modulelinear PBW resolution/diagonal and original arithmetic4cell remain.'),postnikov=dict(actual_receiver='Original cubical integral cochain complex',rows=bock,universal='Original integral cohomology is torsionfree, so every coefficient Bockstein H^k(C,Z/m)->H^(k+1)(C,Z) is zero by the long exact sequence; the changed probes construct actual nonzero cochain Bocksteins with explicit integral fillers.',remaining='A vanishing coefficient Bockstein supplies neither cup-i operations, Sq2 nullhomotopy, torsion linking nor globalP3/k4/k5.'),boundary=dict(actual_receiver='Original Gamma=<diag(2,1,1),I+E12,I+E21> boundary; changed source is actual373labels with trivial Gamma action',construction='k(x)=rho for every boundarypoint x, using the inherited actual positive373state. This is an exactly Gamma-equivariant probability kernel for the explicitly changed trivial source action.',rows=6,source_dimension=373,Markov=True,rank=1,nonzero_observable_kernel_witness=list(map(str,h)),guard='It is a deliberately lossy alternative action, not the original373 coefficient action or operator/core/reference intertwiner. The old free-indexed fixedpoint obstruction remains valid. A common normal/PF state and nonconstant boundary readout are not supplied.'),automatic_promotions=0)
(D/'changed-guards-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS carries',len(carryrows),'Bocksteins',len(bock),'nonfreeboundary rank1',flush=True)
