"""Exact Gaussian-rational fibres of a genuine P2 chart/law construction.

Finite fibre tests do not certify arbitrary smooth sections globally. Global
formula proofs and the supplied-section gluing criterion are in the companion.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from copy import deepcopy
from itertools import product


@dataclass(frozen=True)
class G:
    re: F = F(0)
    im: F = F(0)
    def __add__(self, b):
        b = coerce(b); return G(self.re+b.re, self.im+b.im)
    __radd__ = __add__
    def __neg__(self): return G(-self.re, -self.im)
    def __sub__(self, b): return self+-coerce(b)
    def __rsub__(self, b): return coerce(b)+-self
    def __mul__(self, b):
        b = coerce(b); return G(self.re*b.re-self.im*b.im, self.re*b.im+self.im*b.re)
    __rmul__ = __mul__
    def conjugate(self): return G(self.re, -self.im)
    def __truediv__(self, b):
        b = coerce(b); n=b.re*b.re+b.im*b.im
        if not n: raise ValueError('nonzero overlap denominator required')
        a=self*b.conjugate(); return G(a.re/n,a.im/n)
    def __bool__(self): return bool(self.re or self.im)


def coerce(x): return x if type(x) is G else G(F(x))
def rat(x):
    if type(x) is not str or len(x)>64: raise ValueError('bounded canonical rational string required')
    try: q=F(x)
    except (ValueError, ZeroDivisionError): raise ValueError('rational string required') from None
    if str(q)!=x or max(q.numerator.bit_length(),q.denominator.bit_length())>128:
        raise ValueError('canonical rational within 128 bits required')
    return q
def gaussian(x):
    if type(x) is not list or len(x)!=2: raise ValueError('Gaussian rational pair required')
    return G(rat(x[0]),rat(x[1]))
def enc(x):
    if type(x) is G: return [str(x.re),str(x.im)]
    return [enc(y) for y in x]
def mat(x,n):
    if type(x) is not list or len(x)!=n or any(type(r) is not list or len(r)!=n for r in x):
        raise ValueError('literal square Gaussian matrix required')
    return [[gaussian(v) for v in row] for row in x]
def eye(n): return [[coerce(int(i==j)) for j in range(n)] for i in range(n)]
def mm(a,b): return [[sum((a[i][k]*b[k][j] for k in range(len(b))),G()) for j in range(len(b[0]))] for i in range(len(a))]
def star(a): return [[a[j][i].conjugate() for j in range(len(a))] for i in range(len(a[0]))]
def sub(a,b): return [[x-y for x,y in zip(r,s)] for r,s in zip(a,b)]
def iszero(a): return not any(bool(x) for r in a for x in r)
def axes(i): return [k for k in range(3) if k!=i]
def coordinates(z,i): return [z[k]/z[i] for k in axes(i)]
def jacobian(z,i,j):
    """Tangent coordinates in chart i map to those in chart j."""
    v=[a/z[i] for a in z]; denominator=v[j]
    return [[(coerce(int(k==l))*denominator-v[k]*int(j==l))/(denominator*denominator)
             for l in axes(i)] for k in axes(j)]
def metric(z,i):
    w=coordinates(z,i); n=coerce(1)+sum((a.conjugate()*a for a in w),G())
    return [[(n*int(a==b)-w[a]*w[b].conjugate())/(n*n) for b in range(2)] for a in range(2)]
def projection_first(h): return [[coerce(1),h[0][1]/h[0][0]],[G(),G()]]
def cd_conj(a): return (a[0],)+tuple(-x for x in a[1:])
def cd_mul(a,b):
    if len(a)==1: return (a[0]*b[0],)
    n=len(a)//2; x,y=a[:n],a[n:]; z,w=b[:n],b[n:]
    p,q=cd_mul(x,z),cd_mul(cd_conj(w),y)
    r,s=cd_mul(w,x),cd_mul(y,cd_conj(z))
    return tuple(u-v for u,v in zip(p,q))+tuple(u+v for u,v in zip(r,s))
def law_analysis(signs):
    basis=[tuple(int(i==j) for j in range(8)) for i in range(8)]
    tensor={(a,b):cd_mul(basis[a],basis[b]) for a,b in product(range(8),repeat=2)}
    mismatches=[]; checks=0
    for i,j in product(range(3),repeat=2):
        u=[signs[j][k]*signs[i][k] for k in range(8)]
        defect=0
        for a,b in product(range(8),repeat=2):
            for k,t in enumerate(tensor[a,b]):
                mi=signs[i][k]*signs[i][a]*signs[i][b]*t
                mj=signs[j][k]*signs[j][a]*signs[j][b]*t
                assert mj*u[a]*u[b]==u[k]*mi
                defect+=(t*u[a]*u[b]-u[k]*t)**2
            checks+=1
        mismatches.append({'from':i,'to':j,'fixed_law_defect_squared':defect})
    return {'transported_law_gluing_checks':checks,'all_transported_laws_glue':True,
            'fixed_law_overlap_analysis':mismatches,'same_fixed_law_glues':all(r['fixed_law_defect_squared']==0 for r in mismatches),
            'scope':'real octonion bundle with supplied constant sign gauges; not the tangent bundle'}


def fixture():
    z=[G(F(1)),G(F(1),F(1)),G(F(2),F(-1))]
    p0=projection_first(metric(z,0))
    ps=[mm(mm(jacobian(z,0,j),p0),jacobian(z,j,0)) for j in range(3)]
    return {'schema':'Theory317ProjectiveChartsInput-v1','coefficient':'Q(i) in C',
            'receiver':'P2-standard-triple-overlap','homogeneous':enc(z),'tangent_projections':enc(ps),
            'octonion_sign_gauges':[[1]*8,[1,-1,1,1,1,1,1,1],[1,1,-1,1,1,1,1,1]]}


def receive_packet(packet):
    keys={'schema','coefficient','receiver','homogeneous','tangent_projections','octonion_sign_gauges'}
    if type(packet) is not dict or set(packet)!=keys: raise ValueError('exact literal chart input fields required')
    if packet['schema']!='Theory317ProjectiveChartsInput-v1' or packet['coefficient']!='Q(i) in C' or packet['receiver']!='P2-standard-triple-overlap':
        raise ValueError('named complex projective chart receiver required')
    zz=packet['homogeneous']
    if type(zz) is not list or len(zz)!=3: raise ValueError('three homogeneous entries required')
    z=[gaussian(x) for x in zz]
    if not all(z): raise ValueError('full triple overlap requires all three coordinates nonzero')
    pp=packet['tangent_projections']
    if type(pp) is not list or len(pp)!=3: raise ValueError('three supplied tangent matrices required')
    ps=[mat(p,2) for p in pp]
    signs=packet['octonion_sign_gauges']
    if (type(signs) is not list or len(signs)!=3 or any(type(r) is not list or len(r)!=8 or r[0]!=1 or any(type(v) is not int or v not in (-1,1) for v in r) for r in signs)):
        raise ValueError('three unit-preserving literal octonion sign gauges required')
    js={(i,j):jacobian(z,i,j) for i,j in product(range(3),repeat=2)}
    hs=[metric(z,i) for i in range(3)]
    for i,j,k in product(range(3),repeat=3): assert mm(js[j,k],js[i,j])==js[i,k]
    for i,j in product(range(3),repeat=2): assert mm(mm(star(js[i,j]),hs[j]),js[i,j])==hs[i]
    n=sum((a.conjugate()*a for a in z),G())
    taut=[[a*b.conjugate()/n for b in z] for a in z]
    assert mm(taut,taut)==taut and star(taut)==taut
    projections=[{'chart':i,'idempotent':mm(ps[i],ps[i])==ps[i],
                  'Hermitian_for_FS':mm(star(ps[i]),hs[i])==mm(hs[i],ps[i]),
                  'trace':enc(ps[i][0][0]+ps[i][1][1])} for i in range(3)]
    defects=[{'from':i,'to':j,'defect':enc(sub(mm(ps[j],js[i,j]),mm(js[i,j],ps[i])))} for i,j in product(range(3),repeat=2)]
    compatible=all(iszero(sub(mm(ps[j],js[i,j]),mm(js[i,j],ps[i]))) for i,j in product(range(3),repeat=2))
    return {'schema':'NativeProjectiveChartTransport-v1','input':deepcopy(packet),'status':'constructed-chart-and-analysis',
            'chart_coordinates':[enc(coordinates(z,i)) for i in range(3)],
            'jacobians':[{'from':i,'to':j,'matrix':enc(js[i,j])} for i,j in product(range(3),repeat=2)],
            'FS_metrics':enc(hs),'Jacobian_cocycle_checks':27,'Hermitian_transport_checks':9,
            'tautological_projection':enc(taut),'tautological_rank':1,
            'tangent_projection_analysis':projections,'projection_overlap_defects':defects,
            'supplied_fibre_projections_compatible':compatible,
            'positive_orthogonal_fibre_projection':compatible and all(p['idempotent'] and p['Hermitian_for_FS'] for p in projections),
            'global_tangent_subbundle_certified':False,'orthogonal_projection_holomorphic':False,
            'degrees':{'complex_chart_dimension':2,'real_chart_dimension':4,'max_Cech_overlap_degree':2,'tangent_complex_rank':2,'tautological_complex_rank':1},
            'law_bundle':law_analysis(signs),'automatic_promotions':0}
