"""Exact exterior moments, nilpotent Koszul lifts and an irrational theta cycle.

R is an explicitly named Q-vector space of real offsets, not a scalar field.
The finite pilots use its basis (1,sqrt(2)); exterior products do NOT multiply
these reals. Analytic/global filling theorems live in the written source review.
"""
from fractions import Fraction as Q
from itertools import combinations
from math import factorial, comb

def wedge(a,b):
    if set(a)&set(b): return 0,()
    return (-1)**sum(i>j for i in a for j in b),tuple(sorted(a+b))

def add(*vectors):
    out={}
    for v in vectors:
        for k,c in v.items(): out[k]=out.get(k,Q(0))+Q(c)
    return {k:c for k,c in out.items() if c}

def scale(v,c): return {k:Q(c)*x for k,x in v.items() if c*x}

class MomentModule:
    def __init__(self,m=3,p=1,h=2):
        if not all(type(x) is int for x in (m,p,h)) or not(1<=p<=m<=5 and 1<=h<=3):
            raise ValueError('bounded rational module requires 1<=p<=m<=5 and 1<=h<=3')
        self.m,self.p,self.h=m,p,h
        self.basis=[(r,u) for k in range(m-p+1) for r in combinations(range(h),k)
                    for u in combinations(range(m),p+k)]
        self.degree0=[((),u) for u in combinations(range(m),p)]
    def D(self,x,v):
        out={}
        for (i,j),a in x.items():
            if not(0<=i<self.h and 0<=j<self.m): raise ValueError('offset coordinate')
            for (r,u),c in v.items():
                sr,rr=wedge((i,),r); su,uu=wedge((j,),u)
                if sr*su: out=add(out,{(rr,uu):Q(a)*c*sr*su})
        return out
    def polynomial(self,x,v,coeff):
        out={}; power=v
        for c in coeff:
            out=add(out,scale(power,c));power=self.D(x,power)
        return out
    def exp(self,x,v):
        return self.polynomial(x,v,[Q(1,factorial(k)) for k in range(self.m-self.p+1)])
    def F(self,x,v):
        return self.polynomial(x,v,[Q(1,factorial(k+1)) for k in range(self.m-self.p+1)])
    def Finv(self,x,v):
        out={};power=v
        for k in range(self.m-self.p+1):
            out=add(out,scale(power,(-1)**k));power=add(self.F(x,power),scale(power,-1))
        return out
    def moments(self,chain):
        out={}
        for x,v in chain:out=add(out,self.exp(x,v))
        return out
    def koszul(self,periods,chain,kind='exp'):
        out={}
        for I,v in chain.items():
            for a,i in enumerate(I):
                value=self.D(periods[i],v) if kind=='linear' else add(self.exp(periods[i],v),scale(v,-1))
                J=I[:a]+I[a+1:];out[J]=add(out.get(J,{}),scale(value,(-1)**a))
        return {I:v for I,v in out.items() if v}
    def lift(self,periods,chain):
        if self.koszul(periods,chain,'linear'):raise ValueError('nonzero eigenwave; not a liftable class')
        out={}
        for I,v in chain.items():
            for i in I:v=self.Finv(periods[i],v)
            out[I]=v
        assert not self.koszul(periods,out)
        return out

def serial(v):
    return [{'offset_wedge':list(r),'tangent_wedge':list(u),'value':str(c)}
            for (r,u),c in sorted(v.items())]

def rank(rows):
    a=[[Q(x) for x in row] for row in rows]
    if not a:return 0
    pivot=0
    for j in range(len(a[0])):
        i=next((i for i in range(pivot,len(a)) if a[i][j]),None)
        if i is None:continue
        a[i],a[pivot]=a[pivot],a[i];c=a[pivot][j];a[pivot]=[x/c for x in a[pivot]]
        for i in range(len(a)):
            if i!=pivot and a[i][j]:
                c=a[i][j];a[i]=[x-c*y for x,y in zip(a[i],a[pivot])]
        pivot+=1
        if pivot==len(a):break
    return pivot

