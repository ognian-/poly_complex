"""Four bounded conditional sketches; concrete ASTs are post-proof."""
from theory245_sketch_v3 import Seed,Rule,port
from theory317_discovery import Bounded
from theory295_sketch import serial
from theory257_adjudication import ROOT,install,json_data,file_sha
FAMILIES=[
 ('star-metric-transport','Q4',['FiniteFlatStarFamily','RegularMultiplication'],'UniformPositiveMetricAndFixedTrace','ControlledTraceComparison','specialization'),
 ('spectral-response','Q6',['ClosedSingularPair','NestedTrialSpace'],'CertifiedIsolationAndHeatTail','ResponseAndHeatCertificate','rdic'),
 ('native-relative-gauge','Q3',['AlgebraicMarkedPair','RelativeCechCone'],'BifilteredGaugeHomotopy','NativeRelativeComparison','fold'),
 ('projected-residue','Q1',['ResolvedK3Boundary','NearbyDivisorLattice'],'PositiveHodgePlaneProjection','ResidueBoundWithEffectiveDebt','hodge')]
def probe(family):
 import importlib
 module=importlib.import_module('theory324_'+family);p=module.fixture();good=(module.analysis if family=='rdic' else module.receive_packet)(p)
 if family=='specialization':
  other=module.receive_packet({**p,'parameter':'0'})
  assert good['fibre_kernel_trace']=='1/4' and other['fibre_kernel_trace']=='3/4'
 else:other={'guarded_scope':'inspect inner residual flags; no generic missing producer','proof':'theory324-'+family+'.md'}
 return {'literal_analysis':good,'separator':other,'not_a_global_execution':'conditional completion does not produce unspecified geometric or analytic premises'}
COEFFICIENTS={'specialization':'Q-to-C','rdic':'finite-Hilbert-fibre-pM_n(C)','fold':'Q-Betti-and-Q-deRham-compared-over-C','hodge':'Q'}

def build():
 rows=[]
 for name,q,given,hole,wanted,family in FAMILIES:
  proof='theory324-'+family+'.md';budget=[0]
  def p(s,c=None):return port(s,coefficient=COEFFICIENTS[family] if c is None else c,branch='addressed',obj=family,realization='supplied receiver with named analytic premises')
  seeds=[Seed(name+s,p(s),proof,'conditional actual input') for s in given]
  rule=Rule(name,tuple(p(s) for s in given+[hole]),p(wanted),'guarded-construction',proof,'main-reviewed conditional written argument')
  a=Bounded(seeds,[rule],budget=budget);before=a.solve(p(wanted),depth=4);assert before and all(x['holes'] for x in before)
  b=Bounded(seeds+[Seed(name+'premise',p(hole),proof,'manually supplied named case, not generic runtime producer')],[rule],budget=budget)
  after=b.solve(p(wanted),depth=4);assert any(not x['holes'] and not x['debt'] for x in after)
  c=Bounded(seeds+[Seed(name+'wrong',p(hole,'F2'),proof,'hostile coefficient')],[rule],budget=budget)
  hostile=c.solve(p(wanted),depth=4);assert not any(not x['holes'] and not x['debt'] for x in hostile)
  assert a.calls+b.calls+c.calls==budget[0]<=64
  rows.append({'family':name,'origin_family':family,'coefficient_profile':COEFFICIENTS[family],'record_binding':False,'frozen_question':q,'given':given,'wanted':wanted,'missing_input':hole,
    'before':serial(before),'after':serial(after),'hostile':serial(hostile),'hard_rejections':serial(c.rejections),
    'exact_probes':probe(family),'total_recursive_calls':budget[0],'proof':{'path':proof,'sha256':file_sha(ROOT/proof)},
    'feedback':'Named premise closes this conditional case only; changed coefficient rejects; realization flags remain separate.',
    'first_origin':'manual post-proof AST; semantic question pre-proof; no autonomous discovery'})
 install('theory324-sketch-feedback.json',json_data({'schema':'Theory324SketchFeedback-v1','families':rows,
   'question_pin':file_sha(ROOT/'theory324-search-questions.json'),'depth':4,'hole_cap':2,'call_cap_per_family':64,
   'exact_receiver_probes':4,'first_origin_discoveries':0,'automatic_promotions':0}))
 print('PASS four guarded sketches and four literal companion analyses')
if __name__=='__main__':build()
