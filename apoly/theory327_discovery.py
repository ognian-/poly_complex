"""Bounded post-proof construction sketches with prospective question links."""
from theory245_sketch_v3 import Seed,Rule,port
from theory317_discovery import Bounded
from theory295_sketch import serial
from theory257_adjudication import ROOT,install,json_data,file_sha
FAMILIES=[
 ('incident-compiler','Q1',['CompleteMomentEndpointChain'],'FiniteRationalOffsetBasis','IncidentFillingCertificate','tropical','Q'),
 ('algebraic-isogeny','Q2',['MarkedThetaFamily'],'ActualCommutingIntegralIsogeny','AlgebraicMarkedDivisor','tropical','Z'),
 ('global-membrane','Q3',['ActualLogarithmicCut'],'NativeLocalFibreGraph','LocalMembraneObstruction','hodge','Z'),
 ('all-arity-repair','Q4',['RelativeDGA'],'NormalizedSuffixCoreGauge','AllArityFiniteBarAction','relative','Q'),
 ('mixed-response','Q5',['CommonSelfAdjointDomain'],'CertifiedExteriorClusterGap','SecondProjectorResponse','spectral','R'),
 ('noncyclic-log','Q6',['TorusCoverComplex'],'DeckEquivariantTwistAndLogTail','ReducedTraceLogLimit','trace','C'),
 ('derived-variance','Q7',['CoordinateAbelianSupport'],'TraceKoszulBondsAndPerfectComplex','CompletedDerivedLimit','artin','F2'),
 ('smooth-Green','Q10',['FixedKummerClass'],'EvenNormalizedBumpsAndMeanZeroKernel','SmoothPotentialWithCoordinateBounds','geometric','R')]
def probe(family,name):
 if family=='tropical':
  from theory327_tropical import receive_packet
  return receive_packet({'mode':'theta-isogeny' if name=='algebraic-isogeny' else 'segment-synthesis'})
 if family in('hodge','relative'):
  from theory327_hodge import analysis,fixture
  packet=fixture('relative' if family=='relative' else 'cut')
  if family=='relative':packet['max_arity']=4
  return analysis(packet)
 if family in('spectral','trace'):
  from theory327_spectral import analysis,fixture,trace_analysis,trace_fixture
  return trace_analysis(trace_fixture()) if family=='trace' else analysis(fixture())
 if family=='artin':
  from theory327_artin import receive_packet,fixture
  return receive_packet(fixture())
 from theory327_geometric import receive_packet,fixture
 return receive_packet(fixture('smooth-kummer-green'))
def build():
 rows=[]
 for name,q,given,hole,wanted,family,coefficient in FAMILIES:
  doc={'relative':'relative','spectral':'spectral','trace':'trace','artin':'artin-tower'}.get(family,family)
  proof='theory327-'+doc+'.md';budget=[0]
  def p(s,c=None):return port(s,coefficient=coefficient if c is None else c,branch='marked',obj=family,realization='named reviewed receiver, all guards retained')
  seeds=[Seed(name+s,p(s),proof,'supplied named input') for s in given]
  rule=Rule(name,tuple(p(s) for s in given+[hole]),p(wanted),'guarded-construction',proof,'main reviewed bounded argument')
  before=Bounded(seeds,[rule],budget=budget).solve(p(wanted),depth=4)
  assert before and all(x['holes'] for x in before)
  after=Bounded(seeds+[Seed(name+'native',p(hole),proof,'manually constructed local instance, not a generic producer')],[rule],budget=budget).solve(p(wanted),depth=4)
  assert any(not x['holes'] and not x['debt'] for x in after)
  hostile_engine=Bounded(seeds+[Seed(name+'hostile',p(hole,'F3'),proof,'wrong coefficient')],[rule],budget=budget)
  hostile=hostile_engine.solve(p(wanted),depth=4)
  assert not any(not x['holes'] and not x['debt'] for x in hostile)
  assert budget[0]<=64
  rows.append({'family':name,'origin_family':family,'coefficient_profile':coefficient,'frozen_question':q,
   'given':given,'wanted':wanted,'missing_input':hole,'before':serial(before),'after':serial(after),
   'hostile':serial(hostile),'hard_rejections':serial(hostile_engine.rejections),'total_recursive_calls':budget[0],
   'proof':{'path':proof,'sha256':file_sha(ROOT/proof)},'exact_probes':probe(family,name),
   'record_binding':False,'feedback':'named local input completes sketch; coefficient guard and broader producer debts remain',
   'first_origin':'manual/source-conditioned mathematics; post-proof concrete AST, pre-proof semantic question'})
 install('theory327-sketch-feedback.json',json_data({'schema':'Theory327SketchFeedback-v1','families':rows,
  'question_pin':file_sha(ROOT/'theory327-search-questions.json'),'depth':4,'hole_cap':2,
  'call_cap_per_family':64,'exact_receiver_probes':len(rows),'first_origin_discoveries':0,'automatic_promotions':0}))
 print('PASS',len(rows),'bounded construction sketches')
if __name__=='__main__':build()
