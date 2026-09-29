"""Root-adjudicated component/contract/work specification, not theorem counts."""
from theory257_adjudication import install,json_data
COMPONENTS=[
 ('joint','Actual flat cycle family and singular tracial response','theory320-joint.md','theory320-joint.json',['Hodge','hyperkahler','Work2','RDIC','factorization'],'Explicit decomposable abelian fourfold calibration, not a new nondivisor Hodge class or arbitrary bundle producer.'),
 ('rdic','Closed regular and singular transmission domains','theory320-rdic.md','theory320-rdic.json',['RDIC','psRDIC','object-per-dimension','spectral'],'Full ambient boundary cochain criterion is sufficient, not complete for restricted trace images; read appended clarification. No total spatial von Neumann trace claim.'),
 ('fold','Weighted fold of the actual supported triple correction cube','theory320-fold.md','theory320-fold.json',['fold','Work2','poly','associahedron','object-per-dimension'],'Actual finite disk/link product with all periods; no arbitrary filtered DB realization or orthogonality in an unspecified simplicial metric.'),
 ('Hodge','Direct rational-Chow reduction of the native four channels','theory320-hodge.md','theory320-hodge.json',['Hodge','factorization','poly','fold'],'Named pointed projectors, torsion translation and complete orbit essential. Same class plane; ambient integral saturation and general Hodge production open.'),
 ('transfer','Relative complex F-filtered geometric endpoint homotopy','theory320-transfer.md','theory320-transfer.json',['ETP','object-per-dimension','categorical-Kahler','Work2'],'Relative primitives exist in this geometric receiver; finite service checks universal signs, not a smooth primitive solver or rational W/F/DB inverse.'),
 ('metric','Actual constraint unfolding with reconstructed branches','theory320-metric.md','theory320-metric.json',['metrics','poly','factorization','RDIC'],'Positive-s local circle perturbation; no uniform inverse at collision or arbitrary constraint-system solver.'),
 ('corpus','Pointed Poincare source and Deligne-observer no-go','theory320-corpus.md','theory320-corpus.json',['literature','historical-reopening'],'Selected primary passages and native arguments, not independent full-paper audits.'),
 ('search','Six literal receivers and bounded conditional sketches','theory320-search.md','theory320-native-probes.json',['search','automata','multiscale','meta-grammar'],'Post-proof executions preserve provenance; no automatic source bindings or autonomous first-origin theorem.'),
 ('halo','Fresh blind four-client and conditioned sentinel review','theory320-conditioned-halo.md','theory320-conditioned-halo.json',['benchmarks'],'Fifteen broad benchmark gates remain open despite the native Chow residual being discharged.'),
 ('policy','Origin-grouped verifier-constrained trajectory evaluation','theory320-policy.md','theory320-policy.json',['trajectory','search'],'No trained model or learned holdout gain; origin families, not companion receipts, are examples.')]
def schemas():
 from theory320_interfaces import SPECS
 out=[(n,[i],o,'Hodge' if f.__name__=='hodge' else f.__name__,['literal named receiver; construction and negative-analysis flags are distinct']) for n,i,o,f in SPECS]
 out += [
 ('RegularSectionChowTransport',['ActualAlgebraicBundle','FibrewiseRegularSectionFamily','PrincipalDivisorWitness'],'RationalChowFamilyTransport','joint',['proper codimension; actual rational sections; nonreduced multiplicity retained']),
 ('CollisionTraceResponseSeparator',['ActualFourthRootCollision','FixedDtMetric','SuppliedFiniteTracialAlgebra'],'FlatCycleWithNoL2ResponsePrimitive','joint',['local analytic coordinate not algebraic; trace loses measure-zero fibre multiplicity']),
 ('ClosedBoundaryCochainTransmission',['ClosedMaximalDerivative','ContinuousBoundaryTraces','AmbientBoundaryCochainMap'],'ClosedSquareZeroTransmissionComplex','rdic',['sufficient ambient criterion; actual trace-image relations may admit more extensions']),
 ('WeightedResidueDomain',['MonotoneSingularWeight','MaximalLogarithmicDerivative'],'ResidueThresholdAndMinimalDomain','rdic',['power or flat declared family; ordinary and weighted traces differ']),
 ('ActualTripleLinkMetricFold',['AddressedDiskLink','PositiveWeights','ShuffleAWCarrierHomotopy'],'EightPeriodRetainingMetricFold','fold',['all eight cohomology coordinates and transported metric; no unspecified simplicial metric']),
 ('SevenCorrectionTransport',['ActualSupportedThomCube','WeightedPrimitiveChanges','ExplicitTensorHomotopy'],'CoherentSevenFaceCorrectionChange','fold',['rational primitive may spread; Thom support remains integral and fixed']),
 ('NativeChowDeckReduction',['LiteralDeckMaps','PointedTorsionPoincare','CompleteRationalProjector','NativeEquivariantPush'],'TwoGeneratorRationalChowReduction','Hodge',['native finite group and named cycles; no Chow inverse or cohomology-faithfulness assumption']),
 ('RelativeFilteredCurvatureHomotopy',['MetricsTrivialNearSection','RelativeFilteredPrimitiveExistence','BasePullbackCurvature'],'RelativeComplexFFilteredHomotopy','transfer',['over fixed restriction; base cubic by dimension; not rational W/F/DB']),
 ('ReconstructedConstraintUnfolding',['ActualCirclePerturbation','PositiveMetricWeight','EliminationAndReconstruction'],'SignedTwoBranchFoldCertificate','metric',['positive s; delta<0 none,0 collision,positive two; rank and metric guards']),
 ('DeligneZeroTransportNoGo',['DeligneTrivialCycle','AlgebraicCorrespondenceOrProduct'],'OrdinaryAJStillZero','corpus',['smooth projective receivers; no claim about higher regulators'])]
 return out
