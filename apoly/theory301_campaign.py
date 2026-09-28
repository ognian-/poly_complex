"""Main-reviewed publication specification; numbers count addresses, not theorems."""
from theory257_adjudication import install,json_data

COMPONENTS=[
 ('geometry','All-even-dimensional Fermat octic native block cycles','theory301-hodge.md','theory301-hodge.json',['poly','factorization','classical-Hodge'],'Known Fermat family only; numerical periods, integral halves and deformations remain separate'),
 ('metric','Finite active-mass inverse for addressed triangle geometry','theory301-metric.md','theory301-metric.json',['metric','Work2','RDIC'],'Known incidence and accessible addressed masses; no noisy stability or unknown-incidence inverse'),
 ('circulation','Changed spectral observer separates passive fold fibres','theory301-metric.md','theory301-metric.json',['spectral','fold','poly','object-per-dimension'],'Not passive-response uniqueness; new intervention is actual additional data'),
 ('work2','Native realization guards for integral and graded comparisons','theory301-main-integration.md','theory301-obligation-transitions.json',['Work2','integral-products'],'Raw staircase obstruction unchanged; graded coefficient section is not a filtered field section'),
 ('solid','Native restricted graded tensor algebra and prefix localization','theory301-native.md','theory301-native.json',['factorization','FilteredSPC','condensed-perfectoid'],'Restricted K coefficients; full right-H, whole associated graded and solid realization unpaid'),
 ('native','Three bounded literal active-metric and block-cycle services','theory301-search.md','theory301-native-probes.json',['search','metric','classical-Hodge'],'Geometry simulation distinguished from inverse; cycle recipe not numerical periods'),
 ('search','Changed-observer and composed-producer mechanism search','theory301-search.md','theory301-search-reviewed.json',['reflective','multiscale','abductive','grammar'],'Source contacts and conditional plans never bind or promote automatically'),
 ('halo','Fresh blind and conditioned four-client halo','theory301-conditioned-halo.md','theory301-conditioned-halo.json',['benchmark-halo'],'All15 general benchmark obligations remain open'),
 ('AC','No new permitted AC move expansion','theory301-ac.md','theory301-ac.json',['AC','Work2'],'No panel rerun without native action trigger')]

SCHEMAS=[
 ('ActiveTriangleInverse',['ActiveTriangleResponseInput'],'ActiveTriangleInverseCertificate','native',['bounded rational full response, known incidence, positive distinct coded masses']),
 ('FiniteActiveProbe',['ActiveTriangleFamilyInput'],'FiniteActiveProbeCertificate','native',['given geometry simulation; collision-avoidance proof not learned search']),
 ('EvenOcticBlockProducer',['EvenOcticCharacterInput'],'EvenOcticBlockProducer','native',['standard Fermat8, even length2..16 service; recipe not numerical period basis']),
 ('FiniteMassSeparation',['DistinctAddressedPositiveCodes','KnownPositiveTriangleStiffness'],'FiniteSeparatingProbeFamily','metric',['at most binomial(m,2) bad probe parameters']),
 ('ResidueMetricInverse',['SeparatedCompleteResponse','PrescribedMassCodes','NativeConstantBlockCheck'],'UniqueAddressedTriangleMetric','metric',['rank-one positive residues and exact full-response comparison']),
 ('ChangedObserverRelift',['PassiveResponseFibre','AccessibleMassIntervention'],'RefinedMetricObserver','circulation',['old observer fibre remains nontrivial; intervention is additional data']),
 ('OcticBlockClassification',['AllUnitMiddleOcticCharacter'],'PointSurfaceFourfoldBlocks','geometry',['all even lengths; short Galois orbits retained']),
 ('NativeBlockCIJoin',['NativeSeedCompleteIntersections','DisjointVariableBlockIdeal','SingularCIResidueFormula'],'NativeOcticCycleProducer','geometry',['smooth ambient, actual saturated regular CI ideal, exact F=sumfg']),
 ('PrefixTensorLocalization',['NativeConormalRelations','AllPrefixDenominators','IndependentNativeReceivers'],'InjectiveRestrictedGradedTensor','solid',['specified K field and actual associated graded; no full PBW']),
 ('EndpointLocalizationSeparator',['TerminalOnlyDenominators','NativeMiddleInverseWord'],'ProductClosureObstruction','solid',['1/Y1 in degree2 requires a prefix denominator']),
 ('FilteredSectionDemand',['RestrictedGradedTensor','NativeFilteredCoefficientSection'],'ConditionalFilteredConstruction','work2',['section not provided merely by degree-zero field']),
 ('MechanismFeedback',['ReviewedLiteralProbe','ReceiverLocalHostileControl'],'GuardedTrajectoryEvent','search',['no promotion or autonomous discovery credit'])]

