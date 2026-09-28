"""Post-proof multi-input charts; no independent discovery claim."""
from theory245_sketch_v3 import Seed,Rule,Constructor,port
from theory295_sketch import serial
from theory257_adjudication import install,json_data
def charts():
 def p(t):return port(t,coefficient='Q',branch='specified',obj='supplied-T303-receiver',realization='native')
 def seed(t):return Seed(t,p(t),'theory303-main-integration.md','explicit-conditional-premise')
 rules=[
  Rule('Orbit',(p('ActualDiagonalGraphs'),p('MiddleOcticUnitOrbit')),p('ActualChowOrbitProjector'),'factored-graph-average','theory303-hodge.md','written-theorem',()),
  Rule('Dual',(p('ActualOrbitCycles'),p('ExactNondegenerateGram')),p('ActualRankOneProjector'),'cycle-dual-construction','theory303-hodge.md','written-theorem',()),
  Rule('Compare',(p('ActualChowOrbitProjector'),p('ActualRankOneProjector'),p('NativeTwoSidedAbsorption'),p('MatchingBettiImage')),p('HomologicallyTrivialIdempotentResidual'),'actual-correspondence-algebra','theory303-hodge.md','written-theorem',()),
  Rule('Nilpotence',(p('HomologicallyTrivialIdempotentResidual'),p('FiniteDimensionalChowMotive')),p('EqualChowProjectors'),'source-authorized-native-nilpotence','theory303-hodge.md','source-scoped',()),
  Rule('Coordinates',(p('ActualOrbitCycles'),p('ExactNondegenerateGram'),p('IntrinsicRationalPairings')),p('OrbitCycleRecipe'),'Gram-inverse','theory303-hodge.md','written-theorem',()),
  Rule('Compact',(p('NativeSkewChart'),p('FullRegularSequence'),p('SaturatedIdealRecovery')),p('CompactNativeHilbertComponents'),'orthogonal-compactification','theory303-geometry.md','written-theorem',()),
  Rule('Chow',(p('CompactNativeHilbertComponents'),p('FactorCofactorSwap')),p('IntegralAmbientChowSum'),'Cartier-product','theory303-geometry.md','written-theorem',()),
  Rule('Obstruct',(p('ActualCoefficientCurvature'),p('NativePrefixDiagonal')),p('NoRestrictedSecondOrderRepair'),'native-quotient','theory303-native.md','written-theorem',())]
 base=['ActualDiagonalGraphs','MiddleOcticUnitOrbit','ActualOrbitCycles','ExactNondegenerateGram','MatchingBettiImage']
 cases=[
 ('homology-not-Chow',base+['NativeTwoSidedAbsorption'],'EqualChowProjectors',False),
 ('source-authorized-Chow',base+['NativeTwoSidedAbsorption','FiniteDimensionalChowMotive'],'EqualChowProjectors',True),
 ('period-not-pairing',['ActualOrbitCycles','ExactNondegenerateGram','NumericalPeriods'],'OrbitCycleRecipe',False),
 ('intrinsic-coordinates',['ActualOrbitCycles','ExactNondegenerateGram','IntrinsicRationalPairings'],'OrbitCycleRecipe',True),
 ('formal-not-compact',['NativeSkewChart'],'CompactNativeHilbertComponents',False),
 ('native-compactification',['NativeSkewChart','FullRegularSequence','SaturatedIdealRecovery'],'CompactNativeHilbertComponents',True),
 ('opposite-integral-sum',['NativeSkewChart','FullRegularSequence','SaturatedIdealRecovery','FactorCofactorSwap'],'IntegralAmbientChowSum',True),
 ('matching-Betti-not-absorption',base+['FiniteDimensionalChowMotive'],'EqualChowProjectors',False),
 ('restricted-obstruction',['ActualCoefficientCurvature','NativePrefixDiagonal'],'NoRestrictedSecondOrderRepair',True),
 ('not-global-section-impossibility',['ActualCoefficientCurvature','NativePrefixDiagonal'],'NoNativeCoefficientSection',False)]
 out={}
 for name,ss,target,expected in cases:
  c=Constructor([seed(t) for t in ss],rules,());rows=c.solve(p(target),depth=5)
  complete=any(not r['holes'] and not r['debt'] for r in rows);assert complete==expected,(name,rows)
  out[name]={'rows':rows,'complete_typed_plan':complete,'calls':c.calls,'rejections':c.rejections}
 return out
if __name__=='__main__':install('theory303-sketch.json',json_data({'schema':'Theory303Sketch-v1','results':serial(charts()),
 'origin':'manual post-proof charts, not autonomous discoveries','no_path_scope':'ten charts depth5 frozen typed grammar',
 'reopen':'actual missing producer or reviewed grammar extension','automatic_promotions':0}))
