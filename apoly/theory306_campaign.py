"""Main-owned scope, typed schemas, coordinates and fine-grained works."""
from theory257_adjudication import install,json_data
from theory306_interfaces import SPECS
COMPONENTS=[]
def comp(slug,title,lines,debt,path=None):
    p=path or slug;COMPONENTS.append((slug,title,f'theory306-{p}.md',f'theory306-{p}.json',lines,debt))
comp('lattice','Native integral S4 action and norm-aware radical fold',['poly','fold','factorization','classical-Hodge'],'No full coset minima, saturation or NS generation','integral')
comp('family','Eight actual sixfold components and primitive intersection lattice',['poly','classical-Hodge','object-per-dimension'],'No full older-library membership or ambient saturation')
comp('Prym','All-A1 nodal good-Prym boundary certificate',['classical-Hodge','categorical-kahler','fold'],'Deep Chow consequence source-scoped; rational descent and octic correspondence unprovided','prym')
comp('metric','Shared native noisy spectral witness',['spectral','metric','Work2'],'Bounded rational search is not complete real feasibility')
comp('refinement','Minimal observed pencil and composed spectral sidecars',['spectral','fold','associahedron','Work2'],'Dense observed realization is not integral/cellular reduction; hidden modes retained')
comp('native','Separate-univariate rational native parser',['factorization','FilteredSPC','condensed-perfectoid'],'No mixed inverses, arbitrary coefficients, all-A section or solid realization')
comp('ordered','Corrected Heisenberg swap and second independent Massey class',['discrete-lie','ETP','higher-operations'],'No strict full DGA or holomorphic comparison')
comp('deformation','Marked-ruler variation constraint relation complex',['poly','object-per-dimension','Work2','metric'],'Supplied relation, not complete cotangent resolution or all-order integration')
comp('eml','Actual938-gate EML metric jets',['EML','fold','metric'],'No root oracle, numerical stability or efficient arbitrary-point evaluation')
comp('construction','Explicit permitted-operation singular lift',['Work2','poly','metric'],'Arithmetic/square-root model; not physical motion or global constructibility')
comp('module','Actual finite von Neumann deformation module',['RDIC','object-per-dimension','spectral'],'Linearized coefficient extension, not nonlinear matrix geometry or infinite analytic limit')
comp('search','Residual-guided contacts and seven literal receivers',['reflection','automata','grammar'],'No autonomous new theorem, learned ranking gain or historical binding','search-reviewed')
comp('halo','Four blind and conditioned clients',['benchmark-halo'],'All15 standing obligations remain open','conditioned-halo')
comp('AC','No new legal AC move mechanism',['AC','Work2'],'No connectivity or nonreachability claim','ac')
# Search's human-readable proof is distinct from its contact receipt.
COMPONENTS[-3]=(*COMPONENTS[-3][:2],'theory306-search.md',COMPONENTS[-3][3],*COMPONENTS[-3][4:])
SERVICE_SLUGS=['deformation','module','construction','native','ordered','metric','refinement']
SCHEMAS=[(name,[ins],out,slug,['literal instance only; exact receiver-local checker']) for (name,ins,out,_),slug in zip(SPECS,SERVICE_SLUGS)]
SCHEMAS += [
 ('NativeS4',['ActualOcticCurveAddresses','IntegralCofactorDivisorRelation'],'NativeIntegralS4Isometry','lattice',['actual lattice preserved, not arbitrary finite-form symmetry']),
 ('NormSidecar',['FullPrimitiveGram','BinaryRadicalLift','NativeIntegralS4Isometry'],'NormAwareCosetFold','lattice',['all111 radical coordinates and integer carries retained']),
 ('ComponentExcess',['ActualSixfoldComponents','RegularEmbeddingProof','ExcessNormalBundle'],'ActualComponentIntersectionLattice','family',['geometric intersection proof, not degree equality']),
 ('NodeSmoothness',['TransverseNodeFamily','FixedFamilySheafDeformationAdapter'],'SmoothCompactifiedJacobianTotalSpace','Prym',['fixed family, not universal coarse-moduli claim']),
 ('PrymGoodness',['SmoothCompactifiedJacobianTotalSpace','ActualNormKernelAndInertia','WeilCharacterCohomology','NearbyMonodromyComparison'],'AllBaseGoodPrymReceiver','Prym',['specific A1 complex family; all five node sectors']),
 ('PrymChow',['AllBaseGoodPrymReceiver','SourceFourierChowTheorem'],'SourceScopedComplexRelativeChowProjectors','Prym',['complex coefficients, Todd/inertia; no octic binding']),
 ('WitnessDensity',['StrictNativeFeasibility','ContinuousRationalModel'],'EventualRationalWitnessEnumeration','metric',['strict margin and interior of box; no finite success guarantee']),
 ('MinimalPencil',['RationalSymmetricPencil','PositiveMetric','DeclaredDualObserver'],'MinimalObservedAndHiddenPencils','refinement',['Hankel lower bound; hidden spectrum not deleted']),
 ('ComposeMemory',['TwoActualChainRefinements','FirstDynamicResidual','SecondDynamicResidual'],'ComposedMetricSpectralMemory','refinement',['full staged Schur correction; inverses where defined']),
 ('RelationComplex',['NativePolynomialStop','SuppliedPolynomialRelation'],'VariationConstraintRelationComplex','deformation',['integer cochain degree separate from ambient and trace ranks']),
 ('QuadraticObstruction',['VariationConstraintRelationComplex','TangentDirection','SecondJet'],'SecondOrderNativeObstruction','deformation',['vanishing not all-order integrability']),
 ('MetricEML',['NativeMetricPolynomial','SafeRealEMLMacros','PositiveRightGateChecks'],'ExactEMLMetricJet','eml',['no root-selection constructor']),
 ('ModuleBaseChange',['VariationConstraintRelationComplex','ActualFiniteFactorProjection'],'TraceDimensionalDeformationComplex','module',['actual right-module maps; only linearized base change'])]
