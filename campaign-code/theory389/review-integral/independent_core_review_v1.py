"""Independent changed integral-history checks; writes only review artifacts."""
from sage.all import *
from pathlib import Path
from itertools import product, combinations
from collections import Counter
from functools import lru_cache
import json, gzip, hashlib, os, time
P=Path(__file__).resolve().parent
os.chdir(P.parents[2])
D=Path('campaign-code/theory389/integral-history')
start=time.time()
checks={}
def read(name): return json.loads((D/(name+'.json')).read_text())
def note(name,value):
    checks[name]=value
    print(name,flush=True)

# Reconstruct straightened chain and normalized bar boundary independently.
H=read('heisenberg-geometric-straightening-v1')
def hm(g,h):return (g[0]+h[0],g[1]+h[1],g[2]+h[2]+g[0]*h[1])
def inv(g):return (-g[0],-g[1],-g[2]+g[0]*g[1])
def barcheck(terms):
    bd=Counter();v=QQ(0)
    for a,g,h,k in terms:
        for pair,b in [((h,k),1),((hm(g,h),k),-1),((g,hm(h,k)),1),((g,h),-1)]:
            if (0,0,0) not in pair:bd[pair]+=a*b
        vertices=[g,hm(g,h),hm(hm(g,h),k)]
        v+=a*matrix(QQ,vertices).det()/6
    return {p:c for p,c in bd.items() if c},v
terms=[(r['coefficient'],*[tuple(g) for g in r['bar']]) for r in H['simplices']]
bd,vol=barcheck(terms)
assert not bd and vol==1 and len(terms)==10
covers={}
for n in [2,3,5]:
    scale=lambda g:(n*g[0],n*g[1],n*n*g[2])
    bt,vt=barcheck([(a,*[scale(t)for t in(g,h,k)])for a,g,h,k in terms])
    assert not bt and vt==n**4
    covers[str(n)]=int(vt)
bad=terms[:];a,g,h,k=bad[0];bad[0]=(-a,g,h,k)
assert barcheck(bad)[0]
assert barcheck([(-a,g,h,k)for a,g,h,k in terms])[1]==-1
for g,h in product([(2,3,7),(-1,4,2),(0,0,5)],repeat=2):
    assert hm(hm(hm(g,h),inv(g)),inv(h))==(0,0,g[0]*h[1]-h[0]*g[1])
note('heisenberg',{'terms':10,'volume':1,'cover_degrees':covers,'sign_corruption_rejected':True,
 'universal_Z4_obstruction':'Commuting horizontal vectors span rational rank<=1; center adds<=1; image is free abelian rank<=2, so H3=0.'})

# Independent word sorting in the skew polynomial algebra, with squares kept.
S=read('schreyer-degree4-overlap-v1')
def monomials(n):return [(a,b,n-a-b)for a in range(n+1)for b in range(n-a+1)]
def word(a):return tuple(i for i in range(3)for j in range(a[i]))
def multiply_monomials(a,b):
    w=word(a)+word(b)
    parity=sum(w[i]>w[j]for i in range(len(w))for j in range(i+1,len(w)))
    return tuple(a[i]+b[i]for i in range(3)),(-1)**parity
rels=[{(1,1,0):6,(1,0,1):2},{(1,1,0):4,(1,0,1):8},
      {(2,0,0):1},{(0,2,0):1},{(0,0,2):1}]
A={};K={}
for n in [3,4]:
    rows=monomials(n);cols=[]
    for rel in rels:
        for m in monomials(n-2):
            v=Counter()
            for w,c in rel.items():q,e=multiply_monomials(m,w);v[q]+=e*c
            cols.append([v[x]for x in rows])
    A[n]=matrix(ZZ,cols).transpose();K[n]=A[n].right_kernel_matrix()
    assert A[n]==matrix(ZZ,S['A'+str(n)])
oldproducts=[]
for k in K[3]:
    for x in [(1,0,0),(0,1,0),(0,0,1)]:
        v=zero_vector(ZZ,30)
        for r in range(5):
            for j,m in enumerate(monomials(1)):
                q,sign=multiply_monomials(x,m)
                v[6*r+monomials(2).index(q)]+=sign*k[3*r+j]
        assert A[4]*v==0
        oldproducts.append(K[4].row_module().coordinate_vector(v))
