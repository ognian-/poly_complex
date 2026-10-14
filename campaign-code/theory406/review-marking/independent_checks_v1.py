"""Independent exact/ball checks of changed Theory406 marking mathematics.

Consumes frozen receipts; never runs root writers or the full transport.
The binary residue functional is rebuilt by a linear nullspace calculation.
"""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json

D=Path(__file__).parent
ROOT=Path('campaign-code/theory406/root/marking')
def read(p): return json.loads(Path(p).read_text())
def pin(p):
    raw=Path(p).read_bytes()
    return dict(path=str(p),bytes=len(raw),sha256=sha256(raw).hexdigest())
checks={}
res=read(ROOT/'actual-conic-residue-v1.json')
orbit=read(ROOT/'actual-conic-orbit-v2.json')
sym=read('campaign-code/theory405/root/marking/original-symmetry-lattice-v1.json')
models=read('campaign-code/theory401/geometry/section-short-fields-v1.json')
ordered=read('campaign-code/theory402/geometry/k3-ordered-output-v1.json')
W=PolynomialRing(QQ,'w');w=W.gen()
R=PolynomialRing(QQ,names=('t','z'));t,z=R.gens()
P=t*z*(t*t-z*z)*(t*t-4*z*z)
mons=[t**j*z**(8-j)for j in range(9)]
relations=[q*t**j*z**(3-j)for q in [P.derivative(t),P.derivative(z)]for j in range(4)]
rels=matrix(QQ,[[q.monomial_coefficient(m)for m in mons]for q in relations])
null=rels.right_kernel().basis_matrix();assert null.nrows()==1
hb=P.derivative(t,2)*P.derivative(z,2)-P.derivative(t,z)**2
hv=vector(QQ,[hb.monomial_coefficient(m)for m in mons])
weights=null[0]/(null[0]*hv)
assert rels*weights==0 and hv*weights==1
checks['binary_Jacobian_independent_linear_functional']=dict(relation_rank=rels.rank(),weights=list(map(str,weights)),socle_dimension=1)

# Universal identities in each degree16 field: c is arbitrary subject to c³=g².
universal=[]
for modelid in [0,1]:
    m=models[modelid];F=NumberField(W(m['g_polynomial']),'g');g=F.gen()
    Q=PolynomialRing(F,names=('t','z'));tt,zz=Q.gens()
    v={k:W(rule['g_polynomial'])(g)for k,rule in m['coordinates'].items()}
    assert all(rule['c_power']==(1 if k in ['a','b'] else 0)for k,rule in m['coordinates'].items())
    Abar=v['a']*tt**2+v['b']*tt*zz+zz**2
    BB=v['d']*tt**3+v['e']*tt**2*zz+v['f']*tt*zz**2+g*zz**3
    assert BB**2-g**2*Abar**3==tt*zz*(tt*tt-zz*zz)*(tt*tt-4*zz*zz)
    delta=v['b']**2-4*v['a'];assert delta!=0 and g!=0
    assert W(m['g_polynomial']).gcd(W(m['g_polynomial']).derivative())==1
    universal.append(dict(model=modelid,containment_mod_c3_minus_g2=True,smooth_ternary_conic=True,all_16_g_embeddings=True,all_three_c_roots=True))
checks['universal_model_identities']=universal
assert P(2*z,t)==8*P and P(-t,z)==-P
checks['homogeneous_automorphism_identities']=True

# Actual seed exact coefficient arithmetic, independent functional evaluation.
s=ordered['ordered_sections'][3];F=NumberField(W(s['g_minpoly']),'g');g=F.gen()
CP=PolynomialRing(F,'c');cf=CP(s['selected_c_factor']);assert cf.degree()==1
c=-cf[0]/cf[1];assert c**3==g*g
v={k:W(rule['g_polynomial'])(g)*c**rule['c_power']for k,rule in models[s['model']]['coordinates'].items()}
Q=PolynomialRing(F,names=('t','u','z','y'));tt,u,zz,y=Q.gens()
A=v['a']*tt**2+v['b']*tt*zz+c*zz**2
BB=v['d']*tt**3+v['e']*tt**2*zz+v['f']*tt*zz**2+g*zz**3
PP=tt*zz*(tt*tt-zz*zz)*(tt*tt-4*zz*zz)
FF=y**6+u**6-PP
HH=[y**3-BB,y**3+BB,u**2+A,u**4-A*u**2+A**2]
assert HH[0]*HH[1]+HH[2]*HH[3]==FF
ww=BB.derivative(tt)*A.derivative(zz)-BB.derivative(zz)*A.derivative(tt)
jd=matrix(Q,[[h.derivative(q)for q in Q.gens()]for h in HH]).det()
assert jd==36*y**2*u*(u**2-A)*ww
assert matrix(Q,[[FF.derivative(q,r)for r in Q.gens()]for q in Q.gens()]).det()==900*u**4*y**4*(PP.derivative(tt,2)*PP.derivative(zz,2)-PP.derivative(tt,zz)**2)
period_values={}
for b in [1,3]:
    period_values[b]=[]
    for a in range(4):
        numerator=(1 if b==1 else -A)*tt**a*zz**(6-a-b)*ww
        val=25*sum(weights[j]*numerator.monomial_coefficient(tt**j*zz**(8-j))for j in range(9))
        old=next(q for q in res['conic_periods']if q['a']==a and q['b']==b)
        assert val==F(old['period_over_2pi_i'])
        period_values[b].append(val)
