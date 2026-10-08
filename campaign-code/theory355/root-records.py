"""Root receiver-local adjudication and append-only publication specification.

Advisory evidence is not automatically promoted. Execute once after root reads
full proofs/source guards and exact final receipts; retain all prior evidence.
"""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[2]
def read(p):return json.loads((R/p).read_text())
def pin(p):return dict(path=p,sha256=sha256((R/p).read_bytes()).hexdigest())
def write(p,v):
 assert not (R/p).exists(),p
 (R/p).write_text(v if isinstance(v,str) else json.dumps(v,sort_keys=True,indent=2)+'\n')
for row in read('theory355-source-packet.json')['sources']+read('theory355-source-packet.json')['official_standard_premises']:
 for key in ['source','metadata']:
  if row.get(key):assert pin(row[key]['path'])['sha256']==row[key]['sha256']
gv=read('campaign-code/theory355/geometry-validation.json');ev=read('theory355-entropy-validation.json')
assert gv['exit_code']==ev['returncode']==0 and gv['tests']==12 and ev['test_count']==15
for row in ev['pins']:assert pin(row['path'])==row
main='''# Theory355 root adjudication — relative cycles and fixed-algebra entropy

This executes the strongest successor to the audited five-campaign chain at
52bd98d4025c07a32714eeb6282bd5df09f7ed95. Root adjudication accepts the following
receiver-local written arguments and exact constructors, with fresh skeptical
reconstruction required before publication. automatic_promotions=0. Neither
agreement, search nor source proximity supplies authority. Full derivations
and useful alternate arguments remain in theory355-geometry.md and
 theory355-entropy.md; analytic/geometric proof is separate from exact tests.

The nonconstant embedded family X_s:x0x1+x2²-s*x3²=0 is flat and has a smooth
original total space. It is isotrivial on the punctured square-root cover,
which is a stated feature, not a nonisotrivial-moduli claim. Actual polynomial
Segre graphs and four inverse charts identify its split fibers. Deck transport
transposes the rank-one matrix with J conjugation and exchanges the two ruling
classes. There is no global square-root branch. The actual loop transport
supplies the integral monodromy and period matrix. Invariant H=Lplus+Lminus
and anti-invariant delta=Lplus-Lminus are individually saturated; their SUM
has index two in Z². Rational half-projectors fail integrality on a ruling.

Both actual flat line closures specialize to the same reduced central ell,
each with length one. The descended hyperplane has the nilpotent quotient
K[e]/e² and cycle2ell, not one reduced support point. The specialization of
these named cycles sends(a,b)to a+b. It is not an arbitrary singular comparison
API. Global CH1(cone)=Cl(cone)=Zell uses verified Chow localization, proper-push
and rank-four projective-bundle premises with actual A² complement and line
degree detector. Root checked official Stacks02RX/02S2 and the frozen standard
premises. The normal invariant-ring calculation and two-generator line ideal
prove nonCartier odd classes; actual hyperplane realizes all even ones. Thus
imagePic->Cl is2Zell. This global statement does not follow from local parity
alone. Official HTML and metadata are frozen separately from selected papers.

The explicit antiholomorphic graph gives a complete embedded shrinking sphere,
with actual two charts, integral periods(1,-1), classdelta and square-2. Deck
acts antipodally with degree-1. It supplies no singular-chain thimble or filler.
A receiver-local corollary uses omega0=pr1^*eta+pr2^*eta on P1×P1 and
omega_t=(S_t^-1)^*omega0 on the split quadric fiber.
Because S_t is holomorphic and invertible for t!=0, omega_t is closed positive
of type(1,1), hence Kähler on each smooth fiber. J preserves eta and the factor
swap preserves the sum, so the form descends on the unramified family. The
graph pullback is eta+r^*eta=0; its real dimension two is half of four, so the
actual sphere is Lagrangian for this specified form. This is a concrete
categorical-Kähler geometric lead, with no Floer/categorical adapter. It does
not identify omega_t with the ambient Fubini-Study metric or extend a positive
metric across the cone. Coordinate shrinking is not an intrinsic metric claim.

The ramified total space has a threefold node. Root's actual kernel-line
incidence gives two free A³ charts, a proper local small resolution and central
O_P1(-2). In its retained choice, the ruling strict closures have central F
and E+F; the hyperplane has E+2F. Actual generic lengths and projection killing
E retain multiplicities. Two paths with the SAME old exceptional limit have
DIFFERENT deck-image kernel limits. Thus deck cannot lift to an automorphism
of that same chosen resolution; it exchanges kernel/cokernel choices. This
is an actual choice obstruction, not a bounded-search failure. The construction
is local at the affine node and is not a global P3 or semistable modification.

For the actual M81 quantum clock, E=(1/81)sum Ad(Uv) is a literal CP unital
trace-preserving bimodule conditional expectation onto the81dimensional
translation commutant. E rho>=rho/81 supplies reference support. The trace is
Tr81/81 and remains that trace on a support corner. Trace log-resolvent
calculus proves convexity/Klein locally, without an imported quantum DPI.
D(rho||E rho)=tau(rho log rho)-tau(E rho log E rho), finite for every PSD
normalized density. At positive time T_u rho is faithful on support(E rho).
Faithful-support production is sum q_v D(Ad(Uv)A||A). Singular zero-time
production may be infinite although relative entropy is finite.

Actual positive heat/Levy integrals prove q1>q2>q3>q4>0. The minimum is attained
on16weight-four vertices. Thus c*=81q4=4Psi(3)-6Psi(6)+4Psi(9)-Psi(12)>0.
On t in[1,2], the elementary integral lower bound k(t)>=19/288 and each heat
factor>=7/24 yield c*>=45619/1179648. The q0 jump integral diverges and never
becomes a finite jump rate. Actual generator decomposition into c*(E-I) and
nonnegative residual random-unitary rates gives D(T_u rho||E rho)<=exp(-c*u)D.
It also gives EP>=c*D; in the source convention EP>=2alphaD the certified
constant is c*/2. This is the maximal uniform-translation Doeblin subtraction,
not an optimal relative or complete entropy constant.

The sharp capacity is log81, attained by the actual pure vertex. The same
argument, with all81Uv tensor I_n, E tensor id_n and traceTr/(81n), proves
uniform decay, capacity and production bounds for every FINITE ancilla n.
The exact entangled n2 witness retains reference rank81 and traceTr162/162.
This is a written complete finite-amplification theorem; the native service
still admits only M81 densities and exposes no ancillary allocation API or
infinite amplification. A faithful nonscalar fixed density has positive
scalar-reference entropy but zero E-relative entropy, falsifying primitive
scalar-state decay. No finite identity closes normalized diffuse RDIC/FoxH.

Native ingress retains exact rational/Gram budgets and source/domain/branch/
variance/orientation/trace/support guards. Logs and Gamma expressions remain
symbolic. Actual default density has E spectrum85/83 times27 and82/83 times54;
its initial production is log3 times[7Psi3/2241+2Psi6/249+20Psi9/2241+8Psi12/2241].
These actual coefficient identities were independently reconstructed, not
obtained by assigning labels to source metadata. Current mathematical suites
ran27focused tests:12geometry and15entropy. The initial14entropy checks remain
an advisory receipt, not extra current tests. A byte-equal entropy filename
adapter adds no execution or authority. Wrapper hardening retains integer-zero
flags in both envelope and receiver output.

Five selected mirrored papers and five separately counted official standard
premises stress the construction. Exact matching quadric/deck passages do not
supply global Pic or specialization automatically. Prelog snc hypotheses fail
on the cone and ramified node; rational historical splitting does not erase
index two. A source KMS-gap/zero-MLSI counterexample bars generic gap promotion.
Source kernels from Szego sheaves are not node-resolution producers. Mirrors
were read-only; no paper is declared fully absorbed or a first origin.

Fresh blind, corpus/historical, independent, conditioned-halo and deterministic
trajectory lanes recur. All four standing clients and15generic native gates
remain open. Local Hodge and categorical-Kähler components advance; generic
standing outputs remain separate. ESSone campaign/two correlated construction
families, no training/model/holdout advantage or formal kernel authority.
Original C4=0/rank84/85enteredperiods/universalbounds[10/81,55/162], nonuniform
Work2, general5/7fillers and all unchanged clients remain explicit.

The strongest geometric successor constructs a global choice-resolved or
semistable family with actual cycle tracking and a thimble/correspondence,
retaining deck choice and integral parity. The analytic successor tests the
optimal relative/complete entropy constant and typed tensorization. Native
ancillas, diffuse/unbounded domains and positive heat Fox-H need their own
producers; none is hidden inside this completed scope.
'''
write('theory355-main-integration.md',main)
guards=[
 'namedflatquadric X_s overQandC, puncturedsplitcover t²=s; no globalsquareroot/centralSegreisomorphism/nonisotrivialmoduliclaim',
 'actualorientation/gradedvariance and complexperiods; eachinvariant/anti latticeprimitive but theirsum index2, rationalhalfprojectors notZendomorphisms',
 'namedflatclosureslength1, centralhyperplaneArtinlength2; Weil/Cartier/Chow/Betti and singularspecialization receiversdistinct',
 'Clconeglobalusesverifiedstandardpremises+actuallocalparity; Picimage2Z notinferredfromlocalclassalone',
 'actualvanishingsphereLagrangian for specifiedomega_t on t!=0; no ambientFSmetric/positivecentralextension/thimble/Floer cast',
 'kernelresolutionactualLOCALnodecharts; chosenresolutionno selfdecklift, strictcentralcyclesF,E+F,E+2F; no globalP3/semistable claim',
 'geometrysuppliedrationals64bits,windingabs<=16,chartabs<=16,derivedexactcoefficientsuncapped; onlynativeArtin1/2allocated',
 'actualM81,tauTr81/81, Etranslationaveragefixed81; restrictiontocornerdoesnotrenormalizetrace',
 'nativeGramPSDfactorcolumns1..81, <=256nonzeros, canonicalrationalstrings64length,numden<=10^6, actualclocku[0,64]',
 'relativeentropyreferenceErho, singularu0finiteDbutmayinfiniteEP; positivetimelogonlyonactualreferencesupport',
 'q0jumpintegraldivergent, offidentityshellorderproven; c*=81q4 andrationalbound, notoptimalentropyconstant; EP>=cD vs2alphaD convention',
 'sharp capacitylog81anduniformWRITTENfiniteamplification withTr/(81n); nativeancillaAPI andinfiniteamplificationabsent',
 'symbolicmatrixlogs/Gamma/exponentials, no numericalevaluation/sampler, no scalarprimitiveentropycast',
 'originalC4=0/rank84/85enteredperiods/universalnorm[10/81,55/162]unchanged; nonuniformWork2/general5/7/objects/Floer/diffuseRDIC/heatFoxHremain',
 'all15standingnativegatesopen; rootsoleadjudication, automatic_promotions0, no learnedtraining/holdout or kernelproof']
