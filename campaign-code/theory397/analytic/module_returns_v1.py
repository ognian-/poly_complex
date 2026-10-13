from pathlib import Path
from fractions import Fraction as Q
import json,sys,hashlib
D=Path(__file__).parent
sys.path.insert(0,str(Path('campaign-code/theory396/root').resolve()))
from actual_af_expectation_service_v1 import execute
rows=[]
for cc,unit,order in [(0,[0,1],list(range(6))),(3,[1,2],[0,2,4,1,3,5]),(4,[0,2],[0,3,2,1,4,5])]:
 req={'schema':'Theory396ActualAFExpectationRequest-v1','receiver':'actual-labelled-interleaved-PF-AF','component':cc,'base_unit':unit,'copy_order':order,'matrix':[{'row':0,'col':3,'value':'2/7'},{'row':1,'col':1,'value':'3/5'}],'state':'retained-PF-density-times-uniform-six-copy','base_correction':4}
 res=execute(req);charge=unit[0]%7-unit[1]%7
 # K is in the actual base matrix algebra; its charge is copy independent.
 vals=res['input_actual_path_units'];assert len(vals)==2
 rows.append({'request':req,'actual_path_witness':res,'unitary_phase_charge':charge,'covariant_charge':0,'next_refinement_embedding':'same original base unit and charge in every actual copied summand; original path order retained'})
returns=[]
for N in [3,9,27]:
 weights=[Q(1,2*N)]+[Q(1,N)]*(N-1)+[Q(1,2*N)];M=[[Q(0) for j in range(N+1)]for i in range(N+1)]
 for i in range(N+1):
  M[i][i]=Q(2,3)
  if i>0:M[i][i-1]=Q(1,3)if i==N else Q(1,6)
  if i<N:M[i][i+1]=Q(1,3)if i==0 else Q(1,6)
 assert all(sum(r)==1 for r in M)
 assert all(sum(weights[i]*M[i][j] for i in range(N+1))==weights[j]for j in range(N+1))
 assert all(weights[i]*M[i][j]==weights[j]*M[j][i]for i in range(N+1)for j in range(N+1))
 a=[Q(i*i,N*N) for i in range(N+1)];lip=max(N*abs(a[i+1]-a[i]) for i in range(N));ma=[sum(M[i][j]*a[j] for j in range(N+1))for i in range(N+1)];error=max(abs(ma[i]-a[i])for i in range(N+1));assert error<=lip/(3*N)
 returns.append({'N':N,'state_weights':list(map(str,weights)),'quadratic_sample_PJ':list(map(str,ma)),'sup_return_error':str(error),'Lip_bound':str(lip/(3*N)),'positive_unital_state_and_detailed_balance':True})
out={'schema':'Theory397InfiniteGeometricAFAndObservedReturns-v1','tests':[10,12,34,59,62],'changed_finite_probes':rows,'infinite_receiver':'Actual labelled A/B interleaved AF inductive algebra B, retained compatible PF state phi and its GNS closure; N=Linf(M,mu) bar-tensor B. W(x)=exp(i f(x)K), one selfadjoint K in a fixed actual finite base algebra embedded by actual path maps. No new matrix-dimension identification.','state':'Phi(X)=integral phi(W*XW)dmu, faithful normal; its finite restrictions are exactly the inherited PF densities, not normalized full trace.','maps':'J(b)=WbW*, P(X)=integral W*XW dmu; F_n(X)=W(id tensor E_n)(W*XW)W*. All UCP, state preserving, PJ=id. F_n exhaust in L2(phi), and in Lp for1<=p<infinity on the appropriate state realization.','core':'Unitary AdW maps algebraic Dom(A_geom) tensor finite AF cylinder core into domain of L=AdW(A_geom tensor1+1tensor L_AF)AdW*. Spectral cylinder truncations and scalar graph-core approximation prove operator-core density. Closed form domain uses square-root weights; operator domain uses squared eigenvalue weights and is separately identified by unitary conjugation.','copy_order_guard':'Noncommuting actual six-copy A,R remain noncommuting after AdW; their memory eigenmode remains3^-n. To combine two diagonal martingale generators use the actual per-refinement order criterion. No criterion is inferred from sizes.','sector_guard':'For any single increasing exhausting filtration with lambda_n tendinginfinity, cb norm T_z<=sec(argz). Finite truncation includes exp(-z lambda_N)E_N. Product geometric sector bound requires actual scalar bound.','spatial_return':'On actual original conditional uniform H=(h+1)/2 in[0,1], let hat functions ell_i on nodesi/N, weightsw_i=integralell_i, J a=sumell_i a_i, (P f)_i=integralell_i f/w_i. Both UCP, unital and state preserving; L_N a=N max|a_i+1-a_i|. L(Ja)<=L_Na and L_N(Pf)<=L(f). PJ uses exact tridiagonal rows2/3,1/6,1/6 and endpoint2/3,1/3. ||PJ a-a||<=L_Na/(3N), ||JP f-f||<=2L(f)/N.','spatial_changed_checks':returns,'hostiles':['Internal rank growth with P integrating allx still kills every mean-zero scalar fI.','The hat functions are Lipschitz, not a smooth generator-invariant finite algebra.','The actual H-law observation is not a full original metric or physical-clock intertwiner.','State preservation of copied tail does not imply its base PF density is tracial.'],'automatic_promotions':0,'native_composition':False}
(D/'infinite-module-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('actual AF changed sparse sections3; full positive hat-return chains3')
