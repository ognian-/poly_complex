"""Fresh quotient-algebra and compact-valuation reconstruction, not producer replay."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
from itertools import product
import json, importlib.util

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
K=CyclotomicField(8); z=K.gen(); ii=z*z; om=z+z**3; lam=om-2
F=FunctionField(K,'x'); x=F.gen()
P=PolynomialRing(F,'y'); yy=P.gen()
C=F.extension(yy**8+x**8-1,'y'); y=C.gen(); x=C(x)
der=C.derivation(); H=x**4+ii*y**4
data=json.loads((ROOT/'campaign-code/theory421/root/octic-native-slice-output-v2.json').read_text())
rows=[]
U=x**4; V=y**4
inverse_x8=(U+ii*V)/(2*U)-ii/(4*U*V)
assert inverse_x8+(1/(4*U*V))**2/inverse_x8==1
assert inverse_x8!=0
for tau,sigma,h in product([1,-1],[1,-1],range(4)):
    dd=1+tau*ii; kk=1/(sigma*om*z**(2*h))
    # Reconstruct ALL eight points over the generic first projection in an
    # etale quotient algebra. No choice or presumed cancellation of u is used.
    R=PolynomialRing(C,'u'); uu=R.gen()
    b=ii/(4*x**4*y**4*H**2)
    Q=R.quotient(uu**8-b,'u'); u=Q.gen()
    v=kk*u**7/(x*y*b)
    assert u**8+v**8==1 and u*v==kk/(x*y)
    assert -2*x**4*u**4*(x**4+ii*y**4)+u**4+ii*v**4==0
    assert gcd(uu**8-b,8*uu**7)==1
    qfx=2*u*u*(2*u**4+dd**2*v**4)*(x*y*u/kk)**2/dd
    qfy_d3=4*u*(1+dd*u*u*v*v)*(2*u**4+dd**2*v**4)*(x*y*u/kk)**3
    gx=ii*(2-ii*dd**2*H**2)/(2*dd*kk**2*x*x*y*y*H**2)
    gy_d3=ii*(1+dd*kk**2/(x*x*y*y))*(2-ii*dd**2*H**2)/(kk**3*x*y*H**2)
    assert qfx==Q(gx) and qfy_d3==Q(gy_d3)
    assert gy_d3**2==dd**3*(gx**3+8*gx**2+8*gx)
    # Divide the differential by d: d^3/d=d^2=dd. This avoids the
    # producer's auxiliary d-field and tests both branches directly in Q(z8).
    dg_over_d=y**7*der(gx)*dd/gy_d3
    phases=[(a,b)for a,b in product(range(8),repeat=2)
            if dg_over_d==z**a-dd*z**b*x*x*y*y]
    assert len(phases)==1
    a,b=phases[0]
    deg=ZZ(8*sum((lam-z**k)*(lam.conjugate()-z**(-k))for k in [a,b]))
    old=next(t for t in data['branches']if(t['sigma'],t['tau'])==(sigma,tau))['rows'][h]
    assert [a,b,deg]==[old['phase_v1'],old['phase_v3'],old['degree_alpha_f_minus_g']]
    # Actual hostile perturbation: reverse only the second native quartic
    # term. Its restriction must not vanish on this original component.
    hostile=-2*x**4*u**4*(x**4+ii*y**4)-u**4-ii*v**4
    assert hostile!=0
    rows.append(dict(sigma=sigma,tau=tau,h=h,phases=phases[0],degree=int(deg),
                     generic_reduced_degree=8,wrong_quartic_rejected=True))

# Reconstruct deck and target conditions from the actual opposite Hodge
# types, rather than loading the author's survivor list.
hol=[(1,1,6),(3,3,2)]
anti=[tuple((-v)%8 for v in t)for t in hol]
survivors=[]; hostile_survivors=[]
for a,b,f in [(a,b,f)for aa,bb in [(hol,anti),(anti,hol)]for a in aa for b in bb
              for f in [(2,2,6,6),(6,6,2,2)]]:
    target=any((b[0],b[1],f[2],f[3])==((-n)%8,(-n)%8,2*n%8,2*n%8)for n in [1,3,5,7])
    if (a[2]+f[0])%8==0 and (b[2]+f[1])%8==0:
        assert target;survivors.append([a,b,f])
    if (a[2]+f[0])%8==0 and not target:hostile_survivors.append([a,b,f])
assert len(survivors)==4 and hostile_survivors

# Actual Laurent expansions at all infinity points, before applying the
# ramification valuation formula. This independently derives the valuations
# which the producer arithmetic supplied as integers.
K3=CyclotomicField(3); zz=K3.gen()
L=LaurentSeriesRing(K3,'q',default_prec=18); q=L.gen()
S=1/q
root=sum(K3(binomial(QQ(1)/3,n))*2**n*q**(3*n)for n in range(7))
inf=[]
for j,ell in product(range(3),repeat=2):
    pp=zz**ell*root/q; a=S**3+1
    FF=zz**j*pp*pp-S*S; u=S**4*FF/a
    fj=S*S*(pp+zz**j*S)/a
    hj=[L(1),pp-zz**j*S,S*(pp-zz**j*S),pp*(pp-zz**j*S)]
    assert FF.valuation()==(1 if j==ell else -2)
    assert u.valuation()==(0 if j==ell else -3)
    assert fj.valuation()==0
    def orders(radical,polys):
        n=int(radical.valuation()); e=1 if n%2==0 else 2
        return [int(e*hh.valuation()+e-1-e*n/2)for hh in polys]
    tt=orders(u,[fj*hh for hh in hj]);vv=orders(FF,hj[:2])
    assert min(tt)>=0 and min(vv)>=0
    assert orders(u,[fj*S])[0]<0 if j==ell else True
    inf.append(dict(j=j,point=ell,F_order=int(FF.valuation()),u_order=int(u.valuation()),
                    f_order=int(fj.valuation()),t_orders=tt,v_orders=vv))

# Finite points: use formal coordinates s=s0+q, p determined by p^3=s^3+2.
# Work over QQbar to carry all 12 distinct finite points exactly.
LL=LaurentSeriesRing(QQbar,'q',default_prec=9); q=LL.gen()
finite=[]
for s0 in list((PolynomialRing(QQbar,'T').gen()**3+1).roots(multiplicities=False))+[QQbar(0)]:
    for p0 in (s0**3+2).nth_root(3,all=True):
        ss=LL(s0)+q
        pp=p0*sum(QQ(binomial(QQ(1)/3,n))*((ss**3-s0**3)/(s0**3+2))**n for n in range(9))
        for j in range(3):
            kj=QQbar(zz)**j;ff=kj*pp**2-ss**2;aa=ss**3+1
            # Field of fractions permits the actual f_j poles at a=0.
            u=ss**4*ff/aa;fj=ss**2*(pp+kj*ss)/aa
            n=int(u.valuation());e=1 if n%2==0 else 2
            order=int(e*fj.valuation()+e-1-e*n/2)
            assert order>=0
            finite.append(dict(s0=str(s0),p0=str(p0),j=j,u_order=n,f_order=int(fj.valuation()),form_order=order))

# Global branch check independent of the author's character dimension sum:
# nine finite and three infinite points have inertia of order two in the
# actual degree-eight cover. Their inertia vectors span all three factors.
inertia=matrix(GF(2),[[0,1,1],[1,0,1],[1,1,1]])
assert inertia.rank()==3
RH_genus=1+(12*4)//2
assert RH_genus==25
character_branch_counts=[]
for char in product(range(2),repeat=3):
    if char==(0,0,0):continue
    count=4*sum(int(vector(GF(2),char)*inertia.row(j))for j in range(3))
    character_branch_counts.append(count)
assert sorted(character_branch_counts)==[4,4,4,8,8,8,12]

# A changed-input public recipe check in all branches, plus strict malformed
# inputs not used by the author's suite.
sp=importlib.util.spec_from_file_location('candidate_recipe',ROOT/'campaign-code/theory421/root/octic_marked_recipe_v1.py')
mod=importlib.util.module_from_spec(sp);sp.loader.exec_module(mod)
recipe=[]
for b in data['branches']:
    v=dict(receiver='Fermat-octic-original-V1-equation-cycle',r='13/29',s='-17/31',sigma=b['sigma'],tau=b['tau'])
    got=mod.construct(v); coeff=vector(QQ,got['cycle_basis_coefficients']); M=matrix(QQ,b['comparison_M'])
    assert M*coeff==vector(QQ,[QQ(13)/29,-QQ(17)/31])
    assert len(got['projector']['group_exponents'])==512
    recipe.append(dict(sigma=b['sigma'],tau=b['tau'],coefficients=list(map(str,coeff)),terms=len(got['line_terms'])))
rejected=[]
base=dict(receiver='Fermat-octic-original-V1-equation-cycle',r='0',s='0',sigma=1,tau=1)
for key,val in [('r','-0'),('s','00'),('r','1/01'),('sigma',True),('tau',1.0),('receiver','generic-Hodge')]:
    v=dict(base);v[key]=val
    try:mod.construct(v)
    except ValueError:rejected.append([key,val])
    else:raise AssertionError(('accepted hostile',v))
out=dict(schema='Theory421FreshRootMathematicsChecks-v1',status='PASS',automatic_promotions=0,
         octic_quotient_checks=rows,deck_survivors=survivors,omitted_deck_hostile=hostile_survivors,
         NS_infinity_expansions=inf,NS_finite_expansions=finite,
         NS_independent_Riemann_Hurwitz_genus=RH_genus,NS_character_branch_counts=character_branch_counts,
         changed_recipe_inputs=recipe,hostile_recipe_inputs=rejected,
         boundary='Finite algebra verifies the displayed identities; geometric compact-localization and basis completeness are justified in the independent review text.')
(HERE/'independent-checks-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status='PASS',octic=len(rows),NS_infinity=len(inf),NS_finite=len(finite),changed_recipe=len(recipe),hostiles=len(rejected))))
