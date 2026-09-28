"""Advisory multi-input chart retains the operator/chain/moment distinctions."""
from theory245_sketch_v3 import Seed,Rule,Constructor,port
from theory295_sketch import serial
from theory257_adjudication import install,json_data

def build():
    def p(sort,obj='supplied-incidence',coefficient='Q'):
        return port(sort,coefficient=coefficient,branch='specified',obj=obj,realization='native')
    seeds=[Seed('frame',p('ProjectionIncidence'),'theory297-rdic.md','written-proof'),
           Seed('chain',p('SourceChain'),'theory297-rdic.md','written-proof')]
    rules=[Rule('ProjectionResolution',(p('ProjectionIncidence'),),p('ExactLinearReconstruction'),
                'operator-frame','theory297-rdic.md','written-theorem',('coisometry',)),
           Rule('CompressedChain',(p('ExactLinearReconstruction'),p('SourceChain'),p('ZeroBoundaryLeakage')),
                p('CompressedChainComplex'),'chain-leakage','theory297-rdic.md','written-theorem',('coisometry',)),
           Rule('MomentPresentation',(p('ExactLinearReconstruction'),p('MomentCompatibility'),p('InverseDependencyRelations')),
                p('NativeMomentComparison'),'moment-guard','theory297-kahler.md','research-recipe',('coisometry',))]
    results={}
    for key,target in [('linear',p('ExactLinearReconstruction')),('chain',p('CompressedChainComplex')),
                       ('moment',p('NativeMomentComparison')),('integral',p('ExactLinearReconstruction',coefficient='Z'))]:
        c=Constructor(seeds,rules,('coisometry',));rows=c.solve(target,depth=4)
        results[key]={'rows':rows,'rejections':c.rejections,'calls':c.calls}
    assert any(not r['holes'] and not r['debt'] for r in results['linear']['rows'])
    for key in ('chain','moment','integral'):
        assert all(r['holes'] or r['debt'] for r in results[key]['rows'])
    c=Constructor(seeds+[Seed('leakage',p('ZeroBoundaryLeakage'),'explicit supplied zero certificate','assumption')],rules,('coisometry',))
    rows=c.solve(p('CompressedChainComplex'),depth=4)
    assert any(not r['holes'] and not r['debt'] for r in rows)
    results['chain_after_explicit_zero_input']={'rows':rows,'rejections':c.rejections,'calls':c.calls}
    install('theory297-sketch.json',json_data({'schema':'Theory297MultiInputSketch-v1',
       'results':serial(results),'origin':'authored after local proofs, not independent discovery',
       'conditional_zero_input_not_supplied_by_actual_hostile':True,'source_record_binding':False,'automatic_promotions':0}))
    print('PASS five proof charts and named missing inputs')

if __name__=='__main__':build()
