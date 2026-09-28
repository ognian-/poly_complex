"""Main-owned publication specification; run only after reviewed integration."""
from theory257_adjudication import install,json_data
from theory312_interfaces import SPECS

COMPONENTS=[
 ('Hodge','Actual varying graph arithmetic and sharp Tate-surface survival','theory312-graph-arithmetic.md','theory312-graph-arithmetic.json',['Work2','Hodge','poly','factorization','fold'],'Explicit producers inside inherited6300; no decrease in4072 complement; non-Tate surface couplings and full branch-cycle descent still open.'),
 ('rank','Cross-rank law production and full-ambiguity ternary obstruction','theory312-rank-laws.md','theory312-rank-computational.json',['object-per-dimension','ETP','fold','associahedron','Work2'],'Generic higher Hom-complex obstruction solver and native strict geometric comparison remain open; classical EH/transfer not claimed new.'),
 ('Work2','Native geometric movement square and shared-boundary obstruction','theory312-geometric-work2.md','theory312-geometric-work2.json',['Work2','poly','object-per-dimension','higher-Chow'],'No repaired integral monoidal cubical-to-simplicial comparison; must change map or carry genuine boundary movement.'),
 ('metric','Nonsplit nested integral folds and associative discriminant reduction','theory312-integral-composition.md','theory312-integral-composition.json',['metrics','RDIC','fold','factorization','object-per-dimension'],'Actual coupled spectral or cellular realization needs its own ports and maps; abstract orders lose extension data.'),
 ('search','Five guarded constructive services and24 adjudicated source contacts','theory312-search.md','theory312-native-probes.json',['search','meta-grammar','automata'],'No autonomous theorem discovery or measured global ranking gain; source binding count remains0.'),
 ('halo','Blind and conditioned four-client benchmark and corpus intake','theory312-conditioned-halo.md','theory312-conditioned-halo.json',['benchmarks','literature'],'All15 broad hard gates remain open; scoped native constructions not general Hodge.'),
 ('policy','Grouped proof-to-execution trajectories and closed training gate','theory312-policy.md','theory312-policy.json',['search','trajectory'],'No independent temporal/whole-lineage learning holdouts; no training or RL.')]
SCHEMAS=[(name,[ins],out,slug,['literal checked receiver; no inferred atlas binding'])
         for (name,ins,out,_),slug in zip(SPECS,['Work2','rank','rank','Hodge','metric'])]
SCHEMAS += [
 ('MixedGraphIntersection',['ActualEllipticIsogenies','NamedOrigins','ProperIntersectionOrChowProduct'],'DegreeNormalizedMixedGraphPairing','Hodge',['D_phi=Gamma_phi-H-deg(phi)V; Koszul sign; actual isogeny required']),
 ('NativeTateGraphSurvival',['ActualVaryingIsogenyGraph','BothDegree16Channels','TateLineCharacterOrbit','NativeDegree64Transfer'],'NativeVaryingTateGraphCycle','Hodge',['diagonal or anti-diagonal named locus; both channels and K trace; no new uniform rank']),
 ('IdealKernelStrictDescent',['NormalizedDGAContraction','TwoSidedGradedProjectionKernelIdeal'],'AllHigherProductsVanish','rank',['projection multiplicative; chosen inclusion may not be; retain comparison components']),
 ('AffineTernaryObstruction',['MinimalTransferredDGA','FixedLinearComparison','FullLowerComponentAmbiguity','SeparatingCovector'],'NoStrictComparisonWithNamedLinearPart','rank',['all relevant f2 slots included; not arbitrary target replacements']),
 ('SharedBoundaryStaircaseObstruction',['TwoIntegralCodimensionOneTwoCubeChains','CommonNonfaceBoundaryPoint'],'RawStaircaseProductNonadmissible','Work2',['termwise irreducible support; overC; boundary-preserving movement of BOTH factors remains obstructed']),
 ('NestedDiscriminantReduction',['IntegralLatticeFlag','EmbeddedIsotropicSubgroupFlag'],'AssociativeDiscriminantReduction','metric',['embedded extension retained; bilinear Q/Z pairing; not direct sum from group orders'])]

WORKS=[]
def works(path,*titles): WORKS.extend((t,path) for t in titles)
works('theory312-graph-arithmetic.md','Degree-normalized graph divisor arithmetic','Actual principal relation for opposite graph correspondences','Explicit varying degree-two isogeny','Six rational Tate support orbits and nonzero native pairing','Producer refinement distinguished from new Hodge directions')
works('theory312-rank-laws.md','Nontrivial Q8 crossed-module law receiver','Common-unit interchange produces relative equations','Ideal-kernel strict descent with nonmultiplicative inclusion','Noncontractible full-ambiguity ternary obstruction','Selective formal kernels and scope boundaries')
works('theory312-geometric-work2.md','Actual representative graph square and signed geometric boundary','Shared-boundary obstruction for simultaneous factor movement')
works('theory312-integral-composition.md','Nested integral gluing exact sequence','Nonsplit Z4 positive metric receiver','Associative discriminant reduction with embedded subgroups')
works('theory312-search.md','Frozen predecessor contacts and source-local adjudication','Five supplied constructive services and hostile probes')
works('theory312-conditioned-halo.md','Blind benchmark source challenge and unchanged broad gates')
works('theory312-policy.md','Origin-grouped verifier-constrained trajectory export')
works('theory312-main-integration.md','Independent mathematical integration and constructive successor')

COORDS=[
 ['graph-divisor-gram',[[0,1,0],[1,0,0],[0,0,-4]],['V','H','D_degree2'],'Hodge','IntegralIntersectionMatrix',{'coefficient':'Z','scope':'actual degree2 graph on elliptic product, not native Gram'}],
 ['native-graph-support',[26,16,6,64],['deck compatible','Tate survivors','rational orbits','selected receiver rank'],'Hodge','NativeGraphSupportProfile',{'coefficient':'Q','scope':'explicit line supported varying graph receiver, all inside inherited6300'}],
 ['native-graph-Hodge',[0,16,32],['not isogenous','isogenous nonCM','isogenous CM'],'Hodge','ConditionalRationalHodgeRanks',{'coefficient':'Q','scope':'named rank64 receiver; no uniform improvement4072'}],
 ['coherent-obstruction',[12,4,2],['f2 parameters','paired ambiguity rank','independent quotient classes'],'rank','AffineObstructionProfile',{'coefficient':'Q','scope':'CE Heisenberg times circle, f1=id, strict cohomology target'}],
 ['nonformal-Betti',[1,3,4,3,1],['degree0','degree1','degree2','degree3','degree4'],'rank','GradedDimension',{'coefficient':'Q','scope':'named finite CE DGA and cohomology, not arbitrary manifold'}],
 ['geometric-square',[[0,1],[1,0]],['vertical','horizontal'],'Work2','IntegralCupPairing',{'coefficient':'Z','scope':'P1 timesP1 fibre divisor basis; graph witnesses retained'}],
 ['nested-glue',[2,2,4,4],['first stage order','second stage order','total order','total exponent'],'metric','EmbeddedGluingExtensionProfile',{'coefficient':'Z','scope':'specific positive3-state nonsplitZ4 gluing'}],
 ['nested-discriminant',[512,128,32],['D(M)','D(N)','D(Lambda)'],'metric','StagedDiscriminantOrders',{'coefficient':'Z','scope':'exact embedded subgroups with Q/Z bilinear pairing; not order-only equivalence'}]]

if __name__=='__main__':
    install('theory312-publication-spec.json',json_data({
        'components':COMPONENTS,'schemas':SCHEMAS,'works':WORKS,'coordinates':COORDS}))
