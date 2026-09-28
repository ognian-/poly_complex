"""Saturated primitive-port fibres and complete integral boundary minima."""
from fractions import Fraction as Q
from math import gcd,isqrt,lcm
from functools import lru_cache
from itertools import product
from copy import deepcopy
import json
import sympy as sp
from theory314_metric import A,energy,frac,ceil_sqrt
from theory257_adjudication import ROOT,install,json_data,file_sha

def extended_gcd(a,b):
    old_r,r=a,b; old_s,s=1,0; old_t,t=0,1
    while r:
        q=old_r//r;old_r,r=r,old_r-q*r;old_s,s=s,old_s-q*s;old_t,t=t,old_t-q*t
    if old_r<0:old_r,old_s,old_t=-old_r,-old_s,-old_t
    return old_r,old_s,old_t

def primitive_basis(covector):
    if type(covector) not in (tuple,list) or len(covector)!=3 or any(type(x) is not int for x in covector):
        raise ValueError('three literal integers required')
    if gcd(*covector)!=1:raise ValueError('primitive integral covector required')
    b=sp.Matrix([covector]); U=sp.eye(3)
    for j in (1,2):
        a,c=int((b*U)[0,0]),int((b*U)[0,j]);g,s,t=extended_gcd(a,c)
        if not g:continue
        V=sp.eye(3);V[0,0]=s;V[j,0]=t;V[0,j]=-c//g;V[j,j]=a//g;U=U*V
    if (b*U)[0,0]==-1:U[:,0]=-U[:,0]
    assert b*U==sp.Matrix([[1,0,0]]) and abs(U.det())==1
    w=U[:,0];B=U[:,1:]
    # Exact Gauss reduction changes the kernel basis by GL2(Z), preserving saturation.
    while True:
        H=B.T*A*B
        if H[1,1]<H[0,0]:B=B*sp.Matrix([[0,1],[1,0]]);continue
        mu=int(sp.floor(H[0,1]/H[0,0]+sp.Rational(1,2)))
        if mu==0:break
        B[:,1]=B[:,1]-mu*B[:,0]
    U=w.row_join(B)
    assert abs(U.det())==1 and b*U==sp.Matrix([[1,0,0]])
    return U

