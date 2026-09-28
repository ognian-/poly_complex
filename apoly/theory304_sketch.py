"""Guarded post-proof multihop charts: construction shapes, not discoveries."""
from theory245_sketch_v3 import Seed, Rule, Constructor, port
from theory295_sketch import serial
from theory257_adjudication import install,json_data


def charts():
    def p(t):return port(t,coefficient='specified',branch='specified',obj='T304-named-receiver',realization='native')
    def seed(t):return Seed(t,p(t),'theory304-main-integration.md','explicit-conditional-premise')
    specs=[
      ('Saturation',['ActualFullRankCurveLattice','AllLines','DSaturation','DegreeOneLine'],'IntegralNSGeneration','theory304-hodge.md'),
      ('Quotient',['ActualChainMatrices','SubcomplexCore','FullQuotientKernel'],'KernelSupportedRefinement','theory304-quotient.md'),
      ('Homology',['KernelSupportedRefinement','RetainedIncomingBoundaries'],'NamedRationalHomologyEquivalence','theory304-quotient.md'),
      ('SamplePoles',['Exact2mNegativeMatrixSamples','KnownNativeDegreeBound'],'CompleteResponsePacket','theory304-metric.md'),
      ('Geometry',['CompleteResponsePacket','PositiveNativeAddressChecks','ConstantEnergyEquality'],'AddressedTriangleGeometry','theory304-metric.md'),
      ('Curved',['ActualPolynomialOrePresentation','InjectedLeadingModules'],'StrictCurvedCompletion','theory304-native.md'),
      ('Gauge',['StrictCurvedCompletion','QuadraticLiftInnerGauge','FullPolynomialDiagonalResidual'],'NoPolynomialCoefficientSection','theory304-native.md'),
      ('Massey',['NativeClosedTriple','FullDefiningSystemIndeterminacy','SurvivingPeriod'],'NativeMasseyObstruction','theory304-massey.md'),
      ('Prym',['GoodIntegralPrymFamily','ActualComplexFourierCorrespondences','SupportVanishing','CorrectToddInertia'],'ComplexRelativeChowProjectors','theory304-corpus-agent.md'),
      ('Special',['ActualKahlerApproximations','VolumeLimit','CanonicalCoefficientLimit'],'SpecialFujitaData','theory304-source-receivers.md'),
      ('Cartier',['DerivedVComplete','PerfectModVAmplitude01','LDivVanishing'],'CartierEssentialImage','theory304-corpus-agent.md')]
    rules=[Rule(name,tuple(p(x) for x in ins),p(out),'reviewed-multi-input-mechanism',proof,
                'scoped-written-or-source-contract',()) for name,ins,out,proof in specs]
    cases=[
      ('rank-not-saturation',['ActualFullRankCurveLattice','AllLines','DegreeOneLine'],'IntegralNSGeneration',False),
      ('conditional-saturation',['ActualFullRankCurveLattice','AllLines','DegreeOneLine','DSaturation'],'IntegralNSGeneration',True),
      ('missing-boundaries',['ActualChainMatrices','SubcomplexCore','FullQuotientKernel'],'NamedRationalHomologyEquivalence',False),
      ('retained-boundaries',['ActualChainMatrices','SubcomplexCore','FullQuotientKernel','RetainedIncomingBoundaries'],'NamedRationalHomologyEquivalence',True),
      ('homology-not-metric',['ActualChainMatrices','SubcomplexCore','FullQuotientKernel','RetainedIncomingBoundaries'],'MetricEquivalence',False),
      ('unbounded-sample-alias',['Exact2mNegativeMatrixSamples'],'CompleteResponsePacket',False),
      ('samples-to-geometry',['Exact2mNegativeMatrixSamples','KnownNativeDegreeBound','PositiveNativeAddressChecks','ConstantEnergyEquality'],'AddressedTriangleGeometry',True),
      ('missing-energy',['Exact2mNegativeMatrixSamples','KnownNativeDegreeBound','PositiveNativeAddressChecks'],'AddressedTriangleGeometry',False),
      ('curved-native',['ActualPolynomialOrePresentation','InjectedLeadingModules'],'StrictCurvedCompletion',True),
      ('moved-lift-obstruction',['ActualPolynomialOrePresentation','InjectedLeadingModules','QuadraticLiftInnerGauge','FullPolynomialDiagonalResidual'],'NoPolynomialCoefficientSection',True),
      ('representative-not-product',['NativeClosedTriple','SurvivingPeriod'],'NativeMasseyObstruction',False),
      ('full-Massey',['NativeClosedTriple','FullDefiningSystemIndeterminacy','SurvivingPeriod'],'NativeMasseyObstruction',True),
      ('complex-Prym',['GoodIntegralPrymFamily','ActualComplexFourierCorrespondences','SupportVanishing','CorrectToddInertia'],'ComplexRelativeChowProjectors',True),
      ('complex-not-rational',['GoodIntegralPrymFamily','ActualComplexFourierCorrespondences','SupportVanishing','CorrectToddInertia'],'RationalRelativeChowProjectors',False),
      ('volume-not-special',['ActualKahlerApproximations','VolumeLimit'],'SpecialFujitaData',False),
      ('missing-third-Cartier',['DerivedVComplete','PerfectModVAmplitude01'],'CartierEssentialImage',False)]
    result={}
    for name,inputs,target,expected in cases:
        c=Constructor([seed(t) for t in inputs],rules,())
        rows=c.solve(p(target),depth=5)
        complete=any(not r['holes'] and not r['debt'] for r in rows)
        assert complete==expected,(name,rows)
        result[name]={'rows':rows,'complete_typed_plan':complete,'calls':c.calls,'rejections':c.rejections}
    return result

if __name__=='__main__':
    install('theory304-sketch.json',json_data({'schema':'Theory304Sketch-v1','results':serial(charts()),
       'origin':'main-authored post-proof charts; no independent discovery or performance claim',
       'no_path_scope':'these16 charts, supplied conditional seeds, depth5 and frozen rules',
       'reopen':'native missing input or independently reviewed comparison','automatic_promotions':0}))
