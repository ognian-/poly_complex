"""Serialize root's manually adjudicated fourth scope; no automatic promotion."""
import json
from pathlib import Path
from hashlib import sha256
R=Path(__file__).resolve().parents[2]
def pin(p): return dict(path=p,sha256=sha256((R/p).read_bytes()).hexdigest())
def write(p,v):
 assert not (R/p).exists(),p
 (R/p).write_text((json.dumps(v,sort_keys=True,indent=2)+'\n') if not isinstance(v,str) else v)
main='''# Theory353 root adjudication — actual global forms and Gamma probability law

The fourth campaign constructs new mathematics on two fixed receivers. Root
review retains the full derivations in theory353-geometry.md and
 theory353-levy.md. Exact companions supplement the universal arguments;
source proximity, agreement and search never promote a claim. Authority is
receiver-local proved mathematics with independent reconstruction, without
formal kernel verification. Automatic promotions remain zero.

On the actual named Segre quadric Q=P1×P1, eta has period one, with
 d^c=i/(4pi)(barpartial−partial). The reciprocal-invariant positive argument
(1+t^k)/(1+t)^k defines a global smooth Phi_k. U_k=d^c Phi_k satisfies
 dU_k=p_k^*eta−k eta, and its strict contravariant composition follows from
positive real logarithms. Globality includes zero and infinity; a local chart
or a complex period witness alone would not provide this producer.

W_(m,n)=U_m∧p_n^*eta2+m eta1∧U_n has derivative
 f_(m,n)^*vol−mn vol. The actual two-form T_(g,f)=−p U_m∧p_n^*U_q
fills the W composition residual. Its strict higher coherence is proved by
expansion and U composition; wedge signs and outer coefficient p are essential.
This smooth contravariant identity does not assert strict covariant integral
chain coherence. The full torsion-free CW lattice and actual capped sphere /
product cycle integration give integral period matrices in degrees0,2,4.
No universal integral cochain or categorical/Floer adapter is supplied.

The actual F associativity six-cycle is constructed with all factor maps,
integer multiplicities and pole caps. Its reduction is
 Z_A(r,p,m)×p_(sqn)#K+rpm K×Z_A(s,q,n)+dH,
 H=−m A_(r,p)×p_(sq)#B_n−pm B_r×p_s#A_(q,n).
The odd boundary signs are checked in the actual shuffle product. For
 f=(2,2),g=(1,2),h=(2,1), both ruling residuals vanish literally and
 H=−2B2×A22 is a nontrivial actual seven-filler. Its finite factored descriptor
has retained deterministic expansion (131040 seven-simplices), independent
factor-boundary and selected35shuffle checks. The default general six-cycle
has46560simplices and nonzero collected chain. No general seven-filler follows:
actual ruling triple five-fillers remain missing. H6(Q)=0 only establishes an
existence class. These ambient chains do not add C4 to original Work2.

Ramification is a real guard. p_k^*eta has density zero at both branch points
for k>1; the pulled-back metric is semipositive and degenerate, so a Kähler
isometry or Ricci endomorphism cast is rejected. Native form powers<=8 have
an additional conservative12000-bit arithmetic envelope; higher powers<=2
and expanded-six budget180000 are checked before allocation. These are finite
receiver budgets, not bounds on the allpositive written identities.

For the actual Theory348 noncommuting diffuse affiliated operator with normalized
half matrix trace, Psi(a)=F(a)−F(0) has Thorin density
 rho(lambda)=sqrt3/(8sqrtlambda) exp(−sqrt(3lambda)/2), mass1/2.
This measure is neither a probability law nor the operator's eigenvalue law.
The exact Stieltjes derivative, complete Bernstein representation, and
 Gamma-half Levy density k(t)=sqrt3/(8t^(3/2))exp(3/(16t))Gamma(1/2,3/(16t))
are independently derived from nonnegative integrals. Its endpoint constants
are tk→1/2 and t^(3/2)k→sqrt(3pi)/8. Drift and killing are zero.

An actual probability law now exists: independent positive compound-Poisson
annuli have mass one, finite large-jump count and small-jump expectation<=u/2.
Their sum is finite almost surely. Its pushforward mu_u has mass one and
 Laplace transform exp(−u Psi(a)), with convolution and weak continuity proved
by bounded convergence and Laplace uniqueness. Infinite activity and infinite
mean at u>0 remain compatible with finite almost sure sums. A positive Laplace
sign or half-mass probability cast fails. No sampler, CDF or path regularity
is claimed; the native law is an analytic construction with its proof.

On the actual bounded receiver B_a=(I+A_a)^−1 in the same von Neumann algebra,
 Psi(B)=integral B(B+sI)^−1 sigma(s) ds is norm convergent, operator monotone
and concave by the inverse variational identity. Here
 sigma(s)=(1−exp(−sqrt(3s)/2))/(2s). The fresh source's convention uses
mu=pi sigma with prefactor1/pi; both must be retained. This supplies no
unbounded Psi(A) domain theorem, scalar determinant-trace identification,
Markov carrier, normalized RDIC or heat Fox-H identity. Native rational inputs
are finite bounded exact expressions; positive derived arithmetic is uncapped.

Fresh blind four-client sentinels precede pinned selected literature. The source
reader reconstructed reciprocal/globality controls, Thorin normalization and
Gamma-half constants; the killed/subordinated order warning is retained as a
successor falsifier. Selected reading is source-scoped, not full-paper absorption.
Mirrors are read-only. Fresh skeptical reconstruction, conditioned halo and
exact verifier-constrained trajectories are required for publication. All15
standing gates remain open; two correlated construction families do not supply
learned holdout performance. No training occurs. Lean/lake remain unavailable.

The strongest successor is an actual Gamma-clock law on the original retained
poly Hodge and a named finite von Neumann/Markov carrier, with truncation and
trace guards. Geometrically, integrate the actual global forms into a filtered
cycle/period comparison on this fixed Q, retaining integral/rational coefficients,
PD/Gysin variance and actual ramification scheme multiplicities. Neither route
closes a global standing benchmark by proximity.
'''
write('theory353-main-integration.md',main)
guards=[
 'original Work2 C4=0 rank84 and universalnorm[10/81,55/162] unchanged',
 'fixed named Segre quadric, positive complex product orientation; smooth forms and Z singular chains retain distinct grading/variance',
 'ddc convention fixed; both projective charts and positive real potential arguments retained',
 'formpowers<=8 plus conservative12000-bit arithmetic guard; higherpowers<=2 and expanded-six budget180000; derived positive products uncapped',
 'actual compact seven-filler only where ruling triple residuals vanish literally; general ruling five-filler and general seven debt retained',
 'ramified pullback semipositive with zeros, not a global positive metric/Ricci adapter',
 'actual diffuse normalized half trace and maximal domain; Thorinmass1/2 and probabilitymass1 distinct; negative Laplace sign',
 'positive annular law has infinite activity and infinite mean at u>0; no sampler/numerical Gamma evaluator',
 'bounded B=(I+A)^-1 functional calculus only; source mu=pi sigma requires source1/pi prefactor',
 'no unbounded-domain/Markov/heatFoxH/normalizedRDIC or universal cochain/Floer bridge',
 'all15standing gates remain open; automatic_promotions=0']
