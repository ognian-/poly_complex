"""Authored proof/next-hole chart, not automated discovery of the theorem."""
from theory245_sketch_v3 import Seed,Rule,Constructor,port
from theory257_adjudication import install,json_data
from dataclasses import asdict,is_dataclass

def serial(x):
    if is_dataclass(x):return serial(asdict(x))
    if isinstance(x,dict):return {str(k):serial(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):return [serial(v) for v in x]
    return x

def p(name,obj='octic-e-full24',coefficient='Q'):
    return port(name,coefficient=coefficient,branch='smoothbase',obj=obj,realization='native')

def build():
    proof='theory295-correspondence.md'
    seeds=[Seed(name,p(sort),proof,'main-reviewed-written-proof') for name,sort in
      [('domination','ResolvedDegree64Domination'),('Tate','TateCurveProductSector'),('exceptional','AlgebraicExceptionalH4')]]
    rules=[Rule('TateDominationAlgebraicity',tuple(p(x) for x in
      ['ResolvedDegree64Domination','TateCurveProductSector','AlgebraicExceptionalH4']),
      p('PointwiseRationalCycleExistence'),'corrected-push-pull',proof,'written-theorem',('smooth-projective-C','same-sector-Q')),
      Rule('RelativeCycleFamily',(p('PointwiseRationalCycleExistence'),p('RelativePicardSpread')),
       p('MarkedFlatCycleFamily'),'relative-spread',proof,'conditional-question',('same-sector-Q',),
       ('relative-Picard-or-Chow-spread-not-constructed',),'native-family-hole')]
    out={}
    for tag,target in [('pointwise',p('PointwiseRationalCycleExistence')),
       ('family',p('MarkedFlatCycleFamily')),('outside-sector',p('PointwiseRationalCycleExistence','general-octic')),
       ('integral',p('PointwiseRationalCycleExistence',coefficient='Z'))]:
        c=Constructor(seeds,rules,('smooth-projective-C','same-sector-Q'))
        rows=c.solve(target,depth=4)
        out[tag]={'rows':rows,'rejections':c.rejections,'calls':c.calls}
    assert any(not r['holes'] and not r['debt'] for r in out['pointwise']['rows'])
    assert all(r['holes'] or r['debt'] for r in out['family']['rows'])
    assert all(r['holes'] for r in out['outside-sector']['rows'])
    assert all(r['holes'] for r in out['integral']['rows'])
    install('theory295-sketch.json',json_data({'schema':'Theory295ProofFrontierSketch-v1',
      'origin':'authored after manual proof, not blind discovery','results':serial(out),
      'native_execution':False,'automatic_promotions':0}))
    print('PASS pointwise proof path, relative family hole and two hard-scope separators')

if __name__=='__main__':build()