WORKS=[]
def works(p,*titles):WORKS.extend((t,p) for t in titles)
works('theory301-hodge.md','All-even octic character block classification','Explicit surface complete-intersection seed','Native singular block-join ideals','Multiplicative Jacobian support certificate','Rational orbit cycle generation in every even dimension','Bounded block-producer compiler')
works('theory301-metric.md','Native hidden-mass response family','Exact response-only metric inverse','Deterministic finite collision-avoidance bound','Passive fold ambiguity separated by active probes','Complete-energy inverse hostile controls')
works('theory301-native.md','Terminal localization fails middle multiplication','Native relative-tensor conormal presentation','All-prefix denominator localization','Twisted graded product and coefficient composition','Native tensor injectivity and filtered-section boundary')
works('theory301-search.md','Three literal active-observer and block-producer interfaces','Changed-observer and composed-producer charts','Source contact triage with native debt preservation')
works('theory301-corpus.md','Primary complete-intersection and forward-join source audit')
works('theory301-conditioned-halo.md','Fresh blind and conditioned four-client halo')
works('theory301-policy.md','Grouped trajectory readiness and exact probe feedback')
works('theory301-main-integration.md','Independent receiver review and selective formal kernels')

def coord(slug,values,labels,target,kind,coefficient,guard):
    return [slug,values,labels,target,kind,{'coefficient':coefficient,'scope':guard}]
COORDS=[
 coord('native-block-lengths',[2,4,6],['point','surface curve','fourfold surface'],'geometry','NativeProducerArity','Z','Coordinate block sizes, not homology degrees'),
 coord('even-octic-hodge',[7,175,5881,219871,8710537,358198369,15120204295,650725327231],['N2','N4','N6','N8','N10','N12','N14','N16'],'geometry','PrimitiveRationalHodgeDimension','Q','Exact bounded ranks; all-dimensional geometric generation is a separate written theorem'),
 coord('active-probe-bound',[1,2,4,7,11,16,22,29],['m1','m2','m3','m4','m5','m6','m7','m8'],'metric','FiniteProbeBudget','Z','Worst-case binomial(m,2)+1, not observed minimal complexity'),
 coord('forced-collision',[1,2],['failed epsilon','successful epsilon'],'metric','AddressedProbeHistory','Q','a=(2,3), codes=(1,2); first poles coincide'),
 coord('recovered-passive-pair',[[-1,0,1],['-5/7','-3/7','8/7']],{'rows':['first','second'],'columns':['p1','p2','p3']},'circulation','SeparatedMetricFibres','Q','Height1/2 triples; active labels(1,2,3), passive responses equal'),
 coord('prefix-certificate',[1,2,3],['first inverse','middle inverse','last inverse'],'solid','DenominatorOccurrenceProfile','Z','Degree3 native word; occurrences retained, not a numerical invariant of all words'),
 coord('literal-services',[137,143,54],['rules','interfaces','catalogue objects'],'native','OperationalCensus','Z','Literal supplied instances, not historical record bindings')]

