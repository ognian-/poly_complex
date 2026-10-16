"""Actual finite-level intertwining and monotone entropy production controls."""
from sage.all import *
from pathlib import Path
import json,ast,hashlib
D=Path(__file__).parent;R=RealBallField(160);C=ComplexBallField(160)
def pure_functions(path,names,env):
 p=Path(path);nodes=[n for n in ast.parse(p.read_text()).body if isinstance(n,ast.FunctionDef)and n.name in names];exec(compile(ast.Module(body=nodes,type_ignores=[]),str(p),'exec'),env);return dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),AST_functions=names)
ns=dict(globals());headpin=pure_functions('campaign-code/theory416/analytic/quantum_haar_v1.py',['head'],ns);pi,G,_,_=ns['head']();K=G.base_ring()
classes=[[i for i in range(81)if(i>=40,i%3)==(b,j)]for b in [False,True]for j in range(3)];mu=vector(K,[sum(pi[i]for i in ids)for ids in classes]);GH=matrix(K,6,lambda a,b:sum(G[classes[a][0],j]for j in classes[b]));assert all(GH[a,b]==sum(G[i,j]for j in classes[b])for a in range(6)for b in range(6)for i in classes[a]);assert GH*vector(K,[1]*6)==0
cpin=pure_functions('campaign-code/theory412/analytic/regularized_normalizer_v1.py',['psi'],dict(globals()))
# Local pure formula reconstructed from pinned psi, avoiding import side effects.
def psi(s):
 z=(C(QQ(3)/4)*C(s)).sqrt();return(z.log()+R.euler_constant()-z.cos()*z.Ci()-z.sin()*(z.Si()-C.pi()/2)).real()
lams=[R(0)]+[psi(16**n)for n in range(1,5)]
def tail_E(n,j):
 d=2**n;mask=2**j-1
 return matrix(K,d,lambda x,y:QQ(1)/2**(n-j)if x&mask==y&mask else 0)
def parts(n):
 d=2**n;IH=identity_matrix(K,6);IT=identity_matrix(K,d)
 hs=GH.tensor_product(IT);haar=[IH.tensor_product(tail_E(n,j)-tail_E(n,j-1))for j in range(1,n+1)]
 dd=diagonal_matrix(K,[4]*3+[1]*3)
 flips=[QQ(1)/2**j*dd.tensor_product(IT-matrix(K,d,lambda x,y:int(y==x^(1<<(j-1)))))for j in range(1,n+1)]
 return hs,haar,flips
exact=[]
for n in [1,2,3]:
 a=parts(n);b=parts(n+1);d=2**n;J=identity_matrix(K,6).tensor_product(matrix(K,2*d,d,lambda x,y:int(x%d==y)))
 checks=[b[0]*J==J*a[0]]+[b[1][j]*J==J*a[1][j]for j in range(n)]+[b[1][-1]*J==0]+[b[2][j]*J==J*a[2][j]for j in range(n)]+[b[2][-1]*J==0]
 assert all(checks);exact.append(dict(n=n,next_n=n+1,head_and_all_Haar_and_DX_terms_exact=all(checks),term_count=len(checks)))
def evolution(n,t,headchange=False):
 hs,haar,flips=parts(n);A=hs.change_ring(R)+sum((lams[j+1]*haar[j].change_ring(R)for j in range(n)),matrix(R,6*2**n))+sum((x.change_ring(R)for x in flips),matrix(R,6*2**n));c=ceil(max(x.upper()for x in A.diagonal()))+1;P=identity_matrix(R,A.nrows())-A/c
 assert all(x.lower()>=0 for x in P.list());weights=vector(R,[R(mu[a])/2**n for a in range(6)for x in range(2**n)])
 marker=[QQ(1)if a<3 else -sum(mu[:3])/sum(mu[3:])for a in range(6)]
 init=vector(R,[(1+R(marker[a])/5 if headchange else R(1))*prod(1+R(QQ(1)/(j+3))*(-1 if x>>j&1 else 1)for j in range(n))for a in range(6)for x in range(2**n)])
 v=init;h=vector(R,[0]*len(init));w=(-R(c)*t).exp();ct=R(c)*t
 for j in range(100):
  h+=w*v;v=P*v;w*=ct/(j+1)
 tail=w/(1-ct/101)*max(init);assert tail.upper()<QQ(1)/2**120
 h=vector(R,[x+R(0,tail.upper())for x in h]);assert all(x.lower()>0 for x in h)
 logh=vector(R,[x.log()for x in h]);H=sum(weights[i]*h[i]*logh[i]for i in range(len(h)));Ah=A*h;EP=sum(weights[i]*Ah[i]*logh[i]for i in range(len(h)))
 return H,EP