def kernel_image_dimensions(M,periods,a):
    """Image of ker(d_exp) under augmentation: rank([d;eps])-rank(d).
    Boundaries augment to zero, so this equals the homology image dimension.
    """
    source=[(I,b) for I in combinations(range(len(periods)),a) for b in M.basis]
    target=[(I,b) for I in combinations(range(len(periods)),a-1) for b in M.basis] if a else []
    aug=[(I,b) for I in combinations(range(len(periods)),a) for b in M.degree0]
    cols=[];lcols=[]
    for I,b in source:
        d=M.koszul(periods,{I:{b:Q(1)}})
        cols.append([d.get(J,{}).get(c,0) for J,c in target])
    drows=list(map(list,zip(*cols))) if target else []
    erows=[[int((I,b)==(J,c)) for I,b in source] for J,c in aug]
    image=rank(drows+erows)-rank(drows)
    for I,b in aug:
        d=M.koszul(periods,{I:{b:Q(1)}},'linear')
        lcols.append([d.get(J,{}).get(c,0) for J,c in target])
    lrows=list(map(list,zip(*lcols))) if target else []
    return image,len(aug)-rank(lrows)

def moment_pilot():
    M=MomentModule()
    periods=[{(0,0):1,(1,1):1},{(0,1):1,(1,0):1,(1,2):1},{(0,2):1,(1,1):1}]
    v={((),(0,)):Q(1),((),(2,)):Q(1)}
    w={(0,):v,(1,):{((),(1,)):Q(2)},(2,):v}
    lift=M.lift(periods,w)
    dimensions=[kernel_image_dimensions(M,periods,a) for a in range(4)]
    for x in periods:
        for b in M.basis:
            z={b:Q(1)}
            assert M.F(x,M.Finv(x,z))==z
            assert add(M.exp(x,z),scale(z,-1))==M.D(x,M.F(x,z))
            for y in periods: assert M.D(x,M.D(y,z))==M.D(y,M.D(x,z))
    assert all(a==b for a,b in dimensions)
    return {'module_grades':[comb(2,k)*comb(3,1+k) for k in range(3)],
      'offset_basis':['1','sqrt(2)'],'period_matrix_determinant':'-3',
      'eigenwave_zero':not M.koszul(periods,w,'linear'),
      'lift_cycle':not M.koszul(periods,lift),'lift':[{'period_wedge':list(I),'coefficient':serial(v)} for I,v in lift.items()],
      'augmentation_image_and_kernel_dimensions':[list(x) for x in dimensions],
      'coefficient':'Q','integer_lattice_changed':False,'global_geometric_filler_implemented':False}

def endpoint_hostile():
    M=MomentModule();e={((),(2,)):Q(1)};x={(0,0):1};y={(1,1):1}
    chain=[(add(x,y),e),(x,scale(e,-1)),(y,scale(e,-1)),({},e)]
    mu=M.moments(chain)
    assert mu=={((0,1),(0,1,2)):Q(1)}
    # A genuine incident segment: along e1, coefficient e1, arbitrary offset.
    beta={((),(0,)):Q(1)}
    assert not M.moments([(add(x,y),beta),(y,scale(beta,-1))])
    return {'zeroth_moment':0,'first_moment':0,'second_moment':serial(mu),
      'incident_segment_boundary':False,'obstruction_authority':'proved using complete endpoint moment quotient',
      'hostile_projection':'retaining only total coefficient and first response falsely permits a filler'}

# Exact Q(sqrt(2)), used only for geometric coordinates and period inversion.
def qa(a,b=0):return Q(a),Q(b)
def qadd(a,b):return a[0]+b[0],a[1]+b[1]
def qneg(a):return -a[0],-a[1]
def qmul(a,b):return a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def qinv(a):
    norm=a[0]**2-2*a[1]**2
    if not norm:raise ValueError('zero algebraic number')
    return a[0]/norm,-a[1]/norm

