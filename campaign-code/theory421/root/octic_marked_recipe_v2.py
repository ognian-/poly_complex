"""Exact rational cycle-recipe compiler on the named Fermat V1 plane.

This is a standalone candidate service, pending root admission. Saturated
ideal templates are literal inherited equation specifications, not expanded
Groebner bases or a general marked-class inverse.
"""
from pathlib import Path
from fractions import Fraction
from hashlib import sha256
from itertools import product
import argparse,json,re
ROOT=next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file())
SOURCE='campaign-code/theory418/root/octic/native-source-graph-output-v1.json'
MATRICES='campaign-code/theory421/root/octic-native-slice-output-v2.json'

def pin(path):
    b=(ROOT/path).read_bytes()
    return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())

def rational(x):
    if type(x) is not str or not re.fullmatch(r'-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?',x):
        raise ValueError('Canonical exact rational strings required')
    value=Fraction(x)
    if str(value)!=x:raise ValueError('Reduced rational representation required')
    return value

def construct(value):
    if type(value) is not dict or set(value)!={'receiver','r','s','sigma','tau'}:
        raise ValueError('Exact receiver, r, s, sigma and tau required')
    if value['receiver']!='Fermat-octic-original-V1-equation-cycle':
        raise ValueError('Only the named original V1 receiver is supported')
    if any(type(value[k]) is not int or value[k] not in (-1,1) for k in ('sigma','tau')):
        raise ValueError('Both retained branch signs are required')
    r,s=rational(value['r']),rational(value['s'])
    data=json.loads((ROOT/MATRICES).read_bytes())
    branch=next(b for b in data['branches'] if (b['sigma'],b['tau'])==(value['sigma'],value['tau']))
    eps,eta=branch['epsilon'],branch['eta']
    c0=(eps*r+eta*s)/16;c1=(-eta*r+eps*s)/16
    assert 8*(eps*c0-eta*c1)==r and 8*(eta*c0+eps*c1)==s
    cos=[1,0,-1,0];sin=[0,1,0,-1]
    terms=[]
    for a,b in product(range(8),repeat=2):
        coefficient=(c0*cos[(a+b)%4]+c1*sin[(a+b)%4])/32
        if coefficient:
            terms.append(dict(line=[a,b],coefficient=str(coefficient),
                source_triples=[[f'zeta8^(-{a})*X0',f'zeta8^(-{a})*X1','X2'],
                                [f'zeta8^(-{b})*X3',f'zeta8^(-{b})*X4','X5']],
                template='inherited_saturated_graph_ideal'))
    group=[list(g)for g in product(range(8),repeat=4) if (2*(g[2]+g[3])-g[0]-g[1])%8==0]
    assert len(group)==512
    return dict(schema='Theory421MarkedOcticEquationRecipe-v2',automatic_promotions=0,
        input=value,cycle_basis_coefficients=[str(c0),str(c1)],line_terms=terms,
        ideal_template=pin(SOURCE),comparison=pin(MATRICES),
        specialized_parameters={'ell':'-1-(zeta8+zeta8^3)','lambda':'zeta8+zeta8^3-2',
            'r':'(32/3)*(1-(zeta8+zeta8^3))','r_definition':'-64*(ell+1)/(ell^2-3)',
            's':'0','t':'0','d_s_squared':branch['d_squared'],'d_t':'d_s',
            'a_native_squared':branch['a_squared']},
        parameter_namespace='specialized_parameters.r is the isogeny translation in the graph template; input.r is an unrelated marked-class coefficient. zeta8=exp(pi*i/4), i=zeta8^2. Either simultaneous sign of d_s=d_t gives the same graph ideal.',
        inherited_saturated_graph_ideal=json.loads((ROOT/SOURCE).read_bytes()),
        projector={'group_on_coordinates':['X3','X4','X2','X5'],'group_exponents':group,
            'coefficient_per_action':'1/1024','minus_companion':'compose with X2 -> i*X2, coefficient -1/1024',
            'action_on_ideal':'Literal diagonal pullback substitution in every ideal generator; combine identical supports.'},
        interpretation='Finite rational linear combination of explicitly specified saturated polynomial ideals. All line terms are subsequently acted on by the displayed rational projector.',
        support_degree=896,generic_proper_push_multiplicity=1,
        marked_class=[str(r),str(s)],
        authority='Candidate standalone construction; the new compact comparison proof requires independent/root admission.',
        remaining=['Expanded minimal Groebner bases are not computed.',
            'No integral saturation, general Hodge inverse, bad-fiber extension or Chow equality asserted.'])

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--input',required=True)
    args=parser.parse_args();print(json.dumps(construct(json.loads(Path(args.input).read_text())),indent=2,sort_keys=True))