components=[]
for slug,parent,title,family,debt in [
 ('global-forms','whole-carrier','Global reciprocal potentials and normalized integral periods','geometry','universal integral cochain/Floer realization remains'),
 ('product-forms','graded-law','Actual W/T product-form corrections with strict higher form coherence','geometry','integral singular coherence remains separate'),
 ('seven-filler','six-filler','Actual F associativity reduction and nontrivial bounded seven-filler','geometry','general ruling triple five-fillers and general seven-filler remain'),
 ('thorin','response','Half-mass Thorin and Gamma-half Levy response','levy','numerical Gamma and heat Fox-H remain'),
 ('probability-law','gamma','Positive normalized annular convolution law','levy','actual Markov/Hodge carrier and sampler remain'),
 ('bounded-order','response','Actual bounded resolvent complete-Bernstein order and concavity','levy','unbounded domain and normalized RDIC bridge remain')]:
 components.append(dict(slug=slug,parent_slug=parent,title=title,proof='theory353-'+family+'.md',debt=debt))
def coord(slug,kind,values,labels,carrier,coeff,scope,proof): return dict(slug=slug,kind=kind,values=values,axes=[dict(name='named ordered exact quantities',labels=labels)],carrier=carrier,coefficient=coeff,scope=scope,proof=proof)
coords=[
 coord('global-periods','ActualNormalizedIntegralPeriods',[1,1,1],['eta1_L1','eta2_L2','volume_Omega'],'fixed named Q(C)','Z','actual capped sphere and positive product period comparison','theory353-geometry.md'),
 coord('higher-counts','ActualAssociativityChainCounts',[46560,131040],['default_six_expanded_count','special_seven_expanded_count'],'fixed named Q(C)','Z','actual retained factor chains, selected explicit seven-filler','theory353-geometry.md'),
 coord('law-normalization','ActualThorinLevyProbabilityNormalization',['1/2',1,0,0],['Thorin_mass','probability_mass','drift','killing'],'actual Theory348 diffuse operator and annular law','Q','half normalized trace versus full probability mass','theory353-levy.md'),
 coord('levy-integrability','ActualLevyRationalIntegrabilityBounds',['1/2',2,'5/2'],['small_weighted_bound','large_count_bound','combined_bound'],'positive actual Gamma-half Levy density','Q','infinite activity and infinite mean remain','theory353-levy.md'),
 coord('law-coefficient','ActualGammaHalfLevyCoefficient',['3/16','1/8'],['Gamma_argument_numerator','sqrt3_prefactor'],'positive actual Gamma-half Levy density','Q','k=sqrt3/(8 t^(3/2)) exp(3/(16t)) Gamma(1/2,3/(16t))','theory353-levy.md')]
