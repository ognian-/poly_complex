"""Guarded multiscale producer/fibre charts, not inferred atlas bindings."""
from theory245_sketch_v3 import Seed,Rule,Constructor,port
from theory295_sketch import serial
from theory257_adjudication import install,json_data

def charts():
 def p(t):return port(t,coefficient='Q',branch='specified',obj='supplied-T300-receiver',realization='native')
 def seed(t):return Seed(t,p(t),'theory300-main-integration.md','explicit-conditional-premise')
 rules=[
  Rule('FermatExhaustion',(p('OppositePairProducer'),p('ExceptionalCIProducer'),p('AllUnitClassification')),p('FermatHodgeCycles'),'actual-cycle-cover','theory300-hodge.md','written-theorem',()),
  Rule('MetricMomentFibre',(p('FullAddressedResponse'),p('IndependentTriangleModel')),p('PoleMomentFibre'),'known-model-inverse','theory300-metric.md','written-theorem',()),
  Rule('IndividualMetric',(p('PoleMomentFibre'),p('AllPoleMultiplicitiesAtMostTwo')),p('UnorderedMetric'),'small-fibre-inverse','theory300-metric.md','written-theorem',()),
  Rule('MovedComparison',(p('EqualBoundary'),p('CoherentNativeMovingHomotopy')),p('IntegralProductComparison'),'homotopy-required','theory300-native.md','conditional',()),
  Rule('AllDegreeWordLayer',(p('IndependentNativeShifts'),p('WholeIdealStepBound')),p('FreeWordSubmodule'),'native-receiver-proof','theory300-native.md','written-theorem',())]
 cases=[('cycle_cover_missing',['OppositePairProducer','AllUnitClassification'],'FermatHodgeCycles',False),
 ('fermat_complete',['OppositePairProducer','ExceptionalCIProducer','AllUnitClassification'],'FermatHodgeCycles',True),
 ('not_all_fibres',['OppositePairProducer','ExceptionalCIProducer','AllUnitClassification'],'AllSmoothFibreHodgeCycles',False),
 ('full_response_fibre',['FullAddressedResponse','IndependentTriangleModel'],'PoleMomentFibre',True),
 ('three_apices_not_unique',['FullAddressedResponse','IndependentTriangleModel'],'UnorderedMetric',False),
 ('two_per_pole',['FullAddressedResponse','IndependentTriangleModel','AllPoleMultiplicitiesAtMostTwo'],'UnorderedMetric',True),
 ('boundary_not_homotopy',['EqualBoundary'],'IntegralProductComparison',False),
 ('conditional_moving',['EqualBoundary','CoherentNativeMovingHomotopy'],'IntegralProductComparison',True),
 ('equal_shift_not_independent',['EqualNativeShifts','WholeIdealStepBound'],'FreeWordSubmodule',False),
 ('native_words',['IndependentNativeShifts','WholeIdealStepBound'],'FreeWordSubmodule',True)]
 results={}
 for name,ss,target,expected in cases:
  c=Constructor([seed(t) for t in ss],rules,());rows=c.solve(p(target),depth=5)
  complete=any(not r['holes'] and not r['debt'] for r in rows)
  assert complete==expected,(name,rows)
  results[name]={'rows':rows,'complete_typed_plan':complete,'calls':c.calls,'rejections':c.rejections}
 return results

if __name__=='__main__':
 install('theory300-sketch.json',json_data({'schema':'Theory300Sketch-v1','results':serial(charts()),
  'origin':'main-authored after proofs; no autonomous discovery credit',
  'no_path_scope':'ten fixed charts, rational receiver sorts, depth5',
  'reopen':'supply named native producer or extend guarded grammar with reviewed proof',
  'conditional_positive_charts_do_not_pay_missing_producers':True,'automatic_promotions':0}))
