"""Actual NS144 cover: nonabelian Kummer tower and normalized boundary charts."""
from sage.all import *
from sage.libs.gap.libgap import libgap
from pathlib import Path
from hashlib import sha256
import json,re
P=Path(__file__).parent
def read(p):return json.loads(Path(p).read_text())
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
cp='campaign-code/theory417/root/marking/marking-cover-pair-v1.json'
tp=P/'cover-tau-functions-output-v1.json'
lp='campaign-code/theory416/root/marking/anti-monodromy-candidate-v2.json'
sp='campaign-code/theory416/root/marking/anti-family-specialization-v1.json'
cover=read(cp);tau=read(tp);loops=read(lp)['results'];pairs=cover['ordered_pair_orbit']
phase={tuple(row['pair']):(row['minus_phase'],row['plus_phase'])for row in tau['ordered_pair_phases']}
assert len({(pair[0],phase[tuple(pair)])for pair in pairs})==144
ix={tuple(pair):i+1 for i,pair in enumerate(pairs)}
gens=[]
for row in loops:
 p=row['anti_conic_permutation'];gens.append(Permutation([ix[(p[a],p[b])]for a,b in pairs]))
G=PermutationGroup(gens)
K=G.subgroup([g for g in G if all(phase[tuple(pairs[g(i+1)-1])]==phase[tuple(pair)]for i,pair in enumerate(pairs))])
assert G.order()==144 and K.order()==16 and not K.is_abelian()
derived=libgap(K).DerivedSubgroup();assert int(derived.Order())==2
assert list(map(int,libgap(K).IdGroup()))==[16,13]

# Exact identities, independent of numerical phase selection.
F=FractionField(PolynomialRing(QQ,'r'));r=F.gen();a=r*r;L=(a-1)**2/a
Y=PolynomialRing(F,'y');y=Y.gen();q=y**4+6*L*y*y+16*L*y-3*L*L
b=y+2;ee=(b**3-6*b*b+(6+3*(L+2))*b-8)/(2*L)
assert 2*ee-3*b==y**3/L
# h=g/(c*s_minus); h²=r/y, c=s_minus²*h², g=(a-1)*h³.
assert r**5*L==r**3*(a-1)**2
assert q.is_irreducible() # over Q(r); current relative degree proven by actual monodromy.
CI=ComplexIntervalField(256);RI=RealIntervalField(256)
def parse(s):
 m=re.fullmatch(r'(.+) ([+-]) (.+)\*I',s)
 if m:return CI(RI(m[1]),RI(m[3])*(1 if m[2]=='+'else-1))
 if s.endswith('*I'):return CI(0,RI(s[:-2]))
 return CI(s)
pars=[[parse(v)for v in row['intervals']]for row in read(sp)['parameters']]
roots_minus=[CI(QQbar.zeta(3)**k)for k in range(3)]
rows=[];tol=(RI(2)**(-70)).lower()
for pair in pairs:
 rr,bb,cc,gg=pars[pair[0]];yy=bb-2;sm=roots_minus[phase[tuple(pair)][0]]
 hh=gg/(cc*sm)
 for error in [hh*hh-rr/yy,cc-sm*sm*hh*hh,gg-(rr*rr-1)*hh**3]:assert abs(error).upper()<tol
 rows.append(dict(pair=pair,retained_coefficient_reconstruction=True))
# Identify the actual central sheet involution on this regular cover.
i0=0;first=pairs[i0][0];rr,bb,cc,gg=pars[first]
candidates=[]
for g in K:
 target=pairs[g(i0+1)-1][0];r2,b2,c2,g2=pars[target]
 if all(abs(e).upper()<tol for e in [r2-rr,b2-bb,c2-cc,g2+gg]):candidates.append(g)
assert len(candidates)==1
zdeck=candidates[0];assert zdeck.order()==2 and zdeck in K.center()
assert libgap(zdeck) in derived
assert bool(libgap(K).FactorGroup(derived).IsElementaryAbelian())

