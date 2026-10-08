"""Fresh independent exact component review. No raw transcendental jet run."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from pathlib import Path
import hashlib, json, sys
ROOT=Path('/home/ogi-agent/github/poly_complex')
sys.path[:0]=[str(ROOT/'apoly'),str(ROOT)]
import theory356_computation as subject

# Alternating ordered vertex chains, retaining affine-dependent higher tuples.
def reduce_vertices(vertices):
    a=list(vertices); sign=1
    for i in range(1,len(a)):
        j=i
        while j and a[j]<a[j-1]:
            a[j],a[j-1]=a[j-1],a[j];sign=-sign;j-=1
    if any(a[i]==a[i-1] for i in range(1,len(a))):return None,0
    return tuple(a),sign

def normalize(terms):
    out=Counter()
    for vertices,c in terms:
        key,sgn=reduce_vertices(vertices)
        if key is not None:out[key]+=c*sgn
    return {k:v for k,v in out.items() if v}

def bdy(chain):
    return normalize((v[:i]+v[i+1:],c*(-1)**i) for v,c in chain.items() for i in range(len(v)))

def summation(*chains):
    return normalize((v,scale*c) for scale,chain in chains for v,c in chain.items())

def producer(p,a=1):return (5*p[0]-a,p[1],(p[2]+a)/5)
def undo(q,a):return ((q[0]+a)/5,q[1],5*q[2]-a)
def prefix(a,z):return ((a+z[0])/5,z[1],z[2])
def push(chain):return normalize((tuple(map(producer,v)),c) for v,c in chain.items())
def homotopy(chain):
    return normalize((v[:i+1]+tuple(map(producer,v[i:])),c*(-1)**i) for v,c in chain.items() for i in range(len(v)))

def inversion_parity(p):
    # Determinant of permutation matrix by Leibniz formula, independently
    # count how many adjacent swaps move axes into the identity order.
    p=list(p);sign=1
    for val in range(len(p)):
        pos=p.index(val)
        while pos>val:
            p[pos],p[pos-1]=p[pos-1],p[pos];sign=-sign;pos-=1
    return sign

terms=[]
for axes in permutations(range(3)):
    v=[prefix(1,(F(0),F(0),F(0)))];tail=[F(0)]*3
    for i in axes:
        tail[i]=F(1);v.append(prefix(1,tail))
    terms.append((tuple(v),inversion_parity(axes)))
C=normalize(terms); dC=bdy(C);PC=homotopy(C); PdC=homotopy(dC)
assert not bdy(dC)
assert not summation((1,bdy(PC)),(1,PdC),(-1,push(C)),(1,C))
side=summation((1,bdy(PC)),(-1,push(C)),(1,C))
assert side and side==summation((-1,PdC))
assert C==subject.cube() and dC==subject.boundary(subject.cube())
assert PC==subject.prism(subject.cube()) and PdC==subject.prism(subject.boundary(subject.cube()))

# Commutation and prism identity on every oriented face degree0 through3.
faces={}
for vertices in C:
    for size in range(1,5):
        for subset in combinations(vertices,size):faces[subset]=1
face_count=0
for simplex in faces:
    chain={simplex:1}
    assert bdy(push(chain))==push(bdy(chain))
    assert not summation((1,bdy(homotopy(chain))),(1,homotopy(bdy(chain))),(-1,push(chain)),(1,chain))
    face_count+=1

# Positive-oriented geometric volume is distinct from coefficient l1.
def det3(columns):
    a,b,c=columns
    return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
def volume(chain):
    return sum(c*det3(tuple(tuple(v[j][i]-v[0][i] for i in range(3)) for j in range(1,4)))/6 for v,c in chain.items())
assert volume(C)==F(1,5)==volume(push(C))
# Closed3 form with nonzero side flux: omega=x dx wedge dy wedge dz.
# Its tetrahedral integral is volume*mean(vertex x), since x is affine.
def xvolume(chain):
    return sum(c*det3(tuple(tuple(v[j][i]-v[0][i] for i in range(3)) for j in range(1,4)))*sum(p[0] for p in v)/24 for v,c in chain.items())
closed_period_delta=xvolume(push(C))-xvolume(C)
assert closed_period_delta==F(1,25)
assert xvolume(PdC)==closed_period_delta

# Full independent coordinate tails at boundary and interior grid values.
vals=[F(0),F(1,7),F(1,2),F(6,7),F(1)]
tail_count=0
for z in product(vals,repeat=3):
    targets=[]
    for a in (1,3):
        p=prefix(a,z);q=producer(p,a)
        assert undo(q,a)==p and subject.inverse(a,q)==p
        assert q==(z[0],z[1],(z[2]+a)/5)
        assert subject.recover_digit(q)==a
        targets.append(q);tail_count+=1
    assert targets[0][:2]==targets[1][:2] and targets[0][2]!=targets[1][2]
# branch target boxes exact gap, including closed endpoints
assert F(3,5)-F(2,5)==F(1,5)
for z in (F(-1),F(0),F(1,2),F(1),F(2)):
    if not(F(1,5)<=z<=F(2,5) or F(3,5)<=z<=F(4,5)):
        try:subject.recover_digit((0,0,z))
        except ValueError:pass
        else:raise AssertionError('inadmissible history coordinate accepted')

# Whole source-box NEIGHBORHOOD stays strictly in plateau for theta in[0,1].
# lambda=5^theta in[1,5]; corner extrema certify every point by affine dependence.
path_checks=0
for lam in (F(1),F(3,2),F(2),F(3),F(5)):
    for p in product((F(1,10),F(1,2)),(F(-1,10),F(11,10)),(F(-1,10),F(11,10))):
        q=(F(1,4)+lam*(p[0]-F(1,4)),p[1],F(1,4)+(p[2]-F(1,4))/lam)
        assert all(F(-1)<x<F(2) for x in q);path_checks+=1
assert F(1,4)+5**3*(F(2,5)-F(1,4))==19
assert F(1+5,2)*(1+F(1,5))/2==F(9,5)

# New data admission/control checks. Cheap mode executions only.
for mode in subject.MODES:
    if mode!='eml-affine-jet':
        for tail in (['0']*3,['1']*3,['1/7','1/2','6/7']):
            p=subject.fixture(mode);p['tail']=tail;r=subject.construct(p)
            assert r['automatic_promotions']==0
rejections=0
for key,val in [('tail',['-1','0','0']),('tail',['1.0','0','0']),('context','compiled universal machine'),('automatic_promotions',True),('automatic_promotions',1)]:
    p=subject.fixture();p[key]=val
    try:subject.construct(p)
    except ValueError:rejections+=1
    else:raise AssertionError((key,val))

# Literal native-DAG compile only. No gate Hessian expression expansion.
import sympy as s
import theory306_eml as eml
from theory306_deformation import VARIABLES
X,Y,t=VARIABLES
dag=eml.compile_polynomials((5*X-1,Y,(t+1)/5))
for i,node in enumerate(dag['nodes']):
    if node[0]=='E':assert all(type(a)is int and 0<=a<i for a in node[1:])
    else:assert node[0] in ('one','variable')
assert all(type(a)is int and 0<=a<len(dag['nodes']) for a in dag['outputs'])
expr=(5*X-1,Y,(t+1)/5)
jac=s.Matrix(expr).jacobian(VARIABLES)
assert jac==s.diag(5,1,s.Rational(1,5)) and jac.det()==1
assert all(s.hessian(f,VARIABLES)==s.zeros(3) for f in expr)
L=s.log(5);x,y,z=s.symbols('x y z',real=True)
A=(0,-L*(x-s.Rational(1,4))*(z-s.Rational(1,4)),0)
U=s.Matrix((s.diff(A[2],y)-s.diff(A[1],z),s.diff(A[0],z)-s.diff(A[2],x),s.diff(A[1],x)-s.diff(A[0],y)))
assert U==s.Matrix((L*(x-s.Rational(1,4)),0,-L*(z-s.Rational(1,4))))
assert sum(s.diff(U[i],v) for i,v in enumerate((x,y,z)))==0
weight_defect=(U[0]*s.pi/3*s.cos(s.pi*x/3)).subs(x,0)
assert weight_defect==-s.pi*L/12

report={'authority':'fresh independent exact reconstruction plus stated mathematical derivations; advisory only','automatic_promotions':0,
 'module_sha256':hashlib.sha256((ROOT/'apoly/theory356_computation.py').read_bytes()).hexdigest(),
 'kernel_sha256':hashlib.sha256(Path('/tmp/theory356-seven-reader/LocalKernel.lean').read_bytes()).hexdigest(),
 'tail_points_checked':tail_count,'all_face_generators_checked':face_count,'path_corner_checks':path_checks,'hostile_input_rejections':rejections,
 'chain_terms':{'C':len(C),'dC':len(dC),'PC':len(PC),'PdC':len(PdC),'side_omission':len(side)},
 'chain_l1':{k:sum(abs(v)for v in ch.values())for k,ch in [('C',C),('PC',PC),('PdC',PdC)]},
 'source_volume':str(volume(C)),'target_volume':str(volume(push(C))),
 'closed_form_xvolume_delta':str(closed_period_delta),'closed_form_side_integral':str(xvolume(PdC)),
 'signed_beta_hostile_peak_theta':'3','signed_beta_hostile_x':'19','straight_midpoint_det':'9/5',
 'native_dag_nodes':len(dag['nodes']),'native_dag_E_gates':sum(n[0]=='E' for n in dag['nodes']),'native_dag_sha256':eml.digest(dag),
 'raw_gate_by_gate_jets_ran':False,'independent_polynomial_jacobian':[[str(a)for a in row]for row in jac.tolist()],
 'curl':list(map(str,U)),'weighted_defect_origin':str(weight_defect)}
Path('/tmp/theory356-computation-skeptic/checks.json').write_text(json.dumps(report,indent=2)+'\n')
Path('/tmp/theory356-computation-skeptic/dag.json').write_text(json.dumps(dag,indent=2)+'\n')
print(json.dumps(report,indent=2))
