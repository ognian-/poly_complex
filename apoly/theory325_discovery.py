"""Four typed conditional sketches with post-proof concrete ASTs."""
from theory245_sketch_v3 import Seed,Rule,port
from theory317_discovery import Bounded
from theory295_sketch import serial
from theory257_adjudication import ROOT,install,json_data,file_sha
FAMILIES=[
 ('geometric-no-gap-trace','Q4',['FiniteEtaleCyclicCover','UnitCircleBase'],'GeometricPositiveTraceAndHaarDisintegration','NoGapLogContinuousTrace','specialization'),
 ('isolated-crossing-response','Q6',['ActualCommonDomain','PositiveBoundedPerturbation'],'CertifiedOuterClusterIsolation','ClusterResponseThroughCrossing','rdic'),
 ('multiplicative-relative-gauge','Q3',['OrderedRelativeAWAlgebra','FilteredChainSDR'],'StrictMultiplicativeInclusion','CoherentAllArityProjections','fold'),
 ('effective-matching-period','Q1',['ActualMarkedKummerGraph','FixedTwoFibreDomain'],'ConvergentIntegralBranchesAndMajorants','ClosedPeriodDiskWithNormalFunctionDebt','hodge')]
COEFFICIENTS={'specialization':'Q-to-C','rdic':'finite-Hilbert-fibre-pM_n(C)','fold':'Q-Betti-and-Q-deRham-compared-over-C','hodge':'integral-homology-complex-period'}
def probe(family):
 import importlib
 m=importlib.import_module('theory325_'+family)
 p=m.fixture('period') if family=='hodge' else m.fixture()
 good=(m.analysis if family in ('rdic','hodge') else m.receive_packet)(p)
 other=m.analysis(m.fixture('regulator')) if family=='hodge' else {'guarded_scope':'inspect receiver residual flags; no unspecified geometric producer','proof':'theory325-'+family+'.md'}
 return {'literal_analysis':good,'separator':other,'not_a_global_execution':'named case closes the conditional sketch, not arbitrary premises'}
def build():
 rows=[]
 for name,q,given,hole,wanted,family in FAMILIES:
  proof='theory325-'+family+'.md';budget=[0]
  def p(s,c=None):return port(s,coefficient=COEFFICIENTS[family] if c is None else c,branch='addressed',obj=family,realization='supplied receiver with named analytic premises')
  seeds=[Seed(name+s,p(s),proof,'conditional actual input') for s in given]
  rule=Rule(name,tuple(p(s) for s in given+[hole]),p(wanted),'guarded-construction',proof,'main-reviewed conditional written argument')
  a=Bounded(seeds,[rule],budget=budget);before=a.solve(p(wanted),depth=4);assert before and all(x['holes'] for x in before)
  b=Bounded(seeds+[Seed(name+'premise',p(hole),proof,'manually constructed named case, not a generic producer')],[rule],budget=budget)
  after=b.solve(p(wanted),depth=4);assert any(not x['holes'] and not x['debt'] for x in after)
  c=Bounded(seeds+[Seed(name+'wrong',p(hole,'F2'),proof,'hostile coefficient')],[rule],budget=budget)
  hostile=c.solve(p(wanted),depth=4);assert not any(not x['holes'] and not x['debt'] for x in hostile)
  assert a.calls+b.calls+c.calls==budget[0]<=64
  rows.append({'family':name,'origin_family':family,'coefficient_profile':COEFFICIENTS[family],'record_binding':False,'frozen_question':q,'given':given,'wanted':wanted,'missing_input':hole,
    'before':serial(before),'after':serial(after),'hostile':serial(hostile),'hard_rejections':serial(c.rejections),'exact_probes':probe(family),'total_recursive_calls':budget[0],
    'proof':{'path':proof,'sha256':file_sha(ROOT/proof)},'feedback':'Named construction supplies this premise; changed coefficient rejected; regulator and categorical debt preserved.',
    'first_origin':'manual post-proof AST; semantic question pre-proof; no autonomous discovery'})
 install('theory325-sketch-feedback.json',json_data({'schema':'Theory325SketchFeedback-v1','families':rows,'question_pin':file_sha(ROOT/'theory325-search-questions.json'),
  'depth':4,'hole_cap':2,'call_cap_per_family':64,'exact_receiver_probes':4,'first_origin_discoveries':0,'automatic_promotions':0}))
 print('PASS four bounded conditional sketches')
if __name__=='__main__':build()
