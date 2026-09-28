"""Authored post-proof mechanism charts; not independent theorem discovery."""
from theory245_sketch_v3 import Seed,Rule,Constructor,port
from theory295_sketch import serial
from theory305_campaign import SCHEMAS
from theory257_adjudication import install,json_data

def charts():
    def p(t):return port(t,coefficient='declared-by-receiver-sort',branch='specified',obj='T305-conditional-receiver',realization='native-required')
    rules=[Rule(name,tuple(p(i) for i in ins),p(out),name,'theory305-main-integration.md',
                'reviewed conditional schema',()) for name,ins,out,component,guards in SCHEMAS[4:]]
    cases=[
      ('isotropy-through-quotient',['IntegerValuedTwoTorsionForm','PolarRadical','QuadraticRadicalVanishing','RadicalDimension','ExactQuotientZeroCount'],'CompleteOrderTwoIsotropyCount',True),
      ('missing-radical-value',['IntegerValuedTwoTorsionForm','PolarRadical','RadicalDimension','ExactQuotientZeroCount'],'CompleteOrderTwoIsotropyCount',False),
      ('formal-isotropy-not-saturation',['CompleteOrderTwoIsotropyCount'],'IntegralNSGeneration',False),
      ('actual-native-inverse',['ActualAdicCompletion','UnitResidue','ActualElementLift'],'NativeCompletedInverse',True),
      ('formal-denominator-not-native',['UnitResidue'],'NativeCompletedInverse',False),
      ('localized-obstruction',['ActualPrefixInjection','SeparateUnivariateCoefficientDenominators','MovedQuadraticGauge','DefinedNonzeroDiagonalResidual'],'NoScopedCoefficientSection',True),
      ('homology-not-spectrum',['ActualChainRefinement','PositiveChainMetrics'],'MetricAndResponseResidualPacket',False),
      ('retained-full-pencil',['ActualChainRefinement','PositiveChainMetrics','EliminatedPencil'],'MetricAndResponseResidualPacket',True),
      ('ordered-square-required',['IntegralHeisenbergNerve','OrderedABCochainPrimitive'],'IntegralMasseyCocycle',False),
      ('ordered-corrected',['IntegralHeisenbergNerve','OrderedABCochainPrimitive','BinomialCupSquarePrimitive'],'IntegralMasseyCocycle',True),
      ('native-Prym',['ActualGenusFourDoubleCoverFamily','InjectiveJacobianPullback','AllGoodFamilyGuards'],'GoodRelativePrymReceiver',True),
      ('Prym-not-octic',['GoodRelativePrymReceiver'],'OcticFilteredPeriodComparison',False)]
    result={}
    for name,given,target,expected in cases:
        seed=[Seed(t,p(t),'theory305-main-integration.md','supplied conditional premise') for t in given]
        engine=Constructor(seed,rules,());rows=engine.solve(p(target),depth=5)
        complete=any(not row['holes'] and not row['debt'] for row in rows)
        assert complete==expected,(name,rows)
        result[name]={'rows':rows,'complete_typed_plan':complete,'calls':engine.calls,'rejections':engine.rejections}
    return result

if __name__=='__main__':
    install('theory305-sketch.json',json_data({'schema':'Theory305Sketch-v1','results':serial(charts()),
        'origin':'main authored post-proof charts, not autonomous discovery','no_path_scope':'these12charts, declared sort grammar, depth5',
        'reopen':'new native producer, changed receiver, or reviewed grammar extension','automatic_promotions':0}))