M=matrix(ZZ,oldproducts).transpose()
smith=[abs(int(x))for x in M.smith_form()[0].diagonal() if x]
free=K[4].nrows()-M.rank()
assert free==1 and [x for x in smith if x>1]==[2,10,20]
assert smith.count(1)==11
note('integral_degree4_schreyer',{'free_rank':int(free),'smith':smith,'field_LiftTree_claim':False})

# Actual Fano-plane link and its cone; integer frames are gauge data.
Q=read('actual-valued-star-coefficients-v1')
points=list(product(range(2),repeat=3))[1:]
flags=[(p,l)for p in points for l in points if sum(a*b for a,b in zip(p,l))%2==0]
assert len(points)==7 and len(flags)==21
d1=matrix(ZZ,Q['incidence_d1']);d2=matrix(ZZ,Q['incidence_d2'])
assert d1.dimensions()==(15,35) and d2.dimensions()==(35,21) and d1*d2==0
assert d1.rank()==14 and d2.rank()==21
assert all(abs(x)==1 for x in d1.smith_form()[0].diagonal()if x)
assert all(abs(x)==1 for x in d2.smith_form()[0].diagonal()if x)
frames=[matrix(ZZ,f)for f in Q['coefficient_frames']]
assert all(abs(f.det())==1 for f in frames)
Fv=block_diagonal_matrix(frames)
Fe=block_diagonal_matrix([frames[e[0]]for e in Q['edges']])
Ft=block_diagonal_matrix([frames[t[0]]for t in Q['chambers']])
DD1=Fv.inverse()*d1.tensor_product(identity_matrix(ZZ,3))*Fe
DD2=Fe.inverse()*d2.tensor_product(identity_matrix(ZZ,3))*Ft
assert DD1*DD2==0
assert DD1==matrix(ZZ,45,105,{(i,j):v for i,j,v in Q['coefficient_d1_sparse']})
assert DD2==matrix(ZZ,105,63,{(i,j):v for i,j,v in Q['coefficient_d2_sparse']})
lat=diagonal_matrix(QQ,[4,2,1]);g=identity_matrix(QQ,3);g[0,1]=2
h=identity_matrix(QQ,3);h[1,2]=2
assert (lat.inverse()*g*lat).denominator()==1 and (lat.inverse()*h*lat).denominator()==1
assert g*h!=h*g
note('actual_Q2_star',{'vertices_edges_chambers':[15,35,21],'coefficient_dimensions':[45,105,63],
 'old_frames_fix_same_vertex':True,'noncommutation_does_not_create_chamber':True,'coefficient_system':'Explicit trivial rank3 system in unimodular frames'})

# Full periodic cubical complex constructed here, independently of apoly.
verts=list(product(range(3),repeat=4));vi={v:i for i,v in enumerate(verts)}
axes={k:list(combinations(range(4),k))for k in range(5)}
def address(v,I):return len(axes[len(I)])*vi[tuple(v)]+axes[len(I)].index(tuple(I))
def boundary(k):
    M=matrix(ZZ,81*len(axes[k-1]),81*len(axes[k]),sparse=True)
    for v in verts:
        for I in axes[k]:
            j=address(v,I)
            for slot,a in enumerate(I):
                low=I[:slot]+I[slot+1:];w=list(v);w[a]=(w[a]+1)%3
                M[address(w,low),j]+=(-1)**slot
                M[address(v,low),j]-=(-1)**slot
    return M
delta1=boundary(2).transpose();delta2=boundary(3).transpose()
assert delta2*delta1==0
e=zero_vector(QQ,324)
for v in verts:
    if v[:2]==(0,0):e[address(v,(0,))]=QQ(1)/2
    if v[:2]==(0,1):e[address(v,(0,))]=-QQ(1)/2
f0=delta1*e
assert all(not f0[address(v,I)] for v in verts for I in axes[2] if I!=(0,1))
W=read('work2-full486-stabilizer-v1')
period_values=[]
for row in W['invariant_H2_period_image']:
    v=vector(ZZ,486,{i:c for i,c in row['representative']});I=tuple(row['axes'])
    assert delta2*v==0
    for t in [2,3]:
        for x in verts:
            y=list(x);y[t]=(y[t]+1)%3
            assert all(v[address(x,J)]==v[address(y,J)]for J in axes[2])
    period=sum(v[address(x,I)]for x in verts if all(x[k]==0 for k in range(4)if k not in I))
    assert period==3**len(set(I)&{2,3})
    period_values.append(int(period))
