"""Actual finite torus-fold certificate on supplied bounded integer characters."""
from math import gcd
from itertools import product
from theory258_constructors import require
from theory260_planner import RULES as PRIMITIVES,out
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot,_interfaces
from theory265_search import exact
from theory277_native import engine as parent_engine,pins as parent_pins
from theory278_spectral import ROOTS,image_forms,matrix_certificate,diagonal_formula
from theory257_adjudication import ROOT,file_sha

def torus_fold(values):
    p=values[0];exact(p,('weights','N','matrix','coefficient'))
    require(p['coefficient']=='Z','literal integral coefficients required')
    require(type(p['weights']) is list and len(p['weights'])==3,'three addressed weights')
    require(all(type(x) is int and 1<=x<=3 for x in p['weights']),'literal integer weights1..3')
    require(type(p['N']) is int and 2<=p['N']<=4,'literal quotient size2..4')
    a=p['matrix']
    require(type(a) is list and len(a)==2 and all(type(r) is list and len(r)==2 for r in a),
            'literal2x2 integer character map')
    require(all(type(x) is int and -3<=x<=3 for r in a for x in r),'literal entries-3..3')
    determinant=a[0][0]*a[1][1]-a[0][1]*a[1][0]
    require(determinant!=0,'nonzero determinant for the torus cover')
    n=p['N'];w=tuple(p['weights']);row=matrix_certificate(image_forms(a),w,n)
    base=matrix_certificate(ROOTS,w,n)
    image=sorted({((a[0][0]*x+a[0][1]*y)%n,(a[1][0]*x+a[1][1]*y)%n)
                   for x,y in product(range(n),repeat=2)})
    invertible=gcd(determinant,n)==1
    require(row['group_first_trace']==base['group_first_trace'],'injective character pullback constant coefficient')
    require(len(image)==n*n if invertible else len(image)<n*n,'actual finite character image')
    if invertible:require(row['characteristic_polynomial']==base['characteristic_polynomial'],
                          'coprime finite permutation preserves full spectrum')
    diagonal=None
    if a[0]==[1,0] and a[1][0]==0 and a[1][1]>0:
        rank,det=diagonal_formula(w,n,a[1][1])
        require(row['rank']==rank and int(row['pdet'])==det,'diagonal product reconstruction')
        diagonal={'rank':rank,'pdet':str(det),'gcd':gcd(n,a[1][1])}
    return out({'pulled':row,'standard':base,'matrix':a,'integral_index':abs(determinant),
      'finite_image':[list(x) for x in image],'finite_fiber_cardinality':n*n//len(image),
      'invertible_on_finite_quotient':invertible,'diagonal_formula_check':diagonal,
      'authority':'exact finite integer Gram, character image and Laurent coefficient computation',
      'infinite_law_proved_by_execution':False,'native_geometric_binding':False,
      'automatic_promotions':0})

RULE=Rule('torus-fold-exact',('TorusFoldInput',),'TorusFoldExactCertificate',
          torus_fold,'T278-torus-fold-exact-v1')
INTERFACE=InterfaceSpec(RULE.name,RULE.inputs,RULE.output,(step(RULE.name,slot(0)),))

def pins():
    return {**parent_pins(),**{p:file_sha(ROOT/p) for p in
      ['apoly/theory278_native.py','apoly/theory278_spectral.py']}}

def engine(given):
    parent=parent_engine([]);base_rules={r.name for r in PRIMITIVES}
    base_interfaces={r.name for r in _interfaces()}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=parent.registry.raw_types|{'TorusFoldInput'}),
      extra_rules=tuple(r for n,r in parent._rules.items() if n not in base_rules)+(RULE,),
      extra_interfaces=tuple(r for n,r in parent._interfaces.items() if n not in base_interfaces)+(INTERFACE,),
      pins=pins())
