"""Actual four-corner balanced quotient and retained graded pentagon."""
from itertools import product
from copy import deepcopy
from functools import lru_cache
from theory317_corner import rank
from theory257_adjudication import ROOT,install,json_data,file_sha

def relations():
    basis=list(product(range(2),repeat=4));idx={x:i for i,x in enumerate(basis)};rows=[]
    for i,j,k,l,a,b in product(range(2),repeat=6):
        row=[0]*16
        if i==a:row[idx[(b,j,k,l)]]+=1
        if b==j:row[idx[(i,a,k,l)]]-=1
        rows.append(row)
        row=[0]*16
        if k==a:row[idx[(i,j,b,l)]]+=1
        if b==l:row[idx[(i,j,k,a)]]-=1
        rows.append(row)
    return basis,rows

@lru_cache(maxsize=1)
def tensor_table():
    import json
    data=json.loads((ROOT/'theory315-rdic-v5.json').read_text())
    # Locate the actual checked structure table without reconstructing unrelated spectra.
    def find(v):
        if isinstance(v,dict):
            if 'structure_constants' in v:return v['structure_constants']
            for w in v.values():
                t=find(w)
                if t is not None:return t
        if isinstance(v,list):
            for w in v:
                t=find(w)
                if t is not None:return t
    table=find(data)
    if table is None or len(table)!=64:raise ValueError('missing inherited tensor')
    for n,(i,j,k,a) in enumerate(table):
        if [i,j]!=[n//8,n%8] or k!=i^j or a not in (-1,1):raise ValueError('malformed tensor')
    return tuple(tuple(x) for x in table)

def alpha(i,j):return tensor_table()[8*i+j][3]
def phi(i,j,k):return alpha(i,j)*alpha(i^j,k)*alpha(j,k)*alpha(i,j^k)
def signs(a,b,c,d):
    return [alpha(a,b)*alpha(a^b,c)*alpha(a^b^c,d),
            alpha(b,c)*alpha(a,b^c)*alpha(a^b^c,d),
            alpha(b,c)*alpha(b^c,d)*alpha(a,b^c^d),
            alpha(c,d)*alpha(b,c^d)*alpha(a,b^c^d),
            alpha(a,b)*alpha(c,d)*alpha(a^b,c^d)]

def receive_packet(p):
    if type(p) is not dict or set(p)!={'receiver','coefficient','grades','coefficient_indices'}:raise ValueError('exact balanced path fields')
    if p['receiver']!='M4-four-corner-graded-path' or p['coefficient']!='Q-octonion-tensor-in-C':raise ValueError('named corner law receiver')
    g=p['grades'];v=p['coefficient_indices']
    if type(g) is not list or len(g)!=4 or any(type(x) is not int or not 0<=x<8 for x in g):raise ValueError('four literal grades')
    if type(v) is not list or len(v)!=4 or any(type(x) is not int or x not in (1,2) for x in v):raise ValueError('four actual corner indices')
    basis,rows=relations();coeff=[int(i==j and k==l) for i,j,k,l in basis]
    assert rank(rows)==15 and all(sum(x*y for x,y in zip(row,coeff))==0 for row in rows)
    a,b,c,d=g;left=phi(b,c,d)*phi(a,b^c,d)*phi(a,b,c);right=phi(a^b,c,d)*phi(a,b,c^d)
    assert left==right
    factor=int(v[0]==v[1] and v[2]==v[3]);sg=signs(*g)
    return {'schema':'NativeBalancedFourCornerPath-v1','input':deepcopy(p),
      'raw_coefficient_dimension':16,'balancing_relation_rank':15,'balanced_coefficient_dimension':1,
      'trace_dimensions':['1024','2','1022'],'pentagon_signs':[left,right],
      'coefficient_product':factor,'parenthesization_coefficients':[factor*s for s in sg],
      'output_grade':a^b^c^d,'ordinary_composites_equal_at_input':len(set(factor*s for s in sg))==1,
      'ordinary_associativity_claimed':False,'automatic_promotions':0}

def fixture():
    g=next(list(g) for g in product(range(1,8),range(1,8),range(1,8),[0]) if len(set(signs(*g)))>1)
    return {'receiver':'M4-four-corner-graded-path','coefficient':'Q-octonion-tensor-in-C',
            'grades':g,'coefficient_indices':[1,1,2,2]}

if __name__=='__main__':
    for a,b,c,d in product(range(8),repeat=4):
        assert phi(b,c,d)*phi(a,b^c,d)*phi(a,b,c)==phi(a^b,c,d)*phi(a,b,c^d)
    r=receive_packet(fixture());assert not r['ordinary_composites_equal_at_input']
    install('theory318-corner.json',json_data({'schema':'Theory318FourCorner-v1','witness':r,
      'pentagon_grade_checks':4096,'coefficient_relations':relations()[1],
      'source_tensor':{'path':'theory315-rdic-v5.json','sha256':file_sha(ROOT/'theory315-rdic-v5.json')},
      'producer':{'path':'apoly/theory318_corner.py','sha256':file_sha(ROOT/'apoly/theory318_corner.py')},'automatic_promotions':0}))
    print('PASS actual four-corner quotient and graded pentagon')
