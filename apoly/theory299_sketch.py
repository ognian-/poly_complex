"""Multi-input proof charts retaining the new receiver-specific missing premises."""
from theory245_sketch_v3 import Seed,Rule,Constructor,port
from theory295_sketch import serial
from theory257_adjudication import install,json_data

def charts():
 def p(t,c='Q'):return port(t,coefficient=c,branch='specified',obj='supplied-T299-receiver',realization='native')
 def seed(t):return Seed(t,p(t),'theory299-main-integration.md','explicit-conditional-premise')
 rules=[
  Rule('FourEllipticReceiver',(p('FourMaps'),p('NativeTheta'),p('NativeResolvedTransfer')),p('NonTate32'),'actual-producer','theory299-hodge.md','written-theorem',()),
  Rule('GluedIntegralCycle',(p('IntegralHalfCoset'),p('ActualHalfCycleProducer')),p('IntegralAlgebraicHalf'),'cycle-producer-required','theory299-hodge.md','conditional',()),
  Rule('MarkedResponseInverse',(p('AddressedFrequencyResponse'),p('KnownUnitTriangleModel')),p('RecoveredMetric'),'addressed-inverse','theory299-transport.md','written-theorem',()),
  Rule('OriginalGaugeEquivariance',(p('IsometricFrame'),p('EveryBlockScalar')),p('OriginalEquivariance'),'scalar-criterion','theory299-transport.md','written-theorem',()),
  Rule('MovedComparison',(p('AdmissibleMovedProduct'),p('NativeBoundaryCorrection'),p('CompatibleHomotopy')),p('IntegralProductComparison'),'unpaid-native-comparison','theory299-native.md','conditional',())]
 cases=[('elliptic_missing_Theta',['FourMaps','NativeResolvedTransfer'],'NonTate32',False),
  ('elliptic_complete',['FourMaps','NativeTheta','NativeResolvedTransfer'],'NonTate32',True),
  ('integral_is_not_cycle',['IntegralHalfCoset'],'IntegralAlgebraicHalf',False),
  ('conditional_half_producer',['IntegralHalfCoset','ActualHalfCycleProducer'],'IntegralAlgebraicHalf',True),
  ('static_is_not_frequency',['StaticResponse','KnownUnitTriangleModel'],'RecoveredMetric',False),
  ('addressed_inverse',['AddressedFrequencyResponse','KnownUnitTriangleModel'],'RecoveredMetric',True),
  ('image_not_equivariance',['IsometricFrame','AllCrossProductsScalar'],'OriginalEquivariance',False),
  ('scalar_blocks_equivariance',['IsometricFrame','EveryBlockScalar'],'OriginalEquivariance',True),
  ('admissible_not_comparison',['AdmissibleMovedProduct'],'IntegralProductComparison',False),
  ('conditional_corrected_comparison',['AdmissibleMovedProduct','NativeBoundaryCorrection','CompatibleHomotopy'],'IntegralProductComparison',True)]
 results={}
 for name,ss,target,expected in cases:
  c=Constructor([seed(t) for t in ss],rules,());rows=c.solve(p(target),depth=5)
  complete=any(not r['holes'] and not r['debt'] for r in rows)
  assert complete==expected,(name,rows)
  results[name]={'rows':rows,'complete_typed_plan':complete,'calls':c.calls,'rejections':c.rejections}
 return results

if __name__=='__main__':
 install('theory299-sketch.json',json_data({'schema':'Theory299Sketch-v1','results':serial(charts()),
  'origin':'main-authored after proof; not independent discovery','no_path_scope':'ten fixed charts, rational receiver sorts, depth5',
  'reopen':'provide missing receiver-local construction or prove guarded grammar extension',
  'conditional_positive_charts_do_not_pay_missing_producers':True,'source_record_bindings':0,'automatic_promotions':0}))
 print('PASS ten guarded multi-input charts')
