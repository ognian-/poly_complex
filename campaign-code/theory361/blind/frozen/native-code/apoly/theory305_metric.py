"""Exact rational interval extraction from noisy native-model samples.

All output geometry is conditional on a compatible addressed native model.
Interval rejection/budget failure is not an unrestricted nonexistence theorem.
"""
from dataclasses import dataclass
import re
import sympy as s


def q(value):
    if type(value) is int or isinstance(value,s.Rational):
        if type(value) is bool:
            raise ValueError('boolean is not a rational')
        return s.Rational(value)
    if type(value) is str and len(value)<=300 and re.fullmatch(r'-?\d+(?:/[1-9]\d*)?',value):
        return s.Rational(value)
    raise ValueError('exact integer or rational literal required')


@dataclass(frozen=True)
class Box:
    lo: object
    hi: object

    def __post_init__(self):
        object.__setattr__(self,'lo',q(self.lo));object.__setattr__(self,'hi',q(self.hi))
        if self.lo>self.hi:raise ValueError('ordered interval required')

    def __add__(self, other):
        other=box(other);return Box(self.lo+other.lo,self.hi+other.hi)
    __radd__=__add__
    def __neg__(self):return Box(-self.hi,-self.lo)
    def __sub__(self,other):return self+-box(other)
    def __rsub__(self,other):return box(other)+-self
    def __mul__(self,other):
        other=box(other);v=[a*b for a in (self.lo,self.hi) for b in (other.lo,other.hi)]
        return Box(min(v),max(v))
    __rmul__=__mul__
    def inv(self):
        if self.lo<=0<=self.hi:raise ValueError('interval division through zero')
        return Box(1/self.hi,1/self.lo)
    def __truediv__(self,other):return self*box(other).inv()
    def __rtruediv__(self,other):return box(other)*self.inv()
    def contains(self,value):return self.lo<=value<=self.hi
    def serial(self):return [str(self.lo),str(self.hi)]


def box(x):return x if isinstance(x,Box) else Box(x,x)
def around(mid,radius):return Box(mid-radius,mid+radius)


def polynomial(coefficients,x):
    value=box(0)
    for coefficient in reversed(coefficients):value=value*x+coefficient
    return value


def certified_coefficients(z, h, errors, m):
    A=s.Matrix([[x**j for j in range(m)]+[-y*x**j for j in range(m)] for x,y in zip(z,h)])
    rhs=s.Matrix([y*x**m for x,y in zip(z,h)])
    if A.det()==0:raise ValueError('central interpolation is singular; change probe or model order')
    inv=A.inv();center=inv*rhs;absinv=inv.applyfunc(abs)
    dA=s.Matrix([[0]*m+[e*abs(x)**j for j in range(m)] for x,e in zip(z,errors)])
    db=s.Matrix([e*abs(x)**m for x,e in zip(z,errors)])
    M=absinv*dA
    contraction=max(sum(M.row(i)) for i in range(2*m))
    if contraction>=1:raise ValueError('sample uncertainty does not certify an invertible interpolation family')
    radius=(s.eye(2*m)-M).inv()*absinv*(db+dA*center.applyfunc(abs))
    assert all(v>=0 for v in radius)
    coefficients=[around(c,r) for c,r in zip(center,radius)]
    return coefficients[:m],coefficients[m:]+[box(1)],list(center[m:])+[s.Integer(1)],contraction


def certified_roots(Q,Qcenter,m):
    x=s.Symbol('x');poly=s.Poly(sum(v*x**i for i,v in enumerate(Qcenter)),x)
    centers=poly.intervals(eps=s.Rational(1,2**24))
    if len(centers)!=m or any(mult!=1 or a<=0 for (a,b),mult in centers):
        raise ValueError('central polynomial needs m distinct positive real roots')
    boxes=[]
    for (a,b),_ in centers:
        found=None
        for power in range(25):
            r=s.Rational(2**power,2**24);lo,hi=a-r,b+r
            if lo<=0:break
            left,right=polynomial(Q,box(lo)),polynomial(Q,box(hi))
            if (left.hi<0<right.lo) or (right.hi<0<left.lo):
                found=Box(lo,hi);break
        if found is None:raise ValueError('no certified positive sign bracket within root budget')
        boxes.append(found)
    if any(boxes[i].hi>=boxes[i+1].lo for i in range(m-1)):
        raise ValueError('certified root boxes overlap; separation unresolved')
    return boxes


