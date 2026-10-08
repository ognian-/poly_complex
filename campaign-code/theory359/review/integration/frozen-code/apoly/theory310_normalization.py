"""Exact literal rank-one idempotent normalization, not a Chow provider."""
from fractions import Fraction

def normalize(value):
    if type(value) is not dict or set(value)!={'coefficient','receiver','matrix','pivot'}:
        raise ValueError('exact rank-one normalization fields required')
    if value['coefficient']!='Q' or value['receiver']!='literal-rank-one-idempotent':
        raise ValueError('wrong coefficient or receiver')
    raw=value['matrix'];pivot=value['pivot']
    if type(raw) is not list or not 1<=len(raw)<=8 or any(type(row) is not list or len(row)!=len(raw) for row in raw):
        raise ValueError('literal square matrix size1..8')
    def q(x):
        if type(x) is int and abs(x).bit_length()<=512:return Fraction(x)
        if type(x) is str and len(x)<=320:
            import re
            if re.fullmatch(r'-?\d+(?:/[1-9]\d*)?',x):
                y=Fraction(x)
                if max(abs(y.numerator).bit_length(),y.denominator.bit_length())<=512:return y
        raise ValueError('bounded exact rational literal required')
    M=[list(map(q,row)) for row in raw];n=len(M)
    if type(pivot) is not list or len(pivot)!=2 or any(type(i) is not int or not 0<=i<n for i in pivot):
        raise ValueError('literal row,column pivot required')
    b,a=pivot;m=M[b][a]
    if not m:raise ValueError('zero pivot')
    if any(sum(M[i][k]*M[k][j] for k in range(n))!=M[i][j] for i in range(n) for j in range(n)):
        raise ValueError('not idempotent')
    u=[M[i][a] for i in range(n)];v=[M[b][j]/m for j in range(n)]
    if any(u[i]*v[j]!=M[i][j] for i in range(n) for j in range(n)):
        raise ValueError('not rank one')
    assert sum(v[i]*u[i] for i in range(n))==1
    return {'status':'constructed','u':list(map(str,u)),'v':list(map(str,v)),'pivot_value':str(m),
            'uv_equals_input':True,'vu_equals_one':True,'scope':'literal matrix only; no supplied Chow factor',
            'automatic_promotions':0}
