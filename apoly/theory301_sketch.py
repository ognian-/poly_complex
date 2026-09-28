"""Changed observations and composed producers, with named native debts."""
from theory245_sketch_v3 import Seed,Rule,Constructor,port
from theory295_sketch import serial
from theory257_adjudication import install,json_data

def charts():
    def p(t):return port(t,coefficient='Q',branch='specified',obj='supplied-T301-receiver',realization='native')
    def seed(t):return Seed(t,p(t),'theory301-main-integration.md','explicit-conditional-premise')
    rules=[
      Rule('ActiveProbe',(p('KnownTriangleIncidence'),p('AddressedMassAccess'),p('CompleteActiveResponse')),p('SeparatedMetricData'),'changed-native-observer','theory301-metric.md','written-theorem',()),
      Rule('MetricInverse',(p('SeparatedMetricData'),p('NativeConstantBlockCheck')),p('UniqueAddressedMetric'),'rank-one-native-reconstruction','theory301-metric.md','written-theorem',()),
      Rule('BlockProducer',(p('AllUnitOcticCharacter'),p('NativePointCurveFourfoldSeeds'),p('SingularCIResidueTheorem')),p('EvenOcticCycleRecipe'),'actual-block-CI','theory301-hodge.md','written-theorem',()),
      Rule('PrefixProduct',(p('NativeConormalTensorRelations'),p('AllPrefixDenominators'),p('IndependentNativeReceivers')),p('InjectiveRestrictedGradedTensor'),'native-product-localization','theory301-native.md','written-theorem',()),
      Rule('FilteredLift',(p('InjectiveRestrictedGradedTensor'),p('NativeFilteredCoefficientSection')),p('FilteredCoefficientConstruction'),'missing-native-section','theory301-native.md','conditional',())]
    cases=[
      ('passive_not_active',['KnownTriangleIncidence','PassiveFullResponse'],'UniqueAddressedMetric',False),
      ('access_missing',['KnownTriangleIncidence','CompleteActiveResponse'],'UniqueAddressedMetric',False),
      ('constant_block_missing',['KnownTriangleIncidence','AddressedMassAccess','CompleteActiveResponse'],'UniqueAddressedMetric',False),
      ('active_inverse',['KnownTriangleIncidence','AddressedMassAccess','CompleteActiveResponse','NativeConstantBlockCheck'],'UniqueAddressedMetric',True),
      ('octic_recipe',['AllUnitOcticCharacter','NativePointCurveFourfoldSeeds','SingularCIResidueTheorem'],'EvenOcticCycleRecipe',True),
      ('not_all_varieties',['AllUnitOcticCharacter','NativePointCurveFourfoldSeeds','SingularCIResidueTheorem'],'AllProjectiveHodgeCycles',False),
      ('terminal_denominators_insufficient',['NativeConormalTensorRelations','TerminalDenominators','IndependentNativeReceivers'],'InjectiveRestrictedGradedTensor',False),
      ('prefix_tensor',['NativeConormalTensorRelations','AllPrefixDenominators','IndependentNativeReceivers'],'InjectiveRestrictedGradedTensor',True),
      ('graded_not_filtered',['NativeConormalTensorRelations','AllPrefixDenominators','IndependentNativeReceivers'],'FilteredCoefficientConstruction',False),
      ('conditional_section',['NativeConormalTensorRelations','AllPrefixDenominators','IndependentNativeReceivers','NativeFilteredCoefficientSection'],'FilteredCoefficientConstruction',True)]
    results={}
    for name,ss,target,expected in cases:
        c=Constructor([seed(t) for t in ss],rules,());rows=c.solve(p(target),depth=5)
        complete=any(not r['holes'] and not r['debt'] for r in rows)
        assert complete==expected,(name,rows)
        results[name]={'rows':rows,'complete_typed_plan':complete,'calls':c.calls,'rejections':c.rejections}
    return results

if __name__=='__main__':
    install('theory301-sketch.json',json_data({'schema':'Theory301Sketch-v1','results':serial(charts()),
      'origin':'manual post-proof mechanism charts; no autonomous discovery credit',
      'no_path_scope':'ten fixed charts, rational receiver sorts, depth5',
      'reopen':'supply actual native input or extend reviewed grammar',
      'conditional_positive_charts_do_not_pay_missing_producers':True,'automatic_promotions':0}))
