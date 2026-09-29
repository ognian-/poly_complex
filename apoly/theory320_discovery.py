"""Six bounded conditional sketches; concrete ASTs are post-proof."""
from theory245_sketch_v3 import Seed,Rule,port
from theory317_discovery import Bounded
from theory295_sketch import serial
from theory257_adjudication import ROOT,install,json_data,file_sha
FAMILIES=[
 ('actual-cycle','Q1',['NamedAlgebraicBundle','LiteralSections'],'ProperRegularSequenceAndChowWitness','FlatCycleTransport','joint'),
 ('closed-interface','Q3',['StratifiedComplex','ClosedMaximalDomains'],'ContinuousTracesAndBoundaryChainMap','ClosedTransmissionComplex','rdic'),
 ('metric-cube','Q4',['ActualTripleLink','PositiveWeights'],'ShuffleAWAndCorrectionHomotopy','EightPeriodMetricFold','fold'),
 ('Chow-reduction','Q5',['LiteralDeckMaps','PointedPoincare'],'CompleteProjectorAndNativeEquivariance','RationalChowReduction','hodge'),
 ('relative-homotopy','Q6',['NamedProjectiveBundle','MetricsTrivialNearSection'],'RelativeFilteredPrimitives','RelativeFFilteredHomotopy','transfer'),
 ('constraint-unfolding','Q7',['LiteralPerturbedConstraints','PositiveMetric'],'EliminationAndReconstruction','ActualBranchClassification','metric')]

def probe(family):
 import importlib
 module=importlib.import_module('theory320_'+family);p=module.fixture();good=module.receive_packet(p)
 if family=='joint':
  other=module.receive_packet({**p,'parameter':'4'});assert not other['cycle_constructed'];assert not good['response_L2_primitive']
 elif family=='metric':
  other=module.receive_packet({**p,'epsilon':'0'});assert other['positive_s_zero_count'] is None
 else:other={'guarded_scope':'see exact proof and hostile unit tests; supplied premises only','proof':'theory320-'+family+'.md'}
 return {'literal_analysis':good,'separator':other,'not_a_global_execution':'Formal missing-input completion is not production of unspecified geometric or analytic inputs'}

def build():
 rows=[]
 for name,q,given,hole,wanted,family in FAMILIES:
  proof='theory320-'+family+'.md';budget=[0]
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
 install('theory320-sketch-feedback.json',json_data({'schema':'Theory320SketchFeedback-v1','families':rows,
   'question_pin':file_sha(ROOT/'theory320-search-questions.json'),'depth':4,'hole_cap':2,'call_cap_per_family':64,
   'exact_receiver_probes':6,'first_origin_discoveries':0,'automatic_promotions':0}))
 print('PASS six guarded sketches and six literal companion analyses')
if __name__=='__main__':build()
