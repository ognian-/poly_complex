"""Multi-input proof sketches expose resolved and remaining construction holes."""
from theory245_sketch_v3 import Seed,Rule,Constructor,port
from theory295_sketch import serial
from theory257_adjudication import install,json_data

def p(name,obj='native-marked-octic-Hodge-curve',coefficient='Q'):
    return port(name,coefficient=coefficient,branch='smoothbase',obj=obj,realization='native')
def build():
    proof='theory296-relative.md'
    seeds=[Seed(n,p(sort),proof,'main-reviewed-written-proof') for n,sort in
      [('pointwise','PointwiseCycleProducer'),('marking','MarkedAlgebraicCurve'),('moduli','UniversalProperHilbertFamilies')]]
    rules=[Rule('RelativeHilbertAndTrace',tuple(p(x) for x in
      ['PointwiseCycleProducer','MarkedAlgebraicCurve','UniversalProperHilbertFamilies']),
      p('RelativeSignedRationalCycles'),'Hilbert-spread-trace',proof,'written-theorem',('Q-marked-curve','every-fibre')),
      Rule('EffectiveEquations',(p('RelativeSignedRationalCycles'),p('ExplicitNativeGraphColumn')),
      p('CalibratedNativeCycleEquations'),'geometric-column',proof,'conditional-question',('Q-marked-curve',),
      ('graph-column-and-exceptional-correction-missing',),'native-constructor-hole')]
    results={}
    for tag,target in [('relative',p('RelativeSignedRationalCycles')),
      ('equations',p('CalibratedNativeCycleEquations')),
      ('integral',p('RelativeSignedRationalCycles',coefficient='Z')),
      ('unrestricted',p('RelativeSignedRationalCycles',obj='all-projective-varieties'))]:
        c=Constructor(seeds,rules,('Q-marked-curve','every-fibre'))
        rows=c.solve(target,depth=4);results[tag]={'rows':rows,'rejections':c.rejections,'calls':c.calls}
    assert any(not r['holes'] and not r['debt'] for r in results['relative']['rows'])
    for tag in ('equations','integral','unrestricted'):
        assert all(r['holes'] or r['debt'] for r in results[tag]['rows'])
    install('theory296-sketch.json',json_data({'schema':'Theory296RelativeSketch-v1','results':serial(results),
      'origin':'after manual proof; not blind theorem discovery','relative_hole_resolved_in_stated_receiver':True,
      'source_to_native_binding':False,'automatic_promotions':0}))
    print('PASS multi-input relative route and equations/integral/unrestricted separators')
if __name__=='__main__':build()
