"""Exact code-carry extension over F2; no automatic lattice binding."""
def bits(v,n):
    if type(v) is not list or len(v)!=n or any(type(x) is not int or x not in (0,1) for x in v):
        raise ValueError('literal binary vector with exact dimension required')
    return v[:]
def add(a,b):return [x^y for x,y in zip(a,b)]
def syndrome(H,p):return [sum(x*y for x,y in zip(row,p))%2 for row in H]
def rank(rows):
    basis={}
    for row in rows:
        v=sum(b<<i for i,b in enumerate(row))
        while v:
            i=v.bit_length()-1
            if i not in basis:basis[i]=v;break
            v^=basis[i]
    return len(basis)
def validate_H(H):
    if type(H) is not list or not 1<=len(H)<=8 or type(H[0]) is not list or not 1<=len(H[0])<=64:
        raise ValueError('bounded1..8 by1..64 binary H required')
    H=[bits(row,len(H[0])) for row in H]
    if rank(H)!=len(H):raise ValueError('full row rank required')
    return H
def element(H,v):
    if type(v) is not dict or set(v)!={'tail','carry'}:raise ValueError('exact tail/carry fields')
    p=bits(v['tail'],len(H[0]));a=bits(v['carry'],len(H))
    if any(syndrome(H,p)):raise ValueError('tail must lie in ker H')
    return {'tail':p,'carry':a}
def plus(H,x,y):
    c=add(x['tail'],y['tail']);k=syndrome(H,[a*b for a,b in zip(x['tail'],y['tail'])])
    return {'tail':c,'carry':add(add(x['carry'],y['carry']),k)}
def certificate(v):
    if type(v) is not dict or set(v)!={'H','left','right','coefficient','receiver'}:raise ValueError('exact code-carry fields')
    if v['coefficient']!='F2' or v['receiver']!='finite-binary-code-carry-group':raise ValueError('wrong receiver/coefficient')
    H=validate_H(v['H']);x=element(H,v['left']);y=element(H,v['right']);z=plus(H,x,y)
    n=len(H[0]);r=len(H)
    support=[j for j,b in enumerate(x['tail']) if b]
    columns=[[row[j] for row in H] for j in support]
    span_rank=rank(columns)
    carry_in_span=rank(columns+[x['carry']])==span_rank
    return {'status':'constructed','sum':z,'code_dimension':n-r,'carry_dimension':r,'extension_dimension':n,
      'support_syndrome_rank':span_rank,'left_carry_in_support_span':carry_in_span,
      'scope':'abstract F2 code-carry group; minimum requires separate actual rational frame binding',
      'lattice_minimum_claimed':False,'automatic_promotions':0}
