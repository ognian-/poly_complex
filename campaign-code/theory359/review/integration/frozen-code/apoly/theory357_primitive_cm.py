"""Exact Q(zeta5) companion for one primitive-CM divisor-product receiver."""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import permutations
import json

@dataclass(frozen=True)
class K5:
    c:tuple=(0,0,0,0)
    def __post_init__(self):
        if len(self.c)!=4 or any(isinstance(x,(bool,float,complex)) for x in self.c):raise TypeError('four rational coordinates')
        object.__setattr__(self,'c',tuple(F(x) for x in self.c))
    def __add__(self,b):
        b=k(b);return K5(tuple(a+d for a,d in zip(self.c,b.c)))
    __radd__=__add__
    def __neg__(self):return K5(tuple(-a for a in self.c))
    def __sub__(self,b):return self+-k(b)
    def __mul__(self,b):
        b=k(b);out=[F(0)]*4
        for i,a in enumerate(self.c):
            if not a:continue
            for j,d in enumerate(b.c):
                if not d:continue
                exponent=i+j
                if exponent==4:
                    for r in range(4):out[r]-=a*d
                else:out[exponent%5]+=a*d
        return K5(tuple(out))
    __rmul__=__mul__
    def __pow__(self,n):
        if n<0:return self.inverse()**(-n)
        out=k(1)
        for _ in range(n):out=out*self
        return out
    def inverse(self):
        if not self:raise ZeroDivisionError
        columns=[self*K5(tuple(int(i==j) for i in range(4))) for j in range(4)]
        rows=[[columns[j].c[i] for j in range(4)]+[F(int(i==0))] for i in range(4)]
        for i in range(4):
            pivot=next(j for j in range(i,4) if rows[j][i]);rows[i],rows[pivot]=rows[pivot],rows[i]
            divisor=rows[i][i];rows[i]=[x/divisor for x in rows[i]]
            for j in range(4):
                if j!=i:
                    factor=rows[j][i];rows[j]=[a-factor*b for a,b in zip(rows[j],rows[i])]
        return K5(tuple(row[-1] for row in rows))
    def __truediv__(self,b):return self*k(b).inverse()
    def __bool__(self):return any(self.c)
    def encode(self):return [str(x) for x in self.c]
def k(x):return x if isinstance(x,K5) else K5((F(x),0,0,0))
Z=K5((0,1,0,0));ONE=k(1)
def clean(a):return {m:k(c) for m,c in a.items() if k(c)}
def add(*forms):
    out={}
    for a in forms:
        for m,c in a.items():out[m]=out.get(m,k(0))+c
    return clean(out)
def scale(a,c):return clean({m:k(c)*d for m,d in a.items()})
def gen(j):return {(j,):ONE}
def wedge(a,b):
    out={}
    for m,c in a.items():
        for n,d in b.items():
            if set(m)&set(n):continue
            sign=(-1)**sum(i>j for i in m for j in n);v=tuple(sorted(m+n))
            out[v]=out.get(v,k(0))+sign*c*d
    return clean(out)
def product(forms):
    out={():ONE}
    for a in forms:out=wedge(out,a)
    return out
def substitute(form,images):return add(*(scale(product([images[i] for i in m]),c) for m,c in form.items()))
def action(offset=0):
    return {offset+j:gen(offset+j+1) if j<3 else scale(add(*(gen(offset+i) for i in range(4))),-1) for j in range(4)}
def projector(j):
    if type(j)!=int or not 1<=j<=4:raise ValueError('nontrivial physical eigenindex1..4')
    return [(Z**((-j*m)%5)-Z**((-4*j)%5))*F(1,5) for m in range(4)]
def eigen(j,offset=0):return add(*(scale(gen(offset+m),c) for m,c in enumerate(projector(j))))
def determinant(a):
    out=k(0)
    for p in permutations(range(4)):
        sign=(-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4));v=k(sign)
        for i in range(4):v=v*a[i][p[i]]
        out+=v
    return out
def rank(rows):
    a=[list(map(F,row)) for row in rows];n=len(a);columns=len(a[0]);r=0
    for c in range(columns):
        pivot=next((j for j in range(r,n) if a[j][c]),None)
        if pivot is None:continue
        a[r],a[pivot]=a[pivot],a[r];divisor=a[r][c];a[r]=[x/divisor for x in a[r]]
        for j in range(n):
            if j!=r:
                factor=a[j][c];a[j]=[x-factor*y for x,y in zip(a[j],a[r])]
        r+=1
        if r==n:break
    return r

def certificate():
    r=(1,4,3,2);labels=(1,1,4,4);physical=tuple(labels[i]*pow(r[i],-1,5)%5 for i in range(4))
    eigenchecks=[substitute(eigen(j),action())==scale(eigen(j),Z**j) for j in range(1,5)]
    matrix=[[projector(j)[i] for j in physical] for i in range(4)]
    top=product([eigen(j) for j in physical]).get((0,1,2,3),k(0));d=determinant(matrix)
    tensor=product([eigen((-j)%5,4*i) for i,j in enumerate(physical)])
    terms=sorted(tensor);parts=[[tensor[m].c[b] for m in terms] for b in range(4)]
    # Formal invariant exterior companion only. Actual theta is a geometric
    # input, not substituted by this particular rational invariant two-form.
    t=action();theta=wedge(gen(0),gen(1));formal={}
    for _ in range(5):formal=add(formal,theta);theta=substitute(theta,t)
    invariant=substitute(formal,t)==formal
    theta_square=product([formal,formal]).get((0,1,2,3),k(0))
    return {'automatic_promotions':0,'field':'Q(zeta5), Phi5=1+z+z²+z³+z⁴',
       'relabelled_actions':r,'source_labels':labels,'physical_old_indices':physical,
       'physical_output_indices':[(-j)%5 for j in physical],
       'complete_types':[[1,1],[-1,-1],[1,-1],[-1,1]],'primitive_field':'only proper quadratic subfieldQ(sqrt5) isreal',
       'eigenchecks':eigenchecks,'fourier_projectors':[ [c.encode() for c in projector(j)] for j in range(1,5)],
       'top_wedge_equals_determinant':top==d,'top_wedge_coefficient':top.encode(),
       'top_wedge_coefficient_square':(top*top).encode(),'nonzero_period_factor':bool(top),
       'actual_period':'k=nu*top_wedge_coefficient, nu=integral v phi*v phi²*v phi³*v inQ×',
       'tensor_terms':len(terms),'rational_component_rank':rank(parts),
       'principal_theta_normalization':'theta=a e1e4+b e2e3; -abk=1',
       'poincare_projector_coefficients':'(a,-a,-b,b) on old physical(1,4,3,2)',
       'proper_push_class':'W=k t_beta=k^-1 t_e','alternate_divisor_product_class':'P4_(12)*P2_(34)=-ab t_e=k^-1 t_e',
       'entire_cohomology_route_agreement':True,'normalized_target_cycle':'kW or k(P4_(12)*P2_(34))',
       'surface_codimension':6,'four_divisor_kernel_codimension':4,'output_codimension':2,
       'graph_kernel_hostile_output_codimension':6,'koszul_swaps':6,
       'formal_invariant_companion':{'theta_invariant':invariant,'theta_square_coefficient':theta_square.encode(),
           'not_substituted_for_actual_principal_theta':True},
       'authority':'exact cyclotomic/exterior companion; actual theta/cyclic rational Betti normalization handled inwritten geometry',
       'nonclaims':['notanexoticcycle','notallCMHodge','nogenericKugaSatake','notnumericalperiodmarking']}

if __name__=='__main__':print(json.dumps(certificate(),indent=2))