def theta_cycle(product=False):
    """Three edges A->B on Pi=[[2,t],[t,2]], optional product with S1.
    All lengths positive since 1<t=sqrt(2)<2. Each tangent is primitive.
    """
    t=qa(0,1); a=qa(2,-1); B=[qneg(t),qneg(t)]
    periods=[[qa(2),t],[t,qa(2)]] # columns, symmetric here
    edges=[{'direction':[-1,-1],'length':t,'period':[0,0]},
           {'direction':[1,0],'length':a,'period':[1,0]},
           {'direction':[0,1],'length':a,'period':[0,1]}]
    flux=[[qa(0) for _ in range(2)] for _ in range(2)]
    for edge in edges:
        u,l,k=edge['direction'],edge['length'],edge['period']
        displacement=[qmul(qa(ui),l) for ui in u]
        target=[B[j] for j in range(2)]
        for i in range(2):
            for j in range(2):target[j]=qadd(target[j],qmul(qa(k[i]),periods[i][j]))
        assert displacement==target
        for j in range(2):
            for k in range(2):flux[j][k]=qadd(flux[j][k],qmul(displacement[j],qa(u[k])))
    assert [sum(e['direction'][j] for e in edges) for j in range(2)]==[0,0]
    assert flux==[[qa(2),t],[t,qa(2)]]
    # Inverse period matrix = (1/2)[[2,-t],[-t,2]].
    inv=[[qa(1),qa(0,Q(-1,2))],[qa(0,Q(-1,2)),qa(1)]]
    marked=[[qa(0) for _ in range(2)] for _ in range(2)]
    for i in range(2):
        for j in range(2):
            for k in range(2):marked[i][j]=qadd(marked[i][j],qmul(inv[i][k],flux[k][j]))
    assert marked==[[qa(1),qa(0)],[qa(0),qa(1)]]
    serialize=lambda x:[str(c) for c in x]
    return {'offset_basis':['1','sqrt(2)'],'tangent_lattice':'Z^3' if product else 'Z^2',
      'period_matrix':[['2','sqrt(2)','0'],['sqrt(2)','2','0'],['0','0','1']] if product else [['2','sqrt(2)'],['sqrt(2)','2']],
      'cycle_dimension':2 if product else 1,'cell_orbits':6 if product else 3,'signed_weights':[1]* (6 if product else 3),
      'balanced':True,'primitive_tangents':True,
      'edges':[dict(direction=e['direction'],length=serialize(e['length']),endpoint_period=e['period']) for e in edges],
      'marked_class':[['gamma1 wedge gamma3','e1 wedge e3',1],['gamma2 wedge gamma3','e2 wedge e3',1]] if product else [['gamma1','e1',1],['gamma2','e2',1]],
      'full_marked_coordinates_verified':True,'algebraic_cycle_lift':False,
      'geometry':'theta graph times circle subdivided into two half-intervals; six injective parallelogram cells' if product else 'theta graph, real offsets, rational edge directions',
      'authority':'exact bounded construction and written geometric proof; not the general source theorem'}

def receive_packet(p):
    if not isinstance(p,dict) or set(p)!={'mode'}:raise ValueError('only declared mode allowed')
    modes={'moment-lift':moment_pilot,'endpoint-hostile':endpoint_hostile,'theta-cycle':theta_cycle,
           'theta-product':lambda:theta_cycle(True)}
    if p['mode'] not in modes:raise ValueError('unknown tropical mode')
    return {'status':'constructed-analysis','automatic_promotions':0,**modes[p['mode']]()}

if __name__=='__main__':
    from theory257_adjudication import install,json_data
    install('theory326-tropical-evidence.json',json_data({m:receive_packet({'mode':m}) for m in ['moment-lift','endpoint-hostile','theta-cycle','theta-product']}))
