"""Main publication specification: mathematical states, not work-count claims."""
from theory257_adjudication import install,json_data

COMPONENTS=[
 ('geometry','Fermat octic rational Hodge cycle generation','theory300-hodge.md','theory300-hodge.json',['poly','factorization','classical-Hodge'],'Specific Fermat fibre only; no general/all-family Hodge theorem, integral halves or numerical divisor basis'),
 ('metric','Complete singular marked-ruler fibres','theory300-metric.md','theory300-metric.json',['metric','Work2','RDIC'],'Positive radii and exact rank-one chart; no global polynomial constructibility theorem'),
 ('circulation','Multi-apex spectral response and exact metric fibres','theory300-metric.md','theory300-metric.json',['spectral','fold','poly','object-per-dimension'],'Three equal-height apices retain positive-dimensional ambiguity; unknown incidence not recovered'),
 ('work2','Native boundary correction and raw-product obstruction','theory300-native.md','theory300-native.json',['Work2','poly','integral-products'],'Need coherent moving comparison beyond boundary-preserving second-factor replacement'),
 ('solid','All-degree native free words and restricted coefficient closure','theory300-native.md','theory300-native.json',['factorization','FilteredSPC','condensed-perfectoid'],'Whole associated graded spanning, full right-H closure and localized middle products remain unpaid'),
 ('native','Three bounded literal metric and producer-route services','theory300-search.md','theory300-native-probes-v2.json',['search','metric','classical-Hodge'],'Fermat recipe is not numerical cycle coordinates; no atlas-record-to-port binding'),
 ('search','Mechanism probes and guarded proof-shape search','theory300-search.md','theory300-search-reviewed.json',['reflective','multiscale','abductive','grammar'],'Source contacts and conditional plans are not automatic constructions'),
 ('halo','Blind four-client and conditioned benchmark halo','theory300-conditioned-halo.md','theory300-conditioned-halo.json',['benchmark-halo'],'All15 broad benchmark obligations remain open'),
 ('AC','No native AC move trigger','theory300-ac.md','theory300-ac.json',['AC','Work2'],'No legal move expansion from metric or cubical comparisons')]

SCHEMAS=[
 ('SingularMarkedRulerExact',['SingularMarkedRulerInput'],'SingularMarkedRulerCertificate','native',['bounded rational coefficients, positive radii, q=0; zero/one/two lifts distinguished']),
 ('MultiApexResponseExact',['MultiApexResponseInput'],'MultiApexResponseCertificate','native',['one to eight positive-height triangles on addressed unit base; not planar surface assertion']),
 ('FermatOcticProducerRoute',['FermatOcticCharacterInput'],'FermatOcticProducerRoute','native',['specific Fermat fibre, full unit-orbit rational Hodge test; recipe not numerical cycle basis']),
 ('SignedSymmetryCycleTransport',['NativeCycleProducer','SignedFermatAutomorphism','RationalOrbitProjector'],'TransportedCycleProducer','geometry',['actual graph pullback and inverse; coefficients rational, field of definition separate']),
 ('FermatOppositePairGeneration',['ExceptionalCentreDivisorProducer','FifteenSignedPermutationRoutes'],'OppositePairHodgeCycleReceiver','geometry',['commuting rational projectors; overlap decomposition retained']),
 ('FermatExceptionalCIGeneration',['NativeABCDCompleteIntersections','FortyFiveSignedRoutes'],'PairFreeHodgeCycleReceiver','geometry',['actual cycles, full orbit coverage and inherited Gram comparison']),
 ('SingularNativeCircleLift',['RankOnePartialIsometry','ConsistentIncidenceVector','UnitSphereDefect'],'NativeCircleFibre','metric',['positive/zero/negative defect distinguishes two/one/no real lifts']),
 ('MultiApexResponseFibre',['AddressedFullResponse','KnownIndependentTriangleModel'],'MetricMomentFibre','circulation',['pole multiplicities and first two moments retained; m>=3 ambiguity not discarded']),
 ('BoundaryCorrectionNotComparison',['NativeIntegralCorrection','EqualBoundaryCertificate'],'ClosedDifferenceOnly','work2',['homotopy and staircase admissibility require additional data']),
 ('RawProductBoundaryObstruction',['FixedGraphC','NonzeroEtaBoundaryCoefficient'],'RawStaircaseNonadmissibility','work2',['collected integral components; only this raw adapter, not all moving comparisons']),
 ('IndependentNativeWordLayers',['NativeIndependentAutomorphisms','WholeIdealStepBound'],'AllDegreeFreeWordSubmodule','solid',['infinite base field and actual coefficient embeddings; not whole-algebra PBW']),
 ('LayerwiseRightKClosure',['FreeWordSubmodule','ActualRightKAction'],'LocalizedWordLayer','solid',['specified multiplicative set; arbitrary right-H and cross-layer denominators unpaid'])]

