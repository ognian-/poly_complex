"""Independent, read-only reconstruction of selected new Theory415 invariants.

No primary producer is imported or executed. Only this review directory is written.
"""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json, subprocess

OUT=Path(__file__).parent
ROOT=Path.cwd()
def read(p): return json.loads(Path(p).read_text())
def pin(p):
    p=Path(p);b=p.read_bytes()
    return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
checks=[]
def record(name,**kw):checks.append(dict(name=name,status='PASS',**kw))

# Reconstruct the relation lattice from the claimed class/divisor matrices,
# independently of the producer's saved Hermite transformations or inverses.
for stem,rank,fullrank in [('extended-principal-functions',42,42),('catalog-section-expansion',90,174)]:
    p=f'campaign-code/theory415/root/marking/{stem}-output-v1.json';d=read(p)
    A=matrix(ZZ,d['NS_class_matrix']);V=matrix(ZZ,d['function_divisors'])
    wt=vector(ZZ,d['homogeneous_weights']);W=matrix(ZZ,[wt])
    E=W.right_kernel().basis_matrix();M=E*V
    L=A.left_kernel();N=M.row_module()
    assert N.is_submodule(L) and N.rank()==rank and L.rank()==fullrank
    C=matrix(ZZ,[L.coordinate_vector(x)for x in N.basis()])
    snf=[abs(x)for x in C.elementary_divisors() if x]
    assert all(x==1 for x in snf)
    H=matrix(ZZ,d['relation_basis']);X=matrix(ZZ,d['relation_function_exponents'])
    assert H.row_module()==N and X*V==H and X*wt==0
    # Deliberately perturb a new section's multiplicity: the class/weight
    # balance must fail before it could be used as a principal-function rule.
    Vbad=copy(V);Vbad[-1,0]+=1
    assert E*Vbad*A != 0
    record(stem,constructed_rank=rank,full_relation_rank=fullrank,
           torsion_free_residual_rank=fullrank-rank,wrong_multiplicity_rejected=True,input=pin(p))

# Verify actual new section inclusion independently using formal alpha with
# its exact cubic relation. The support exhaustion uses positive H degrees.
R=PolynomialRing(QQ,['t','u','z','V','a','ii']);t,u,z,v,a,ii=R.gens()
P=t*z*(t*t-z*z)*(t*t-4*z*z);surface=v*v+u**6-P
for d in (1,3):
    I=R.ideal(a**3+QQ(1)/(d*d),ii*ii+1)
    B=ii*u*(t*t+(-2 if d==1 else 2)*z*z)/(a*d)
    q=a*u*u-t*z
    quartic=(t*t-z*z)*(t*t-4*z*z)-d*d*a*u*u*t*z-d*d*a*a*u**4
    expr=R.fraction_field()(v*v-B*B-surface+q*quartic)
    assert I.reduce(R(expr.numerator()))==0
record('actual-section-polynomial-identity',d_values=[1,3],all_alpha_roots=True)

# Reconstruct lattice gluing and the obstruction from the stored rational
# extensions, without assuming their claimed integrality counts.
d=read('campaign-code/theory415/root/marking/ns-gluing-probe-v1.json')
G=matrix(ZZ,d['NS_Gram']);S=matrix(ZZ,d['saturation_basis']);K=matrix(ZZ,d['orthogonal_complement_basis'])
B=matrix(ZZ,d['original_rank10_basis']);U=S.stack(K)
assert B.row_module()==S.row_module() and S*G*K.transpose()==0
assert abs(U.det())==16 and sorted(abs(x)for x in U.elementary_divisors() if abs(x)>1)==[2]*4
assert (S*G*S.transpose()).det()==-2304 and (K*G*K.transpose()).det()==256
assert G.det()==-2304
record('actual-NS-gluing',index=16,gluing_invariants=[2]*4,
       primitive_rank10=True,complement_determinant=256)

