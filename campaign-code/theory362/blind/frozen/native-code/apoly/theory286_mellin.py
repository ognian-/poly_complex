"""Exact bounded collision jets with a retained formal Log branch."""
from fractions import Fraction
from math import factorial
import sympy as S
from theory257_adjudication import ROOT,install,json_data,file_sha

EG,ELL=S.symbols('EulerGamma ell')
Z={r:S.Symbol('zeta'+str(r)) for r in range(2,8)}
VARS=[EG,ELL]+list(Z.values())

def rat(x):
    if not isinstance(x,str):raise ValueError('rational values must be strings')
    try:q=Fraction(x)
    except (ValueError,ZeroDivisionError):raise ValueError('bad rational')
    if abs(q.numerator)>64 or q.denominator>64:raise ValueError('rational bound')
    return S.Rational(q.numerator,q.denominator)

def poly(x):
    p=S.Poly(S.expand(x),*VARS)
    return {'variables':[str(v) for v in VARS],
        'terms':[{'powers':list(powers),'coefficient':str(c)} for powers,c in p.terms() if c!=0],
        'expression':str(S.expand(x))}

def collision(value):
    if not isinstance(value,dict) or set(value)!={'coefficient','point','factors','branch'}:raise ValueError('exact fields required')
    if value['coefficient']!='Q' or value['branch']!='formal-Log':raise ValueError('coefficient/branch guard')
    p=rat(value['point']); factors=value['factors']
    if not isinstance(factors,list) or not 1<=len(factors)<=8:raise ValueError('factor count')
    rows=[];m=0;C=S.Integer(1)
    for i,f in enumerate(factors):
        if not isinstance(f,dict) or set(f)!={'slope','shift','exponent'}:raise ValueError('factor fields')
        d,e=f['slope'],f['exponent']
        if type(d)!=int or not 1<=abs(d)<=8 or type(e)!=int or e not in (-1,1):raise ValueError('signed slope/exponent')
        a=rat(f['shift']);k=d*p+a
        if k.q!=1 or not -8<=k<=8:raise ValueError('integral local argument in [-8,8] required')
        k=int(k);m+=e*int(k<=0)
        lead=S.Integer(factorial(k-1)) if k>0 else S.Rational((-1)**(-k),d*factorial(-k))
        C*=lead**e;rows.append({'occurrence':i,'slope':d,'shift':str(a),'exponent':e,'local_argument':k,'leading':str(lead)})
    order=max(0,m-1);a={}
    for r in range(1,order+1):
        ar=S.Integer(0)
        for f in rows:
            d,e,k=f['slope'],f['exponent'],f['local_argument']
            universal=-EG*d if r==1 else S.Rational((-1)**r*d**r,r)*Z[r]
            H=sum((S.Rational(1,j**r) for j in range(1,(k-1 if k>0 else -k)+1)),S.Integer(0))
            correction=S.Rational(((-1)**(r+1) if k>0 else 1)*d**r,r)*H
            ar+=e*(universal+correction)
        a[r]=S.expand(ar)
    aa={r:x-(ELL if r==1 else 0) for r,x in a.items()}
    b=[S.Integer(1)]
    for n in range(1,order+1):b.append(S.expand(sum(r*aa[r]*b[n-r] for r in range(1,n+1))/n))
    res=S.expand(C*b[-1]) if m>0 else S.Integer(0)
    return {'status':'constructed','coefficient':'Q[formal named constants]','point':str(p),
        'occurrences':rows,'signed_pole_order':m,'leading_coefficient':str(C),
        'regular_log_jet':[{ 'order':r,'polynomial':poly(x)} for r,x in a.items()],
        'required_jet_order':order,'residue_polynomial':poly(res),
        'residue_prefactor':{'operation':'exp','argument':{'ell_coefficient':str(-p)}},
        'branch':'formal-Log','contour_constructed':False,'automatic_promotions':0}

def packet(factors,p='0'):
    return {'coefficient':'Q','point':p,'branch':'formal-Log',
       'factors':[{'slope':d,'shift':str(a),'exponent':e} for d,a,e in factors]}

def build():
    examples=[([(1,0,1)],1),([(1,0,1)]*2,-2*EG-ELL),
      ([(1,0,1)]*3,((3*EG+ELL)**2+3*Z[2])/2),
      ([(1,0,1),(-1,0,1)],ELL), ([(1,0,1)]*2+[(-1,0,-1)],-1),
      ([(-1,1,1),(-1,0,-1)],0), ([(1,0,1)]*2+[(1,1,1)],-3*EG-ELL)]
    checked=[]
    for f,expected in examples:
        result=collision(packet(f));got=S.sympify(result['residue_polynomial']['expression'],locals={str(x):x for x in VARS})
        assert S.expand(got-expected)==0
        checked.append({'input':packet(f),'result':result})
    # Independent Gamma recurrence for every one-factor leading residue.
    for d in (-3,-1,1,2,5):
        for k in range(-8,9):
            r=collision(packet([(d,k,1)]));expected=S.Rational((-1)**(-k),d*factorial(-k)) if k<=0 else 0
            assert S.sympify(r['residue_polynomial']['expression'])==expected
    bad=[{**packet([(1,0,1)]),'branch':'principal'},packet([(0,0,1)]),packet([(1,'1/2',1)]),
         packet([(True,0,1)]),{**packet([(1,0,1)]),'extra':1},packet([(1,0,2)])]
    for v in bad:
        try:collision(v)
        except ValueError:pass
        else:raise AssertionError('hostile accepted')
    result={'schema':'Theory286Collision-v1','examples':checked,'single_factor_checks':85,
      'hostile_rejections':len(bad),'actual_contour_integrations_executed':0,
      'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in ['theory286-mellin-design.md','theory286-mellin.md','apoly/theory286_mellin.py']],
      'automatic_promotions':0}
    install('theory286-mellin.json',json_data(result));print({'examples':len(checked),'single_factor_checks':85,'hostiles':len(bad)})

if __name__=='__main__':build()
