"""Unit-slope Gamma ratios with exact occurrence and finite-divisor certificates."""
from collections import defaultdict
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[1]

def rat(x):
    if type(x) is not list or len(x)!=2 or any(type(a) is not int for a in x):
        raise ValueError('literal rational pair')
    n,d=x
    if not 1<=d<=16 or abs(n)>128: raise ValueError('rational bounds')
    return Q(n,d)

def pair(x): return [x.numerator,x.denominator]

def normalize(data):
    if type(data) is not dict or set(data)!={'factors','points','coefficient'} or data['coefficient']!='Q':
        raise ValueError('exact fields factors,points,coefficient=Q')
    factors,points=data['factors'],data['points']
    if type(factors) is not list or not 1<=len(factors)<=16: raise ValueError('1..16 factors')
    if type(points) is not list or len(points)>64: raise ValueError('0..64 points')
    points=list(map(rat,points))
    bases=defaultdict(int); roots=defaultdict(int); ledger=[]; ids=set(); scalar=1
    for obj in factors:
        if type(obj) is not dict or set(obj)!={'id','direction','exponent','shift'}:
            raise ValueError('exact factor fields')
        i,d,e,a=obj['id'],obj['direction'],obj['exponent'],rat(obj['shift'])
        if type(i) is not str or not i or len(i)>80 or i in ids: raise ValueError('unique occurrence ID')
        if type(d) is not int or d not in (-1,1) or type(e) is not int or e not in (-1,1):
            raise ValueError('literal unit direction and exponent')
        if abs(a)>8: raise ValueError('shift abs<=8')
        ids.add(i); n=a.numerator//a.denominator; f=a-n
        bases[d,f]+=e; factors_out=[]
        for k in (range(n) if n>=0 else range(n,0)):
            power=e*(1 if n>=0 else -1); r=-(f+k)/d
            roots[r]+=power
            if d==-1 and power%2: scalar=-scalar
            factors_out.append({'root':pair(r),'power':power,'leading_sign':d})
        ledger.append({'id':i,'direction':d,'exponent':e,'shift':pair(a),
                       'fraction':pair(f),'integer_shift':n,'linear_occurrences':factors_out})
    gamma=[{'direction':d,'fraction':pair(f),'exponent':e} for (d,f),e in sorted(bases.items()) if e]
    linear=[{'root':pair(r),'power':p} for r,p in sorted(roots.items()) if p]
    orders=[]
    for p in points:
        order=sum(e for (d,f),e in bases.items() if (d*p+f).denominator==1 and d*p+f<=0)-roots.get(p,0)
        orders.append({'point':pair(p),'signed_pole_order':order,
                       'kind':'pole' if order>0 else 'zero' if order<0 else 'regular_nonzero'})
    return {'scalar_sign':scalar,'gamma_bases':gamma,'linear_factors':linear,
            'occurrences':ledger,'orders':orders,'coefficient':'Q',
            'contour_certified':False,'source_record_binding':False}

def raw_order(factors,p):
    out=0
    for row in factors:
        z=row['direction']*p+Q(*row['shift'])
        if z.denominator==1 and z<=0: out+=row['exponent']
    return out

def factor(i,d,e,a): return {'id':i,'direction':d,'exponent':e,'shift':pair(Q(a))}

def build():
    rows=[]; checks=0
    grid=[Q(k,6) for k in range(-36,37)]
    for d in (-1,1):
        for e in (-1,1):
            for den in (1,2,3):
                for n in range(-4*den,4*den+1):
                    fs=[factor('a',d,e,Q(n,den)),factor('b',d,-e,0),factor('opposite',-d,1,Q(1,2))]
                    for chunk in (grid[:40],grid[40:]):
                        out=normalize({'factors':fs,'points':list(map(pair,chunk)),'coefficient':'Q'})
                        assert [r['signed_pole_order'] for r in out['orders']]==[raw_order(fs,p) for p in chunk]
                        checks+=len(chunk)
                    rows.append({'direction':d,'exponent':e,'shift':pair(Q(n,den))})
    fs=[factor('s',1,1,0),factor('half',1,1,Q(1,2)),factor('minus',-1,1,0),factor('den',1,-1,-1)]
    witness=normalize({'factors':fs,'points':[[0,1],[1,1],[2,1],[-1,2]],'coefficient':'Q'})
    assert [r['signed_pole_order'] for r in witness['orders']]==[1,0,1,1]
    sign=normalize({'factors':[factor('n',-1,1,1),factor('d',-1,-1,0)],'points':[[0,1]],'coefficient':'Q'})
    assert sign['scalar_sign']==-1 and sign['linear_factors']==[{'root':[0,1],'power':1}]
    # Meromorphic recurrence identity at nonpoles, independently evaluated.
    import mpmath as mp
    mp.mp.dps=60; numerical=0
    for row in rows[::7]:
        fs=[factor('a',row['direction'],row['exponent'],Q(*row['shift'])),factor('b',row['direction'],-row['exponent'],0)]
        got=normalize({'factors':fs,'points':[],'coefficient':'Q'}); s=mp.mpc('.731','.417')
        val=lambda q:mp.mpf(q[0])/q[1]
        raw=mp.mpc(1)
        for f in fs: raw*=mp.gamma(f['direction']*s+val(f['shift']))**f['exponent']
        norm=mp.mpc(got['scalar_sign'])
        for f in got['gamma_bases']: norm*=mp.gamma(f['direction']*s+val(f['fraction']))**f['exponent']
        for f in got['linear_factors']: norm*=(s-val(f['root']))**f['power']
        assert abs(raw-norm)<mp.mpf('1e-45')*max(1,abs(raw)); numerical+=1
    bad=0
    for mutation in ('slope','bool','duplicate','extra','coefficient'):
        data={'factors':json.loads(json.dumps(fs)),'points':[],'coefficient':'Q'}
        if mutation=='slope':data['factors'][0]['direction']=2
        if mutation=='bool':data['factors'][0]['exponent']=True
        if mutation=='duplicate':data['factors'][1]['id']=data['factors'][0]['id']
        if mutation=='extra':data['extra']=0
        if mutation=='coefficient':data['coefficient']='R'
        try:normalize(data)
        except ValueError:bad+=1
        else:raise AssertionError('guard failed')
    out={'schema':'Theory285GammaNormalizer-v1','packets':len(rows),'exact_point_checks':checks,
         'numerical_identity_checks':numerical,'numerical_not_proof':True,'hostile_rejections':bad,
         'witness':witness,'negative_slope':sign,'automatic_promotions':0,
         'pins':[{'path':p,'sha256':sha256((ROOT/p).read_bytes()).hexdigest()} for p in
                 ('theory285-mellin-design.md','theory285-mellin.md','apoly/theory285_mellin.py')]}
    path=ROOT/'theory285-mellin.json'
    if path.exists():raise RuntimeError('append a new receipt')
    path.write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
    print({k:out[k] for k in ('packets','exact_point_checks','numerical_identity_checks','hostile_rejections')})

if __name__=='__main__':build()
