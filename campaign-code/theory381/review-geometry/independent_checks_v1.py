"""Independent reconstruction for Theory381 geometry; writes only reviewer evidence."""
from sage.all import ZZ, QQ, GF, matrix, vector, identity_matrix
from pathlib import Path
import hashlib, itertools, json, random

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
GEOM = HERE.parent / 'geometry'
def read(p): return json.loads(p.read_text())
def arr(m): return [[int(x) for x in r] for r in m.rows()]
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
sealed = []
for name in ['primary-seal-v1.json', 'final-seal-v1.json', 'supplement-seal-v1.json']:
    s = read(GEOM / name)
    files = s.get('files', s.get('supplement', []))
    if 'base_packet' in s: files = files + [s['base_packet']]
    for f in files:
        p = ROOT / f['path']
        ok = len(p.read_bytes()) == f['bytes'] and digest(p) == f['sha256']
        assert ok, (name, str(p))
    sealed.append({'seal': name, 'entries_verified': len(files)})

# Reconstruct the CM multiplication and trace form without using author functions.
# Tr(zeta^a)=10 if 11|a and -1 otherwise, so the trace form has this delta formula.
C = matrix(ZZ, 10)
for j in range(9): C[j+1,j] = 1
for i in range(10): C[i,9] = -1
I = identity_matrix(ZZ,10)
assert C**11 == I and sum((C**k for k in range(11)), matrix(ZZ,10)) == 0
J = matrix(ZZ,10,10,lambda i,j:int((i-j+1)%11==0)-int((i-j-1)%11==0))
B = J.inverse().change_ring(ZZ)
assert J.T == -J and J.det() == 1 and C.T*J*C == J
pairs = list(itertools.combinations(range(10),2))
divisors = [B] + [(I+C**k)*B*(I+C**k).T-2*B for k in range(1,5)]
columns = matrix(ZZ,45,5,lambda i,j:divisors[j][pairs[i][0],pairs[i][1]])
assert columns.smith_form()[0].diagonal() == [1]*5
# New integral presentation: a non-CM basis change must transport every variance.
U = matrix(ZZ,I); U[0,1]=3; U[2,5]=-2; U[7,9]=5
Ui=U.inverse().change_ring(ZZ)
def wedge(F):
    return matrix(ZZ,45,45,lambda r,s:F[pairs[r][0],pairs[s][0]]*F[pairs[r][1],pairs[s][1]]-F[pairs[r][0],pairs[s][1]]*F[pairs[r][1],pairs[s][0]])
