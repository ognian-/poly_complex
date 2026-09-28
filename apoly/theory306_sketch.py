"""Post-proof multiscale charts: missing premises stay visible."""
from theory245_sketch_v3 import Seed,Rule,Constructor,port
from theory295_sketch import serial
from theory306_campaign import SCHEMAS
from theory257_adjudication import install,json_data
def charts():
    def p(t):return port(t,coefficient='declared-by-receiver-sort',branch='specified',obj='T306-conditional-receiver',realization='native-required')
    rules=[Rule(name,tuple(p(i) for i in ins),p(out),name,'theory306-main-integration.md','reviewed conditional schema',()) for name,ins,out,_,_ in SCHEMAS[7:]]
    cases=[
      ('norm-transport',['ActualOcticCurveAddresses','IntegralCofactorDivisorRelation','FullPrimitiveGram','BinaryRadicalLift'],'NormAwareCosetFold',True),
      ('erase-radical',['ActualOcticCurveAddresses','IntegralCofactorDivisorRelation','FullPrimitiveGram'],'NormAwareCosetFold',False),
      ('norm-not-minimum',['NormAwareCosetFold'],'AllCosetMinima',False),
      ('native-intersection',['ActualSixfoldComponents','RegularEmbeddingProof','ExcessNormalBundle'],'ActualComponentIntersectionLattice',True),
      ('degree-not-intersection',['ActualSixfoldComponents'],'ActualComponentIntersectionLattice',False),
      ('Prym-projectors',['TransverseNodeFamily','FixedFamilySheafDeformationAdapter','ActualNormKernelAndInertia','WeilCharacterCohomology','NearbyMonodromyComparison','SourceFourierChowTheorem'],'SourceScopedComplexRelativeChowProjectors',True),
      ('erase-character',['TransverseNodeFamily','FixedFamilySheafDeformationAdapter','ActualNormKernelAndInertia','NearbyMonodromyComparison','SourceFourierChowTheorem'],'SourceScopedComplexRelativeChowProjectors',False),
      ('Prym-not-octic',['SourceScopedComplexRelativeChowProjectors'],'OcticRationalCycleSurjectivity',False),
      ('second-obstruction',['NativePolynomialStop','SuppliedPolynomialRelation','TangentDirection','SecondJet'],'SecondOrderNativeObstruction',True),
      ('linear-not-second',['NativePolynomialStop','SuppliedPolynomialRelation','TangentDirection'],'SecondOrderNativeObstruction',False),
      ('module-basechange',['NativePolynomialStop','SuppliedPolynomialRelation','ActualFiniteFactorProjection'],'TraceDimensionalDeformationComplex',True),
      ('dimension-not-module',['NativePolynomialStop','SuppliedPolynomialRelation','RealRankLabel'],'TraceDimensionalDeformationComplex',False),
      ('EML-native-jets',['NativeMetricPolynomial','SafeRealEMLMacros','PositiveRightGateChecks'],'ExactEMLMetricJet',True),
      ('EML-not-root',['ExactEMLMetricJet'],'NativeImplicitRoot',False),
      ('compose-spectral',['TwoActualChainRefinements','FirstDynamicResidual','SecondDynamicResidual'],'ComposedMetricSpectralMemory',True),
      ('erase-memory',['TwoActualChainRefinements','SecondDynamicResidual'],'ComposedMetricSpectralMemory',False)]
    out={}
    for name,given,target,expected in cases:
        engine=Constructor([Seed(t,p(t),'theory306-main-integration.md','supplied conditional premise') for t in given],rules,())
        rows=engine.solve(p(target),depth=5);complete=any(not r['holes'] and not r['debt'] for r in rows)
        assert complete==expected,(name,rows)
        out[name]={'rows':rows,'complete_typed_plan':complete,'calls':engine.calls,'rejections':engine.rejections}
    return out
if __name__=='__main__':
    install('theory306-sketch.json',json_data({'schema':'Theory306Sketch-v1','results':serial(charts()),
      'origin':'post-proof authored shapes, not independent discovery','no_path_scope':'16 charts, declared grammar, depth5',
      'reopen':'new proved premise/producer or changed receiver','automatic_promotions':0}))
