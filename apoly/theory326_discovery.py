"""Guarded construction sketches retain named holes, then probe native cases."""
from theory245_sketch_v3 import Seed,Rule,port
from theory317_discovery import Bounded
from theory295_sketch import serial
from theory257_adjudication import ROOT,install,json_data,file_sha
FAMILIES=[
 ('moment-completion','Q6',['IncidentEndpointChain','SpecifiedRealOffsetSpace'],'CompleteExteriorMomentVector','SegmentBoundaryOrObstruction','tropical','Q'),
 ('fixed-forcing','Q1',['ActualKummerCycle','NativePeriodOperator'],'NormalizedSecondPeriodJet','ForcingPrincipalPartWithRegularDebt','hodge','Q-to-C'),
 ('relative-repair','Q3',['RelativeDGA','ExternalLogAction'],'UnitLogNormalizationAndDeclaredDecW','FilteredFirstHomotopy','relative','Q'),
 ('actual-coupling','Q4',['CommonSelfAdjointDomains','OffDiagonalMultiplication'],'CertifiedOuterGap','MixedClusterResponse','spectral','R-to-C'),
 ('tower-variance','Q9',['CoordinateSubvariety','MultiplicationCover'],'DeclaredMapVariance','TransitionRankProfile','artin','F2'),
 ('boundary-not-ramification','Q7',['FiniteRootNormalization','MarkedTargetPolynomial'],'ActualAffineOpenAndProjectionJacobian','OmittedUnramifiedSheet','wave41','Q-to-C')]
def probe(fam):
 if fam=='tropical':
  from theory326_tropical import receive_packet
  return receive_packet({'mode':'endpoint-hostile'})
 if fam in('hodge','relative'):
  from theory326_hodge import analysis,fixture
  return analysis(fixture('relative' if fam=='relative' else 'forcing'))
 if fam=='spectral':
  from theory326_spectral import analysis,fixture
  return analysis(fixture())
 if fam=='artin':
  from theory326_artin import receive_packet
  return receive_packet({'g':2,'b':1,'ell':2,'n':1,'variance':'trace'})
 from theory326_wave41 import receive_packet,fixture
 return receive_packet(fixture('marked-root'))
def build():
 rows=[]
 for name,q,given,hole,wanted,fam,coef in FAMILIES:
  doc={'relative':'relative','spectral':'spectral','artin':'artin-tower','wave41':'wave41-native'}.get(fam,fam)
  proof='theory326-'+doc+'.md';budget=[0]
  def p(s,c=None):return port(s,coefficient=coef if c is None else c,branch='marked',obj=fam,realization='named native receiver, explicit guards')
  seeds=[Seed(name+s,p(s),proof,'supplied named input') for s in given]
  rule=Rule(name,tuple(p(s) for s in given+[hole]),p(wanted),'guarded-construction',proof,'root reviewed bounded argument')
  a=Bounded(seeds,[rule],budget=budget);before=a.solve(p(wanted),depth=4);assert before and all(x['holes'] for x in before)
  b=Bounded(seeds+[Seed(name+'native',p(hole),proof,'manually constructed named input, no generic producer')],[rule],budget=budget)
  after=b.solve(p(wanted),depth=4);assert any(not x['holes'] and not x['debt'] for x in after)
  c=Bounded(seeds+[Seed(name+'hostile',p(hole,'F3'),proof,'wrong coefficient')],[rule],budget=budget)
  hostile=c.solve(p(wanted),depth=4);assert not any(not x['holes'] and not x['debt'] for x in hostile)
  assert budget[0]<=64
  rows.append({'family':name,'origin_family':fam,'coefficient_profile':coef,'frozen_question':q,'given':given,'wanted':wanted,'missing_input':hole,
    'before':serial(before),'after':serial(after),'hostile':serial(hostile),'hard_rejections':serial(c.rejections),
    'exact_probes':probe(fam),'total_recursive_calls':budget[0],'proof':{'path':proof,'sha256':file_sha(ROOT/proof)},
    'record_binding':False,'feedback':'named native input completes local sketch; coefficient hostile and broader receiver debt survive',
    'first_origin':'manual/source-conditioned mathematics; post-proof concrete AST, pre-proof semantic question'})
 install('theory326-sketch-feedback.json',json_data({'schema':'Theory326SketchFeedback-v1','families':rows,
 'question_pin':file_sha(ROOT/'theory326-search-questions.json'),'depth':4,'hole_cap':2,'call_cap_per_family':64,
 'exact_receiver_probes':len(rows),'first_origin_discoveries':0,'automatic_promotions':0}))
 print('PASS',len(rows),'bounded sketches')
if __name__=='__main__':build()
