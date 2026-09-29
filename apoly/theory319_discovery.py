"""Six bounded conditional sketches; concrete ASTs are post-proof."""
from theory245_sketch_v3 import Seed,Rule,port
from theory317_discovery import Bounded
from theory295_sketch import serial
from theory257_adjudication import ROOT,install,json_data,file_sha
FAMILIES=[
 ('module-totalization','Q1',['ActualWeightedCochain','OpenConstantRankStrata'],'InvariantDenseCoreAndFlatConnection','ClosedMinimalTotalization','rdic'),
 ('period-fold','Q8',['AddressedEdges','PositiveMetric'],'RetainedPeriodInverse','MetricCochainIsomorphism','fold'),
 ('triple-support','Q3',['ActualSixChain','SupportedThomCochains'],'BoundaryAdmissibilityAndCorrectionCube','IntegralTripleComparison','geometry'),
 ('changed-Chow','Q7',['LiteralNativeCurveMaps','PointedPoincareProjector'],'ActualDegreeTwoIsogenyWithTranslations','FourChannelChowTransport','hodge'),
 ('filtered-homotopy','Q5',['TwoComplexFilteredCurvatures','NamedProjectiveBundle'],'FilteredPrimitiveAndCohomologyInjection','FFilteredEndpointHomotopy','transfer'),
 ('Chern-producer','Q9',['SuppliedIsogenyKummerEmbedding','FiniteExceptionalSupport'],'ActualNormalBundleAndRegularSection','SignedSurfaceRepresentative','producer')]

def probe(family):
 import importlib
 module=importlib.import_module('theory319_'+family);p=module.fixture();good=module.receive_packet(p)
 if family=='rdic':
  other=module.receive_packet({**p,'weight_kind':'power','weight_exponent':'0'});assert other['image_closed'] and not good['image_closed']
 elif family=='fold':
  other={'separator':'deleting m-1 periods kills H1; actual inverse retains positive period metric','proof':'theory319-fold.md'}
 elif family=='geometry':
  other={'separator':'single staircase violates triple boundary admissibility; cap012=point but cap210=0','proof':'theory319-geometry.json'}
 elif family=='hodge':
  other={'separator':'dropping torsion translation fails literal equality; no fixed-B c-to-ic automorphism','proof':'theory319-hodge.json'}
 elif family=='transfer':
  other=module.receive_packet({**p,'p2_scale':'0'});assert not other['C_infinity_morphism']
 else:
  other=module.receive_packet({**p,'dimension':2});assert not other['dimension_inequality_for_unique_Chow_extension']
  assert not good['actual_geometric_producer_supplied']
 return {'literal_analysis':good,'separator':other,'not_a_global_execution':'Geometric bundle/section and filtered primitive coinputs are written conditional premises, not manufactured by finite checks'}

def build():
 rows=[]
 for name,q,given,hole,wanted,family in FAMILIES:
  proof='theory319-'+family+'.md';budget=[0]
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
 install('theory319-sketch-feedback.json',json_data({'schema':'Theory319SketchFeedback-v1','families':rows,
   'question_pin':file_sha(ROOT/'theory319-search-questions.json'),'depth':4,'hole_cap':2,'call_cap_per_family':64,
   'exact_receiver_probes':6,'first_origin_discoveries':0,'automatic_promotions':0}))
 print('PASS six guarded sketches and six literal companion analyses')
if __name__=='__main__':build()
