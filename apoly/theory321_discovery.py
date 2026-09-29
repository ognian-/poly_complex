"""Six bounded conditional sketches; concrete ASTs are post-proof."""
from theory245_sketch_v3 import Seed,Rule,port
from theory317_discovery import Bounded
from theory295_sketch import serial
from theory257_adjudication import ROOT,install,json_data,file_sha
FAMILIES=[
 ('flat-collision','Q2',['ActualEllipticSections','NonregularFibre'],'SaturationAndNormalCrossingCharts','FlatSpecialCycle','joint'),
 ('trace-domain','Q3',['StratifiedComplex','ClosedMaximalDomains'],'SurjectiveActualTraceRelations','ClosedInvariantDomain','rdic'),
 ('filtered-cube','Q5',['ActualTripleLink','WeightedGauges'],'SmoothEdgeFormsAndHolomorphicInterpolation','PeriodRealizingCube','fold'),
 ('Gaussian-Chow','Q10',['ActualPointedChannels','IntegerEllipticMaps'],'NativeChowRelationsAndCompleteProjector','GaussianCycleTransport','hodge'),
 ('atomic-spectrum','Q8',['DiffuseCollision','LocalNilpotentAlgebra'],'SuppliedPositiveTracialAtomAndOperator','MultiplicitySpectralReceiver','atomic'),
 ('metric-transport','Q7',['ActualPerturbedConstraints','PositiveMetric'],'SignedReconstructionAndParameterMeasure','ResolvedMetricCertificate','metric')]

def probe(family):
 import importlib
 module=importlib.import_module('theory321_'+family);p=module.fixture();good=module.receive_packet(p)
 if family=='joint':
  assert not good['naive_fibre_pure'];other={'flat_closure_not_naive_fibre':True}
 elif family=='metric':
  other=module.receive_packet({**p,'s':'1'});assert other['metric_delta'] is None
 else:other={'guarded_scope':'see exact proof and hostile unit tests; supplied premises only','proof':'theory321-'+family+'.md'}
 return {'literal_analysis':good,'separator':other,'not_a_global_execution':'Formal missing-input completion is not production of unspecified geometric or analytic inputs'}

def build():
 rows=[]
 for name,q,given,hole,wanted,family in FAMILIES:
  proof='theory321-'+family+'.md';budget=[0]
  def p(s,c='Q'):return port(s,coefficient=c,branch='addressed',obj=family,realization='supplied receiver with named analytic premises')
  seeds=[Seed(name+s,p(s),proof,'conditional actual input') for s in given]
  rule=Rule(name,tuple(p(s) for s in given+[hole]),p(wanted),'guarded-construction',proof,'main-reviewed conditional written argument')
  a=Bounded(seeds,[rule],budget=budget);before=a.solve(p(wanted),depth=4);assert before and all(x['holes'] for x in before)
  b=Bounded(seeds+[Seed(name+'premise',p(hole),proof,'manually supplied named case, not generic runtime producer')],[rule],budget=budget)
  after=b.solve(p(wanted),depth=4);assert any(not x['holes'] and not x['debt'] for x in after)
  c=Bounded(seeds+[Seed(name+'wrong',p(hole,'F2'),proof,'hostile coefficient')],[rule],budget=budget)
  hostile=c.solve(p(wanted),depth=4);assert not any(not x['holes'] and not x['debt'] for x in hostile)
  assert a.calls+b.calls+c.calls==budget[0]<=64
  rows.append({'family':name,'origin_family':family,'frozen_question':q,'given':given,'wanted':wanted,'missing_input':hole,
    'before':serial(before),'after':serial(after),'hostile':serial(hostile),'hard_rejections':serial(c.rejections),
    'exact_probes':probe(family),'total_recursive_calls':budget[0],'proof':{'path':proof,'sha256':file_sha(ROOT/proof)},
    'feedback':'Named premise closes this conditional case only; changed coefficient rejects; realization flags remain separate.',
    'first_origin':'manual post-proof AST; semantic question pre-proof; no autonomous discovery'})
 install('theory321-sketch-feedback.json',json_data({'schema':'Theory321SketchFeedback-v1','families':rows,
   'question_pin':file_sha(ROOT/'theory321-search-questions.json'),'depth':4,'hole_cap':2,'call_cap_per_family':64,
   'exact_receiver_probes':6,'first_origin_discoveries':0,'automatic_promotions':0}))
 print('PASS six guarded sketches and six literal companion analyses')
if __name__=='__main__':build()
