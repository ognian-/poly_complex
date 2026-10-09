"""Finite profunctor comparisons with actual prescribed incoming/outgoing legs.

The adjunction transports constraints as well as candidate maps. Complete
function-table budgets do not measure coend construction or CPU cost.
"""
from dataclasses import dataclass
from itertools import product
from theory260_equipment import coend_compose,require,GuardError
from theory262_equipment import NaturalTransformation,right_internal_hom,_coordinates

@dataclass(frozen=True)
class Incoming:
    left: NaturalTransformation   # U -> HX
    target: NaturalTransformation # U -> Z

@dataclass(frozen=True)
class Outgoing:
    right: NaturalTransformation  # Z -> V
    target: NaturalTransformation # HX -> V

def constraints(P,Z,incoming=(),outgoing=()):
    """Compute exactly the allowed values at each composite coordinate."""
    require(P.A==Z.A and P.B==Z.B,'comparison endpoints')
    forced={k:[] for k in _coordinates(P)}
    for number,leg in enumerate(incoming):
        require(isinstance(leg,Incoming),'typed incoming leg')
        require(leg.left.source==leg.target.source and leg.left.target==P and leg.target.target==Z,
                'incoming prescribed square endpoints')
        for (a,c,u),p in leg.left.components.items():
            forced[a,c,p].append((leg.target.components[a,c,u],number,u))
    for leg in outgoing:
        require(isinstance(leg,Outgoing),'typed outgoing leg')
        require(leg.right.source==Z and leg.target.source==P and leg.right.target==leg.target.target,
                'outgoing prescribed square endpoints')
    allowed={};failures=[]
    for key in _coordinates(P):
        a,c,p=key
        values=tuple(z for z in Z.fibers[a,c]
          if all(z==want for want,_,_ in forced[key])
          and all(leg.right.components[a,c,z]==leg.target.components[key] for leg in outgoing))
        allowed[key]=values
        if not values:failures.append({'coordinate':key,'incoming_demands':tuple(forced[key]),
                                      'outgoing_legs':len(outgoing),'target_fiber':Z.fibers[a,c]})
    return allowed,tuple(failures)

def check_legs(alpha,incoming=(),outgoing=(),*,bijective=False):
    allowed,_=constraints(alpha.source,alpha.target,incoming,outgoing)
    require(all(v in allowed[k] for k,v in alpha.components.items()),'prescribed leg does not commute')
    if bijective:alpha.as_bijection()
    return True

def _enumerate(P,Q,allowed,budget,accept):
    require(type(budget)is int and budget>=0,'nonnegative function-table budget')
    coords=_coordinates(P);tested=[];used=0
    for values in product(*(allowed[k] for k in coords)):
        if used>=budget:
            return {'status':'budget-stop','candidates_tested':used,'tested':tested,
                    'reopening':'increase explicit candidate-table budget; no absence claim'}
        used+=1
        try:
            beta=NaturalTransformation(P,Q,dict(zip(coords,values)))
            alpha=accept(beta)
        except GuardError as error:
            tested.append({'values':values,'accepted':False,'failure':str(error)});continue
        tested.append({'values':values,'accepted':True})
        return {'status':'constructed','candidates_tested':used,'tested':tested,
                'witness':alpha,'searched_map':beta}
    return {'status':'obstructed','candidates_tested':used,'tested':tested,
            'scope':'exhaustive functions for the supplied finite objects and prescribed legs',
            'reopening':'change named objects, legs or receiver; not an atlas-wide impossibility'}