assert BB**2-(-A)**3!=PP
checks['seed_residue_eight_independent_functionals']=True
checks['source_normalization']=dict(n=2,d=6,source_factor=5**4,cover_degree=3,pullback_factor='3y²',jacobian_to_Hessian_scalar='3/25',final_scalar=25)

# Exact affine identities rebuilt using an extended Euclidean inverse.
X=PolynomialRing(QQ,'x');x=X.gen();f=prod(x-j for j in range(5))
_,inverse,_=f.derivative().xgcd(f)
reducers={}
for b in [1,3]:
    alpha=QQ(b-2)/6;rows=[]
    for a in range(4):
        q=(x-2)**a;r=(q*inverse/alpha)%f
        p=(q-alpha*r*f.derivative())//f-r.derivative()
        assert q==(p+r.derivative())*f+alpha*r*f.derivative()
        rows.append([alpha*p[j]/2 for j in range(4)])
    reducers[b]=matrix(QQ,rows)
    assert reducers[b]==matrix(QQ,res['residue_to_character_matrices'][str(b)])
checks['eight_affine_reductions_xgcd']=True

# Rebuild all character connection rows at changed exact rational path times.
con=read(ROOT/'original-character-connections-v1.json')
CY=CyclotomicField(5);zeta=CY.gen();TP=PolynomialRing(CY,'tau');tau=TP.gen();RF=TP.fraction_field()
XX=PolynomialRing(RF,'x');xx=XX.gen();roots=[(1-tau)*j+tau*zeta**j for j in range(5)]
fun=prod(xx-a for a in roots);fun_t=XX([q.derivative()for q in fun.list()])
connection_degrees=[]
for b in [1,3]:
    alpha=QQ(b-2)/6;cr=next(q for q in con['characters']if q['b']==b)
    AM=matrix(RF,[[sage_eval(q,locals={'tau':RF(tau),'zeta5':zeta})for q in row]for row in cr['matrix']])
    connection_degrees.append(dict(b=b,max_numerator=max(q.numerator().degree()for q in AM.list()),max_denominator=max(q.denominator().degree()for q in AM.list())))
    XC=PolynomialRing(CY,'x');xc=XC.gen()
    for tau0 in [QQ(1)/7,QQ(2)/3,QQ(7)/8]:
        ft=XC([q(tau0)for q in fun.list()]);dft=XC([q(tau0)for q in fun_t.list()]);_,inv,_=ft.derivative().xgcd(ft)
        for j in range(4):
            r=(xc**j*dft*inv)%ft
            numer=alpha*(xc**j*dft-r*ft.derivative())-r.derivative()*ft
            p,rem=numer.quo_rem(ft);assert rem==0 and p.degree()<=3
            assert [p[k]for k in range(4)]==[q(tau0)for q in AM.row(j)]
checks['changed_exact_connection_specializations']=dict(times=['1/7','2/3','7/8'],identities=24,degrees=connection_degrees)

# Parse frozen enclosures outward; independently rebuild endpoint and solve.
C=ComplexBallField(1024);B=RealBallField(1024);ii=C.gen(0)
def parse(s):
    if ' + ' in s:
        re,im=s.rsplit(' + ',1);assert im.endswith('*I')
        return C(B(re))+ii*C(B(im[:-2]))
    return C(B(s))
