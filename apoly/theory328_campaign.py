"""Main-owned scope inventory; work addresses are not independent theorem counts."""
from theory257_adjudication import install,json_data

COMPONENTS=[
 ('compiler','Actual ideal-cycle compiler with full Fermat comparison','theory328-compiler.md','theory328-compiler-evidence.json',['poly','factorization','Work2','Hodge','fold','object-per-dimension'],'Scoped rational completeness on split quadric and Fermat cubic; arbitrary Hodge membership/comparison, span-growing general producers and native singular bounding chains remain missing.'),
 ('incident','Exact minimum native incident segment theorem','theory328-incident.md','theory328-incident-evidence.json',['tropical','poly','object-per-dimension','Work2'],'Fixed nonzero beta two-endpoint family only; multi-endpoint optimal networks, generic real equality and efficient general synthesis remain open.'),
 ('marked','Codimension-two isogeny graph and oriented phase-fibre fold','theory328-marked.md','theory328-marked-evidence.json',['Hodge','fold','tropical','factorization','object-per-dimension'],'Actual graph and full marked class; no arbitrary tropical lift, nondivisor claim or general nearby-cycle realization.'),
 ('Hodge','Ambient fixed-cut Abel-strip membrane and raw functional','theory328-hodge.md','theory328-hodge-data.json',['Hodge','Work2','factorization','categorical-kahler'],'Actual geometric recipe modulo periods; executable cap coordinates/chain, Asakura gauge and Tate normalization, regular jets/bounds and global Gauss-Manin primitive remain.'),
 ('relative','Native anchored all-arity Cech action and strict-producer separators','theory328-hodge.md','theory328-hodge-data.json',['Work2','object-per-dimension','fold','categorical-kahler'],'J-relative native bar action supplied; identity-prefix repair, enhanced singular integration and global categorical theorem remain missing. Inherited W obstruction unchanged.'),
 ('rdic','Nearzero actual mixed-cluster Green response','theory328-spectral.md','theory328-spectral-evidence-v2.json',['RDIC','spectral','metrics'],'Positive linear gap for nonzero coupling and actual reduced Green bound; no positive zero floor or K3/KE operator identification.'),
 ('specialization','Nonabelian deck-equivariant trace-log receiver','theory328-trace.md','theory328-trace-evidence.json',['discrete-lie','RDIC','spectral','factorization','fold'],'Actual S3 times Cn graph product and all-n shifted-circle log limit; arbitrary groups, general determinant class, L2 torsion, building globalization remain.'),
 ('artin','Native infinite-skyscraper completion and Koszul masking','theory328-artin.md','theory328-artin-evidence.json',['condensed-perfectoid','Hodge','factorization','object-per-dimension'],'Ordinary nonperfect x-adic receiver differs from Theory271 solid theorem; native complex-topological skyscraper supplied, general perfectoid/etale site comparison remains.'),
 ('wave41','Infinity reconstruction, central inertia repair and actual metric current','theory328-geometric.md','theory328-geometric-evidence.json',['toric','fold','factorization','metrics','RDIC','discrete-lie'],'Simple infinity charts and nonsplit coarse twist/End supplied; repeated infinity omitted in unchanged source, generic global monodromy and Ricci-flat/GH metric remain.'),
 ('corpus','Post-blind exact corpus intake and orthogonal reopening','theory328-corpus.md','theory328-corpus.json',['literature','historical-reopening'],'Read-only pinned selected mechanisms, not wholesale paper approval or mirror administration.'),
 ('search','Nine supplied constructors and residual-directed feedback','theory328-search.md','theory328-native-probes.json',['search','meta-grammar','automata'],'Prospective questions and post-proof exact constructors; no generic record bindings, autonomous first-origin proof, measured learned ranking gain.'),
 ('halo','Four fresh blind and conditioned benchmark sentinels','theory328-conditioned-halo.md','theory328-conditioned-halo.json',['benchmarks'],'All15 broad hard gates stay open; scoped native gains do not imply benchmark closure.'),
 ('policy','Canonical grouped trajectories and closed training gate','theory328-policy.md','theory328-policy.json',['trajectory','search'],'Exact deterministic evaluation only; no trained temporal/whole-lineage holdout gain, weights or RL.')]