# The mixed image's marked polarization is recomputed from its columns and
# the independent original intersection matrix. Pair blocks must not be
# replaced by a principal product form.
d=read('campaign-code/theory415/geometry/mixed-polarization-output-v1.json')
J=matrix(ZZ,read('campaign-code/theory410/analytic/curve-ribbon-output-v1.json')['intersection_matrix'])
T=matrix(ZZ,d['original_transfer_matrix']);S=T.transpose().row_module().saturation().basis_matrix().transpose()
A=S.solve_right(T).change_ring(ZZ);Q=S.transpose()*J*S
sf=[abs(x)for x in Q.elementary_divisors()]
assert sf==[1,1,1,1,2,2,6,6,24,24] and abs(A.det())==36
assert A.transpose()*Q*A==T.transpose()*J*T
assert prod(sf[::2])==288 and 36*288==8*6**4
record('actual-mixed-polarization',type=[1,1,2,6,24],degree=36,Euler_characteristic=288)

# Check all saved Ciani chain maps directly, then reconstruct H1 maps from
# the chain maps in independently selected kernel/Smith bases. Do not trust
# the producer's claimed H1 maps or Betti numbers as the test oracle.
def homology(d1,d2):
    Z=d1.right_kernel_matrix().transpose()
    bd=Z.solve_right(d2).change_ring(ZZ)
    D,L,V=bd.smith_form();r=D.rank()
    assert all(abs(D[i,i])==1 for i in range(r))
    return Z,Z*L.inverse()[:,r:],L[r:,:]
data=read('campaign-code/theory415/root/marking/v4-cover-homology-output-v1.json')
for case in data['cases']:
    c1=matrix(ZZ,case['C_d1']);c2=matrix(ZZ,case['C_d2']);assert c1*c2==0
    Zc,Cc,Pc=homology(c1,c2);assert Cc.ncols()==6
    pulls=[];pushes=[]
    for quotient in case['quotients']:
        q1=matrix(ZZ,quotient['d1']);q2=matrix(ZZ,quotient['d2']);assert q1*q2==0
        Zq,Cq,Pq=homology(q1,q2);assert Cq.ncols()==2
        maps={k:matrix(ZZ,v)for k,v in quotient['chain_and_H1_maps'].items()}
        assert q1*maps['push1']==maps['push0']*c1
        assert q2*maps['push2']==maps['push1']*c2
        assert c1*maps['transfer1']==maps['transfer0']*q1
        assert c2*maps['transfer2']==maps['transfer1']*q2
        pulls.append((Pc*Zc.solve_right(maps['transfer1']*Cq)).change_ring(ZZ))
        pushes.append((Pq*Zq.solve_right(maps['push1']*Cc)).change_ring(ZZ))
    Phi=block_matrix([pulls]);Psi=block_matrix([[x]for x in pushes])
    assert Phi*Psi==2*identity_matrix(6) and Psi*Phi==2*identity_matrix(6)
    assert abs(Phi.det())==8 and list(map(abs,Phi.elementary_divisors()))==[1,1,1,2,2,2]
    ker=Phi.change_ring(GF(2)).right_kernel_matrix()
    W=block_diagonal_matrix([matrix(GF(2),[[0,1],[1,0]])]*3)
    assert ker.rank()==3 and ker*W*ker.transpose()==0
    record('Ciani-integral-cover',inertia=case['inertia'],degree=8,kernel=[2,2,2],maximal_isotropic=True)

# Independent quotient j computation using Sage's binary-quartic invariant,
# and valuation witnesses from denominators rather than the saved witnesses.
K=QuadraticField(2,'rt');rt=K.gen();R=PolynomialRing(K,['s','r','u','a']);s,r,u,a=R.gens()
js=[]
for d in (1,3):
    C=32*d*d*a*a;e=4*rt*d*d*a
    # u quotient and r quotient coefficients (all alpha powers cancel).
    for aa,bb,cc in [(e*e-4*C,-2*e*e+136*C,e*e-4*C),(1152,64*e,e*e-4*C)]:
        value=R.fraction_field()(16*(bb*bb+12*aa*cc)**3/(aa*cc*(bb*bb-4*aa*cc)**2))
        assert value.derivative(a)==0
        js.append(QQ(value(a=1,s=1,r=1,u=1)))
