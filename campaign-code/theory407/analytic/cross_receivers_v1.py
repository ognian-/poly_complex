"""New cross-line source guards after actual407 producers changed."""
from pathlib import Path
from fractions import Fraction as Q
import sympy as s,json,hashlib
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def pin(p):return {'path':str(p.relative_to(ROOT)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
P=ROOT/'campaign-code/theory407/root/marking/resonant-branch-marking-v1.json';p=json.loads(P.read_text());x=s.symbols('x');f=s.prod(x-j for j in range(5));checks=[]
for row in p['resonant_reduction']:
    a=row['a'];r=s.sympify(row['r'].replace('^','**'));q=s.sympify(row['p'].replace('^','**'));v=s.sympify(row['reduced'].replace('^','**'))
    assert s.expand((x-2)**a-r*s.diff(f,x)-q*f)==0
    assert s.expand(v+s.diff(r,x)/2)==0
    checks.append({'a':a,'residue_identity':True,'reduction_is_minus_half_rprime':True})
for j,row in enumerate(p['original_omega_periods_over_2pi']):
    for k,v in enumerate(row):
        i=k//5;sheet=k%5;want=Q((-1)**sheet,3)*Q((i+1)**(j+1)-i**(j+1),j+1)
        assert Q(v)==want
force=next((ROOT/'campaign-code/theory407/integral-history').glob('*force*.json'));ff=json.loads(force.read_text());assert all(Q(v['actual_end_x'])!=Q(v['actual_start_x'])for v in ff['actual12endpoints'])
out={'schema':'Theory407AnalyticCrossReceiver-v1','automatic_promotions':0,
 'root_resonant':{'input':pin(P),'exact_reductions':checks,'all80_endpoint_antiderivatives_checked':True,'branch_control':'alpha0 removes polynomial branch phases exactly. Normalized omega periods are(−1)^sheet/3 times the exact interval antiderivative; this validates the declared analytic normalization with zero quadrature cost. It does not by itself prove the root geometric line-cycle correspondence.','scope':'The sigma-invariant branch sector is outside K16; it cannot replace its distinct tau-plus algebraic4.'},
 'original_force':{'input':pin(force),'actual12_horizontal_changes_checked':True,'new_analytic_application':'The enlarged nonstationary quadratic streamfunction family still forces horizontal velocity0, hence cannot supply the requested initialized Brownian/CIR or Heisenberg force map on these actual12 nonvertical endpoints. The new jump constructor has nonzero jump quadratic variation and gives an external stochastic law, not this prescribed deterministic force.','remaining':'General x-dependent quadratic coefficients, higher-y terms, actual boundary/initial data and any homogenization or stochastic original-force producer remain.'},
 'jump_vs_spin_spectrum':{'result':'A=J L81 Jstar+kappa(I-P) has eigenvalue kappa on the infinite-dimensional orthogonal complement of the sharp81-cell subspace. Its resolvent is noncompact and full Hilbert heat trace is infinite for everyt>0, also after the original Bernstein Psi. Thus it cannot be a unitary/core equivalence to a compact positive elliptic Heisenberg Dirac-square with compact resolvent. It is a valid originalL81 reducing subreceiver only.','reason':'Every mean-zero function inside one positive-measure geometric cell lies in ker P. There are infinitely many orthonormal such functions. Functional calculus retains eigenvaluePsi(kappa).'},
 'actual_AF_clock_growth':{'result':'On the new cyclic403 full-algebra exhaustion, choosing the declared rates16^n gives a valid full Markov semigroup. The actual q_n factorial recurrence yields log q_n=O(n^2 log n) and log q_n>=c n^2 for large n. Therefore un-subordinated16^n heat is trace class for allt>0, but Psi(16^n)~(log16)n/2 gives infinite FULL matrix Hilbert heat trace for everyt>0. The earlier binary thresholds1/2 and1 are different receivers.','proof':'The difference projection rank is d_n q_n^2-d_(n-1)q_(n-1)^2; q_n/q_(n-1) includes(n+6)! and all remaining denominator factors have logarithmO(n+log n). The trace summand therefore grows superexponentially in n against exp(−ctn), but exp(−t16^n) dominates exp(O(n²logn)).','guard':'16^n is an explicitly supplied hierarchy on the actual AF tower, not a proved native PB/geometric clock.'},
 'credit':'Root resonant and integral force inputs are co-consumed with zero duplicate construction credit; only the new analytic spectrum/domain applications receive own effort.'}
(D/'cross-receivers-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS b2 exact80antiderivatives/4reductions,12force endpoints,new full-spectrum guards')
# The later root producer is an additive input, preserved separately from v1.
tau=ROOT/'campaign-code/theory407/root/marking/tauplus-conic-marking-v1.json'
out['root_tauplus_reopening']={
 'input':pin(tau),
 'new_input':'Actual conic period marking supplies primitive tau-plus algebraic4 insideK16 with integral span index1, separately from sigma-invariantb2 branch sector.',
 'status':'Root producer PASS received; independent sourcegeometric review is root responsibility.',
 'analytic_application':'The originalb0/b1/b3 endpoint/horizontal comparison no longer lists missingtauplusdivisors. It must compose the now-supplied coordinate maps and check orientedfiberchains, normalization and fulltarget products.',
 'producer_credit':0,'parent_closed':False}
(D/'cross-receivers-output-v2.json').write_text(json.dumps(out,indent=2)+'\n')