components=[dict(slug=s,parent_slug=p,title=t,proof='theory355-'+f+'.md',debt=d) for s,p,t,f,d in [
 ('relative-family','filtered-cycle','Actual relative quadric graphs and integral ruling-exchange monodromy','geometry','global family specialization/thimble and generic Hodge adapter remain'),
 ('cone-specialization','scheme-fibers','Actual flat line closures, double-line lengths and cone Cartier image','geometry','semistable or arbitrary singular comparison requires its own producer'),
 ('vanishing-lattice','rational-cycle','Actual shrinking sphere, transported periods and integral index-two split','geometry','thimble/Floer realization and global metric extension remain'),
 ('resolution-choice','filtered-cycle','Local smooth kernel resolution, tracked central cycles and deck nonlift','geometry','global gluing or comparison of both resolution choices remains'),
 ('fixed-expectation','quantum-clock','Actual normalized conditional expectation and supported relative entropy','entropy','native ancillary allocation and diffuse receiver bridge remain'),
 ('entropy-production','quantum-clock','Actual log3 production, sharp entropy capacity and finite amplification','entropy','optimal complete production constant remains; infinite amplification unsupported'),
 ('entropy-decay','positive-clock','Exact minimum Gamma jump rate and rational Doeblin entropy decay','entropy','optimal entropy rate and typed tensorization remain')]]
