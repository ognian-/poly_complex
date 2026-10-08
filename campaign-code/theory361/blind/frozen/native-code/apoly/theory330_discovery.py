"""Bounded missing-producer sketches with retained typed hostile projections."""
from theory245_sketch_v3 import Seed,Rule,port
from theory317_discovery import Bounded
from theory295_sketch import serial
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory330_services import verify

FAMILIES=(
 ('actual-Chow-projector','Q1','geometry','correspondence','ActualProductCycles','ChowCompositionPremises','AlgebraicIdempotent','Q'),
 ('scroll-chamber','Q2','geometry','sections','ActualScrollBundle','FixedComponentMultiplicity','NativeSections','Q'),
 ('cover-Fitting','Q3','work2',None,'ActualMarkedTorusMap','LaurentCoverCoefficients','FullFittingSupport','Z'),
 ('cut-finite-part','Q4','hodge','cut','MarkedCutPrimitive','MatchedSideConstants','CutFinitePart','C'),
 ('triple-comparison','Q5','hodge','comparison','PointedIntegrationDefect','ActualContractionComparison','NativeTripleFiller','Q'),
 ('Dirichlet-forcing','Q6','metric','dirichlet-forcing','ActualPatchForcing','H01CoerciveReceiver','WeakDirichletSolution','R'),
 ('observable-gauge','Q7','metric','overlap-observability','LocalGaugeEstimates','CoerciveOverlapObservations','ReconciledGauge','R'),
 ('polynomial-fracture','Q8','completion','polynomial-fracture','RestrictedProduct','LaurentPolynomialBranch','OriginalModulePullback','F2'),
 ('all-degree-PDE','Q9','geometry','PDE','ActualSmoothCubic','RegularGradientInduction','DistinguishedRoot','Q'),
 ('derived-stationary','Q8','completion','roos','StationaryInjectiveStages','RoosConnectingMap','DerivedLimitDebt','F2'))

def build():
    verify();rows=[]
    for name,q,family,mode,start,missing,target,coef in FAMILIES:
        proof='theory330-'+family+'.md';budget=[0]
        def p(s,c=coef):return port(s,coefficient=c,branch='marked',obj=family,
                                      realization='actual scoped receiver; no broad promotion')
        seed=Seed(name+'-input',p(start),proof,'supplied native input')
        rule=Rule(name,(p(start),p(missing)),p(target),'guarded-construction',proof,'main-reviewed local argument')
        before=Bounded([seed],[rule],budget=budget).solve(p(target),depth=4)
        after=Bounded([seed,Seed(name+'-producer',p(missing),proof,'manual native premises')],[rule],budget=budget).solve(p(target),depth=4)
        hostile_engine=Bounded([seed,Seed(name+'-wrong',p(missing,'wrong-coefficient'),proof,'hostile')],[rule],budget=budget)
        hostile=hostile_engine.solve(p(target),depth=4)
        assert before and all(r['holes'] for r in before)
        assert any(not r['holes'] and not r['debt'] for r in after)
        assert not any(not r['holes'] and not r['debt'] for r in hostile)
        assert budget[0]<=64
        module=__import__('theory330_'+family);packet=module.fixture(mode) if mode else module.fixture()
        rows.append({'family':name,'frozen_question':q,'origin_family':family,
             'before':serial(before),'after':serial(after),'hostile':serial(hostile),
             'hard_rejections':serial(hostile_engine.rejections),'calls':budget[0],
             'exact_probe':module.receive_packet(packet),
             'proof':{'path':proof,'sha256':file_sha(ROOT/proof)},
             'feedback':'actual missing premise supplied; broader global residual unchanged',
             'concrete_AST_pre_proof':False,'first_origin_discovery':False,'record_binding':False})
    install('theory330-sketch-feedback-v1.json',json_data({'schema':'Theory330SketchFeedback-v1',
        'families':rows,'depth':4,'hole_cap':2,'call_cap':64,
        'question_pin':file_sha(ROOT/'theory330-search-questions.json'),'automatic_promotions':0}))
    print('PASS bounded sketches',len(rows))
if __name__=='__main__':build()