def schemas():
    from theory328_interfaces import SPECS
    slugs=['compiler','compiler','incident','marked','rdic','specialization','artin','relative','wave41']
    rows=[(n,[i],o,s,['strict supplied literal; internal source/native/obstruction flags are authoritative'])
          for (n,i,o,_),s in zip(SPECS,slugs)]
    rows += [
      ('CompleteProducerSpan',['ActualAlgebraicCycleIdeals','CompleteClassComparison','CertifiedRationalHodgeTarget'],'SignedRationalCycleRepresentative','compiler',['full comparison and surjective producer span; no numerical Hodge recognition or universal degree bound']),
      ('FermatPlaneFullComparison',['SmoothFermatCubic','405ActualPlaneIdeals','GeometricIntersectionFormula','SmoothCubicH22Bound'],'Complete21DimensionalRationalHodgeSpan','compiler',['source Hodge bound separated from exact Gram; no integral saturation or triangulated bounding chain']),
      ('PrimitiveSignedSection',['ActualPlane','ProperFactorizedLinearSection'],'PrimitiveCodimensionTwoSignedCycle','compiler',['retain component multiplicities and negative coefficients']),
      ('FixedBetaMinimumSegments',['NonzeroMultivector','IndependentFiniteRealBasis','ZeroFirstMomentTwoEndpoints'],'ExactTensorRankSegmentMinimum','incident',['arbitrary legal edge labels allowed; rational directions; beta zero excluded; not multi-endpoint optimality']),
      ('MarkedIsogenyGraph',['PositiveMarkedRiemannMatrix','ActualCommutingIsogeny'],'FullPlueckerAlgebraicGraphClass','marked',['full exterior homology marking and orientation retained']),
      ('OrientedPhaseFibreIntegration',['ActualGraphTorusBundle','OrientedNormalizedTwoTorusFibre'],'DegreeShiftedTropicalGraphClass','marked',['homology degree minus2; ordinary degree-preserving pushforward remains zero']),
      ('AbelStripMembrane',['ActualFixedKummerCut','MarkedAbelLiftPeriods','RationalExceptionalCaps'],'AmbientRelativeMembraneRecipe','Hodge',['actual geometric recipe not executable cap receipt; integral-period and regular normalization debts retained']),
      ('AnchoredNativeBarTransfer',['NativeLaurentCechCoalgebraSDR','NormalizedFiniteSuffixAction'],'JRelativeAllArityNativeAction','relative',['anchor J=IP not identity; singular integration higher corrections still required']),
      ('StrictSingularIntegrationSeparator',['ActualIntervalForms','OrderedAWCup'],'NativeMultiplicativityDefect','relative',['integral tdt=1/2 versus0 or1; not obstruction to A-infinity comparison']),
      ('NearZeroGreenScale',['ActualGroundOverlap','SchurExteriorRemainder','NonzeroCoupling'],'LinearGapAndReducedGreenBound','rdic',['norm L2 actual domain; blowup inverse proportional1/abs coupling; no K3 identification']),
      ('NonabelianShiftedCircleLog',['S3RoseCoverProductComplex','LeftDeckAction','PositiveCircleHolonomy'],'EquivariantAllDegreeTraceLogLimit','specialization',['all-n proof vs n<=6 computational cap; reduced critical kernel; no arbitrary-group theorem']),
      ('InfiniteSkyscraperCompletion',['MarkedCyclicEllipticCover','CountableCoefficientSkyscraper','TraceVariance'],'NativeRestrictedProductCompletion','artin',['outside constructible/perfect source class; ordinary x-adic ring distinct from solid receiver']),
      ('KoszulMasksCompletionDefect',['RestrictedProductDirectSumDefect','XInvertibility'],'VanishingKoszulObserverWithNonzeroCoefficientDefect','artin',['observer quasi-isomorphism does not prove coefficient-level tensor/limit exchange']),
      ('ProjectiveInfinityInverse',['MarkedReciprocalQuarticRoot','NonzeroDerivativeMark'],'ActualSameSourceInfinityReconstruction','wave41',['double infinity cannot be repaired without changing affine source']),
      ('CentralInertiaCancellation',['WeightedPlaneTangentCocycle','OminusOneCharacter'],'NonsplitCoarseBundleAndSplitEndAzumaya','wave41',['full inertia; Chern coefficients versus degrees; split Azumaya does not mean vector bundle split']),
      ('PatchedKummerMetricGreen',['ExplicitA1HermitianResolutionMetric','EvenCurrentFlatSupport','GeometricMeanNormalization'],'ActualGeometricGreenPotentialAndBounds','wave41',['metric constructed but not claimed Kahler/Ricci-flat; no global circle gap substitution'])]
    return rows


WORKS=[]
for slug,titles in [
 ('compiler',['Actual polynomial ideal producer grammar','Full405-plane geometric incidence Gram','Complete rational cubic Hodge comparison','Signed primitive target reconstruction and hostile panels']),
 ('incident',['Fixed-beta tensor-rank minimum theorem','Native Steiner contraction certificate','Nondecomposable and complete-moment guards']),
 ('marked',['Actual codimension-two isogeny graph','Oriented phase-fibre degree-changing fold']),
 ('Hodge',['Actual product-Abel cut lift','Ambient ruled strip and exceptional caps','Raw iterated-elliptic regulator functional']),
 ('relative',['Native all-arity anchored Cech transfer','Actual unary wedge homotopy','Strict singular and compact-support separators']),
 ('rdic',['Linear nearzero avoided-crossing certificate','Individual Green versus cluster response']),
 ('specialization',['Actual nonabelian cellular cover','All-degree trace spectral shift packets','Critical reduced kernel and all-n log control']),
 ('artin',['Native countable-skyscraper fibre trace','Nonperfect restricted-product completion','Koszul observer masking of nonzero coefficient defect']),
 ('wave41',['Actual reciprocal infinity chart','Central-character coarse descent and End algebra','Smooth Kummer current in constructed geometric norms']),
 ('corpus',['Read-only primary sources and orthogonal reopening']),
 ('search',['Prospective declarations and corrected source contacts','Nine exact constructors and recursive feedback']),
 ('halo',['Four-client blind and conditioned sentinel']),
 ('policy',['Origin-grouped policy export without unapproved training']),
 ('main',['Independent full-argument review and selective Lean','Integrated frontier synthesis and successor'])]:
    path='theory328-main-integration.md' if slug=='main' else next(c[2] for c in COMPONENTS if c[0]==slug)
    WORKS.extend((t,path) for t in titles)