rows=[('monodromy','ActualIntegralRulingMonodromy',[[0,1],[1,0]],[['targetLplus','targetLminus'],['sourceLplus','sourceLminus']],'nearbyactualquadric H2','Z','oddwindingactualdeck','geometry'),('invariant-anti','ActualIndexTwoIntegralGenerators',[[1,1],[1,-1]],[['Lplus','Lminus'],['H','delta']],'nearbyintegralrulinglattice','Z','columnsdet-2; separateprimitiveinvariant/anti','geometry'),('specialization','ActualNamedClosureSpecialization',[[1,1]],[['centralell'],['Lplus','Lminus']],'actualflatclosures toCH1cone','Z','schemeindividual1/hyperplane2; notsingularcohomologyAPI','geometry'),('resolution-divisor','ActualChosenResolutionHyperplaneCycle',[1,2],[['E','F']],'localchosenkernelresolutioncentralsurface','Z','E+2F withgenericlengths; projectionE0/Fell','geometry'),('entropy-rate','ActualMinimumRateDoeblinPsiCoefficients',[4,-6,4,-1],[['Psi3','Psi6','Psi9','Psi12']],'actualG=C3^4quantumclock','Q','c*=81q4 positivebyactualintegrals,notoptimalMLSI','entropy'),('rational-decay','ActualRationalHeatLevyLowerBounds',['19/288','7/24','45619/95551488','45619/1179648'],[['k_interval_bound','heat_factor_bound','q4_bound','c_bound']],'actualLevy/heat integral interval','Q','elementaryrationalcertificate,noGammaevaluation','entropy'),('reference-spectrum','ActualDefaultExpectationEigenvalues',['85/83','82/83',27,54],[['eigenhigh','eigenlow','mult_high','mult_low']],'actualdefaultfaithfulM81density','Q','actualnormalizedtauandcharacterexpectation','entropy')]
coords=[dict(slug=s,kind=k,values=v,axes=[dict(name='ordered named receiver quantities',labels=ls) for ls in axes],carrier=car,coefficient=co,scope=sc,proof='theory355-'+f+'.md') for s,k,v,axes,car,co,sc,f in rows]
schemas=[dict(name=p,executor=p,inputs=[i],output=o,proof='theory355-'+f+'.md',guards=guards) for f,p,i,o in [('geometry','relative-quadric-cycle-family','Theory355RelativeQuadricMonodromyInput','Theory355RelativeQuadricMonodromyConstruction'),('entropy','fixed-algebra-relative-entropy','Theory355FixedAlgebraEntropyInput','Theory355FixedAlgebraEntropyConstruction')]]
spec=dict(title='Relative quadric specialization and complete finite fixed-algebra entropy',automatic_promotions=0,first_work=41557,main_review=pin('theory355-main-integration.md'),components=components,links=[['relative-family','cone-specialization','actual flat closures retain ramification and scheme lengths'],['relative-family','vanishing-lattice','actual split transport supplies normalized periods and vanishing sphere'],['cone-specialization','resolution-choice','local resolution retains cycles before collapsing exceptional class'],['fixed-expectation','entropy-production','input-dependent reference and trace-support make actual log formula meaningful'],['entropy-production','entropy-decay','positive actual rates give Doeblin production and complete finite decay']],coherences=[],schemas=schemas,coordinates=coords,guards=guards,active_search=dict(backend='theory355_live_search_current',entrypoint='apoly/theory355_search.py'),works=[dict(title=c['title'],proof=c['proof']) for c in components]+[dict(title='Relative-family and fixed-entropy scoped synthesis',proof='theory355-closure.md')])
write('theory355-publication-spec.json',spec)
contracts=[]
for s,f,question,core,debt in [(schemas[0],'geometry','Can actualrelativecycles preserve integralmonodromy/specialization through a nameddegeneration?','actualgraph+flatclosure+length+period+resolution-choice witnesses',['generalglobalfamily','integralhalfprojector','chosenresolutionglobaldeck','thimble/Floer']), (schemas[1],'entropy','Can the actualfiniteclock dissipate entropy to its wholefixedalgebra with honest support/trace?','actualconditionalexpectation+log-resolventconvexity+positiveDoeblinrates',['primitiveentropy','nativeancillaallocation','optimalconstant','diffuseunboundeddomain'])]:
 contracts.append(dict(id='T355-'+f.upper()+'-CONTRACT',question=question,portable_core=core,inputs=s['inputs'][0],output=s['output'],producer='apoly/theory355_'+f+'.py:receive_packet',proof=pin(s['proof']),required_guards=guards,nonclaims=debt,changed_receiver='requires actual family/map/coefficient/variance or representation/trace/domain producer; no prose/source cast'))
