"""Actual divisor-product synthesis on E^n, E=C/(Z+iZ), n<=4.

The general proof is in theory261-cm-cycle-theorem.md. The bounded receiver
uses the oriented integral basis a_i=dx_i,b_i=dy_i. It does not identify a
different variety's cohomology with this carrier from a numerical profile.
"""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
from functools import lru_cache
from math import comb
from theory261_lattices import rank, rref, solve_columns


def wedge(left,right):
    out={}
    for a,x in left.items():
        for b,y in right.items():
            if set(a)&set(b):
                continue
            k=tuple(sorted(a+b))
            sign=(-1)**sum(i>j for i in a for j in b)
            out[k]=out.get(k,0)+sign*x*y
    return {k:v for k,v in out.items() if v}


def j_action(term):
    out={}
    for pos,k in enumerate(term):
        changed=list(term);changed[pos]=k+1 if k%2==0 else k-1
        if len(set(changed))<len(changed):
            continue
        sign=(1 if k%2==0 else -1)*(-1)**sum(changed[i]>changed[j]
                 for i in range(len(changed)) for j in range(i+1,len(changed)))
        key=tuple(sorted(changed));out[key]=out.get(key,0)+sign
    return {k:v for k,v in out.items() if v}


def divisor_packet(n):
    rows=[]
    for i in range(n):
        rows.append((f'H{i+1}',{(2*i,2*i+1):1},f'pullback of [O] from factor {i+1}'))
    for i,j in combinations(range(n),2):
        rows.append((f'C{i+1}{j+1}',{(2*i,2*j+1):1,(2*i+1,2*j):-1},
                     f'H{i+1}+H{j+1}-pullback of diagonal from factors {i+1},{j+1}'))
        rows.append((f'D{i+1}{j+1}',{(2*i,2*j):1,(2*i+1,2*j+1):1},
                     f'pullback of graph of multiplication by i from factors {i+1},{j+1}-H{i+1}-H{j+1}'))
    return rows


def independent_columns(a):
    return rref(a)[1]


@lru_cache(maxsize=20)
def build(n,p):
    if type(n) is not int or type(p) is not int or not 1<=n<=4 or not 0<=p<=n:
        raise ValueError('native CM product bounds: 1<=n<=4 and 0<=codimension<=n')
    basis=list(combinations(range(2*n),2*p));idx={k:i for i,k in enumerate(basis)}
    divs=divisor_packet(n);products=[];vectors=[]
    for chosen in combinations_with_replacement(range(len(divs)),p):
        value={():1}
        for i in chosen:
            value=wedge(value,divs[i][1])
        products.append([divs[i][0] for i in chosen])
        vectors.append([value.get(k,0) for k in basis])
    M=[[v[i] for v in vectors] for i in range(len(basis))]
    piv=independent_columns(M)
    selected=[[row[j] for j in piv] for row in M]
    J=[[0 for _ in basis] for _ in basis]
    for j,k in enumerate(basis):
        for term,c in j_action(k).items():
            J[idx[term]][j]=c
    expected=comb(n,p)**2
    if len(piv)!=expected or len(basis)-rank(J)!=expected:
        raise AssertionError('cycle span / Hodge kernel mismatch')
    if any(sum(J[i][k]*selected[k][j] for k in range(len(basis)))
           for i in range(len(basis)) for j in range(len(piv))):
        raise AssertionError('proposed divisor product not Hodge')
    return {'n':n,'codimension':p,'exterior_basis':[list(k) for k in basis],
      'basis_convention':'a_i=dx_i,b_i=dy_i on E=C/(Z+iZ), interleaved indices 0..2n-1',
      'divisor_recipes':{name:recipe for name,_,recipe in divs},
      'selected_products':[products[j] for j in piv], 'cycle_matrix':selected,
      'hodge_operator':J,'rational_hodge_dimension':expected,
      'candidate_products':len(products),'all_divisor_count':len(divs),
      'coefficient':'Q','carrier':'E^n, E=C/(Z+iZ), origin fixed',
      'automatic_promotions':0}


def exact_entry(x):
    if type(x) is int:
        return F(x)
    if isinstance(x,str):
        # Rational strings only: no decimal or scientific-notation approximation.
        pieces=x.split('/')
        if len(pieces) in (1,2) and all(p.lstrip('+-').isdigit() for p in pieces):
            return F(x)
    raise ValueError('integer or rational-string cohomology coordinates required')


def construct(kind,payload):
    try:
        if kind not in ('cm-cycle-basis','cm-cycle-synthesis'):
            raise ValueError('unknown CM constructor')
        fields={'carrier','coefficient','n','codimension'}
        if kind=='cm-cycle-synthesis':fields.add('class')
        if not isinstance(payload,dict) or set(payload)!=fields:
            raise ValueError('exact CM-product payload fields required')
        if payload['carrier']!='E=C/(Z+iZ)' or payload['coefficient']!='Q':
            raise ValueError('only the named CM elliptic product and rational coefficients are supported')
        data=build(payload['n'],payload['codimension'])
        if kind=='cm-cycle-basis':
            # Detach cached structures before exposing them to callers.
            from copy import deepcopy
            return {'status':'constructed','value':deepcopy(data)}
        value=payload['class']
        if not isinstance(value,list) or len(value)!=len(data['exterior_basis']):
            raise ValueError('class dimension differs from named exterior degree')
        v=[exact_entry(x) for x in value]
        response=[sum(F(a)*x for a,x in zip(row,v)) for row in data['hodge_operator']]
        if any(response):
            return {'status':'obstructed','value':{'reason':'supplied class is not of Hodge type (p,p)',
              'hodge_response':[str(x) for x in response], 'carrier':data['carrier'],
              'n':data['n'],'codimension':data['codimension'],'automatic_promotions':0}}
        c=solve_columns(data['cycle_matrix'],v)
        if any(sum(F(a)*x for a,x in zip(row,c))!=target for row,target in zip(data['cycle_matrix'],v)):
            raise AssertionError('cycle synthesis reconstruction failed')
        from copy import deepcopy
        return {'status':'constructed','value':deepcopy({'carrier':data['carrier'],'n':data['n'],
          'codimension':data['codimension'],'coefficient':'Q',
          'cycle':[{ 'coefficient':str(x),'divisor_product':prod} for x,prod in zip(c,data['selected_products']) if x],
          'divisor_recipes':data['divisor_recipes'], 'input_class':[str(x) for x in v],
          'basis_convention':data['basis_convention'],'reconstruction_exact':True,
          'effective_cycle_claim':False,'integral_saturation_claim':False,'automatic_promotions':0})}
    except (ValueError,TypeError,KeyError,IndexError,ZeroDivisionError) as error:
        return {'status':'rejected','reason':str(error)}