WORKS=[]
def w(p,*ts):WORKS.extend((t,p) for t in ts)
w('theory320-search.md','Frozen joint frontier and ten pre-proof questions','Sixty source contacts and exact receiver relevance')
w('theory320-joint.md','Named hyperholomorphic split bundle on an abelian fourfold','Actual regular section family and finite flat collision','Chow representative and principal-divisor transport','Multiplicity-preserving fourth-root response','Actual tracial module and nonclosed range separator')
w('theory320-rdic.md','Closed boundary-chain transmission theorem','Regular interface and adjoint orientation','Weighted residue and sharp half-power threshold','Minimal logarithmic domain by cutoff','Actual rank-changing matching complex')
w('theory320-rdic-clarification.md','Ambient criterion versus restricted trace-image matching')
w('theory320-fold.md','Weighted harmonic circle and addressed arc fold','Signed tensor contraction and eight-coordinate metric','Actual shuffle AW and carrier-cone homotopy','All seven supported correction transports','Nonproduct boundary flux and retained graded laws')
w('theory320-hodge.md','Literal deck identities and two-torsion translation','Pointed rational-Chow Poincare reduction','Complete group-ring projector and native equivariance','All three Chow residuals vanish before push','Marked lattice index and unchanged ambient integral debt')
w('theory320-transfer.md','Relative filtered primitive existence','Explicit endpoint homotopy over fixed section','Universal Koszul-sign and filtration certificate')
w('theory320-metric.md','Constraint perturbation with zero one or two branches','Exact reconstructed reciprocal configurations','Conditioning collapse and universal residual lower bound')
w('theory320-corpus.md','Post-blind readonly source intake','Products and correspondences do not repair an AJ blind spot')
w('theory320-search.md','Six literal native analyses with hard guards','Six bounded missing-input sketches')
w('theory320-conditioned-halo.md','Four-client blind and conditioned benchmark review')
w('theory320-policy.md','Origin-grouped trajectories and closed training gate')
w('theory320-main-integration.md','Independent mathematical review and selective formal kernels','Joint cycle transmission synthesis and successor frontier')
def c(s,v,l,t,k,q,scope):return [s,v,l,t,k,{'coefficient':q,'scope':scope}]
COORDS=[
 c('cycle-pair',[20,18,18,18,18,18],['12','13','14','23','24','34'],'joint','ChowDivisorProductCoefficients','Z','actual regular section family t!=4'),
 c('collision-multiplicity',[4],['scheme length'],'joint','LocalAlgebraLength','Z','t0 germ; not von Neumann trace rank'),
 c('response-threshold',['3/4','0','0'],['weight exponent','reduced H0','reduced H1'],'joint','SingularResponseProfile','R','fixed normalized matrix trace times dt; no L2 primitive'),
 c('residue-threshold',['1/2'],['power exponent'],'rdic','TraceDomainThreshold','R','nonzero residue only strictly below; flat allzero'),
 c('torus-fvector',[64,448,768,384],[0,1,2,3],'fold','FaceVector','Z','actual shuffle overlap torus'),
 c('torus-betti',[1,3,3,1],[0,1,2,3],'fold','GradedDimension','Q','all eight coordinates retained'),
 c('torus-metric',['64','192/25','960/77','16/3','576/385','16/25','80/77','48/385'],['empty','0','1','2','01','02','12','012'],'fold','TransportedHarmonicMetric','Q','fixture product metric, not arbitrary simplicial diagonal metric'),
 c('Chow-residuals',[0,0,0],['D1','D2','D3'],'Hodge','NativeRationalChowResidual','Q','proved via actual deck and complete projector; no new class rank'),
 c('Chow-one-change-Smith',[1,2],['d1','d2'],'Hodge','MarkedSpanSmith','Z','free marked Z-span inside rational Chow, not ambient integral Chow'),
 c('relative-vanishing',[0,0],['H2(F2 D)','H3(F2 Z,D)'],'transfer','FilteredCohomologyDimension','C','named projective bundle and quotient section'),
 c('perturbed-zero-count',[0,1,2],['negative delta','zero delta','positive delta'],'metric','ReconstructedPositiveSCount','R','epsilon>0, local positive-s receiver'),
 c('exact-branch',['289/10368','9/8','8/9'],['delta','s+','s-'],'metric','RationalBranchWitness','Q','actual ruler reconstruction, not elimination-only roots')]
if __name__=='__main__':
 install('theory320-publication-spec.json',json_data({'title':'Native Chow symmetry and geometric cycles through singular interfaces','components':COMPONENTS,'schemas':schemas(),'works':WORKS,'coordinates':COORDS}))
 print(len(WORKS),len(COORDS),len(schemas()))