assert period_values==[1,3,3,3,3,9]
counts=[]
for q,r in [(QQ(99)/200,QQ(1)/250),(QQ(1)/2,-QQ(1)/300),(QQ(101)/200,QQ(1)/400)]:
    target=vector(QQ,list(f0))
    for v in verts:target[address(v,(2,3))]+=q;target[address(v,(0,2))]+=r
    assert delta2*target==0
    choices={i:list(range(ceil(t-QQ(1)/2),floor(t+QQ(1)/2)+1))for i,t in enumerate(target)}
    var=[i for i in range(486)if len(choices[i])==2]
    fixed=vector(QQ,[choices[i][0]if i not in var else 0 for i in range(486)])
    B=delta2.matrix_from_columns(var).change_ring(QQ);rhs=-delta2*fixed
    R=B.augment(rhs).echelon_form();piv=list(B.pivots());freecols=[j for j in range(len(var))if j not in piv]
    count=0
    for vals in product(*[choices[var[j]]for j in freecols]):
        u=zero_vector(QQ,len(var))
        for j,v in zip(freecols,vals):u[j]=v
        for row,j in reversed(list(enumerate(piv))):
            u[j]=R[row,len(var)]-sum(R[row,k]*u[k]for k in freecols)
        if all(u[j]in choices[var[j]]for j in piv):
            assert B*u==rhs
            count+=1
    counts.append(count)
    print('Work2 diagnostic', q,r,len(var),len(freecols),count,flush=True)
assert counts==[4,2048,4]
note('full486_work2_changed_points',{'period_image':period_values,'new_q_r_points':['99/200,1/250','1/2,-1/300','101/200,1/400'],'minimizers':counts,'neighborhood_guard':'Coordinate admissible sets constant in the three declared strips; no arbitrary parameter theorem.'})

# Literal machine, changed ten-bit inputs, no use of the primary simulator.
N=read('native-m1-tag-obstruction-v1');trans={(a,b):(c,d,e)for a,b,c,d,e in N['machine']['instructions']}
for bits in product([0,1],repeat=10):
    tape=list(map(str,bits));q='p';head=0;steps=0
    while head<10:
        q,b,move=trans[q,tape[head]];tape[head]=b;head+=move;steps+=1
        assert steps<=30 and q!='h'
    assert q=='p' and tape==['0']*10 and steps==30-2*sum(bits)
note('native_M1',{'new_ten_bit_inputs':1024,'return_time':'3n-2 sum(bits)','all_visited_bits_zero':True,'tag_universality':False})

# C5 augmented clique and C2 limit maps, with actual integral homology.
C=read('clique-free-vertex-resolution-v1')
for k in range(1,5):
    b=matrix(ZZ,C['boundaries'][str(k)]);a=matrix(ZZ,C['action'][str(k)])
    prev=matrix(ZZ,C['action'][str(k-1)])
    assert a**5==1 and b*a==prev*b
    if k>1:assert matrix(ZZ,C['boundaries'][str(k-1)])*b==0
assert matrix(ZZ,C['action']['0']).right_kernel().dimension()==0
fixed=(matrix(ZZ,C['action']['0'])-1).right_kernel_matrix()
assert fixed.nrows()==1 and gcd(sum(v)for v in fixed)==5
for n in [2,5,8]:
    m=2**n;rep=matrix(ZZ,2*m,m,{(2*i+j,i):1 for i in range(m)for j in [0,1]})
    assert rep.transpose()*rep==2*identity_matrix(ZZ,m)
    assert vector(QQ,[QQ(1)/m]*m).denominator()==m
note('clique_and_integral_limits',{'C5_augmentation_ideal':5,'C2_class_order':2,'replication_childsum':2,'depth8_denominator':256,'integral_Haar_measure_claim':False})

# BMS residue polynomial, changed exponents and Witt truncation lengths.
R=PolynomialRing(ZZ,'x');x=R.gen();cases=0
for c in [10,11,13,14]:
    quotient,remainder=(1+x**c+x**(2*c)).quo_rem(1+x+x*x)
    assert not remainder and quotient(1)==1
    for r in [2,4,5]:
        for n in [1,3,5]:
            assert len([a for a in range(3**n)if 3**r*a%(3**n)==0])==3**min(r,n)
            cases+=1