def extract(epsilon,codes,samples):
    epsilon=q(epsilon);codes=list(map(q,codes));m=len(codes)
    if epsilon<=0 or not 1<=m<=4 or any(c<=0 for c in codes) or len(set(codes))!=m:
        raise ValueError('positive probe and one to four distinct positive addresses required')
    if type(samples) is not list or len(samples)!=2*m:
        raise ValueError('exactly2m noisy matrix sample boxes required')
    z=[];centers=[];errors=[];Rboxes=[]
    for row in samples:
        if type(row) is not dict or set(row)!={'z','response','entry_error'}:
            raise ValueError('exact z/response/entry_error record required')
        x,error=q(row['z']),q(row['entry_error'])
        values=row['response']
        if x>=0 or error<0 or type(values) is not list or len(values)!=2 or any(type(r) is not list or len(r)!=2 for r in values):
            raise ValueError('negative frequency, nonnegative error, and2x2 response required')
        R=s.Matrix([[q(v) for v in r] for r in values])
        rb=[[around(R[i,j],error) for j in range(2)] for i in range(2)]
        if max(rb[0][1].lo,rb[1][0].lo)>min(rb[0][1].hi,rb[1][0].hi):
            raise ValueError('off-diagonal intervals exclude symmetry')
        z.append(x);centers.append((sum(R)-2*x)/x);errors.append(4*error/abs(x));Rboxes.append(rb)
    if len(set(z))!=2*m:raise ValueError('distinct negative sample nodes required')
    P,Q,Qcenter,contraction=certified_coefficients(z,centers,errors,m)
    poles=certified_roots(Q,Qcenter,m)
    derivative=[i*Q[i] for i in range(1,m+1)]
    # Fixed Vandermonde inverse transports all sample uncertainty to N=Q(R-zI).
    nodes=z[:m+1]
    V=s.Matrix([[x**j for j in range(m+1)] for x in nodes]);Vi=V.inv()
    N={}
    for a in range(2):
        for b in range(2):
            ys=[polynomial(Q,box(z[j]))*(Rboxes[j][a][b]-(z[j] if a==b else 0)) for j in range(m+1)]
            N[a,b]=[sum((Vi[i,j]*ys[j] for j in range(m+1)),box(0)) for i in range(m+1)]
    # Every compatible native matrix polynomial must match the remaining
    # sample intervals too. Zero containment is necessary, never an existence
    # test: coefficient and sample correlations have deliberately been lost.
    remaining_sample_residuals=[]
    for j in range(m+1,2*m):
        qz=polynomial(Q,box(z[j]))
        residual=[[polynomial(N[a,b],box(z[j]))
                   -qz*(Rboxes[j][a][b]-(z[j] if a==b else 0))
                   for b in range(2)] for a in range(2)]
        if any(not entry.contains(0) for row in residual for entry in row):
            raise ValueError('remaining sample boxes exclude the native matrix polynomial')
        remaining_sample_residuals.append({'z':str(z[j]),
                                          'residual_boxes':[[v.serial() for v in row] for row in residual]})
    results=[];used=[]
    for pole in poles:
        qp=polynomial(derivative,pole)
        stiffness=-polynomial(P,pole)/qp
        if stiffness.lo<=0:raise ValueError('stiffness positivity unresolved')
        code=(stiffness/pole-1)/epsilon
        possible=[i for i,c in enumerate(codes) if code.contains(c)]
        if len(possible)!=1:raise ValueError('address is not uniquely certified')
        used.append(possible[0])
        residue=[[-polynomial(N[a,b],pole)/qp for b in range(2)] for a in range(2)]
        total=sum((entry for row in residue for entry in row),box(0))
        if total.lo<=0:raise ValueError('positive total residue unresolved')
        p=(residue[0][1]+residue[1][1])/total
        height=1/(2*stiffness)
        det=residue[0][0]*residue[1][1]-residue[0][1]*residue[1][0]
        if not det.contains(0):raise ValueError('residue boxes exclude native rank one')
        results.append({'address':possible[0],'pole':pole,'stiffness':stiffness,'position':p,'height':height,'residue':residue})
    if sorted(used)!=list(range(m)):raise ValueError('pole addresses do not give a bijection')
    # Necessary constant-energy check; never treated as existence certification.
    D=[[-N[a,b][m] for b in range(2)] for a in range(2)]
    expected=[[box(0) for _ in range(2)] for _ in range(2)]
    for row in results:
        w=[1-row['position'],row['position']]
        for a in range(2):
            for b in range(2):
                expected[a][b]+=row['stiffness']*w[a]*w[b]+row['height']/2*(1 if a==b else -1)
    residual=[[D[a][b]-expected[a][b] for b in range(2)] for a in range(2)]
    if any(not entry.contains(0) for row in residual for entry in row):
        raise ValueError('sample boxes exclude native constant energy')
    return {'schema':'Theory305NoisySampleEnclosure-v1','coefficient_contraction_bound':str(contraction),
            'pole_count':m,'samples':2*m,'coefficient_boxes':{'P':[v.serial() for v in P],'Q':[v.serial() for v in Q]},
            'apices':[{'address':r['address'],'pole':r['pole'].serial(),'stiffness':r['stiffness'].serial(),
                       'position':r['position'].serial(),'height':r['height'].serial(),
                       'residue':[[v.serial() for v in row] for row in r['residue']]} for r in sorted(results,key=lambda a:a['address'])],
            'remaining_sample_residual_boxes':remaining_sample_residuals,
            'constant_energy_residual_boxes':[[v.serial() for v in row] for row in residual],
            'claim':'Every compatible known-addressed native triangle model lies within the returned boxes',
            'native_existence_certified':False,'unrestricted_black_box_authenticated':False,'automatic_promotions':0}


