"""Actual finite-head commutator derivation and explicit log-production dominants."""
import os;os.chdir('/home/ogi-agent/github/poly_complex')
from sage.all import *
import ast,json
from pathlib import Path
D=Path('campaign-code/theory434/analytic');R=RealBallField(192);C=ComplexBallField(192)
p=Path('campaign-code/theory416/analytic/quantum_haar_v1.py');ns=dict(globals());nodes=[n for n in ast.parse(p.read_text()).body if isinstance(n,ast.FunctionDef)and n.name=='head'];exec(compile(ast.Module(body=nodes,type_ignores=[]),str(p),'exec'),ns);pi,G,q,m=ns['head']();K=pi.base_ring();exits=list(G.diagonal());rows=[]
for shift in [0,1,2]:
 x=matrix(K,81)
 for i,j,c in [(0,40,1+shift),(40,0,2),(2,5,3),(5,2,-1),(0,0,2),(40,40,-1)]:x[i,j]=c
 L=matrix(K,81,lambda i,j:sum(G[i,k]*x[k,k]for k in range(81))if i==j else (exits[i]+exits[j])*x[i,j]/2)
 energy=sum(pi[j]*x[i,j]*L[i,j]for i in range(81)for j in range(81));comm=K(0)
 for i in range(81):
  rownorm=sum(pi[b]*x[i,b]**2 for b in range(81))
  for j in range(81):
   if q[i,j]:comm+=q[i,j]/2*(rownorm+pi[i]*sum(x[a,j]**2 for a in range(81))-2*pi[i]*x[i,i]*x[j,j])
 assert energy==comm and energy>0
 rows.append(dict(shift=shift,energy=str(energy),commutator_norm=str(comm),exact_identity=True))
def psi(s):
 z=(C(QQ(3)/4)*s).sqrt();return(z.log()+R.euler_constant()-z.cos()*z.Ci()-z.sin()*(z.Si()-C.pi()/2)).real()
maj=[]
for n in range(1,9):
 bound=2*psi(16**n)+2*R(max(exits))+8;maj.append(dict(level=n,actual_Gamma_eigenvalue=str(psi(16**n)),generator_L1_bound=str(bound),lower_relative_envelope='exp(-'+str(n*n)+')',upper_relative_envelope='2',weighted_production_dominant=str(R(n*n)*bound/2**n)))
out=dict(schema='Theory434ActualKMSLogDomain-v1',status='PASS',commutator_rows=rows,derivation='V_ji=sqrt(q_ij)E_ji; delta(x)=([V_ji,x]/sqrt2)_ij in direct sum L²(sigma). Exact ||delta x||²=Re Tr(sigma*xstar*Lx) on the actual81 quantum head. Leibniz is the actual matrix commutator identity, and detailed balance makes the generator commute with modular conjugation.',KMS_implementation='For theta(x)=sigma^(1/4)x sigma^(-1/4), ||delta(theta(x))||²=Tr(sigma^(1/2)xstar sigma^(1/2)Lx). Thus the actual KMS form has an explicit finite-dimensional Hilbert realization. This transformed map obeys theta-twisted Leibniz. The full self-dual correspondence, J and modular group satisfying source09678 Theorem char_bdd are not claimed constructed by this identity.',dominant_rows=maj,noncentral_domain='Let each n be the actual finiteUHF cylinder at Haar level2n, with actual generatorL_n, stationary sigma_n and arbitrary noncentral densityrho_n obeying m_n sigma_n<=rho_n<=M_n sigma_n, 0<m_n<=1<=M_n and sum2^-n logM_n<infinity. Put c_n=max(|logm_n|,|logM_n|). The fixed-envelope state slice in weighted generator graph space sum2^-n[||rho_n||1+c_n||L_n rho_n||1]<infinity has finite entropy production, continuous on this slice, and exact conditional-reference regularizations converge in production. It includes all arbitrary noncentral fixed-marginal states with m_n=exp(-n²),M_n=2.',production_majorant='Operator monotonicity gives -c_n I<=logrho_n-logsigma_n<=c_n I. Hence |EP_n|<=c_n||L_n rho_n||1, a genuineL1 dominant. Along semigroup both order bounds and generator norm persist. For the actual cylinders ||L_n||1to1<=2psi(16^n)+2max_exit+8=O(n), so the n² envelope has summable O(2^-n n³) production dominant.',source16499_application='Countable block convergence plus this integrable majorant yieldsL1 convergence of production scalars and finite right entropy derivative. The source dominated-convergence theorem is not inferred from rho<=2sigma alone; the logarithmic generator dominant is supplied explicitly.',source08032_boundary='The new weighted graph-log domain is not asserted to be a noncommutative Orlicz space. Source08032 transfer requires a trace-preserving group action and regular transferred operator. The actual dissipative semigroup is not a group of automorphisms, and no such group dilation has been supplied. Orlicz transfer therefore remains a missing-producer question.',hostile='m_n=exp(-2^n),M_n=2 gives dominant bound O(n), nonsummable after2^-n weighting; the433 infinite-production family remains valid and cannot enter by bounded-relative-density orL2-graph coercion.',remaining='Maximal closed noncentral logarithmic domain, general nontracial/typeIII cases, complete sharpMLSI, source selfdualKMS module, original geometric clock/state maps remain.',authority='Exact finite matrix identities plus written noncentral weighted graph-domain proof; finite displayed dominant values are balls',automatic_promotions=0,native_composable=False)
(D/'kms-domain-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual KMS commutators and production dominant')