write('theory355-mechanism-contracts.json',dict(schema='Theory355ReviewedMechanismContracts-v1',automatic_promotions=0,authority='root receiver-local adjudication; proposals not automatically proved',manual_adjudication=pin('theory355-main-integration.md'),source_packet=pin('theory355-source-packet.json'),contracts=contracts,question_proposal_probe_feedback='theory355-policy-lane.json'))
write('theory355-mathematical-tests.json',dict(schema='Theory355MathematicalTests-v1',status='PASS',tests=27,automatic_promotions=0,formal_authority=False,scope='12currentgeometry+15currententropyfocusedexecutions; initial14entropyreceipt retainedadvisory notextraindependentdata',execution_records=[dict(family='geometry',evidence=pin('theory355-geometry-evidence.json'),actual_execution=gv),dict(family='entropy',evidence=pin('theory355-entropy-evidence.json'),actual_execution=ev)],entropy_alias=pin('theory355-entropy-evidence-alias.json'),sources=[pin(p) for f in ['geometry','entropy'] for p in ['apoly/theory355_'+f+'.py','tests/test_theory355_'+f+'.py']]))
write('next-campaign-after-theory355.md','''# Strongest frontier after Theory355

The actualrelativequadric now has monodromy, flatcycleclosures, a complete
shrinking sphere and localchoice-resolvedcentralcycles. Construct a global
choice-resolved orsemistable model with exactcycletracking and a literal
thimble/correspondence next. Deck exchanges kernel/cokernel choices; the
existing two-path obstruction must survive any proposed equivariant receiver.
Integral invariant/anti sumindex2 and coneCartierimage2Z remain exact guards.
The sphere is Lagrangian forspecifiedomega_t, which doesnot automatically
supply ambientFSparalleltransport, a Floer object or categoricalresponseadapter.

Actualfixed-algebra entropy, completefiniteamplification bound and sharpcapacity
are now supplied. Investigate the optimalrelative/complete productionconstant
on the actualnonprimitiveclock, with controlledfaithful/singular witnesses and
a typedtensorization construction. The coefficient81q4 is exactmaximalDoeblin
subtraction, nottheoptimumMLSI. Nativeancillas and infinite/diffuseextensions
need actualreceivers anddomain/trace comparisons; scalarprimitiveentropy fails.

OriginalnonuniformWork2radius, universalbounds[10/81,55/162], generalruling5/
ambient7, genericobject/Floer/globalstandingHodge, positiveheatFoxH and
normalizeddiffuseRDIC retainseparate obligations. Nextscope must followactual
newproducers and hostilecontrols withfreshblind/source/independent/conditioned/
trajectorylanes and root-only promotion, automatic_promotions=0.
''')
write('theory355-closure.md','''# Theory355 scoped synthesis

The recommended successor is executed through an actual nonconstant embedded
quadric family and actual entropy relative to the finite quantum fixed algebra.
The family is split-isotrivial after t²=s, with literal deck/ruling monodromy;
actual closures specialize to one line while the hyperplane has length two.
Nearby invariant/anti sum index two and global cone Cartier image2Z are distinct
integral obstructions. An embedded shrinking sphere has periods(1,-1), square-2
and is Lagrangian for the specified fiberwise Kähler form. No positive central
metric or ambientFS identity is implied.

The root-derived local kernel resolution supplies smooth charts, central
O(-2), cyclesF/E+F/E+2F and an exact two-path deck nonlift obstruction. Global
resolution, semistable modification, thimble and Floer adapters remain missing.

On actualM81, normalized translation expectation gives finite supported
relative entropy and actual nonnegative production. Strict shell order gives
c*=81q4=4Psi3-6Psi6+4Psi9-Psi12>=45619/1179648. Doeblin decay and EP>=c*D hold;
capacitylog81 is sharp. These written bounds extend uniformly to every finite
ancilla with traceTr/(81n), supported by an exact entangledn2witness. Native
allocation remainsM81; singular zero-time production can be infinite. The
constant is not optimalMLSI and no diffuse/unbounded/heatFoxH bridge follows.

Fresh blindfour-client sentinel preceded selected literature. Fivepapers and
five separateofficialstandardpremises were pinned read-only, with historical
coefficient and KMS-gap/MLSI falsifiers. Full mathematical proofs,27focused
tests, skeptical reconstruction and separate changed-runtime audit retain
source/coefficient/domain/trace/variance/branch guards. Two correlated families
supplyESSonecampaign. Deterministic proposals/equal-budget baselines/replay
run withoutlearnedtraining or formal kernel authority. All15standing gates
remainopen; localHodge/categoricalKähler leads are not genericclientoutputs.

Append-only publication, actualnativebackend modes and documentedCLI recipes
must pass final validation before goalclosure. Recoveryworks41557–41564 are
addresses, not extra theorems or training examples. Currentmanual/config match
frozenlocal snapshots; prior evidence is unchanged. The byte-equal entropy
filename adapter contributes no additional execution. Closurecommit and
validation bind the actual phase history. Strongestsuccessor is recorded in
next-campaign-after-theory355.md. Automaticpromotions and harddischarges stay0.
''')
print('Root355 reviewed records prepared; independentPASS required beforepublication')
