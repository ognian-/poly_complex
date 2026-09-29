"""Frozen semantic questions, post-proof bounded sketches and honest feedback.

This is a manually supplied contract experiment, not autonomous discovery.
The 64-call bound is shared across all stages in each family.
"""
import json,os,tempfile
from copy import deepcopy
from theory245_sketch_v3 import Seed,Rule,Constructor,port
from theory295_sketch import serial
from theory257_adjudication import ROOT,install,json_data,file_sha

class Bounded(Constructor):
    def __init__(self,*args,budget,**kwargs):
        super().__init__(*args,**kwargs);self.budget=budget
    def solve(self,*args,**kwargs):
        if self.budget[0]>=64:raise RuntimeError('shared family call budget exhausted')
        self.budget[0]+=1
        rows=super().solve(*args,**kwargs)
        return [r for r in rows if self.obligation_count(r['holes'],r['substitution'])<=2]

DETAILS={
 'chart-fold':('OverlapIntertwiningAndRegularity','theory317-charts.md'),
 'weighted-repair':('PositiveEssentialWeightLowerBound','theory317-spectral.md'),
 'primitive-glue':('VanishingPeriodClass','theory317-quotient.md'),
 'integer-elimination':('CompleteCongruenceAndMinimizerData','theory317-metric.md')}

def probes(name):
    if name=='chart-fold':
        from theory317_charts import receive_packet,fixture,gaussian,metric,projection_first,enc
        p=fixture();good=receive_packet(p);bad=deepcopy(p)
        z=[gaussian(v) for v in p['homogeneous']]
        bad['tangent_projections']=enc([projection_first(metric(z,i)) for i in range(3)])
        hostile=receive_packet(bad)
        assert good['positive_orthogonal_fibre_projection'] and not hostile['supplied_fibre_projections_compatible']
        return {'positive_fibre':good,'equal_rank_hostile':hostile},True,(
          'Fibre compatibility is necessary, not a global tangent splitting. The main-reviewed global tautological formula supplies a separate global positive witness; the conditional sketch requires the overlap identity on every point, not one tested fibre.')
    if name=='weighted-repair':
        from theory317_spectral import receive_packet,fixture
        good=receive_packet({**fixture(),'exponent':'0'})
        bad=receive_packet({**fixture(),'family':'flat','exponent':'1'})
        assert good['uniform_integrated_repair'] and not bad['uniform_integrated_repair']
        return {'constant_positive':good,'flat_separator':bad},True,(
          'Constant weight closes the conditional rule. The frozen arbitrary-weight question is not universally positive: a localized perturbation refutes uniform repair for flat and positive-power weights. Kernel rank does not detect this failure.')
    if name=='primitive-glue':
        from theory317_quotient import receive_packet,fixture
        good=receive_packet(fixture())
        bad=receive_packet({**fixture(),'terms':[{'exponent':[0,0],'coefficients':[1,0]}]})
        assert good['global_primitive_exists'] and not bad['global_primitive_exists']
        return {'residue_free':good,'logarithmic_separator':bad},True,(
          'For the declared finite-isogeny Laurent receiver, all residues vanish iff the global primitive exists. A closed descended dlog form has local primitives but a nonzero period; no universal local-to-global upgrade.')
    from theory317_metric import receive_packet,fixture
    one=receive_packet(fixture());period=receive_packet({**fixture(),'boundary':22})
    assert one['correction']!='0' and period['correction']=='0'
    return {'nonzero_residue':one,'zero_residue':period},True,(
      'Both elimination orders agree only after retaining complete mod3/mod5 branches and their induced mod22 correction; continuous Schur energy alone is too small at boundary1.')

