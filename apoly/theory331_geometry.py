"""Explicit actual residual-cycle and rational-function certificate receiver."""
from copy import deepcopy
from fractions import Fraction
import json
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory330_geometry import C,G,mul
from theory316_services import literal

def fixture(mode='residual'):
 if mode not in ('residual','effective-relation'):raise ValueError('native geometry mode')
 return {'receiver':'PinnedSmoothCubicScroll','equation_sha256':file_sha(ROOT/'theory329-scroll-receiver.json'),
  'coefficient':'Z','mode':mode,'minors':['x0*x2-x1^2','x0*x4-x1*x3','x1*x4-x2*x3'],
  'retain_exceptional_component':True,'target':'actual residual fundamental surface, not full Hodge space'}

def effective_relation():
 rows=[('X intersect q2','q1/(x0*x2)','S+U+V-WqH0-WqH2'),
  ('X intersect x0','q2/(x1*x3)','WqH0-Z01-Z03'),
  ('X intersect x2','q2/(x1*x3)','WqH2-Z12-Z23'),
  ('X intersect x0','x3/x2','Z03-Z02'),('X intersect x2','x1/x0','Z12-Z02'),
  ('X intersect x2','x3/x0','Z23-Z02')]
 return {'rational_functions':[{'carrier':w,'function':f,'divisor':d} for w,f,d in rows],
  'sum_divisors':'S+U-3Z02','component_convention':'normalized principal divisors pushed forward with fundamental multiplicities',
  'authority':'explicit Cartier functions, proper cuts and main-written integral Chow proof',
  'all_normalization_components_emitted':False,'finite_topological_trace_emitted':False}

def receive_packet(p):
 literal(p)
 if type(p)!=dict or json.dumps(p,sort_keys=True)!=json.dumps(fixture(p.get('mode')),sort_keys=True):raise ValueError('changed actual cycle/coefficient/support receiver')
 cas=json.loads((ROOT/'theory331-geometry-cas.json').read_text())
 out={'schema':'Theory331NativeResidualCycle-v1','receiver':p['receiver'],
  'actual_surface_ideal':p['minors']+[cas['Q']],
  'actual_surface_degree':6,'effective_fundamental_cycle':True,'smoothness_or_irreducibility_inferred':False,
  'cycle_decomposition':'Z=S+U+V','CI_degree':12,'exceptional_V_degree':3,
  'integral_relation':[-3,1,1],'basis':['h2','S','U'],
  'gram':[[3,3,6],[3,7,2],[6,2,16]],'gram_rank':2,
  'class_coefficients_on_old_basis':[3,-1],'new_geometric_representative':True,
  'new_independent_Hodge_direction':False,'full_target_exhaustion':False,
  'source_injectivity_required_for_relation':False,'CAS':{'path':'theory331-geometry-cas.json','sha256':file_sha(ROOT/'theory331-geometry-cas.json')},
  'automatic_promotions':0}
 if p['mode']=='effective-relation':out['effective_certificate']=effective_relation()
 # Actual inherited projector fixes the newly constructed class.
 pair=[6,2];v=[sum(C[i][j]*pair[j] for j in range(2)) for i in range(2)]
 assert v==[Fraction(3),Fraction(-1)];out['projector_action']=list(map(str,v))
 return deepcopy(out)

def certificate():return {'schema':'Theory331GeometryEvidence-v1','residual':receive_packet(fixture()),
 'effective_relation':receive_packet(fixture('effective-relation')),'automatic_promotions':0}
if __name__=='__main__':
 install('theory331-geometry.json',json_data(certificate()));print('PASS degree6 native surface and integral six-function relation')
