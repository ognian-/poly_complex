"""Four bounded, manually shaped construction sketches and exact feedback."""
from copy import deepcopy
from theory245_sketch_v3 import Seed, Rule, port
from theory317_discovery import Bounded
from theory295_sketch import serial
from theory257_adjudication import ROOT, install, json_data, file_sha

FAMILIES=[
 ('module-filling','Q2',['ActualClosedCycle','SquareZeroModuleComplex'],
  'PositiveEssentialWeightLowerBound','UniformReducedZeroFilling','right-A-module/L2','theory318-rdic.md'),
 ('metric-repair','Q4',['NativeQuarticGram','ExactCoefficientMap'],
  'RightInverseWithPositiveReserve','RepairedPositiveMetricCertificate','real-ruler-local-jet','theory318-ruler.md'),
 ('primitive-glue','Q10',['ActualLogarithmCover','LocalPrimitiveConstants'],
  'VanishingAddressedOverlapPeriod','GlobalConstantCorrection','constant-module-over-Cstar','theory318-overlap.md'),
 ('two-boundary-minimum','Q9',['ActualPositiveIntegralGram','BoundaryVector'],
  'CompleteQuotientLatticeAndMinimizers','OrderIndependentIntegralResponse','Z2-boundary-lattice','theory318-metric.md'),
]

def probe(name):
    if name=='module-filling':
        from theory318_rdic import example_packet, receive_packet
        p=example_packet();p['weight_exponent']='0';good=receive_packet(p)
        bad=receive_packet({**p,'weight_exponent':'1/2'})
        assert good['uniform_minimal_filling_bound'] and not bad['test_cycle_L2_primitive_exists']
        return {'positive':good,'separator':bad},'A supplied constant-weight complex fills reduced-zero cycles; at a=1/2 the same trace ranks hide a nonintegrable primitive. No universal reduced-to-actual bridge.'
    if name=='metric-repair':
        from theory318_ruler import example_packet, receive_packet
        p=example_packet();good=receive_packet(p);bad={**p,'certified_floor':'10'}
        try:receive_packet(bad)
        except ValueError as e:reason=str(e)
        else:raise AssertionError('false positive floor accepted')
        return {'positive':good,'hostile':bad,'rejection':reason},'Exact repair is accepted only with actual Sylvester positivity and reserve. The three-point sphere kernel is not an available target producer.'
    if name=='primitive-glue':
        from theory318_overlap import fixture,receive_packet
        good=receive_packet({**fixture(),'overlap_defect':['1','1']});bad=receive_packet(fixture())
        assert good['global_primitive_correction_exists'] and not bad['global_primitive_correction_exists']
        return {'positive':good,'actual_log_separator':bad},'Two addressed components, not their collapsed edge, decide filling. The actual logarithm retains period1 and finite covers multiply it.'
    from theory318_metric import fixture,receive_packet
    good=receive_packet(fixture());zero=receive_packet({**fixture(),'boundary':[0,0]})
    assert good['correction']!='0' and zero['correction']=='0'
    return {'nonzero_quotient':good,'zero_quotient':zero},'Both elimination orders retain all minimizers in the 704-class quotient. A scalar correction period is inadequate; continuous Schur elimination is a different receiver.'

def build():
    rows=[]
    for name,q,given,hole,wanted,obj,proof in FAMILIES:
        budget=[0]
        def p(sort,coef='Q'):return port(sort,coefficient=coef,branch='addressed',obj=obj,realization='supplied literal receiver')
        seeds=[Seed(name+'-'+s,p(s),proof,'explicit conditional coinput') for s in given]
        rule=Rule(name+'-conditional',tuple(p(s) for s in given+[hole]),p(wanted),
          'guarded-multi-input-construction',proof,'written main-reviewed conditional argument')
        a=Bounded(seeds,[rule],budget=budget);before=a.solve(p(wanted),depth=3)
        assert before and all(x['holes'] for x in before)
        data,feedback=probe(name)
        supplied=Seed(name+'-positive-instance',p(hole),proof,'manually adjudicated positive instance only')
        b=Bounded(seeds+[supplied],[rule],budget=budget);after=b.solve(p(wanted),depth=3)
        assert any(not x['holes'] and not x['debt'] for x in after)
        wrong=Seed(name+'-wrong-coefficient',p(hole,'F2'),proof,'hard hostile')
        c=Bounded(seeds+[wrong],[rule],budget=budget);hostile=c.solve(p(wanted),depth=3)
        assert not any(not x['holes'] and not x['debt'] for x in hostile)
        assert sum([a.calls,b.calls,c.calls])==budget[0]<=64
        rows.append({'family':name,'frozen_question':q,'given':given,'wanted':wanted,'missing_input':hole,
          'before':serial(before),'after':serial(after),'hostile':serial(hostile),'hard_rejections':serial(c.rejections),
          'exact_probes':data,'feedback':feedback,'total_recursive_calls':budget[0],
          'proof':{'path':proof,'sha256':file_sha(ROOT/proof)},
          'first_origin':'semantic questions frozen first; manually designed post-proof contracts and exact receiver tests, not autonomous discovery'})
    install('theory318-sketch-feedback.json',json_data({'schema':'Theory318SketchFeedback-v1',
      'families':rows,'question_pin':file_sha(ROOT/'theory318-search-questions.json'),
      'depth':3,'hole_cap':2,'call_cap_per_family':64,'exact_receiver_probes':8,
      'first_origin_discoveries':0,'automatic_promotions':0}))
    print('PASS four guarded sketches, eight exact probes')

if __name__=='__main__':build()
