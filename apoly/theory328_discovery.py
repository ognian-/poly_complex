"""Residual-directed typed sketches: explicit holes, exact local adjudication."""
from theory245_sketch_v3 import Seed,Rule,port
from theory317_discovery import Bounded
from theory295_sketch import serial
from theory257_adjudication import ROOT,install,json_data,file_sha
FAMILIES=[
 ('full-cubic-span','Q2',['ActualPlaneIdeals'],'FullH22Comparison','SignedClassRepresentative','compiler','Q'),
 ('minimum-incident','Q4',['TwoEndpointFirstMomentZero'],'NonzeroBetaAnnihilatorContractions','MinimumSegmentCertificate','incident','Q'),
 ('marked-phase-fold','Q5',['AlgebraicIsogenyGraph'],'NormalizedFibreCapClass','TropicalGraphClass','marked','Z'),
 ('ambient-membrane','Q3',['ActualKummerCut'],'MarkedAbelStripAndResolutionCaps','AmbientMembraneRecipe','hodge','Z'),
 ('native-anchored-transfer','Q6',['NativeLaurentCechSDR'],'NormalizedFiniteSuffixR','JRelativeAllArityAction','hodge','Q'),
 ('nearzero-Green','Q7',['CommonMixedOperatorDomain'],'ActualOverlapAndSchurRemainder','LinearGapReducedGreen','spectral','R'),
 ('nonabelian-trace-log','Q8',['ActualS3RoseCover'],'ShiftedCircleDeckComplex','AllDegreeLogLimit','trace','C'),
 ('native-nonperfect','Q9',['CyclicIsogenyCover'],'CountablePointCoefficientAndTrace','RestrictedProductSeparator','artin','F2'),
 ('coarse-metric','Q11',['MarkedKummerCurrent'],'ActualPatchedHermitianMetric','GeometricGreenNormBound','geometric','R')]
def probe(family,name):
 module=__import__('theory328_'+family)
 mode={'compiler':'cubic','trace':'critical','artin':'native','geometric':'geometric-kummer-green',
       'hodge':'membrane' if name=='ambient-membrane' else 'relative'}.get(family)
 p=module.fixture(mode) if mode else module.fixture()
 return module.analysis(p) if family=='hodge' else module.receive_packet(p)
def build():
 rows=[]
 for name,q,given,hole,wanted,family,coefficient in FAMILIES:
  proof='theory328-'+family+'.md';budget=[0]
  def p(s,c=None):return port(s,coefficient=coefficient if c is None else c,branch='marked',obj=family,
                             realization='named reviewed receiver and supplied proof inputs')
  seeds=[Seed(name+s,p(s),proof,'supplied input') for s in given]
  rule=Rule(name,tuple(p(s) for s in given+[hole]),p(wanted),'guarded-construction',proof,'reviewed local argument')
  before=Bounded(seeds,[rule],budget=budget).solve(p(wanted),depth=4)
  assert before and all(x['holes'] for x in before)
  after=Bounded(seeds+[Seed(name+'native',p(hole),proof,'manually supplied local instance')],[rule],budget=budget).solve(p(wanted),depth=4)
  assert any(not x['holes'] and not x['debt'] for x in after)
  hostile_engine=Bounded(seeds+[Seed(name+'hostile',p(hole,'F3'),proof,'wrong coefficient')],[rule],budget=budget)
  hostile=hostile_engine.solve(p(wanted),depth=4)
  assert not any(not x['holes'] and not x['debt'] for x in hostile)
  assert budget[0]<=64
  rows.append({'family':name,'origin_family':family,'coefficient_profile':coefficient,
   'frozen_question':q,'given':given,'wanted':wanted,'missing_input':hole,
   'before':serial(before),'after':serial(after),'hostile':serial(hostile),
   'hard_rejections':serial(hostile_engine.rejections),'total_recursive_calls':budget[0],
   'proof':{'path':proof,'sha256':file_sha(ROOT/proof)},'exact_probes':probe(family,name),
   'record_binding':False,'feedback':'Local explicit input completes this sketch; broader producer is still a named obligation.',
   'first_origin':'manual/blind-independent/source-conditioned mathematics; post-proof concrete AST'})
 install('theory328-sketch-feedback.json',json_data({'schema':'Theory328SketchFeedback-v1',
  'families':rows,'question_pin':file_sha(ROOT/'theory328-search-questions.json'),
  'depth':4,'hole_cap':2,'call_cap_per_family':64,'exact_receiver_probes':len(rows),
  'first_origin_discoveries':0,'automatic_promotions':0}))
 print('PASS',len(rows),'conditional sketches with exact local probes')
if __name__=='__main__':build()