WORKS=[]
def works(path,*titles):WORKS.extend((t,'theory306-'+path+'.md') for t in titles)
works('integral','Native factor cofactor permutation action','Integral S4 matrices and Coxeter coherence','Lossless norm sidecar over111 radical coordinates','Binary carry and norm transport')
works('family','Regular embeddings of singular integral components','Actual excess bundle and pair intersection320','Self-intersection and four-component membership separator','Eight native components and scaled A7 dual primitive block')
works('prym','Transverse node fixed-family deformation','Whole norm kernel and exchanged-component gluing','Weil character central-fibre cohomology','Nearby monodromy and noncircular full supports','All-base good-family source application')
works('metric','Shared native noisy existence witness','Bounded rational witness synthesis and density guard')
works('refinement','Krylov and Hankel minimal observed realization','Actual K7 visible and hidden modes','Composed20-to3-to2 spectral memory')
works('native','Literal univariate polynomial inverses','Prefix divided differences and curvature','Independent finite native matrix reconstruction')
works('ordered','Corrected Heisenberg swap automorphism','Second ordered Massey class and full ambiguity','Swap and scaling higher comparison')
works('deformation','Actual variation constraint relation complex','Cokernel second-order no-lift witness','Presentation-compatible least-squares metric')
works('eml','Pure EML metric compilation','Primitive value gradient and Hessian comparison')
works('construction','Addressed rational square-root construction trace','Permitted-operation and physical-motion separation')
works('module','Actual projection module trace dimensions','Module-valued obstruction and right-linearity hostile')
works('search','Sixty frozen source contacts manually adjudicated','Seven literal constructor executions','Residual sketches and explicit missing producers')
works('conditioned-halo','Fresh blind sentinel and conditioned four-client review')
works('policy','Grouped post-outcome trajectory export and readiness gate')
works('main-integration','Independent review and four selective Lean kernels')
COORDS=[]
def coord(slug,values,labels,target,kind,coefficient,scope):
    COORDS.append([slug,values,labels,target,kind,{'coefficient':coefficient,'scope':scope}])
coord('S4',[175,24,123,12,111],['lattice rank','native group order','two torsion','quadratic quotient','radical'],'lattice','NativeSymmetryNormProfile','Z','not full isometry group or coset minima')
coord('component-pairing',[-1984,320,-1728],['self','distinct pair','Z minus quarter-sum square'],'family','IntegralIntersectionProfile','Z','actual Fermat octic sixfold threefold cycles')
coord('eight-component',[8,16,2304,288],['rank','index adjoining h cubed','negative weight scale','rank7 discriminant leading factor'],'family','NativeComponentLatticeProfile','Z','generated sublattice; not ambient saturation')
coord('Prym-central',[1,3,5,5,2],['H0','H1','H2','H3','H4'],'Prym','BettiVector','Z','whole nodal norm kernel, complex cohomology')
coord('Prym-trivial',[1,3,4,3,1],['H0','H1','H2','H3','H4'],'Prym','CharacterBettiVector','Z','trivial Gamma character equals nearby invariants')
coord('Prym-eta',[0,0,1,2,1],['H0','H1','H2','H3','H4'],'Prym','CharacterBettiVector','Z','one specified Weil character per nodal point')
coord('K7-visible',[1,19,10,10],['cycle visible','cycle hidden','facet visible','facet hidden'],'refinement','ObservedStateDimensions','Z','unfilled actual K7; depends on observer')
coord('ordered-pair',[[-1,0,0,0],[0,1,0,0]],{'rows':['R','S'],'columns':['XZ','YZ','XT','YT']},'ordered','OrderedIntegralPeriods','Z','full ambiguity AT BT retained')
coord('deformation',[1,1,0],['H0','H1','H2'],'deformation','GradedDimension','Z','specific native stop, cochain degrees not ambient dimension')
coord('obstruction',[4],['ell r'],'deformation','NativeObstructionPairing','Q','ell=(3,1,2,0), v=(0,1,1)')
coord('EML',[942,938],['DAG nodes','E gates'],'eml','PrimitiveGrammarSize','Z','three constraints, shared structural addresses')
coord('module',['1/2','1/2','0'],['H0','H1','H2'],'module','VonNeumannCohomologyDimension','Q','pM2 with rank1 p and normalized trace')
if __name__=='__main__':
    install('theory306-publication-spec-v2.json',json_data({'components':COMPONENTS,'schemas':SCHEMAS,'works':WORKS,'coordinates':COORDS,'erratum':'v1 AC path case corrected to lowercase ac; no mathematical change'}))