def sketches():
    deck=json.loads((ROOT/'theory317-prospective-questions.json').read_text());results=[]
    for f in deck['families']:
        name=f['id'];hole,proof=DETAILS[name];axes=f['axes'];budget=[0]
        # The original operator_domain/realization names are semantic annotations,
        # not silently invented V3 retrieval axes. Here they are port context.
        obj=axes['carrier']+'|'+axes['operator_domain']+'|'+axes['variance']
        def p(sort,coef=axes['coefficient']):
            return port(sort,coefficient=coef,branch='explicit',obj=obj,realization=axes['realization'])
        seeds=[Seed(name+'-'+s,p(s),proof,'conditional supplied premise') for s in f['given']]
        rule=Rule(name+'-reviewed-completion',tuple(p(s) for s in (*f['given'],hole)),p(f['wanted']),
          'guarded-multi-input-construction',proof,'main-reviewed conditional theorem')
        c=Bounded(seeds,[rule],budget=budget);before=c.solve(p(f['wanted']),depth=3)
        assert before and all(r['holes'] for r in before)
        probe,positive,feedback=probes(name)
        supplied=Seed(name+'-reviewed-premise',p(hole),proof,'main-proved supplied positive example; not inferred from retrieval')
        c2=Bounded(seeds+[supplied],[rule],budget=budget);after=c2.solve(p(f['wanted']),depth=3)
        assert any(not r['holes'] and not r['debt'] for r in after)
        # A same-sort but incompatible coefficient is not promoted to a hole.
        wrong=Seed(name+'-bad-coefficient',p(hole,coef='F2'),proof,'hostile coefficient mismatch')
        c3=Bounded(seeds+[wrong],[rule],budget=budget);hostile=c3.solve(p(f['wanted']),depth=3)
        assert not any(not r['holes'] and not r['debt'] for r in hostile)
        assert sum([c.calls,c2.calls,c3.calls])==budget[0]<=64
        results.append({'family':name,'axes':axes,'before':serial(before),'after':serial(after),
          'probe':probe,'feedback':feedback,'positive_completion':positive,
          'hostile':serial(hostile),'hard_rejections':serial(c3.rejections),
          'constructor_calls':[c.calls,c2.calls,c3.calls],'total_calls':budget[0],
          'proof':{'path':proof,'sha256':file_sha(ROOT/proof)},
          'first_origin':'pre-proof semantic question; manually designed post-proof executable contract; no first-origin search theorem'})
    install('theory317-sketch-feedback.json',json_data({'schema':'Theory317SketchFeedback-v1',
      'families':results,'question_deck_sha256':file_sha(ROOT/'theory317-prospective-questions.json'),
      'depth':3,'hole_cap':2,'call_cap_per_family_all_stages':64,'exact_receiver_probes':8,
      'universal_positive_answers':False,'first_origin_discoveries':0,'automatic_promotions':0}))
    print('PASS four guarded feedback families, eight exact probes',flush=True)

def charts():
    from atlas_search_driver_v3 import CoherentAdaptiveAtlasSearchDriver,AtlasSearchQueryV3
    cfg=json.loads((ROOT/'theory317-search-questions.json').read_text())['configuration']
    source=json.loads((ROOT/'theory317-source-adjudication.json').read_text())['contacts']
    # Exact IDs are selected from the frozen source queue, not invented overlays.
    inquiries=[('chart-fold',['P572','T119-OPEN-BASIS-DIAGONAL-COCYCLE'],['overlap','Hermitian']),
      ('weighted-repair',['t132-work-4140','t132-work-4147'],['spectral','trace']),
      ('primitive-glue',['P6229','t131-h-bridge-09'],['primitive','period']),
      ('integer-elimination',['t146-result-22','RTOK-0043'],['lattice','Schur'])]
    deck=json.loads((ROOT/'theory317-prospective-questions.json').read_text())
    driver=CoherentAdaptiveAtlasSearchDriver(ROOT,cfg['atlas'],cache_dir=os.path.join(tempfile.gettempdir(),'t317-chart'))
    results=[]
    try:
      for name,ids,tokens in inquiries:
        # Driver includes atlas IDs, not grammar-only P addresses. Preserve omitted
        # grammar hits and a reason rather than invent atlas-to-port bindings.
        actual=[i for i in ids if driver._exists(i)];missing=[i for i in ids if i not in actual]
        f=next(x for x in deck['families'] if x['id']==name);a=f['axes']
        axes={k:a[k] for k in ('carrier','coefficient','variance')}
        axes['receiver']=a['operator_domain']+'|'+a['realization']
        arms=[]
        for strict in (False,True):
          raw={'name':'T317-'+name+('-typed' if strict else '-lexical-neighborhood'),
            'required_tokens':[],'optional_tokens':tokens,'channels':[[i] for i in actual],
            'hops':2,'beam_width':4,'top_per_channel':2,'chart_candidates':2,'max_inputs':2,
            'seek_residuals':True,'mask_labels':True,'max_relaxed_axes':2,
            'axes':axes if strict else {}}
          arms.append({'query':raw,'result':driver.run(AtlasSearchQueryV3.from_dict(raw))})
        results.append({'family':name,'arms':arms,'absent_atlas_ids':missing,
          'missing_reason':'grammar-only or absent historical atlas address; not repaired by lexical similarity'})
        print('chart',name,flush=True)
    finally:driver.close()
    install('theory317-multiscale-charts.json',json_data({'schema':'Theory317MultiscaleCharts-v1',
      'configuration':cfg,'questions':results,'adapter_registry_empty':True,
      'axes_used':['carrier','coefficient','variance','receiver'],
      'operator_domain_and_realization':'encoded in receiver, not claimed native V3 axes',
      'scope':'source-informed diagnostic; two-axis relaxation ceiling grants no adapter in an empty registry',
      'chronology':'not independent blind evaluation; exact native proof services remain separate from metadata chart matching',
      'automatic_promotions':0}))

if __name__=='__main__':
    import sys
    charts() if '--charts' in sys.argv else sketches()
