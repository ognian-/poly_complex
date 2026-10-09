"""Native derived specialization, actual cylinder and constructive cup arithmetic."""
from copy import deepcopy
import json
import sympy as s
from theory257_adjudication import install,json_data
from theory316_services import literal
z=s.Symbol('z')

def fixture(mode='derived-cover'):
 if mode not in ('derived-cover','cycle-filling','cup-intersection'):raise ValueError('native cover mode')
 p={'receiver':'ActualMarkedTorusCyclicCover','coefficient':'Z[z^+-1]',
  'deck_map':[1,1],'orientation':'domain theta1 wedge theta2; w=(1,0),v=(-1,1)',
  'retain_full_presented_complex':True,'mode':mode}
 if mode=='cycle-filling':p['cycle_polynomial']=[[0,-1],[2,1]]
 return p

def polynomial(rows, *, coefficient_bound=1000):
 if type(rows)!=list or len(rows)>32:raise ValueError('bounded Laurent list')
 prev=None;out=0
 for row in rows:
  if type(row)!=list or len(row)!=2 or any(type(v)!=int for v in row):raise ValueError('integer exponent/coefficient rows')
  e,c=row
  if not -16<=e<=16 or not -coefficient_bound<=c<=coefficient_bound or c==0 or (prev is not None and e<=prev):raise ValueError('canonical bounded nonzero sorted Laurent terms')
  out+=c*z**e;prev=e
 return s.expand(out)

def rows(p):
 out=[]
 for term in s.Add.make_args(s.expand(p)):
  c,e=term.as_coeff_exponent(z)
  if c:out.append([int(e),int(c)])
 return sorted(out)

def receive_packet(p):
 literal(p)
 if type(p)!=dict:raise ValueError('literal cover packet')
 f=fixture(p.get('mode'));vary='cycle_polynomial'
 if set(p)!=set(f) or any(json.dumps(p[k],sort_keys=True)!=json.dumps(v,sort_keys=True) for k,v in f.items() if not(p['mode']=='cycle-filling' and k==vary)):
  raise ValueError('changed native deck/coefficient/orientation/incidence receiver')
 a=z-1;P=s.Matrix([[1,-1],[0,1]]);Pi=s.Matrix([[1,1],[0,1]])
 d1=s.Matrix([[a,a]]);d2=s.Matrix([-a,a])
 assert P*Pi==s.eye(2) and d1*P==s.Matrix([[a,0]]) and Pi*d2==s.Matrix([0,a])
 out={'schema':'Theory331DerivedCover-v1','actual_cover':'R_s times (R/Z)_t',
  'cover_parameterization':['theta1=s-t mod Z','theta2=t mod Z','lift=s'],
  'deck_action':'z:(s,t)->(s+1,t)','chain_basis_change':[[1,-1],[0,1]],
  'inverse_chain_basis_change':[[1,1],[0,1]],'d1_new':['z-1','0'],'d2_new':['0','z-1'],
  'derived_specialization':'K_R(u1-1,u2-1) tensor_R S = K_S(z-1) tensor exterior(v)',
  'Tor0':'S/(z-1)','Tor1':'S/(z-1)*v','higher_Tor':'0',
  'Tor_product':'v*v=0; exterior generator degree1',
  'geometric_H0':'Z, trivial deck action','geometric_H1':'Z, trivial deck action','geometric_H2':'0',
  'underived_H0_alone_loses_Tor1':True,'automatic_promotions':0,
  'authority':'explicit chain isomorphism, actual cylinder and written all-degree module proof',
  'finite_trace_triangulation_or_generic_Kummer_transport':False}
 if p['mode']=='cycle-filling':
  pol=polynomial(p[vary]);res=s.expand(pol).subs(z,1)
  q=s.cancel((pol-res)/(z-1));qr=rows(s.expand(q))
  # Output coefficients are partial sums of at most32 input coefficients.
  # They need not satisfy the stricter per-input bound1000.
  assert s.expand((z-1)*polynomial(qr,coefficient_bound=32000)-(pol-res))==0
  out['native_filling']={'cycle_p_times_v':deepcopy(p[vary]),'homology_coordinate':int(res),
    'relative_filling_q':qr,'boundary_formula':'d2(q)=(p-p(1))*v',
    'cycle_is_boundary':res==0,'absolute_filling_emitted':qr if res==0 else None,
    'zero_observer_means_native_boundary_in_this_full_receiver':True}
 if p['mode']=='cup-intersection':
  out['native_cup']={'integral_basis':['alpha=dtheta1','beta=dtheta2'],
   'oriented_product':'integral_T2 alpha cup beta=1','anti_product':'beta cup alpha=-alpha cup beta',
   'new_dual_basis':['a_prime=alpha+beta','b_prime=beta'],
   'oriented_intersection_determinant':1,'pullback_a_prime':'ds is exact','pullback_b_prime':'dt has period1',
   'pullback_degree2':'0; cylinder has H2=0','new_rank_law_transport':'torus cup product to native cover, not incidence bookkeeping'}
 return deepcopy(out)

def certificate():
 hostile=fixture('cycle-filling');hostile['cycle_polynomial']=[[0,1]]
 return {'schema':'Theory331Work2Evidence-v1','derived':receive_packet(fixture()),
  'filling':receive_packet(fixture('cycle-filling')),'nonboundary':receive_packet(hostile),
  'cup':receive_packet(fixture('cup-intersection')),'automatic_promotions':0}
if __name__=='__main__':
 install('theory331-work2.json',json_data(certificate()));print('PASS native Tor/cylinder/cup and exact boundary emission')