@lru_cache(maxsize=32)
def family(covector):
    U=primitive_basis(covector); b=sp.Matrix(covector); w=U[:,0]; B=U[:,1:]
    H=B.T*A*B;v=A.inv()*b/(b.T*A.inv()*b)[0];alpha=frac(1/(b.T*A.inv()*b)[0])
    period=lcm(*(frac(x).denominator for x in v));c=U.inv()*v
    assert c[0]==1
    upper=frac(H.trace())/4+abs(frac(H[0,1]))/2;lower=frac(H.det()/H.trace())
    radius=ceil_sqrt(upper/lower)+1
    if period>20000 or period*(2*radius+1)**2>3000000:
        raise ValueError('finite receiver enumeration budget; mathematical algorithm has no such cap')
    rows=[]
    # Use integer arithmetic in the hot loop; positive-definite proof encloses all minimizers.
    wi=[int(x) for x in w];Bi=[[int(B[i,j]) for j in range(2)] for i in range(3)]
    for r in range(period):
        centers=[frac(c[i])*r for i in (1,2)];base=[x.numerator//x.denominator for x in centers]
        best=None;states=[]
        for z in product(*(range(k-radius,k+radius+1) for k in base)):
            x=[r*wi[i]+sum(Bi[i][j]*z[j] for j in range(2)) for i in range(3)];val=energy(x)
            if best is None or val<best:best=val;states=[x]
            elif val==best:states.append(x)
        correction=Q(best)-alpha*r*r
        assert 0<=correction<=upper and ((correction==0)==(r==0))
        rows.append({'residue':r,'minimum':best,'correction':str(correction),'minimizers':states})
    return {'covector':list(covector),'unimodular_basis':[[int(x) for x in U.row(i)] for i in range(3)],
      'determinant':int(U.det()),'anchor':wi,'kernel_basis':Bi,'kernel_Gram':[[int(x) for x in H.row(i)] for i in range(2)],
      'continuous_minimizer':list(map(str,v)),'alpha':str(alpha),'period':period,
      'translation':[int(period*x) for x in v],'bound':{'upper':str(upper),'lower':str(lower),'radius':radius},
      'residues':rows}

def receive_family(packet):
    if type(packet) is not dict or set(packet)!={'coefficient','receiver','covector','boundary'}:
        raise ValueError('exact primitive port input required')
    if packet['coefficient']!='Z' or packet['receiver']!='positive-three-state-integral-lattice':
        raise ValueError('integral physical lattice receiver required')
    b=packet['covector'];n=packet['boundary']
    if type(b) is not list:raise ValueError('literal JSON list covector required')
    primitive_basis(b)
    if type(n) is not int or n.bit_length()>256 or max(abs(x).bit_length() for x in b)>32:
        raise ValueError('literal boundary and covector size budget')
    return {'schema':'NativePrimitiveIntegralFamily-v1','input':deepcopy(packet),'family':deepcopy(family(tuple(b))),
      'authority':'saturated exact lattice and exhaustive bounded residues','automatic_promotions':0}

def receive_minimum(packet):
    def literal(x):
        if type(x) is dict:return all(type(k) is str and literal(v) for k,v in x.items())
        if type(x) is list:return all(literal(v) for v in x)
        return x is None or type(x) in (str,int,bool)
    if not literal(packet):raise ValueError('literal JSON packet required')
    if type(packet) is not dict or 'input' not in packet:raise ValueError('derived family required')
    expected=receive_family(packet['input'])
    if json.dumps(packet,sort_keys=True,allow_nan=False)!=json.dumps(expected,sort_keys=True,allow_nan=False):
        raise ValueError('family does not reconstruct exactly')
    f=expected['family'];n=packet['input']['boundary'];k,r=divmod(n,f['period']);row=f['residues'][r]
    value=Q(f['alpha'])*n*n+Q(row['correction']);assert value.denominator==1
    states=[[x[i]+k*f['translation'][i] for i in range(3)] for x in row['minimizers']]
    assert all(energy(x)==value and sum(a*z for a,z in zip(f['covector'],x))==n for x in states)
    return {'schema':'NativePrimitiveIntegralMinimum-v1','covector':f['covector'],'boundary':n,
      'minimum':int(value),'minimizers':states,'period':f['period'],'correction':row['correction'],
      'unimodular_basis':f['unimodular_basis'],'automatic_promotions':0}

def certificate():
    bs=[(2,3,5),(2,4,3),(0,2,3),(-2,3,5),(0,0,-1)]
    fs=[family(b) for b in bs]
    # A rational kernel basis of the right dimension can still miss half the lattice.
    U=primitive_basis((2,3,5));bad=U.copy();bad[:,1]=2*bad[:,1]
    assert abs(bad.det())==2 and sp.Matrix([[2,3,5]])*bad==sp.Matrix([[1,0,0]])
    return {'schema':'Theory315PrimitiveIntegral-v1','families':fs,
      'examples':[receive_minimum(receive_family({'coefficient':'Z','receiver':'positive-three-state-integral-lattice',
        'covector':list(b),'boundary':n})) for b in bs for n in (-7,0,1,7)],
      'hostile_unsaturated_basis':[[int(x) for x in bad.row(i)] for i in range(3)],
      'mathematical_scope':'all primitive integral ports, exact finite terminating algorithm on fixed positive rational form',
      'operational_scope':'3-state named lattice; 32-bit port, 256-bit boundary, period<=20000 and <=3000000 enumerations',
      'automatic_promotions':0}

if __name__=='__main__':
    out=certificate();out['producer']={'path':'apoly/theory315_metric.py','sha256':file_sha(ROOT/'apoly/theory315_metric.py')}
    install('theory315-metric-v4.json',json_data(out));print('PASS saturated arbitrary primitive ports',[f['period'] for f in out['families']])