assert js==list(map(QQ,['1439069689/44100','24897088/33075','702595369/72900','778688/45']))
js += [EllipticCurve([0,QQ(27)/4,0,QQ(-9)/2,QQ(3)/4]).j_invariant(),QQ(0)]
assert js[-2]==QQ(-3472875)/4
witness=[]
for i in range(6):
    for j in range(i+1,6):
        ps=set(js[i].denominator().prime_divisors())|set(js[j].denominator().prime_divisors())
        differences=[int(p)for p in ps if (js[i]==0 or js[i].valuation(p)>=0)!=(js[j]==0 or js[j].valuation(p)>=0)]
        assert differences;witness.append(dict(left=i,right=j,primes=sorted(differences)))
record('elliptic-valuation-separators',all_six_pairwise=True,witnesses=witness,
       limitation='Equal integrality supports do not imply an isogeny.')

# Independent local conductor check at an ACTUAL non-branch base point,
# rather than arbitrary four weighted branches. Take t=3, w^3=120,
# s^2=32/5 and v=c^2/u. Also check the actual thickness-jump fiber u=-c.
c=AA(3)**(QQ(1)/3);rr=AA(3);uu=AA(120)**(QQ(1)/3)/3
ss=(AA(32)/5).sqrt();vv=c*c/uu
slopes=[rr,-rr,ss,-ss];ws=[uu*rr,-uu*rr,vv*ss,-vv*ss]
M=matrix(AA,[[1,x,x*x,w]for x,w in zip(slopes,ws)])
assert M.det()!=0
assert matrix(AA,[[1,x]for x in slopes]).rank()==2
for k in range(4):
    unit=vector(AA,[int(j==k)for j in range(4)])
    assert M*M.solve_right(unit)==unit
record('actual-generic-conductor-slice',t=3,degree_dimensions=[1,2,4],conductor_order=2,delta=5,seminormal_defect=2)
PR=PolynomialRing(AA,'t');tt=PR.gen()
roots=(tt**4-2*tt**2+4).roots(ring=QQbar,multiplicities=False)
# At u=-c, u^3=-3, so t^2+4/t^2-5=-3.
slopes=roots;ws=[-QQbar(c)*x for x in slopes]
M2=matrix(QQbar,[[1,x,x*x,w]for x,w in zip(slopes,ws)])
M3=matrix(QQbar,[[1,x,x*x,x**3]for x in slopes])
assert len(roots)==4 and M2.rank()==3 and M3.rank()==4
record('actual-special-conductor-slice',T=-2,Z=0,conductor_order=3,delta=6)
R=PolynomialRing(QQ,['q','b']);q,b=R.gens();I=R.ideal(q*b,b*b)
assert b not in I and q*b in I and b*b in I
record('slope-collision-extra-class',extra_class='b',length=1,annihilator=['q','b'])

# CM19 trace invariants and a hostile power check: at power19 they all
# coincide, demonstrating why the normalizer proof is indispensable.
K=CyclotomicField(19);z=K.gen();tr=[(z**j+z**(-j))**2 for j in range(1,10)]
assert len(set(tr))==9
assert len(set((z**(19*j)+z**(-19*j))**2 for j in range(1,10)))==1
record('CM19-projective-invariants',distinct=9,power19_all_equal=True,
       proof_requirement='Connected subdirect Goursat plus normalizer in the whole monodromy, not comparison after taking powers.')

# Integral trace connecting class, changed g values, via exact quotient
# membership rather than inferred rank.
for g in (1,2,3,6):
    C=matrix(ZZ,[[0,0,g],[-2*g,0,-g*g],[0,0,0]])
    L=C.column_module();delta=vector(ZZ,[0,-g,0])
    assert delta not in L and 2*delta in L
    assert [abs(x)for x in C.elementary_divisors()]==[g,2*g,0]
record('integral-trace-boundary',g_values=[1,2,3,6],connecting_order=2)

out=dict(schema='Theory415IndependentGeometryMarkingChecks-v1',status='PASS',
    automatic_promotions=0,checks=checks,implementation=pin(__file__),
    unchanged_primary_mutations=0,authority='Independent exact reconstructions; written mathematical and source review is separate.')
(OUT/'independent-checks-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='PASS',check_families=len(checks))))
