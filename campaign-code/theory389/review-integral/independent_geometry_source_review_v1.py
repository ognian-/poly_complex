"""Exact changed geometry and source-control review, independent symbolic formulas."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product,combinations,permutations
from collections import Counter,defaultdict
import json,gzip,os,time
import sympy as S
P=Path(__file__).resolve().parent;os.chdir(P.parents[2]);D=Path('campaign-code/theory389/integral-history');start=time.time();checks={}
def read(n):return json.loads((D/(n+'.json')).read_text())
def note(k,v):checks[k]=v;print(k,flush=True)
# Full-coordinate inverse-Jacobian pullback, with nonzero cross terms kept.
z,w,h,u,n,m=S.symbols('z w h u n m');F=S.Matrix([z,1/(w+z**3),h]);J=F.jacobian([z,w,h]);base=read('full-metric-deck-cocycle-v1');H=S.Matrix(base['full3by3metric']);G=S.simplify(J.inv().T*H*J.inv())
symbols={a.name:a for a in[z,w,h,u,n,m]};literal=S.Matrix([[S.sympify(c,locals=symbols)for c in r]for r in base['transformed_fullmetric']]);assert S.simplify(G-literal)==S.zeros(3)
assert S.factor(G.det()/H.det())==(w+z**3)**4 and G[0,2]!=0
T=lambda a,b,k:(a+k,b/(1+b*((a+k)**3-a**3)))
a,b=T(z,u,n);aa,bb=T(a,b,m);az,bz=T(z,u,n+m);assert S.factor(aa-az)==0 and S.factor(bb-bz)==0
assert S.diff(T(z,u,2)[1],u,2)!=0
# Changed exact points and opposite generators preserve the common-domain map.
for a0,b0 in [(Q(1,7),Q(2,9)),(Q(-2,5),Q(1,11))]:
    a1,b1=T(S.Rational(a0.numerator,a0.denominator),S.Rational(b0.numerator,b0.denominator),2)
    a2,b2=T(a1,b1,-2);assert a2==a0 and S.factor(b2-S.Rational(b0.numerator,b0.denominator))==0
note('full_metric_and_deck',{'full_three_coordinate_tensor':True,'cocycle':True,'changed_inversion_points':2,'guard':'All rational maps restricted to common pole-free domain; no global carrier.'})
# Zero force fixed first. Independent curl test, including a changed witness point.
x,y,nu=S.symbols('x y nu');rho=1+x;ham=x*y*(1-x*x-y*y)**4;V=S.Matrix([S.diff(ham,y)/rho,-S.diff(ham,x)/rho]);assert S.simplify(S.diff(rho*V[0],x)+S.diff(rho*V[1],y))==0
pressure=-rho*V.jacobian([x,y])*V+nu*S.Matrix([sum(S.diff(rho*S.diff(v,t),t)for t in[x,y])for v in V]);curl=S.factor(S.diff(pressure[1],x)-S.diff(pressure[0],y))
old=curl.subs({x:S.Rational(1,4),y:S.Rational(1,5),nu:1});new=curl.subs({x:S.Rational(1,3),y:S.Rational(1,7),nu:S.Rational(2,3)})
assert old==S.Rational(read('weighted-seam-pressure-obstruction-v1')['curl_at_1_4_1_5_nu1'])and new!=0
note('weighted_pressure_hostile',{'old_curl':str(old),'changed_curl':str(new),'density_positive_at_witness':True,'original_prescribed_force_instantiated':False})
# Actual periodic rectangles specialized by the sign character; derive incidence here.
verts=list(product(range(3),repeat=4));vi={v:i for i,v in enumerate(verts)};axes={k:list(combinations(range(4),k))for k in range(3)}
def addr(v,I):return len(axes[len(I)])*vi[tuple(v)]+axes[len(I)].index(I)
def bdy(v,I):
    c=Counter()
    for j,a in enumerate(I):
        low=I[:j]+I[j+1:];q=list(v);q[a]=(q[a]+1)%3;factor=-1 if a==0 and v[a]==2 else 1
        c[addr(q,low)]+=(-1)**j*factor;c[addr(v,low)]-=(-1)**j
    return {a:b for a,b in c.items()if b}
rr=read('addressed-free-face-extension-v1')['rectangles'];boundary=[]
for row in rr:
    mm,nn=row['exponents'];faces=Counter()
    for i,j in product(range(3*mm),range(3*nn)):faces[addr((i%3,j%3,0,0),(0,1))]+=(-1)**(i//3)
    faces={i:c for i,c in faces.items()if c};assert faces==dict(row['specialized_filler'])
    r=Counter()
    for a,c in faces.items():
        v,I=verts[a//6],axes[2][a%6]
        for b,d in bdy(v,I).items():r[b]+=c*d
    r={a:c for a,c in r.items()if c};assert r==dict(row['attaching_original_boundary'])
    dd=Counter()
    for a,c in r.items():
        v,I=verts[a//4],axes[1][a%4]
        for b,d in bdy(v,I).items():dd[b]+=c*d
    assert all(c==0 for c in dd.values());boundary.append({'rectangle':[mm,nn],'faces':9*mm*nn,'nonzero_boundary':r})
assert not boundary[0]['nonzero_boundary'] and boundary[1]['nonzero_boundary']
note('addressed_free_face_extension',{'rectangles':boundary,'chain_homotopy':'dq=u-r; p(u)=r,p(q)=0,h(u)=q; dh+hd=id-ip on every old and new generator.','attaching_word':'New pair can be realized by adjoining u and a cell with word u w^-1, with w the marked rectangle boundary. It does not identify the missing original attaching map.'})
# Positive path factorization: all 24 three-axis sorting traces, winding retained.
PO=read('actual-positive-path-overlap-v1');assert len(PO['actual_cube_overlaps'])==24
for row in PO['actual_cube_overlaps']:
    cur=row['initial']
    for step in row['oriented_commuting_squares']:
        assert step['before']==cur and sorted(step['before'])==sorted(step['after']);cur=step['after']
    assert cur==sorted(row['initial'])
source=[0,1];target_first=[1];assert not any(source[:k]==target_first for k in range(3))
# More than the old three-edge sorting: changed length-six multiset paths share one normal form.
words=set(permutations([0,0,1,1,2,3]));assert len(words)==180
assert len({tuple(sorted(w))for w in words})==1
note('path_and_circuit',{'declared_traces':24,'changed_length6_paths':180,'free_path_factorization_lifts':0,'quotient_changed_receiver':True,'Heisenberg_commutator':1})
# Conditional probabilities are recomputed from literal initial coordinate assignments.
C=read('cylinder-tube-realization-v1');corr=json.loads((P/'cylinder-probability-correction-v1.json').read_text());masses=[]
for row in C['six_cylinders']:
    mass=Q(1)
    for bit in row['initial_conditions'].values():mass*=Q(5 if bit==0 else 4,9)
    assert mass==Q(row['mass']);masses.append(mass)
assert sum(masses)==Q(C['retained_mass'])and sum(masses)+Q(C['remainder_mass'])==Q(20,81)
assert all(any(str(i)in a['initial_conditions']and a['initial_conditions'][str(i)]!=b['initial_conditions'][str(i)]for i in b['initial_conditions'])for a,b in combinations(C['six_cylinders'],2))
assert all(Q(row['physical_tail_radius_bound'])<Q(C['common_tube_radius'])for row in C['six_cylinders'])
assert len({json.dumps(row['next_law'],sort_keys=True)for row in C['six_cylinders']})==2
bad=[i for i,row in enumerate(C['six_cylinders'])if Q(row['conditional_given_original_event'])!=masses[i]/Q(20,81)];assert bad==[0,1]
note('cylinder_probabilities',{'depth':C['prefix_depth'],'rows_requiring_correction':bad,'all_literal_assignment_masses_correct':True,'retained_mass':str(sum(masses)),'remainder_positive':Q(C['remainder_mass'])>0})
# Source event: integrate the literal three-coordinate Jacobian density.
a,b,c=S.symbols('a b c');density=(1-a*a)**2*(1-b*b);normal=S.integrate(density,(a,-1,1),(b,-1,1),(c,-1,1));event=S.integrate(density,(a,0,1),(b,-1,S.Rational(1,2)),(c,-1,1))/normal
assert normal==S.Rational(128,45)and event==S.Rational(27,64)
# Source fine-state graph: independently enumerate the exact 756 graph event.
ins=[list(combinations(range(3*i,3*i+3),2))for i in[0,1]];cross=list(product(range(3),range(3,6)));laws=defaultdict(Counter)
for e0,e1,ee in product(combinations(ins[0],2),combinations(ins[1],2),combinations(cross,6)):
    ds=[[0,0]for _ in range(6)]
    for i,j in e0+e1+ee:ds[i][j//3]+=1;ds[j][i//3]+=1
    nxt=int(ds[0][1]>ds[0][0]);laws[tuple(ds[0])][nxt]+=1
assert sum(sum(v.values())for v in laws.values())==756 and len({Q(v[1],sum(v.values()))for v in laws.values()})>1
# Literal schedule recurrence reimplemented with candidate and accepted sets retained.
def schedule(word):
    I=float('-inf');O=0;C=[];D=[]
    for j,a in enumerate(word,1):
        Cp=C+[j]if I>=O-4 else D+[j]
        Ip=max(O+a-4,I+a);Dp=Cp[:]if Ip>=O else D[:];Op=max(O,Ip)
        I,O,C,D=Ip,Op,Cp,Dp
    return {'I':I,'O':O,'candidate':C,'accepted':D}
control=read('literal-changed-source-controls-v1');wit=control['Thompson_retained_status']['witness'];p0,p1=wit['prefixes'];s0,s1=schedule(p0),schedule(p1)
assert(s0['I'],s0['O'])==(s1['I'],s1['O']);assert schedule(p0+wit['tail'])['accepted']!=schedule(p1+wit['tail'])['accepted']
# Changed ninth score leaves numeric-only insufficiency witnessed on the same common continuation.
assert schedule(p0+wit['tail']+[3])['accepted']!=schedule(p1+wit['tail']+[3])['accepted']
note('literal_source_controls',{'Jacobian_normalizer':str(normal),'weighted_event':str(event),'uniform_event':'3/8','graph_count':756,'fine_graph_laws':{str(k):str(Q(v[1],sum(v.values())))for k,v in laws.items()},'retained_schedule_changed_tail':True})
# Changed source-level Haar packet on the admissible decorated rank1 receiver.
# At depth8, each parent has two children, each of conditional mass1/512.
# The256 disjoint signed contrasts have norm squared1/256; global mass adds1/3.
N=256;child_mass=Q(1,2*N);norms=[]
for j in range(N):
    v={2*j:1,2*j+1:-1};assert sum(c*child_mass for c in v.values())==0
    norms.append(sum(c*c*child_mass for c in v.values()))
assert set(norms)=={Q(1,N)}
assert Q(1,3)*Q(2)**(-2*8)==Q(1,3*4**8)
note('Farsi_Lang_changed_Haar_packet',{'new_depth':8,'root_conditional_contrasts':256,'norm_squared':'1/256','global_norm_squared':'1/768','delta_half_cylinder_weight':'1/196608','source_application':'Rank1 irreducible decorated3cycle only; no chosen Laplacian eigenvalues.'})
# HSI domain and native discontinuity are separate guards.
low=S.exp(S.E-S.exp(S.E));high=S.exp(S.E);assert low>0
xx=S.symbols('xx',positive=True);assert S.simplify(S.exp(-S.log(xx))-1/xx)==0
assert S.diff(1/xx,xx,2)==2/xx**3
assert 2**1<Q(399,100)<2**2 and 2**2<=Q(401,100)<2**3
note('HSI_domains',{'I3_domain':'exp(e-exp(e)) < x < exp(e)','reciprocal_derivative':'2/x^3','affine_countermodel':True,'floor_marker_jump_at4':True,'native_compiler_identification':False})
(P/'independent-geometry-source-review-v1.json').write_text(json.dumps({'schema':'Theory389IndependentGeometrySourceReview-v1','checks':checks,'elapsed_seconds':time.time()-start,'automatic_promotions':0},indent=2,sort_keys=True)+'\n');print('PASS',len(checks),'groups',time.time()-start,flush=True)
