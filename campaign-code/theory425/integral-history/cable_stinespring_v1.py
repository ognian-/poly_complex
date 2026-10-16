"""Actual original dd* direct-sum dilation and source Stinespring compression defect."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
labels=json.load(open('campaign-code/theory414/analytic/cable-labels-output-v1.json'));fib=labels['outgoing_fibers'];ell=list(map(QQ,labels['lengths']));ports=json.load(open('campaign-code/theory423/analytic/positive-port-output-v1.json'))['rows']
P=PolynomialRing(QQ,'t');t=P.gen()
def integ(f):return f.integral()(1)-f.integral()(0)
rows=[]
for p in ports:
 Q=matrix(QQ,[[QQ(v)for v in a]for a in p['ucp_observable_rows']]);r=Q.nrows();rank=sum(1 for v in Q.list()if v)
 cases=[]
 for power in [2,3]:
  b=t**power*(1-t)**power;G=integ(b*b);alpha=integ(b.derivative()**2)/G;beta=integ(b.derivative(2)**2)/G;assert beta>alpha**2
  assert b(0)==b(1)==b.derivative()(0)==b.derivative()(1)==0
  entries=[]
  for a in range(r):
   for k in range(4):
    weights=[Q[a,j]for j in range(81)];inv=[1/ell[fib[j][k]]**2 for j in range(81)];first=sum(q*x for q,x in zip(weights,inv));second=sum(q*x*x for q,x in zip(weights,inv));compressed=alpha*first;Hnorm=beta*second;defect=Hnorm-compressed**2;memory=(beta-alpha**2)*second;lengthmix=alpha**2*(second-first**2)
    assert defect==memory+lengthmix and memory>0 and lengthmix>=0
    entries.append(dict(output=a,slot=k,compressed_energy=str(compressed),generator_residual_norm_squared=str(defect),interior_memory_term=str(memory),length_mixing_variance=str(lengthmix)))
  cases.append(dict(power=power,bubble=str(b),unit_interval_norm=str(G),alpha=str(alpha),beta=str(beta),original_dynamic_domain_satisfied=True,entries=entries))
 # The source bounded multiplicative-domain norm identity has the same exact variance mechanism
 # on the actual diagonal length observable C_k=diag(ell_jk^-2).
 rows.append(dict(rank=r,environment_dimension=rank,actual_amplified_edge_count=324*rank,domain='D(Hplus) tensor C_environment (finite orthogonal direct sum)',generator='Htilde=Hplus tensor I_environment, literal original324 cable and81 unit vertex masses in every environment',state_scope='Every original normal state tensor an environment density is normal; no prescribed physical state or clock is inferred',cases=cases))
out=dict(schema='Theory425ActualCableStinespringGenerator-v1',status='PASS-ORIGINAL-GENERATOR-DOMAIN-AND-COMPRESSION-DEFECT',rows=rows,source='2609.22685v1 Proposition on fixed-subalgebra Stinespring intertwiners; squared defect equals compressed square minus square of compression, directly reconstructed on actual finite polynomial domain',universal_proof='Finite orthogonal sums preserve selfadjointness, positivity and the exact dynamic boundary domain. Normalized polynomial b has zero endpoint values and derivatives, hence V tensor I_tail sends every reduced test basis vector into D(Htilde). Orthogonal environment labels give the stated exact first and second moments. The positive residual proves no scalar/matrix generator on the retained polynomial subspace intertwines Htilde there.',memory_equation='Let W be the displayed finite polynomial isometry, E=WW*, A=W*Htilde W, C=(I-E)Htilde W, D=(I-E)Htilde(I-E). Since C is finite rank bounded, the diagonal D is selfadjoint after bounded off-diagonal removal. The exact retained equation is a_prime=-A a+integral_0^t C*exp(-(t-s)D)C a(s) ds-C*exp(-tD)b0.',wrong_shortcut_rejected='V*Htilde V or preserved PF/D2 expectation alone is not an intertwining generator; all original length and hidden-detail terms are retained.',finite_dilation_alone_not_full_cable='Dimensions9639/7533 are head dimensions; actual original cable amplification is infinite dimensional with392? not a finite matrix identification.',remaining='Full boundary-domain morphism on unrestricted reduced histories, trace-preserving original physical state identification, original clock and arbitrary completion classification remain.',automatic_promotions=0,root_adjudicated=False,native_composable=False)
out['finite_dilation_alone_not_full_cable']='Dimensions9639/7533 are head dimensions; the actual original cable amplification is infinite dimensional and retains all324edges in each environment.'
(D/'cable-stinespring-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',[(r['rank'],r['environment_dimension'],r['actual_amplified_edge_count'])for r in rows],flush=True)