WORKS=[]
def works(path,*titles):WORKS.extend((t,path) for t in titles)
works('theory300-hodge.md','Actual signed-coordinate automorphisms','Opposite-pair native cycle routing','Commuting overlap projector decomposition','All-unit rational Hodge multiplicity criterion','Pair-free exceptional multiset classification','Forty-five actual CI orbit routes','Full Fermat-fibre rational cycle generation','Imprimitive orbit stabilizer correction')
works('theory300-metric.md','Singular incidence partial-isometry theorem','Complete zero one two native lift classification','Multi-apex native energy response','Pole multiplicity and moment reconstruction','Exact response-fibre classification','Nonisometric full-response collision')
works('theory300-native.md','Literal integral boundary correction','Cancellation-safe raw staircase obstruction','Independent native automorphism receivers','All-degree native word-layer injection','Free associative subalgebra and filtration','Equal-shift receiver blind spot','Right coefficient parity and layerwise localization')
works('theory300-search.md','Three bounded literal constructor interfaces','Guarded multi-input mechanism charts and source triage')
works('theory300-corpus.md','Read-only Fermat and integral-moving source corrections')
works('theory300-conditioned-halo.md','Fresh blind and conditioned four-client halo')
works('theory300-policy.md','Grouped verifier-constrained trajectory readiness')
works('theory300-main-integration.md','Independent review and selective Lean integration')

def coord(slug,values,labels,target,kind,coefficient,guard):
 return [slug,values,labels,target,kind,{'coefficient':coefficient,'scope':guard}]
COORDS=[
 coord('fermat-hodge',[5881,5882,5701,180],['primitive rational Hodge','full rational Hodge','opposite-pair','pair-free'],'geometry','RationalHodgeDimension','Q','Specific signed Fermat octic at(0,0); all classes have actual rational algebraic representatives'),
 coord('fermat-orbits',[1,70,1435],['size1','size2','size4'],'geometry','GaloisOrbitProfile','Q','Distinct unit orbits, not uniform phi(8) multiplicity'),
 coord('fermat-new-coverage',[1672,4504],['newly covered Fermat Hodge dimensions','inherited all-fibre complementary projector rank'],'geometry','GuardedReceiverProfile','Q','Different quantities; no all-fibre discharge'),
 coord('singular-native-fibres',[2,0,1,1],['two','outside','tangent','zero-row tangent'],'metric','NativeFibreCardinality','R','Four exact positive-circle examples in argument'),
 coord('response-residue',[[5,-2],[-2,2]],['left','right'],'circulation','AddressedPoleResidue','Q','Three apices at height1/2 and positions(-1,0,1); unsigned residue'),
 coord('response-moments',[3,0,2,1],['multiplicity','sum','square sum','ordered fibre dimension'],'circulation','SpectralMomentFibre','Q','Known equal-height three-apex model; not unique metric'),
 coord('boundary-correction',[1,-1,1],['[2]','[-2]','[-1]'],'work2','IntegralBoundaryVector','Z','dD, D=(t,(t+2)/(t+1)); not a homotopy'),
 coord('staircase-control',[151,0,1],['patterns','C times Cprime failures','C times D failures'],'work2','AdmissibilityCensus','Z','Exact algebraic face dimensions, not sampled points'),
 coord('word-layer-family',[1,3,9,27],['empty word','length1 exponents0..2','length2','length3'],'solid','BoundedWordCensus','F','Companion only; all-degree theorem proved by independent parameters'),
 coord('literal-services',[134,140,54],['rules','interfaces','catalogue objects'],'native','OperationalCensus','Z','Supplied literal interfaces; not all-atlas composability')]