def c(slug,values,labels,target,kind,coefficient,scope):
    return (slug,values,labels,target,kind,{'coefficient':coefficient,'scope':scope})


def coordinates():
    from theory328_compiler import comparison,gram
    from theory328_marked import receive_packet,fixture
    basis,_,det,_=comparison();marked=receive_packet(fixture())
    return [
      c('Fermat-span',[405,21,20,23],['plane producers','fullH22','primitiveH22','BettiH4'],'compiler','ProducerSpanDimension','Q','smooth specified Fermat cubic; full comparison not generic hypersurface'),
      c('Fermat-basis-Gram',[[gram()[i][j] for j in basis] for i in basis],{'rows':['P'+str(i) for i in basis],'columns':['P'+str(i) for i in basis]},'compiler','FullMarkedIntersectionGram','Q','actual plane classes; selected determinant'+str(det)),
      c('Fermat-primitive',[0,24],['degreeagainst_h2','square'],'compiler','PrimitiveCycleIntersection','Z','literal2P0−P1−P2'),
      c('quadric-profile',[2,1,1,2],['fullmiddle','divisorproducts','primitive','integralsublatticeindex'],'compiler','CoefficientResolvedClassProfile','Q','splitquadric cellular fullcomparison; rational primitive projector'),
      c('minimum-fixed-beta',[3,3],['offsettensor_rank','minimumsegments'],'incident','NativeFillingComplexity','Q','U5,beta012,offset1sqrt2sqrt3'),
      c('graph-H4',[v for _,v in marked['full_marked_H4_Pluecker_class']],['rows'+','.join(map(str,i)) for i,_ in marked['full_marked_H4_Pluecker_class']],'marked','FullMarkedPlueckerClass','Z','complexorientation interleaved,actualgraphM'),
      c('graph-tropical-H2',[v for _,v in marked['tropical_H2_Pluecker_class']],['rows'+','.join(map(str,i)) for i,_ in marked['tropical_H2_Pluecker_class']],'marked','FullMarkedPlueckerClass','Z','tropicalperiodbasis and orientedphasefibre'),
      c('graph-fold-degrees',[4,2,2,0],['sourceordinarydegree','tropicaldegree','fibredimension','ordinaryH4pushforward'],'marked','RelativeDegreeFoldProfile','Z','Gysin degree−2; not barehomologypushforward'),
      c('strict-singular-defect',['1/2','0','1'],['integral_fomega','AW_initial','AW_final'],'relative','NativeProductComparisonDefect','Q','actual f=t,omega=dt on orientedinterval'),
      c('S3-vertex-spectrum',[0,3,4,7],['trivial','standardlow','sign','standardhigh'],'specialization','TraceSpectralEigenvalues','Q','regularS3 rose0Laplacian'),
      c('S3-degree-weights',[[1,2,1,2],[8,4,2,4],[7,2,1,2]],{'rows':['degree0','degree1','degree2'],'columns':['lambda0','lambda3','lambda4','lambda7']},'specialization','DegreeResolvedTraceMultiplicity','Z','S3×Cn shiftedcircle product'),
      c('stack-coarse-Chern',[[2,1,2],[3,1,1]],{'rows':['k2','k3'],'columns':['c1square_Edegree','c2_Edegree','c2_Enddegree']},'wave41','CoefficientNormalizedCoarseChern','Q','E=T(−1),End(T),integral_h²=1/k'),
      c('infinity-sheet-profile',[6,2,8],['finitepoints','simpleinfinitymarks','squarefreecubicmarkedpoints'],'wave41','MarkedProjectiveRootProfile','Z','generic squarefreecubic; notentireaffinesourcecensus'),
      c('geometric-Green-bounds',['1/3','1','48'],['meanzerosup','gradientats1','currentdifferenceats1'],'wave41','ConstructedMetricResponseBound','R','widths1/8,1/16; actual patchedHermitianmetric not Ricciflat')]


if __name__=='__main__':
    rows=coordinates()
    install('theory328-publication-spec.json',json_data({'title':'Geometric cycle compilation and native global transport',
       'components':COMPONENTS,'schemas':schemas(),'works':WORKS,'coordinates':rows}))
    print('inventory',len(WORKS),len(schemas()),len(rows))