spec=dict(title='Global geometric form comparison and actual Gamma probability law',automatic_promotions=0,first_work=41543,main_review=pin('theory353-main-integration.md'),components=components,links=[['global-forms','product-forms','actual global product primitive'],['product-forms','seven-filler','form coherence and singular higher filler retain separate grading'],['thorin','probability-law','actual positive integrability and normalized jump-annulus construction'],['probability-law','bounded-order','same locally derived complete Bernstein scalar function, separate receiver']],coherences=[],schemas=[dict(name=port,executor=port,inputs=[inp],output=out,proof='theory353-'+fam+'.md',guards=guards) for fam,port,inp,out in [('geometry','quadric-global-form-comparison','Theory353QuadricGlobalFormComparisonInput','Theory353QuadricGlobalFormComparisonConstruction'),('levy','diffuse-thorin-levy-law','Theory353DiffuseLevyInput','Theory353DiffuseLevyConstruction')]],coordinates=coords,guards=guards,active_search=dict(backend='theory353_live_search_current',entrypoint='apoly/theory353_search.py'),works=[dict(title=c['title'],proof=c['proof']) for c in components]+[dict(title='Fourth campaign synthesis and actual carrier successor',proof='theory353-closure.md')])
write('theory353-publication-spec.json',spec)
contracts=[]
for fam,question,core,witness,nonclaims in [('geometry','Can whole-quadric transport acquire actual global forms and higher integral fillers?','global reciprocal potentials and signed actual factor-chain reduction',['global Phi/U/W/T','actual CW periods','F six-cycle reduction','special nonzero seven-filler'],['general seven-filler','original C4','Kahler/Ricci ramified pullback','universal integral cochain realization']),('levy','Can the normalized diffuse determinant response produce an actual probability law and guarded operator order?','positive Stieltjes/Levy representation, annular probability construction and bounded inverse order',['half-mass Thorin Jacobian','Gamma-half constants and integrability','finite almost sure annular sum','negative Laplace and convolution','bounded norm-convergent functional calculus'],['unbounded Psi(A) domain','normalized RDIC','heat Fox-H','numerical sampler'])]:
 schema=next(s for s in spec['schemas'] if s['proof']=='theory353-'+fam+'.md')
 contracts.append(dict(id='T353-'+fam.upper()+'-CONTRACT',question=question,portable_core=core,inputs=schema['inputs'][0],output=schema['output'],producer='apoly/theory353_'+fam+'.py:receive_packet',proof=pin(schema['proof']),witnesses=witness,required_guards=guards,nonclaims=nonclaims,changed_receiver='requires actual carrier/domain/coefficient/variance producer and receiver-local proof'))
write('theory353-mechanism-contracts.json',dict(schema='Theory353ReviewedMechanismContracts-v1',automatic_promotions=0,authority='root manually reviewed receiver-local contracts',manual_adjudication=pin('theory353-main-integration.md'),source_packet=pin('theory353-source-packet.json'),contracts=contracts,question_proposal_probe_feedback='theory353-policy-lane.json'))
records=[]
for fam,key in [('geometry','executed_validation'),('levy','validation')]:
 ev=json.loads((R/('theory353-'+fam+'-evidence.json')).read_text()); records.append(dict(family=fam,evidence=pin('theory353-'+fam+'-evidence.json'),actual_execution=ev[key]))