MAIN='''# Theory300 — main receiver-local integration

First of four authorized campaigns. Freeze evidence, not ontology;
automatic_promotions=0. Agent packets and search output are advisory until
the mathematical decisions here. All proofs retain their named inherited premises.

The signed-coordinate permutation construction, opposite-pair exceptional
divisor receiver and actual ABCD complete intersections together generate
EVERY rational degree-four Hodge class on the specific Fermat octic fourfold.
The full rank is5882, primitive5881. This is a constructive atlas realization
of a classical known Fermat case, not a first proof, all-fibre theorem, or
general Hodge solution. The 1672 formerly unpaid rational Hodge dimensions at
that point are now covered; the inherited all-fibre rank4504 complement is
still a projector obligation, not a rational Hodge rank. Integral halves,
numerical divisor coordinates and absolute graph normalization remain unpaid.
The source's erroneous free-Galois-orbit dimension shortcut is not imported:
actual orbit sizes1,2,4 and rational graph projectors are retained.

The metric lane closes the native singular q=0 chart completely by rank-one
partial isometry and unit-sphere intersection. It also classifies the FULL
response fibre within the addressed independent-triangle model. Multiplicity
and first two moments are recoverable, but three equal heights leave a
positive-dimensional geometry fibre. An exact nonisometric pair has identical
whole rational response. The independent review found structural radical-key
equality could split a genuine pole; exact radical normalization/equality and
explicit undecidable rejection repair this implementation issue. No unknown
incidence inverse theorem or planar-manifold assertion is admitted.

The native integral correction has exactly the requested boundary, yet its
raw staircase product fails. The stronger support proof shows no second-factor
boundary-preserving replacement can fix this particular raw adapter. This
does not prohibit a coherent moved comparison. Independently varying actual
field automorphisms exposes ALL native word layers, a free associative
F-subalgebra, and exact layerwise right-K localizations. Equal-shift receivers
miss a genuinely nonzero second-layer word. Whole gr_I spanning, right-H
closure, localized middle multiplication and solid realization are not inferred.

Three literal services perform singular reconstruction, multi-apex response,
and Fermat producer routing. The last returns a proved recipe, not a numerical
cycle basis. Six pre-retrieval mechanism questions produce source contacts,
not automatic bindings. Guarded sketches keep unavailable producers explicit.
Four Lean kernels formalize local algebra, not the geometric Hodge argument.
Fresh blind four-client work preceded read-only corpus intake. All15 general
benchmark gates remain open. AC and unchanged analytic clients receive compact
no-change records. Three grouped post-outcome trajectory families are exported;
holdouts/gain unavailable, training stays off. No historical trust replay.
'''

SEARCH='''# Theory300 search — native mechanisms and preserved residuals

Six manually motivated questions were frozen before retrieval against Theory299,
with cap3 each for metadata and reviewed-role arms. Exact source-address triage
retains contacts and lexical collisions without crediting autonomous discovery.
Three new reviewed literal services are now callable: singular-marked-ruler-exact,
multi-apex-response-exact, fermat-octic-producer-route. They take bounded rational
native data, reject hostile receiver/coefficient casts, and require the existing
independent goal/reviewer/checker-budget boundary for execution. No source record
is a port binding. Fermat routing produces a construction recipe only.

The existing regular marked-ruler service retains its old q!=0 contract; the
new singular service is separate, preserving historical evidence. Multi-apex
response reports its unresolved moment fibre rather than hiding it in a score.
Guarded multi-input sketches distinguish a Fermat-cycle recipe from all-fibre
cycles, full response from unique metric, equal boundary from homotopy, and
free word submodule from full PBW. Their positive plans remain conditional on
actual inputs. Counts134/140/54 are native rules/interfaces/catalogue objects,
not a claim that the whole atlas is executable. Reviewed metadata/coordinates
route to the new append-only manifests; old search protocols remain available.
'''

def build():
 install('theory300-publication-spec.json',json_data({'components':COMPONENTS,'schemas':SCHEMAS,'works':WORKS,'coordinates':COORDS}))
 for path,text in [('theory300-main-integration.md',MAIN),('theory300-search.md',SEARCH),
  ('theory300-conditioned-halo.md','''# Theory300 conditioned halo

Fresh blind four-client packet precedes corpus. The specific Fermat receiver
now has full rational Hodge cycle generation, but the broad benchmark remains
open. The native free word layers strengthen algebraic coefficients without a
solid comparison. Metric response fibres provide a finite spectral tool but
no discrete-Lie ambient extension. Categorical Kahler has no new moment-map
proof this campaign. All15 broad v31 AST obligations remain unchanged-open.
'''),('theory300-policy.md','''# Theory300 trajectory-policy evaluation

Export three post-outcome curated origin groups: Hodge, metric, native algebra/
integral products. Companion records are not independent samples. Effective
sample size unknown; no temporal/whole-lineage holdouts, measured learned
abstention or equal-checker gain. Training and RL remain disabled, no weights
written. Exact three-service/hostile events and partial sketches are reusable
deterministic feedback, never proof by policy confidence.
'''),('theory300-ac.md','''# Theory300 AC no-change

No native permitted Andrews-Curtis move expansion follows from the metric
response or cubical products. No panel replay; reopen on a genuine legal-move
mechanism. This is no nonreachability claim.
''')]: install(path,text.encode())
 print('PASS specification',len(WORKS),'works',len(SCHEMAS),'schemas')

if __name__=='__main__':build()