def search(H,Z,X,*,incoming=(),outgoing=(),bijective=False,mode='forward',budget=10000):
    require(mode in ('forward','backward'),'known search mode')
    require(type(budget)is int and budget>=0,'nonnegative total candidate-table budget')
    require(type(bijective)is bool,'explicit bijectivity requirement')
    require(X.A==Z.A and X.B==H.A and H.B==Z.B,'named comparison endpoints')
    composite=coend_compose(X,H);P=composite.profunctor
    allowed,failures=constraints(P,Z,incoming,outgoing)
    common={'mode':mode,'incoming_count':len(incoming),'outgoing_count':len(outgoing),
            'bijective_required':bijective,'budget':budget,'automatic_promotions':0,
            'candidate_cost_scope':'complete row/map tables; excludes coend and constraint scan cost',
            'pointwise_conflicts':failures,'allowed_values':allowed}
    if failures:
        return {**common,'status':'obstructed','candidates_tested':0,'constraint_conflict':True,
                'scope':'a named composite point has no image satisfying all prescribed legs'}
    def accept(alpha):
        check_legs(alpha,incoming,outgoing,bijective=bijective);return alpha
    if mode=='forward':
        return {**common,**_enumerate(P,Z,allowed,budget,accept),'residual_candidates':0}
    residual=right_internal_hom(H,Z,budget)
    used=residual['candidates_tested']
    if residual['status']!='constructed':
        return {**common,'status':'budget-stop','candidates_tested':used,'residual_candidates':used,
                'residual_trace':residual['tested'],'reopening':'complete the residual before drawing conclusions'}
    hom=residual['witness'];K=hom.profunctor;options={}
    for a,b,x in _coordinates(X):
        options[a,b,x]=tuple(phi for phi in K.fibers[a,b]
          if all(phi[j] in allowed[a,c,composite.raw_to_class[a,c][b,x,h]]
                 for j,(c,h) in enumerate(hom.coordinates[b])))
    def untranspose(beta):
        alpha=hom.untranspose(X,beta);accept(alpha)
        require(hom.transpose(X,alpha)==beta,'constrained transpose round trip')
        return alpha
    result=_enumerate(X,K,options,budget-used,untranspose)
    result['candidates_tested']+=used
    return {**common,**result,'residual_candidates':used,'residual_trace':residual['tested'],
            'residual':hom,'transported_allowed_values':options}

def construct(packet):
    """JSON receiver: maps are exact ordered component values on supplied objects."""
    from theory260_planner import prof,clean
    require(type(packet)is dict and set(packet)=={'H','Z','X','incoming','outgoing','bijective','mode','budget'},
            'exact prescribed comparison packet')
    H,Z,X=[prof(packet[k]) for k in ('H','Z','X')]
    P=coend_compose(X,H).profunctor
    def trans(source,target,values):
        require(type(values)is list and len(values)==len(_coordinates(source)),'exact component-value list')
        return NaturalTransformation(source,target,dict(zip(_coordinates(source),values)))
    ins=[];outs=[]
    require(type(packet['incoming'])is list and type(packet['outgoing'])is list,'explicit leg lists')
    require(len(packet['incoming'])+len(packet['outgoing'])<=16,'bounded leg family')
    for r in packet['incoming']:
        require(type(r)is dict and set(r)=={'U','left','target'},'typed incoming packet')
        U=prof(r['U']);ins.append(Incoming(trans(U,P,r['left']),trans(U,Z,r['target'])))
    for r in packet['outgoing']:
        require(type(r)is dict and set(r)=={'V','right','target'},'typed outgoing packet')
        V=prof(r['V']);outs.append(Outgoing(trans(Z,V,r['right']),trans(P,V,r['target'])))
    require(type(packet['budget'])is int and 0<=packet['budget']<=10000,'bounded total candidate budget')
    result=search(H,Z,X,incoming=ins,outgoing=outs,bijective=packet['bijective'],mode=packet['mode'],budget=packet['budget'])
    return clean(result)

def fixture(*,conflict=False,mode='forward'):
    from theory260_equipment import discrete_category,discrete_profunctor
    from theory260_planner import prof_json
    pt=discrete_category((0,))
    def p(n):return prof_json(discrete_profunctor(pt,pt,{(0,0):tuple(range(n))}))
    return {'H':p(1),'Z':p(2),'X':p(2),'incoming':[{'U':p(2),'left':[0,0 if conflict else 1],'target':[1,0]}],
            'outgoing':[],'bijective':False,'mode':mode,'budget':32}

if __name__=='__main__':
    from theory257_adjudication import install,json_data,file_sha,ROOT
    d={'schema':'Theory263PrescribedComparison-v1','examples':[
      construct(fixture(conflict=c,mode=m)) for c in (False,True) for m in ('forward','backward')],
      'pins':{p:file_sha(ROOT/p) for p in ('apoly/theory263_comparison.py','theory263-comparison.md')},
      'automatic_promotions':0}
    install('theory263-comparison.json',json_data(d))
