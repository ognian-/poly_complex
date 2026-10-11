#!/usr/bin/env python3
"""Exact bounded polynomial finite-specialization checker; no external dependencies."""
import argparse, itertools, json, math, pathlib, sys
SCHEMA = 'FiniteHorizontalSpecializationInput-v1'

class GuardError(ValueError):
    pass

def require(condition, message):
    if not condition:
        raise GuardError(message)

def integer(x, lo, hi, label):
    require(type(x) is int and lo <= x <= hi, label)
    return x

def add(a, b, factor=1):
    out = dict(a)
    for e, c in b.items():
        out[e] = out.get(e, 0) + factor*c
        if not out[e]:
            del out[e]
    return out

def mul(a, b):
    out = {}
    for e, c in a.items():
        for f, d in b.items():
            g = tuple(x+y for x, y in zip(e, f))
            out[g] = out.get(g, 0) + c*d
    return {e:c for e,c in out.items() if c}

def determinant(m, s):
    out = {}
    for perm in itertools.permutations(range(len(m))):
        sign = (-1)**sum(perm[i] > perm[j] for i in range(len(m)) for j in range(i+1,len(m)))
        term = {(0,)*s: sign}
        for i,j in enumerate(perm):
            term = mul(term, m[i][j])
        out = add(out, term)
    return out

def vp(x, p):
    if x == 0:
        return None
    v=0
    while x % p == 0:
        x //= p
        v += 1
    return v

def evaluate(f,p):
    return sum(c*p**sum(e) for e,c in f.items())

def minimum(xs):
    ys=[x for x in xs if x is not None]
    return min(ys) if ys else None

def differences(xs):
    return [xs[0]]+[b-a for a,b in zip(xs,xs[1:])]

def solve(data):
    require(type(data) is dict and set(data)=={'schema','prime','variables','matrix'}, 'exact input fields required')
    require(data['schema']==SCHEMA, 'unknown schema')
    p=integer(data['prime'],2,997,'prime must be an integer in [2,997]')
    require(all(p%d for d in range(2,math.isqrt(p)+1)), 'prime is composite')
    s=integer(data['variables'],1,4,'variables must be an integer in [1,4]')
    raw=data['matrix']
    require(type(raw) is list and 1<=len(raw)<=3, 'matrix size must be in [1,3]')
    n=len(raw); matrix=[]
    for row in raw:
        require(type(row) is list and len(row)==n,'matrix must be square')
        out=[]
        for terms in row:
            require(type(terms) is list and len(terms)<=8,'each polynomial allows at most eight sparse terms')
            poly={}
            for term in terms:
                require(type(term) is dict and set(term)=={'coefficient','powers'},'term fields must be coefficient and powers')
                c=integer(term['coefficient'],-10**9,10**9,'coefficient must be an integer of absolute value at most 10^9')
                powers=term['powers']
                require(type(powers) is list and len(powers)==s,'wrong powers dimension')
                e=tuple(integer(x,0,16,'powers must be integers in [0,16]') for x in powers)
                require(sum(e)<=16,'total degree exceeds sixteen')
                poly=add(poly,{e:c})
            out.append(poly)
        matrix.append(out)
    det=determinant(matrix,s)
    require(bool(det),'determinant is zero: generic acyclicity fails')
    det_vertical=evaluate(det,p)
    require(det_vertical!=0,'specialized determinant is zero: vertical acyclicity fails')
    require(len(det)==1 and abs(next(iter(det.values())))==1,
            'horizontal support requires determinant to be a unit (+/-1) times a monomial; p-factors and other coefficients are excluded')
    cumulative=[[] for _ in range(s)]; vertical=[]; minor_receipts=[]
    for k in range(1,n+1):
        vals=[[] for _ in range(s)]; vv=[]
        for rows in itertools.combinations(range(n),k):
            for cols in itertools.combinations(range(n),k):
                f=determinant([[matrix[i][j] for j in cols] for i in rows],s)
                branches=[min(e[j] for e in f) if f else None for j in range(s)]
                sv=evaluate(f,p); v=vp(sv,p)
                for j in range(s): vals[j].append(branches[j])
                vv.append(v)
                minor_receipts.append({'size':k,'rows':list(rows),'columns':list(cols),
                    'polynomial':[{'coefficient':c,'powers':list(e)} for e,c in sorted(f.items())],
                    'branch_valuations':branches,'specialized_value':sv,'specialized_valuation':v})
        for j in range(s): cumulative[j].append(minimum(vals[j]))
        vertical.append(minimum(vv))
    require(all(v is not None for v in vertical),'unexpected rank loss')
    lower=[sum(cumulative[j][k] for j in range(s)) for k in range(n)]
    require(all(v>=a for v,a in zip(vertical,lower)),'internal minor-divisibility failure')
    require(vertical[-1]==lower[-1],'internal determinant length failure')
    return {'schema':'FiniteHorizontalSpecializationReceipt-v1','status':'accepted',
        'authority':'exact-finite-polynomial-checker','automatic_promotions':0,
        'native_source_port':False,'prime':p,'variables':s,'size':n,
        'coefficient_ring':'Z[xi_1,...,xi_s]','complex_degrees':[0,1],
        'determinant':[{'coefficient':c,'powers':list(e)} for e,c in sorted(det.items())],
        'specialized_matrix':[[evaluate(f,p) for f in row] for row in matrix],
        'specialized_determinant':det_vertical,
        'branch_determinantal_valuations':cumulative,
        'branch_smith_valuations':[differences(v) for v in cumulative],
        'specialized_determinantal_valuations':vertical,
        'specialized_smith_valuations':differences(vertical),
        'cumulative_branch_lower_bounds':lower,
        'specialization_excesses':[v-a for v,a in zip(vertical,lower)],
        'horizontal_total_length':lower[-1],'vertical_length':vertical[-1],
        'minors':minor_receipts,
        'non_claims':['No A_inf realization','No geometric Nygaard identification',
          'No Frobenius or infinite tower bridge','No native atlas composition']}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',help='JSON input file, at most 65536 bytes')
    args=parser.parse_args()
    try:
        path=pathlib.Path(args.input)
        require(path.stat().st_size<=65536,'input exceeds 65536 bytes')
        data=json.loads(path.read_text())
        output=solve(data)
    except (GuardError,OSError,ValueError,TypeError) as error:
        print(json.dumps({'schema':'FiniteHorizontalSpecializationReceipt-v1','status':'rejected','reason':str(error),'automatic_promotions':0},sort_keys=True))
        return 2
    print(json.dumps(output,sort_keys=True,indent=2))
    return 0

if __name__=='__main__':
    sys.exit(main())
