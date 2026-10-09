"""Exact advisory companions for Theory357 geometry; no atlas promotion.

Written geometric proofs live in campaign-code/theory357/geometry/.
This module checks coefficient, incidence, orientation and exterior identities.
It is not a universal cycle, Floer, prismatic or higher-filler solver.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations
import json
import ast


@dataclass(frozen=True)
class K:
    """Q(i,sqrt(2)) in the basis 1,i,u,iu, with exact coefficients."""
    coefficients: tuple = (F(0), F(0), F(0), F(0))

    def __post_init__(self):
        if len(self.coefficients) != 4 or any(isinstance(x, (bool, float, complex)) for x in self.coefficients):
            raise TypeError("four exact rational field coordinates")
        object.__setattr__(self, "coefficients", tuple(F(x) for x in self.coefficients))

    def __add__(self, other):
        other = k(other)
        return K(tuple(x+y for x,y in zip(self.coefficients, other.coefficients)))

    __radd__ = __add__

    def __neg__(self):
        return K(tuple(-x for x in self.coefficients))

    def __sub__(self, other):
        return self + -k(other)

    def __mul__(self, other):
        other = k(other)
        out = [F(0)] * 4
        for a, x in enumerate(self.coefficients):
            if not x: continue
            for b, y in enumerate(other.coefficients):
                if not y: continue
                ie = (a & 1) + (b & 1)
                ue = (a >> 1) + (b >> 1)
                index = (ie % 2) + 2*(ue % 2)
                out[index] += x*y*((-1)**(ie//2))*(2**(ue//2))
        return K(tuple(out))

    __rmul__ = __mul__

    def __bool__(self):
        return any(self.coefficients)

    def conjugate(self, i_sign=-1, u_sign=1):
        if i_sign not in (-1,1) or u_sign not in (-1,1):
            raise ValueError("two Galois signs")
        return K(tuple(c*i_sign**(n&1)*u_sign**(n>>1) for n,c in enumerate(self.coefficients)))

    def encode(self):
        return [str(x) for x in self.coefficients]


def k(value):
    return value if isinstance(value,K) else K((F(value),F(0),F(0),F(0)))


ONE, I, U = k(1), K((0,1,0,0)), K((0,0,1,0))
J = I*U


def clean(form):
    return {tuple(m): k(c) for m,c in form.items() if k(c)}


def add(*forms):
    out = {}
    for form in forms:
        for m,c in form.items(): out[m] = out.get(m,k(0))+c
    return clean(out)


def scale(form, coefficient):
    return clean({m:k(coefficient)*c for m,c in form.items()})


def wedge(left,right):
    out = {}
    for m,a in left.items():
        for n,b in right.items():
            if set(m)&set(n): continue
            sign = (-1)**sum(x>y for x in m for y in n)
            key = tuple(sorted(m+n))
            out[key] = out.get(key,k(0))+sign*a*b
    return clean(out)


def product(forms):
    out = {():ONE}
    for form in forms: out = wedge(out,form)
    return out


def gen(index): return {(index,):ONE}


def omega(offset, sign, kind):
    return add(gen(offset),scale(gen(offset+1),sign*(I if kind==1 else J)))


def cm_eigenvector(slot, sign, kind, copied=False):
    offset = 4*slot + (16 if copied else 0)
    return add(omega(offset,sign,kind),scale(omega(offset+2,sign,kind),U*F(1,2)))


def substitute(form,images):
    return add(*(scale(product([images[j] for j in m]),c) for m,c in form.items()))


def cm_action_images(slot, type_sign, kind, action):
    """Algebraic pullbacks: u(P0,P1)=(P1,2P0); i=sign*j*u/2 for kind2."""
    images = {n:gen(n) for n in range(32)}
    o = 4*slot
    if action=="u":
        for parity in (0,1):
            images[o+parity] = gen(o+2+parity)
            images[o+2+parity] = scale(gen(o+parity),2)
    elif action=="i":
        if kind==1:
            for copy in (0,2):
                images[o+copy] = scale(gen(o+copy+1),-type_sign)
                images[o+copy+1] = scale(gen(o+copy),type_sign)
        else:
            for copy,other,factor in [(0,2,F(1,2)),(2,0,F(1))]:
                images[o+copy] = scale(gen(o+other+1),-2*factor*type_sign)
                images[o+copy+1] = scale(gen(o+other),factor*type_sign)
    else: raise ValueError("named u or i action")
    return images


def opposite_divisor(slot, sign, kind):
    """Actual diagonal/CM-graph combinations on four selected copy pairs."""
    out = {}
    weights = (ONE,U*F(1,2))
    for old_copy in (0,1):
        for new_copy in (0,1):
            o,n=4*slot+2*old_copy,16+4*slot+2*new_copy
            a,b,c,d=[gen(x) for x in (o,o+1,n,n+1)]
            r=add(wedge(a,c),scale(wedge(b,d),kind))
            t=add(wedge(b,c),scale(wedge(a,d),-1))
            divisor=add(r,scale(t,sign*(I if kind==1 else J)))
            out=add(out,scale(divisor,weights[old_copy]*weights[new_copy]))
    return out


def cm_certificate():
    types=((1,1),(-1,-1),(1,-1),(-1,1))
    labels=(1,1,-1,-1)
    signs=(1,-1,-1,1)
    kinds=(1,1,2,2)
    alpha=[cm_eigenvector(j,signs[j],kinds[j]) for j in range(4)]
    beta=[cm_eigenvector(j,-signs[j],kinds[j],True) for j in range(4)]
    eigenchecks=[]
    for j in range(4):
        for action,eigenvalue in [("u",U),("i",labels[j]*I)]:
            actual=substitute(alpha[j],cm_action_images(j,types[j][0],kinds[j],action))
            eigenchecks.append(actual==scale(alpha[j],eigenvalue))
    images={}
    for j in range(4):
        surface_offset=0 if j<2 else 2
        images[4*j]=gen(surface_offset)
        images[4*j+1]=gen(surface_offset+1)
        images[4*j+2]={}
        images[4*j+3]={}
    period=substitute(product(alpha),images).get((0,1,2,3),k(0))
    kernels=[opposite_divisor(j,signs[j],kinds[j]) for j in range(4)]
    kernel_checks=[kernels[j]==wedge(alpha[j],beta[j]) for j in range(4)]
    tensor=product(beta)
    kernel_identity=product(kernels)==wedge(product(alpha),tensor)
    rational_parts=[clean({m:k(c.coefficients[b]) for m,c in tensor.items()}) for b in range(4)]
    # Four supports differ by coefficient parity, hence these nonzero rational
    # parts are independent. They are coefficients of an actual K-cycle, not
    # independently promoted Hodge vectors.
    supports=[set(part) for part in rational_parts]
    disjoint=all(not supports[a]&supports[b] for a,b in combinations(range(4),2))
    return {"automatic_promotions":0,"field":"Q(i,sqrt(2))","types":types,"labels":labels,
            "physical_signs":signs,"non_permutation":set(types[:2])!=set(types[2:]),
            "balances":[types[0][q]+types[1][q]-types[2][q]-types[3][q] for q in range(2)],
            "eigenchecks":eigenchecks,"period":period.encode(),"kernel_checks":kernel_checks,
            "kernel_identity":kernel_identity,"koszul_swaps":6,"source_dimension":8,
            "surface_codimension":6,"kernel_codimension":4,"output_codimension":2,
            "tensor_terms":len(tensor),"rational_part_terms":[len(p) for p in rational_parts],
            "rational_parts_disjoint":disjoint,"rational_parts":[{','.join(map(str,m)):c.encode() for m,c in p.items()} for p in rational_parts],
            "authority":"exact exterior/eigenlabel companion; written geometry is separate"}


def det(matrix):
    if len(matrix)==1:return matrix[0][0]
    return sum((-1)**j*matrix[0][j]*det([r[:j]+r[j+1:] for r in matrix[1:]]) for j in range(len(matrix)))


def matmul(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]


def gale_certificate():
    p=[[1,1,1,1],[0,1,2,3]]
    q=[[1,-2,1,0],[2,-3,0,1]]
    minors=lambda a:[a[0][i]*a[1][j]-a[0][j]*a[1][i] for i,j in combinations(range(4),2)]
    # Source basis alpha, aa', ab', ba', bb', beta; target h,delta.
    push=[[2,0,0,0,0,2],[0,0,-2,2,0,0]]
    pull=[[4,0],[0,0],[0,-4],[0,4],[0,0],[4,0]]
    source_gram=[[0]*6 for _ in range(6)]
    source_gram[0][5]=source_gram[5][0]=1
    source_gram[1][4]=source_gram[4][1]=-1
    source_gram[2][3]=source_gram[3][2]=1
    target_gram=[[2,0],[0,-2]]
    transpose=lambda a:list(map(list,zip(*a)))
    return {"automatic_promotions":0,"P":p,"Q":q,"orthogonal":matmul(p,transpose(q))==[[0,0],[0,0]],
            "P_minors":minors(p),"Q_minors":minors(q),"basepoint_free":all(minors(p)) and all(minors(q)),
            "map_degree":16,"graph_ruling_degree":8,"push_H2":push,"pull_H2":pull,
            "push_pull":matmul(push,pull),"projection_formula":matmul(transpose(push),target_gram)==matmul(source_gram,pull),
            "primitive_source_eta":[0,0,-1,1,0,0],
            "rational_delta_cycle":"(1/4)Graph(j) - (1/2)alpha",
            "j":"[x2:i*x3:i*x0:x1]","j_other":"[x2:-i*x3:i*x0:-x1]",
            "f_inverse_ruling":"two reduced graph components; written generic multiplicity argument",
            "target":"named Fermat quadric over Q(i)/C, rational Betti/Chow coefficients"}


def triangle_retract(barycentric, time=F(1)):
    b=tuple(F(x) for x in barycentric); time=F(time)
    if len(b)!=3 or sum(b)!=1 or min(b)<0 or not 0<=time<=1:raise ValueError("triangle barycentric point and time")
    m=min(b[0],b[2])
    return (b[0]-time*m,b[1]+2*time*m,b[2]-time*m)


def expansion_certificate():
    boundary0=[[-1,0,-1],[1,-1,0],[0,1,1]]
    boundary1=[[-1],[-1],[1]]
    inclusion=[[1,0],[0,1],[0,0]]
    retraction=[[1,0,1],[0,1,1]]
    h=[[0,0,1]]
    identity_minus_ir=[[int(i==j)-matmul(inclusion,retraction)[i][j] for j in range(3)] for i in range(3)]
    return {"automatic_promotions":0,"boundary_squared":matmul(boundary0,boundary1)==[[0],[0],[0]],
            "degree_one_homotopy":matmul(boundary1,h)==identity_minus_ir,
            "degree_two_homotopy":matmul(h,boundary1)==[[1]],
            "retraction_on_original":matmul(retraction,inclusion)==[[1,0],[0,1]],
            "composite_cell":"e01+e12","new_boundary":"dF=e02-e01-e12, F=-[012]",
            "realization":"PL triangle retract by m=min(lambda0,lambda2); fixed old path",
            "nonclaim":"No old homology class is killed by an elementary expansion; no generic geometric 5/7 filler."}


def thimble_point(a,b,c):
    a,b,c=map(F,(a,b,c));s=a*a+b*b+c*c
    x0=k(a)+I*b;x1=k(a)-I*b
    return {"x0":x0.encode(),"x1":x1.encode(),"x2":str(c),"x3":"1","s":str(s),
            "quadric_residual":(x0*x1+k(c*c-s)).encode()}


def thimble_certificate():
    # Oriented boundary of the octahedron, then cone to an interior point.
    vertices={0:(1,0,0),1:(-1,0,0),2:(0,1,0),3:(0,-1,0),4:(0,0,1),5:(0,0,-1)}
    facets=[]
    for a in (0,1):
        for b in (2,3):
            for c in (4,5):
                face=(a,b,c)
                sign=1 if det([list(vertices[v]) for v in face])>0 else -1
                facets.append((face,-sign)) # negative outward, stored sphere orientation
    faces={face:coefficient for face,coefficient in facets}
    def boundary(chain):
        out={}
        for simplex,coefficient in chain.items():
            for j in range(len(simplex)):
                face=simplex[:j]+simplex[j+1:]
                out[face]=out.get(face,0)+coefficient*((-1)**j)
        return {m:c for m,c in out.items() if c}
    cone={(6,)+face:c for face,c in faces.items()}
    return {"automatic_promotions":0,"sphere_facets":len(faces),"integral_cone_tetrahedra":len(cone),
            "sphere_boundary_zero":not boundary(faces),"cone_boundary_equals_sphere":boundary(cone)==faces,
            "orientation":"negative da wedge db wedge dc; boundary agrees stored delta sphere",
            "central_seams":"all cone faces cancel integrally; centre maps to s=0 vertex",
            "radial_map":"B^3 -> original unramified total family, s=a^2+b^2+c^2",
            "fiberwise_filler":False,"ramified_receiver":"t=norm(a,b,c), continuous, not smooth at centre",
            "sample":thimble_point(F(1,3),F(2,3),F(1,3))}


def cubic_plane_certificate():
    return {"automatic_promotions":0,"span_gram":[[3,3],[3,7]],"span_gram_determinant":12,
            "plane_self_square":3,"plane_gram_determinant":"29+6*r-3*r^2",
            "determinant_mod3":2,"plane_if_produced_enlarges_span":True,
            "directrix_plane_obstruction":{"linear_t_coefficients":["-b+2*c","a-c-2*e","-2*a+b"],
            "forced_direction":"a=c, b=2*a, e=0","normalized_t2u_coefficient":9,
            "scope":"all projective planes containing the retained directrix line, on this exact cubic"},
            "certified_new_rational_Hodge_target":False,"actual_new_plane":False}


def point_prism_certificate(r=2,s=2):
    if type(r)!=int or type(s)!=int or min(r,s)<1:raise ValueError("positive finite integral cutoff and iteration")
    return {"automatic_promotions":0,"receiver":"Spf O_Cp; A_inf=W(O_Cp^flat), fixed cyclotomic prism",
            "complex":"[A_inf --(product_{j=0}^{s-1} xi_j)^r--> A_inf]",
            "filtration_factors":["phi_*^j A_inf/(xi^r)" for _ in range(s)],
            "generic_branch_lengths":[r]*s,"crystalline_length":r*s,"rho":"xi_j -> p",
            "Frobenius_denominator":"phi(xi)^r","wrong_denominator_rejected":True,
            "authority":"source-premised named point prism plus independently reconstructed finite diagram/lengths",
            "nonclaim":"No general positive-dimensional prismatic complex or tensor/infinite-limit exchange."}


class Polynomial:
    """Tiny exact sparse polynomial ring; expressions use a restricted AST."""
    def __init__(self, terms, size):
        self.size=size
        self.terms={m:F(c) for m,c in terms.items() if c}
    @classmethod
    def constant(cls,value,size):return cls({(0,)*size:F(value)},size)
    def __add__(self,other):
        if not isinstance(other,Polynomial):other=self.constant(other,self.size)
        if other.size!=self.size:raise TypeError("same polynomial ring")
        out=dict(self.terms)
        for m,c in other.terms.items():out[m]=out.get(m,F(0))+c
        return Polynomial(out,self.size)
    __radd__=__add__
    def __neg__(self):return Polynomial({m:-c for m,c in self.terms.items()},self.size)
    def __sub__(self,other):return self+-other
    def __mul__(self,other):
        if not isinstance(other,Polynomial):other=self.constant(other,self.size)
        out={}
        for m,c in self.terms.items():
            for n,d in other.terms.items():
                v=tuple(a+b for a,b in zip(m,n));out[v]=out.get(v,F(0))+c*d
        return Polynomial(out,self.size)
    __rmul__=__mul__
    def __pow__(self,exponent):
        if type(exponent)!=int or exponent<0:raise ValueError("nonnegative integral polynomial exponent")
        out=self.constant(1,self.size)
        for _ in range(exponent):out=out*self
        return out
    def __eq__(self,other):return isinstance(other,Polynomial) and self.size==other.size and self.terms==other.terms


def variables(names):
    n=len(names)
    return {name:Polynomial({tuple(int(j==i) for j in range(n)):1},n) for i,name in enumerate(names)}


def parse_polynomial(expression,images):
    def visit(node):
        if isinstance(node,ast.Name) and node.id in images:return images[node.id]
        if isinstance(node,ast.Constant) and type(node.value)==int:return node.value
        if isinstance(node,ast.UnaryOp) and isinstance(node.op,ast.USub):return -visit(node.operand)
        if isinstance(node,ast.BinOp):
            a,b=visit(node.left),visit(node.right)
            if isinstance(node.op,ast.Add):return a+b
            if isinstance(node.op,ast.Sub):return a-b
            if isinstance(node.op,ast.Mult):return a*b
            if isinstance(node.op,ast.Pow):return a**b
        raise ValueError("restricted polynomial expression")
    return visit(ast.parse(expression.replace('^','**'),mode='eval').body)


def cubic_native_plane_probe(expression):
    names=('a','b','c','e','d','f','t','u','v');z=variables(names)
    a,b,c,e,d,f,t,u,v=[z[n] for n in names]
    image={'x0':t*a,'x1':t*b,'x2':t*c,'x3':u+t*d,'x4':v+t*f,'x5':t*e}
    generic=parse_polynomial(expression,image)
    expected=(-b+2*c,a-c-2*e,-2*a+b)
    linear=[]
    for uv in [(2,0),(1,1),(0,2)]:
        terms={m[:6]+(0,0,0):coef for m,coef in generic.terms.items() if m[6:]==(1,*uv)}
        linear.append(Polynomial(terms,9))
    normalized=parse_polynomial(expression,{'x0':t,'x1':2*t,'x2':t,'x3':u+t*d,'x4':v+t*f,'x5':0*t})
    t2u={m:coef for m,coef in normalized.terms.items() if m[6:]==(2,1,0)}
    return {'linear_coefficients_exact':linear==list(expected),
            'normalized_t2u_terms':{','.join(map(str,m)):str(c) for m,c in t2u.items()},
            'normalized_t2u_constant_nine':t2u=={(0,0,0,0,0,0,2,1,0):F(9)},
            'scope':'literal pinned integral_cubic; all planes through retained directrix'}


def cm_isogeny_polynomial_probe():
    x=variables(('x',))['x'];n=x*x+4*x+2
    return {'quotient_equation':n*n-8*x*n+8*x*x==(x*x-2)**2,
            'differential_scaling':'(1-2/x^2)/(1-2/x^2)=1 for phi; -2/j=j for psi',
            'isomorphism_equation_scaling':J*J==k(-2)}


def retained_choice_certificate():
    z=variables(('x0','x1','x2','x3','t'));x0,x1,x2,x3,t=[z[n] for n in z]
    mt=[[x0,x2+t*x3],[t*x3-x2,x1]]
    minus=[[x0,x2-t*x3],[-t*x3-x2,x1]]
    j=[[1,0],[0,-1]]
    return {'deck_matrix_identity':minus==matmul(matmul(j,list(map(list,zip(*mt)))),j),
            'determinant_equation':det(mt)==x0*x1+x2*x2-t*t*x3*x3,
            'models':['M_t v=0','w^T M_t=0'],
            'ambient':'P3 x A1_t x P1 over Q, characteristic not2',
            'proper':True,'smooth_total_spaces':'proved by rank1 locus and inherited A3 node charts',
            'retained_deck':'(ker,t,v) <-> (coker,-t,Jv), involutive on disjoint union',
            'central_strict_cycle_classes':['F','E+F'],'hyperplane_class':'E+2F',
            'single_choice_deck_lift':False,'semistable_descent_over_s':False}


def building_certificate():
    g=[[F(2),0,0],[0,1,0],[0,0,1]];gi=[[F(1,2),0,0],[0,1,0],[0,0,1]]
    v=[[1],[2],[3]];normal=[[1,1,-1]]
    gv=matmul(g,v);gn=matmul(normal,gi)
    a=[[1,1,0],[0,1,0],[0,0,1]];b=[[1,0,0],[2,1,0],[0,0,1]]
    phi=lambda m:matmul(matmul(g,m),gi)
    f=lambda m:F(m[0][1],5);h=lambda m:F(m[1][0],7)
    sigma=lambda m:(f(m)-h(phi(m)))%1
    beta=(f(a)+f(b)-f(matmul(a,b))-h(phi(a))-h(phi(b))+h(phi(matmul(a,b))))%1
    return {'incidence_preserved':matmul(gn,gv)==[[0]],'phase_ds_equal_beta':(sigma(a)+sigma(b)-sigma(matmul(a,b)))%1==beta,
            'sample_phase':[str(sigma(a)),str(sigma(b)),str(sigma(matmul(a,b)))],
            'receiver':'oriented rational spherical Tits building SL3(Q), plus real full-flag boundary',
            'boundary':'[line<plane] -> [plane]-[line]; g preserves orientation and augmentation',
            'subgroup_indices':[7,7],'integral_lattice_automorphism':False,
            'nontrivial_endpoint_H2':False}


def inseparable_certificate(ell=5):
    if type(ell)!=int or ell not in (2,5):raise ValueError('this literal receiver supports ell=2 hostile or ell=5')
    factors=[2%ell,4%ell]
    return {'field':'F2(s,t) -> F2(s,u), u^2=t; q(s)=s^2,q(u)=t',
            'milnor_degree_scalars':factors,'inverse_scalars':None if ell==2 else [3,4],
            'nonzero_degree_two_witness':'{s,t}; tame_t({s,t})=s; ord_s(s)=1, not divisible by ell',
            'native_symbol_pullback':'{s,t}->{s,u^2}=2{s,u}',
            'degree_two_return':'q_*{s,u}={s^2,t}=2{s,t}',
            'prime_to_characteristic_guard':ell!=2,'inseparable_degree':2,
            'nonclaim':'No cast from the characteristic-zero cubic cover or full reconstruction theorem.'}


def cube_chart_certificate(z):
    z=tuple(F(x) for x in z);n=len(z)
    if n<1 or any(4*n*x*x>1 for x in z):raise ValueError('named spherical cube chart, coordinate bounds')
    norm=sum(x*x for x in z);den=1-norm
    metric=[[F(int(i==j))+z[i]*z[j]/den for j in range(n)] for i in range(n)]
    return {'dimension':n,'norm_squared':str(norm),'metric':[[str(c) for c in row] for row in metric],
            'metric_determinant':str(det(metric)),'determinant_identity':det(metric)==1/den,
            'surface_jacobian_squared':str(1/den),'density_to_surface_squared_up_to_cube_normalization':str(den),
            'fixed_event_conditioning':'mu(B)=Leb(B)/Leb(Q); conditional chart law=Leb|B/Leb(B)',
            'uniform_surface_law':False,'adaptive_message_posterior_proved':False}


def certificates():
    return {"cm":cm_certificate(),"gale":gale_certificate(),"expansion":expansion_certificate(),
            "thimble":thimble_certificate(),"cubic_plane":cubic_plane_certificate(),"point_prism":point_prism_certificate(),
            "cm_isogeny":cm_isogeny_polynomial_probe(),"global_choice":retained_choice_certificate(),
            "building":building_certificate(),"inseparable":inseparable_certificate(),
            "inseparable_hostile":inseparable_certificate(2),"cube":cube_chart_certificate((F(1,4),F(1,4)))}


if __name__=="__main__": print(json.dumps(certificates(),indent=2))
