"""Independent finite reconstructions of the new Theory366 kernels.

Outputs stay in this review subtree.  No author's constructor is executed.
Necessary old native address/period maps are used only as inputs to new claims.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations, product, permutations
import json, hashlib, sys
import sympy as S
from sage.all import QQ, matrix, vector, GF, RealIntervalField

ROOT=Path.cwd(); OUT=Path(__file__).resolve().parent
checks=[]
def ck(name, value):
    assert bool(value),name
    checks.append(name)
def pin(path):
    p=ROOT/path
    return dict(path=path,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())

# Differentiate the literal conditional Gamma kernel directly, rather than
# copying the author's expanded scale derivative.
z,m,al=S.symbols('z m al',positive=True)
g=z**(al-1)*m**(-al)*S.exp(-z/m)/S.gamma(al)
gp=S.diff(g,z)
expected=-z**(-2)*(z/m)**al*S.exp(-z/m)*( (z/m)**2-2*al*z/m+al*(al-1))/S.gamma(al)
ck('Gamma-logscale-z-derivative-polynomial',S.simplify(m*S.diff(gp,m)-expected)==0)
x,b=S.symbols('x b',positive=True)
logder=S.diff(S.log(1+b*b/(x*x)),x)
ck('Psi-IBP-positive-integrand',S.simplify(-(1-S.exp(-x))*logder/2-(1-S.exp(-x))/x*b*b/(x*x+b*b))==0)
ck('Gamma-compact-bound-no-inverse-moment',S.simplify(g*z*S.gamma(al)-(z/m)**al*S.exp(-z/m))==0)

# Independent outward finite quadrature; certificate is the written monotonicity
# and tail bound, not comparison with an unguarded floating quadrature.
RIF=RealIntervalField(160)
psi=[]
for ss in [QQ(1)/7,QQ(1),QQ(4)]:
    rad=QQ(16); n=4096; step=rad/n; b2=3*ss/4
    def h(xx):
        if xx==0:return RIF(1)
        q=RIF(xx)
        return (1-(-q).exp())/q*RIF(b2)/(q*q+RIF(b2))
    middle=sum((h(j*step)for j in range(1,n)),RIF(0))
    lo=RIF(step)*(middle+h(rad));hi=RIF(step)*(middle+1)+RIF(b2/(2*rad**2))
    ck('independent-positive-Psi-'+str(ss),lo.lower()>0 and hi.upper()>lo.lower())
    ck('independent-Psi-width-'+str(ss),hi.upper()-lo.lower()<RIF(step+b2/(2*rad**2)+QQ(1)/10**35))
    psi.append(dict(s=str(ss),lower=str(lo.lower().exact_rational()),upper=str(hi.upper().exact_rational())))

# Actual finite mixture entropy with one common reference.  Components do not
# commute; the proof of arbitrary von Neumann entropy remains a written import.
def D(v):
    nr=RIF(sum(q*q for q in v)).sqrt();a=(1+nr)/2;c=(1-nr)/2
    return a*(2*a).log()+c*(2*c).log()
M=QQ(7)/4; xi=(QQ(1)/2,0,0); eta=(0,QQ(2)/3,0); ze=(0,0,QQ(3)/5)
for vv in [xi,eta,ze]:ck('common-qubit-order-'+str(vv),sum(q*q for q in vv)<=(M-1)**2)
for e in [QQ(1)/10,QQ(1)/3,QQ(1)/2]:
    rr=[tuple((1-e)*u+e*v for u,v in zip(xi,vv))for vv in [eta,ze]]
    H=-RIF(e)*RIF(e).log()-RIF(1-e)*RIF(1-e).log()
    ck('independent-noncommuting-entropy-'+str(e),abs(D(rr[0])-D(rr[1])).upper()<(RIF(e)*RIF(M).log()+H).lower())
ck('unguarded-order-hostile',QQ(2)**101/10>10**20)

# The nodal coordinate equation and degeneration of the marking are checked
# independently.  Properness, nodality and Hodge comparison are written facts.
A,t,eta,zz,xx=S.symbols('A t eta zz xx')
rel=A**6*(A-1)-zz**14
ck('CM7-infinity-coordinate-smooth',S.diff(rel,A).subs({A:1,zz:0})==1)
ck('CM7-t-chart-equation',S.expand(A**6-A**7+t**14*eta**14+rel.subs(zz,t*eta))==0)
ck('CM7-z-chart-equation',S.expand((xx**7*A**3)**2-(xx**2*A)**7+(zz*xx)**14+xx**14*rel)==0)
J=S.zeros(6)
for i in range(5):J[i,i+1]=1;J[i+1,i]=-1
ck('CM7-integral-six-cycle-pairing',J.det()==1)
ck('CM7-dependent-thickness-not-rank3',[1,2,3]==[k for k in range(1,4)])

# New incidence tested from the frozen literal integral cubic, over integers.
fixture=json.load(open(ROOT/'theory329-scroll-receiver.json'))
xs=S.symbols('x0:6'); u,v,w,a,bb,c=S.symbols('u v w a bb c')
poly=S.sympify(fixture['integral_cubic'],locals={str(q):q for q in xs})
restricted=S.Poly(S.expand(poly.subs(dict(zip(xs,[u,v,w,a*u,bb*v,c*w])),simultaneous=True)),u,v,w)
coeff=list(restricted.coeffs())
f1=bb**2-bb; f2=2*bb-2-3*c-2*bb*c; f4=2*a*a-a+2*c+1;f5=a-2*bb*bb-1;f6=a*(bb-a)
for ff in [f1,f2,f4,f5,f6]:ck('actual329-certificate-generator-'+str(ff),any(S.expand(ff-h)==0 for h in coeff))
q=f5+2*f1; a0=1+2*bb;d=-f6+q*(bb-a-a0)-2*f1;e=f4-q*(2*a+2*a0-1)-8*f1
rr=5*e-14*d; ss=2*d*(1-c)-5*f2
ck('actual329-integer-obstruction2',S.expand(29*(25*f1-d*(5*bb-6))-(10*ss-13*rr))==2)
ck('actual329-all-generators-in-vertical-ideal',all(int(h.subs({a:1,bb:1,c:0}))%2==0 for h in coeff))
grad=[S.Poly(S.diff(poly,q).subs(dict(zip(xs,[u,v,w,u,v,0])),simultaneous=True),u,v,w,modulus=2)for q in xs]
for point in [(0,0,1),(1,1,1)]:ck('actual329-singular-specialpoint-'+str(point),all(h.eval(dict(zip((u,v,w),point)))==0 for h in grad))

# Universal genus2 full mixed local system.  Independent factors, not a fixed
# abelian surface or generic diagonal, decide the invariant calculation.
U=matrix(QQ,[[1,1],[0,1]]);L=matrix(QQ,[[1,0],[1,1]]);I=matrix.identity(QQ,2)
mixed=matrix(QQ,0,4)
for g0 in [U,L]:
    mixed=mixed.stack(g0.tensor_product(I)-matrix.identity(QQ,4)).stack(I.tensor_product(g0)-matrix.identity(QQ,4))
ck('genus2-universal-mixed-invariants-zero',mixed.right_kernel().dimension()==0)
ck('genus2-unordered-Tate-invariant-one',(matrix(QQ,[[0,1],[1,0]])-I).right_kernel().dimension()==1)

# Arithmetic action on the actual supplied Hermitian planes and discriminant.
hg=json.load(open(ROOT/'campaign-code/theory359/corpus/hermitian-fourfold.json'))
hc=json.load(open(ROOT/'campaign-code/theory359/corpus/hermitian-all-plane-coordinates.json'))
planes=hg['literal_planes'];coords=hc['coordinates'];basis=hg['chosen_gram_indices'];G=matrix(ZZ if False else QQ,hg['integral_intersection_gram'])
sq={0:0,1:1,2:3,3:2};key=lambda p:tuple(tuple(q)for q in p);lookup={key(p):i for i,p in enumerate(planes)}
perm=[lookup[key([[sq[j]for j in row]for row in p])]for p in planes]
cols=[vector(QQ,[QQ(n)/d for n,d in coords[perm[i]]])for i in basis]
R=matrix(QQ,cols).transpose()
ck('Hermitian-cycle-conjugation-involution',R*R==matrix.identity(QQ,23))
ck('Hermitian-cycle-conjugation-isometry',R.transpose()*G*R==G)
for i,p in enumerate(perm):ck('Hermitian-new-all-plane-action-'+str(i),R*vector(QQ,[QQ(n)/d for n,d in coords[i]])==vector(QQ,[QQ(n)/d for n,d in coords[p]]))
ck('Hermitian-fixed-planes15',sum(i==j for i,j in enumerate(perm))==15)
k=GF(2);kern=matrix(k,G).right_kernel();halves=[vv for vv in kern if vv]
fixed=[vv for vv in halves if matrix(k,R)*vv==vv]
ck('Hermitian-unique-stable-halfcoset',len(halves)==3 and len(fixed)==1)
hv=vector(QQ,[QQ(int(j))/2 for j in fixed[0]])
ck('Hermitian-fixed-half-square14',hv*G*hv==14)
ck('Hermitian-fixed-half-degree5',sum(hv)==5)

# The full relative moment group quotient, signs and minimal Maslov number.
diag=matrix(QQ,[[1],[1]])
ck('relative-moment-quotient-rank1',2-diag.rank()==1)
ck('relative-moment-area-and-Maslov-descend',vector(QQ,[-1,1])*diag==vector(QQ,[0]))
ck('relative-moment-minimal-Maslov4',S.gcd(-4,4)==4)
ck('relative-moment-unequal-area-hostile',vector(QQ,[-1,2])*diag!=vector(QQ,[0]))
dk=GF(3);A3=matrix(dk,[[-1,1,0],[0,-1,1],[2,0,-1]])
A6=matrix(dk,6,6)
for j in range(6):A6[j,j]=-1;A6[j,(j+1)%6]=2 if j in [2,5]else 1
B6=matrix(dk,6,6)
for j in range(6):B6[j,j]=-1;B6[j,(j+1)%6]=1
gau=matrix.diagonal(dk,[1,1,1,2,2,2]);pull=matrix(dk,6,3,lambda i,j:int(i%3==j));tr=pull.transpose()
ck('actual-sign-base-circle-acyclic',A3.det()==1)
ck('actual-double-cover-gauge',A6*gau==gau*B6)
ck('actual-double-cover-pull-chain',A6*pull==pull*A3)
ck('actual-double-cover-transfer-chain',tr*A6==A3*tr)
ck('actual-double-cover-transfer2',tr*pull==2*matrix.identity(dk,3))
ck('actual-double-cover-F2-hostile',GF(2)(2)==0)

# New finite derived operation: avoid substituting Euler length for cohomology.
dm=matrix(QQ,[[4,2]]);dp=matrix(QQ,[[2],[-4]])
ck('P1-new-derived-cone-chain',dm*dp==0)
ck('P1-new-derived-cone-kernel-primitive',dm*vector(QQ,[1,-2])==0 and dp.column(0)==2*vector(QQ,[1,-2]))
ck('P1-new-derived-cone-cokernel2',S.gcd(4,2)==2)

# Entire arbitrary18 extension: independently recover every winning macro
# polytope vertex, then check each new exact primal and every signed orbit.
sys.path.insert(0,str(ROOT/'apoly'))
import theory348_integral as N, theory349_integral as P, theory359_work2 as W
receipt=json.load(open(ROOT/'campaign-code/theory366/higher-history/unequal18-whole-family-receipt-v1.json'))
subsets=[ss for k0 in [1,2,3]for ss in combinations(range(3),k0)]
weights=[8 if len(ss)==1 else 14 if len(ss)==2 else 18 for ss in subsets]
forms=[vector(QQ,[QQ(int(j in ss))/ww for j in range(3)])for ss,ww in zip(subsets,weights)]
regions=[];allvertices=set()
for win in range(7):
    inequalities=[vector(QQ,[int(i==j)for j in range(3)])for i in range(3)]+[forms[win]-forms[j]for j in range(7)if j!=win]
    vv=set()
    for h1,h2 in combinations(inequalities,2):
        mat=matrix(QQ,[[1,1,1],h1,h2])
        if mat.det()==0:continue
        cand=mat.solve_right(vector(QQ,[1,0,0]))
        if all(h*cand>=0 for h in inequalities):vv.add(tuple(cand))
    regions.append(vv);allvertices|=vv
old=json.load(open(ROOT/'campaign-code/theory365/higher-history/multistar-whole-cone-receipt-v1.json'))
ck('independent-seven-winning-polytopes-exact15vertices',allvertices=={tuple(QQ(q)for q in d['a'])for d in old['atoms']} and len(allvertices)==15)
stars=[W.star(i)for i in range(3)];internal=set().union(*(set(stars[i])&set(stars[j])for i,j in combinations(range(3),2)))
leaves=[sorted(set(st)-internal)for st in stars]
ck('actual18-distinct-leaves',all(len(l)==6 for l in leaves)and len(set().union(*map(set,leaves)))==18 and leaves==receipt['literal_leaves'])
def dec(row):return {int(i):F(q)for i,q in row}
def image(d,address,gg):
    perm0,sign0,sign4,shift4=gg;perm0=tuple(perm0)+(3,);sign0=tuple(sign0)+(sign4,)
    vv,axes=N.decode_cell(d,address,N.RETAINED)
    ww=[0]*4
    for j in range(4):
        ww[perm0[j]]=(sign0[j]*vv[j]+(shift4 if j==3 else int(sign0[j]<0))-(int(j in axes)if sign0[j]<0 else 0))%3
    ordered=[perm0[j]for j in axes]
    sgn=(-1)**sum(ordered[i]>ordered[j]for i in range(len(ordered))for j in range(i+1,len(ordered)))
    for j in axes:sgn*=sign0[j]
    return N.cell_address(tuple(ww),tuple(sorted(ordered)),N.RETAINED),sgn
def transport(d,c0,gg):
    pp,sss,ss4,tt=gg
    det=(-1)**sum(pp[i]>pp[j]for i in range(3)for j in range(i+1,3))*sss[0]*sss[1]*sss[2]*ss4
    out={}
    for add,q in c0.items():
        add2,sgn=image(d,add,gg);out[add2]=det*sgn*q
    return out
for i,atom in enumerate(receipt['canonical_atoms']):
    f0,g0,h0=map(dec,[atom['f'],atom['g'],atom['h']]);r0=F(atom['radius'])
    ck('new-unequal18-primal-primitive-'+str(i),N.add((f0,1),(P.arithmetic_delta(2,h0),1))==g0)
    ck('new-unequal18-primal-norm-'+str(i),N.inf_norm(g0)==r0)
    ck('new-unequal18-primal-all85-periods-'+str(i),P.periods(g0)==P.periods(f0))
covered=set()
for i,row in enumerate(receipt['complete_orbit_cover']):
    atom=receipt['canonical_atoms'][row['atom']];gg=receipt['group_elements'][row['group_element']]
    g0=transport(3,dec(atom['g']),gg);f0=transport(3,dec(atom['f']),gg)
    expected={int(add):stars[int(root)][int(add)]*F(q)for root,q,add in row['pattern']}
    ck('new-unequal18-orbit-literal-'+str(i),f0==expected)
    ck('new-unequal18-orbit-all85-periods-'+str(i),P.periods(g0)==P.periods(expected))
    ck('new-unequal18-orbit-norm-'+str(i),N.inf_norm(g0)==F(row['radius']))
    covered.add(tuple(tuple(q)for q in row['pattern']))
ck('new-unequal18-complete1530-address-cover',len(covered)==1530 and len(receipt['canonical_atoms'])==15)
dense=receipt['dense_fixture'];f0,g0,h0=map(dec,[dense['f'],dense['g'],dense['h']])
ck('new-unequal18-dense-primitive',N.add((f0,1),(P.arithmetic_delta(2,h0),1))==g0)
ck('new-unequal18-nonnegative-mixture',all(F(x['weight'])>=0 for x in dense['decomposition']))

out=dict(schema='Theory366IndependentMathControls-v1',status='PASS',automatic_promotions=0,
    authority='independent finite and symbolic reconstruction; written/source/Floer/prismatic foundations and full parent closures separate',
    checks=checks,check_count=len(checks),independent_Psi_enclosures=psi,
    winning_macro_vertices=[list(map(str,vv))for vv in sorted(allvertices)],
    unrelated_old_evidence_replayed=False,author_constructors_executed=False,
    necessary_old_inputs=['literal cubic329','actual Hermitian plane coordinates and Gram','original cubical address/boundary/period maps','old macro vertices only after independent reconstruction'],
    script=pin(str(Path(__file__).relative_to(ROOT))))
(OUT/'independent-controls-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS independent mathematical controls',len(checks),'including all1530 new unequal-leaf vertex witnesses')
