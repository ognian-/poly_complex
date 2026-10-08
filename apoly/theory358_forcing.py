"""Actual finite-table, side-six smooth forced Navier--Stokes producer.

The global vector field is a finite sum of supplied Hamiltonian pulses, not a
symbol standing for an unspecified divergence-free W.  The separately typed
local heat viscosity does not become the RDIC Gamma-subordinated generator.
The finite machine is not claimed universal and no original-poly C4 is added.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
from math import comb
import json

import theory357_computation as recorder

SCHEMA = 'Theory358ActualFiniteTableForcing-v1'
INPUT_SORT = 'ActualFiniteTableSide6SmoothForcingInput358'
OUTPUT_SORT = 'ActualFiniteTableSide6SmoothForcingOutput358'
CLOCKS = ('steady-ramp', 'slow-clock')
TRACE = 'Tr2/2 times Lebesgue/216 on R3/(6Z)3'


def rational(value):
    if type(value) not in (str, int):
        raise ValueError('literal exact rational string/integer required')
    try:
        result = F(value)
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError('finite exact rational required') from exc
    if max(abs(result.numerator).bit_length(), result.denominator.bit_length()) > 512:
        raise ValueError('bounded literal rational port requires at most512 bits')
    return result


def _rat(value):
    import sympy as s
    value = F(value)
    return s.Rational(value.numerator, value.denominator)


def jsonable(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {str(k): jsonable(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [jsonable(v) for v in value]
    if hasattr(value, '__dataclass_fields__'):
        return jsonable(value.__dict__)
    if type(value) in (str, int, bool) or value is None:
        return value
    return str(value)


@lru_cache(maxsize=4)
def _beta_derivatives(order):
    import sympy as s
    u = s.Symbol('u', real=True)
    b = s.exp(-1/u)/(s.exp(-1/u) + s.exp(-1/(1-u)))
    return u, tuple(s.diff(b, u, k) for k in range(order+1))


@lru_cache(maxsize=2048)
def beta_jets(value, order=3):
    """Actual flat step derivatives, with both infinite-flat seams included."""
    import sympy as s
    value = F(value)
    if value <= 0:
        return (s.S.Zero,)*(order+1)
    if value >= 1:
        return (s.S.One,) + (s.S.Zero,)*order
    u, derivatives = _beta_derivatives(order)
    # Each derivative is computed before evaluating the actual analytic branch.
    return tuple(s.factor(d.subs(u, _rat(value))) for d in derivatives)


@lru_cache(maxsize=4096)
def cutoff_jets(interval, value, order=3):
    """Ordinary derivatives of beta(left)*beta(right), on actual point guards."""
    import sympy as s
    a, b, c, d = map(F, interval)
    if not a < b < c < d:
        raise ValueError('strict spatial support/plateau interval required')
    value = F(value)
    left = beta_jets((value-a)/(b-a), order)
    right = beta_jets((d-value)/(d-c), order)
    return tuple(sum((comb(k,j)*left[j]*right[k-j]/
                      (_rat(b-a)**j*(-_rat(d-c))**(k-j))
                      for j in range(k+1)), s.S.Zero) for k in range(order+1))


@dataclass(frozen=True)
class FiniteProfile:
    machine: dict
    compiled: dict
    geometry: dict
    route: dict
    pulses: tuple
    clock_interval: tuple


def _machine_guard(machine):
    fields = {'states','alphabet','table','start','halt','blank','input'}
    if not isinstance(machine, dict) or set(machine) != fields:
        raise ValueError('literal total finite machine fields required')
    states, alphabet, table = machine['states'], machine['alphabet'], machine['table']
    if not all(isinstance(v,list) for v in (states, alphabet, table, machine['input'])):
        raise ValueError('finite machine lists required')
    if not 2 <= len(states) <= 8 or not 1 <= len(alphabet) <= 4:
        raise ValueError('finite machine execution window requires2..8 states and1..4 symbols')
    if any(not isinstance(x,str) or not x or len(x)>64 for x in states+alphabet):
        raise ValueError('literal state/symbol names required')
    if len(machine['input']) > 32 or any(x not in alphabet for x in machine['input']):
        raise ValueError('finite tape input of at most32 actual symbols required')
    transition = {}
    for row in table:
        if (not isinstance(row,list) or len(row)!=5 or
            any(not isinstance(x,str) for x in row[:4]) or type(row[4]) is not int or
            tuple(row[:2]) in transition):
            raise ValueError('distinct literal five-field machine instructions required')
        transition[tuple(row[:2])] = tuple(row[2:])
    return recorder.compile_recorder(states,alphabet,transition,
              start=machine['start'],halt=machine['halt'],blank=machine['blank'])


def compile_profile(machine, branch_budget=1024):
    """Construct all actual spatial/time supports from the supplied new table."""
    _machine_guard(machine)
    if type(branch_budget) is not int or not 1 <= branch_budget <= 1024:
        raise ValueError('finite branch budget1..1024 required')
    return _compile_profile(json.dumps(machine,sort_keys=True),branch_budget)


@lru_cache(maxsize=16)
def _compile_profile(machine_json, branch_budget):
    machine = json.loads(machine_json)
    compiled = _machine_guard(machine)
    geometry = recorder.recorder_geometry(compiled,machine['input'])
    if len(geometry['branches']) > branch_budget:
        raise ValueError('actual compiled branch count exceeds declared execution budget')
    route = recorder.routing_schedule(geometry)
    L = route['slot_count']
    pulses = []
    support_edge = F(1)
    for slot in route['slots']:
        delta = slot['cutoff_margin']
        intervals = tuple((a-delta,a-delta/2,b+delta/2,b+delta)
                          for a,b in slot['sweep'])
        if any(not 0<a<b<c<d<1 for a,b,c,d in intervals):
            raise ValueError('pulse spatial support must be strictly inside the unit square')
        support_edge = min(support_edge,*[v for a,_,_,d in intervals for v in (a,1-d)])
        j = slot['slot']
        pulses.append({
          'slot':j,'branch':slot['branch'],'kind':slot['kind'],
          'parameter':slot['parameter'],'center':recorder.rectangle_center(slot['source_box']),
          'spatial_intervals':intervals,
          'phase_support':(F(3*j+1,3*L),F(3*j+2,3*L)),
          'theta':'beta(3*(L*zeta-j)-1)',
          'Hamiltonian':'log(mu)*(x-cx)*(y-cy)' if slot['kind']=='scale' else 'v1*y-v2*x',
          'source_box':slot['source_box'],'target_box':slot['target_box'],
          'sweep':slot['sweep'],'clearance':slot['clearance'],
        })
    e = support_edge/2
    clock_interval = (F(0),e,1-e,F(1))
    if any(not e<a and d<1-e for pulse in pulses
           for a,_,_,d in pulse['spatial_intervals']):
        raise ValueError('clock plateau must contain every closed pulse support')
    return FiniteProfile(machine,compiled,geometry,route,tuple(pulses),clock_interval)


def _hamiltonian_jets(pulse, xy, order=3):
    """H=chi_x chi_y G, all mixed ordinary derivatives through order3."""
    import sympy as s
    x,y = map(_rat,xy)
    cx,cy = map(_rat,pulse['center'])
    if pulse['kind']=='scale':
        mu = pulse['parameter'][0]
        if mu <= 0 or pulse['parameter'][1] != 1/mu:
            raise ValueError('positive reciprocal Hamiltonian scale pair required')
        logmu = s.log(_rat(mu))
        G = {(0,0):logmu*(x-cx)*(y-cy),(1,0):logmu*(y-cy),
             (0,1):logmu*(x-cx),(1,1):logmu}
    else:
        v1,v2 = map(_rat,pulse['parameter'])
        G = {(0,0):v1*y-v2*x,(1,0):-v2,(0,1):v1}
    cut = [cutoff_jets(tuple(interval),value,order)
           for interval,value in zip(pulse['spatial_intervals'],xy)]
    H = {}
    for a in range(order+1):
        for b in range(order+1-a):
            H[a,b] = sum((comb(a,i)*comb(b,j)*cut[0][i]*cut[1][j]*
                          G.get((a-i,b-j),s.S.Zero)
                          for i in range(a+1) for j in range(b+1)),s.S.Zero)
    return H


def unit_field_jets(profile, point):
    """Value/Jacobian/Hessian of the actual global periodic field at a point.

    Disjoint phase supports leave at most one active pulse. Selecting the
    actual flat-seam branch is an exact guard, not a sampled approximation.
    """
    import sympy as s
    x,y,zeta = (F(v)%1 for v in point)
    L = profile.route['slot_count']
    j = (L*zeta).numerator//(L*zeta).denominator
    u = 3*(L*zeta-j)-1
    active = j if 0 < u < 1 else None
    theta = beta_jets(u,3)
    theta = tuple(theta[k]*_rat(3*L)**k for k in range(4))
    H = _hamiltonian_jets(profile.pulses[j],(x,y)) if active is not None else {}
    # g = d_x(x chi*) uses the coordinate only inside compact support.
    kx = cutoff_jets(profile.clock_interval,x,3)
    ky = cutoff_jets(profile.clock_interval,y,2)
    g = {(a,b):(_rat(x)*kx[a+1]+(a+1)*kx[a])*ky[b]
         for a in range(3) for b in range(3-a)}
    def deriv(component, multi):
        a,b,c = multi
        if component==2:
            return g[a,b] if c==0 else s.S.Zero
        return theta[c+1]*H.get((a,b+1) if component==0 else (a+1,b),s.S.Zero)*(-1 if component==1 else 1)
    zero = (0,0,0)
    units = ((1,0,0),(0,1,0),(0,0,1))
    value = tuple(deriv(i,zero) for i in range(3))
    jacobian = tuple(tuple(deriv(i,e) for e in units) for i in range(3))
    hessian = tuple(tuple(tuple(deriv(i,tuple(a+b for a,b in zip(e,f)))
                                for f in units) for e in units) for i in range(3))
    divergence = s.expand(jacobian[0][0]+jacobian[1][1]+jacobian[2][2])
    if divergence != 0:
        raise AssertionError('literal mixed Hamiltonian derivatives failed to cancel')
    return {'point':(x,y,zeta),'active_slot':active,'active_step_argument':u,
            'value':value,'jacobian':jacobian,'hessian':hessian,'divergence':divergence,
            'clock_plateau':profile.clock_interval[1]<=x<=profile.clock_interval[2]
                         and profile.clock_interval[1]<=y<=profile.clock_interval[2]}


def clock_jets(clock, time):
    if clock not in CLOCKS or F(time)<0:
        raise ValueError('declared nonnegative-time ramp/slow clock required')
    time = F(time)
    b = beta_jets(2*time-1,1)
    alpha, alphaprime = b[0],2*b[1]
    if clock=='slow-clock':
        d = _rat(1+time)
        return alpha/d,alphaprime/d-alpha/d**2
    return alpha,alphaprime


def forcing_point(profile, point, time, viscosity, clock='steady-ramp'):
    """Actual exact local jets and independent PDE-square evaluation on T6."""
    import sympy as s
    point = tuple(F(v) for v in point)
    viscosity = F(viscosity)
    if len(point)!=3 or viscosity<0:
        raise ValueError('actual three-coordinate side6 point/nonnegative viscosity required')
    w = unit_field_jets(profile,tuple(v/6 for v in point))
    a,aprime = clock_jets(clock,time)
    nu = _rat(viscosity)
    W = tuple(6*v for v in w['value'])
    # D(W6)=D(Wunit), D2(W6)=D2(Wunit)/6.
    JW = w['jacobian']
    lapW = tuple(sum((w['hessian'][i][k][k]/6 for k in range(3)),s.S.Zero)
                 for i in range(3))
    advW = tuple(sum((W[k]*JW[i][k] for k in range(3)),s.S.Zero) for i in range(3))
    U = tuple(a*v for v in W)
    Ut = tuple(aprime*v for v in W)
    # RHS constructor follows the newly read source formula.
    force = tuple(aprime*W[i]+a*a*advW[i]-nu*a*lapW[i] for i in range(3))
    # LHS separately uses U, grad U and lap U rather than the advW macro.
    lhs = tuple(Ut[i]+sum((U[k]*(a*JW[i][k]) for k in range(3)),s.S.Zero)
                -nu*(a*lapW[i]) for i in range(3))
    residual = tuple(s.expand(lhs[i]-force[i]) for i in range(3))
    if any(v!=0 for v in residual):
        raise AssertionError('actual forced Navier--Stokes square failed')
    return {'side6_point':point,'time':F(time),'viscosity':viscosity,'clock':clock,
            'unit_jets':w,'W6':W,'U6':U,'partial_t_U6':Ut,'gradient_W6':JW,
            'laplacian_W6':lapW,'advection_W6':advW,'force6':force,
            'pressure':s.S.Zero,'forced_NSE_residual':residual,
            'alpha':a,'alpha_prime':aprime,'divergence_U6':a*w['divergence'],
            'field_is_matrix2_scalar_multiple_identity':True}


def profile_description(profile):
    return {
      'machine':profile.machine,'compiled_symbol_count':len(profile.compiled['symbols']),
      'compiled_state_count':len(profile.compiled['states']),
      'compiled_rule_count':len(profile.compiled['rules']),
      'branch_count':profile.route['branch_count'],'slot_count':profile.route['slot_count'],
      'neighborhood_radius':profile.route['neighborhood_radius'],
      'all_endpoint_boxes_exact':profile.route['endpoint_boxes_exact'],
      'clock_interval':profile.clock_interval,'all_pulse_supports_inside_clock_plateau':True,
      'pulses':profile.pulses,
      'flat_step':'rho(v)=0 for v<=0, exp(-1/v) otherwise; beta=rho(v)/(rho(v)+rho(1-v))',
      'unit_field':'sum_j theta_j_prime*(d_y H_j,-d_x H_j,0)+(0,0,d_x(x*chi_star))',
      'side6_field':'W6(X,Y,Z)=6*Wunit(X/6,Y/6,Z/6)',
      'all_components_spatial_mean_zero':'integrals of compactly supported periodic derivatives',
      'global_divergence_zero':'commuting mixed Hamiltonian derivatives; clock independent ofz',
      'clock_global_positive':False,'clock_equals_one_on_entire_tracked_corridor':True,
      'universal_machine_claim':False,'full_observer_avoidance':False,
      'original_poly_C4_added':0,'automatic_promotions':0,
    }


def fixture(clock='steady-ramp'):
    return {'schema':SCHEMA,'mode':clock,'automatic_promotions':0,'source_card_cast':False,
      'parameters':{'machine':{'states':['start','work','halt'],'alphabet':['blank'],
        'table':[['start','blank','work','blank',0],['work','blank','halt','blank',-1]],
        'start':'start','halt':'halt','blank':'blank','input':[]},
        'branch_budget':256,'point':['3/2','3/2','0'],'time':'1','viscosity':'1/10',
        'trace':TRACE,'operator':'local-viscosity','universal_machine_claim':False}}


def receive_packet(packet):
    if not isinstance(packet,dict) or set(packet)!={'schema','mode','parameters','automatic_promotions','source_card_cast'}:
        raise ValueError('literal finite-table forcing packet fields required')
    if packet['schema']!=SCHEMA or type(packet['automatic_promotions']) is not int or packet['automatic_promotions']!=0 or packet['source_card_cast'] is not False:
        raise ValueError('native schema/authority guard')
    p = packet['parameters']
    if packet['mode'] not in CLOCKS or not isinstance(p,dict) or set(p)!={'machine','branch_budget','point','time','viscosity','trace','operator','universal_machine_claim'}:
        raise ValueError('actual forcing mode/parameters required')
    if p['trace']!=TRACE or p['operator']!='local-viscosity' or p['universal_machine_claim'] is not False:
        raise ValueError('side6 normalized matrixtrace/local viscosity/nonuniversal guards')
    if not isinstance(p['point'],list) or len(p['point'])!=3:
        raise ValueError('three actual physical side6 coordinates required')
    point = tuple(map(rational,p['point']))
    time,nu = rational(p['time']),rational(p['viscosity'])
    if time<0 or nu<0:
        raise ValueError('nonnegative time and viscosity required')
    profile = compile_profile(p['machine'],p['branch_budget'])
    local = forcing_point(profile,point,time,nu,packet['mode'])
    analysis = {'global_profile':profile_description(profile),'local_evaluation':local,
        'trace':TRACE,'operator':'local-viscosity',
        'clock_tail':{'steady-ramp':'alpha=1 aftert=1; forcing eventually stationary',
                      'slow-clock':'a=1/(1+t) aftert=1; forcing tends0; accumulatedtime diverges logarithmically'}[packet['mode']],
        'energy_identity':'E=18*a^2*I; Eprime=36*a*aprime*I; D=nu*a^2*G; work=36*a*aprime*I+nu*a^2*G',
        'energy_integrals':'I=int_unitT3 |Wunit|^2; G=int_unitT3 |D Wunit|^2',
        'unforced_equation_claim':False,'Gamma_generator_identified_with_viscosity':False,
        'full_analytic_Lean_proof':False}
    return {'accepted':True,'input_sort':INPUT_SORT,'output_sort':OUTPUT_SORT,
      'mode':packet['mode'],'analysis':jsonable(analysis),'automatic_promotions':0,
      'authority':'receiver-local explicit smooth constructor and exact finite jets; global calculus derivation retained separately',
      'source_card_cast':False}