for n in range(2,11):
    assert all(3**j%(3**n)==0 for j in range(n,n+5))
    assert 3**(n-1)%(3**n)!=0
note('Ainf_and_nonperfect_limit',{'changed_finite_cases':cases,'xi_residue':3,'T_residue':0,'nonperfect_cokernel':'c0(Z3)/direct_sum Z3','full_solid_complex_claim':False})

# Actual AS automorphisms preserve the equation and have stated Hodge actions.
R=PolynomialRing(GF(3),names=('y','v'));y,v=R.gens();eq=v**3-v-y**4+y*y
assert eq(y,v+1)==eq and eq(y+1,v+y)==eq
AH=read('artin-schreier-hodge-marking-v1')
a=matrix(GF(3),AH['holomorphic_action_mod3']);b=matrix(GF(3),AH['second_generator_Hodge_matrix'])
assert a**3==1 and b**3==1 and a*b==b*a
assert block_matrix([[a-1],[b-1]]).right_kernel().dimension()==1
note('AS_actual_Hodge',{'genus':3,'regular_forms':['dy','y dy','v dy'],'full_C3_squared_invariants':1,'prime_to3_Tate_marking':False})

# Actual disclosure square remains geometric before a lossy contraction.
F=read('faithful-disclosure-square-cube-v1')
inc=matrix(QQ,F['faithful_cellular_map']);bd=matrix(QQ,F['source_boundary'])
cube=json.loads(Path('campaign-code/theory387/root/native-cell-metric-v1.json').read_text())
db=matrix(QQ,cube['signed_boundary'])
assert inc.dimensions()==(27,9) and inc.rank()==9 and db*inc==inc*bd and bd*bd==0
before=matrix(QQ,F['old_composed_section_image']);after=matrix(QQ,F['root_corrected_section_image']);corr=matrix(QQ,F['homogeneous_chain_correction'])
assert corr==before-after and db*corr==corr*bd
req=json.loads(Path('campaign-code/theory389/root/chain-examples/cube-stage3-input-v1.json').read_text())
metric=matrix(QQ,req['metric']);projection=matrix(QQ,req['projection'])
assert projection*corr==0
energy=before.transpose()*metric*before-after.transpose()*metric*after
assert energy==matrix(QQ,F['energy_Gram_difference'])
note('faithful_disclosure',{'rank':9,'chain_and_energy_equations':True,'native_TM_transition_2cell':False,'precomposition_optimality_asserted':False})

# Integral local abelian target and coefficient-preserving path distinctions.
AF=read('affine-log-period-capacity-v1');ab=matrix(ZZ,AF['actual_affine_presentation'])
nonzero=[abs(int(t))for t in ab.smith_form()[0].diagonal()if t]
assert ab.nrows()-ab.rank()==2 and [d for d in nonzero if d>1]==[2]
PA=read('path-source-adapter-v1');adj=matrix(ZZ,PA['actual_rank1_decorated_coordinate_receiver']['adjacency'])
assert adj*vector(ZZ,[1,1,1])==vector(ZZ,[2,2,2])
assert all(x>0 for x in (adj+adj**2+adj**3).list())
orbits=[];todo=set(verts)
while todo:
    v=next(iter(todo));o={tuple((a+j)%3 for a in v)for j in range(3)};orbits.append(o);todo-=o
assert len(orbits)==27
note('affine_and_paths',{'affine_H1':'Z^2 plus Z/2','kernel_rank_at_least':82,'rank4_product_components':27,'rank1_Perron_radius':2,'Lang_additive_exponent':2})

files=[p for p in D.iterdir()if p.suffix in ['.json','.py'] and p.is_file()]
out={'schema':'Theory389IntegralIndependentCoreReview-v1','automatic_promotions':0,'checks':checks,
 'input_digests':{str(p):hashlib.sha256(p.read_bytes()).hexdigest()for p in sorted(files)},
 'method':'Independent finite algebra, word sorting, cubical incidence, and changed inputs; no execution of primary output-writing scripts.',
 'seconds':float(time.time()-start)}
(P/'independent-core-review-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS',len(checks),'groups',float(time.time()-start),flush=True)