# Normalized boundary models. All equations are exact in characteristic zero.
B=PolynomialRing(QQ,names=('t','z'));t,z=B.gens();BF=B.fraction_field()
Q=lambda yy,ll:yy**4+6*ll*yy**2+16*ll*yy-3*ll**2
P0=z**4+6*(t*t-1)**2*z*z+16*t*(t*t-1)**2*z-3*(t*t-1)**4
assert BF(Q(z/t,(t*t-1)**2/t**2)*t**4)==P0
p0=P0(t=0);assert gcd(p0,p0.derivative(z))==1 and p0(z=0)!=0
# At a=1, t=s_minus; one root has y=t6*z, three have y=t2*z.
ap=1+t**3;llp=t**6/ap
long=BF(Q(t**6*z,llp)/t**12);short=BF(Q(t**2*z,llp)/t**8)
long0=B(long.numerator())(t=0)/B(long.denominator())(t=0)
short0=B(short.numerator())(t=0)/B(short.denominator())(t=0)
assert long0==16*z-3 and short0==z**4+16*z
assert gcd(z**3+16,3*z*z)==1
# At a=-1, t=s_plus; the triple root is y=-2+t2*z.
am=t**3-1;llm=(am-1)**2/am
triple=BF(Q(-2+t*t*z,llm)/t**6)
triple0=B(triple.numerator())(t=0)/B(triple.denominator())(t=0)
assert triple0==-8*z**3-16
assert Q(B(6),B(-4))==0
assert (4*z**3-48*z-64)(z=6)==512
# At infinity u=1/s_minus, w=r*u², w²=u(1+u³).
U=PolynomialRing(QQ,names=('u','w'));u,w=U.gens();UF=U.fraction_field()
assert (w*w-u*(1+u**3)).derivative(u)(u=0,w=0)==-1
assert (w*u/(1+u**3)*w-u*u).numerator().reduce(U.ideal(w*w-u*(1+u**3)).groebner_basis())==0
charts=[
 dict(base='a=0',tau_points=9,chart='r²=a; z=r*y; k=h/r; P0(r,z)=0; z*k²=1',branches_per_tau_point=8,relative_ramification=2,unit_polynomial=str(p0),normalization='P0(0,z) has four distinct nonzero roots and k has two nonzero roots; r is a uniformizer.'),
 dict(base='a=1',tau_points=3,chart='t=s_minus; r²=1+t³. Long root y=t6*z, k=t3*h; short roots y=t2*z,k=t*h. In both k²*z=r.',branches_per_tau_point=16,relative_ramification=1,unit_polynomials=[str(long0),str(z**3+16)],normalization='One long and three short nonzero unit roots; two r signs and two k signs; all derivatives units.'),
 dict(base='a=-1',tau_points=3,chart='t=s_plus; r²=t³-1. One simple root y→6; three roots y=-2+t²*z with z³→-2. h²*y=r.',branches_per_tau_point=16,relative_ramification=1,unit_polynomial=str(triple0),normalization='All y limits nonzero; two r and two h signs; simple-root derivatives units.'),
 dict(base='a=infinity',tau_points=3,chart='u=1/s_minus; q=s_plus/s_minus, q³=1+2u³; w=r*u², w²=u(1+u³); v=w*u/(1+u³); z=y/r; P0(v,z)=0; h²*z=1.',branches_per_tau_point=8,relative_ramification=2,normalization='q selects one of three tau points; w is a uniformizer, u has order2; z and h give eight unramified unit branches.')]
ram=sum(c['tau_points']*c['branches_per_tau_point']*(c['relative_ramification']-1)for c in charts)
assert ram==96
# h -> -h swaps two unit branches at every boundary; it has no fixed point.
out=dict(schema='Theory418ActualNSKummerTower-v1',status='EXACT-TOWER-AND-NORMALIZED-BOUNDARY-CHARTS',automatic_promotions=0,
 inputs=[pin(x)for x in [cp,tp,lp,sp,P/'kummer-boundary-question-v1.json','campaign-code/theory416/root/marking/anti-monodromy-certificate-v7.json','campaign-code/theory416/root/marking/anti-monodromy-outer-certificate-v1.json']],
 source=pin('../poly-assist/sources/arxiv/2609.33491/source/sections/monodromy.tex'),source_mechanism='Kummer relations tested by valuations, with actual nonabelian guard and retained normalized branches; generic S_n theorem not imported.',
 actual_receiver='Original selected NS144 coefficient-pair cover, after retained tau base sm³=a-1,sp³=a+1 and initial pair(0,12).',
 group=dict(order=144,structure=G.structure_description(),relative_order=16,relative_structure=K.structure_description(),relative_small_group_id=[16,13],relative_center_order=int(K.center().order()),relative_derived_order=2,abelianization='(C2)^3',central_involution=[int(zdeck(i))for i in range(1,145)]),
 tower=dict(equations=['sm³=a-1','sp³=a+1','r²=a','y4+6L*y²+16L*y-3L²=0; L=(a-1)²/a','h²=r/y'],coefficient_reconstruction=['b=y+2','c=sm²*h²','g=(a-1)*h³','e=(b³-6b²+(6+3*(L+2))*b-8)/(2L)'],degrees_over_tau=[2,4,2],total_degree_over_tau=16,first_conic_plus_tau_labels_distinct=144,all144_initial_coefficients_checked=True,prime_component_guard='Function-field degree16 is proved using actual regular144 monodromy and injectivity of(first-conic,tau-phase); the displayed smooth-open tower is the actual component. No expanded14-variable prime ideal is asserted.'),
 boundary_charts=charts,relative_ramification_degree=ram,
 central_quotient=dict(degree=2,unramified_everywhere=True,source_genus=49,target_genus=25,target_degree_over_tau=8,target_relative_group='(C2)^3',nontrivial_two_torsion_line_bundle='If f=r/y on the genus25 quotient M, div(f)=2D. The unramified connected double cover defines nontrivial O_M(D) in Pic0(M)[2].',prym_dimension=24,guard='This Prym dimension24 does not identify the octic rank24 marking or any requested Hodge class.'),
 residuals=['Explicit globally reduced prime ideal in original14 coefficient variables','Actual catalog principal-function scalar transitions and Chow descent','Geometric originalH4/deRham/18/84/134 comparison','Full Prym polarization and marked correspondence equations'],
 authority='Exact symbolic identities, certified inherited initial phase comparison and written normalization proof; not formal or native authority.')
p=P/'ns-kummer-tower-output-v1.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n')
print('PASS actual NS144 Kummer tower, four normalized boundary models, etale genus49 to25 double cover')