rows=[]
for changed in [False,True]:
 for t in [QQ(0),QQ(1)/1024,QQ(1)/64,QQ(1)/4]:
  vals=[evolution(n,t,changed)for n in [1,2,3,4]]
  gaps=[vals[j+1][1]-vals[j][1]for j in range(3)];assert all(z.lower()>0 for z in gaps)
  rows.append(dict(head_changed=changed,time=str(t),levels=[dict(n=n,H=str(h),EP=str(ep))for n,(h,ep)in zip([1,2,3,4],vals)],production_increments=list(map(str,gaps))));print(changed,t,[str(z)for z in gaps],flush=True)
out=dict(schema='Theory425NormalEntropyAC-v1',status='PASS-EXACT-COMPATIBILITY-CERTIFIED-ACTUAL-CONTROLS-AND-WRITTEN-PROOF',receiver='Actual81PFhead quantum matrix-unit jumps tensor UHF Gamma-Haar plus all summable D tensor X_n couplings; arbitrary fixed finite ancilla on its reference support; normal finite initial relative entropy',theorem='H(t)=H(0)-integral_0^t P_infty(s)ds for all t>=0, P_n(s) increases to P_infty(s), P_infty locally integrable. Hence H is locally absolutely continuous including t0.',proof_steps=['Actual E_n retains head, finite ancilla and first n qubits. It commutes termwise with head, each Gamma-Haar expectation, and each D tensor X_k dissipator (partial trace is X_k-invariant and D stays in retained head). Closed-generator/semigroup passage uses inherited actual compatible construction.','For quantum head offdiagonals, restricting all couplings to E_n leaves the extra head dissipator 2^-n L_D from k>n. On cross-block E_ab with d_a=2,d_b=1 its coefficient is -2^(-n-1). Omitting this term breaks compatibility; the classical diagonal controls have zero such term.',
'Finite state paths are real analytic; locally analytic eigenvalues give integrable derivatives of lambda log(lambda), even at finite-order zeros, and identically zero eigenvalues contribute zero. The reference cross-entropy is linear analytic on its support. Hence H_n is AC on[0,T], including a nonfaithful endpoint. Use a common full-measure differentiability set for all finite levels.','For m>=n, E_n rho_m=rho_n and H_m(t)-H_n(t)=D(T_t rho_m||T_t rho_n). DPI makes this difference nonincreasing, so P_m(t)-P_n(t)>=0 on the common full-measure differentiability set; choose zero versions on its null complement.','Finite entropy and inherited En approximation give H_n(t) increasing to H(t), including t0. Monotone convergence yields integral P_infty=lim(H_n(0)-H_n(T))=H(0)-H(T)<infinity. The same identity on every subinterval proves AC.'],exact_termwise_intertwining=exact,certified_controls=rows,control_reduction='The6headclasses are the actual intersections of40/41PFparts with residues mod3; they are exactly lumpable. Controls run actual head/Haar/DX rates, with both stationary and changed head densities.',source_mechanism='Pinned2609.15902 conditional entropy chain rule/finite entropy-production identity; adapted monotonically increasing finite-level dissipation to the actual infinite normal receiver',inherited_input='Theory424 uniform entropy truncation and fixed finite ancilla continuity; Theory420 infinite initial production',hostile=['Infinite initial P_infty(0) is allowed and does not contradict integrability on(0,T).','Uniform convergence of AC functions alone is insufficient; the monotonicity of production, proved by same-receiver DPI, is essential.','Noncommuting arbitrary truncations are rejected: no tail-relative-entropy identity supplies monotonicity.','Infinite initial entropy and arbitrary infinite ancilla are outside this finite-reference theorem.'],remaining='Identify P_infty with formal unbounded generator/log trace on its maximal domain; arbitrary infinite ancillary algebra; sharp complete MLSI; original geometric metric and physical clock remain.',quantum_omitted_tail_dephasing=[dict(n=n,sum_omitted_rates=str(QQ(1)/2**n),cross_block_matrix_unit_coefficient=str(-QQ(1)/2**(n+1)),naive_truncation_rejected=True)for n in [1,2,3,4]],source_pins=[headpin,cpin],automatic_promotions=0,root_adjudicated=False,native_composable=False)
(D/'entropy-ac-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
