"""Exact all-integer boundary families for a named positive integral lattice.

The finite computation is complete by a uniform nearest-lattice bound,
not an extrapolation from a box of boundary values.
"""
from fractions import Fraction as Q
from itertools import product
from math import isqrt, lcm
from functools import lru_cache
import sympy as sp
from theory257_adjudication import ROOT, install, json_data, file_sha

A=sp.Matrix([[48,-16,16],[-16,20,-10],[16,-10,25]])
G=sp.Matrix([[8,-4,2],[-4,4,-2],[2,-2,3]])
PORTS={'coupled':(4,-2,1),'x1':(1,0,0),'x2':(0,1,0),'x3':(0,0,1)}

def frac(x):
    return Q(int(sp.numer(x)),int(sp.denom(x)))

def ceil_sqrt(q):
    k=isqrt(q.numerator//q.denominator)
    return k if k*k==q else k+1

def energy(x):
    return sum(int(A[i,j])*x[i]*x[j] for i in range(3) for j in range(3))

@lru_cache(maxsize=4)
def family(port='coupled'):
    if type(port) is not str or port not in PORTS:
        raise ValueError('named primitive integral port required')
    b=sp.Matrix(PORTS[port]); anchor=next(i for i,v in enumerate(b) if abs(v)==1)
    free=[i for i in range(3) if i!=anchor]
    B=sp.zeros(3,2)
    for j,i in enumerate(free):
        B[i,j]=1; B[anchor,j]=-b[i]/b[anchor]
    H=B.T*A*B
    assert H.det()>0 and H[0,0]>0
    v=A.inv()*b/(b.T*A.inv()*b)[0]
    vv=list(map(frac,v)); alpha=frac(1/(b.T*A.inv()*b)[0])
    period=lcm(*(x.denominator for x in vv))
    translation=[int(period*x) for x in vv]
    assert sum(int(b[i])*translation[i] for i in range(3))==period
    # Round both free coordinates: Q <= trace(H)/4 + |H01|/2.
    upper=frac(H.trace())/4+abs(frac(H[0,1]))/2
    # lambda_min(H) >= det(H)/trace(H), hence any minimizer lies here.
    lower=frac(H.det()/H.trace()); radius=ceil_sqrt(upper/lower)+1
    rows=[]
    for r in range(period):
        center=[vv[i]*r for i in free]
        base=[x.numerator//x.denominator for x in center]
        witnesses=[]; best=None
        for y in product(*(range(k-radius,k+radius+1) for k in base)):
            x=[0,0,0]
            for i,val in zip(free,y): x[i]=val
            x[anchor]=(r-sum(int(b[i])*x[i] for i in free))//int(b[anchor])
            val=energy(x)
            if best is None or val<best: best=val; witnesses=[x]
            elif val==best: witnesses.append(x)
        correction=Q(best)-alpha*r*r
        assert 0<=correction<=upper
        assert (correction==0)==(r==0)
        rows.append({'residue':r,'minimum':best,'correction':str(correction),'minimizers':witnesses})
    z=sp.Symbol('z'); response=sp.factor((b.T*(A-z*G).inv()*b)[0])
    num,den=sp.fraction(response)
    return {'port':port,'covector':list(PORTS[port]),'anchor':anchor,'free_coordinates':free,
            'kernel_basis':[[int(B[i,j]) for j in range(2)] for i in range(3)],
            'kernel_Gram':[[int(H[i,j]) for j in range(2)] for i in range(2)],
            'continuous_minimizer_per_boundary':list(map(str,vv)),
            'continuous_energy_coefficient':str(alpha),'correction_period':period,
            'period_translation':translation,'rounding_upper_bound':str(upper),
            'eigenvalue_lower_bound':str(lower),'enumeration_radius':radius,
            'response':str(response),'visible_modes':int(sp.degree(den,z)),
            'coprime_response':sp.gcd(num,den)==1,'residues':rows}

def minimum(n,port='coupled'):
    if type(n) is not int:
        raise ValueError('literal integer boundary required, not bool or rational alias')
    f=family(port); p=f['correction_period']; k,r=divmod(n,p); row=f['residues'][r]
    alpha=Q(f['continuous_energy_coefficient']); c=Q(row['correction'])
    value=alpha*n*n+c
    assert value.denominator==1
    states=[[x[i]+k*f['period_translation'][i] for i in range(3)] for x in row['minimizers']]
    assert all(energy(x)==value and sum(a*b for a,b in zip(f['covector'],x))==n for x in states)
    return {'port':port,'boundary':n,'minimum':int(value),'continuous_minimum':str(alpha*n*n),
            'correction':str(c),'residue':r,'period':p,'minimizers':states,
            'completeness':'uniform positive-definite bound and exact period translation',
            'automatic_promotions':0}

def certificate():
    fs=[family(k) for k in PORTS]
    assert [f['correction_period'] for f in fs]==[76,5,59,22]
    assert minimum(1)['minimum']==25
    assert all(f['visible_modes']==3 for f in fs)
    examples=[minimum(n,k) for k in PORTS for n in (-153,-77,-1,0,1,7,76,153)]
    return {'schema':'Theory314IntegralBoundaryFamily-v1','families':fs,'examples':examples,
            'degree':'ordinary lattice dimension3, no fractional cell or CW claim',
            'retained_glue':'same embedded Z/4 reconstruction lattice as T313',
            'period_minimality':'zero correction exactly at multiples of the displayed period',
            'authority':'written all-integer argument plus exhaustive residue certificates',
            'not_claimed':['arbitrary integer quadratic optimizer','all integral ports','new CW realization'],
            'automatic_promotions':0}

if __name__=='__main__':
    out=certificate();out['producer']={'path':'apoly/theory314_metric.py','sha256':file_sha(ROOT/'apoly/theory314_metric.py')}
    install('theory314-metric-v2.json',json_data(out))
    print('PASS all-integer boundary families; exact correction periods 76,5,59,22')