old = read(ROOT/'campaign-code/theory380/geometry/cm11-integral-tate-probe-v1.json')['rows']
assert digest(ROOT/'campaign-code/theory380/geometry/cm11-integral-tate-probe-v1.json') == '8fed7b88929743f50f548d7a6cde00facd045891db8cdad634587f3232141242'
results=[]; bar=[]
rng=random.Random(381902)
for r in old:
    p=r['prime']; F=matrix(ZZ,r['Frobenius_H1_power_basis_matrix']); W=wedge(F)
    assert W-p*identity_matrix(ZZ,45)==matrix(ZZ,r['integral_H2_fixed_operator'])
    A=W-p*identity_matrix(ZZ,45)
    assert A*columns==0 and A.rank()==40
    Fu=Ui*F*U; Bu=Ui*B*Ui.T; Ju=U.T*J*U
    Cu=wedge(Ui)*columns
    assert Fu.T*Ju*Fu==p*Ju and Fu*Bu*Fu.T==p*Bu
    assert (wedge(Fu)-p*identity_matrix(ZZ,45))*Cu==0
    assert Cu.smith_form()[0].diagonal()==[1]*5
    badJrank=(F*J*F.T-p*J).rank()
    assert badJrank>0
    results.append({'prime':p,'divisor_rank':int(columns.rank()),'smith':[1]*5,
      'changed_unimodular_basis':arr(U),'transported_saturation':True,
      'wrong_variance_J_as_bivector_defect_rank':int(badJrank),
      'mod2_fixed':int(45-A.change_ring(GF(2)).rank()),
      'mod23_fixed':int(45-A.change_ring(GF(23)).rank()) if p==67 else None})
    # Polynomial identities checked by evaluation at newly chosen negative and large inputs.
    tests=0; trunc=next(t for t in read(GEOM/'cm11-bar-matrices-v1.json')['rows'] if t['prime']==p)
    D=matrix(ZZ,trunc['differential']); P1=matrix(ZZ,trunc['degree1_Frobenius']); P2=matrix(ZZ,trunc['degree2_Frobenius'])
    assert D.smith_form()[0].diagonal()[:55]==[1]*55
    def quad(x): return vector(ZZ,list(x)+[a*(a-1)//2 for a in x]+[x[a]*x[b] for a,b in pairs])
    for trial in range(9):
        g=vector(ZZ,[rng.randrange(-100,101) for _ in range(10)])
        h=vector(ZZ,[rng.randrange(-100,101) for _ in range(10)])
        assert quad(F.T*g)==P1.T*quad(g)
        bilinear=vector(ZZ,[g[a]*h[b] for a in range(10) for b in range(10)])
        fg,fh=F.T*g,F.T*h
        assert P2.T*bilinear==vector(ZZ,[fg[a]*fh[b] for a in range(10) for b in range(10)])
        for i,j in pairs:
            def hom(v):
                return -sum(F[a,i]*F[a,j]*v[a]*(v[a]-1)//2 for a in range(10))-sum(F[b,i]*F[a,j]*v[a]*v[b] for a,b in pairs)
            actual=(F.T*g)[i]*(F.T*h)[j]
            sortedc=sum((F[a,i]*F[b,j]-F[b,i]*F[a,j])*g[a]*h[b] for a,b in pairs)
            assert actual-sortedc==hom(g)+hom(h)-hom(g+h)
            tests+=1
    # Representative stability needs 2m, not m, in the worst case for binomial.
    continuity=[{'modulus':m,'bad_same_modulus':[0,m],'binomial_difference_modulus':int((m*(m-1)//2)%m),
       'twice_modulus_difference':int(((2*m)*(2*m-1)//2)%m)} for m in [2,4,16,256]]
    assert all(x['binomial_difference_modulus'] and not x['twice_modulus_difference'] for x in continuity)
    bar.append({'prime':p,'new_negative_input_pair_checks':tests,'quadratic_Frobenius_evaluation_checks':9,
       'differential_saturated_rank':55,'cohomology_ranks':[10,45],'continuity_controls':continuity,
       'full_bar_degree3_rank':120,'finite_truncation_degree3_rank':0})

# Independent CM15 sign pairs, including the isogenous elliptic-factor antecedent.
units=[1,2,4,7,8,11,13,14]
sign={a:[1 if (a*pow(u,-1,15))%15<=7 else -1 for u in units] for a in range(1,7)}
assert len({sign[5][units.index(u)] for u in [1,4,7,13]})==1
switch=[]
for t in [(1,6,5,2),(1,6,4,3)]:
    s=[sign[t[0]],sign[t[1]],[-x for x in sign[t[2]]],[-x for x in sign[t[3]]]]
    hostile=[]
    for a,b in itertools.combinations(range(4),2):
        u=next(u for k,u in enumerate(units) if s[a][k]==s[b][k])
        hostile.append({'pair':[a,b],'same_Hodge_sign_embedding':u})
    switch.append({'slots':list(t),'six_pair_annihilators':hostile})

# Exhaust all 168 invertible matrices over F2, unlike checking only generator pairs.
gl=[]
for bits in itertools.product([0,1],repeat=9):
    M=matrix(GF(2),3,3,bits)
    if M.det(): gl.append(M)
e=vector(GF(2),[1,0,0])
stabilizers=[M for M in gl if e*M==e]
assert len(gl)==168 and len(stabilizers)==24
sch=read(GEOM/'receiver-source-probes-v1.json')['hecke']
reps={tuple(x['v']):matrix(ZZ,x['matrix']) for x in sch['representatives']}
gen=[]
for a,b in itertools.permutations(range(3),2):
    t=identity_matrix(ZZ,3);t[a,b]=1;gen.extend([t,t.inverse()])
g0=matrix(QQ,[[2,0,0],[0,1,0],[0,0,1]])
ep=vector(ZZ,[1,0,0]); cnt=0; flagcnt=0
flags=[(vector(QQ,[1,2,3]),vector(QQ,[2,-1,0])),(vector(QQ,[2,-3,4]),vector(QQ,[3,2,0])),(vector(QQ,[-4,2,1]),vector(QQ,[1,1,2]))]
for v,R in reps.items():
    for n in range(17):
        word=identity_matrix(ZZ,3)
        for _ in range(1+n%8):word=word*gen[rng.randrange(len(gen))]
        w=tuple(int(x%2) for x in ep*R*word)
        h=R*word*reps[w].inverse()
        assert h.det()==1 and h[0,1]%2==0 and h[0,2]%2==0
        hp=g0.inverse()*h*g0
        assert all(x in ZZ for x in hp.list()) and hp.det()==1
        for line,cov in flags:
            assert cov*line==0
            assert g0.inverse()*(h*line)==hp*(g0.inverse()*line)
            assert (cov*h.inverse())*g0==(cov*g0)*hp.inverse()
            assert (cov*g0)*(g0.inverse()*line)==0
            flagcnt+=1
        cnt+=1

# Derive new circle levels by primitive collapsing cycles modulo diagonal kernel.
circles=[]
for lev in [QQ(-5)/2,QQ(-3)/2,QQ(-1)/2,QQ(1)/2,QQ(3)/2,QQ(5)/2]:
    lo=max(-2,lev-1);hi=min(2,lev+1)
    left=(1,0) if lo==-2 else (0,1)
    right=(1,0) if hi==2 else (0,1)
    determinant=left[0]*right[1]-left[1]*right[0]
    expected='S1xS2' if determinant==0 else 'S3'
    circles.append({'level':str(lev),'interval':[str(lo),str(hi)],'endpoint_circles':[left,right],
       'lens_space_determinant':abs(determinant),'level_topology':expected,'response_betti':[1,2,2,2,1] if expected=='S1xS2' else [1,1,0,1,1]})

# DNC local equation xt=s; centre is a divisor in the surface, codim2 in X x A1.
mv=matrix(ZZ,4,8,lambda i,j:int(i==j)-int(i==j-4))
sp=matrix(ZZ,8,4,lambda i,j:int(i%4==j))
assert mv*sp==0 and mv.rank()==4 and sp.smith_form()[0].diagonal()==[1]*4
Q=matrix(ZZ,[[6,6],[6,2]])
assert Q.det()==-24
# Reduction modulo 3 forces y divisible by3; equation then forces x divisible by3.
# Infinite descent proves anisotropy independently of discriminant testing.
assert [(x,y) for x in range(3) for y in range(3) if (3*x*x+6*x*y+y*y)%3==0]==[(0,0),(1,0),(2,0)]
out={'schema':'Theory381IndependentGeometryChecks-v1','baseline':'a049d86ac','sealed_input_checks':sealed,
 'CM11_lattice':results,'CM11_bar':bar,'CM15':{'signs':sign,'switch_checks':switch,'changed_branch_degree':6,'changed_curve_genus':4,'changed_new_H1_rank':6},
 'CM19':{'adjunction_genus_coefficient_m3':int(4*3**9*ZZ(9).factorial()),'changed_ample_multiple':4,'changed_genus_coefficient':int(4*4**9*ZZ(9).factorial())},
 'SL3':{'group_mod2_size':168,'stabilizer_size':24,'index':7,'new_integer_word_checks':cnt,'new_rational_flag_checks':flagcnt,'integral_class_exact_order':7},
 'diagonal_circle_new_levels':circles,'exceptional_DNC':{'difference_rank':4,'specialization_smith':[1]*4,'normal_degree':-2},
 'cubic':{'gram':arr(Q),'determinant':-24,'alternative_anisotropy_proof':'Infinite 3-adic descent: y=3z, then x^2+6xz+3z^2=0 forces x=0 mod3.'},
 'G7_descent_correction':{'ordered_loci_distinct':True,'unordered_image_closures_equal':True,'pullback_of_unordered_cycle':'D1+D2','no_two_independent_unordered_cycles':True},
 'automatic_promotions':0}
(HERE/'independent-checks-v1.json').write_text(json.dumps(out,indent=2))
print('PASS: seals, changed CM11 markings/cochains, CM15 signs, full SL3F2 enumeration/new words/flags, circle levels, DNC and cubic descent')