def fixture(epsilon=2,error='1/1000000000000',perturb=False):
    e=q(epsilon);apices=[(s.Rational(1,3),s.Rational(1,4)),(s.Rational(2,3),s.Rational(1,6))]
    codes=[s.Integer(1),s.Integer(2)];samples=[];L=s.Matrix([[1,-1],[-1,1]])
    for z in map(s.Integer,(-1,-2,-3,-4)):
        R=z*s.eye(2)
        for (p,h),c in zip(apices,codes):
            a=1/(2*h);lam=a/(1+e*c);w=s.Matrix([1-p,p])
            R-=a*w*w.T+h*L/2+a*lam*w*w.T/(z-lam)
        if perturb:R+=q(error)/2*s.Matrix([[1,-1],[-1,1]])
        samples.append({'z':str(z),'response':[[str(R[a,b]) for b in range(2)] for a in range(2)],'entry_error':str(error)})
    return {'epsilon':str(e),'codes':list(map(str,codes)),'samples':samples},apices


def receipt():
    cases=[];widths=[]
    for e in (2,3,4):
        inputs,geometry=fixture(e,perturb=True);output=extract(**inputs)
        for item,(p,h) in zip(output['apices'],geometry):
            assert Box(*item['position']).contains(p) and Box(*item['height']).contains(h)
        width=max(q(item['position'][1])-q(item['position'][0]) for item in output['apices'])
        widths.append(width)
        cases.append({'inputs':inputs,'output':output,'largest_position_width':str(width)})
    best=min(range(len(cases)),key=lambda i:widths[i])
    return {'schema':'Theory305NoisyExtractionChecks-v1','cases':cases,'best_of_supplied_finite_probes':best,
            'global_noise_optimal_design_proved':False,'independent_review':'pending','automatic_promotions':0}


if __name__=='__main__':
    from theory257_adjudication import install,json_data
    install('theory305-metric.json',json_data(receipt()))
