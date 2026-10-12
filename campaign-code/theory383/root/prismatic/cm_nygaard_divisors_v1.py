"""Finite, twisted divisor arithmetic for one integral CM companion.

This service neither constructs period-ring elements nor proves its geometric adapter.
"""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys

INPUT='CMNygaardDivisorsInput-v1'
OUTPUT='CMNygaardDivisorsOutput-v1'
CURVE='E3:y^2=x^3-x'

def require(q,msg):
    if not q: raise ValueError(msg)

def number(x,lo,hi,name):
    require(type(x) is int and lo<=x<=hi,name+' integer bounds')
    return x

def frac(x): return [x.numerator,x.denominator]

def compute(r,s):
    # Columns swap at each step. Row signs and divisor multiplicities retain
    # inverse Frobenius: xi_j=phi^(-j)(xi), never a single scalar xi^s.
    rows=[]
    for row in range(2):
        exps=[r-int((j+row)%2==1) for j in range(s)]
        sign=(-1)**((s+row)//2)
        normalized=sum((Fraction(e,3**j) for j,e in enumerate(exps)),Fraction())
        # v(xi)=1 sets the sole normalization. The two limiting valuations
        # result from the independently solved phi^2 period equations.
        limit=Fraction(12*r-(3 if row==0 else 9),8)
        rows.append(dict(row=row,column=(row+s)%2,sign=sign,
            inverse_frobenius_divisor_exponents=exps,
            witt_3adic_exponent=sum(exps),
            mod3_normalized_valuation=frac(normalized),
            limiting_normalized_valuation=frac(limit),
            positive_remaining_valuation=frac(limit-normalized)))
    return rows

def solve(data):
    require(type(data) is dict,'object required')
    require(set(data)=={'schema','curve','coefficient_model','cut','iteration','twist_direction'},'missing or unknown field')
    require(data['schema']==INPUT,'input schema')
    require(data['curve']==CURVE,'fixed CM companion receiver')
    require(data['coefficient_model']=='Ainf-CM-companion-symbolic','symbolic Ainf divisor model required')
    require(data['twist_direction']=='inverse-Frobenius','retained inverse Frobenius required')
    r=number(data['cut'],1,16,'cut');s=number(data['iteration'],1,64,'iteration')
    rows=compute(r,s)
    expected=sorted([s*(r-1)+s//2,s*(r-1)+(s+1)//2])
    require(sorted(x['witt_3adic_exponent'] for x in rows)==expected,'Witt parity comparison')
    require(all(Fraction(*x['positive_remaining_valuation'])>0 for x in rows),'valuation limit bound')
    return dict(schema=OUTPUT,status='checked',automatic_promotions=0,native_ports=0,
        semantic_executable=False,curve=CURVE,cut=r,iteration=s,
        matrix_rows=rows,witt_smith_exponents=expected,witt_length=sum(expected),
        relative_divided_frobenius='F/phi(xi)^r',
        source_transition='[[0,xi^r],[-xi^(r-1),0]] phi^-1',
        modulus='3',valuation_normalization='v(xi mod3)=1',
        authority='finite symbolic divisor arithmetic; source-dependent geometric identification and infinite-limit mathematics are written separately',
        guards=['No period-ring element or descent datum is supplied by this arithmetic checker.',
                'Modulo3 valuations stay bounded; p-adic Witt valuations grow without bound.',
                'Ordinary source intersection does not determine derived or solid tensor-limit exchange.',
                'General filtered exactness from the uncorrected CM paper is unavailable.'])

def unique(pairs):
    d={}
    for k,v in pairs:
        require(k not in d,'duplicate object key');d[k]=v
    return d

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--input',required=True);a=p.parse_args()
    try:
        b=Path(a.input).read_bytes();require(len(b)<=100000,'input byte bound')
        data=json.loads(b,object_pairs_hook=unique,parse_constant=lambda x: (_ for _ in ()).throw(ValueError('nonfinite JSON')))
        out=solve(data)
    except (ValueError,TypeError,UnicodeError,OSError) as e:
        print(json.dumps(dict(schema=OUTPUT,status='guard-rejected',reason=str(e),automatic_promotions=0),sort_keys=True));return 2
    print(json.dumps(out,sort_keys=True));return 0

if __name__=='__main__':sys.exit(main())
