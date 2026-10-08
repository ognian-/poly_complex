"""Frozen semantic questions, bounded adapter holes, manually supplied realizations."""
from theory245_sketch_v3 import Seed,Rule,port
from theory317_discovery import Bounded
from theory295_sketch import serial
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory331_services import verify
FAMILIES=(
 ('residual-cycle','Q1','geometry','residual','ActualCubicMinors','ExceptionalComponentRetention','ResidualSurface','Z'),
 ('effective-Chow','Q2','geometry','effective-relation','ActualResidualSurface','PrincipalDivisorCarriers','IntegralChowRelation','Z'),
 ('ambient-normal-separator','Q3','hodge','tube','ActualMarkedTube','NormalDerivativePole','NoScalarSmoothCorrection','C'),
 ('finite-overlap','Q4','hodge','overlap','PointedComparisons','ConvexOverlapTotalSigns','FiniteDescent','Q'),
 ('native-cup','Q5','work2','cup-intersection','IntegralTorusClasses','ActualCylinderCover','NativeCupPullback','Z'),
 ('native-filling','Q5','work2','cycle-filling','LaurentOneCycle','AugmentationZeroInFullReceiver','IntegralTwoChain','Z'),
 ('boundary-flux','Q6','metric','boundary-flux-gluing','ActualPatchForcing','TraceQuotientHarmonicLift','GluedWeakSolution','R'),
 ('continuous-fracture','Q7','completion','fracture-sections','ProfiniteSections','DeclaredContinuousPrincipalPartLift','ExactSectionFracture','F2'),
 ('pointwise-invisible','Q8','completion','selection-obstruction','ContinuousRoosCocycle','DiscontinuousForcedDiagonal','NonzeroSectionClass','F2'),
 ('completed-finite-free','Q7','completion','finite-free-sections','FiniteFreeAlgebraicTensor','AdicCompletedBaseChange','ContinuousSections','F2'))
def build():
 verify();rows=[]
 for name,q,family,mode,start,missing,target,coef in FAMILIES:
  proof='theory331-'+family+'.md';budget=[0]
  def p(s,c=coef):return port(s,coefficient=c,branch='marked',obj=family,realization='actual scoped native receiver; global debt retained')
  seed=Seed(name+'-input',p(start),proof,'supplied actual input')
  rule=Rule(name,(p(start),p(missing)),p(target),'guarded-construction',proof,'main-reviewed local argument')
  before=Bounded([seed],[rule],budget=budget).solve(p(target),depth=4)
  after=Bounded([seed,Seed(name+'-producer',p(missing),proof,'manual actual realization')],[rule],budget=budget).solve(p(target),depth=4)
  h=Bounded([seed,Seed(name+'-wrong',p(missing,'wrong-coefficient'),proof,'hostile')],[rule],budget=budget);hostile=h.solve(p(target),depth=4)
  assert before and all(r['holes'] for r in before)
  assert any(not r['holes'] and not r['debt'] for r in after)
  assert not any(not r['holes'] and not r['debt'] for r in hostile);assert budget[0]<=64
  m=__import__('theory331_'+family)
  rows.append({'family':name,'frozen_question':q,'origin_family':family,'before':serial(before),'after':serial(after),'hostile':serial(hostile),
    'hard_rejections':serial(h.rejections),'calls':budget[0],'exact_probe':m.receive_packet(m.fixture(mode)),
    'proof':{'path':proof,'sha256':file_sha(ROOT/proof)},'feedback':'missing actual premise supplied; broader global obligation stays open',
    'concrete_AST_pre_proof':False,'first_origin_discovery':False,'record_binding':False})
 install('theory331-sketch-feedback-v1.json',json_data({'schema':'Theory331SketchFeedback-v1','families':rows,'depth':4,'hole_cap':2,'call_cap':64,
   'question_pin':file_sha(ROOT/'theory331-search-questions.json'),'automatic_promotions':0}))
 print('PASS bounded realization sketches',len(rows))
if __name__=='__main__':build()
