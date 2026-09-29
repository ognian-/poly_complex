"""Four receiver-local sketch/feedback investigations after frozen retrieval.

The contract shapes are manual, source-informed questions, not new theorems
discovered by the constructor. Its holes guide explicit probes.
"""
import json,os,tempfile
from dataclasses import replace
from theory245_sketch_v3 import Seed,Rule,Constructor,port
from theory295_sketch import serial
from theory257_adjudication import ROOT,install,json_data,file_sha

class Bounded(Constructor):
    def solve(self,*args,**kwargs):
        if self.calls>=64:raise RuntimeError('Theory316 frozen64-call budget')
        rows=super().solve(*args,**kwargs)
        return [r for r in rows if self.obligation_count(r['holes'],r['substitution'])<=2]

FAMILIES=[
 ('W','Z','relative-terminal-simplex6',('ClosedTerminalCochains','PairCapHomotopies'),
  'SupportedTriplePrimitive','SquareZeroThreeFaceTotalization','theory316-geometry.md'),
 ('M','Z','native-three-state-lattice',('PositiveSchurForm','EmbeddedIntegralLattice'),
  'CongruenceCorrection','IntegralSchurMinimum','theory316-metric.md'),
 ('S','R','weighted-octonionic-law',('FibrewiseNonlinearRepair','PointwiseNeighborhood'),
  'UniformPositiveWeightLowerBound','UniformIntegratedRepair','theory316-rdic.md'),
 ('O','Q','linear-cyclic-polynomial-quotient',('InvariantPolynomialOneForm','PositiveEulerGrading'),
  'ClosednessCertificate','InvariantPolynomialPrimitive','theory316-quotient.md')]

def sketches():
    rows=[]
    for name,coef,obj,provided,hole,out,proof in FAMILIES:
        p=lambda sort,coefficient=coef,carrier=obj:port(sort,coefficient=coefficient,branch='specified',obj=carrier,realization='native')
        seeds=[Seed(name+'-'+s,p(s),proof,'supplied receiver-local premise') for s in provided]
        rule=Rule(name+'-conditional-completion',tuple(p(s) for s in (*provided,hole)),p(out),
             'guarded-multi-input-completion',proof,'manual reviewed conditional mathematical contract')
        c=Bounded(seeds,[rule]);before=c.solve(p(out),depth=3)
        assert before and all(r['holes'] for r in before)
        if name=='W':
            from theory316_geometry import receive_packet,fixture
            probe=receive_packet(fixture());positive=True
            reason='literal supported cone primitive repairs the triple defect; changed simplex receiver explicitly retained'
        elif name=='M':
            from theory316_metric import schur
            probe=schur({'coefficient':'Z','receiver':'native-first-coordinate-integral-Schur','retained':[1,0]})
            assert probe['arithmetic_correction']=='16/3';positive=True
            reason='actual modulo3 congruence supplies lost arithmetic energy'
        elif name=='S':
            from theory316_rdic import certificate
            cert=certificate();probe={'squared_distance_to_defect_ratio':cert['weighted_failure_squared_ratio'],
               'weight':'u on(0,t)','positive_essential_infimum':False}
            positive=False;reason='no such lower-bound producer for this weight; exact concentrating family refutes uniform repair'
        else:
            from theory316_quotient import receive_packet,fixture
            probe=receive_packet(fixture());positive=probe['closed']
            reason='Euler primitive constructed from actual closed invariant polynomial one-form; logarithmic/characteristic-p cases excluded'
        after_seeds=seeds+([Seed(name+'-checked-hole',p(hole),proof,'main receiver-local checked premise')] if positive else [])
        c2=Bounded(after_seeds,[rule]);after=c2.solve(p(out),depth=3)
        assert any(not r['holes'] and not r['debt'] for r in after)==positive
        bad=Seed(name+'-wrong-coeff',p(hole,coefficient='F2'),proof,'hostile actual coefficient mismatch')
        c3=Bounded(seeds+[bad],[rule]);hostile=c3.solve(p(out),depth=3)
        assert not any(not r['holes'] and not r['debt'] for r in hostile)
        rows.append({'family':name,'before':serial(before),'probe':probe,'feedback':reason,
          'after':serial(after),'positive_completion':positive,
          'hostile':serial(hostile),'hard_rejections':serial(c3.rejections),
          'constructor_calls':[c.calls,c2.calls,c3.calls],
          'proof':{'path':proof,'sha256':file_sha(ROOT/proof)},
          'first_origin':'manual/source-informed mechanism question; chart executed after proof; no first-origin discovery credit'})
    install('theory316-sketch-feedback.json',json_data({'schema':'Theory316SketchFeedback-v1','families':rows,
      'question_source':{'path':'theory316-search-questions.json','sha256':file_sha(ROOT/'theory316-search-questions.json')},
      'exact_receiver_probes':4,'family_limit':4,'depth':3,'hole_cap':2,'call_cap_per_constructor':64,
      'first_origin_discoveries':0,'automatic_promotions':0}))
    print('PASS four typed investigations, three completions and one native separator')

def charts():
    from atlas_search_driver_v3 import CoherentAdaptiveAtlasSearchDriver,AtlasSearchQueryV3
    cfg=json.loads((ROOT/'theory316-search-questions.json').read_text())['configuration']
    driver=CoherentAdaptiveAtlasSearchDriver(ROOT,cfg['atlas'],cache_dir=os.path.join(tempfile.gettempdir(),'t316-chart'))
    inquiries=[('W',['t148-work-6350','t149-work-6568'],['coherence','triple']),
      ('M',['t146-result-22','t158s-work-8341'],['lattice','Schur']),
      ('S',['t132-work-4140','t282-coord-free-corners'],['spectral','trace']),
      ('O',['t140-work-5065','t151-work-6922'],['differential','residue'])]
    rows=[]
    try:
        for name,ids,tokens in inquiries:
            arms=[]
            for hops in (0,2):
                raw={'name':'T316-'+name+'-source-neighborhood','required_tokens':[],
                  'optional_tokens':tokens,'channels':[[i] for i in ids],'hops':hops,
                  'beam_width':4,'top_per_channel':2,'chart_candidates':2,'max_inputs':2,
                  'seek_residuals':True,'mask_labels':True,'max_relaxed_axes':2}
                result=driver.run(AtlasSearchQueryV3.from_dict(raw))
                arms.append({'hops':hops,'query':raw,'result':result})
            rows.append({'family':name,'arms':arms})
            print('chart',name,flush=True)
    finally:driver.close()
    install('theory316-multiscale-charts.json',json_data({'schema':'Theory316MultiscaleCharts-v1',
      'configuration':cfg,'questions':rows,'adapter_registry_empty':True,
      'relaxation_scope':'two-axis ceiling, but no fabricated adapters; empty registry does not authorize repairs',
      'chronology':'source-selected exploratory neighborhood supplement, not a second blind ranking trial',
      'automatic_promotions':0}))

if __name__=='__main__':
    import sys
    charts() if '--charts' in sys.argv else sketches()