MAIN='''# Theory301 — main receiver-local integration

Second of four authorized campaigns. Freeze evidence, not ontology;
automatic_promotions=0. Independent advisory proofs are reviewed here, not
promoted by agreement or source proximity.

The active metric theorem changes the native observer by addressed positive
hidden masses while preserving geometry/stiffness. Complete simple-pole data
recover masses, addresses, heights and horizontal positions; rebuilding D is
an essential realization check. A finite binomial(m,2)+1 probe family always
contains a separated response. The old passive ambiguity remains true. This
is a finite known-incidence inverse, not a noisy or unknown-incidence theorem.
Independent review caught comparison of normalized matrices with original
literal lists in the executable inverse; retained normalized pairs and a
literal-packet regression repair it. The reviewer also supplied an exact
prime-code sharpness family for arbitrary ordered probe lists, not an
adaptive minimax theorem.

The Fermat lane supplies actual low-dimensional complete intersections and
disjoint-variable block producers. The all-unit octic character criterion
gives a uniform even-dimensional compiler. Source authority permits singular
cycle complete intersections in a smooth ambient hypersurface under its exact
ideal/regularity hypotheses; those native hypotheses are checked, not assumed
from a formal product. Rational projectors retain short orbit sizes. This is
a constructive uniform realization of a known Fermat case, not a new proof of
general Hodge, integral algebraicity or a relative cycle on arbitrary fibres.

The algebra lane replaces terminal-only coefficient localization by all-prefix
denominators. Its relative tensor presentation precedes the independent-native
receiver injectivity argument. Middle coefficient inverses genuinely require
this enlargement. Restricted K coefficients form a native graded construction;
no commutative filtered K section, full right-H closure, whole-algebra PBW or
solid realization is inferred. Integral raw-staircase comparison remains open.

Three strict literal interfaces and ten guarded mechanism charts expose these
constructions. Six questions searched predecessor data at fixed cap3 per arm;
36 exact source contacts retain old mechanisms, missing targets and irrelevant
matches without autonomous discovery credit. No historical record is bound to
a constructor port. Four Lean algebra kernels formalize useful mass/pole
identities, not the geometric or native-field proofs.

Fresh blind four-client work preceded read-only corpus intake. All15 broad
benchmark gates remain open. No AC trigger or panel replay. Three conservative
post-outcome origin groups are exported; independent holdouts and learned gain
remain absent, so training is intentionally disabled.
'''
SEARCH='''# Theory301 search — changed observers and compositional producers

The reviewed services active-triangle-response-inverse,
finite-active-triangle-probes and fermat-octic-block-producer accept bounded
literal inputs only. The first genuinely reconstructs from complete response
data. The second simulates probes from supplied geometry and is labelled so.
The third returns a native algebraic recipe, not numerical periods. Native
rules/interfaces/catalogue counts137/143/54 describe that supplied boundary.

Six frozen manual questions were queried against Theory300 data, cap3 in both
metadata and reviewed-role arms. The contact audit distinguishes useful known
coefficient/graded mechanisms, explicit residual guards and unrelated lexical
neighbors. It supplies no autonomous new theorem or source-record binding.
Ten multi-input charts test active access, constant-block realization, octic
seed hypotheses and prefix coefficients; conditional filtered section plans
do not discharge the missing section. Exact three-probe feedback and hostile
rejection stay separate from ranking-yield claims or learned confidence.
'''

def build():
    install('theory301-publication-spec.json',json_data({'components':COMPONENTS,'schemas':SCHEMAS,'works':WORKS,'coordinates':COORDS}))
    texts={'theory301-main-integration.md':MAIN,'theory301-search.md':SEARCH,
      'theory301-conditioned-halo.md':'# Theory301 conditioned halo\n\nAll15 v31 general gates remain open. Uniform even-dimensional Fermat8 cycle production advances a known scoped Hodge family, not arbitrary projective varieties. Restricted native graded tensor products advance coefficients, not solid realization. Active finite metric probes do not supply a discrete-Lie ambient extension or categorical Kahler nonlinear moment correspondence. Fresh blind packet and corpus are retained separately.\n',
      'theory301-policy.md':'# Theory301 trajectory-policy readiness\n\nThree post-outcome origin groups: Hodge, metric, native. Companion receipts are not independent samples; effective sample size unknown. No temporal/whole-lineage holdout or equal-checker learned benefit has been established. Training/RL remain disabled, no weights written. Three native probe events and ten guarded charts preserve deterministic useful/hostile feedback without truth by ranking confidence.\n',
      'theory301-ac.md':'# Theory301 AC no-change\n\nNo permitted native move expansion follows from active metric probes, block cycles or graded tensor products. No panel replay. Reopen on an actual legal-move construction; no nonreachability assertion.\n'}
    for p,t in texts.items():install(p,t.encode())
    print('PASS specification',len(WORKS),'works',len(SCHEMAS),'schemas')

if __name__=='__main__':build()
