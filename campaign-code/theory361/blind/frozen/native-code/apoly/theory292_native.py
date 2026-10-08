"""Explicit unequal-slope, actual projection and fifth-transfer receivers."""
import sympy as s
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot,_interfaces
from theory260_planner import RULES as PRIMITIVES
from theory291_native import engine as parent_engine,pins as parent_pins,wrap,receiver,K
from theory292_mellin import unequal_slope
from theory290_coherence import rational
from theory291_coherence import GlobalCochain
from theory257_adjudication import ROOT,file_sha

def projection(value):
    if type(value)is not dict or set(value)!={'carrier','coefficient','domain','interpretation','coordinates'}:
        raise ValueError('exact octic projection fields required')
    if (value['carrier'],value['coefficient'],value['domain'],value['interpretation'])!=(
        'octic-e-full24','Q(T)','T*(T^2-4)!=0','de-Rham-not-Betti'):
        raise ValueError('actual generic de Rham receiver, not Betti rationality or cycle membership')
    rows=value['coordinates']
    if type(rows)is not list or len(rows)!=24 or any(type(x)not in(int,str) for x in rows):
        raise ValueError('24 literal rational constants in the named basis required')
    vals=[rational(x) for x in rows]
    if any(abs(x.numerator)>1000 or x.denominator>1000 for x in vals):raise ValueError('rational bound1000')
    from theory292_hodge import projector,complement_embedding
    P=projector();B,labels=complement_embedding();x=s.Matrix([s.Rational(v.numerator,v.denominator) for v in vals])
    y=P*x;r=x-y;coords=B.gauss_jordan_solve(r)[0]
    assert P*P==P and P*r==s.zeros(24,1) and B*coords==r
    return {'schema':'Theory292OcticProjectionCertificate-v1','input':value,'plane_component':list(map(str,y)),
      'residual_component':list(map(str,r)),'complement_coordinates':list(map(str,coords)),
      'complement_labels':labels,'reconstructed':True,'plane_rank':2,'complement_rank':22,
      'rational_Betti_input_certified':False,'external_cycle_membership_certified':False,
      'cover_descent_of_chosen_cycle_certified':False,'automatic_promotions':0}

def transfer_five(value):
    receiver(value,{'carrier','coefficient','inputs','convention'})
    if value['convention']!='shifted-b':raise ValueError('retain shifted b convention')
    rows=value['inputs']
    if type(rows)is not list or not 1<=len(rows)<=5:raise ValueError('arity1..5 required')
    args=[]
    for row in rows:
        if type(row)is not dict or set(row)!={'degree','values'}:raise ValueError('homogeneous degree/values required')
        d,vs=row['degree'],row['values']
        if type(d)is not int or not 0<=d<=2 or type(vs)is not list or len(vs)!=len(K.faces(d)):
            raise ValueError('cochain degree/rank mismatch')
        if any(type(v)not in(int,str) for v in vs):raise ValueError('literal rational values')
        parsed=tuple(rational(v) for v in vs)
        if any(abs(v.numerator)>1000 or v.denominator>1000 for v in parsed):raise ValueError('rational bound1000')
        args.append(GlobalCochain(K,d,parsed))
    from theory292_coherence import global_b
    out=global_b(*args)
    return {'schema':'Theory292GluedFifthCertificate-v1','input':value,'arity':len(args),'degree':out.degree,
      'values':list(map(str,out.values)),'overlap_checked':True,'strict_associativity_claimed':False,
      'all_arity_claimed':False,'geometric_cycle_producer':False,'automatic_promotions':0}

def comparison(value):
    from theory292_etp import service
    return service(value)

RULES=(Rule('unequal-slope-gamma-exact',('UnequalSlopeGammaInput',),'UnequalSlopeGammaCertificate',wrap(unequal_slope),'T292-slopes-v1'),
 Rule('octic-orthogonal-projection-exact',('OcticProjectionInput',),'OcticProjectionCertificate',wrap(projection),'T292-project-v1'),
 Rule('glued-transfer-five-exact',('GluedFifthInput',),'GluedFifthCertificate',wrap(transfer_five),'T292-fifth-v1'),
 Rule('cochain-comparison-three-exact',('CochainComparisonInput',),'CochainComparisonCertificate',wrap(comparison),'T292-comparison-v1'))
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)
def pins():
    return {**parent_pins(),**{p:file_sha(ROOT/p) for p in ('apoly/theory292_native.py','apoly/theory292_mellin.py',
      'apoly/theory292_hodge.py','apoly/theory292_coherence.py','apoly/theory292_etp.py')}}
def engine(given):
    p=parent_engine([]);pr={r.name for r in PRIMITIVES};pi={r.name for r in _interfaces()}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=p.registry.raw_types|{r.inputs[0] for r in RULES}),
      extra_rules=tuple(r for n,r in p._rules.items() if n not in pr)+RULES,
      extra_interfaces=tuple(r for n,r in p._interfaces.items() if n not in pi)+INTERFACES,pins=pins())