def beta3(a,b,c): return B(a).gamma()*B(b).gamma()*B(c).gamma()/B(a+b+c).gamma()
ga=min(q for q in W(s['g_minpoly']).roots(AA,multiplicities=False)if q>0)
emb=F.hom([C(ga)],C,check=False)
anti=matrix(ZZ,sym['anti_basis_original20']);anti16=matrix(ZZ,sym['anti_basis_original16']);G=matrix(ZZ,sym['anti_Gram'])
P0={};targets={}
for b in [1,3]:
    tr=read(ROOT/f'original-character-b{b}-transport-v2.json')
    U=matrix(C,[[parse(q)for q in row]for row in tr['matrix']]);assert not U.det().contains_zero()
    z5=(2*C.pi()*ii/5).exp();z6=(2*C.pi()*ii/6).exp()
    phase=ii*(-C.pi()*ii*QQ(b+1)/6).exp()
    endpoint=matrix(C,4,20,lambda j,k: phase*beta3(QQ(j+1)/5,QQ(b+1)/6,QQ(1)/2)/30*z5**((j+1)*(k//5))*(z5**(j+1)-1)*z6**((b+1)*(k%5))*(z6**(b+1)-1)*(-2))
    P0[b]=matrix(C,reducers[b])*U*endpoint*anti.transpose()
    targets[b]=vector(C,[2*C.pi()*ii*emb(q)for q in period_values[b]])
    q=QQ(b+1)/6
    beta_ratio=B(q).gamma()*B(-QQ(1)/2).gamma()/B(q-QQ(1)/2).gamma()/(B(q).gamma()*B(QQ(1)/2).gamma()/B(q+QQ(1)/2).gamma())
    assert (beta_ratio-C(-2*QQ(b-2)/6)).contains_zero()
M=matrix(B,8,8,lambda i,j:P0[1][i%4,j].real()if i<4 else P0[1][i%4,j].imag())
rhs=vector(B,[q.real()for q in targets[1]]+[q.imag()for q in targets[1]])
assert not M.det().contains_zero()
coords=M.inverse()*rhs
def integer_enclosure(xs):
    vals=[]
    for q in xs:
        lo=ceil(q.lower());hi=floor(q.upper());assert lo==hi;vals.append(ZZ(lo))
    return vector(ZZ,vals)
vec=integer_enclosure(coords);assert list(vec)==[0,0,-1,0,-1,0,0,0]
assert vec*G*vec==-4
assert all(q.contains_zero()for b in [1,3]for q in P0[b]*vec-targets[b])
checks['independent_period_coordinate_solution']=dict(coordinates=list(map(int,vec)),norm=int(vec*G*vec),determinant=str(M.det()),both_character_controls=True)
hostiles=[]
for scale,label in [(QQ(3),'omit_degree3_trace'),(QQ(1)/3,'divide_trace_twice'),(QQ(1)/625,'omit_source625')]:
    try:
        vbad=integer_enclosure(coords*scale)
        rejected=vbad*G*vbad!=-4
        reason='wrong exact geometric norm'
    except AssertionError:
        rejected=True;reason='no integer in at least one certified coordinate interval'
    assert rejected;hostiles.append(dict(change=label,rejected=True,reason=reason))
assert integer_enclosure(-coords)==-vec
assert any(not q.contains_zero()for q in P0[1]*(-vec)-targets[1])
hostiles.append(dict(change='reverse_conic_sheet',result='negative coordinate vector, old fixed-sheet target rejected'))
checks['changed_normalization_hostiles']=hostiles

# Orbit rank/index are independently exact; integrality is the geometric input,
# not inferred merely because enclosures have isolated integer candidates.
VV=matrix(ZZ,[r['anti_coordinates']for r in orbit['cycles']])
assert VV.nrows()==96 and len(set(tuple(v)for v in VV.rows()))==96
assert VV.rank()==8 and list(VV.smith_form()[0].diagonal())==[1]*8
assert all(v*G*v==-4 for v in VV.rows())
assert all(list(v*anti16)==r['original16']for v,r in zip(VV.rows(),orbit['cycles']))
assert all(integer_enclosure(vector(B,[B(q)for q in r['period_coordinate_intervals']]))==v for v,r in zip(VV.rows(),orbit['cycles']))
checks['orbit_exact_coordinates']=dict(distinct_classes=96,rank=8,Smith=[1]*8,span_index=1,norms=-4,all_saved_intervals_isolate_claimed_integers=True)

out=dict(schema='Theory406IndependentMarkingChecks-v1',automatic_promotions=0,status='PASS',checks=checks,
          limits=['No full transport replay: exact specialized systems, algorithmic Cauchy proof, endpoint and frozen transport consumers reviewed.',
                  'Orbit period entries are frozen certificates; universal exact conic identities and all integral coordinates/Smith controls reconstructed.',
                  'Existence in the integral anti lattice follows from geometric conics and inherited compact-pair inclusion, not numerical residual containment.',
                  'No native composition, general algebraicity, old eight Hensel joint comparison, historical unspecified orientation, full134 gluing or family theorem.'],
          input_freeze=pin(D/'input-freeze-v1.json'),verifier=pin(Path(__file__)))
(D/'independent-checks-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
print('PASS independent exact residue, model identities, changed connections, period isolation, hostile scales,96-class integral span',flush=True)
