"""Fresh mathematical reconstruction. No primary packet or atlas writes."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations, product
from functools import lru_cache
from math import gcd, ceil, floor
import json, gzip, hashlib, importlib.util, sys, random
from sage.all import matrix, vector, ZZ, QQ, Polyhedron

sys.dont_write_bytecode = True
BASE = Path('campaign-code/theory382')
B = BASE/'integral-history'
N = BASE/'root/nygaard'
OUT = BASE/'review-integral'
OUT.mkdir(exist_ok=True)
report = {'schema':'Theory382IndependentIntegralChecks-v1','automatic_promotions':0}
def read(p):
    raw=Path(p).read_bytes()
    return json.loads(gzip.decompress(raw) if str(p).endswith('.gz') else raw)
def pin(p):
    p=Path(p);raw=p.read_bytes()
    return dict(path=str(p),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
def module(p,name):
    s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def clean(z):return {k:v for k,v in z.items() if v}
def add(*zs):
    out={}
    for z,c in zs:
        for k,v in z.items():out[k]=out.get(k,0)+c*v
    return clean(out)
def dec(z):return {i:Q(v) for i,v in z}
seals=[]
for p in [B/'primary-seal-v1.json',N/'primary-seal-v1.json']:
    j=read(p);pins=j.get('pins',j.get('files',j.get('artifacts')))
    for a in pins:
        q=pin(a['path']);assert q['bytes']==a['bytes'] and q['sha256']==a['sha256'],a
    seals.append(dict(seal=pin(p),verified_files=len(pins)))
report['seals']=seals

# Independent periodic cell addresses and cubical incidence, not imported boundaries.
V=list(product(range(3),repeat=4));VI={v:i for i,v in enumerate(V)}
AX={k:list(combinations(range(4),k)) for k in range(5)}
def addr(v,I):return VI[v]*len(AX[len(I)])+AX[len(I)].index(I)
def cell(k,i):return V[i//len(AX[k])],AX[k][i%len(AX[k])]
def cb(k,i):
    v,I=cell(k,i);out={}
    for j,t in enumerate(I):
        J=I[:j]+I[j+1:];w=tuple((x+(l==t))%3 for l,x in enumerate(v))
        out=add((out,1),({addr(w,J):1},(-1)**j),({addr(v,J):1},-(-1)**j))
    return out
def bd(k,z):return add(*[(cb(k,i),c) for i,c in z.items()])
def delta(k,z):return clean({i:sum(z.get(j,0)*c for j,c in cb(k+1,i).items()) for i in range(81*len(AX[k+1]))})
def ev(z,c):return sum(z.get(i,0)*a for i,a in c.items())
cycles=[cb(4,i) for i in range(81)]+[{addr(v,I):1 for v in V if all(v[j]==0 for j in range(4) if j not in I)} for I in AX[3]]
assert all(not bd(3,z) for z in cycles)
sys.path.insert(0,'apoly');import theory348_integral as original
sections=original.top_dual(original.DEFAULT_ROOT) # inherited representative is necessary input only
harm={addr(v,I):q/27 for I,q in zip(AX[3],[Q(1,9),Q(-1,10),Q(1,11),Q(-1,12)]) for v in V}
def input_f(a,b):return add((harm,1),(sections['boundary',0],a),(sections['boundary',1],b),(sections['boundary',40],-a),(sections['boundary',41],-b))
ch=read(B/'work2-chambers-v1.json.gz');vr=[]
for row in ch['rows']:
    forms=[list(map(Q,z)) for z in row['affine_forms']];L=Q(row['box_upper']);seen=set()
    for reg in row['regions']:
        k=reg['active_form_index'];form=forms[k]
        ieqs=[[0,1,0],[0,0,1],[L,-1,0],[L,0,-1]]+[[x-y for x,y in zip(form,g)] for g in forms]
        vertices={tuple(Q(str(x)) for x in v) for v in Polyhedron(ieqs=ieqs,base_ring=QQ).vertices_list()}
        given=set()
        for z in reg['vertices']:
            a,b=Q(z['a']),Q(z['b']);c,d=-a,(b if row['domain']=='opposite-mixed' else -b)
            given.add((c,d));seen.add((c,d));f=input_f(a,b);r=dec(z['residual']);h=dec(z['primitive']);J=dec(z['integral_J']);radius=Q(z['radius'])
            assert not J and add((f,1),(J,-1),(delta(2,h),-1))==r
            assert max(map(abs,r.values()))==radius==max(t[0]+t[1]*c+t[2]*d for t in forms)
            assert [ev(f,t) for t in cycles[:81]]==[a if i==0 else b if i==1 else -a if i==40 else -b if i==41 else 0 for i in range(81)]
        assert given==vertices
    vr.append(dict(domain=row['domain'],vertices=len(seen),regions=len(row['regions'])))
lower=read(B/'work2-lower-v1.json')['cycles']
for z in lower:
    c=dec(z['cycle']);assert not bd(3,c) and all(x.denominator==1 for x in c.values())
    assert sum(map(abs,c.values()))==z['l1_norm']
    fa=add((sections['boundary',0],1),(sections['boundary',40],-1));fb=add((sections['boundary',1],1),(sections['boundary',41],-1))
    assert list(map(Q,z['period_const_a_b']))==[ev(t,c) for t in [harm,fa,fb]]
extras=[]
for row in ch['extra_all_sector_probes']:
    f,r,h,J=(dec(row[k]) for k in ['input_f','full324_residual','full486_primitive','integral_J']);w=list(map(Q,row['weights']));R=Q(row['feasible_radius'])
    assert add((f,1),(J,-1),(delta(2,h),-1))==r and all(t.denominator==1 for t in J.values())
    assert max(abs(r.get(i,0))/w[i] for i in range(324))==R
    if R==Q(1,16):
        assert abs(ev(f,cycles[0]))==Q(1,2) and sum(map(abs,cycles[0].values()))==8
        extras.append({'radius':str(R),'global_lower':'single actual star; independent of stopped search'})
    else:
        # Any sector improving this radius must have zero on every marked period.
        intervals=[]
        for c in cycles:
            p=ev(f,c);C=sum(abs(a)*w[i] for i,a in c.items());bounds=list(range(ceil(p-R*C),floor(p+R*C)+1));assert bounds==[0];intervals.append(bounds)
        z=row['solved_sectors'][0];y=list(map(Q,z['dual']));c=add(*[(a,b) for a,b in zip(cycles,y)])
        assert sum(abs(v)*w[i] for i,v in c.items())<=1 and ev(f,c)==R==Q(4,675)
        extras.append({'radius':str(R),'global_lower':'85 independent interval necessities force J-period zero; dual proves that sector lower bound','integer_period_boxes':len(intervals)})
report['work2']={'regions':vr,'lower_cycles':len(lower),'extras':extras,'all_integer_proof':'Active compact cuts with period above 1/2 are dominated by a star or the two-star cut; all other active periods lie in [0,1/2]. Upper certificates interpolate in each independently reconstructed max-affine polygon.'}

# Strict coalgebra: construct ordered diagonal using all subsets, independently.
def diag(c):
    v,I=c;out={}
    for n in range(len(I)+1):
        for J in combinations(I,n):
            K=tuple(i for i in I if i not in J);w=tuple((x+(i in J))%3 for i,x in enumerate(v));out[((v,J),(w,K))]=(-1)**sum(a>b for a in J for b in K)
    return out
def q(c):
    v,I=c;return I if all(v[i]==2 for i in I) else None
count=0
for k in range(4):
    for n in range(81*len(AX[k])):
        c=cell(k,n);got={}
        for (a,b),v in diag(c).items():
            x,y=q(a),q(b)
            if x is not None and y is not None:got=add((got,1),({(x,y):v},1))
        target={};I=q(c)
        if I is not None:
            for j in range(k+1):
                for J in combinations(I,j):
                    K=tuple(x for x in I if x not in J);target[J,K]=(-1)**sum(a>b for a in J for b in K)
        assert got==target
        if k:
            qb={}
            for a,b in cb(k,n).items():
                x=q(cell(k-1,a))
                if x is not None:qb=add((qb,1),({x:b},1))
            assert not qb
        count+=1
section=[]
for k in range(4):
    for I in AX[k]:
        z={addr(v,I):1 for v in V if all(v[t]==0 for t in range(4) if t not in I)}
        assert k==0 or not bd(k,z)
        assert sum(a for n,a in z.items() if q(cell(k,n))==I)==1
        section.append(I)
star_images=[]
for z in cycles[:81]:
    im={}
    for n,a in z.items():
        I=q(cell(3,n))
        if I is not None:im=add((im,1),({I:a},1))
    assert not im
# Actual noncoalgebra section coefficient.
edge=(1,0,0,0),(0,);vertex=(1,0,0,0),()
lhs=sum(diag(((x,0,0,0),(0,))).get((vertex,edge),0) for x in range(3))
assert lhs==1
report['X3']={'independent_cell_checks':count,'section_generators':len(section),'puncture_cycles_killed':len(star_images),'counit':'Every vertex goes to 1.','section_coalgebra_hostile_coefficient':[1,0],'homology_guard':'H0..2 isomorphisms and H3 kernel80 use the inherited integral homology basis; the new exact maps do not prove quasi-isomorphism.'}

# Complete degree-two fibres, independently enumerate all possible coefficients.
fibre=[]
for row in read(B/'degree2-minimizer-fibres-v1.json')['rows']:
    f=dec(row['input']);R=Q(row['radius']);supports=sorted(f);choices=[]
    for i in supports:
        choices.append(list(range(ceil(f[i]-R),floor(f[i]+R)+1)))
    target=delta(2,f);got=[]
    for vals in product(*choices):
        J=clean(dict(zip(supports,vals)))
        if delta(2,J)==target:got.append(J)
    expected=[dec(z) for z in row['all_minimizers']]
    assert {tuple(sorted(x.items())) for x in got}=={tuple(sorted(x.items())) for x in expected}
    fibre.append(dict(edge=row.get('edge'),radius=str(R),minimizers=len(got),next_coboundary_nonzero=bool(target)))
report['degree2_fibres']=fibre

# Fourth component: reconstruct total tensor incidence and independent formula S.
four=module(B/'cubical_fourary_v1.py','four382')
def flat(z):return {(tuple(x for c in cs for x in c[0]),tuple(4*j+i for j,c in enumerate(cs) for i in c[1])):Q(v) for cs,v in z.items()}
def infinite_bd(z):
    terms=[]
    for (v,I),c in z.items():
        for j,a in enumerate(I):
            J=I[:j]+I[j+1:];w=list(v);w[a]+=1;terms.extend([({(tuple(w),J):c},(-1)**j),({(v,J):c},-(-1)**j)])
    return add(*terms)
def source_bd(c):
    v,I=c;z=[]
    for j,a in enumerate(I):
        J=I[:j]+I[j+1:];w=list(v);w[a]+=1;z.extend([((tuple(w),J),(-1)**j),((v,J),-(-1)**j)])
    return z
patterns=[]
for m in range(1,4):
    for k in range(3):
        for I in combinations(range(4),k):
            c=((0,0,0,0),I);S=flat(four.S(c,m));R=flat(four.R(c,m))
            assert add((infinite_bd(R),1),*[(flat(four.R(f,m)),a) for f,a in source_bd(c)])==S
            assert add((infinite_bd(S),1),*[(flat(four.S(f,m)),-a) for f,a in source_bd(c)])=={}
            shift=(-3,6,0,3);t=(shift,I);Rt=flat(four.R(t,m));assert Rt=={(tuple(x+m*shift[j%4] for j,x in enumerate(v)),J):a for (v,J),a in R.items()}
            patterns.append([m,list(I),len(S),len(R)])
c=((0,0,0,0),(0,1));bad=four.S(c,3)
for (l,r),v in four.diagonal(c).items():
    if len(l[1])%2:
        for aa,w in four.H(l,3).items():
            for bb,z in four.H(r,3).items():bad=add((bad,1),({aa+bb:2*v*w*z},1))
assert bad!=four.S(c,3)
report['fourary']={'independent_total_boundary_patterns':patterns,'translated_patterns':33,'wrong_HH_sign_changes_defect':True,'written_general_guard':'The Koszul sign is necessary. Character output is m times the sum of four input characters modulo 2. No full A-infinity structure or arbitrary output character.'}

# Exterior matrix reconstruction from word inversion signs.
ext=module(B/'exterior_two_relation_v1.py','ext382');ex=[]
def wedge(a,b):
    u=[i for i in range(3) if a>>i&1];v=[i for i in range(3) if b>>i&1]
    if set(u)&set(v):return 0,0
    return a|b,(-1)**sum(i>j for i in u for j in v)
for n,a,b in [(2,2,3),(3,6,10),(3,29,30),(2,30,30),(3,1,1)]:
    d=dict(schema='ExteriorTwoRelationInput-v1',rank=n,a=a,b=b);o=ext.execute(d);size=2**n;P=matrix(ZZ,size,2*size);K=matrix(ZZ,2*size,3*size);g=gcd(a,b)
    for j in range(size):
        for comp,(letter,c) in enumerate([(1,a),(2,b)]):
            w,s=wedge(j,letter)
            if s:P[w,comp*size+j]=c*s
        for gen,terms in enumerate([[(0,1,1)],[(1,2,1)],[(0,2,b//g),(1,1,a//g)]]):
            for comp,letter,c in terms:
                w,s=wedge(j,letter)
                if s:K[comp*size+w,gen*size+j]+=c*s
    assert P==matrix(ZZ,o['presentation']) and K==matrix(ZZ,o['syzygy_matrix']) and P*K==0
    assert K.column_module()==P.right_kernel() # integral modules, not merely rational ranks
    ex.append(dict(rank=n,a=a,b=b,kernel_rank=int(K.rank()),presentation_smith=list(map(int,P.elementary_divisors()))))
report['exterior']=ex

# Contact lifts derived independently as coordinate polynomials.
from sage.all import PolynomialRing
PR=PolynomialRing(QQ,'a,b,c');a,b,c=PR.gens()
L=(a,2*a+b,c+a*a);U=(a+2*b,b,c+b*b)
theta=vector(PR,[0,-a,1])
for f in [L,U]:
    J=matrix(PR,[[z.derivative(x) for x in (a,b,c)] for z in f]);assert vector(PR,[0,-f[0],1])*J==theta
def hmul(x,y):return (x[0]+y[0],x[1]+y[1],x[2]+y[2]+x[0]*y[1])
def hi(x):return(-x[0],-x[1],-x[2]+x[0]*x[1])
X=(1,0,0);Y=(0,1,0)
assert hmul(hmul(Y,X),Y)==(1,2,1) and hmul(hmul(X,Y),X)==(2,1,1)
assert hmul(hmul(hmul(X,Y),hi(X)),hi(Y))==(0,0,1)
report['contact']={'theta_preserved_by_actual_polynomials':True,'commutator_period':1,'original_c_t1_image':'identity under the stated quotient, not the target central generator','cellular_argument':'A based graph path map times id on T3 maps cells of total dimension at most 3 into the same skeleton; inverse Nielsen maps give homotopy inverse graph maps.','metric_guard':'Gamma comparison uses the pulled full tensor. Determinant1 and contact equality do not imply fixed diagonal metric or heat intertwining.'}

# Fresh non-diagonal rational apartment cases and true relative matrices.
building=module(B/'sl3_q2_building_v1.py','build382');bc=[];G=matrix(QQ,[[QQ(1)/2,0,0],[0,1,0],[0,0,1]])
for k in range(1,8):
    BF=matrix(QQ,[[1,QQ(k)/2,0],[0,1,QQ(1)/(2**k)],[1,0,1]]);H=matrix(ZZ,[[1,2*k,0],[0,1,0],[0,0,1]])
    ks=[k-4,2,-1];ray=[1,-2,1];inp=dict(schema='SL3Q2BuildingInput-v1',frame=[[str(x) for x in r] for r in BF.rows()],weights=ks,subgroup_element=[[int(x) for x in r] for r in H.rows()],ray=ray)
    out=building.execute(inp);TF=matrix(QQ,out['target_frame']);assert TF==G*BF
    LF=BF*matrix.diagonal(QQ,[QQ(2)**x for x in ks]);assert matrix(QQ,out['target_lattice_frame'])==G*LF
    assert matrix(QQ,out['twisted_subgroup_element'])==G*H*G.inverse()
    assert (out['vertex_type_target']-out['vertex_type_source'])%3==2
    bc.append(dict(k=k,relative_valuations=out['relative_invariant_valuations']))
report['building']={'changed_frames':bc,'scope':'PGL3 Q2 building and extended GL3 determinant coordinate. The complex toric-stack framing p0, fan and stacky integral rays are not these apartments.'}

# Nygaard from fresh exact matrix algebra, arbitrary marked bases in valid bounds.
ny=module(N/'supersingular_nygaard_v1.py','ny382');A0=matrix(ZZ,[[0,-3],[1,0]]);ns=[]
for B0 in [matrix.identity(ZZ,2),matrix(ZZ,[[1,2],[0,1]]),matrix(ZZ,[[2,3],[1,2]]),matrix(ZZ,[[0,1],[1,0]])]:
    for r,s in product([1,2,4,8],[1,2,3,6,11,12]):
        inp=dict(schema='SupersingularEllipticNygaardInput-v1',curve='E3:y^2=x^3-x',coefficient_model='Z3-descended-marking',cut=r,iteration=s,basis=[[int(x) for x in row] for row in B0.rows()]);o=ny.solve(inp)
        A=B0.inverse()*A0*B0;T=-3**(r-1)*A;D=T**s;e=s*(r-1)+(s+1)//2;HH=3**e*D.inverse()
        assert A*A==-3*matrix.identity(ZZ,2) and A*(-A)==3*matrix.identity(ZZ,2)
        assert matrix(ZZ,o['cone_differential'])==D and D*HH==HH*D==3**e*matrix.identity(ZZ,2)
        smith=sorted(abs(int(x)) for x in matrix(ZZ,D).elementary_divisors());exps=[s*(r-1)+s//2,s*(r-1)+(s+1)//2]
        assert smith==[3**x for x in exps]
        for j in range(1,7):
            flag=T**j;mat=flag.inverse()*HH*flag;assert all(Q(str(x)).denominator==1 for x in mat.list())
        assert D*T==T**(s+1)
        ns.append([r,s,exps])
report['Nygaard']={'fresh_marked_cases':len(ns),'sample':ns[:6],'geometric_rank1_obstruction':'A Q3 eigenvalue would have valuation 1/2. For semilinear W(k) rank-one invariant space Fv=lambda v, valuations in F^2=-3 sigma^2 give 2v(lambda)=1, impossible in unramified W(k)[1/3].','infinite_limit':'T^2=-3^(2r-1)I gives uniform 3-adic contraction on compact test spaces. Inverse of 1-shift is the convergent forward sum. Target is constant, giving M[-1].','boundary':'After specialization in solid W; finite-perfect relative tensor only. Actual Ainf source-vanishing/exchange not supplied.'}

# Polynomial obstruction degree argument independently checks actual encoded word formula.
rec=read(B/'recorder-polynomial-obstruction-v1.json');rc=[]
for d in [1,2,3,4,8,12]:
    n=2
    while 2**(n-2)<=2*d:n+=1
    for length in [n,n+1]:
        states=list(range(2**length,2**(length+1),4));assert len(states)>2*d
        for st in states:
            digits=[(st>>j)&1 for j in range(length)];assert digits[:2]==[0,0] and st>>(length)==1
            nxt=digits[2:]+[0];encoded=2**len(nxt)+sum(x*2**j for j,x in enumerate(nxt))
            assert encoded==st//4+2**(length-2)
        rc.append([d,length,len(states)])
report['polynomial_recorder']={'changed_degree_certificates':rc,'proof':'For each fixed degree, two length families each have more than 2d roots. Their polynomial identities force P(x,4) translation-periodic, hence constant; then Q(s,1), Q(x,4), P(s,1) constant. k may be zero. No extra-register or piecewise obstruction.'}
affine={tuple((c+a*x+b*y)%2 for x,y in product(range(2),repeat=2)) for c,a,b in product(range(2),repeat=3)}
assert len(affine)==8 and (0,0,0,1) not in affine
assert all((x**3+x+1)%2==1 for x in range(20))
report['EML']={'affine_binary_functions':8,'xy_excluded':True,'inverse_guard':'f(0)=1<2<f(1)=3, so f^-1(2) is nonintegral; the original inverse signature has no induced integer mod2 semantics.','Lean_scope':'Only the finitearity F2 signature is formalized; integer reduction is a written structural induction.'}

# Literal source pins and exact quoted spans are verified separately from import validity.
sources=read(B/'source-reread-v1.json.gz');spans=0
for row in sources:
    for s in row['spans']:
        p=Path(s['path']);raw=p.read_bytes();assert hashlib.sha256(raw).hexdigest()==s['sha256']
        actual='\n'.join(raw.decode().splitlines()[s['start_line']-1:s['end_line']]);assert actual.strip()==s['text'].strip();spans+=1
report['source_pins']={'actions':len(sources),'exact_spans':spans,'mathematical_import_review':'See source-review-v1.json; span identity does not promote a theorem.'}
(OUT/'independent-checks-v1.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
print('PASS independent reconstruction',len(patterns),'fourary patterns',len(ns),'Nygaard cases')
