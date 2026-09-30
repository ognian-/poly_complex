"""Residual-directed sketches retain missing native producers, not source casts."""
from theory245_sketch_v3 import Seed,Rule,port
from theory317_discovery import Bounded
from theory295_sketch import serial
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory329_services import verify,DEPENDENCY_PATH,DEPENDENCY_SHA
from theory329_runtime_revision import ACTIVATION_PATH,SKETCH_FEEDBACK_PATH
FAMILIES=[
 ('scroll-span','Q1','PolynomialIdeal','PinnedSmoothCubicAndNormalComparison','ProducedSpanClass','scroll','Q'),
 ('native-section-trace','Q3','ProperSectionPencil','OrientedReducedSemialgebraicTrace','NativeFiveChain','work2','Z'),
 ('marked-chain-refinement','Q4','ActualMarkedGraph','TransverseFibreCapAndAffineHomotopy','NativeCapPushChain','marked','Z'),
 ('closed-period-cut','Q5','ActualKummerAbelCut','MeromorphicProductPrimitive','ClosedPeriodAndBoundaryPoleCertificate','hodge','C'),
 ('native-prefix-homotopy','Q6','NativeBarSDR','TensorHbarRhatComparison','HigherAnchorCoherence','hodge','Q'),
 ('singular-product-homotopy','Q7','PointedDomainIntegration','RadialContractionProductDefect','FirstHigherComparison','hodge','Q'),
 ('actual-patch-Green','Q8','ChangedA1Metric','SupportedPotentialNativeLaplacian','SupportedRangeGreen','metric','R'),
 ('completion-fracture','Q9','NativeTraceSkyscraper','CommonDenominatorLocalizedBranch','RawCoefficientPullback','completion','F2')]
def probe(family,name):
    if family=='marked':
        from theory329_work2 import receive_packet,fixture
        return receive_packet(fixture('marked'))
    module=__import__('theory329_'+family)
    mode={'hodge':{'closed-period-cut':'regulator','native-prefix-homotopy':'relative','singular-product-homotopy':'integration'}[name]
          if family=='hodge' else None,'completion':'puncture'}.get(family)
    p=module.fixture(mode) if mode else module.fixture()
    return module.analysis(p) if family=='hodge' else module.receive_packet(p)
def build():
    verify();rows=[]
    for name,q,given,hole,wanted,family,coef in FAMILIES:
        proof='theory329-'+('work2' if family=='marked' else family)+'.md';budget=[0]
        def p(s,c=None):return port(s,coefficient=coef if c is None else c,branch='marked',obj=family,
                                    realization='actual reviewed receiver and native supplied maps')
        seeds=[Seed(name+'-input',p(given),proof,'supplied native input')]
        rule=Rule(name,(p(given),p(hole)),p(wanted),'guarded-construction',proof,'reviewed actual local construction')
        before=Bounded(seeds,[rule],budget=budget).solve(p(wanted),depth=4)
        after=Bounded(seeds+[Seed(name+'-producer',p(hole),proof,'manual producer')],[rule],budget=budget).solve(p(wanted),depth=4)
        bad=Bounded(seeds+[Seed(name+'-wrong',p(hole,'F3'),proof,'wrong coefficient')],[rule],budget=budget)
        hostile=bad.solve(p(wanted),depth=4)
        assert before and all(r['holes'] for r in before)
        assert any(not r['holes'] and not r['debt'] for r in after)
        assert not any(not r['holes'] and not r['debt'] for r in hostile)
        assert budget[0]<=64
        rows.append({'family':name,'origin_family':family,'coefficient_profile':coef,'frozen_question':q,
            'before':serial(before),'after':serial(after),'hostile':serial(hostile),
            'hard_rejections':serial(bad.rejections),'total_recursive_calls':budget[0],
            'proof':{'path':proof,'sha256':file_sha(ROOT/proof)},'exact_probes':probe(family,name),
            'record_binding':False,'feedback':'Supply the actual missing native input; retained broader residual is not erased.',
            'first_origin':'manual, blind-independent and source-conditioned mathematics; post-proof AST'})
    verify()
    install(SKETCH_FEEDBACK_PATH,json_data({'schema':'Theory329SketchFeedback-v2','families':rows,
       'question_pin':file_sha(ROOT/'theory329-search-questions.json'),'depth':4,'hole_cap':2,
       'call_cap_per_family':64,'first_origin_discoveries':0,
       'runtime_dependencies':{'path':DEPENDENCY_PATH,'sha256':DEPENDENCY_SHA},
       'runtime_activation':{'path':ACTIVATION_PATH,'sha256':file_sha(ROOT/ACTIVATION_PATH)},
       'producer':{'path':'apoly/theory329_discovery.py','sha256':file_sha(ROOT/'apoly/theory329_discovery.py')},
       'supersedes_incomplete_runtime_receipt':{'path':'theory329-sketch-feedback.json',
                                            'sha256':file_sha(ROOT/'theory329-sketch-feedback.json')},
       'reexecution_reason':'fresh review detected missing flattened inherited direct-service guard',
       'mathematical_claims_changed':False,'automatic_promotions':0}))
    print('PASS bounded residual-directed sketches v2',len(rows))
if __name__=='__main__':build()
