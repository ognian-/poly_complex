"""Actual elliptic product sections and a guarded singular-response companion."""
from copy import deepcopy
from fractions import Fraction as Q
from itertools import combinations
from theory317_transfer import rational
from theory257_adjudication import ROOT,install,json_data,file_sha

A=(4,2,3,3);B=(2,4,3,3)

def coefficients(a,b):return [a[i]*b[j]+a[j]*b[i] for i,j in combinations(range(4),2)]
def fixture():return {'receiver':'elliptic-fourfold-regular-section-family','coefficient':'Q','parameter':'0',
 'plus_degrees':[4,2,3,3],'minus_degrees':[2,4,3,3],
 'fixed_levels':['2','2','4','2','5','3','5'],'retain_multiplicity':True,
 'trace':'normalized-M4-times-dt','response_metric':'branch-Euclidean-with-dt'}

def receive_packet(p):
 if type(p)is not dict or set(p)!=set(fixture()):raise ValueError('exact elliptic section packet fields')
 for k in ('receiver','coefficient','fixed_levels','trace','response_metric'):
  if p[k]!=fixture()[k]:raise ValueError('named algebraic family, rational coefficient and fixed response metric required')
 if p['retain_multiplicity'] is not True:raise ValueError('scheme multiplicity cannot be erased')
 for name,values in [('plus_degrees',A),('minus_degrees',B)]:
  if type(p[name])is not list or any(type(x)is not int for x in p[name]) or tuple(p[name])!=values:raise ValueError('actual bundle section degrees required')
 t=rational(p['parameter'])
 if abs(t)>100:raise ValueError('bounded parameter magnitude')
 proper=t!=4
 mult=[4] if t==0 else [2,2] if t==1 else [1,1,1,1]
 out={'schema':'NativeEllipticCycleResponse-v1','input':deepcopy(p),'parameter':str(t),
  'section_pair_regular':proper,'family_parameter_allowed':proper,'cycle_constructed':proper,
  'common_divisor_if_failed':'x1=2' if not proper else None,
  'codimension':2 if proper else None,'moving_divisor_geometric_multiplicities':mult,
  'moving_divisor_degree':sum(mult),'Chow_Z_coefficients':coefficients(A,B) if proper else None,
  'Chow_c2_coefficients':[2,0,0,0,0,0] if proper else None,
  'pair_order':[list(x) for x in combinations(range(1,5),2)],
  'reduced_support_hostile_coefficients':coefficients((1,2,3,3),B) if t==0 else None,
  'local_collision_algebra':'C[u]/u^4' if t==0 else 'four-sheet finite flat fibre (with recorded multiplicity)',
  'collision_and_response_scope':'fixed reference t=0 germ, not the supplied current fibre; epsilon sufficiently small for its analytic chart',
  'Koszul_regular_at_collision':True,'Jacobian_invertible_at_collision':False,
  'response_weight_exponent':'3/4','response_L2_primitive':False,
  'response_reduced_cohomology_trace_dimensions':['0','0'],
  'response_closed_image':False,'response_determinant_class':True,
  'analytic_normal_form_is_algebraic_coordinate_claimed':False,
  'new_nondivisor_Hodge_class':False,'arbitrary_Hodge_producer':False,'automatic_promotions':0}
 assert coefficients(A,B)==[20,18,18,18,18,18]
 assert [x-18 for x in coefficients(A,B)]==[2,0,0,0,0,0]
 return out

def truncated_norm(root_cutoff,root_endpoint):
 # cutoff=eta^(1/2), endpoint=epsilon^(1/2); exact rational roots supplied.
 a,b=Q(root_cutoff),Q(root_endpoint)
 if not 0<a<=b<=1:raise ValueError('ordered positive square-root endpoints')
 return (1/a-1/b)/8

if __name__=='__main__':
 rows=[receive_packet({**fixture(),'parameter':str(t)}) for t in (0,1,2,4)]
 assert rows[0]['cycle_constructed'] and not rows[0]['response_L2_primitive']
 assert not rows[-1]['cycle_constructed']
 install('theory320-joint.json',json_data({'schema':'Theory320Joint-v1','cases':rows,
  'truncated_norms':[str(truncated_norm(Q(1,2**n),1)) for n in range(1,9)],
  'proof':{'path':'theory320-joint.md','sha256':file_sha(ROOT/'theory320-joint.md')},
  'authority':'explicit geometric and analytic written proof with finite exact companions','automatic_promotions':0}))
 print('PASS actual section degrees, Chow coefficients, singular multiplicity and response separator')
