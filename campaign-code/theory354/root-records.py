"""Root manual adjudication serializer for the fifth discovery scope."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[2]
def pin(p):return dict(path=p,sha256=sha256((R/p).read_bytes()).hexdigest())
def write(p,v):
 assert not (R/p).exists(),p
 (R/p).write_text(v if isinstance(v,str) else json.dumps(v,sort_keys=True,indent=2)+'\n')
main='''# Theory354 root adjudication — actual Gamma-clock and filtered cycle carriers

The fifth campaign consumes the actual Theory353 probability law and global
forms to construct native operators and cycle/period comparisons. Authority is
receiver-local written proof, exact producer checks and fresh independent
reconstruction, with standard imported premises explicitly named. Search,
source proximity and consensus do not promote claims. Automatic promotions=0;
no formal kernel verification or learned performance is claimed.

The clock reconstructs every original signed cubical incidence in the attached
3skeleton. Its complex Hilbert Fourier blocks preserve the actual integral d,
ordinary unit metric and C4=0. Nonconstant characters have eigenvalue3s in
lower degrees; top degree has rank3 positive projection and rank1 kernel.
Together with the constant block this yields Betti(1,4,6,84), harmonic95 and
positive1120. This is an actual operator construction, not rank bookkeeping.
S_u=exp(-u Psi(Delta)) and K_u=d* g_u(Delta) satisfy dK+Kd=I-S, with g(0)=0
on the isolated harmonic sector. Psi'(0)=infinity precludes a continuous scalar
extension of g at zero; finite-spectrum calculus is sufficient here.

That explicit homotopy preserves every period on closed original cochains.
All85entered top rows, with one relation and84primitive coordinates, are
checked against actual cycles. The positive observer has complex coefficients;
it is not an integral cell map or an infinity-norm improvement. The actual
cycle B0 is fixed in the retained source but damped after torus completion.
Completion would lose80top classes and is rejected as a silent receiver change.
The named completed receiver remains separate and no ambient C4 is adjoined.

The same positive Gamma-clock law subordinates the actual81vertex heat kernel.
Exact rational Hamming projectors give its probabilities and rates; positivity
comes from the positive integral, despite signed spectral coefficients.
All80off-identity rates are positive and finite. The infinite-activity diffuse
clock therefore produces finite jump activity on this finite carrier, whose
heat kernel supplies the extra small-time integrability factor. No sampler or
numerical Gamma evaluation is provided.

Fresh historical source reading suggested a weighted radial quotient. Actual
all-origin target counts and rational five-by-five projectors now produce it:
pi=(1,8,24,32,16)/81. The intertwiner preserves functional calculus, positivity,
mass and detailed balance. Uniform five-state weights and anisotropic axis
rates are explicit falsifiers. This quotient forgets retained higher topology;
it is not a replacement for the original rank84 object or whole quantum algebra.

On M81(C), with tau=Tr81/81, all81actual translation permutations produce a
CP, unital, trace-preserving channel. Its exact quadratic Dirichlet identity
and Hilbert-Schmidt gap Psi(3) are proved with the named normalized trace.
The whole fixed algebra is the81dimensional translation commutant; its vertex
-diagonal restriction fixes only constants. At the single parameteru=0 the
identity fixes6561dimensions, while the semigroup fixed algebra remains81.
Primitive entropy/hypercontractive or normalized diffuse RDIC casts would
therefore be false or unproved. A relative fixed-algebra entropy producer is
an honest successor obligation, separate from the new quadratic identity.

The geometric compiler now produces actual bihomogeneous graphs, algebraic
ruling/point/fundamental schemes, and their complete analytic representatives
on the same fixed Segre quadric over Q embedded in C. Its full integral Chow
presentation follows by applying the projective-bundle formula twice, with
actual rational-equivalence and local intersection witnesses. Root checked
that imported premise against the official
[Stacks lemma02TX](https://stacks.math.columbia.edu/tag/02TX); the canonical
premise/application record is campaign-code/theory354/chow-premise.py. Complex
CW ranks alone never supply that algebraic theorem.

The period-one forms identify the full integral Betti lattice and complex
Hodge filtration. PD swaps the ruling coordinates; proper push, flat pull,
cohomological pull and Gysin retain opposite variance. Weighted actual U/W
primitives make the cycle-class pullback square exact before taking periods.
The fixed-Q filtered cycle/period component is complete in its stated basis;
it is not a global standing Hodge theorem or generic cochain/Floer compiler.
Every rational H2class alpha*x+beta*y has the actual integral numerator
D*beta L1+D*alpha L2, divided only in rational Chow/cohomology. Nonintegral
periods obstruct an integral cast, and signed cycles need not be effective.

Actual zero fibers are Q[z,w]/(z^m,w^n), lengthmn with one support point;
unit fibers use z^m-1,w^n-1 and are etale in characteristic zero. Multiplication
operators retain the scheme multiplicity. Fresh review caught one edge-case
metadata error: the degree-one unit fiber is Q and is local. Original four
advisory artifacts are preserved unchanged; current geometry_v2 corrects the
predicate and adds a regression. theory354-geometry-correction.json binds both
versions. Only the corrected version is admitted to publication and activation.
Derived composed graphs/lengths remain exact, while fiber matrices of dimension
>64 are explicitly unallocated before allocation; (8,8)^2 has length4096.
Ramification still prevents a global positive metric/Ricci cast.

Current-version suites executed26focused tests:13clock and13corrected geometry.
Fresh source readers pinned four selected primaries, distinguishing new passage
ranges from inherited reinspection, and retained QMS/nonprimitive, weighted
lumpability and rational saturation challenges. The source-triggered quotient
was proved locally; other imported entropy/degeneration claims stay guarded.
Mirrors remained read-only; almost all paper text remains unread.

All recurrent lanes run with frozen blind4client15gate checks before conditioned
reading, independent mathematics and changed-runtime audit, conditioned halo,
and exact question/proposal/probe/feedback. The local fixed-Q construction
advances Hodge benchmark components; no generic standing output is inferred.
All15standing gates remain open. Two correlated construction families provide
ESSone campaign, no training readiness or temporal/whole-lineage advantage.
Lean/lake remain unavailable. Final publication/search validation, scoped
closure and the five-campaign commit/evidence audit must pass before goal closure.

The strongest successor is a named relative geometric cycle/period family with
actual specialization/monodromy and integral saturation guards, plus an actual
conditional-expectation-relative entropy producer for the finite quantum clock.
Nonuniform original Work2 phase feasibility, general ruling five-/ambient seven-
filling, positive heat Fox-H and normalized diffuse RDIC remain separate debts.
'''
write('theory354-main-integration.md',main)
guards=[
 'original retained C4=0,84primitive/85enteredtopperiods and universalnorm[10/81,55/162] unchanged',
 'Gamma clock is actual complex-Hilbert cochainmap/homotopy with ordinary unit cell metric; no integral observer-map cast',
 'g_u(0)=0 isolated finite-spectrum convention; positive-u scalar g has no continuous-at-zero extension',
 'actual353 normalized determinant increment Psi0=0, negative Laplace sign, matched principal Gamma/Log and positive annular probability law',
 'canonical clock u in[0,64], stringlength64,numden<=10^6; symbolicGamma/exponential coefficients; no sampler/numerical evaluation',
 'M81 normalizedtau=Tr81/81; whole fixed81, diagonalfixed1, singleu0identity6561; no primitive entropy/RDIC cast',
 'radial quotient only isotropic actual Hamming law with pi=(1,8,24,32,16)/81; no uniform5trace/anisotropic or higher-topology cast',
 'current geometry_v2 corrects independently detected degree-one unit-fiber locality; original frozen advisory v1 retained',
 'fixed named Segre quadric overQembeddedC; actual algebraic graphs, cycles and scheme operators; positive complex orientation',
 'integral numeratorcycle versus rational dividedcycle distinct; PD/Gysin/flatpull/properpush variance and complex filtration/Tate factors retained',
 'geometry suppliedpositivepowers<=8, suppliedcoefficientbits64; derived exact mapproducts uncapped; schemeoperatorallocation64 checked before allocation',
 'weighted U/W are smooth primitives, not integral singular fillers; ramificationmetric remainsdegenerate',
 'local fixed-Q component does not close generic standing Hodge or universal geometric/cochain/Floer adapters',
 'generalruling5/ambient7, nonuniformWork2 radius, unboundeddiffusedomain, heatFoxH and normalizedRDIC remain',
 'all15standing gatesopen, automatic_promotions=0; no learnedtraining/holdout or formal kernel claim']
components=[]
for slug,parent,title,fam,debt in [
 ('retained-clock','probability-law','Actual retained Gamma-clock cochain homotopy and all85period preservation','clock','generic integral/object law and nonuniform phase radius remain'),
 ('positive-clock','probability-law','Positive81vertex Gamma law and actual weighted five-state quotient','clock','anisotropic or higher-topology quotient requires a new producer'),
 ('quantum-clock','bounded-order','Actual M81 quadratic dissipation with normalized trace and fixed algebra','clock','relative fixed-algebra entropy and normalized diffuse RDIC remain'),
 ('filtered-cycle','global-forms','Complete fixed-Q filtered integral cycle and period comparison','geometry_v2','relative family/monodromy and generic standing Hodge adapter remain'),
 ('rational-cycle','global-forms','Actual rational Hodge cycle numerator with guarded denominator clearing','geometry_v2','integral division/effectivity or rational saturation cannot be inferred'),
 ('scheme-fibers','global-forms','Actual ramification algebras and variance-correct scheme multiplicities','geometry_v2','derived fiber operators above64 remain explicitly unallocated')]:
 components.append(dict(slug=slug,parent_slug=parent,title=title,proof='theory354-'+fam+'.md',debt=debt))
def coord(slug,kind,values,labels,carrier,coefficient,scope,proof):return dict(slug=slug,kind=kind,values=values,axes=[dict(name='named ordered exact quantities',labels=labels)],carrier=carrier,coefficient=coefficient,scope=scope,proof=proof)
coords=[
 coord('retained-betti','ActualRetainedGammaClockHarmonicDimensions',[1,4,6,84],['degree0','degree1','degree2','degree3'],'original attached3skeleton C4=0','Z','actual Fourier/signed incidence operators; not completed torus','theory354-clock.md'),
 coord('completion-hostile','ActualCompletionPeriodLoss',[84,4,80],['retained_H3','completed_H3','lost_top_classes'],'original versus separately named completed receiver','Z','actual B0 cycle fixed versus damped; no source completion','theory354-clock.md'),
 coord('quantum-fixed','ActualFiniteQuantumFixedDimensions',[81,1,6561],['whole_semigroup_fixed','scalar_diagonal_fixed','single_identity_u0_fixed'],'M81(C),tau=Tr81/81','Z','commutant distinct from center and normalized trace','theory354-clock.md'),
 coord('radial-weights','ActualStronglyLumpableStationaryWeights',['1/81','8/81','8/27','32/81','16/81'],['shell0','shell1','shell2','shell3','shell4'],'actual five-shell quotient of81Hammingvertices','Q','weighted trace and isotropic original rates; no uniform5trace','theory354-clock.md'),
 coord('rational-numerator','ActualRationalCycleDenominatorClearing',[6,-4,3],['common_D','L1_coefficient','L2_coefficient'],'actualfixedQalpha=1/2,beta=-2/3','Z','actual integral numerator, division only in rational Chow; signed cycle','theory354-geometry_v2.md'),
 coord('ramification-support','ActualSchemeLengthVersusSupport',[2,3,6,1,6],['m','n','zero_fiber_length','zero_fiber_support','unit_fiber_support_over_C'],'actual f_(2,3) scheme fibers onfixedQ','Z','nilpotent and etale quotient operators, not reduced cardinality degree guess','theory354-geometry_v2.md')]
schemas=[dict(name=port,executor=port,inputs=[inp],output=out,proof='theory354-'+fam+'.md',guards=guards) for fam,port,inp,out in [('geometry_v2','fixed-quadric-filtered-cycle-period','Theory354FixedQuadricFilteredCyclePeriodInput','Theory354FixedQuadricFilteredCyclePeriodConstruction'),('clock','gamma-clock-finite-carrier','Theory354GammaClockFiniteCarrierInput','Theory354GammaClockFiniteCarrierConstruction')]]
spec=dict(title='Native Gamma-clock homotopy and filtered geometric cycle realization',automatic_promotions=0,first_work=41550,main_review=pin('theory354-main-integration.md'),components=components,links=[['retained-clock','positive-clock','same actual positive clock function, retained grading distinct'],['positive-clock','quantum-clock','actual normalized law and sparse translation Kraus carrier'],['filtered-cycle','rational-cycle','actual integral lattice controls rational cycle clearing'],['filtered-cycle','scheme-fibers','actual graphs and scheme lengths prove variance-correct cycle class square']],coherences=[],schemas=schemas,coordinates=coords,guards=guards,active_search=dict(backend='theory354_live_search_current',entrypoint='apoly/theory354_search.py'),works=[dict(title=c['title'],proof=c['proof']) for c in components]+[dict(title='Fifth campaign synthesis and five-scope recovery audit',proof='theory354-closure.md')])
write('theory354-publication-spec.json',spec)
contracts=[]
for fam,core,question,witness,debt in [('geometry_v2','actual scheme graphs/lengths and normalized forms compare algebraic cycles and filtered periods','Can actual global forms become a coefficient-correct cycle-class comparison onfixedQ?',['bihomogeneous graph and actual cycles','zero/unit Artin matrices','integral filtered periods and PD/Gysin','rational numerator beforedivision','weighted U/W naturality','identity-fiber locality correction'],['genericstandingHodge','relativefamily','integralrationaldivision','general5/7filling']),('clock','actual signed Fourier incidence and positive normalized law produce homotopic observers and quantum/weighted quotient carriers','Can the normalized Gamma law act on actual original poly and finite von Neumann carriers?',['retained d/S/K fullblocks','all85periodpreservation','actualcompletionB0hostile','positivefinitevertexrates','M81CPnormalizedtrace andquadraticdissipation','weightedradial5quotient'],['integralcellobservermap','unbounded-domain','primitiveentropy','normalizeddiffuseRDIC','heatFoxH'])]:
 s=next(x for x in schemas if x['proof']=='theory354-'+fam+'.md')
 contracts.append(dict(id='T354-'+fam.upper()+'-CONTRACT',question=question,portable_core=core,inputs=s['inputs'][0],output=s['output'],producer='apoly/theory354_'+fam+'.py:receive_packet',proof=pin(s['proof']),witnesses=witness,required_guards=guards,nonclaims=debt,changed_receiver='requires actual signed operator/cycle, domain/coefficient/metric/trace/variance/filtration producer; no source or rank cast'))
write('theory354-mechanism-contracts.json',dict(schema='Theory354ReviewedMechanismContracts-v1',automatic_promotions=0,authority='root receiver-local manual adjudication; future proposals stay guarded',manual_adjudication=pin('theory354-main-integration.md'),source_packet=pin('theory354-source-packet.json'),standard_chow_premise=pin('campaign-code/theory354/chow-premise.py'),geometry_correction=pin('theory354-geometry-correction.json'),contracts=contracts,question_proposal_probe_feedback='theory354-policy-lane.json'))
records=[]
for fam,key in [('geometry_v2','executed_validation'),('clock','focused_test_receipt')]:
 d=json.loads((R/('theory354-'+fam+'-evidence.json')).read_text());records.append(dict(family=fam,evidence=pin('theory354-'+fam+'-evidence.json'),actual_execution=d[key]))
write('theory354-mathematical-tests.json',dict(schema='Theory354MathematicalTests-v1',status='PASS',tests=26,automatic_promotions=0,formal_authority=False,scope='actual current13clock+13correctedgeometryfocused executions plus fresh skeptical reconstruction; correction replay justified by concrete failure',initial_advisory_geometry_tests_not_current_authority=12,geometry_correction=pin('theory354-geometry-correction.json'),execution_records=records,sources=[pin(p) for fam in ['geometry_v2','clock'] for p in ['apoly/theory354_'+fam+'.py','tests/test_theory354_'+fam+'.py']]))
write('next-campaign-after-theory354.md','''# Strongest frontier after the five requested campaigns

The fixed-Q filtered compiler has actual graphs, cycles, normalized forms,
scheme multiplicities and coefficient-aware comparison. The next geometric
frontier is a named nonconstant algebraic family with actual relative cycles,
specialization and monodromy, with integral saturation/ramified base-change
hypotheses kept separate. Generic ruling triple5/general7fillers remain open;
cohomological vanishing or smooth form coherence is not their producer.

The finite Gamma-clock supplies an actual original-complex homotopy, positive
finite Markov rates, M81 quadratic dissipation and weighted radial quotient.
The next analytic frontier is entropy relative to its actual81dimensional
fixed-algebra conditional expectation, with normalizedtrace/domain and explicit
nonprimitive controls. Primitive scalar-state entropy import is false. A changed
metric or anisotropic quotient requires its own invariant partition/producer.
No finite clock identity closes normalized diffuse RDIC or positive heat Fox-H.

Original nonuniform Work2 phase feasibility and universal84period radius retain
[10/81,55/162], with actual cut/flow or new dual certificates required to improve
them. General object-law/Floer and standing client adapters remain separate.
The five scopes are complete only after the final commit/evidence/search audit;
a successor campaign is a new mathematical scope, not unfinished work hidden
inside this handoff. Fresh blind/source/independent/conditioned/trajectory lanes
must recur; automatic promotions remain zero.
''')
write('theory354-closure.md','''# Theory354 synthesis — fifth consecutive discovery campaign

The normalized Gamma law now acts on actual in-house carriers. Original signed
incidences produce a complex cochain clock and explicit homotopy to identity,
preserving all85entered top periods and84primitive coordinates with C4=0.
Actual B0 shows that completion before the clock would lose80top classes.
Unit metric and integral differentials remain unchanged; no infinity-norm or
integral observer-map improvement is claimed.

A positive81vertex law gives finite positive jump rates. Actual sparse
translations produce a CP/unital/normalized-trace-preserving M81channel and
exact quadratic dissipation. Its whole fixed algebra has dimension81, compared
with one scalar diagonal invariant; primitive entropy claims fail. Fresh
literature suggested and local proof executed a weighted five-state radial
quotient with weights(1,8,24,32,16)/81. Uniform weights or anisotropic rates
are explicit hostile casts. No sampler/numerical Gamma service is supplied.

The geometric compiler now produces the complete fixed-Q filtered cycle/period
component, actual graphs, nilpotent/etale fiber operators and variance-correct
scheme multiplicities. Integral numerator cycles and rational division remain
separate. Actual U/W supplies smooth class naturality. Fresh review corrected
degree-one unit-fiber locality in a newversion, preserving all original draft
artifacts. Derived degree4096fiber operators stay explicitly unallocated;
actual map composition and length remain exact. A ramified positive metric,
relative-family/monodromy, general5/7filler and global standing Hodge adapter
remain missing.

Current versions executed26focused tests. All recurrent lanes run: fresh blind
four-client sentinel before bounded read-only exact-source/adapter/orthogonal
readings, independent reconstruction and changed-runtime tamper audit,
conditioned halo and deterministic verifier-constrained trajectories with
equal-budget symbolic baselines. All15standing gates remain open. No matching
generic standing inputs justify deep global attacks; the fixed-Q component is
reviewed within its local scope. ESSone campaign/two correlated families,
no learned model/training/holdout gain. Lean/lake unavailable; no kernel claim.

Root adjudication is in [theory354-main-integration.md](theory354-main-integration.md).
Append-only typed atlas/grammar/coordinate/work/evidence and tested current
manual/config snapshots are bound by [theory354-validation.json](theory354-validation.json)
and [theory354-checkpoint.json](theory354-checkpoint.json). The fifth closure
finishes this scope only after these checks pass. The user's goal closes only
after [the final five-campaign audit](five-campaigns-after-theory349-final-audit.json)
verifies the complete baseline/successor/commit/provenance/search chain.

The strongest successor is relative geometric specialization/monodromy and
fixed-algebra-relative entropy on the actual quantum carrier. Nonuniform
Work2norm, general geometric fillers, object/Floer, positive heatFoxH and
normalized diffuseRDIC remain explicit, separately typed reopening frontiers.
''')
print('Root354 current-version records frozen; independent finalPASS pending')