write('theory353-mathematical-tests.json',dict(schema='Theory353MathematicalTests-v1',status='PASS',tests=16,automatic_promotions=0,formal_authority=False,scope='actual fresh focused executions plus separate skeptical reconstruction; no broad old trust replay',execution_records=records,sources=[pin(p) for f in ['geometry','levy'] for p in ['apoly/theory353_'+f+'.py','tests/test_theory353_'+f+'.py']]))
write('next-campaign-after-theory353.md','''# Successor of Theory353

The actual normalized Gamma-clock law invites construction on the original
retained3skeleton Hodge operator and a named finite Markov/von Neumann algebra.
Keep C4=0, full rank84 H3 and all period laws. Computing on the completed torus
and then restricting is a different construction; test that hostile explicitly.
Construct exact spectral projectors and positive subordinated translation rates,
with CP/unital/trace and fixed-algebra guards. A classical diagonal restriction
is distinct from the whole quantum algebra. Do not infer a normalized diffuse
RDIC identity or heat Fox-H evaluator from this finite carrier.

The actual global forms invite a filtered cycle/period comparison on the fixed
quadric. Use actual ruling and point maps, integral period lattice, ramification
scheme lengths and explicit rational coefficient clearing. Retain PD swaps,
flat pullback versus Gysin, filtration and positive orientations. This local
component is distinct from a standing global Hodge or generic compiler adapter.
General ruling triple five-fillers and general ambient seven-fillers remain
separate, precisely reopening obligations.

The fifth campaign must select and execute genuine receiver-local discoveries,
with fresh blind/source/skeptical/conditioned/trajectory lanes, append-only
publication, current search tests and semantic commits. Final five-campaign
cross-audit is required before closing the user's goal.
''')
write('theory353-closure.md','''# Theory353 synthesis — fourth of five consecutive campaigns

The fixed Segre quadric acquires actual global reciprocal potentials, U/W/T
primitives, normalized integral periods and strict higher smooth-form coherence.
The actual singular F associativity cycle reduces to ruling triple residuals
plus an explicit seven-boundary. A nontrivial selected case has literal filler
−2B2×A22, retained as actual factored maps with deterministic expansion.
General ruling five-filling and general seven-filling remain open. Ramification
makes the pulled-back metric degenerate; no Ricci or Kahler cast is promoted.
Original Work2 C4=0, rank84 and its universal norm interval remain intact.

The actual diffuse determinant produces a half-mass Thorin measure and Gamma-half
Levy density. Integrability yields an actual positive annular probability law
with negative Laplace transform, convolution and weak continuity. Infinite
activity and infinite mean remain explicit. The same complete Bernstein function
has norm-convergent bounded resolvent calculus and operator order/concavity on
the named von Neumann representation. No unbounded-domain, normalized RDIC,
heat Fox-H or numerical sampler bridge is supplied.

Sixteen focused tests ran. Fresh selected exact-source/adapter/orthogonal readers
retained source conventions and killed/subordinated order as a hostile control.
Fresh skeptical reconstruction precedes root publication. Every recurrent lane
runs: blind four-client sentinel before sources, bounded read-only corpus,
independent mathematical and changed-runtime audit, conditioned four-client halo
and exact verifier-constrained trajectories. All15standing gates remain open;
deep standing attacks have no matching receiver data. Conservative ESS remains
one campaign/two correlated families; no learned training or holdout gain.
Lean/lake are unavailable, so no kernel proof authority is claimed.

Root adjudication is in [theory353-main-integration.md](theory353-main-integration.md).
The required activation, native/search checks, root binding and final validation
are frozen separately; [theory353-validation.json](theory353-validation.json)
must pass before the closure commit. Manual/config snapshots and typed append-only
atlas/grammar/coordinates preserve searchable constructions and historical guards.
The [checkpoint](theory353-checkpoint.json) resolves semantic phase commits.
One further campaign remains, driven by actual Gamma-clock carriers and filtered
geometric period comparison; this synthesis does not close the five-campaign goal.
''')
print('Root353 records written; independent final review pending')
