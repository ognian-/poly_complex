from theory245_sketch_v3 import Seed,Rule,Constructor,port
from theory295_sketch import serial
from theory257_adjudication import install,json_data
def charts():
 def p(t):return port(t,coefficient='Q',branch='specified',obj='supplied-T302-receiver',realization='native')
 def seed(t):return Seed(t,p(t),'theory302-main-integration.md','explicit-conditional-premise')
 rules=[
  Rule('Enclose',(p('NativeSpectralOrigin'),p('CertifiedExtractionBoxes'),p('PositiveSeparatedBoxes')),p('ConditionalMetricBounds'),'interval-transfer','theory302-metric.md','written-theorem',()),
  Rule('Chart',(p('NativeJoinedCI'),p('FullRegularSequence'),p('SkewQuarticParameters')),p('NativeFlatHilbertChart'),'Koszul-native-family','theory302-hodge.md','written-theorem',()),
  Rule('Chow',(p('NativeFlatHilbertChart'),p('ActualParameterLine')),p('ChowEquivalentRepresentatives'),'native-cycle-closure','theory302-hodge.md','written-theorem',()),
  Rule('Complete',(p('NativeFreeWords'),p('ExactIdealIntersection'),p('FiniteHomogeneousSupport')),p('ClosedNativeAdicWords'),'strict-native-completion','theory302-native.md','written-theorem',()),
  Rule('Coefficient',(p('ClosedNativeAdicWords'),p('NativeFilteredKSection')),p('ConditionalKCoefficientExtension'),'missing-section','theory302-native.md','conditional',())]
 cases=[
 ('boxes-not-existence',['CertifiedExtractionBoxes','PositiveSeparatedBoxes'],'ConditionalMetricBounds',False),
 ('native-enclosures',['NativeSpectralOrigin','CertifiedExtractionBoxes','PositiveSeparatedBoxes'],'ConditionalMetricBounds',True),
 ('tangent-not-family',['QuarticNormalTangent'],'NativeFlatHilbertChart',False),
 ('native-chart',['NativeJoinedCI','FullRegularSequence','SkewQuarticParameters'],'NativeFlatHilbertChart',True),
 ('actual-Chow',['NativeJoinedCI','FullRegularSequence','SkewQuarticParameters','ActualParameterLine'],'ChowEquivalentRepresentatives',True),
 ('not-all-Hodge',['NativeJoinedCI','FullRegularSequence','SkewQuarticParameters'],'AllProjectiveHodgeCycles',False),
 ('infinite-support',['NativeFreeWords','ExactIdealIntersection'],'ClosedNativeAdicWords',False),
 ('strict-completion',['NativeFreeWords','ExactIdealIntersection','FiniteHomogeneousSupport'],'ClosedNativeAdicWords',True),
 ('F-not-K',['NativeFreeWords','ExactIdealIntersection','FiniteHomogeneousSupport'],'ConditionalKCoefficientExtension',False),
 ('conditional-K',['NativeFreeWords','ExactIdealIntersection','FiniteHomogeneousSupport','NativeFilteredKSection'],'ConditionalKCoefficientExtension',True)]
 out={}
 for name,ss,target,expected in cases:
  c=Constructor([seed(t) for t in ss],rules,());rows=c.solve(p(target),depth=5)
  complete=any(not r['holes'] and not r['debt'] for r in rows);assert complete==expected,(name,rows)
  out[name]={'rows':rows,'complete_typed_plan':complete,'calls':c.calls,'rejections':c.rejections}
 return out
if __name__=='__main__':install('theory302-sketch.json',json_data({'schema':'Theory302Sketch-v1','results':serial(charts()),
 'origin':'manual post-proof charts, not autonomous discoveries','no_path_scope':'ten charts depth5 frozen typed grammar',
 'reopen':'actual missing producer or reviewed grammar extension','automatic_promotions':0}))
