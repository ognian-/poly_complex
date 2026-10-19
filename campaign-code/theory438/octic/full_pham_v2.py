"""Exact full36 integral Pham period and ambient lattice adapter; advisory only."""
from pathlib import Path
import sys,json,hashlib,time
from itertools import product
from sage.all import ZZ,QQ,matrix,vector,prod,PolynomialRing,CyclotomicField
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT/'campaign-code/theory436/octic'))
import orbit_core_v1 as old
started=time.time()
K,L,R,x,F,z,c,s,D,PS=old.setup();ii=z*z;rr=c/z
assert rr**2==s and rr**4==2
frozen=json.loads((ROOT/'campaign-code/theory436/octic/orbit-lattice-output-v1.json').read_text())
A=frozen['Aoki'];chars=[tuple(a)for a in A['characters']];phases=[tuple(w)for w in A['phases']]
HA=matrix(ZZ,A['integral_basis_coefficients']);UA=matrix(ZZ,A['integral_basis_in_orbit_generators']);CA=matrix(ZZ,A['orbit_in_integral_basis']);G=matrix(ZZ,A['Gram'])
assert len(chars)==36 and len(phases)==128
ch,co=old.terms('Z_c');assert ch==chars
# Exact analytic Gamma factors: duplication/reflection on each six-type triple.
exponent={6:5,4:2,2:3}
C=[rr**(exponent[a[2]]+exponent[a[5]])for a in chars]
weights=[co[j]*C[j]*z**(-(a[2]+a[5])//2)*prod(1-z**(-q)for q in a)/(ii*8**7)for j,a in enumerate(chars)]
pattern=lambda w:tuple(sum(a*b for a,b in zip(alpha,w))%8 for alpha in chars)
keys=[pattern(w)for w in phases];assert len(set(keys))==128
keyset=set(keys)
allkeys={pattern((0,)+tail)for tail in product(range(8),repeat=5)}
assert allkeys==keyset
periods={key:QQ(sum(weights[j]*z**key[j]for j in range(36)))for key in keys}
assert all(q in ZZ for q in periods.values())
P=matrix(ZZ,[[periods[tuple((a+b)%8 for a,b in zip(ki,kj))]for kj in keys]for ki in keys])
B=UA*P;assert B.nrows()==36 and B.rank()==36 and CA*B==P
# Restriction to the actual eight S classes validates the new kernel's normalization.
E=matrix(ZZ,frozen['relative_saturation']['S_basis_in_Aoki_basis'])
sys.path.insert(0,str(ROOT/'campaign-code/theory437/octic'))
import arithmetic_pham_core_v1 as rank8
Speriod=matrix(QQ,[rank8.basis_pairings(w[1:])for w in phases]).transpose()
assert E*B==Speriod
# A degree-one plane complements primitive homology. Its support has alpha0+alpha2=8.
assert all(a[0]+a[2]!=8 for a in chars)
K16=CyclotomicField(16,'eta');eta=K16.gen();R16=PolynomialRing(K16,6,'y');y=R16.gens()
F16=y[0]**8+y[1]**8-y[2]**8+y[3]**8+y[4]**8-y[5]**8
f=[y[2]-y[0],y[5]-y[3],y[4]-eta*y[1]]
g=[-sum(y[2]**(7-j)*y[0]**j for j in range(8)),-sum(y[5]**(7-j)*y[3]**j for j in range(8)),sum(y[4]**(7-j)*(eta*y[1])**j for j in range(8))]
assert sum(a*b for a,b in zip(f,g))==F16
h=[p for pair in zip(f,g)for p in pair]
plane=matrix(R16,[[p.derivative(q)for q in y]for p in h]).det()
plane=R16({e:q for e,q in plane.dict().items()if max(e)<7})
planesupport={tuple(t+1 for t in e)for e in plane.dict()}
assert all(a[0]+a[2]==8 and a[3]+a[5]==8 and a[1]+a[4]==8 for a in planesupport)
assert not set(chars)&{tuple(8-q for q in a)for a in planesupport}
plane_column=vector(ZZ,36)
BF=B.augment(matrix(ZZ,36,1,list(plane_column)))
# Integral homology tests produce a lattice of coordinate linear forms.
J,Udual=BF.transpose().hermite_form(transformation=True,include_zero_rows=False);assert J.nrows()==36
assert Udual*BF.transpose()==J
assert J==matrix.identity(ZZ,36)
assert BF*Udual.transpose()==matrix.identity(ZZ,36)
Sat=J.change_ring(QQ).inverse().transpose()
assert all(q in ZZ for q in (Sat*BF).list())
assert all(q in ZZ for q in Sat.inverse().list())
Gsat=matrix(ZZ,Sat*G*Sat.transpose());index=abs(J.det())
assert G.det()==index**2*Gsat.det()
rows=lambda M:[[str(q)for q in row]for row in M.rows()]
introws=lambda M:[[int(q)for q in row]for row in M.rows()]
coeff=[[str(K(L(q)[j])[k])for j in range(2)for k in range(4)]for q in weights]
out={'schema':'Theory438Full36PhamLattice-v2','status':'PASS','automatic_promotions':0,'native_ports':0,'atlas_mutations':0,'receiver':old.RECEIVER,'Omega':old.OMEGA,'field_model':old.FIELD_MODEL,'analytic_embedding':'zeta8=exp(2pi i/8), c=zeta8*positive fourth root2','characters':chars,'Gamma_exponents':[exponent[a[2]]+exponent[a[5]]for a in chars],'source_to_Pham_weights':coeff,'Pham_phases':[w[1:]for w in phases],'all_character_patterns_exhausted':len(allkeys),'seed_periods':[int(periods[k])for k in keys],'all_orbit_Pham_period_matrix':introws(P),'integral_basis_Pham_period_matrix':introws(B),'period_rank':int(B.rank()),'plane_equations':['x2-x0','x5-x3','x4-eta*x1'],'plane_degree':1,'plane_character_support_count':len(planesupport),'plane_pairing_column':list(map(int,plane_column)),'full_projective_period_matrix':introws(BF),'period_column_lattice_Hermite':introws(J),'period_column_smith':list(map(int,J.elementary_divisors())),'integral_dual_cycles_in_Pham_plus_plane':introws(Udual),'dual_pairing_is_identity':True,'ambient_saturation_basis_in_Aoki_basis':rows(Sat),'Aoki_basis_in_ambient_saturation_basis':introws(Sat.inverse()),'ambient_saturation_index':str(index),'ambient_saturated_Gram':introws(Gsat),'ambient_saturated_Gram_smith':list(map(int,Gsat.elementary_divisors())),'ambient_saturated_Gram_determinant':str(Gsat.det()),'rank8_restriction_matches_all128':True,'authority':'Exact computation plus source-dependent projective generation argument; advisory, root review required.','remaining':['Integral Chow kernel/equivalence and field-descent questions; this rank36 integral Betti span has actual integral-cycle representatives','integral Chow descent','moving and singular-fibre continuation','native composition'],'elapsed_seconds':time.time()-started}
(HERE/'full-pham-output-v2.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'PASS','rank':36,'index':str(index),'period_smith':out['period_column_smith'],'saturated_Gram_smith':out['ambient_saturated_Gram_smith'],'seconds':time.time()-started}),flush=True)
